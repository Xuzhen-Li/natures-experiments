#!/usr/bin/env python3
"""Single-port server for EVO web shell + OneZoom local metadata API.

Serves the repo root as static files (like ``python3 -m http.server``) and also
handles ``/API/*`` with the SQLite OneZoom mirror (``vendor/OZtree/localdb``).

Why: Tree thumbnails need node_details (pic IDs). A separate :8800 process kept
dying; without it the fractal tree draws labels but no images. One process on
:8790 keeps static + API alive together.

Usage (from evolution-novel/):
  python3 serve_evo.py              # :8790
  python3 serve_evo.py --port 8790

Then open:
  http://127.0.0.1:8790/evo-novel/graph/web/explore.html
"""
from __future__ import annotations

import argparse
import os
import sys
import urllib.parse
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer

ROOT = os.path.dirname(os.path.abspath(__file__))
OZ_LOCALDB = os.path.join(ROOT, "vendor", "OZtree", "localdb")
sys.path.insert(0, OZ_LOCALDB)

import oz_local_api as oz  # noqa: E402


class EvoHandler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=ROOT, **kwargs)

    def log_message(self, fmt, *args):
        # Quieter than default; still show API + errors
        msg = fmt % args
        if args and (str(args[0]).startswith("/API") or str(args[1]).startswith("4") or str(args[1]).startswith("5")):
            super().log_message(fmt, *args)
        elif "API" in msg:
            super().log_message(fmt, *args)

    def _cors(self):
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Headers", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS")

    def _send_json(self, body: str, code: int = 200):
        b = body.encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self._cors()
        self.send_header("Content-Length", str(len(b)))
        self.end_headers()
        self.wfile.write(b)

    def do_OPTIONS(self):
        if self.path.startswith("/API"):
            self.send_response(200)
            self._cors()
            self.send_header("Content-Length", "0")
            self.end_headers()
            return
        self.send_response(200)
        self.end_headers()

    def do_GET(self):
        if self.path.startswith("/API"):
            return self._oz_get()
        parsed = urllib.parse.urlparse(self.path)
        if parsed.path in ("", "/", "/index.html"):
            dest = "/evo-novel/graph/web/explore.html"
            if parsed.query:
                dest += "?" + parsed.query
            self.send_response(302)
            self.send_header("Location", dest)
            self.end_headers()
            return
        return super().do_GET()

    def do_POST(self):
        if self.path.startswith("/API"):
            return self._oz_post()
        self.send_error(405, "POST only supported under /API/")

    def _oz_get(self):
        parsed = urllib.parse.urlparse(self.path)
        path = parsed.path
        params = urllib.parse.parse_qs(parsed.query, keep_blank_values=True)
        if path.endswith("/node_details.json"):
            self._node_details(params)
        elif "/pinpoints" in path or "/search_node" in path or "/image_details" in path:
            self._send_json(oz.cached_proxy(self.path, offline=oz.Handler.offline))
        elif path.endswith("/version.json"):
            self._send_json(oz.cached_proxy("/API/version.json", offline=oz.Handler.offline))
        elif "/update_visit_count" in path or "/tour/" in path:
            self._send_json("{}")
        else:
            self._send_json("{}")

    def _oz_post(self):
        parsed = urllib.parse.urlparse(self.path)
        length = int(self.headers.get("Content-Length", 0) or 0)
        body = self.rfile.read(length).decode("utf-8", "replace") if length else ""
        params = urllib.parse.parse_qs(body, keep_blank_values=True)
        if parsed.path.endswith("/node_details.json"):
            self._node_details(params)
        else:
            self._send_json("{}")

    def _node_details(self, params):
        node_ids = (params.get("node_ids", [""])[0] or "").split(",")
        leaf_ids = (params.get("leaf_ids", [""])[0] or "").split(",")
        node_ids = [x for x in node_ids if x.strip()]
        leaf_ids = [x for x in leaf_ids if x.strip()]
        res = oz.assemble(node_ids, leaf_ids, offline=oz.Handler.offline)
        self._send_json(__import__("json").dumps(res, ensure_ascii=False))


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--port", type=int, default=8790)
    ap.add_argument("--offline", action="store_true",
                    help="never fetch misses from onezoom.org")
    args = ap.parse_args()
    oz.Handler.offline = args.offline
    if not args.offline:
        oz.init_db()
    # Bind all interfaces like http.server default; API still local-use
    httpd = ThreadingHTTPServer(("127.0.0.1", args.port), EvoHandler)
    print(
        "EVO server http://127.0.0.1:%d/  (static + /API → oz.sqlite)%s"
        % (args.port, " offline" if args.offline else ""),
        flush=True,
    )
    print(
        "  explore → http://127.0.0.1:%d/evo-novel/graph/web/explore.html"
        % args.port,
        flush=True,
    )
    httpd.serve_forever()


if __name__ == "__main__":
    main()

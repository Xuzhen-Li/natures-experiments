#!/usr/bin/env python3
"""Local, SQLite-backed replica of the OneZoom metadata API.

Goal (user request "我连他的数据库也要的"): serve /API/node_details (+ pinpoints,
search, image_details) entirely from a local database so the tree viewer can run
offline. On a cache miss it fetches the missing records from onezoom.org *once*,
stores them per-entity in SQLite, and reassembles the response in the exact schema
the OneZoom client expects. Over time (plus the bundled crawler) the SQLite file
becomes a full local extraction of OneZoom's public metadata tables.

Tables mirror what /API/node_details returns:
  node(id, row_json)            - interior node row  (colnames_nodes, 22 cols)
  leaf(id, row_json)            - leaf row           (colnames_leaves, 6 cols)
  vern_ott(ott, vern)           - vernacular_by_ott
  vern_name(name, vern)         - vernacular_by_name
  iucn(ott, status)             - leafIucn
  pic(ott, row_json)            - leafPic row        (colnames_images, 4 cols)
  reservation(ott, row_json)    - reservations row
  tours(ott, json)              - tours_by_ott
  http_cache(url, body)         - verbatim cache for pinpoints/search/image_details

Run:  python3 oz_local_api.py [--port 8800] [--offline]
Data source: OneZoom public API (CC0/CC-BY biological data). Non-commercial IUCN
colours are intentionally still fetched but can be dropped downstream.
"""
import argparse
import json
import os
import sqlite3
import threading
import time
import urllib.parse
import urllib.request
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

HERE = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(HERE, "oz.sqlite")
ZH_PATH = os.path.join(HERE, "zh_names.json")
UPSTREAM = "https://www.onezoom.org/API"
_ZH_BY_OTT = None

# Column maps (from OZTreeModule/src/data/col_headers.js + a live header call).
COLNAMES = {
    "colnames_leaves": {"name": 3, "price": 5, "popularity": 2, "extinction_date": 4, "ott": 1, "id": 0},
    "colnames_images": {"rating": 3, "src_id": 1, "ott": 0, "src": 2},
    "colnames_nodes": {"{pic}8": 21, "iucnDD": 6, "id": 0, "iucnCR": 11, "iucnEN": 10, "iucnVU": 9,
                        "{pic}1": 14, "{pic}2": 15, "{pic}3": 16, "{pic}4": 17, "{pic}5": 18, "{pic}6": 19,
                        "{pic}7": 20, "iucnEX": 13, "ott": 1, "iucnEW": 12, "iucnNT": 8, "name": 4,
                        "age": 3, "popularity": 2, "iucnNE": 5, "iucnLC": 7},
    "colnames_reservations": {"verified_kind": 1, "verified_more_info": 3, "verified_url": 4,
                              "verified_name": 2, "OTT_ID": 0},
}
LEAF_ID, LEAF_OTT = 0, 1
NODE_ID, NODE_OTT = 0, 1
NODE_PIC_IDX = [COLNAMES["colnames_nodes"]["{pic}%d" % i] for i in range(1, 9)]
PIC_OTT = COLNAMES["colnames_images"]["ott"]

_local = threading.local()


def _offline():
    """True when the process was started with --offline (Handler.offline)."""
    return bool(getattr(Handler, "offline", False))


def db():
    if getattr(_local, "conn", None) is None:
        if _offline():
            # Read-only + immutable: no WAL/SHM writes (macOS iCloud / locked disks).
            c = sqlite3.connect(
                f"file:{DB_PATH}?mode=ro&immutable=1", uri=True, timeout=30
            )
        else:
            c = sqlite3.connect(DB_PATH, timeout=30)
            c.execute("PRAGMA journal_mode=WAL")
            c.execute("PRAGMA synchronous=NORMAL")
        _local.conn = c
    return _local.conn


def init_db():
    if _offline():
        # Read-only verify only: never CREATE TABLE / WAL when serving --offline.
        if not os.path.isfile(DB_PATH):
            raise FileNotFoundError("offline mode requires existing DB: %s" % DB_PATH)
        c = sqlite3.connect(
            f"file:{DB_PATH}?mode=ro&immutable=1", uri=True, timeout=30
        )
        try:
            c.execute("SELECT 1 FROM sqlite_master LIMIT 1").fetchone()
        finally:
            c.close()
        return
    c = sqlite3.connect(DB_PATH)
    c.executescript(
        """
        CREATE TABLE IF NOT EXISTS node(id INTEGER PRIMARY KEY, ott INTEGER, row TEXT);
        CREATE TABLE IF NOT EXISTS leaf(id INTEGER PRIMARY KEY, ott INTEGER, row TEXT);
        CREATE INDEX IF NOT EXISTS ix_node_ott ON node(ott);
        CREATE INDEX IF NOT EXISTS ix_leaf_ott ON leaf(ott);
        CREATE TABLE IF NOT EXISTS vern_ott(ott INTEGER, vern TEXT, PRIMARY KEY(ott,vern));
        CREATE TABLE IF NOT EXISTS vern_name(name TEXT, vern TEXT, PRIMARY KEY(name,vern));
        CREATE TABLE IF NOT EXISTS iucn(ott INTEGER PRIMARY KEY, status TEXT);
        CREATE TABLE IF NOT EXISTS pic(ott INTEGER PRIMARY KEY, row TEXT);
        CREATE TABLE IF NOT EXISTS reservation(ott INTEGER PRIMARY KEY, row TEXT);
        CREATE TABLE IF NOT EXISTS tours(ott INTEGER PRIMARY KEY, js TEXT);
        CREATE TABLE IF NOT EXISTS http_cache(url TEXT PRIMARY KEY, body TEXT);
        CREATE TABLE IF NOT EXISTS meta(k TEXT PRIMARY KEY, v TEXT);
        """
    )
    c.commit()
    c.close()


def _fetch_upstream(node_ids, leaf_ids, image_source="best_any", timeout=30):
    """One upstream /API/node_details call. Returns parsed dict or None."""
    data = urllib.parse.urlencode({
        "node_ids": ",".join(str(i) for i in node_ids),
        "leaf_ids": ",".join(str(i) for i in leaf_ids),
        "image_source": image_source,
    }).encode()
    req = urllib.request.Request(UPSTREAM + "/node_details.json", data=data,
                                 headers={"content-type": "application/x-www-form-urlencoded"})
    for attempt in range(3):
        try:
            with urllib.request.urlopen(req, timeout=timeout) as r:
                return json.load(r)
        except Exception:
            if attempt == 2:
                return None
            time.sleep(1.5 * (attempt + 1))
    return None


def ingest(res):
    """Store every record from an upstream node_details response into SQLite."""
    if not res:
        return
    c = db()
    for row in res.get("nodes", []) or []:
        c.execute("INSERT OR REPLACE INTO node(id,ott,row) VALUES(?,?,?)",
                  (row[NODE_ID], row[NODE_OTT], json.dumps(row)))
    for row in res.get("leaves", []) or []:
        c.execute("INSERT OR REPLACE INTO leaf(id,ott,row) VALUES(?,?,?)",
                  (row[LEAF_ID], row[LEAF_OTT], json.dumps(row)))
    for ott, vern in res.get("vernacular_by_ott", []) or []:
        c.execute("INSERT OR REPLACE INTO vern_ott(ott,vern) VALUES(?,?)", (ott, vern))
    for name, vern in res.get("vernacular_by_name", []) or []:
        c.execute("INSERT OR REPLACE INTO vern_name(name,vern) VALUES(?,?)", (name, vern))
    for ott, status in res.get("leafIucn", []) or []:
        c.execute("INSERT OR REPLACE INTO iucn(ott,status) VALUES(?,?)", (ott, status))
    for row in res.get("leafPic", []) or []:
        c.execute("INSERT OR REPLACE INTO pic(ott,row) VALUES(?,?)", (row[PIC_OTT], json.dumps(row)))
    for row in res.get("reservations", []) or []:
        c.execute("INSERT OR REPLACE INTO reservation(ott,row) VALUES(?,?)", (row[0], json.dumps(row)))
    for ott, js in res.get("tours_by_ott", []) or []:
        c.execute("INSERT OR REPLACE INTO tours(ott,js) VALUES(?,?)", (ott, json.dumps(js)))
    c.commit()


def _have_nodes(ids):
    if not ids:
        return set()
    c = db()
    q = "SELECT id FROM node WHERE id IN (%s)" % ",".join("?" * len(ids))
    return {r[0] for r in c.execute(q, ids)}


def _have_leaves(ids):
    if not ids:
        return set()
    c = db()
    q = "SELECT id FROM leaf WHERE id IN (%s)" % ",".join("?" * len(ids))
    return {r[0] for r in c.execute(q, ids)}


def assemble(node_ids, leaf_ids, offline=False):
    """Build a node_details-shaped response from SQLite, fetching misses upstream."""
    node_ids = [int(i) for i in node_ids if str(i).strip()]
    leaf_ids = [int(i) for i in leaf_ids if str(i).strip()]

    if not offline:
        miss_n = [i for i in node_ids if i not in _have_nodes(node_ids)]
        miss_l = [i for i in leaf_ids if i not in _have_leaves(leaf_ids)]
        if miss_n or miss_l:
            ingest(_fetch_upstream(miss_n, miss_l))

    c = db()
    out = dict(COLNAMES)
    out["lang"] = "en"

    nodes, leaves = [], []
    otts = set()

    if node_ids:
        q = "SELECT row FROM node WHERE id IN (%s)" % ",".join("?" * len(node_ids))
        for (row_json,) in c.execute(q, node_ids):
            row = json.loads(row_json)
            nodes.append(row)
            if row[NODE_OTT]:
                otts.add(row[NODE_OTT])
            for idx in NODE_PIC_IDX:              # representative-image leaf otts
                if idx < len(row) and row[idx]:
                    otts.add(row[idx])

    if leaf_ids:
        q = "SELECT row FROM leaf WHERE id IN (%s)" % ",".join("?" * len(leaf_ids))
        for (row_json,) in c.execute(q, leaf_ids):
            row = json.loads(row_json)
            leaves.append(row)
            if row[LEAF_OTT]:
                otts.add(row[LEAF_OTT])

    # pull in leaf rows for representative otts (so signpost pics resolve)
    if otts:
        q = "SELECT row FROM leaf WHERE ott IN (%s)" % ",".join("?" * len(otts))
        try:
            have_leaf_ids = {l[LEAF_ID] for l in leaves}
            for (row_json,) in c.execute(q, list(otts)):
                row = json.loads(row_json)
                if row[LEAF_ID] not in have_leaf_ids:
                    leaves.append(row)
        except sqlite3.OperationalError:
            pass

    out["nodes"] = nodes
    out["leaves"] = leaves

    def rows_for_otts(table, col, order=""):
        if not otts:
            return []
        q = "SELECT %s FROM %s WHERE ott IN (%s) %s" % (col, table, ",".join("?" * len(otts)), order)
        return [list(r) for r in c.execute(q, list(otts))]

    # vernacular can have several names per ott; preserve upstream (rowid) order
    out["vernacular_by_ott"] = rows_for_otts("vern_ott", "ott,vern", "ORDER BY rowid")
    out["leafIucn"] = rows_for_otts("iucn", "ott,status")
    out["leafPic"] = [json.loads(r[0]) for r in c.execute(
        "SELECT row FROM pic WHERE ott IN (%s)" % ",".join("?" * len(otts)), list(otts))] if otts else []
    out["reservations"] = [json.loads(r[0]) for r in c.execute(
        "SELECT row FROM reservation WHERE ott IN (%s)" % ",".join("?" * len(otts)), list(otts))] if otts else []
    out["tours_by_ott"] = [[r[0], json.loads(r[1])] for r in c.execute(
        "SELECT ott,js FROM tours WHERE ott IN (%s)" % ",".join("?" * len(otts)), list(otts))] if otts else []

    # names present only by scientific name (no ott) -> vernacular_by_name
    names = [row[COLNAMES["colnames_nodes"]["name"]] for row in nodes] + \
            [row[COLNAMES["colnames_leaves"]["name"]] for row in leaves]
    names = [n for n in names if n]
    if names:
        q = "SELECT name,vern FROM vern_name WHERE name IN (%s)" % ",".join("?" * len(names))
        out["vernacular_by_name"] = [list(r) for r in c.execute(q, names)]
    else:
        out["vernacular_by_name"] = []
    _inject_zh_vernaculars(out, otts)
    return out


def zh_by_ott():
    """OTT → zh label from zh_names.json (module cache)."""
    global _ZH_BY_OTT
    if _ZH_BY_OTT is None:
        try:
            with open(ZH_PATH, encoding="utf-8") as f:
                raw = json.load(f).get("by_ott") or {}
        except OSError:
            raw = {}
        _ZH_BY_OTT = {str(k): v for k, v in raw.items() if v}
    return _ZH_BY_OTT


def _inject_zh_vernaculars(out, otts):
    """Prepend curated Chinese vernaculars so the engine paints them as cname."""
    names = zh_by_ott()
    if not names or not otts:
        return
    wanted = {str(o) for o in otts if str(o) in names}
    if not wanted:
        return
    kept = []
    seen = set()
    for ott, vern in out.get("vernacular_by_ott") or []:
        key = str(ott)
        if key in wanted:
            if key not in seen:
                kept.append([int(key), names[key]])
                seen.add(key)
            continue
        kept.append([ott, vern])
    for key in wanted - seen:
        kept.insert(0, [int(key), names[key]])
    out["vernacular_by_ott"] = kept


def _pinpoint_otts(path_and_query):
    """Extract @=<ott> tokens from a pinpoints API path."""
    path = urllib.parse.urlparse(path_and_query).path
    if "/pinpoints" not in path:
        return []
    otts = []
    for part in path.split("/"):
        if part.startswith("@="):
            raw = part[2:]
            if raw.isdigit():
                otts.append(int(raw))
    return otts


def pinpoints_from_db(path_and_query):
    """Read-only leaf/node lookup for /API/pinpoints.json/@=OTT. None if not a pinpoints path."""
    otts = _pinpoint_otts(path_and_query)
    if not otts:
        return None
    c = db()
    results = []
    for ott in otts:
        row = c.execute("SELECT id, ott FROM leaf WHERE ott=?", (ott,)).fetchone()
        if row:
            results.append({"pinpoint": "@=%d" % ott, "ozid": -int(row[0]), "ott": int(row[1])})
            continue
        row = c.execute("SELECT id, ott FROM node WHERE ott=?", (ott,)).fetchone()
        if row:
            results.append({"pinpoint": "@=%d" % ott, "ozid": int(row[0]), "ott": int(row[1])})
    return json.dumps({"lang": "en", "results": results}, ensure_ascii=False)


def cached_proxy(path_and_query, offline=False, timeout=30):
    """Verbatim cache for pinpoints/search/image_details keyed by full path+query."""
    c = db()
    row = c.execute("SELECT body FROM http_cache WHERE url=?", (path_and_query,)).fetchone()
    if row:
        return row[0]
    fallback = pinpoints_from_db(path_and_query)
    if fallback is not None:
        return fallback
    if offline:
        return "{}"
    url = "https://www.onezoom.org" + path_and_query
    try:
        with urllib.request.urlopen(url, timeout=timeout) as r:
            body = r.read().decode("utf-8", "replace")
        c.execute("INSERT OR REPLACE INTO http_cache(url,body) VALUES(?,?)", (path_and_query, body))
        c.commit()
        return body
    except Exception:
        return "{}"


class Handler(BaseHTTPRequestHandler):
    offline = False

    def _send(self, body, ctype="application/json"):
        b = body.encode("utf-8") if isinstance(body, str) else body
        self.send_response(200)
        self.send_header("Content-Type", ctype)
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Headers", "*")
        self.send_header("Content-Length", str(len(b)))
        self.end_headers()
        self.wfile.write(b)

    def do_OPTIONS(self):
        self._send("", "text/plain")

    def log_message(self, *a):
        pass  # quiet

    def _node_details(self, params):
        node_ids = (params.get("node_ids", [""])[0] or "").split(",")
        leaf_ids = (params.get("leaf_ids", [""])[0] or "").split(",")
        node_ids = [x for x in node_ids if x.strip()]
        leaf_ids = [x for x in leaf_ids if x.strip()]
        res = assemble(node_ids, leaf_ids, offline=self.offline)
        self._send(json.dumps(res, ensure_ascii=False))

    def do_GET(self):
        parsed = urllib.parse.urlparse(self.path)
        path = parsed.path
        params = urllib.parse.parse_qs(parsed.query, keep_blank_values=True)
        if path.endswith("/node_details.json"):
            self._node_details(params)
        elif "/pinpoints" in path or "/search_node" in path or "/image_details" in path:
            self._send(cached_proxy(self.path, offline=self.offline))
        elif path.endswith("/version.json"):
            self._send(cached_proxy("/API/version.json", offline=self.offline))
        elif "/update_visit_count" in path or "/tour/" in path:
            self._send("{}")
        else:
            self._send("{}")

    def do_POST(self):
        parsed = urllib.parse.urlparse(self.path)
        length = int(self.headers.get("Content-Length", 0) or 0)
        body = self.rfile.read(length).decode("utf-8", "replace") if length else ""
        params = urllib.parse.parse_qs(body, keep_blank_values=True)
        if parsed.path.endswith("/node_details.json"):
            self._node_details(params)
        else:
            self._send("{}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--port", type=int, default=8800)
    ap.add_argument("--offline", action="store_true", help="never touch onezoom.org; serve DB only")
    args = ap.parse_args()
    Handler.offline = args.offline
    if not args.offline:
        init_db()
    srv = ThreadingHTTPServer(("127.0.0.1", args.port), Handler)
    print("OZ local API on http://127.0.0.1:%d  (offline=%s, db=%s)" % (args.port, args.offline, DB_PATH), flush=True)
    srv.serve_forever()


if __name__ == "__main__":
    main()

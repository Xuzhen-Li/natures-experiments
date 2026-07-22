#!/usr/bin/env python3
"""Download all OneZoom thumbnail JPGs referenced by the local DB.

Images are tiny (~7 KB avg, ~0.6 GB total for ~78k pics). We mirror OneZoom's
path layout under vendor/OZtree/static/FinalOutputs/img/ so the existing static
server (:8799) serves them directly, and local.html can point image URLs at
localhost for full offline use.

URL / path layout (from local.html data_path_pics, non-'static' branch):
  https://www.onezoom.org/OZtree/static/FinalOutputs/img/<src>/<src_id last 3>/<src_id>.jpg
  ->  static/FinalOutputs/img/<src>/<last3>/<src_id>.jpg

Resumable: existing non-empty files are skipped. Parallel via a thread pool.

Usage:
  python3 crawl_images.py                 # all pics, 8 workers
  python3 crawl_images.py --workers 12
  python3 crawl_images.py --limit 500     # smoke test
"""
import argparse
import json
import os
import sqlite3
import sys
import threading
import time
import urllib.request
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(HERE, "oz.sqlite")
OZROOT = os.path.dirname(HERE)  # vendor/OZtree
IMG_ROOT = os.path.join(OZROOT, "static", "FinalOutputs", "img")
BASE = "https://www.onezoom.org/OZtree/static/FinalOutputs/img"

_counter = {"ok": 0, "skip": 0, "fail": 0}
_lock = threading.Lock()


def rel_path(src, src_id):
    return os.path.join(str(src), str(src_id)[-3:], "%s.jpg" % src_id)


def url_for(src, src_id):
    return "%s/%s/%s/%s.jpg" % (BASE, src, str(src_id)[-3:], src_id)


def fetch_one(src, src_id):
    dst = os.path.join(IMG_ROOT, rel_path(src, src_id))
    if os.path.exists(dst) and os.path.getsize(dst) > 0:
        with _lock:
            _counter["skip"] += 1
        return
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    url = url_for(src, src_id)
    for attempt in range(3):
        try:
            with urllib.request.urlopen(url, timeout=30) as r:
                data = r.read()
            tmp = dst + ".part"
            with open(tmp, "wb") as f:
                f.write(data)
            os.replace(tmp, dst)
            with _lock:
                _counter["ok"] += 1
            return
        except Exception:
            if attempt == 2:
                with _lock:
                    _counter["fail"] += 1
                return
            time.sleep(1.0 * (attempt + 1))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--workers", type=int, default=8)
    ap.add_argument("--limit", type=int, default=0, help="0 = all")
    args = ap.parse_args()

    os.makedirs(IMG_ROOT, exist_ok=True)
    c = sqlite3.connect(DB_PATH)
    # pic row cols: ott=0, src_id=1, src=2, rating=3
    rows = []
    for (r,) in c.execute("SELECT row FROM pic"):
        row = json.loads(r)
        rows.append((row[2], row[1]))  # (src, src_id)
    if args.limit:
        rows = rows[: args.limit]
    total = len(rows)
    print("images to ensure: %d  ->  %s" % (total, IMG_ROOT), flush=True)

    t0 = time.time()
    with ThreadPoolExecutor(max_workers=args.workers) as ex:
        futs = [ex.submit(fetch_one, src, sid) for src, sid in rows]
        done = 0
        for _ in futs:
            pass
        # progress loop
        while True:
            time.sleep(3)
            with _lock:
                ok, skip, fail = _counter["ok"], _counter["skip"], _counter["fail"]
            processed = ok + skip + fail
            rate = ok / max(1e-6, time.time() - t0)
            print("  %d/%d  (new=%d skip=%d fail=%d)  %.0f img/s" %
                  (processed, total, ok, skip, fail, rate), flush=True)
            if processed >= total:
                break

    with _lock:
        print("DONE  new=%d skip=%d fail=%d  in %.0fs" %
              (_counter["ok"], _counter["skip"], _counter["fail"], time.time() - t0))
    # report on-disk size
    tot = 0
    for dirpath, _, files in os.walk(IMG_ROOT):
        for fn in files:
            try:
                tot += os.path.getsize(os.path.join(dirpath, fn))
            except OSError:
                pass
    print("img dir size: %.2f GB" % (tot / 1e9))
    sys.exit(0 if _counter["fail"] == 0 else 1)


if __name__ == "__main__":
    main()

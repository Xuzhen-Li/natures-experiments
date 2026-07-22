#!/usr/bin/env python3
"""Resumable bulk crawler that fills the local OneZoom DB toward full extraction.

It drives the *running* local API (oz_local_api.py on :8800) via POST, so the API
process remains the single SQLite writer (no concurrent-writer issues). The API
fetches each missing id-batch from onezoom.org once and stores it.

OneZoom assigns sequential integer metacodes:
  leaves 1..~2,220,000  (extant species)
  nodes  1..~2,200,000  (internal clades)
We iterate both ranges in batches (POST, ~300 ids/call to stay under length
limits), sleeping politely between calls. Progress is checkpointed to
crawl_progress.json so the crawl can be stopped and resumed at any time.

Usage:
  python3 crawl.py                 # full crawl (leaves then nodes)
  python3 crawl.py --kind leaf     # only leaves
  python3 crawl.py --batch 300 --sleep 0.4 --max-empty-streak 30
  python3 crawl.py --reset         # start over
"""
import argparse
import json
import os
import time
import urllib.parse
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
API = "http://127.0.0.1:8800/API/node_details.json"

# Upper bounds (a little above the probed maxima; empty-streak stops us anyway).
MAX = {"leaf": 2_230_000, "node": 2_210_000}


def progress_path(shard, shards):
    return os.path.join(HERE, "crawl_progress.s%dof%d.json" % (shard, shards))


def shard_range(kind, shard, shards):
    """Disjoint contiguous sub-range [lo, hi] of this shard for a kind."""
    total = MAX[kind]
    per = (total + shards - 1) // shards
    lo = shard * per + 1
    hi = min((shard + 1) * per, total)
    return lo, hi


def load_progress(shard, shards):
    path = progress_path(shard, shards)
    if os.path.exists(path):
        return json.load(open(path))
    prog = {}
    for kind in ("leaf", "node"):
        lo, _ = shard_range(kind, shard, shards)
        prog[kind] = {"next": lo, "done": False, "stored": 0}
    return prog


def save_progress(p, shard, shards):
    path = progress_path(shard, shards)
    tmp = path + ".tmp"
    json.dump(p, open(tmp, "w"), indent=2)
    os.replace(tmp, path)


def post_batch(kind, ids):
    key = "leaf_ids" if kind == "leaf" else "node_ids"
    other = "node_ids" if kind == "leaf" else "leaf_ids"
    data = urllib.parse.urlencode({
        key: ",".join(str(i) for i in ids),
        other: "",
        "image_source": "best_any",
    }).encode()
    req = urllib.request.Request(API, data=data,
                                 headers={"content-type": "application/x-www-form-urlencoded"})
    with urllib.request.urlopen(req, timeout=60) as r:
        res = json.load(r)
    return len(res.get("leaves" if kind == "leaf" else "nodes", []))


def crawl_kind(kind, p, shard, shards, batch, sleep, max_empty_streak):
    st = p[kind]
    if st.get("done"):
        print(f"[s{shard} {kind}] already complete ({st['stored']} stored)", flush=True)
        return
    lo, hi = shard_range(kind, shard, shards)
    start = st["next"]
    empty_streak = 0
    print(f"[s{shard} {kind}] resuming at id {start} (range {lo}..{hi})", flush=True)
    i = start
    t0 = time.time()
    n = 0
    while i <= hi:
        ids = list(range(i, min(i + batch, hi + 1)))
        try:
            got = post_batch(kind, ids)
        except Exception as e:
            print(f"[s{shard} {kind}] batch {i} error: {e}; retry in 5s", flush=True)
            time.sleep(5)
            continue
        st["stored"] += got
        st["next"] = i + batch
        empty_streak = empty_streak + 1 if got == 0 else 0
        n += 1
        if n % 20 == 0:
            rate = (i - start) / max(1e-6, time.time() - t0)
            print(f"[s{shard} {kind}] id~{i}  stored={st['stored']}  empty_streak={empty_streak}  {rate:.0f} id/s", flush=True)
            save_progress(p, shard, shards)
        if empty_streak >= max_empty_streak:
            print(f"[s{shard} {kind}] {empty_streak} empty batches -> end of populated range", flush=True)
            break
        i += batch
        time.sleep(sleep)
    st["done"] = True
    save_progress(p, shard, shards)
    print(f"[s{shard} {kind}] DONE, stored={st['stored']}", flush=True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--kind", choices=["leaf", "node", "both"], default="both")
    ap.add_argument("--batch", type=int, default=300)
    ap.add_argument("--sleep", type=float, default=0.3)
    ap.add_argument("--max-empty-streak", type=int, default=40)
    ap.add_argument("--shard", type=int, default=0, help="this worker index [0..shards-1]")
    ap.add_argument("--shards", type=int, default=1, help="total number of parallel workers")
    ap.add_argument("--reset", action="store_true")
    args = ap.parse_args()

    if args.reset:
        pth = progress_path(args.shard, args.shards)
        if os.path.exists(pth):
            os.remove(pth)
    p = load_progress(args.shard, args.shards)
    kinds = ["leaf", "node"] if args.kind == "both" else [args.kind]
    for k in kinds:
        crawl_kind(k, p, args.shard, args.shards, args.batch, args.sleep, args.max_empty_streak)
    print("crawl finished:", {k: p[k]["stored"] for k in p}, flush=True)


if __name__ == "__main__":
    main()

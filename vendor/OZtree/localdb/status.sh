#!/usr/bin/env bash
# Snapshot of the local OneZoom stack: servers, crawlers, DB size, crawl ETA.
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$HERE"

echo "=== servers ==="
lsof -nP -iTCP -sTCP:LISTEN 2>/dev/null | grep -E ':(8799|8800)' || echo "  NONE listening"

echo "=== crawlers ==="
pgrep -fl "crawl.py" | grep -v "/bin/zsh" || echo "  none running"
pgrep -fl "crawl_images.py" | grep -v "/bin/zsh" || echo "  image crawler: none running"

echo "=== progress (per shard) ==="
python3 - <<'PY'
import glob, json, os
tot=0
for f in sorted(glob.glob("crawl_progress.s*of*.json")):
    p=json.load(open(f))
    lf=p.get("leaf",{}); nd=p.get("node",{})
    tot += lf.get("stored",0)+nd.get("stored",0)
    print(f"  {os.path.basename(f)}: leaf next={lf.get('next')} stored={lf.get('stored')} done={lf.get('done')} | "
          f"node next={nd.get('next')} stored={nd.get('stored')} done={nd.get('done')}")
if not glob.glob("crawl_progress.s*of*.json"):
    print("  (no sharded progress files yet)")
print(f"  reported stored total: {tot}")
PY

echo "=== database ==="
python3 - <<'PY'
import sqlite3, os
if not os.path.exists("oz.sqlite"):
    print("  no oz.sqlite yet"); raise SystemExit
c=sqlite3.connect("oz.sqlite")
rows={t:c.execute("SELECT count(*) FROM "+t).fetchone()[0]
      for t in ("node","leaf","vern_ott","iucn","pic","reservation","tours","http_cache")}
for k,v in rows.items(): print(f"  {k:12} {v}")
print(f"  size MB {os.path.getsize('oz.sqlite')/1e6:.1f}")
# crude ETA vs known ~2.22M leaves + ~2.2M nodes
target=2_230_000+2_210_000
got=rows['leaf']+rows['node']
print(f"  coverage ~{100*got/target:.1f}%  ({got}/{target})")
PY

echo "=== images (thumbnails) ==="
python3 - <<'PY'
import os, sqlite3
root=os.path.join(os.path.dirname(os.getcwd()), "static", "FinalOutputs", "img")
root=os.path.abspath(os.path.join("..", "static", "FinalOutputs", "img"))
if not os.path.isdir(root):
    print("  no images downloaded yet"); raise SystemExit
n=0; size=0
for dp,_,fs in os.walk(root):
    for fn in fs:
        if fn.endswith(".jpg"):
            n+=1
            try: size+=os.path.getsize(os.path.join(dp,fn))
            except OSError: pass
target=0
if os.path.exists("oz.sqlite"):
    target=sqlite3.connect("oz.sqlite").execute("SELECT count(*) FROM pic").fetchone()[0]
pct=f" ~{100*n/target:.1f}%" if target else ""
print(f"  downloaded {n}/{target}{pct}  ({size/1e9:.2f} GB)")
PY

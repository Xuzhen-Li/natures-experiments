#!/usr/bin/env bash
# One-shot launcher for the local OneZoom stack:
#   1) static file server on :8799  (serves vendor/OZtree/local.html + topology)
#   2) local metadata DB API on :8800 (oz_local_api.py, single SQLite writer)
#   3) N sharded, resumable crawlers that fill oz.sqlite toward full extraction
#
# Idempotent: if a server is already listening on its port it is left alone.
# Everything is detached with nohup so it survives terminal / session close.
#
# Usage:
#   bash start_local.sh                 # servers + 4-shard crawl (leaf+node)
#   SHARDS=6 bash start_local.sh        # more parallelism (heavier on onezoom)
#   CRAWL=0 bash start_local.sh         # servers only, no crawl
#   bash start_local.sh stop            # stop crawlers + servers
set -u

HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
OZROOT="$(cd "$HERE/.." && pwd)"          # vendor/OZtree
STATIC_PORT=8799
API_PORT=8800
SHARDS="${SHARDS:-4}"
BATCH="${BATCH:-300}"
SLEEP="${SLEEP:-0.25}"
CRAWL="${CRAWL:-1}"
IMAGES="${IMAGES:-1}"        # also download thumbnail JPGs (~0.6 GB) for full offline
IMG_WORKERS="${IMG_WORKERS:-64}"

port_pid() { lsof -nP -iTCP:"$1" -sTCP:LISTEN -t 2>/dev/null | head -1; }

stop_all() {
  echo "stopping crawlers…"; pkill -f "crawl.py" 2>/dev/null; pkill -f "crawl_images.py" 2>/dev/null
  for p in "$STATIC_PORT" "$API_PORT"; do
    pid="$(port_pid "$p")"; [ -n "$pid" ] && { echo "stopping :$p (pid $pid)"; kill "$pid" 2>/dev/null; }
  done
  echo "stopped."
}

if [ "${1:-}" = "stop" ]; then stop_all; exit 0; fi

# 1) static server (from vendor/OZtree so local.html + static/ resolve)
if [ -n "$(port_pid "$STATIC_PORT")" ]; then
  echo "static :$STATIC_PORT already up (pid $(port_pid "$STATIC_PORT"))"
else
  echo "starting static server on :$STATIC_PORT"
  ( cd "$OZROOT" && nohup python3 -m http.server "$STATIC_PORT" --bind 127.0.0.1 \
      > "$HERE/static.log" 2>&1 & )
fi

# 2) metadata DB API
if [ -n "$(port_pid "$API_PORT")" ]; then
  echo "api :$API_PORT already up (pid $(port_pid "$API_PORT"))"
else
  echo "starting metadata API on :$API_PORT"
  ( cd "$HERE" && nohup python3 oz_local_api.py --port "$API_PORT" \
      > "$HERE/oz_api.log" 2>&1 & )
fi

sleep 1
# wait for API to answer before starting crawlers
for i in $(seq 1 20); do
  if curl -s -o /dev/null -m 3 "http://127.0.0.1:$API_PORT/API/node_details.json?node_ids=&leaf_ids="; then break; fi
  sleep 0.5
done

# 3) sharded crawlers
if [ "$CRAWL" = "1" ]; then
  echo "clearing any old crawlers…"; pkill -f "crawl.py" 2>/dev/null; sleep 1
  echo "launching $SHARDS crawl shards (batch=$BATCH sleep=$SLEEP)…"
  for s in $(seq 0 $((SHARDS-1))); do
    ( cd "$HERE" && nohup python3 crawl.py --kind both --batch "$BATCH" --sleep "$SLEEP" \
        --shard "$s" --shards "$SHARDS" > "$HERE/crawl.s${s}of${SHARDS}.log" 2>&1 & )
    echo "  shard $s -> crawl.s${s}of${SHARDS}.log"
  done
fi

# 4) image crawler (thumbnails -> static/FinalOutputs/img, resumable, skips existing)
if [ "$IMAGES" = "1" ]; then
  echo "clearing any old image crawler…"; pkill -f "crawl_images.py" 2>/dev/null; sleep 1
  echo "launching image crawler ($IMG_WORKERS workers) -> crawl_images.log"
  ( cd "$HERE" && nohup python3 crawl_images.py --workers "$IMG_WORKERS" \
      > "$HERE/crawl_images.log" 2>&1 & )
fi

echo
echo "OPEN:  http://127.0.0.1:$STATIC_PORT/local.html"
echo "STATUS: bash $HERE/status.sh"
echo "STOP:   bash $HERE/start_local.sh stop"

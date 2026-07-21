#!/usr/bin/env bash
# Legal OA downloader for EVO references/oa-books
# Only public-domain Project Gutenberg texts. OpenStax PDFs: download in browser (CDN often 403 to bots).
set -euo pipefail
DIR="$(cd "$(dirname "$0")" && pwd)/oa-books"
mkdir -p "$DIR"
cd "$DIR"

UA="Mozilla/5.0 (compatible; EVO-OA-library/1.0)"

has_end() {
  rg -q "END OF .*PROJECT GUTENBERG|END OF THE PROJECT GUTENBERG" "$1" 2>/dev/null
}

fetch() {
  local out="$1" minsize="$2"
  shift 2
  local urls=("$@")
  if [ -f "$out" ] && has_end "$out"; then
    local sz; sz=$(wc -c < "$out" | tr -d ' ')
    if [ "$sz" -ge "$minsize" ]; then
      echo "SKIP $out (already OK, $sz bytes)"
      return 0
    fi
    echo "WARN $out incomplete ($sz); re-fetch"
    rm -f "$out"
  fi
  local url
  for url in "${urls[@]}"; do
    echo "→ $out  from $url"
    if curl -fL --http1.1 --retry 10 --retry-all-errors --continue-at - \
      --connect-timeout 20 --max-time 900 \
      -A "$UA" -o "$out" "$url"; then
      local sz; sz=$(wc -c < "$out" | tr -d ' ')
      if [ "$sz" -ge "$minsize" ] && has_end "$out"; then
        echo "OK $out ($sz bytes)"
        return 0
      fi
      echo "WARN incomplete ($sz < $minsize or no END marker); try next mirror"
      rm -f "$out"
    else
      echo "WARN curl failed for $url"
      rm -f "$out"
    fi
  done
  echo "ERROR: failed all mirrors for $out" >&2
  return 1
}

# Prefer /files/…-0.txt then cache/epub
fetch darwin-origin-of-species-1st-1859.txt 900000 \
  "https://www.gutenberg.org/files/1228/1228-0.txt" \
  "https://www.gutenberg.org/cache/epub/1228/pg1228.txt"

fetch darwin-origin-of-species-6th.txt 1100000 \
  "https://www.gutenberg.org/files/2009/2009-0.txt" \
  "https://www.gutenberg.org/cache/epub/2009/pg2009.txt"

fetch darwin-voyage-of-beagle.txt 1000000 \
  "https://www.gutenberg.org/files/944/944-0.txt" \
  "https://www.gutenberg.org/cache/epub/944/pg944.txt"

fetch darwin-descent-of-man.txt 1400000 \
  "https://www.gutenberg.org/files/2300/2300-0.txt" \
  "https://www.gutenberg.org/cache/epub/2300/pg2300.txt"

echo
echo "OpenStax Biology 2e PDF: open in browser → https://openstax.org/details/books/biology-2e"
echo "Save as: $DIR/openstax-biology-2e.pdf"
echo "Done."

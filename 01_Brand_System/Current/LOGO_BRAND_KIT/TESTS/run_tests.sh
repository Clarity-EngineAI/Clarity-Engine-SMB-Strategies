#!/bin/zsh
# CE-S307 Stage 1. Screenshot render.html at 1x, 2x and 3x in headless Chrome, then run analyse.html.
# Needs a local web server at the repo root (canvas pixel reading is blocked on file:// pages):
#   python3 -m http.server 18307 --bind 127.0.0.1     (run from the repo root)
set -e
CH="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
BASE="http://127.0.0.1:18307/01_Brand_System/Current/LOGO_BRAND_KIT/TESTS"
OUT="$(cd "$(dirname "$0")" && pwd)/results"
mkdir -p "$OUT"
for d in 1 2 3; do
  "$CH" --headless=new --disable-gpu --hide-scrollbars --force-device-scale-factor=$d \
    --window-size=1100,1420 --virtual-time-budget=8000 \
    --screenshot="$OUT/render_${d}x.png" "$BASE/render.html" 2>/dev/null
done
"$CH" --headless=new --disable-gpu --virtual-time-budget=60000 --dump-dom "$BASE/analyse.html" 2>/dev/null \
  | sed -n 's/.*<pre id="out">\(.*\)<\/pre>.*/\1/p' | sed 's/&quot;/"/g;s/&amp;/\&/g' > "$OUT/sharpness.json"
echo "window.RESULTS=$(cat "$OUT/sharpness.json");" > "$OUT/sharpness.js"
echo "done: $(wc -c < "$OUT/sharpness.json") bytes of results"

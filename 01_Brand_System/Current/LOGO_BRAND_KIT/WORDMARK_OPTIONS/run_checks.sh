#!/bin/zsh
# CE-S307 Stage 2. Measure the wordmark options and take 1x and 2x pictures of the options page.
# Needs a local web server at the repo root (canvas pixel reading is blocked on file:// pages):
#   python3 -m http.server 18308 --bind 127.0.0.1     (run from the repo root)
set -e
CH="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
BASE="http://127.0.0.1:18308/01_Brand_System/Current/LOGO_BRAND_KIT/WORDMARK_OPTIONS"
DIR="$(cd "$(dirname "$0")" && pwd)"
mkdir -p "$DIR/results" "$DIR/pictures"
"$CH" --headless=new --disable-gpu --virtual-time-budget=20000 --dump-dom "$BASE/checks.html" 2>/dev/null \
  | sed -n 's/.*<pre id="out">\(.*\)<\/pre>.*/\1/p' | sed 's/&quot;/"/g;s/&amp;/\&/g' > "$DIR/results/checks.json"
echo "window.CE_CHECKS=$(cat "$DIR/results/checks.json");" > "$DIR/results/checks.js"
for d in 1 2; do
  "$CH" --headless=new --disable-gpu --hide-scrollbars --force-device-scale-factor=$d \
    --window-size=1200,7600 --virtual-time-budget=8000 \
    --screenshot="$DIR/pictures/options_${d}x.png" "$BASE/OPTIONS.html" 2>/dev/null
done
echo "done: $(wc -c < "$DIR/results/checks.json") bytes of results"

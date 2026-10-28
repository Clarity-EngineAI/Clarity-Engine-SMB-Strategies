#!/bin/zsh
# F6, finding 6.5. Draw the three small favicon PNGs. Needs a local server at 01_Brand_System/Current:  python3 -m http.server 18309 --bind 127.0.0.1
set -e
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --disable-gpu --virtual-time-budget=60000 \
  --dump-dom "http://127.0.0.1:18309/LOGO_BRAND_KIT/MASTER_FILES/scripts/make_favicon_small.html" 2>/dev/null \
  | sed -n 's/.*<pre id="out">\(.*\)<\/pre>.*/\1/p' | sed 's/&quot;/"/g;s/&amp;/\&/g' \
  | ROOT="$ROOT" python3 -c '
import base64, json, os, sys
files = json.load(sys.stdin)
for name, url in files.items():
    open(os.path.join(os.environ["ROOT"], name), "wb").write(base64.b64decode(url.split(",", 1)[1]))
print("wrote", len(files), "png files")'

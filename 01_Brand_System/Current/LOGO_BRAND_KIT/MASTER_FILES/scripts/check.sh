#!/bin/zsh
# CE-S307 Stage 3. Run check.html over every master PNG and favicon PNG. Same server as render.sh.
set -e
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT"
print -rl -- png/*.png favicon/*.png | python3 -c 'import sys,json;print(json.dumps([l.strip() for l in sys.stdin]))' > scripts/files.json
"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --disable-gpu --virtual-time-budget=60000 \
  --dump-dom "http://127.0.0.1:18309/LOGO_BRAND_KIT/MASTER_FILES/scripts/check.html" 2>/dev/null \
  | sed -n 's/.*<pre id="out">\(.*\)<\/pre>.*/\1/p' | sed 's/&quot;/"/g;s/&amp;/\&/g' > scripts/check_results.json
python3 -c 'import json;r=json.load(open("scripts/check_results.json"));print("checked",r["total"],"failed",r["failed"])'

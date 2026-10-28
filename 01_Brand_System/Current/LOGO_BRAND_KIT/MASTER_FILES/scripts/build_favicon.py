"""CE-S307 Stage 3. Make favicon.svg (square, white in dark mode) and favicon.ico (16, 32, 48 PNGs).
Run after render.sh."""
import struct
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
# favicon.svg is now made by build_favicon_small.py (F6, finding 6.5): a simpler 10-ray mark that stays readable at 16 px.

pngs = [(s, (ROOT / f"favicon/favicon-{s}.png").read_bytes()) for s in (16, 32, 48)]
head = struct.pack("<HHH", 0, 1, len(pngs))
offset = 6 + 16 * len(pngs)
entries, data = b"", b""
for s, p in pngs:
    entries += struct.pack("<BBBBHHII", s, s, 0, 0, 1, 32, len(p), offset + len(data))
    data += p
(ROOT / "favicon/favicon.ico").write_bytes(head + entries + data)
print("favicon.ico written")

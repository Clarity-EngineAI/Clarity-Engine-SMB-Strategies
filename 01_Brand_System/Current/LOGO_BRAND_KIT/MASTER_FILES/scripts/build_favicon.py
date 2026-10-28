"""CE-S307 Stage 3. Make favicon.svg (square, white in dark mode) and favicon.ico (16, 32, 48 PNGs).
Run after render.sh."""
import re
import struct
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
src = (ROOT / "svg/ce-mark-black.svg").read_text()
inner = re.search(r"(<g .*</g>)", src, re.S).group(1)
# Square viewBox, mark centred across its 305 width. The approved white version is used in dark mode.
(ROOT / "favicon/favicon.svg").write_text(
    '<svg xmlns="http://www.w3.org/2000/svg" viewBox="-4.5 0 314 314">'
    "<style>@media (prefers-color-scheme: dark){path{fill:#FFFFFF}}</style>\n" + inner + "\n</svg>\n")

pngs = [(s, (ROOT / f"favicon/favicon-{s}.png").read_bytes()) for s in (16, 32, 48)]
head = struct.pack("<HHH", 0, 1, len(pngs))
offset = 6 + 16 * len(pngs)
entries, data = b"", b""
for s, p in pngs:
    entries += struct.pack("<BBBBHHII", s, s, 0, 0, 1, 32, len(p), offset + len(data))
    data += p
(ROOT / "favicon/favicon.ico").write_bytes(head + entries + data)
print("favicon.svg and favicon.ico written")

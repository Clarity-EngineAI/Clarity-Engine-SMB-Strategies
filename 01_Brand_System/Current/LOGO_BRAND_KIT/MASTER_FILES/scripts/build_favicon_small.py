"""F6, finding 6.5. A simpler mark for 16 to 48 px: 10 thick rays instead of 30 thin ones, same disc, hole and side dot.
Writes favicon/favicon-small.svg (source) and favicon/favicon.svg (browsers use it at 16 px, white in dark mode).
The 16, 32 and 48 px PNGs are then drawn by scripts/make_favicon_small.html on a white rounded square.
Run first, then scripts/render_favicon_small.sh, then build_favicon.py (for the ICO)."""
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
C = 50.0
N, GAP, WIDTH, R0, R1 = 10, 24.0, 17.0, 29.0, 49.5
pitch = (360 - 2 * GAP) / N

def pt(r, a):
    t = math.radians(a)
    return C + r * math.cos(t), C + r * math.sin(t)

def f(x):
    return f"{x:.2f}".rstrip("0").rstrip(".")

paths = []
for i in range(N):
    mid = GAP + pitch * (i + 0.5)
    a0, a1 = mid - WIDTH / 2, mid + WIDTH / 2
    p = [pt(R1, a0), pt(R1, a1), pt(R0, a1), pt(R0, a0)]
    d = (f"M{f(p[0][0])} {f(p[0][1])}A{R1} {R1} 0 0 1 {f(p[1][0])} {f(p[1][1])}"
         f"L{f(p[2][0])} {f(p[2][1])}A{R0} {R0} 0 0 0 {f(p[3][0])} {f(p[3][1])}Z")
    paths.append(f'<path d="{d}"/>')
disc = f'<path fill-rule="evenodd" d="M{C-21.5} {C}a21.5 21.5 0 1 0 43 0a21.5 21.5 0 1 0-43 0ZM{C-5.5} {C}a5.5 5.5 0 1 0 11 0a5.5 5.5 0 1 0-11 0Z"/>'
dot = '<circle cx="86" cy="50" r="4.6"/>'
body = "".join(paths) + disc + dot
(ROOT / "favicon/favicon-small.svg").write_text(
    f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100"><g fill="#000000">{body}</g></svg>\n')
(ROOT / "favicon/favicon.svg").write_text(
    '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100"><style>@media (prefers-color-scheme: dark){g{fill:#FFFFFF}}</style>'
    f'<g fill="#000000">{body}</g></svg>\n')
print("favicon-small.svg and favicon.svg written")

"""CE-S307 Stage 3. Build the master logo SVGs.

Mark: the approved SOURCE_VECTOR paths, copied unchanged (D-MARKMASTER-307-9d2c).
Name: "Clarity Engine" in PP Neue Gstaad Regular, Title case, converted to outlines
with the font's own kerning (GPOS) and -0.01em tracking, as Brad saw it on ALL_FONTS.html.

Lockup proportions match that page: name size 0.46 x mark height, gap 0.28 x mark height,
cap height centred on the mark (the page's line-height 1 centring works out to exactly this).

Run with a Python that has fontTools:  python build_svg.py
"""
import re
from pathlib import Path

from fontTools.pens.boundsPen import ControlBoundsPen
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.svgLib.path import parse_path
from fontTools.ttLib import TTFont

HERE = Path(__file__).resolve().parent
KIT = HERE.parent.parent
CURRENT = KIT.parent
OUT = HERE.parent / "svg"
FONT = CURRENT / "fonts-local/Neue Gstaad - NEWLY ADDED/otf/PPNeueGstaad-Regular.otf"
MARK_SRC = {"black": KIT / "SOURCE_VECTOR/ce-logomark-black-rotated.svg",
            "white": KIT / "SOURCE_VECTOR/ce-logomark-white-rotated.svg"}
FILL = {"black": "#000000", "white": "#FFFFFF"}

NAME = "Clarity Engine"
NAME_SIZE = 0.46   # x mark height
GAP = 0.28         # x mark height
TRACKING = -0.01   # em

NOTICE = ("NOT SAFE TO USE until the PP Neue Gstaad Logo Licence is settled. "
          "CE-S307-LOGOKIT-20261028-9d2c, Review.")


def read_mark(path):
    text = path.read_text()
    w, h = map(float, re.search(r'viewBox="0 0 ([\d.]+) ([\d.]+)"', text).groups())
    inner = re.search(r"(<g .*</g>)", text, re.S).group(1)
    return w, h, inner, text


def mark_bounds(inner, h):
    # Source group is translate(0 h) rotate(-90): (x, y) -> (y, h - x).
    pen = ControlBoundsPen(None)
    for d in re.findall(r' d="([^"]+)"', inner):
        parse_path(d, pen)
    x0, y0, x1, y1 = pen.bounds
    return y0, h - x1, y1, h - x0


def pair_kern(gpos, left, right):
    total = 0
    for idx in (0, 1):  # the two 'kern' lookups
        for ext in gpos.LookupList.Lookup[idx].SubTable:
            st = ext.ExtSubTable
            if left not in st.Coverage.glyphs:
                continue
            if st.Format == 1:
                ps = st.PairSet[st.Coverage.glyphs.index(left)]
                rec = next((r for r in ps.PairValueRecord if r.SecondGlyph == right), None)
                if rec is None:
                    continue
                total += getattr(rec.Value1, "XAdvance", 0) or 0
            else:
                c1 = st.ClassDef1.classDefs.get(left, 0)
                c2 = st.ClassDef2.classDefs.get(right, 0)
                total += getattr(st.Class1Record[c1].Class2Record[c2].Value1, "XAdvance", 0) or 0
            break
    return total


def layout(font):
    """x position of each glyph in font units, after kerning and tracking."""
    cmap = font.getBestCmap()
    hmtx = font["hmtx"]
    gpos = font["GPOS"].table
    upm = font["head"].unitsPerEm
    glyphs = [cmap[ord(c)] for c in NAME]
    xs, x = [], 0.0
    for i, g in enumerate(glyphs):
        xs.append(x)
        x += hmtx[g][0]
        if i < len(glyphs) - 1:
            x += pair_kern(gpos, g, glyphs[i + 1]) + TRACKING * upm
    return glyphs, xs


def name_paths(font):
    """Path d for NAME (font units, baseline y=0, y down) and its ink bounds (y up)."""
    gs = font.getGlyphSet()
    glyphs, xs = layout(font)
    pen, bpen = SVGPathPen(gs), ControlBoundsPen(gs)
    for g, x in zip(glyphs, xs):
        gs[g].draw(TransformPen(pen, (1, 0, 0, -1, x, 0)))
        gs[g].draw(TransformPen(bpen, (1, 0, 0, 1, x, 0)))
    return pen.getCommands(), bpen.bounds


def fmt(v):
    return f"{v:.3f}".rstrip("0").rstrip(".")


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    font = TTFont(FONT)
    upm = font["head"].unitsPerEm
    cap = font["OS/2"].sCapHeight
    d, (nx0, ny0, nx1, ny1) = name_paths(font)
    report = []
    for colour, src in MARK_SRC.items():
        mw, mh, inner, raw = read_mark(src)
        bx0, by0, bx1, by1 = mark_bounds(inner, mh)
        report.append(f"mark {colour}: viewBox {fmt(mw)}x{fmt(mh)}, "
                      f"ink {fmt(bx0)},{fmt(by0)} to {fmt(bx1)},{fmt(by1)}")
        # Mark alone: the source file, unchanged apart from a title and a notice comment.
        mark_svg = raw.replace(">", f"><title>Clarity Engine</title><!-- {NOTICE} -->", 1)
        (OUT / f"ce-mark-{colour}.svg").write_text(mark_svg)

        # Lockup, in mark units (mark height = mh).
        scale = NAME_SIZE * mh / upm
        gap = GAP * mh
        tx = mw + gap - nx0 * scale              # first letter's left ink edge sits at mark edge + gap
        baseline = mh / 2 + cap * scale / 2      # cap height centred on the mark
        width = tx + nx1 * scale
        top, bottom = baseline - ny1 * scale, baseline - ny0 * scale
        if top < 0 or bottom > mh:
            report.append(f"lockup {colour}: name reaches outside mark height ({fmt(top)} to {fmt(bottom)})")
        W = int(-(-width // 1))  # round up to a whole unit so nothing clips
        lock = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{fmt(mh)}" '
                f'viewBox="0 0 {W} {fmt(mh)}"><title>Clarity Engine</title><!-- {NOTICE} -->\n'
                f"{inner}\n"
                f'<path transform="translate({fmt(tx)} {fmt(baseline)}) scale({scale:.6f})" '
                f'fill="{FILL[colour]}" d="{d}"/>\n</svg>\n')
        (OUT / f"ce-lockup-{colour}.svg").write_text(lock)
        report.append(f"lockup {colour}: viewBox {W}x{fmt(mh)}, name ink x {fmt(tx + nx0 * scale)} to "
                      f"{fmt(width)}, y {fmt(top)} to {fmt(bottom)}, cap top {fmt(baseline - cap * scale)}, "
                      f"baseline {fmt(baseline)}")
    (OUT / "BUILD_REPORT.txt").write_text("\n".join(report) + "\n")
    print("\n".join(report))


if __name__ == "__main__":
    main()

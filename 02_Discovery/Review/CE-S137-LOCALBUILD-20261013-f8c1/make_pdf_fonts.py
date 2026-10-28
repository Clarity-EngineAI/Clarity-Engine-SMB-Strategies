"""Make the PDF-ready copies of the brand fonts, for this Mac only.

The report maker (ReportLab) cannot read the brand fonts in their original form. This writes
same-design copies into .venv/fonts/. They stay inside the private .venv folder, which is not
saved to GitHub and not given to anyone. Run by SET_UP_PYTHON.command.
"""
import sys
from pathlib import Path

from fontTools.pens.cu2quPen import Cu2QuPen
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.ttLib import TTFont, newTable

NEEDED = ["PPNeueMontreal-Regular", "PPNeueMontreal-Medium", "PPFrama-Regular"]


def to_truetype(font):
    order = font.getGlyphOrder()
    font["loca"] = newTable("loca")
    font["glyf"] = glyf = newTable("glyf")
    glyf.glyphOrder = order
    glyphs = font.getGlyphSet()
    glyf.glyphs = {}
    for name in order:
        pen = TTGlyphPen(glyphs)
        glyphs[name].draw(Cu2QuPen(pen, 1.0, reverse_direction=True))
        glyf.glyphs[name] = pen.glyph()
    del font["CFF "]
    if "VORG" in font:
        del font["VORG"]
    glyf.compile(font)
    for name, glyph in glyf.glyphs.items():
        if hasattr(glyph, "xMin"):
            font["hmtx"][name] = (font["hmtx"][name][0], glyph.xMin)
    font["maxp"] = maxp = newTable("maxp")
    maxp.tableVersion = 0x00010000
    maxp.maxZones = 1
    maxp.maxTwilightPoints = maxp.maxStorage = maxp.maxFunctionDefs = maxp.maxInstructionDefs = 0
    maxp.maxStackElements = maxp.maxSizeOfInstructions = 0
    maxp.maxComponentElements = max((len(getattr(g, "components", [])) for g in glyf.glyphs.values()), default=0)
    maxp.compile(font)
    post = font["post"]
    post.formatType = 2.0
    post.extraNames = []
    post.mapping = {}
    post.glyphOrder = order
    font.sfntVersion = "\000\001\000\000"


def main(source, target):
    source, target = Path(source), Path(target)
    target.mkdir(parents=True, exist_ok=True)
    for name in NEEDED:
        original = source / (name + ".otf")
        if not original.is_file():
            print("Brand font not found:", original)
            return 1
        font = TTFont(str(original))
        to_truetype(font)
        font.save(str(target / (name + ".ttf")))
        print("Made", name + ".ttf")
    return 0


if __name__ == "__main__":
    sys.exit(main(*sys.argv[1:3]))

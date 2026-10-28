"""Build the Clarity Engine icon files from the untouched Lucide originals.
Run: python3 ICONS/build_icons.py   (from LOGO_BRAND_KIT)
CE-S307-LOGOKIT-20261028-9d2c, Stage 5 Part B1. Status: Review.

Reads ICONS/lucide/<name>.svg (Lucide 1.56.0, ISC), changes only the stroke width to 1.75,
writes ICONS/svg/ce-icon-<ce name>.svg and one sprite ICONS/ce-icons.svg for web pages.
Prints the contrast of each allowed icon colour on each ground (WCAG 1.4.11 needs 3:1).
"""
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
STROKE = "1.75"

# Clarity Engine name -> Lucide name. Order is the order on the Icons page and in the register.
ICONS = [
    ("setup", "settings"), ("done", "circle-check"), ("checklist", "list-checks"),
    ("team", "users"), ("person", "user"), ("email", "mail"),
    ("date", "calendar"), ("time", "clock"), ("document", "file-text"),
    ("writing", "pen-line"), ("chat", "message-circle"), ("tip", "lightbulb"),
    ("learning", "graduation-cap"), ("private", "lock"), ("safety-check", "shield-check"),
    ("sign-in", "key-round"), ("help", "circle-help"), ("note", "info"),
    ("take-care", "triangle-alert"), ("find", "search"), ("phone", "phone"),
    ("place", "map-pin"), ("next", "arrow-right"), ("download", "download"),
]

HEADER = "<!-- Clarity Engine icon '{ce}'. From Lucide '{lu}' v1.56.0, ISC licence, (c) Lucide Icons and Contributors (see ICONS/lucide/LICENSE). Changed: stroke width 2 to 1.75. -->\n"


def inner(svg_text):
    body = re.search(r"<svg[^>]*>(.*)</svg>", svg_text, re.S).group(1)
    return "\n".join(line.strip() for line in body.strip().splitlines())


def lum(hexc):
    def ch(v):
        v /= 255
        return v / 12.92 if v <= 0.03928 else ((v + 0.055) / 1.055) ** 2.4
    r, g, b = (int(hexc[i:i + 2], 16) for i in (1, 3, 5))
    return 0.2126 * ch(r) + 0.7152 * ch(g) + 0.0722 * ch(b)


def ratio(a, b):
    la, lb = sorted((lum(a), lum(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


def main():
    out = HERE / "svg"
    out.mkdir(exist_ok=True)
    symbols = []
    for ce, lu in ICONS:
        body = inner((HERE / "lucide" / f"{lu}.svg").read_text())
        svg = (HEADER.format(ce=ce, lu=lu)
               + f'<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none" '
               f'stroke="currentColor" stroke-width="{STROKE}" stroke-linecap="round" stroke-linejoin="round">\n{body}\n</svg>\n')
        (out / f"ce-icon-{ce}.svg").write_text(svg)
        symbols.append(f'<symbol id="ce-{ce}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="{STROKE}" '
                       f'stroke-linecap="round" stroke-linejoin="round">\n{body}\n</symbol>')
    sprite = ("<!-- Clarity Engine icon sprite. Built by ICONS/build_icons.py from Lucide v1.56.0, ISC licence, "
              "(c) Lucide Icons and Contributors (see ICONS/lucide/LICENSE). Use: "
              "<svg class=\"ico\" aria-hidden=\"true\"><use href=\"ce-icons.svg#ce-email\"/></svg> -->\n"
              f'<svg xmlns="http://www.w3.org/2000/svg" fill="none" stroke="currentColor" stroke-width="{STROKE}" '
              'stroke-linecap="round" stroke-linejoin="round">\n' + "\n".join(symbols) + "\n</svg>\n")
    (HERE / "ce-icons.svg").write_text(sprite)
    print(f"icons written: {len(ICONS)}")

    pairs = [("Tidal ink", "#051C1F", "White", "#FFFFFF"), ("Tidal ink", "#051C1F", "Chalk", "#F8FAFD"),
             ("Tidal ink", "#051C1F", "Mist", "#EBF1F4"), ("Tidal ink", "#051C1F", "Foam", "#D7F4F3"),
             ("Tidal ink", "#051C1F", "Kowhai", "#FCBB20"),
             ("Tide", "#005860", "White", "#FFFFFF"), ("Tide", "#005860", "Chalk", "#F8FAFD"),
             ("Tide", "#005860", "Mist", "#EBF1F4"), ("Tide", "#005860", "Foam", "#D7F4F3"),
             ("Chalk", "#F8FAFD", "Tidal ink", "#051C1F"), ("Chalk", "#F8FAFD", "Tide", "#005860"),
             ("Kowhai (never)", "#FCBB20", "White", "#FFFFFF"), ("Tide (never)", "#005860", "Kowhai", "#FCBB20")]
    for icon, ic, ground, gc in pairs:
        print(f"{icon} on {ground}: {ratio(ic, gc):.2f} to 1")


if __name__ == "__main__":
    main()

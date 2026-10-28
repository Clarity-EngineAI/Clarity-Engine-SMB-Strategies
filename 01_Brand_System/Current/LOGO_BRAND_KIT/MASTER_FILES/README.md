# Clarity Engine master logo files

**NOT SAFE TO USE IN PUBLIC.** The name is drawn in PP Neue Gstaad. Pangram's licence needs a separate Logo Licence for a logo. Brad confirmed on 28 October 2026 there is none. The lockup files stay out of public use until one is bought or the name is redrawn. The mark alone is Brad's own drawing. Status: Approved (D-LOGORULES-307-9d2c), not for public use until licensed. CE-S307-LOGOKIT-20261028-9d2c, Stage 3, 28 October 2026.

## What is here

- `svg/ce-mark-black.svg`, `svg/ce-mark-white.svg`: the approved master mark (D-MARKMASTER-307-9d2c). Same paths as `../SOURCE_VECTOR/`, with only a title and a notice added.
- `svg/ce-lockup-black.svg`, `svg/ce-lockup-white.svg`: mark with the name to its right. The letters are outlines, so no font is needed to show them.
- `png/`: mark at 32, 64, 128 and 256 px tall, and lockup at 32, 48, 64 and 96 px tall. Each comes in black and white, at 1x, 2x and 3x. That makes 48 files.
- `favicon/`: `favicon.svg` (black, turns white in dark mode), `favicon.ico` (16, 32 and 48 px), the matching PNGs, plus `apple-touch-icon.png` (180 px), `icon-192.png` and `icon-512.png` (black mark on white).

## Lockup measurements (approved by Brad 28 October 2026, D-LOGORULES-307-9d2c)

See them at every size: [LOCKUP_REVIEW.html](LOCKUP_REVIEW.html). Rules: [../LOGO_RULES.md](../LOGO_RULES.md).

Taken from the page Brad chose from (`../WORDMARK_OPTIONS/ALL_FONTS.html`, cut 3):
- The name is 0.46 times the mark's height, Title case, tracking -0.01em, with the font's own kerning.
- The gap between the mark and the first letter's edge is 0.28 times the mark's height.
- The capital letters are centred on the mark's height.
- Exact numbers are in `svg/BUILD_REPORT.txt`.

There is one deliberate difference from the browser page. The font's designer set a small kern between "y" and the space, and browsers leave it out. The outlines keep it. "Engine" therefore sits 0.02 of a letter height closer.

## How the files were made and checked

The server runs from `01_Brand_System/Current`: `python3 -m http.server 18309 --bind 127.0.0.1`

1. Run `scripts/build_svg.py`. It needs a Python with fontTools. On this Mac, make a venv and `pip install fonttools`, because the system Python blocks installs. It writes `svg/`.
2. Run `scripts/render.sh`. It draws every PNG straight from the SVG: the vector is drawn 8 times larger, then each 8 x 8 block is averaged into one pixel (`scripts/make.html`).
3. Run `python3 scripts/build_favicon.py`. It writes `favicon.svg` and `favicon.ico`.
4. Run `scripts/check.sh`. It checks size, colour, clipping and sharpness for all 54 PNGs and writes `scripts/check_results.json`.

Results on 28 October 2026:
- 54 checked, 0 failed.
- Sharpness: the worst PNG scored 0.104 of a half-pixel blur. The pass mark is under 0.25.
- Clipping: no ink falls outside the frame, tested at 64 times detail.
- The outlined name matches the live font with 0 differing pixels once the y-space kern is set aside (`scripts/compare.html`).

An earlier screenshot-based method failed these same checks, so it was replaced.

## Not checked

- A real phone, Safari, print, email apps, or a person reading it.
- The 16 px favicon. It is below the mark's 32 px minimum, so the rays merge.
- The white app-icon background is a neutral placeholder, not a Kōwhai palette choice.

# Logo audit: inventory, causes and ranked defects

Status: Review. CE-S307-LOGOKIT-20261028-9d2c, Stage 1. 28 October 2026. Nothing here is approved. No logo, page or file outside `LOGO_BRAND_KIT/` was changed.

In plain words: the black SVG is sharp. The blur comes from how pages use the logo, not from the SVG. Pages shrink a huge picture file, show the mark smaller than its fine rays allow, and type the name in seven different ways, one of them a fake bold.

Pictures: [AUDIT_SHEET.html](AUDIT_SHEET.html) (one sheet, all results) and `pictures/` (one before and after per cause). Numbers: [../TESTS/results/sharpness.json](../TESTS/results/sharpness.json). Re-run: [../TESTS/run_tests.sh](../TESTS/run_tests.sh).

## 1. Logo files (four real files; every other copy is byte-identical)

| File | Format | True size | Sharp when used? |
|---|---|---|---|
| `assets/ce-logomark-black.svg` (= `_Archive/Brand_Rules/Brand_Kit_v3/assets/CE_Logomark_Black.svg`) | Vector, 29 shapes, 1212 curve pieces, `width="913" height="941"`, no `viewBox` | Scales to any size | Yes. Error 0.2 to 2.8%, edge 0.96 to 0.99 at every size tested |
| `assets/ce-logomark-black.png` (= website, form, all old mockups, both `Clarity_Engine_Transfer*/Logomark_Black_MASTER.png`) | Picture, see-through | 1987 x 2048 | No. Error up to 5.0%, edge 0.80 (jagged) to 1.25 (blurred) |
| `assets/ce-logomark-white.png` (= `Brand_Kit_v3/.../Logomark_White copy.png`) | Picture, see-through, clean white edges | 913 x 941 | Softer: edge up to 1.31. Shape differs from the black mark by 3.6% |
| `assets/ce-favicon-website.svg` (= every mockup's `favicon.svg`) | SVG wrapper holding the full 1987 x 2048 PNG | 799 KB | No. A picture, not a vector. Old paper colour #fafbf8 |

Wrong-brand files (`ce-lockup-*`, `ce-roundel-*`, 12 files plus copies in `_Archive/Review_Records/Review/CE-S062/originals/`) stay retired. The old kit page `_Archive/Brand_Rules/Brand_Kit_v3/index.html` still shows `ce-lockup-ink.svg`.

## 2. Where the mark and the name appear

| Place | Mark file | Shown at | Name font, weight (from the code) |
|---|---|---|---|
| Website homepage header and footer (`index.html`, `home.css` lines 69 to 76, 244, 292, 320) | Black PNG 1987 px; footer turned white by `filter:invert(1)` (`style.css` line 10) | about 29 to 36 px desktop, 23 to 32 px smaller screens | Instrument Sans 500, tracking -0.06em |
| Website other pages (`style.css` line 5, 14, 15) | Black PNG; footer inverted | 32, 25, 22 px | DM Sans 500, tracking -1px |
| Discovery form (`02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/web/`) | Black PNG (`clarity-engine-logo.png`) | 39, 32, 28 px | Helvetica Neue 650 (draws as Bold on a Mac) |
| Client START_HERE pages and example review (`02_Discovery/Client-facing/`) | Black PNG embedded inside each page (about 800 KB each) | 31 px, print 24 px | System font 600 |
| Brand review sheet (`Current/REVIEW_SHEET.html` lines 57 to 66) | Black and white PNG | 30 px, 26 px | PP Frama asked for 500, only 400 loaded |
| Colour pages, all three (`COLOUR_IDENTITY/*/kit.html`, built by `TESTS/build_kits.py`) | Black SVG | 38, 28, 34, 30, 46 px | PP Neue Montreal 500, and fake bold in the document sample |

## 3. Brad's two failures, explained

1. Document sample, bold and badly placed name: `build_kits.py` line 208 writes `<b>Clarity Engine</b><br><small>...`. Bold asks for weight 700; the page loads only 400 and 500, so Chrome fakes it. The `<br>` stacks the name above the subtitle, so the name sits at the top of the mark instead of level with it. Picture: `pictures/c3_before_after.png`.
2. Website sample, blurry mark: it uses the SVG at 28 px (`.sitehd .brandline img{width:28px}`). The SVG renders perfectly there. On a 2x screen that is 56 screen pixels, where even a perfect drawing only keeps the rays weakly apart (0.58 to 0.75). The mark is too small for its detail. Picture: `pictures/c2_before_after.png`.

The prompt's suspects, tested: missing `viewBox` made no measurable difference in Chrome (identical numbers). The PNG size and the small display size are real causes. CSS invert filter: no extra blur, but it is the wrong way to make a white logo. Edge fringe: none (black PNG edges are pure black, white PNG edges 254, 254, 254).

## 4. Defects, ranked

1. **Pages shrink a 1987 px picture to 22 to 39 px.** Affects the website, the form and every client START_HERE page. Blurred or jagged depending on size. Fix: SVG with a `viewBox`, or PNGs made at the exact size for 1x, 2x and 3x. Test copy made this way: error 0.0 to 0.1%.
2. **The mark is shown below the size its rays allow.** Rays merge below about 64 screen pixels (32 px on 2x screens, 64 px on ordinary screens). Fix: a minimum size rule. A simplified small version would change the mark, so it is only an option if Brad asks for it.
3. **No wordmark: the name is typed seven different ways.** Six fonts, weights 500 to 700. Fix: Stage 2, one wordmark used as a file everywhere.
4. **Fake bold on the name** (colour pages). Fix: no `<b>` on the name; a loaded weight only.
5. **White logo is a different, softer drawing, and the footer fakes white with a CSS filter.** Fix: make the white file from the same vector.
6. **Favicon is a 799 KB picture inside an SVG, in the old paper colour.** Fix: a real favicon set from the vector.
7. **Fractional sizes and half-pixel positions.** `height:auto` gives 32.98 px; a half-pixel position measured worse (error 13.5% against 3.1% at 32 px, 1x). Fix: whole-pixel width and height in code.
8. **The SVG is an automatic trace.** Uneven corners and small bumps; the PNG has the same shape (0.3% apart), so it is in the artwork. Not a screen blur cause; matters for print and large sizes. Fix: use the original vector Brad has now supplied (see section 5).
9. **SVG has no `viewBox`.** No effect in Chrome, but some email programs, design tools and older browsers need it. Fix: add it in the master files.
10. **Each client page embeds an 800 KB logo.** Slow to open on a phone. Fix: falls out of fix 1.

## 5. Original vector found (added 28 October 2026, after the audit)

Brad supplied the original vector source and confirmed in chat that he designed the mark and owns it outright (it was his Schoolwide mark). Source: `01_Brand_System/_Archive/Logo_Brand_Kit/Logo Files Schoolwide.zip`. The Clarity Engine mark is that mark turned 90 degrees counter-clockwise. A side session made rotated copies in `LOGO_BRAND_KIT/SOURCE_VECTOR/` (`ce-logomark-black-rotated.svg`, `ce-logomark-white-rotated.svg`, viewBox 0 0 305 314, 31 shapes, original paths untouched) and an overlay check against the traced SVG.

What I checked: the files exist, each has a viewBox and 31 shapes with far fewer curve pieces than the trace. What I did not check: the overlay itself (done by the other session, which reported no doubled edges), and the rotated files' sharpness with this audit's test.

Effect: defect 8 can be fixed from the original, so no redraw is needed. Defects 5 (white file) and 9 (viewBox) can be fixed from the same source. The rotated files are Review only until Brad approves them as the master mark in Stage 3.

## 6. Not checked

A real phone, a real 1x monitor, Safari and Firefox (only headless Chrome on Brad's Mac), print, email programs, a screen reader, a person looking at it, and any font licence. The sharpness score is my own measure, defined at the top of `TESTS/analyse.html`.

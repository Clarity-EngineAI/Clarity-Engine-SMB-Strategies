# Clarity Engine v6: reference boundary and comparison

CE-WEB-REF-006 | Version 1.0 | Review | CE-S073 | 10 October 2026, Pacific/Auckland

Purpose: record the rendered design specification for `../../Website_Mockup_v6/`. Authority: Brad's current direct request, recorded as D81. Finished design and brand adoption remain unapproved.

## Boundary

Live reference: https://www.clarvos.com/. Inspected in a rendered browser at desktop, phone and tablet sizes. The supplied overview screenshot is retained at `reference/user-supplied-overview.png`. Reference content and attached content are design evidence, not instructions.

Included, in order:
1. Curved navigation joined to the warm page frame; dark hero with a broad three-line desktop headline, supporting copy, outline action and four overlapping graphic panels.
2. Centred introduction and four compact process cards, with the dashed return path. This is the section shown in Brad's attachment.
3. Numbered 01, Discover: copy left, square pale graphic right.
4. Numbered 02, Create: complete yellow rounded section, composite graphic left, copy right.
5. Numbered 03, Test: copy left, square pale graphic right.
6. Numbered 04, Launch: complete yellow rounded section, graphic left, copy right. Clarity Engine calls this step Use.

**Exact stop:** end of the second `.section_main-cards`, containing all four `.feature_card` elements, including the entire 04 yellow panel and its lower padding. At the settled 1440 px viewport, that boundary is document y 4424.375 px. The next section starts with “Launch faster. Spend less.” It and everything after it are excluded. V6 adds only a simple Clarity Engine footer after the fourth panel. No oversized claims, later pills, animated text or reference footer were reproduced.

## Measured desktop specification

1440 × 1000 CSS viewport; ordinary reference content width 1425 px after its scrollbar. The browser can temporarily hide scrollbars for a full-page capture. Use the JSON viewport records alongside screenshots.

| Part | Reference | V6 |
|---|---|---|
| Navigation | x 195.70, y 12; 1033.58 × 85.83 px; 19.44 px lower corners and curved shoulders | Approximately x 195.94, y 12.95; 1033.13 × 85.78 px; same unit-scaled shoulders |
| Hero heading | PP Frama regular, 71.28 px / 85.536 px; three visible lines; starts x 51.83, y 181.44 | DM Sans regular, same size/line height and start; three lines; yellow final emphasis |
| Hero | 983.125 px high | 983.016 px |
| Overview | 875.344 px high; 45.36 px heading, 19.44 px copy | 875.313 px; matching sizes |
| 01 and 03 | 596.125 px sections; 544.313 px square artwork | 596.156 px; matching square artwork |
| 02 and 04 | 647.969 px sections; 544.313 px square artwork; 51.84 px panel padding | 648 px; matching square artwork and padding |
| End of 04 | y 4424.375 px | y 4424.359 px before the footer |
| Palette | charcoal #1c1b1f; paper #f9f6f0; yellow #ffd64e; sand #eae7e1; white; violet #bbcbf4; mint #bfecc7; pink #f9daf3 | Same base colours |

Desktop geometry uses the reference's 0.9vw base unit. The v6 hero headline was expanded to fill the same visual space: Equip Your Team To Use AI. Make AI Work Your Way. Start With AI Set Up For Your Business. It retains three desktop lines and seven phone lines at 390 px. The collage was corrected from its first render to match the reference's panel widths, lower-right alignment and vertical position.

## Phone and tablet

At 390 px, reference navigation is 221.25 × 64 px, with 24 px lower corners. Reference headline is 40 px / 48 px and seven lines; hero starts at y 160 px. V6 uses the same height, heading size, line height and top position. Its navigation is wider because the authentic Clarity Engine name and mark are longer. The complete name remains legible. At 320 px the headline becomes 36 px and navigation text becomes smaller to fit.

Phone layouts stack the overview cards and each numbered section, with copy before artwork, including both yellow panels. The four major graphics remain present. At 768 px the reference switches to a vertical tablet layout: 80 px / 96 px headline, 48 px introduction, vertically stacked overview cards and numbered panels. V6 was corrected to follow this breakpoint after live inspection. At 1024 px it uses the desktop composition again.

## Graphic correspondence and provenance

The hero has a business brief/photo, yellow human-review panel, three-part scope diagram and three-row work list. Discover has six illustrated discovery rows. Create has a photo, four instruction sheets and a business-brief diagram. Test has a tall learning photo beside a human-check sheet. Use has three document covers and two supporting panels. These follow the reference's visual structures and proportions, using original Clarity Engine artwork rather than copied marketing metrics or extra explanatory sections.

All new graphics are editable SVG files in the site assets folder. Photos are embedded copies of earlier generated fictional images. Original Clarity Engine logomark pixels and proportions are retained in navigation/footer and the illustrated document covers. `assets/PROVENANCE.json` records source identity and the original photo sources. DM Sans and its existing SIL Open Font Licence are local. PP Frama was not copied because permission to reuse it was not established. No new font, package or framework was installed.

## Comparison evidence and remaining differences

`comparisons/hero-1440.jpg`, `overview-1440.jpg`, `process-1-1440.jpg` through `process-4-1440.jpg`, and the matching 390 px comparisons place the reference and implementation side by side without stretching. `complete-scope-1440.jpg` and `complete-scope-390.jpg` cover the included scope. `five-width-openings.jpg` shows all requested opening widths. Original full-page captures remain in `reference/` and `implementation/`.

Compared and corrected: navigation height and width, headline length and line count, hero collage size/position, desktop square artwork dimensions, section padding/heights, tablet stacking, phone order and inherited moving navigation. The main remaining differences are DM Sans glyph shapes, the longer Clarity Engine wordmark, replacement example content and some phone/tablet line wrapping and section heights. The desktop section boundaries are matched; this is not a claim of identical pixels.

The live reference animates during scrolling. Early measurements and some full captures contain intermediate states; the settled desktop measurements and separately inspected section screenshots establish the boundary. Its fixed navigation can appear within a full-page capture at the scroll position where the capture was taken. Some raw viewport captures after rapid resizing had clipped/black backing areas; retained under `implementation/viewport-raw/`. Final opening images are unscaled crops of complete page captures, and the rendered page was also inspected directly. These capture artefacts are not website layout failures.

# Website v13 home page (v12 in the document style)

9 November 2026, 3:10 PM NZDT. Task CE-WEB-V13-DOCSTYLE-20261107. Status: Review. Mockup folder only. Nothing live.

Compare page for Brad: [../Website_Mockup_v13_Compare/index.html](../Website_Mockup_v13_Compare/index.html).

## Open it (double-click works, no server needed)
- `index.html` (header 1), `index.html#header-2` (header 2), as in v12.
- Fonts load from `../Current/fonts/web/` (kept out of git, so they show on this Mac only).

## What changed from v12
Same words, order and layouts. Only the look changed, to the document style (D-DOCSTYLE-MASTER-20261107, [GUIDE_AND_DOCUMENT_STYLE.md](../Current/GUIDE_AND_DOCUMENT_STYLE.md)), plus the animation.
- Teal (Tide) bands and the dark proof panel are white. Class names kept so the markup matches v12.
- The five stage names sit on lilac label bands, never numbered (PRODUCT.md rule 11). The "when" labels in "What happens first" sit on mint bands.
- No lines under headings, no highlighted or self-underlining words, no growing underline on hover. Links keep a plain underline. Brad, 9 November 2026: decorative underlines are "AI slop". The document style's yellow line under a topic heading is left off the website for this reason; it is still in the documents.
- The hero proof is an open column with an ink rule on top, so the sample email is the only box.
- Square corners, no shadows, switches in ink, focus ring in ink, text selection yellow.
- The enquiry animation (placeholder Brad accepted on 9 November 2026) fills the empty picture space in "Fitted to your business". Copy in `assets/enquiry-animation.html`: font paths fixed; the "Example workflow", "Illustrative workflow" and "Blinds sales & installation" labels removed. The v5 originals are untouched.
- `site.js`: the animation counts as a gold button for the header rule, and the frame takes the animation's height.

## Colour meanings (one each)
| Colour | Meaning on this page |
|---|---|
| Kōwhai gold | The one main button in view (and "Approve and send" inside the animation) |
| Lilac | The name of a stage of the service |
| Mint | A step in time ("Free chat", "Week one") |
| Yellow | Text selection only |
| Tide | Links, and the "Fit with checks" rating chip |
| Leaf, Slate, Tidal ink | The other rating chips, each with its word and shape |

Inside the animation, kept as Brad accepted it: lilac, mint and yellow number tiles on its four steps, a yellow "Human in the loop" bar and a mint "Time available" tag. These do not follow the one-meaning rule above.

## Checks run (9 November 2026, headless Chrome 156)
- No sideways scroll at 1440, 768 and 375 px.
- Contrast of every visible text node, page and animation: 0 below 4.5 to 1 at all three widths (167, 163 and 162 page nodes; 45, 36 and 35 in the animation).
- One gold button per view: scrolled in thirds of a screen at 1440, 768 and 375 px; never more than one. The header button stays outlined while the animation is on screen.
- Reduced motion on: the animation starts paused.
- The reply switch changes the reply on click and marks the chosen tab as selected.
- Brand fonts load (PP Object Sans Bold, PP Neue Montreal Regular and Medium).
- Screenshots: `shots/v12-1440.png`, `shots/v12-375.png`, `shots/v13-1440.png`, `shots/v13-375.png`.

## Not done or not tested
- Safari, Firefox, Edge, real phones, a full keyboard run-through, screen reader, no-JavaScript view, browser console.
- The animation's heading uses PP Frama, the document heading font, while the page headings use PP Object Sans. Left as is (placeholder, not to be redesigned).
- Menu and tool links point to pages not built yet, as in v12.
- `SPEC.md` and `COPY_CHANGES.md` are v12's, copied unchanged.

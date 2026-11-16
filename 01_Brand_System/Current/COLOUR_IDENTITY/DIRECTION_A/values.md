# Direction A: Kōwhai values

Task CE-S306-COLOURIDENTITY-20261028-9d2c. Status: Approved, current brand colours (colour decision recorded 29 October 2026, S326). Rewritten 29 October 2026 for the web rule (D-PALETTE-338-5e1b, D-REDOLIST-338-5e1b); step 1 of the palette redo, approved by Brad in chat 29 October 2026 (D-COLOURREC-338-5e1b), with both open points accepted: Tide's 3 percent cap is raised when step 5 builds the home page, and the logo is not placed on a Kōwhai ground. Not yet locked as a versioned standard (step 6). The version before the rewrite is kept in `01_Brand_System/_Archive/Review_Records/Review/CE-S338-PALETTETEST-20261029-5e1b/STEP1_BEFORE_20261029/`.

Updated 9 November 2026, 7:30 PM NZDT (CE-BRANDKIT-V13-20261109): a [website section](#website-from-9-november-2026) is added below. No colour value in this file was changed or removed. For the website it replaces the Tide-section, no-pale-tints and Tide-focus-ring roles in the table; for forms, documents and diagrams the [guide and document style](../../GUIDE_AND_DOCUMENT_STYLE.md) still wins.

**Colour decision.** Direction A, Kōwhai, is the Clarity Engine colour set. Brad approved Direction A in chat during the logo kit work (recorded in the kit README and quoted in audit finding 7.1, `00_Governance/Reviews/CE-S307-LOGOKIT-20261028-9d2c/AUDIT_S7_ACROSS_MEDIA.md`), and on 29 October 2026 confirmed the kit in `01_Brand_System/Current/` as the one current brand (D-ONEBRAND-325-9d2c). The nine colours, their roles, the proportion limits and the gold-for-buttons-only rule below are the rule. Chalk, Mist and Foam are retired (29 October 2026). The older yellow #ffd64e, charcoal #1c1b1f, warm white #f9f6f0 and pale purple #cec8f4 from style guide v1.0 are retired. Directions B and C stay as history.

Hex values are computed from the OKLCH rule in [../TESTS/directions.py](../TESTS/directions.py); test output in [../TESTS/results.txt](../TESTS/results.txt).

Idea: Warm light on a clean white page. The signature is a deep kōwhai gold, the yellow of the native flowering tree, used only for buttons, with sea-teal ink and Tide doing the quiet work. No pale tints anywhere: website, documents and email.

| Name | HEX | RGB | HSL | OKLCH | Role | Rule |
|---|---|---|---|---|---|---|
| White | #FFFFFF | 255 255 255 | 0 0% 100% | 1.000 0.000 90 | The page: website, print, documents and email. Inputs, cards, panels (with a Rule line) | Fixed pure white. |
| Rule | #D0D9DD | 208 217 221 | 198 16% 84% | 0.880 0.011 226 | Lines and dividers (decoration only) | Mist lightness minus 0.075. |
| Tidal ink | #051C1F | 5 28 31 | 187 72% 7% | 0.210 0.030 207 | Text, headings, dark bands | Hue 205, lightness 0.21, chroma 0.03. A deep sea-green black, not neutral black. |
| Slate | #445D60 | 68 93 96 | 186 17% 32% | 0.459 0.030 205 | Supporting text, text-box borders, disabled text | Ink hue, lightness 0.46. |
| Kōwhai | #FCBB20 | 252 187 32 | 42 97% 56% | 0.830 0.165 82 | Buttons only: one Kōwhai button per view. Not a band, a panel, a heading or text | Hue 82 (gold, not lemon at 95+), lightness 0.83, chroma 0.165. Lower and warmer than #ffd64e. |
| Kōwhai pressed | #E5A700 | 229 167 0 | 44 100% 45% | 0.767 0.158 82 | Primary button hover and pressed | Signature lightness minus 0.063. |
| Tide | #005860 | 0 88 96 | 185 100% 19% | 0.420 0.072 205 | Links, secondary actions, focus ring, and whole sections (white text on Tide) | Hue 205, lightness 0.42. |
| Deep red | #8D1B19 | 141 27 25 | 1 70% 33% | 0.420 0.150 27 | Problem: red words plus a 2 px red border plus the word Problem | Hue 27, lightness 0.42. |
| Leaf | #276438 | 39 100 56 | 137 44% 27% | 0.451 0.095 150 | Done: green words plus the word Done | Hue 150, lightness 0.45. |

Colour count: 9. Logo rule: Black mark on white. White mark on Tidal ink and on Tide.

Proportion (upper limits by area): White 78 percent, Tidal ink 12 percent, Kōwhai 7 percent, Tide and states 3 percent. Open for Brad: whole Tide sections (D-HOMEPLAN-335-9d2c) may need a higher Tide limit; not changed here.

One-view rule: one Kōwhai button per view. Never two. No Kōwhai bands, panels or text.

Replacing what the pale tints did:
- Hover and selected row: a Tide line (a 4 px bar on the left for a selected row), not a fill.
- Quiet notice panel: white with a Rule line and a 4 px Tide bar on the left, and its written label.
- Disabled: white with a dashed Slate border and Slate text.
- A panel that must stand out: a whole Tide section with white text, or a Tidal ink band.

Retired colours (29 October 2026). These left every role, in every medium. They stay in history only: Chalk #F8FAFD, Mist #EBF1F4, Foam #D7F4F3. Why: Brad chose a white page with no pale tints (D-HOMEPLAN-335-9d2c, D-REDOLIST-338-5e1b). The pale blue read as a tint, not as white.

Honest cons:
- Gold with dark ink can look like a hazard sign or a trades brand if used in stripes or big areas. Gold on buttons only, one per view, is what prevents it.
- Without pale tints, documents lose their quiet panel fills. Panels use a Rule line or a Tide band instead.
- Amber is the usual warning colour, so Warning cannot have its own colour. The word "Check this" carries it.
- Gold on white is only 1.7 to 1, so it must always be paired with ink. It cannot be a thin line on its own.
- Yellow and gold are common among small brands. The ownable part is the white page and sea-teal ink around it, not the gold alone.

## Website, from 9 November 2026

Decision D-WEBV13-LOOK-20261109 (Brad, chat, 9 November 2026): keep v13's look for the website. The website follows the [guide and document style](../../GUIDE_AND_DOCUMENT_STYLE.md) as shown in the [v13 home page](../../../Website_Mockup_v13_Document_Style/index.html). Values below are taken from v13 [`site.css`](../../../Website_Mockup_v13_Document_Style/site.css), lines 12 to 21 and the rating chips.

| Colour | HEX | What it does on the website |
|---|---|---|
| White | #FFFFFF | Every section, including the ones that were Tide bands in v12. The inside of the sample email. |
| Tidal ink | #051C1F | All text and headings. The 2 px rule above and below lists and above the sample email column. The selected tab of a switch. The focus ring. The footer band (white text and white logo). The "Human only" chip. |
| Slate | #445D60 | Supporting text and notes. The "Use your software" chip. |
| Rule | #D0D9DD | The 1 px line where sections turn, under the header, between list rows and around the sample email. |
| Kōwhai | #FCBB20 | The one main button in view. The header button turns gold only once the first-screen button has scrolled away. The animation's "Approve and send" counts as that view's gold. |
| Kōwhai pressed | #E5A700 | Main button hover. |
| Tide | #005860 | Link text, with a plain underline. The "Fit with checks" chip. Not sections, bands or the focus ring. |
| Lilac | #cec8f4 | The label band that names a stage of the service. Never numbered. |
| Mint | #c5e5cb | The label band for a step in time ("Free chat", "Week one"). |
| Yellow | #ffd64e | Text selection only. No yellow line under headings on the website; documents keep theirs. |
| Leaf | #276438 | The "Good fit" chip. |
| Deep red | #8D1B19 | Not on the v13 home page. Problem keeps its rule above. |

Rules for the website:
1. Each fill keeps one meaning. Lilac names a stage, mint labels a step in time, yellow is selection only.
2. Dark text on every fill, label bands in small capitals. Never white text on lilac, mint or yellow.
3. Fill only the label band. The content beside or under it stays on white.
4. One Kōwhai button per view, as before.
5. Rating chips are white with a 2 px border and text in their colour, plus a shape, so colour never carries the meaning alone.
6. No decorative underlines, highlighter bars or lines under headings (Brad, 9 November 2026). Links keep a plain underline.
7. The animation placeholder keeps its own colours as Brad accepted it (lilac, mint and yellow number tiles, a yellow bar, a mint tag). It does not set the rule for the page.

Retired for the website on 9 November 2026, kept here as history: whole Tide sections with white text, the dark proof panel, the Tide focus ring and the open question about Tide's share for whole sections. The v12 page that used them stays unchanged in `01_Brand_System/_Archive/Website/Website_Mockup_v12/`.

Not measured for v13: the proportion limits above. Checked on 9 November 2026 before the copy changes: no text below 4.5 to 1 at 1440, 768 and 375 px.

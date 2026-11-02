# Direction A: Kōwhai values

Task CE-S306-COLOURIDENTITY-20261028-9d2c. Status: Approved, current brand colours (colour decision recorded 29 October 2026, S326).

**Colour decision.** Direction A, Kōwhai, is the Clarity Engine colour set. Brad approved Direction A in chat during the logo kit work (recorded in the kit README and quoted in audit finding 7.1, `00_Governance/Reviews/CE-S307-LOGOKIT-20261028-9d2c/AUDIT_S7_ACROSS_MEDIA.md`), and on 29 October 2026 confirmed the kit in `01_Brand_System/Current/` as the one current brand (D-ONEBRAND-325-9d2c). The 12 colours, their roles, the proportion limits and the one-kōwhai-moment rule below are the rule. The older yellow #ffd64e, charcoal #1c1b1f, warm white #f9f6f0 and pale purple #cec8f4 from style guide v1.0 are retired. Directions B and C stay as history.

Hex values are computed from the OKLCH rule in [../TESTS/directions.py](../TESTS/directions.py); test output in [../TESTS/results.txt](../TESTS/results.txt).

Idea: Warm light on a cool, clean page. The signature is a deep kōwhai gold, the yellow of the native flowering tree, placed on near-white paper that has no beige in it, with sea-teal ink doing the quiet work.

| Name | HEX | RGB | HSL | OKLCH | Role | Rule |
|---|---|---|---|---|---|---|
| White | #FFFFFF | 255 255 255 | 0 0% 100% | 1.000 0.000 90 | Print page, inputs, white logo text-free zones | Fixed pure white. |
| Chalk | #F8FAFD | 248 250 253 | 216 56% 98% | 0.984 0.005 258 | Web and form page | Near-white, hue 240 (cool). Never hue 60 to 110: that is what turned gold into mud. |
| Mist | #EBF1F4 | 235 241 244 | 200 29% 94% | 0.954 0.008 229 | Quiet fill, hover, selected row | Chalk lightness minus 0.03, hue 225. |
| Rule | #D0D9DD | 208 217 221 | 198 16% 84% | 0.880 0.011 226 | Lines and dividers (decoration only) | Mist lightness minus 0.075. |
| Foam | #D7F4F3 | 215 244 243 | 178 57% 90% | 0.946 0.030 194 | Quiet notice panel (tint of Tide) | Tide hue 195, lightness 0.945, chroma 0.03. |
| Tidal ink | #051C1F | 5 28 31 | 187 72% 7% | 0.210 0.030 207 | Text, headings, dark panels, black logo ground inverse | Hue 205, lightness 0.21, chroma 0.03. A deep sea-green black, not neutral black. |
| Slate | #445D60 | 68 93 96 | 186 17% 32% | 0.459 0.030 205 | Supporting text, text-box borders, disabled text | Ink hue, lightness 0.46. |
| Kōwhai | #FCBB20 | 252 187 32 | 42 97% 56% | 0.830 0.165 82 | The signature: one button, one band, one mark per view | Hue 82 (gold, not lemon at 95+), lightness 0.83, chroma 0.165. Lower and warmer than #ffd64e. |
| Kōwhai pressed | #E5A700 | 229 167 0 | 44 100% 45% | 0.767 0.158 82 | Primary button hover and pressed | Signature lightness minus 0.063. |
| Tide | #005860 | 0 88 96 | 185 100% 19% | 0.420 0.072 205 | Links, secondary actions, focus ring on light | Hue 205, lightness 0.42. |
| Deep red | #8D1B19 | 141 27 25 | 1 70% 33% | 0.420 0.150 27 | Problem: red words plus a 2 px red border plus the word Problem | Hue 27, lightness 0.42. |
| Leaf | #276438 | 39 100 56 | 137 44% 27% | 0.451 0.095 150 | Done: green words plus the word Done | Hue 150, lightness 0.45. |

Colour count: 12. Logo rule: Black mark on white, chalk, mist, foam and Kōwhai. White mark on Tidal ink and on Tide.

Proportion (upper limits by area): Chalk and white 78 percent, Tidal ink 12 percent, Kōwhai 7 percent, Tide, Foam, states 3 percent.

One-view rule: One kōwhai moment per view: one button, or one band. Never two.

Honest cons:
- Gold with dark ink can look like a hazard sign or a trades brand if used in stripes or big areas. The rule of one moment per view is what prevents it.
- Amber is the usual warning colour, so Warning cannot have its own colour. The word "Check this" carries it.
- Gold on white is only 1.7 to 1, so it must always be paired with ink. It cannot be a thin line on its own.
- Yellow and gold are common among small brands. The ownable part is the cool page and sea-teal ink around it, not the gold alone.

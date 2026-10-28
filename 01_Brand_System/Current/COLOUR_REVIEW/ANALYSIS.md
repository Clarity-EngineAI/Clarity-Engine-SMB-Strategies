# Colour review: plain analysis

Task CE-S304-COLOUR-20261028-9d2c. 28 October 2026. Status: DRAFT until Brad decides. Fonts are locked and not part of this. The logo is not touched.

All numbers come from [scripts/palette_tests.py](scripts/palette_tests.py). The full output is in [results.txt](results.txt). Pictures are in [COMPARISON_SHEET.html](COMPARISON_SHEET.html).

## The answer

The main colours are right. Keep charcoal, warm white, white, yellow, mint and pale purple exactly as they are. The faults are small and all in the supporting colours: two supporting greys where one will do, two line colours where one will do, and no written rules for hover, selected, disabled and text-box borders. Fixing those removes two values and adds no new colour.

## 1. Colour theory (OKLCH, a way of measuring colour the way eyes see it)

Hue is the colour family in degrees. Lightness (L) runs 0 black to 1 white. Chroma (C) is how strong the colour is.

| Colour | Hue | Lightness | Chroma |
|---|---|---|---|
| Warm white #f9f6f0, sand, rule | 85 | 0.97, 0.93, 0.86 | under 0.012 |
| Yellow #ffd64e | 92 | 0.888 | 0.155 |
| Mint #c5e5cb | 151 | 0.892 | 0.049 |
| Pale purple #cec8f4 | 291 | 0.852 | 0.061 |
| Charcoal #1c1b1f | 297 | 0.225 | 0.008 |
| Secondary text #55525b | 301 | 0.445 | 0.015 |

What a designer sees:

- **The warm neutrals and the yellow are one family** (hue 85 to 92). That is why the page feels warm and not stark.
- **Charcoal, secondary text and pale purple are one family too** (hue 291 to 301, violet). The charcoal is not a pure black; it leans violet, so it sits naturally beside the purple.
- **Yellow and violet are near opposites** (199 degrees apart). That is the strongest pairing in the set and it is the one the brand already leans on. Mint sits between them as a calm bridge.
- **Strength is well controlled.** Yellow is two to three times stronger than mint or purple. So yellow leads and the pastels support. That is the right order for "one button, quiet everything else".
- **Weak point: yellow, mint and purple are all the same lightness** (0.85 to 0.89). They look flat together and cannot be ranked by brightness. Fine for a calm look. It means they can only be told apart by hue, and hue is the first thing lost in colour blindness and greyscale (section 4).
- **Greys are not all one family.** Website muted #676367 is hue 326 (slightly pink) and the document rule #d5d1d6 is hue 319. Everything else is 85 or 301. These two are the odd ones out.

Does it feel like one agency made it? Yes, once the two odd greys go.

## 2. Roles and grouping

| Group | Colours |
|---|---|
| Brand | Yellow, mint, pale purple |
| Neutral | Charcoal, white, warm white, sand, supporting text, rule |
| Functional | Deep red (problem), amber (focus on light), yellow (focus on charcoal), yellow pressed (hover) |

Redundancy found:

- Two supporting greys: #55525b (documents) and #676367 (website). On coloured panels #676367 fails: 4.21 on yellow, 4.34 on mint, 3.71 on pale purple (needs 4.5). #55525b passes all of them.
- Two line colours: #d5d1d6 (documents) and #d4d0c8 (website). Both are decorative and nearly the same lightness.
- Sand, amber focus and deep red look like extras but each does a job nobody else does. Keep them.

Gaps found:

- **No success or warning colours.** Not needed. Mint already means "done" and yellow already means "check this". Red means "needs fixing". The word on the label carries the meaning, which is also what the colour-blind test demands.
- **No mid-tone accent and no chart colours.** A real gap, but only when charts or data screens exist. Do not add one now. If a chart is ever needed, build it from charcoal, supporting grey and the three fills with direct labels, and treat any new colour as a BS2 decision.

Minimum set that does the job: 12 values. Current has 14.

## 3. Coupling and proportion

The full pairing matrix is in [PALETTE_RECOMMENDED.md](PALETTE_RECOMMENDED.md). In short: charcoal goes on everything. Supporting grey goes on white, warm white, sand and the three fills, but not as small print on pale purple. Yellow, mint and purple never touch each other without a gap of white or warm white (they are 1.03 to 1.17 apart in contrast, so they blur). Yellow is never text.

Proportions (by area) are set per use in the same file. Short version: at least 85 percent neutral, yellow about 10 percent at most, mint and purple together about 5 percent at most.

## 4. Accessibility and reproduction

- **Contrast.** Every charcoal pairing is 10.76 or more. Secondary text on every fill is 4.81 or more. Pale purple at 4.81 is narrow. The white logo mark on charcoal is 17.13. Yellow on charcoal is 12.22, good for the focus ring on dark.
- **Colour-blind (red-blind, green-blind, blue-blind).** Text stays readable in every case (charcoal on fills 10.8 to 12.8). The fills themselves blur: mint and purple are only 5.4 to 10.1 apart, and yellow and purple are only 8.3 apart for blue-blind readers. Deep red is still told from charcoal in all three (14.5 or more apart). Verdict: safe because every panel carries a written label. Never rely on colour alone.
- **Greyscale print.** Yellow and mint become the same grey (distance 0.9, contrast 1.03). Yellow and purple are 4.0 apart, mint and purple 4.9. So a printed "Check this" and "Done" panel look identical. Safe only because of the printed word. Rule: a panel without its label is not allowed.
- **Washed-out projector** (contrast cut by 40 percent): charcoal on every fill falls to about 2.4, still legible as large text but not small print. Supporting text on pale purple falls to 1.65. So on a projector slide use charcoal only on fills, large text.
- **Dark backgrounds.** White and yellow both work on charcoal. Mint and purple fills are not meant for dark pages. Keep them as light panels.
- **Borders.** Decorative lines are 1.40 to 1.54 against the page. That is by design, but they must never be the only thing marking a text box. Text-box borders use supporting grey (7.65 on white).

## 5. Fit

Warm, calm and clear is what the set reads as. It does not look like generic tech: there is no blue, no neon, no gradient. Risks, named honestly:

- **Yellow and charcoal can read as hazard tape or a trades brand.** Warm white and generous space soften it. The risk grows if black and yellow stripes or heavy black blocks are used. Do not.
- **Pale purple is the most common AI-industry colour.** Kept flat, pale and used for "Reference" only, it is not a problem. A purple gradient or glow would be.
- **Pastel mint and purple can read as lifestyle or wellness.** The charcoal text and rules keep them serious.
- None of these justify a change.

## 6. Tints and states (derived by rule, no new picks)

| State | Rule | Result |
|---|---|---|
| Primary hover or pressed | Yellow with lightness dropped 0.063 | #eac133 by the rule, and the website's #eac13c is very close. Keep #eac13c. |
| Secondary hover | Sand fill | #eae7e1 |
| Selected | Sand fill plus a 3 px charcoal bar | Shape as well as colour |
| Disabled | Sand fill, supporting-grey text, dashed supporting-grey border, a word such as "Not available yet" | Text 6.20 on sand. The first idea, 50 percent fade, was tested and rejected: it gave only 1.66. |
| Focus ring | Amber #916600 on light (4.50 to 5.22 on warm white in all three colour-blind views), yellow on charcoal | Unchanged |
| Text-box border | Supporting grey #55525b | 7.65 on white |
| Error | 2 px deep red border plus red text plus the words "Needs fixing" | Red is still told from charcoal in all three colour-blind views |
| Shadows | None | Unchanged |

## 7. Test in context

[COMPARISON_SHEET.html](COMPARISON_SHEET.html) shows the current and recommended palette side by side on a website header and hero, a document, a form with notices and errors, and an email. Buttons switch the view to red-blind, green-blind, blue-blind, greyscale or washed-out projector. The two sides look almost identical, which is the point: this recommendation tidies and does not restyle.

## What was not tested

- Real print (no CMYK recipe exists) and real colour-blind readers. These are simulations (Machado 2009 matrices).
- Email clients in dark mode. Some clients invert yellow and white. Not tested.
- PP fonts do not load when the sheet opens from the preview pane (Arial shows instead); they load from the `fonts-local` link when the folder is served. Fonts have no effect on the colour numbers.
- Real people judging the look. Brad's reading of the sheet is the test.

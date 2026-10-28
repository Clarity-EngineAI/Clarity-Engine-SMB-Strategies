# Background colours: second colour pass

Task CE-S304-COLOUR-20261028-9d2c. 28 October 2026. Status: DRAFT until Brad decides. Brad does not like how yellow sits on the "grey brown background colour". Fonts and logo are untouched.

Sheet to look at: [COMPARISON_BACKGROUNDS.html](COMPARISON_BACKGROUNDS.html) (current palette first, then A to H). Numbers: [results.txt](results.txt), from [scripts/options_tests.py](scripts/options_tests.py). The sheet is built by [scripts/build_sheet.py](scripts/build_sheet.py).

## Which colour does Brad mean?

Three candidates, all measured:

| Colour | Where it sits | Lightness | Hue gap to yellow | Yellow edge contrast |
|---|---|---|---|---|
| Warm white #f9f6f0 | Website and form page, largest area | 0.974 | 7.3 degrees | 1.30 |
| Sand #eae7e1 | Tabs, hover and quiet fills | 0.929 | 7.3 degrees | 1.14 |
| Form page #f8f7f3 and form panel #f1f0eb | The form today | 0.976 and 0.955 | 3.2 and 5.5 degrees | 1.31 and 1.23 |

My best guess is the warm white page, because it is the biggest area and it is where the yellow button, band and notice sit. Sand is second: it is the greyest-brown of the set and the one that looks most like "grey brown". The form's greys are cousins of both (slightly green-yellow, hue 95 to 97). Every option on the sheet replaces all three, so the answer is covered either way. If Brad says it is sand only, only the quiet fill needs to change.

## 1. Why yellow looks wrong on it

Yellow #ffd64e is lightness 0.888, chroma 0.155, hue 92.

- **The neutral is a thin copy of the yellow.** Warm white is hue 85 against yellow's 92, only 7 degrees apart, and the form greys are 3 to 5 degrees apart. Yellow is 18 times stronger in chroma (28 times against the form page). So the page reads as watered-down yellow and the yellow reads as the loud version of the page. There is no hue contrast.
- **The tone contrast is also small.** Yellow is only 0.04 to 0.09 darker than these pages (lightness gap). Edge contrast is 1.14 to 1.31. In greyscale yellow against warm white is a distance of only 8.5, so the yellow depends almost entirely on its colour strength to stand out.
- **Does the neutral dull or muddy the yellow?** The numbers cannot measure muddiness; this part is a designer's judgement, and the sheet is the test. What a designer would see: a warm, low-chroma beige beside a clean yellow looks tone on tone. The beige gets read as grey-brown and the yellow loses its brightness because the eye compares it with its own darker, dirtier relative. Brad's reaction is a normal one.
- **A finding that changes the options.** Changing the hue of a light background hardly changes how yellow stands off it. Every light option except E sits between 1.28 and 1.40 (A 1.34, B 1.31, C 1.29, D 1.31, H 1.40). A cooler or tinted page changes hue contrast, not tone contrast. Only the dark canvas (F, 12.22) gives a big tone jump. The deeper stone (E) is worse: 1.09, and in greyscale yellow is almost the same grey as the page (distance 2.7).

## 2. The eight options (each derived by a stated rule)

Colour codes are what the rule produces after rounding to screen values. The rules are in [results.txt](results.txt) and on each card. Quiet fill means the colour of tabs, hover, selected rows and source notes.

| | Name | Canvas | Quiet fill | Rule |
|---|---|---|---|---|
| 0 | Current | #f9f6f0 | #eae7e1 | As in BS1 draft 2 |
| A | Cool white | #fafafc | #f0eff4 | Charcoal's hue, almost no chroma |
| B | Neutral paper | #f7f7f5 | #ecebea | Chroma 0.002 or less, no tint at all |
| C | Violet mist | #f5f5fe | #e9e8f4 | Pale purple's hue, the opposite of yellow |
| D | Mint mist | #f2f9f3 | #e5eee6 | Mint's hue, the bridge between yellow and violet |
| E | Greige stone | #e8e2d9 | #dcd7cd | Deeper warm stone, lightness 0.915 |
| F | Charcoal canvas | #1c1b1f | #2e2d32 | Charcoal is the page, yellow sits on dark |
| G | Yellow nudged | #f9f6f0 | #eae7e1 | Smallest change: yellow only, #ffd64e to #f3dc4e (hue 92 to 100) |
| H | White canvas | #ffffff | #f9f6f0 | Warm white demoted to quiet fill |

G says plainly: it is the smallest change and it does not solve the problem. Its yellow edge is 1.28 (a touch worse than today), the hue gap only goes from 7 to 15 degrees, and it changes the guide's yellow. Mint and pale purple and the logo are not touched in any option.

Colour count: 0, A, B, C, D, E, G and H are 12 values. F is 13 unless sand is dropped (see [results.txt](results.txt) section D). No gradients or shadows in any option.

## 3. Checks (all by script, in [results.txt](results.txt))

- **Text contrast.** Charcoal on every light canvas is 13.31 or more (E lowest). Supporting grey #55525b is 5.94 or more. Amber focus ring is 3.97 or more, needs 3. On F, white text is 17.13, and supporting text uses the rule colour #d4d0c8 at 11.14. F uses a yellow ring (12.22), because amber on charcoal is only 3.35.
- **Panel edges against the canvas.** Yellow, mint, pale purple and the quiet fill stand off the light canvases by 1.06 to 1.59. Mint is the weakest on every light option, so panels must keep their written label. E is worst on every count (mint 1.06, purple 1.24). F is the strongest: 10.76 to 12.60.
- **Colour-blind and greyscale.** Mint is the weakest panel against the page in every light option and view. In greyscale only E is a real problem: yellow against the page falls to a distance of 2.7 and mint to 1.8, so printed panels nearly vanish. The other options behave like today.
- **Logo.** The black mark on each light canvas is 16.31 or more (E lowest, 19.37 to 21.00 on the rest). The white mark on charcoal is 17.13, and F uses it as the page mark. Not retested: the mark's exact black value in the file.

## 4. Recommendation: A, Cool white

Canvas #fafafc, quiet fill #f0eff4. Everything else stays: yellow, mint, pale purple, charcoal, supporting text, amber, red, rule, logo.

Why:

1. It takes away the beige cast, the thing Brad objected to, without changing lightness (0.986 against 0.974), so no text or panel contrast moves much. Charcoal is 16.43, supporting grey 7.34, amber focus 4.91.
2. It uses charcoal's own hue, so page, text and logo feel like one family, and yellow becomes the only warm thing on the page (hue gap 194 degrees).
3. It is a small, safe change that keeps the "clear, calm, trustworthy" brief.

Honest cons:

- **It will not make yellow stand out more.** Yellow edge goes from 1.30 to only 1.34. If the real complaint is "the yellow does not pop", only F fixes that.
- **Cooler and a little clinical.** It loses some of the warmth of warm white. The quiet fill #f0eff4 can read faintly lilac next to pale purple panels.
- **It departs from the guide Brad designated** (warm white #f9f6f0 and sand #eae7e1). The guide, website and form (which is about to move to #f9f6f0) would all need updating to A.
- The warm rule colour #d4d0c8 stays on the cool page (1.48). A cool rule would be #d1d0d5. The difference is barely visible, so I would not add a value.

Runners-up:

- **B Neutral paper** (#f7f7f5, quiet #ecebea). Lowest risk: almost no tint, closest to today. Cons: a flat, slightly dull grey, and no new character.
- **F Charcoal canvas.** The only option that changes how yellow looks (12.22) and fits "charcoal and yellow" boldly. Cons: a big direction change for a long owner form, long reading on dark is harder, email and print stay light, it needs 13 values or dropping sand, and it needs a dark-surface rule set.

Not recommended: C (tinted violet, too close to the rejected S201 lilac palette), D (reads as wellness green), E (worst contrast and greyscale), G (does not solve it), H (a clean white that helps a little, 1.40, but a stark page with no canvas).

## 5. Not tested

- Real print (no CMYK recipe) and real colour-blind readers; simulations only.
- Email dark mode.
- The PP fonts and logo images did not load in the preview pane snapshot (Arial and no mark showed there); the paths are correct and load when the file is opened from disk or served. No effect on the colour numbers.
- How each canvas feels on a poor screen or projector.
- Brad's judgement by eye, which is the real test.

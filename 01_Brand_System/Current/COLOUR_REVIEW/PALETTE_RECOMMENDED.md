# Recommended final palette

Task CE-S304-COLOUR-20261028-9d2c. 28 October 2026. Status: DRAFT until Brad confirms. Evidence: [ANALYSIS.md](ANALYSIS.md), [results.txt](results.txt), [COMPARISON_SHEET.html](COMPARISON_SHEET.html).

Outcome: keep every main colour. Merge the two supporting greys into one and the two line colours into one. Add written rules for states. 12 values, none new. If Brad confirms, this becomes BS1 draft 3 colour sections (see [PROPOSED_BS1_DRAFT_3_COLOUR_CHANGES.md](PROPOSED_BS1_DRAFT_3_COLOUR_CHANGES.md)).

## One value per role

| Role | Name | Value | Changes from draft 2? |
|---|---|---|---|
| Text, headings, dark panels | Charcoal | #1c1b1f | No |
| Print page, inputs | White | #ffffff | No |
| Web and form page | Warm white | #f9f6f0 | No |
| Attention, one button | Yellow | #ffd64e | No |
| Helpful, done | Mint | #c5e5cb | No |
| Reference | Pale purple | #cec8f4 | No |
| Supporting text, text-box borders, disabled text | Supporting text | #55525b | Replaces website muted #676367 |
| Lines and rules, web and print | Rule | #d4d0c8 | Replaces document rule #d5d1d6 |
| Quiet fill, hover, selected | Sand | #eae7e1 | No |
| Primary button hover | Yellow, pressed | #eac13c | No (rule gives #eac133, kept the website value) |
| Focus ring on light | Amber | #916600 | No |
| Focus ring on charcoal | Yellow | #ffd64e | No |
| Problem | Deep red | #8b2828 | Accepted for the system (conflict 7) |

## Pairing matrix: text on background

Numbers are contrast ratios from the script. Allowed means 4.5 or more and no other rule. Restricted means allowed only under the note. Forbidden means never.

| Text | White | Warm white | Sand | Yellow | Mint | Pale purple | Charcoal |
|---|---|---|---|---|---|---|---|
| Charcoal | 17.13 allowed | 15.88 allowed | 13.88 allowed | 12.22 allowed | 12.60 allowed | 10.76 allowed | n/a |
| Supporting grey | 7.65 allowed | 7.09 allowed | 6.20 allowed | 5.46 allowed | 5.63 allowed | 4.81 restricted: 16 px or larger, never on projector slides | 2.24 forbidden |
| White | n/a | forbidden | forbidden | forbidden | forbidden | forbidden | 17.13 allowed |
| Yellow | 1.40 forbidden as text | 1.30 forbidden as text | 1.14 forbidden | n/a | forbidden | forbidden | 12.22 restricted: focus ring, rules and arrows only, never words |
| Deep red | 8.64 allowed | 8.01 allowed | 7.00 restricted: errors only | 6.16 restricted: errors only | 6.35 restricted: errors only | 5.42 restricted: errors only | 1.98 forbidden |
| Amber | 5.12 ring only | 4.74 ring only | 4.15 ring only | 3.65 ring only | 3.76 ring only | 3.21 ring only | 3.35 forbidden, use yellow ring |

Panel and accent rules:

- Panel on page: yellow, mint, pale purple, sand and the white or red-ruled panel all sit on white or warm white only. Not on charcoal.
- Accent beside accent: yellow, mint and pale purple must never touch. Keep at least 16 px (4 mm in print) of white or warm white between them. They are only 1.03 to 1.17 apart in contrast, so they blur.
- Never more than two panels on one page or screen. Every panel carries its written label. A printed panel without its word is not allowed, because in greyscale yellow and mint are the same grey (contrast 1.03).
- Charcoal text on any fill. Supporting grey on fills only for captions.
- Rules never mark a text box on their own. Text-box and outline-button borders use the supporting grey.
- Pale purple stays for "Reference" labels, quote rules and reference headers only.
- No gradients, glows or shadows.

## Proportion guide (share of the visible area, upper limits)

| Use | Warm white or white | Charcoal | Yellow | Mint and pale purple together |
|---|---|---|---|---|
| Website page | 70 to 80 percent | 10 to 20 percent (header text, one dark section) | up to 10 percent (one button, one band) | up to 5 percent |
| Print document page | 90 percent or more | text only | up to 5 percent (one panel) | up to 5 percent |
| Form screen | 85 percent or more (canvas and white inputs) | text only | up to 5 percent (one button, one notice) | up to 5 percent |
| Email | 90 percent or more | text only | one thin header rule and one button | up to one small panel |

Neutral always leads. If a page looks colourful, remove colour.

## Tint and state rule

Derive, never pick.

1. Primary hover or pressed: yellow, lightness down by 0.063 in OKLCH. Recorded value #eac13c.
2. Secondary hover: sand.
3. Selected: sand fill plus a 3 px charcoal bar.
4. Disabled: sand fill, supporting-grey text, dashed supporting-grey border, plus a plain-words reason. Not a fade (a 50 percent fade gives only 1.66).
5. Focus: 3 px ring, 5 px out. Amber on light, yellow on charcoal.
6. Text-box and outline-button border: supporting grey, 1 px. Error: 2 px deep red plus red words.
7. No shadows.

## Honest cons

1. The website's lighter muted text (#676367) becomes #55525b everywhere it is used. On white that moves from 5.90 to 7.65: slightly heavier, less airy. Changing the website is separate scope.
2. Text-box borders become darker than the "proposed" #676367 in draft 2. Clearer, but a touch harsher on the form.
3. The document line moves from a cool grey to a warm one. Barely visible.
4. Not fixed, only managed: yellow, mint and purple are the same lightness, so colour alone never separates them. The written label is the fix.
5. No chart colours and no strong mid-tone. Add only when needed, as BS2.
6. Print is unproven: no CMYK recipe exists. Print a greyscale proof before relying on it.

## Alternatives considered and why they lost

- Keep draft 2 as written: leaves two greys and two lines, and #676367 fails on yellow, mint and purple (4.21, 4.34, 3.71).
- Add a mid-tone accent such as a deep green or violet: new colour, new work, and the gap does not bite until charts exist.
- Change mint or purple lightness to separate the fills: alters approved values to fix a problem the labels already solve.

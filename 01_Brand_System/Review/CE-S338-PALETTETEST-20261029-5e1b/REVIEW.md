# Palette test: review note

Task CE-S338-PALETTETEST-20261029-5e1b. 29 October 2026. Claude (Opus 5.5). Status: Review. Option 1 confirmed as the proposed palette (D-PALETTE-338-5e1b); not yet a locked standard, nothing in the website or `Current/` changed.

**Decision D-PALETTE-338-5e1b, 29 October 2026:** Brad confirmed in chat: "Yes, option 1 Kōwhai with pictures matched is the proposed palette." Option 1 is the proposed palette. This permits the redo list only; recolouring waits for Brad to approve that list.

**Done:** three colour options on the home first screen, side by side with today's page, laptop and phone. [compare.html](compare.html).
**Next:** Brad looks at compare.html and picks one option, or says what to change.
**Decision needed:** confirm option 1, Kōwhai with pictures matched, as the proposed palette.

## What Brad sees today (looked at in the browser, 29 October 2026)

- The pale blue: the highlight "for your business." is Foam (#D7F4F3, pale mint), the page is Chalk (blue-white) and the panels lower down are Mist (blue-grey). All one cool family.
- The purple: it is in the people photo (`people-together*.webp`), a heatmap picture in purple, blue, orange and yellow.
- The handover's best guess was wrong. The 11 old-colour SVG pictures are not on the home page. Only `icon-sun.svg` (24 px, on a guide cover lower down) is used. Checked by search of every `.html`, `.css` and `.js` file in `Website_v8_2_First_Screen_Copy`.

## The three options

1. **Kōwhai, pictures matched.** Approved Kōwhai values, with Brad's web rule D-HOMEPLAN-335-9d2c applied (white page, no pale tints, gold for buttons only). Gold "Let's talk" button. Photo mapped to ink, Tide, Slate and gold.
2. **Bush.** Direction C values. Bush first screen, Butter highlight, Bush button, Ivory page. Photo mapped to Night bush, Bush, Fern and Butter.
3. **Ironsand (new).** Warm near-black Ironsand #1E1814, Shell page #FBF9F6, Flax highlight #ECDCBD, Pōhutukawa red #C1291B for one button, Basalt #615953 and Pumice #D6D0C9 for supporting text. Kit fonts kept. Full values and rules: [palettes.py](palettes.py), [results.txt](results.txt).
   - Why: warmer and not pastel; no blue, no purple; one deep colour for text and bands; one accent. Named for New Zealand things, like Kōwhai.
   - Honest cons: red reads as "stop" or "error" to many people, and sits near the Problem red (distance 11.6, contrast 1.56), so Problem would rely on its word and border. The Claude logo is orange-red and sits beside the button. Warm near-black plus red is close to many restaurant and fashion brands. It throws away the approved Kōwhai work and means more redo. Not tested in print.

## Recommendation

Option 1, Kōwhai with pictures matched.
- Why: the test shows the pale tints and the purple photo cause the problem, not the Kōwhai colours. Taking them out fixes what you named, keeps the approved brand, and is the smallest redo (about 4 to 6 sessions).
- Downside: the dark is still a blue-green black, so the page stays cool. If coolness is what you dislike, option 3 is the one that fixes it, at about 8 to 12 sessions.

## Checks run (output in results.txt)

- Contrast, every text pair on the first screen, all options. All pass. Lowest: 5.83 to 1 (Ironsand button words, needs 4.5). Kōwhai lowest 7.05, Bush lowest 7.10.
- Colour-blind simulation, weakest body pair: Kōwhai 6.80, Bush 6.85, Ironsand 4.92 (deutan). All at or above 4.5.
- Five AI logos: white tiles in all options, edge contrast 10.92 or better. All five visible on laptop and phone screenshots.
- One accent per view: laptop yes in all three ("Let's talk"). Kōwhai: the gold glow in the photo is a second gold area. Bush: Butter highlight plus Bush button, as Direction C allows. Phone: the button is inside the menu, so no option shows its accent in the first phone view.
- Screenshots: `screenshots/`, 1440 by 900 and 390 by 844, looked at. Phone width checked: no sideways scrolling at 390.
- Fonts: PP Frama and PP Neue Montreal loaded (3 faces) on the option pages and compare.html.

## Not checked

- Print, PDF, email (including dark mode), projectors.
- A person reading the page; no visitor or reader test.
- The rest of the home page and other pages under each option (only the first screen was judged).
- The other photos (`people-checking.webp`, `business-work.webp`). The photo colours are changed on screen by a filter for this test; no new picture files were made.
- Screen readers.

## What approval permits, and what still waits

- A yes makes the chosen palette the proposed choice and lets Claude write the redo list.
- Still waits: recolouring the website, picture files, forms, user guides, cheat sheet PDFs, templates and the brand kit. Each is its own step after the redo list is approved.

## Rows for the handover (found, not done)

- The 11 old-colour SVGs in `Website_v8_2_First_Screen_Copy/assets/` are unused on the home page; check other pages and retire or recolour them in the redo.
- `icon-sun.svg` still holds old charcoal #1c1b1f.
- Port 18337 is held by an old server from an earlier session; `.claude/launch.json` gained a `palette-test` entry (port 18338, serves `01_Brand_System`).

## How to view

```bash
cd "/Users/admin/Developer/____Clarity Engine Business Setup" && python3 -m http.server 18338 --directory 01_Brand_System
```

Then open `http://localhost:18338/Review/CE-S338-PALETTETEST-20261029-5e1b/compare.html`. Rebuild the option pages with `python3 build_options.py` and the contrast table with `python3 palettes.py > results.txt`, both from this folder.

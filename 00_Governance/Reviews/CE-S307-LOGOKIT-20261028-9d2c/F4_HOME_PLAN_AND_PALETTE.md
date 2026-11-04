# Home page plan, palette check and what still holds

Status: Review. Written 29 October 2026 (S335) by Claude for Brad, from `00_Governance/Sessions/Prompts/2026-10-29-335-9d2c_HOME_AND_PALETTE.md`. Nothing built. Brad confirms before any build.

In plain words: most of the work still holds. The website's colours sit in one settings line, so the fix is small. The palette looks clinical because every pale colour is the same cool blue-green and the rules keep the strong colours hidden.

## 1. Home page plan (words only, no styling)

**First screen**
- Heading (yours): "AI setup and training for your business."
- One line that carries the order, no numbers: "We check how AI is used now, set it up safely, train your team, then build it into your everyday work."
- Your people picture beside the words, whole people showing, not cut off at the bottom.
- Main button: "See how it works" (goes to screen two). Second: "Get a free guide".
- No meeting ask in this screen, except the small "Let's talk" in the menu.

**Second screen: how it works**
- The four chapters, short, in your order, no numbers: See where you are. Make it safe and steady. Train your people. Then, put it to work.
- Each with one line from the approved wording and what you walk away with (Setup Workbook, AI Configuration Pack, Quick Guide, then the agreed tasks).

**Third screen onward**
- Each chapter in full, from `F4_HOME_CHAPTERS_WORDING.md`, with your existing pictures where they fit.
- Put it to work shows the task examples (customer replies, meeting notes, checklists).
- The ask comes last: "Book a 15-minute intro", free guide as second choice.

## 2. Why the palette looks unappealing (checked)

- **The pale colours are all one family.** Page (Chalk), panels (Mist), lines (Rule) and highlights (Foam) are all cool blue-green with almost no colour in them. Together they read like a hospital or a bank.
- **The old look had three different colours; the restyle merged them.** The old site had a warm cream page plus yellow, periwinkle blue and pink. In today's `style.css` line 7, "blue" and "coral" both point to the same pale mint (Foam), so every place that used to have colour got the same tint.
- **The strong colours are rationed.** The kit allows 78 percent near-white and one gold moment per screen. Tide, the one rich teal, is used 8 times in the website's styles. Foam, the pale mint, is used 21 times.
- So the colours are not the main fault. The pale tints and the rules on amounts are.

**One recommended fix:** keep the strong kit colours and drop the pale tints on the website.
- White page instead of blue-white Chalk.
- Remove Mist and Foam panels.
- Tide used as whole sections, not small touches.
- Tidal ink for the first screen and one dark section.
- Gold for buttons and small highlights only, never big areas.
- Trade-off: it stays a cool brand (teal, ink, gold). It will not be as warm as the old cream look. If a one-screen picture still feels cold, the next option is the kit's Direction C (bush green and butter cream), which is warmer but means redoing more of the kit.

## 3. What still holds whatever the palette (checked)

- **Logo:** master files use only black (63 fills) and white (63 fills). Holds.
- **Icons:** all 24 are drawn in "current colour", so they take any colour. Holds.
- **Fonts:** locked (D-FONTS-LOCKED-304-9d2c). Holds.
- **Journey, service order, chapter wording, form questions, template layouts:** words and structure. Hold.
- **Website pages, blog, tap sizes and audit fixes 1 to 8:** hold. No colour values in any of the 22 pages or the SVGs.

## 4. What a palette change touches (checked)

- **Website:** 11 colour values in one settings line (`style.css` line 7), 2 in `services.css`, 7 in `experience.css`. Small.
- **Kit pages:** 16 HTML pages hold colour values, plus the kit's shared `kit.css`. Medium.
- **Word and slides:** setup plan (73 colour values), slides (15). Letter and cheat sheet: none found. Medium.
- **Pictures and videos:** 10 social videos and 13 kit example pictures would be rebuilt by the existing scripts. Logo PNGs and icon PNGs are black or white, so they stay.
- **Discovery form:** 2 files. **TypeUI package:** describes the colours in words (13 files from S332). Small.

## 5. The smallest way out, one step at a time

1. Brad confirms the page plan above (words only).
2. One screen as a picture: the new first screen in the recommended colours, beside today's. Brad looks.
3. If yes, change the website's settings line and the two small files. Brad looks.
4. Then kit pages, Word and slides, videos, form and TypeUI, one group at a time, each shown.

Not checked: how the recommended colours actually look (needs step 2), Word and slide colours by eye, the PDFs on the website.

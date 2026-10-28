# Clarity Engine brand kit (background note)

Status: Review. Not approved. CE-S307-LOGOKIT-20261028-9d2c, Stage 4. Built 28 October 2026 by Claude (Opus 5.5), no subagents.

In plain words: one linked brand kit in seven chapters. Open `index.html` from the local server: `cd 01_Brand_System/Current && python3 -m http.server 18309 --bind 127.0.0.1`, then http://127.0.0.1:18309/LOGO_BRAND_KIT/KIT/index.html

## Pages

- `index.html` cover and contents
- `01-idea.html` idea and voice
- `../LOGO_CHAPTER.html` logo (the approved Stage 3 chapter, linked, not copied)
- `03-colour.html` colour (Kōwhai)
- `04-type.html` type and the wordmark
- `05-layout.html` layout and spacing
- `06-buttons.html` buttons, text boxes, notices
- `07-applications.html` website, document, form, email, social
- `kit.css` shared styles

## Where each part comes from

- Logo sizes, grounds, clear space, placements: `../LOGO_RULES.md` (approved, D-LOGORULES-307-9d2c). Only master files from `../MASTER_FILES/` are used.
- Colours and contrast numbers: `COLOUR_IDENTITY/DIRECTION_A/values.md` and `TESTS/results.txt` (quoted, not re-run). Brad approved Direction A in chat; the formal colour write-up is still queued.
- Fonts: `FONT_DECISION.md` (locked). Wordmark shown only as the outlined file.
- Type sizes, print page, web widths: `BS1-draft-2/BRAND_SYSTEM.md` sections 2d and 4 (from the current style guide; starting rules).

## Proposals in this kit (Brad decides)

- The one-line idea "Clear light on everyday work" and the three qualities Plain, Warm, Careful. Voice rules are a summary of AGENTS.md, not new rules.
- Spacing steps 64 and 96 px; 4 px corners on screen, square in print; 48 px control height.
- Second-choice button outline in Slate; ink main button on a kōwhai band; disabled style (Mist, dashed Slate).
- Social tile and avatar layouts.

## Licence

The licence warning is kept out of the visual pages at Brad's request (28 October 2026, recorded in the review). It still applies: there is no PP Neue Gstaad Logo Licence, so the lockup is not for public use (`../LOGO_RULES.md` section 0). The kit is for review only. Nothing is published.

## Checks run

`../TESTS/kit_check.html` with `kit_check.js`, in headless Chrome at 375 and 1200 px. Cover and six chapters: 0 broken images, 0 text heavier than 500, 0 sideways scroll, 0 logo faults (whole pixel, proportion, 32 px minimum, allowed ground, no filter). Screenshot looked at: `../TESTS/results/kit_applications_1200.png`.

## Not checked

Real phone, Safari, Firefox, print on paper, email apps and email dark mode, screen reader, a person reading it. The 375 px screenshot was made but not opened by eye.

## Stage 5 Part A (S309, 28 October 2026). Status: Review, not approved

- New chapter `08-examples.html` and 14 pages in `examples/` (setup plan, letter, flyer, slides, signature, newsletter with `email/newsletter.html`, website, social, business card, video background, cheat sheet, form, colour in use). Shared styles `examples/ex.css`: each example is drawn in its real units and scales to the screen.
- Sentence wrap rule: `../SENTENCE_WRAP_RULE.md`, tool `../TESTS/wrap_sentences.py`, checker `../TESTS/wrap_check.html` (0 fails over 66 runs). Type chapter section "Line endings".
- Background mark proposal: `../LOGO_RULES.md` section 11, `.bgmark` in `kit.css`, checked by `kit_check.js`.
- Fonts: PP fonts only on web pages. Documents, slides, email and the business card use Arial. Saving social or video pictures with PP fonts waits for the licence check.
- Not built at S309 close: the .pptx (done in S310, below).

## Stage 5 Part A finish (S310, 28 October 2026). Status: Review, not approved

- PowerPoint template: `../TEMPLATES/clarity-engine-slides.pptx`. Nine layouts named "CE Title" to "CE Closing", one example slide each, wording from `examples/slides.html`. Arial, theme colours from Direction A, lockup 3x PNG on each layout (none on the chart layout), white background mark at 92% transparency on title and closing. Speaker notes on each slide say the layout's rule. Labels show in capitals even when typed in lower case.
- Build script: `../TEMPLATES/build_slides.js` (how to run it is on its second line). pptxgenjs 3.12.0 was installed in the session scratchpad only, with Brad's yes. The skill's validator passed. Opened in PowerPoint for Mac, exported to PDF and all nine slides looked at. Fixed after the first look: a lone "AI" on the title slide, the chart running into the page number, the section slide sitting high.
- Looked at by eye at 375 and 1200 px: letter, flyer, signature, newsletter, business card, video background, cheat sheet, form, colour in use, 08-examples. Fixed: list numbers sat on the wrong line when a sentence wrapped (`.sent` now `vertical-align:top`, all pages); the signature preview was cut off on a phone; Back and Next links touched the screen edge on a phone (all pages); Back and Next links on six example pages pointed to the wrong pages (now follow the index order); grey text on the kōwhai card in Colour in use was 4.12 to 1 (now ink); the examples index footer said "04 Type".
- Checks after the fixes: wrap check "TOTAL fails 0" and the bad page still caught; kit check 44 runs, every page clean except the logo chapter's deliberate bad examples.
- Not checked: PowerPoint on Windows, Keynote, Google Slides, a real phone, Safari, print, email apps, screen reader, a person using the template. LibreOffice here cannot open any .pptx, so only PowerPoint for Mac rendered it.
- The lockup PNG carries the wordmark font. The licence warning in `../LOGO_RULES.md` section 0 applies: no public use of the template until that is settled.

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
- `07-applications.html` how the parts combine, with links to the examples
- `kit.css` shared styles

## Where each part comes from

- Logo sizes, grounds, clear space, placements: `../LOGO_RULES.md` (approved, D-LOGORULES-307-9d2c). Only master files from `../MASTER_FILES/` are used.
- Colours and contrast numbers: `COLOUR_IDENTITY/DIRECTION_A/values.md` and `TESTS/results.txt` (quoted, not re-run). Approved and current (D-ONEBRAND-325-9d2c; colour decision in `../../COLOUR_IDENTITY/DIRECTION_A/values.md`).
- Fonts: `FONT_DECISION.md` (locked). Wordmark shown only as the outlined file.
- Type sizes, print page, web widths: `BS1-draft-2/BRAND_SYSTEM.md` sections 2d and 4 (from the current style guide; starting rules).

## Proposals in this kit (Brad decides)

- The one-line idea "Clear light on everyday work" and the three qualities Plain, Warm, Careful. Voice rules are a summary of AGENTS.md, not new rules.
- Spacing steps 64 and 96 px; 4 px corners on screen, square in print; 48 px control height. One written exception (D-AUDITFIX-333-9d2c, Brad, 29 October 2026): the website's desktop header notch keeps its 24 px curved lower corners. Nothing else may use them.
- Second-choice button outline in Slate; ink main button on a kōwhai band; disabled style (Mist, dashed Slate).
- Social tile and avatar layouts.

## Checks run

`../TESTS/kit_check.html` with `kit_check.js`, in headless Chrome at 375 and 1200 px. Cover and six chapters: 0 broken images, 0 text heavier than 500, 0 sideways scroll, 0 logo faults (whole pixel, proportion, 32 px minimum, allowed ground, no filter). Screenshot looked at: `../TESTS/results/kit_applications_1200.png`.

## Not checked

Real phone, Safari, Firefox, print on paper, email apps and email dark mode, screen reader, a person reading it. The 375 px screenshot was made but not opened by eye.

## Stage 5 Part A (S309, 28 October 2026). Status: Review, not approved

- New chapter `08-examples.html` and 14 pages in `examples/` (setup plan, letter, flyer, slides, signature, newsletter with `email/newsletter.html`, website, social, business card, video background, cheat sheet, form, colour in use). Shared styles `examples/ex.css`: each example is drawn in its real units and scales to the screen.
- Sentence wrap rule: `../SENTENCE_WRAP_RULE.md`, tool `../TESTS/wrap_sentences.py`, checker `../TESTS/wrap_check.html` (0 fails over 66 runs). Type chapter section "Line endings".
- Background mark proposal: `../LOGO_RULES.md` section 11, `.bgmark` in `kit.css`, checked by `kit_check.js`.
- Fonts: PP Frama for headings, PP Neue Montreal for reading text, in web pages, Word, PowerPoint, the business card and examples (D-DOCFONTS-316-9d2c). Email lists PP first and Arial as a hidden backup.
- Not built at S309 close: the .pptx (done in S310, below).

## Stage 5 Part A finish (S310, 28 October 2026). Status: Review, not approved

- PowerPoint template: `../TEMPLATES/clarity-engine-slides.pptx`. Nine layouts named "CE Title" to "CE Closing", one example slide each, wording from `examples/slides.html`. PP Frama and PP Neue Montreal, theme colours from Direction A, lockup 3x PNG on each layout (none on the chart layout), white background mark at 92% transparency on title and closing. Speaker notes on each slide say the layout's rule. Labels show in capitals even when typed in lower case.
- Build script: `../TEMPLATES/build_slides.js` (how to run it is on its second line). pptxgenjs 3.12.0 was installed in the session scratchpad only, with Brad's yes. The skill's validator passed. Opened in PowerPoint for Mac, exported to PDF and all nine slides looked at. Fixed after the first look: a lone "AI" on the title slide, the chart running into the page number, the section slide sitting high.
- Looked at by eye at 375 and 1200 px: letter, flyer, signature, newsletter, business card, video background, cheat sheet, form, colour in use, 08-examples. Fixed: list numbers sat on the wrong line when a sentence wrapped (`.sent` now `vertical-align:top`, all pages); the signature preview was cut off on a phone; Back and Next links touched the screen edge on a phone (all pages); Back and Next links on six example pages pointed to the wrong pages (now follow the index order); grey text on the kōwhai card in Colour in use was 4.12 to 1 (now ink); the examples index footer said "04 Type".
- Checks after the fixes: wrap check "TOTAL fails 0" and the bad page still caught; kit check 44 runs, every page clean except the logo chapter's deliberate bad examples.
- Not checked: PowerPoint on Windows, Keynote, Google Slides, a real phone, Safari, print, email apps, screen reader, a person using the template. LibreOffice here cannot open any .pptx, so only PowerPoint for Mac rendered it.

## Word templates (S311, 28 October 2026). Status: Review, not approved

- Templates: `../TEMPLATES/clarity-engine-letter.docx`, `clarity-engine-setup-plan.docx`, `clarity-engine-cheat-sheet.docx`, built from `examples/letter.html`, `setup-plan.html` and `cheat-sheet.html` and their "Copy this" lists. Each example page's "Copy this" list now links its template. Brad said yes to Word templates before Part B (28 October 2026).
- PP Frama and PP Neue Montreal only, never bold, brand colours as the Word theme (taken from the PowerPoint template), named styles starting "CE" (for example "CE Label", "CE Notice Label", "CE Figure") plus Title, Heading 1 and Heading 2. Client details are `{{fields}}`; the cheat sheet and the generic plan steps keep the example's wording.
- Logo: lockup 3x PNG, 11 mm tall. Letter and cheat sheet: in the first-page header. Setup plan: on the cover and end page only, per its "Copy this" list ("not on body pages"); this follows the page rather than the session prompt's "lockup in the header".
- Background mark: setup plan cover (white, 8%) and end page (black, 6%) only, set as picture transparency. Measured on the end page in Word's PDF: 241 of 255, about 5.5%.
- Build script: `../TEMPLATES/build_word.js` (how to run it is on its second line). docx 9.5.1 and jszip 3.10.1 installed in the session scratchpad only. The docx skill's validator passed all three. Word for Mac saved each as PDF and every page was looked at: letter 1 page, cheat sheet 1 page, setup plan 5 pages.
- Fixed after the first look: the cover's kōwhai band fell onto its own page (now a colour block plus a fixed text frame); the cover mark was hidden under the Tidal ink ground (stacking order); big figure fields wrapped; the cheat sheet's prompt box drew broken borders; the letter's top gap was too deep; "It" sat alone at a line end (sentences of four words or fewer now stay whole); the Word library's own leftover styles (a bold "Strong", blue headings, two copies of Title and Heading 1 and 2) removed or brought into the brand.
- Differences from the HTML: notice boxes have square corners (Word tables cannot round them). Labels set in capitals show fields in capitals too (`{{TOOL.NAME}}`); the stored text is lower case.
- Line endings in Word are checked by eye, not by script (`../SENTENCE_WRAP_RULE.md`). Read every line end again once real text replaces the fields.
- Not checked: Word on Windows, Google Docs, Pages, print on paper, a screen reader, a person filling one in, a filled-in version with real client text. LibreOffice cannot open Office files here, so only Word for Mac rendered them.

## Icons, Part B1 (S312, 28 October 2026). Status: Review, not approved

- 24 line icons from Lucide 1.56.0 (ISC licence, read and quoted with its date in `../ICONS/ICON_REGISTER.md`). Brad said yes to the download from unpkg.com. Nothing drawn by AI.
- Files: `../ICONS/lucide/` (originals and LICENSE, untouched), `../ICONS/svg/` (our copies, line width 1.75), `../ICONS/ce-icons.svg` (all 24 in one file for web pages), `../ICONS/build_icons.py` (makes both and prints the contrast numbers).
- The register gives each icon one meaning, where to use it and where never, plus the colour rules: Tidal ink or Tide on light grounds, Tidal ink on Kōwhai, Chalk on dark, never Kōwhai on white (1.71 to 1, fails).
- New chapter `09-icons.html`, `.ico` styles in `kit.css`, Icons in the navigation of every kit page, contents entry 09 on `index.html`, Next link on `08-examples.html`, and `09-icons.html` added to `KIT_PAGES` in `../TESTS/kit_check.js`.
- Not checked: a real phone, Safari, Firefox, print, Word or PowerPoint with the SVGs, email apps (they need PNG copies, not built), a screen reader, a person reading it.
- Checks re-run at close-out (28 October 2026): kit check "fails 0" on every page at 375 and 1200 px, `09-icons.html` included; only the logo chapter's deliberate bad examples are flagged, as before. Wrap check "TOTAL fails 0"; `09-icons.html` "blocks 89; sentences 96; fails 0" at 375, 768 and 1200 px; negative control "PASS".

## Movement, Part B3 (S313, 28 October 2026). Status: Review, not approved

- New chapter `10-movement.html`: background mark, numbered steps, large figures, pull quote, section bands, split layout, fade and rise, waiting state, timing, less motion, rules. Each element has a working example.
- Rules and values: `../MOVEMENT_RULES.md`. Styles: "Movement and interest" block in `kit.css` (also adds 150 ms colour fades to buttons and links on every page). Script: `motion.js`.
- Movement in the navigation of every kit page, contents entry 10 on `index.html`, Next link on `09-icons.html`, `10-movement.html` in `KIT_PAGES`.
- New check `../TESTS/motion_check.html`. It found a fault: blocks skipped by a jump (a link or the End key) stayed hidden. Fixed in `motion.js`.
- The waiting state moves the mark's rays, so it waits with the animated mark (Part B4). The split layout's picture side waits for the image plan (Part B2).
- Not checked: real phone, Safari, Firefox, print, screen reader, a person reading it. Less motion tested by Chrome's forced setting, not a real Mac or iPhone setting.

## Animated mark, Part B4 (S314, 29 October 2026)

- Three options in `../MOTION/` (see its `README.md`), shown in a new "Animated mark" section of `10-movement.html`. Brad picks one at review; recommended Sweep, which matches the waiting state.
- Waiting state fixed in `motion.js`: it had dimmed the centre ring. `../TESTS/motion_check.html` now checks 27 rays and 4 fixed shapes.
- Not checked: Gmail, Outlook, Apple Mail, phones, Safari, Firefox, real social posting.

## Image plan, Part B2 (S315, 29 October 2026). Status: Review, not approved

- `../IMAGES/`: one-page style guide, four "Paste into ChatGPT" prompts (website hero, article header, social post background, slide image), register with a 10-point brand check, `INBOX/` for Brad's pictures, and the OpenAI terms check with dated quotes.
- Split layout note in `10-movement.html` now points to the image plan. The frame stays empty until a picture is approved.
- No pictures made yet. Not checked: any prompt in ChatGPT, NZ copyright law on AI pictures.

## Review fixes (S317, 29 October 2026). Status: Review, not approved

Done after Brad asked for the critique and the second opinion fixes (`../../../../00_Governance/Reviews/CE-S307-LOGOKIT-20261028-9d2c/DESIGN_CRITIQUE.md`, `IMPECCABLE_SECOND_OPINION.md`):

- `07-applications.html` is now a short "how the parts combine" page that links to the examples. The duplicate samples were removed.
- `08-examples.html` has a small picture beside each example (`examples/thumbs/`, made from the examples with headless Chrome).
- Phones: the top menu is one sideways-scrolling row with 44 px tap targets (`kit.css`); the cover contents text sits under each title; A4, slide, video and banner examples keep a readable size inside a box that scrolls sideways (`examples/ex.css`).
- The kit now follows its own two-panel rule on `01-idea.html`, `04-type.html` and the animated mark section of `10-movement.html` (plain ruled rows instead of boxes).
- `09-icons.html`: the 24 icons are in six groups of four.
- `10-movement.html`: the animated mark section no longer asks the reader to choose. The choice stays open in the review record (`00_Governance/Reviews/CE-S307-LOGOKIT-20261028-9d2c/FIXES_RECORD.md`).
- `examples/signature.html` previews `examples/signature-preview.html`, which shows fields ({{clarity.phone}}, {{clarity.email}}) until Brad confirms the real details. `../EMAIL_SIGNATURE/signature.html` is unchanged.
- Build notes moved out of reader pages: type page "Wrong" heading and file names, signature status line.
- Setup plan "What we heard" figures now use the large figure style; the flyer and the LinkedIn banner no longer repeat the website headline; the colour-in-use seventh card spans its row.

Background files for the line-end rule and the mark rules: `../SENTENCE_WRAP_RULE.md`, `../LOGO_RULES.md` section 11.

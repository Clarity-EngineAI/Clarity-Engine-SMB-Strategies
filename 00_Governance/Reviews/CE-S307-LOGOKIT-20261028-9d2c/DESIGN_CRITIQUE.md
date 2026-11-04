# Brand kit design critique

DEGRADED: single-context (the project rule allows no helper agents without Brad's yes, so the design review and the detector run happened in one context, design review first).

Task CE-S307-LOGOKIT-20261028-9d2c, Stage 5 close. Session S316, 29 October 2026. Claude (Opus 5.5), impeccable skill, critique only. Status: Review. This critique approves nothing and changed no kit file.

In plain words: the kit is calm, consistent and careful, and the website example is the strongest page. Its biggest gaps are not style faults. Every picture slot is still empty, the examples index has no pictures of the examples, and a few pages still talk about how the kit was built rather than how to use it. One phone layout fault is real: the cover's contents list squeezes to one word per line.

## Scope

Pages: `01_Brand_System/Current/LOGO_BRAND_KIT/KIT/` cover, chapters 01 to 10, the linked logo chapter (`../LOGO_CHAPTER.html`), 13 example pages and `examples/email/newsletter.html`. 25 pages.

Locked and not critiqued: logo and master files, fonts, colours, Title case of the name, the name never bold.

## Ranked findings, most serious first

### 1. Examples index (`08-examples.html`): no picture of any example
- What is wrong: the page promises "Real examples, ready to copy" but lists 14 examples as text links with one-line descriptions (seen at 1200 px: rows such as "Client setup plan / Five A4 pages: cover with the background mark..."). Nothing shows what each one looks like.
- Why it matters: this is the page people will use most. A person looking for "the dark flyer" has to open pages one by one.
- Suggested fix: a small preview picture beside each link, drawn from the example itself.

### 2. Every picture slot is empty
- What is wrong: the split layout on `10-movement.html` shows a grey box reading "The picture goes here. Pictures follow the image plan." (line 134). Slide 7 on `examples/slides.html` shows a grey half reading "Photo from the image library: a real working moment, no posed smiles".
- Why it matters: the kit shows type, colour and the mark, but not what a Clarity Engine picture looks like. Pictures are where "Warm" (one of the three qualities on `01-idea.html`) would show most. Today the warmth lives only in the words.
- Suggested fix: after Brad approves the image plan, run one or two of its ChatGPT prompts and put the results in these two slots. Not a design fault to fix now; it is the next gap to close.

### 3. Email signature shows real contact details, not fields
- What is wrong: the preview on `examples/signature.html` loads `../EMAIL_SIGNATURE/signature.html`, which shows "+64 22 854 9696" and "brad@clarityengine.co.nz" (lines 14 and 15). The page's own comment (line 7) says "contact details are template fields until real ones exist", and the session prompt says these are unconfirmed and should be `{{clarity.email}}` style fields. The business card example does use fields.
- Why it matters: if these details are wrong, a copied signature sends people to the wrong place. Two pages disagree on the rule.
- Suggested fix: Brad confirms the details. Until then, show fields in the preview, the same as the business card.

### 4. Cover contents squeeze to one word per line on a phone (`index.html`)
- What is wrong: at 375 px each contents description wraps one word per line ("What / we / stand / for and / how / we write."). Measured: the descriptions are 56 px wide. Cause: `.contents a` uses two columns (`56px 1fr`, `index.html` line 23) for three items, so the description falls into the 56 px number column.
- Why it matters: it is the first screen someone sees on a phone, and it looks broken.
- Suggested fix: on phones, let the description span both columns or sit under the title.

### 5. Pages that talk about the build instead of the use
- What is wrong: reader pages carry working notes.
  - `04-type.html` line 138: "Wrong: the three Brad found".
  - `examples/signature.html` line 60: "A draft made by an earlier side session, not yet approved."
  - File names in body text: "The full rule is in SENTENCE_WRAP_RULE.md" (`04-type.html` line 130), "its own rules in LOGO_RULES.md section 11" (`08-examples.html` line 87).
  - `LOGO_CHAPTER.html` section 7 "Two real mistakes" shows two audit screenshots whose text is too small to read at 1200 px.
- Why it matters: AGENTS.md says reader-facing pages must not carry draft or approval labels; provenance belongs in background files. A designer or Codex reading the kit later does not need the history.
- Suggested fix: move these lines to the README or the review record. Keep the useful rule ("check every line end"), drop the story. The logo chapter is approved, so section 7 changes only with Brad's yes.

### 6. Logo chapter does not match the other chapters
- What is wrong: `LOGO_CHAPTER.html` has a plain "Back to the brand kit" link, no top menu and no dark footer. Every other chapter has the menu bar and footer (seen at 1200 px).
- Why it matters: someone moving through the kit by its menu lands on a page with no menu and has to go back.
- Suggested fix: give it the same menu and footer. It is approved, so this needs Brad's yes.

### 7. Large figures rule is not used in the setup plan
- What is wrong: `10-movement.html` sets large figures at 56 to 88 px ("One real number, big"). The setup plan's "What we heard" page shows "8 / 3 / 40" as small numbers inside grey boxes, about the size of the body text (seen at 1200 px).
- Why it matters: the plan is the main client document, and the kit's own pattern for numbers is skipped there.
- Suggested fix: use the large figure style for those three numbers.

### 8. Half-empty A4 pages in the setup plan
- What is wrong: plan pages 3 and 4 end about half way down, with blank space below the last notice (seen at 1200 px).
- Why it matters: in print, a half-empty page reads as unfinished. With real client text this may fill out, so it is a watch item.
- Suggested fix: check again with a real filled plan before changing the template.

### 9. The same headline in four places
- What is wrong: "AI that works the way your business does" is the headline of the website hero, the flyer, the LinkedIn banner and the In use chapter (four files).
- Why it matters: as a kit it makes the examples feel like one item resized, and hides how the layouts handle different lengths of text.
- Suggested fix: give two of them different real messages, one longer.

### 10. LinkedIn banner text may sit under the profile picture
- What is wrong: `examples/social.html` caption says "The bottom left is left empty because the profile picture covers it", but the sub-line "Setup and learning for New Zealand small businesses" sits low on the left (seen at 1200 px).
- Why it matters: on LinkedIn the profile picture could cover part of it.
- Suggested fix: check against a real LinkedIn page before posting; move the text up or right if it clashes. Not measured here.

### 11. Small layout gaps
- `examples/colour-in-use.html`: the seventh card (Tide) sits alone on its own row at 1200 px.
- `examples/newsletter.html`: the phone preview frame runs well past the email's footer, leaving a white block.
- `04-type.html` "Where the brand fonts cannot go" is two short lines between large sections; it reads as unfinished.
- Suggested fix: small, Brad's choice.

### 12. Personality rests on the mark and the gold alone
- What is wrong: chapters and examples share one quiet pattern: small label, big heading, short grey lead, thin rules. That is on brand ("Plain", "Careful"). "Warm" shows only in wording such as "Kia ora" and "Ngā mihi".
- Why it matters: with the mark covered, most pages could belong to any tidy service business.
- Suggested fix: no change to colours or fonts. Pictures (finding 2) and the animated mark are the planned places for warmth. Worth a look after the image plan runs.

## What works well

- Strict consistency: one gold thing per view is kept on almost every example, and the buttons page shows every state with words, not colour alone.
- The website example: dark hero with the background mark, one gold button, clear phone layout (seen at 375 and 1200 px).
- The "Copy this" tables at the end of each example turn a picture into exact instructions.

## Detector results

`detect.mjs` ran, but DEGRADED (its HTML parser modules are missing, so it fell back to text matching and undercounts). 16 hits:
- 14 "overused font: Arial" (`07-applications.html`, `examples/business-card.html`, `examples/cheat-sheet.html`, `examples/email/newsletter.html`, `examples/ex.css`): a known fault. Brad rejected Arial for documents on 29 October 2026 (D-DOCFONTS-316-9d2c, end of `01_Brand_System/Current/FONT_DECISION.md`). A separate rebuild moves documents, templates and examples to PP Frama and PP Neue Montreal: `00_Governance/Sessions/Prompts/2026-10-29-316-9d2c_BRAND_FONTS_IN_DOCUMENTS.md`. Not fixed by this critique.
- 2 "flat type hierarchy" (`05-layout.html`, `09-icons.html`): these are small caption sizes in diagrams, not page hierarchy. Not a finding.
- 1 "side tab" (`kit.css` line 158, the pull quote's 4 px left line): deliberate, matches the Movement rules. Not a finding.
- 1 "marketing buzzword" (`01-idea.html`): it found the words in the "Avoid" list. False positive.

## Scores (Nielsen, adapted to a reference kit)

1 Status 3, 2 Real world 3, 3 Control 3 (logo chapter has no menu), 4 Consistency 3, 5 Error prevention 3, 6 Recognition 2 (examples index has no previews), 7 Efficiency 3, 8 Minimal design 3 (build notes on reader pages), 9 Error recovery n/a, 10 Help 4. Total 27 of 36.

## How it was checked

- Every page captured at 1200 px with headless Chrome and looked at as contact sheets.
- Phone (375 px): the headless phone captures failed (they rendered wider than 375 and dropped sections), so they were not used. Instead: cover, website and social looked at in the built-in browser at 375 px; all 24 kit pages measured there by script (sideways scroll, very narrow text, text under 13 px). Only the cover contents failed.
- Quotes and line numbers above were read from the files in this session.

## Not checked

- Phone view of most pages by eye (only cover, website, social). Measured by script only.
- Safari, Firefox, a real phone, print, email apps, screen reader, real Reduce motion setting.
- The animated mark options moving (static captures only).
- The PowerPoint and Word templates (not part of this pass).
- A person reading the kit.

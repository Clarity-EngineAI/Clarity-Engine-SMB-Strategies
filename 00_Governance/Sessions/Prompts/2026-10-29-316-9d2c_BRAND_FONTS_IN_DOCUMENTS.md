Brand fonts in documents: resume Clarity Engine from 00_Governance/Sessions/Prompts/2026-10-29-316-9d2c_BRAND_FONTS_IN_DOCUMENTS.md.

**DONE (marked 14 Nov 2026 by audit 2 part 2, CE-AUDIT2-20261114; evidence: 1658cc8d). Do not resume from this file. The live handoff is `00_Governance/NEXT_SESSION.md`.**

Task CE-S307-LOGOKIT-20261028-9d2c, Stage 5 rework. Model: Claude Sonnet 5.5, reasoning high, Mac. Plain NZ English, no em dashes, no emojis. Open every report with Done, Next, Decision needed.

## Objective

Replace Arial with the locked brand fonts in every document, template and kit example. Headings PP Frama Regular (400). Reading text PP Neue Montreal Regular (400); labels and buttons Medium (500). Never bold.

## Decision (Brad, 29 October 2026)

D-DOCFONTS-316-9d2c, recorded at the end of `01_Brand_System/Current/FONT_DECISION.md`. Brad: "I DO NOT want arial as the font for documents! it should follow the style guide!" and "Confirm the recommended path: rebuild all documents and templates in PP Frama and PP Neue Montreal."

## Files that set Arial (grep of 29 October 2026)

- Templates: `01_Brand_System/Current/LOGO_BRAND_KIT/TEMPLATES/build_word.js`, `build_slides.js`, then rebuild the three .docx files and the .pptx.
- Kit: `KIT/kit.css`, `KIT/examples/ex.css`, `KIT/index.html`, `04-type.html`, `07-applications.html`, `08-examples.html`, `09-icons.html`, `README.md`.
- Examples: business-card, cheat-sheet, flyer, letter, newsletter, `email/newsletter.html`, setup-plan, signature, slides, social, website.
- Rule text: `01_Brand_System/Current/BS1-draft-2/BRAND_SYSTEM.md` lines 103 to 108 (font use table). Update to match the new decision.

Re-run the grep first; trust it over this list.

## Limits

- Email: keep a backup font at the end of the font list (email apps only show fonts on the reader's computer). Draw and check the design in the PP pair.
- Word and PowerPoint name the font; they do not carry it. Check how they look on this Mac with the fonts available. Do not embed font files in the .docx or .pptx until the licence is read.
- Licence unread: nothing goes to a client or outside until Brad sends the Pangram order number, plan name and terms. Never git add `01_Brand_System/Current/fonts/` or `fonts-local/`. Do not install fonts system-wide without Brad's yes.
- Do not touch the logo, master files, colours, the website, the form, AGENTS.md, CURRENT_DESIGN_GUIDE.md or DESIGN_GUIDE_HISTORY.md.
- The design critique (`2026-10-29-315-9d2c_DESIGN_CRITIQUE.md`) may be running in another session. One writer at a time: do not edit a kit file while that session holds it, and do not git add NEXT_SESSION.md or the manifests.

## Checks

- Grep shows no Arial left except email backup lists.
- Kit check (`TESTS/kit_check.js`) and wrap check clean at 375 and 1200 px.
- Each rebuilt Word and PowerPoint file opened in Word or PowerPoint for Mac, saved as PDF, every page looked at; line endings re-read (PP Neue Montreal is wider than Arial).
- List what was not checked.

## Approval gate

Rebuilt files stay Review. Brad approves. Sending any file outside waits for the licence check.

Recommended next-session model: Claude Sonnet 5.5. Reasoning level: high. Reason: mechanical font swap across many files plus page-by-page visual checks.

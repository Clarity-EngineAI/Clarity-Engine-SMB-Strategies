In plain words: the Word and PowerPoint templates look right on Brad's Mac, but the kit's A4 pages print onto the wrong number of sheets, the five website cheat sheet PDFs are still in the old brand, and the setup plan is missing section 2.

# Audit session 4: print and office documents

Task CE-S307-LOGOKIT-20261028-9d2c, Stage 5 independent audit, session 4 of 7. 29 October 2026 (S321). Audit only: no kit, template, website or form file was changed. Nothing approved.

Done: Word files opened in Word for Mac and saved as PDF; the slides opened in PowerPoint for Mac and saved as PDF; the five website PDFs and two form PDFs read and looked at; the four A4 kit pages printed to PDF through Chrome's print engine (served on port 18309); fonts read out of every file mechanically; colours measured. Coverage: `AUDIT_LEDGER.md` rows 148 to 166.

Next: Claude runs audit session 5 (email, social and screen backgrounds).

Decision needed: none to start session 5. Two items need Brad later: a yes before any paper print proof (row 165), and the font licence terms (finding 4.4).

Not checked: a paper print (needs Brad's yes; best done after 4.1 is fixed); Word or PowerPoint on Windows; Keynote, Pages or Google Docs; a computer without the brand fonts installed (shown indirectly, see 4.4); Safari's or Firefox's print; screen reader in Word or PowerPoint; the print dialog by eye (Chrome's engine was used headless, the same engine the dialog uses).

Detector: ran in reduced mode (parser modules missing), 0 results on the four A4 pages and `ex.css`. An undercount, not a clean result.

## Findings, most serious first

**4.1 The kit's A4 pages print onto extra sheets (serious).** Printing `KIT/examples/cheat-sheet.html`, `flyer.html` and `letter.html` gives 2 pages each instead of 1; `setup-plan.html` gives 7 instead of 5 (`pdfinfo` on each print). The phone hint "Swipe sideways to see the whole thing at a readable size." prints at the top of every first page. It comes from `examples/ex.css` line 23, inside `@media(max-width:767px)`, and the print rules at lines 70 to 79 do not hide it. The hint pushes each page down, so the footer, the flyer's gold "Book a first chat" band and the setup plan's gold cover band spill onto the next sheet. Why it matters: anyone who prints an example to show a client gets a broken page with a phone instruction on it. Fix: hide the hint and the phone min-width in print, and stop the last page forcing a blank sheet. The fix is not tested.

**4.2 The five cheat sheet PDFs on the website are in the old brand (serious).** `Website_v8_1_TypeUI_Working_Copy/downloads/clarity-engine-{chatgpt,claude,copilot,gemini,grok}-cheat-sheet.pdf`, made 12 October 2026 with ReportLab. Each shows the old "ce clarity engine" mark and the old line "BUSINESS, SWITCHED ON.", green example boxes, and the fonts DM Sans, Space Grotesk and Helvetica (`pdffonts`). Reader text also carries: the internal code in every footer ("CE-QG-01 / v0.1" to "CE-QG-05 / v0.1"); a staff note in client copy, "confirm suitability before client use." (lower-case start); a raw placeholder, "replace {{business.name}} with your business name"; and the file title ends "| Review" (shows in the PDF viewer's title bar). The ChatGPT sheet has "[paste a enquiry]". Why it matters: these are the public downloads; they contradict the new brand and look unfinished. Fix: rebuild the five from the new cheat sheet template, one per tool, with no codes or staff notes.

**4.3 The setup plan has no section 2 (serious).** The contents page of `TEMPLATES/clarity-engine-setup-plan.docx` lists "2 What we will set up first 3". The body goes from "1 · What we heard" to "3 · The first six weeks" (`build_word.js` lines 281 and 289); "What stays with people" (item 4) is only a note box, and "Next step" (item 5) appears as "Ready when you are" with no number. The same gap is in `KIT/examples/setup-plan.html` (contents line 67; kickers "1 · What we heard", then "3 · The first six weeks"), which session 1 marked as findings 1.2 and 1.3 only. The page numbers are typed, not a Word contents field (search for `instrText` in `document.xml`: 0 hits), so they go wrong once the plan is filled. Why it matters: the plan's central promise, what gets set up first, is missing, and the contents points to a page that does not have it. Fix: write section 2, number 4 and 5 or drop them from the contents, and use a Word contents field.

**4.4 The brand fonts are not inside the Word or PowerPoint files (serious, held on the licence).** No `embedTrueTypeFonts` in any `word/settings.xml` and no font files in the `.pptx`. On a computer without PP Frama and PP Neue Montreal, Word and PowerPoint quietly swap in another font. This was seen happen: PowerPoint had been open since before the fonts were installed (22:44 against 00:34), and its first PDF used Calibri on all nine slides. After a restart it used the brand fonts. Embedding waits on the licence: `01_Brand_System/Current/CONFLICTS.md` line 36 says "the plan bought is unknown, and the earlier note says embedding and sharing have conditions". Why it matters: a client opening the `.docx` or `.pptx` sees Calibri or Times, which D-DOCFONTS-316-9d2c rules out. Fix: until the licence is read, send clients PDFs only and say so in `KIT/README.md` and the example pages; once it is read, embed if allowed. Brad's part: the licence terms from the Pangram receipt.

**4.5 A slide picture's description is a file path from this Mac (moderate).** In `TEMPLATES/clarity-engine-slides.pptx`, layouts "CE Title" and "CE Closing" give the background mark the description "/Users/admin/Developer/____Clarity Engine Business Setup/01_Brand_System/Current/LOGO_BRAND_KIT/MASTER_FILES/png/ce-mark-white-256px@3x.png". A screen reader reads it out, and anyone who gets the file sees the folder path. Fix: mark the background mark as decorative in `build_slides.js`.

**4.6 Slide 7 shows a build note as real text (moderate).** "Photo from the image library: a real working moment, no posed smiles" is added as slide text (`build_slides.js` line 228) and shows in the PDF. Why it matters: it reads as a note to the designer, not to the audience. Fix: keep it as the picture box's prompt only (prompts do not show or print), or remove it.

**4.7 Slide text is small for a room (moderate).** Measured run sizes: bullets and column text 15 pt, labels 11 pt, page numbers 10 pt, on a 13.3 inch slide (slides 3, 4, 7). Fine on a laptop, hard to read on a meeting-room TV. Fix: body text 20 pt or more.

**4.8 There is no guide to the Word fields (moderate).** The setup plan has fields such as "{{n1}}", "{{n1.words}}", "{{heard.check_this}}" and "{{tool1.change}}". The example pages say only "Replace each {{field}} before sending." (`KIT/examples/setup-plan.html` line 141). A search of every `.md`, `.html`, `.js` and `.json` file in the project for "n1.words", "heard.check_this" or "plan.first_step" finds only `TEMPLATES/build_word.js`. Why it matters: Brad cannot tell what "{{n1}}" should hold without reading code. Fix: a short field list, each field with one example answer.

**4.9 The Word files have no language set (minor).** No `w:lang` in `styles.xml`, `document.xml` or `settings.xml` of any of the three files. Spell check then follows the computer, often US English, so "colour" and "organise" get flagged. Fix: set English (New Zealand) in the styles.

**4.10 Small reading text in the Word styles (minor).** `CEKicker` and `CENoteLabel` 8 pt, `CESmall`, `CEFrom` and `CECoverSmall` 8.5 pt, `CEPrompt` 9 pt, table text 9.5 pt. Body is 10.5 pt, which is fine. "Prepared for {{business.name}}" on the cover is 8.5 pt. Fix: 10 pt for anything a reader needs; keep 8 pt for labels only.

**4.11 Six pictures in the setup plan share one drawing number (minor).** `wp:docPr id="1"` appears six times in `document.xml`. Word for Mac opened it without a warning here; some versions offer to "repair" such files. Fix: unique numbers in `build_word.js`.

**4.12 Arial in two hidden places in the slides (minor).** The bullet dot uses Arial (`slideMaster1.xml`, `buFont typeface="Arial"`, seen as ArialMT on slide 3 of the PDF) and the chart's default text is Arial (`ppt/charts/chart1.xml`). The chart labels printed in the brand font, but a new chart or a reset may show Arial. Fix: set both to PP Neue Montreal. The Arial lines in the theme are language fallbacks (Arabic, Hebrew, Armenian, Vietnamese) and are fine.

**4.13 PowerPoint lists a tenth layout called "DEFAULT" (minor).** Layout 1 is "DEFAULT" with nothing on it, ahead of the nine "CE" layouts. Fix: remove it in the build.

**4.14 The form's test PDFs confirm finding 3.2 (adds detail, not counted twice).** `Tests/exports/Clarity-Engine-discovery-r7.pdf` (29 pages) and `Clarity-Engine-workflows-r7.pdf` (21 pages), A4 landscape, 13 October 2026, sample data. Fonts Helvetica and Liberation Sans; no logo, only "CLARITY ENGINE" in small capitals; codes such as "task-1" and "[task-3]"; "Source revision 7"; the footer "Source version is recorded in the content". These are old test files, so the live report (3.2) is what matters; its fix covers these.

## What held up

- Word: all three files open in Word for Mac and save to A4 PDF: letter 1 page, cheat sheet 1 page, setup plan 5 pages. Only PP Frama and PP Neue Montreal in the PDFs. Theme fonts PP Frama and PP Neue Montreal; theme colours match the kit (`build_word.js` lines 20 to 23).
- PowerPoint: nine slides, 16:9, brand fonts after a restart, one gold thing per slide.
- Contrast, measured: slate on white 7.05, slate on mist 6.18, ink on kōwhai 10.29, ink on foam 15.2, chalk on ink 16.84. All pass for small text.
- The letter and the Word cheat sheet: wording plain, te reo greeting and sign-off correct ("Kia ora", "Ngā mihi"), no internal codes.

## Background

- Method: `00_Governance/Sessions/Prompts/2026-10-29-317-9d2c_IMPECCABLE_FULL_AUDIT.md`; this session's prompt `00_Governance/Sessions/Prompts/2026-10-29-320-9d2c_AUDIT_S4_PRINT.md`.
- Working PDFs and page pictures are in the session scratchpad and were not kept. Word and PowerPoint copies were made in their own app folders (`~/Library/Containers/com.microsoft.Word/Data/ceaudit/`, `.../com.microsoft.Powerpoint/Data/ceaudit/`) so the apps could save; the originals were not opened for editing.
- PowerPoint was quit once (no presentations open, checked first) and reopened, to load the fonts.

# Checkpoint: brand kit version 2, Part A finished (S310, 28 October 2026)

CE-S307-LOGOKIT-20261028-9d2c, Stage 5 Part A finish. Manifest v4.50. Status: REVIEW, not approved. Claude (Opus 5.5), no subagents.

In plain words: Part A is finished. The PowerPoint template is built and checked in PowerPoint, the last ten pages were looked at, and six faults were fixed.

Brad's decisions this session (28 October 2026, in chat):
- Yes to installing pptxgenjs, in the scratchpad only. Installed: pptxgenjs 3.12.0 and jszip (npm, scratchpad); python-pptx, lxml, defusedxml, Pillow (venv, scratchpad). Nothing installed globally.
- Order: Part A finish, then Part B design (icons, images, movement, animated mark), then ONE impeccable critique over everything, then Brad reviews. Replaces step 4 of the S309 prompt (critique before Part B).
- Brad wrote "i use microsoft word" mid-task. Read as: he wants Word templates for the documents, as there is now a PowerPoint one. Not yet confirmed; the next session asks first.

Done:
- `01_Brand_System/Current/LOGO_BRAND_KIT/TEMPLATES/clarity-engine-slides.pptx`, nine layouts, built by `TEMPLATES/build_slides.js`. Validator: "All validations PASSED!". Exported to PDF by PowerPoint for Mac and every slide looked at; three faults fixed (lone "AI", chart over page number, section slide high).
- Ten pages looked at at 375 (inside a 375 px frame: headless Chrome on Mac will not go below about 500 px) and 1200 px. Fixed: list numbers on the wrong line (`kit.css` `.sent` vertical-align top), signature preview cut off on a phone, pager links touching the screen edge (`kit.css` `.pager`), wrong pager links on six example pages, Slate on kōwhai 4.12 to 1 in Colour in use (now ink), examples index footer label.
- Checks after fixes: `TESTS/wrap_check.html` "TOTAL fails 0", negative control "66 fails ... PASS"; `TESTS/kit_check.html` 44 runs, every page clean except the logo chapter's deliberate bad examples.
- `KIT/README.md` section "Stage 5 Part A finish" and the review record updated.

Not checked: PowerPoint on Windows, Keynote, Google Slides, real phone, Safari, print, Outlook, Gmail, Apple Mail, screen reader, a person using the template. LibreOffice on this Mac cannot open any .pptx (even a blank test file).
Saved to git: this task's brand kit files, the template, the review record, this checkpoint and the next prompt, on claude/step5-connect-302. Held back: PROJECT_MANIFEST.md, NEXT_SESSION.md and NEXT_SESSION_MANIFEST.md, because they also carry other sessions' unsaved entries (S303 to S309).
Still open for Brad: confirm the phone, email and website in the signature draft; the wordmark font licence (no public use of the lockup, including the template).
Next prompt: `00_Governance/Sessions/Prompts/2026-10-28-310-9d2c_PART_B_DESIGN.md`.

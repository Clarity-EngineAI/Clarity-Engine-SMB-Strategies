# CE-S104 persistence checks

Status: Review. Task-only QA, 12 October 2026, Pacific/Auckland.

## Method

The script `persistence-regression.mjs` launches installed Google Chrome through the bundled Playwright browser automation package. It uses only local files and sample data. Whole-browser close means calling the browser-process close method and launching another browser process with a new temporary profile/context. This is stronger than reloading a tab. It does not establish behaviour in Kyle's browser until his intended browser is known.

Default input is `../Forms/Owner_Discovery.html`; optional arguments are input path and unique run name. Evidence is written under `runs/<run name>/`. All input is sample data, including Māori text and hostile markup intended to remain plain text.

## Saving behaviour

There is no automatic save, browser storage or online service. Save a draft downloads a complete editable HTML file containing the form, embedded assets and answer JSON. The existing tab remains unsaved until the user explicitly records that they reopened and checked the downloaded file. A later edit restores the warning. A download request does not prove that a file was stored successfully. The newest downloaded file must be reopened and checked before closing the old tab. File deletion, browser download restrictions and incorrect storage choices remain outside the form's control.

Separate review copies preserve answers as a readable summary and store reviewer/correction text in their own JSON. They are not editable-assessment imports. Keep the editable assessment file as well. The coordinator corrected the older review-copy behaviour that cleared its warning immediately on requesting a download.

## Independent runtime review

- The original runtime reconstructed only active fields and could silently drop fields removed from the schema. The candidate retains retired IDs and values in their original collection, and displays original wording with each old answer. New answers do not reuse old permission fields.
- The candidate uses explicit 1.0 and 1.1 compatibility maps for required fields and resume-section identity. New fields start blank.
- Unsupported answer IDs, unsupported repeated-field IDs, malformed lists, duplicate IDs, invalid dates and malformed legacy data reject before assignment to live state.
- Earlier owner versions remain a separate full archive and require new notes and recording choices. Original task drafts and archive fields remain readable.
- Imported JSON is data, not executable code. Text rendering and JSON escaping keep sample script/image payloads inert.
- Removal undo is only available within the current open tab; removed items are not an enduring archive. This matches the explicit removal confirmation.

## Limits

Automated browser checks and read-throughs are not a participant trial. Safari, Firefox, physical devices, client download policy and client storage/backup arrangements are not verified. Visual inspection of screenshots and PDFs is separate from a successful test/build. No external records, accounts, permissions, publication, sending or distribution were changed.

## Final frozen-candidate result

`runs/final3/RESULTS.json`: PASS, ten groups, installed Google Chrome 155.0.8059.39. Start and end SHA-256 matched:

`7dd3fdc50f3737d257f76db965c562da1466e3c60c7a7e940cc85cf0e19f5de2`

This run includes whole-browser restarts for incomplete files, populated/moved files, second-session saves, owner migration and separate review corrections. It checks all active field values, three of every repeated record type, four workflow steps per workflow, long answers, Māori text, punctuation and inert hostile markup. It checks all 1.1 original answer/repeated-field/step keys individually, 1.0 original data with all eight resume locations, and owner 0.4 original answers/unknown IDs/task drafts/archives with new permission choices.

All field controls have associated labels. Tab from Save draft reaches the import control. Keyboard Enter moves a step and focus follows that step. Save/check/print privacy choices, cancelled replacement, nine invalid or unsupported imports, all-record removal undo and step reorder/removal undo pass. Review corrections and reviewer name persist after reopening, and both are present in print-only text. Four viewport widths (1440, 768, 390 and 320 px) and all expanded sections fit horizontally. No browser page errors or external requests occurred.

I visually inspected `runs/final3/workflow-desktop.png` and `runs/final3/xebra-mobile.png`. Questions, hints and fields are readable; record summaries wrap; mobile long text remains inside its field; controls are restrained and aligned. Desktop save controls remain visible. These are selected viewport inspections; coordinator owns all-output/printed-page visual checks.

An earlier candidate run `runs/final/RESULTS.json` retains a harness timeout after nine immediate invalid-import/download cycles. Focused reproduction in `diagnose.mjs` showed the cancelled replacement preserved the live answer and saving requested a download correctly. The harness now compares every rendered value and progress after each rejection, then downloads once to compare the complete data structure. `final2` and the frozen `final3` both pass. The precise cause of the earlier download timeout was not established; browser download throttling is a possibility, not a confirmed finding.

No further persistence, validation or code-boundary blocker was found in independent runtime review. This does not confirm a successful client download, client storage/backup policy, participant usability or untested browsers.

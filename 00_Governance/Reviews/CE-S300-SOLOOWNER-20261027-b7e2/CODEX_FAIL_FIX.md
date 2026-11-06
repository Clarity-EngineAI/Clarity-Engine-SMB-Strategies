# Fix for the Codex FAIL (27 October 2026)

Done: CE-Q05-08 hint in `02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/full-questions.json:343` now reads "Describe the steps in order. Add one step at a time." (Codex's wording). Nothing else in the file changed.

Test: `test_solo_owner.py` has a new test for this line. `python3 -m unittest test_solo_owner`: 5 run, OK.

Full set with this computer's Python: 144 run, 5 fail (3 errors: missing PIL, pypdf, reportlab; 2 fails in test_four_corrections and test_download_permissions). These are the missing PDF and picture tool failures (F09); I did not re-run on the Codex runtime, where the set passed (143 run, OK) before this fix. Codex should re-run to confirm 144 OK.

Still open: Finding 1 (blank-form handling terms wording) waits for Brad. Step 3 is not approved yet.

## Brad's approval and the terms change (27 October 2026)

Brad approved step 3 in chat: "I approve step 3. Copy the sample record's CE-S139 terms to the blank record, then switch the launcher and button together." (D-STEP3-APPROVED-300-b7e2). Covers step 3 and this one change only. Not the guides (step 4), client release or publication.

Changed (local form folder `02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/`):
- `launch.py`: the sample terms are now one shared block (`HANDLING_TERMS`); a new blank record gets them at first launch if its terms are empty (`apply_blank_terms`). Filled terms are never replaced.
- `OPEN_FORM.command` now uses `--mode blank`; `web/reopen.js` now opens port 8773.
- `test_solo_owner.py`: 6 tests, OK (launcher and button agree on blank; blank gets terms; edited terms are kept).
- Real run: `launch.py --mode blank` created `.local/privacy-blank.sqlite3` and its settings row `terms` holds the sample wording.
- Full set, this computer's Python: 145 run, same 5 failures as before (missing PIL, pypdf, reportlab; test_four_corrections; test_download_permissions).

Originals and SHA-256: `originals_terms_step/`.

Not done: no one has opened the blank form in a browser after the switch; Codex has not checked this change; the blank form's handling terms match the original launch.py seed wording exactly. The terms name "Clarity Engine local reviewer" as reader.

## Accept button fix (27 October 2026)

Fault found by a browser test: on the blank form, "Accept and begin discovery" did nothing. The page sent empty recording and AI answers; the server rejected them (400, "outside the assigned form", `model.py:212`) because only notes and sharing are proposed uses.
Fix (one change, `web/app.js`, in `save()`): empty unanswered answers that are not on this form are dropped before saving. Original and SHA-256: `originals_accept_fix/`.
Re-test in a browser (blank form): tick agreement, Accept -> save 200, section 2 opens "Saved version 1"; typed a business name, Continue -> save 200, header shows the name. 6 focused tests OK; full set 145 run, same 5 failures as before (missing PIL, pypdf, reportlab; test_four_corrections; test_download_permissions).
Test data ("Test Bakery") was removed: the blank record files were moved to the scratchpad, so the next launch starts a fresh blank record with the terms.
Not done: sections 3 to 13 not tried; no real owner trial; no Codex re-check of this change; no new automated test for the button (the tests do not run the page script). Not committed.

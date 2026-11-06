# Step 3: form fit for a solo owner (CE-S300-SOLOOWNER-20261027-b7e2)

27 October 2026. Status: REVIEW. Brad's "yes" authorised the form fixes in the step 3 prompt only.

Done: 30 lines that depended on a facilitator are reworded, so an owner on their own can finish the form. The "No extra limits" tick box was seen working in a browser.

Not fixed: the "Getting started" page and OPEN_FORM.command still open the sample business. See Finding 1.

## What changed (local form code, 02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/)

- `full-questions.json`: 30 lines in 29 fields. 14 were the same "Your facilitator will help check anything unclear" sentence; now "If you are unsure, choose I don't know yet and add a short note. You can come back to it." The rest now speak to the owner ("Find a responsible person...", "Take one check at a time") or name Clarity Engine as the one who records ("Clarity Engine records..."). No question, id or saved answer was touched: 151 ids, all unique. The prompt said 23 questions; the file has 29 fields with 30 lines.
- `test_solo_owner.py` (new, 4 tests).
- Launcher and "Open form" button: tried, then put back (Finding 1). Both match the saved originals by SHA-256.

## Finding 1 (needs Brad)

OPEN_FORM.command and the Getting started "Open form" button both open the sample record (`--mode walkthrough`, port 8772). Switching them to the blank record (port 8773) does not help: its handling terms are empty (`design-blank.sqlite3` has no terms), so the screen shown is "Clarity Engine: edit handling details" with empty boxes, which only Clarity Engine can fill. The sample record already carries filled terms.

Recommended path: Brad confirms the wording of the handling terms for a new blank record (copy the sample record's CE-S139 terms), then a short follow-up sets them and switches the launcher and button together. This is privacy wording, so I did not write it myself.

## Checks (all quoted from files in this folder)

- Before: `BASELINE_FULL_RUN_BEFORE.txt` 139 run, OK (earlier handover said 5 fail from missing PDF tools; with the Codex Python runtime none failed).
- New tests on the saved originals: 4 of 6 failed (`NEW_TESTS_BEFORE_FIX.txt`, run with the first 6-test version, which also had launcher tests). Final version has 4 tests, 4 pass.
- After: `FULL_RUN_AFTER.txt` 143 run, OK.
- Node tests: question retention 8 passed, save concurrency 14 passed (`NODE_TESTS_AFTER.txt`).
- Browser: blank form opens with "Business name not yet provided"; "No extra limits" tick seen and ticked, no page errors (`browser/tick_after.png`).

## Not tested

- `test_collaboration_browser.cjs`, `test_save_feedback.cjs`, `browser_check.mjs`, `owner_workflow_browser.mjs`: need access-link config files that were not available; not run.
- No real owner has tried the reworded form. A read-through is not a participant trial.
- The wording still says "we can work through the rest together" on the first page. It is about Clarity Engine, not a facilitator; left as is.

## Originals

`originals/` with `ORIGINALS_SHA256.txt` (full-questions.json, OPEN_FORM.command, START_HERE.html, test_opening.py, launch.py, web/app.js, web/reopen.js).

## Paste into Codex

Check step 3 (CE-S300-SOLOOWNER-20261027-b7e2) in /Users/admin/Developer/____Clarity Engine Business Setup. Read `00_Governance/Reviews/CE-S300-SOLOOWNER-20261027-b7e2/REVIEW.md`. 1) Diff `full-questions.json` against `originals/full-questions.json`: confirm only the 30 facilitator lines changed, ids and titles are identical, and no sentence now promises something the form does not do. 2) Confirm OPEN_FORM.command and web/reopen.js match the SHA-256 in ORIGINALS_SHA256.txt. 3) Run `test_solo_owner.py` against the originals folder copy to confirm it fails there. 4) Run the full Python set and report the count. 5) Tell me if Finding 1 is right: the blank record has no terms. Report PASS or FAIL with quoted evidence for each. Change nothing.

Paste into Codex

Check saved-answer repairs (step 2 of 6): independently check Claude's F06 and F01 repairs in the Clarity Engine form.

Folder: /Users/admin/Developer/____Clarity Engine Business Setup
Task ID: CE-S299-PROTECTANSWERS-20261027-a3c6. Status: Review. You check only; do not edit code or shared records.

# What changed

Form code folder: `02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/`. Originals with SHA-256 are in its `revisions/CE-S299-PROTECTANSWERS-20261027-a3c6/originals/`. Compare with `diff`.

- F06 (failed save shows unsaved answers): `server.py` Store.save now builds the next version in a copy and rolls back on any insert or commit failure.
- F01 (typed "None" looks like any limit; blank passed): new field `consent.no_limits` in `model.py` (select, only option Yes). `model.check_restrictions` now holds unless that tick is answered Yes and no written limit exists. `server.py` visible_fields shows the tick wherever the limits question shows. `web/app.js` adds a "No extra limits" tick box under the limits question and changes that question's hint to point at it.
- Tests: new `test_protect_answers.py`. Sample owners who already say Yes to notes now also tick No extra limits in `test_app.py`, `test_privacy.py`, `rehearsal.py` and `collaboration_demo.py`.

Source finding: `10_Deployment_and_Testing/Review/CE-S279-TESTAUDIT-20261025-c5d8/continuations/2026-10-27-e7b4-pair-wiring-audit-v0.1/FINDINGS_AND_FIXES.md`, F01 and F06.

# Check this

1. Run every `test_*.py` in the form folder. Compare with `BEFORE_FIX_TESTS.txt` and `AFTER_FIX_TESTS.txt` in this review folder. Expected: the only failures are the 5 caused by missing Pillow, ReportLab and pypdf (F09), same as before the fix.
2. F06: confirm no caller relied on `incoming` being changed in place (Claude's check: the server callers use the returned record; `launch.py`, `walkthrough.py` and `rehearsal.py` ignore the result and do not reuse their copy). Confirm the conflict path still keeps incoming answers.
3. F01: confirm typed text such as "None" never counts as the tick, a blank or withdrawn tick holds, written limits or unknown/declined/deferred/conflict states hold, and a hold never blanks a saved answer.
4. Confirm no other consumer of permission skips `check_restrictions` (`App.permitted`, `check_sharing`, the recipient path near `server.py` line 139).
5. Say whether the test-fixture changes only add the tick to owners who already gave permission, and do not weaken any test that checks a hold.

# Not tested by Claude

The browser tests (`*.cjs`, `*.mjs`) were not run. The tick box has not been seen or clicked in a browser. Existing saved records with a blank limits answer will now wait until the owner ticks the box; nothing migrates them.

# Report

Write `CODEX_CHECK_RESULT.md` in this review folder only if Brad hands you that write; otherwise report in chat: PASS or FAIL per check, with file and line.

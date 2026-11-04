# Step 5: connect the form to the guides (CE-S302-CONNECT-20261027-e5a9)

27 October 2026 Pacific/Auckland. Status: REVIEW. Brad agreed the plan in chat: "Yes, build step 5 as planned."

Done: the form now saves the client's chosen reply style, and Instruction setup shows it. Brad's guide no longer says the form cannot save it.

## What changed

Local form code, `02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/` (stays local-only):
- `model.py`: two new questions in Experience with AI. `reply.style` "Which everyday reply style would you like?" with Quick update, Plain explanation, Step by step, Help me decide, I don't know yet. `reply.tried` "Which styles did you try before choosing?" shows only once a style is chosen.
- `web/app.js`: Instruction setup shows "Chosen reply style: ..." or "Reply style: not chosen yet. Suggest Plain explanation...". It does not change any instruction text.
- `test_reply_style.py` (new, 6 tests).
- `test_first_corrections.py` line 59: expected count 77 is now 84. That test runs 7 checks on every conditional question; `reply.tried` is one more conditional question, so 7 more checks ran and passed.

Accepted guide pair 0.2 (two lines, reason recorded in its `REVIEW.md`):
- Brad guide section 6: "the form cannot save it yet" is now "save it in the form under Experience with AI".
- Setup record reply-style line adds "(also saved in the form, under Experience with AI)".

## Checks (files in this folder)

- `BASELINE_FULL_RUN_BEFORE.txt`: 145 run, OK.
- `NEW_TESTS_BEFORE_FIX.txt`: 6 run, 3 fail and 1 error before the change. "Unlisted style is refused" passed before too, because the form refused the unknown question; it is a guard, not proof of the change.
- `FULL_RUN_AFTER.txt`: 151 run, OK.
- `NODE_TESTS_AFTER.txt`: question retention 8 passed. Save concurrency stops with "Cannot read properties of undefined (reading 'resolve')". `SAVE_CONCURRENCY_ON_ORIGINAL.txt` shows the same error on the untouched original `app.js`, so this change did not cause it. Step 3 recorded 14 passing; why it fails now is not known.
- Browser, on a throwaway copy of the blank record in the scratchpad (the real `.local` records were not touched): chose Plain explanation, the follow-up question appeared, saved as version 2, reloaded and both answers came back. Instruction setup showed "Chosen reply style: Plain explanation." No page errors. Picture: `browser/instruction_setup_style.jpg`.
- Guide: "cannot save it yet" 0 matches; new wording present once in each file; 0 em dashes.

## Not done or not tested

- The chosen style is not put into the account instructions text. That needs the account wording agreement and is not approved.
- Not run: screen reader, beginner read, real owner. Browser tests that need access-link files were not run.
- Left out on purpose (separate scope, see `FORM_TO_GUIDE_CONTENT_MAP.md`): per-use receipt, voice and visual bridge, choosing several accounts or projects, whole-text length gate.
- Save concurrency test failure above is not fixed.

## Originals

`02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/revisions/CE-S302-CONNECT-20261027-e5a9/originals/` holds `model.py` and `app.js` with `ORIGINALS_SHA256.txt`. After: model.py 9d5b7e6d...45bd34, app.js d04e00cb...8ae91a.

## Approval

Brad approving step 5 covers these form changes and the two guide lines. It does not cover account instruction text, step 6 (release) or publication.

## Paste into Codex

Check step 5 (CE-S302-CONNECT-20261027-e5a9) in /Users/admin/Developer/____Clarity Engine Business Setup. Read `00_Governance/Reviews/CE-S302-CONNECT-20261027-e5a9/REVIEW.md`. 1) Diff `model.py` and `web/app.js` in `02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/` against `revisions/CE-S302-CONNECT-20261027-e5a9/originals/`: confirm only the two questions and the one Instruction setup line changed, and the four style names match client reference section 4 exactly. 2) Run `test_reply_style.py` and the full Python set; report counts. 3) Confirm the 77 to 84 count change is explained by one new conditional question. 4) Run `node test_save_concurrency.cjs revisions/CE-S302-CONNECT-20261027-e5a9/originals/app.js` and say whether it fails the same way on the original. 5) Diff the two guide files in `full-pair-v0.2` against commit `101b62de`: only the two recorded lines changed. Report PASS or FAIL with quoted evidence for each. Change nothing.

Finish the form first, part 1 review: resume Clarity Engine from 00_Governance/Sessions/Prompts/2026-11-10-FORM_FIRST_PART1_REVIEW.md.

Written 10 November 2026, 5:55 PM NZDT. Manifest: top entry of `00_Governance/PROJECT_MANIFEST.md` (10 November 2026, 5:55 PM). Checkpoint: `00_Governance/Sessions/Checkpoints/2026-11-10-FORM_FIRST_PART1_BUILT.md`. Replaces `2026-11-10-FORM_FIRST_PART1_BUILD.md` (kept).

Task ID and status: CE-FORMFIRST-PART1-20261110, built, Review. Waiting on Brad.

Recommended next-session model: Claude Sonnet 5.5.
Reasoning level: medium.
Reason: the session is Brad's review of screenshots and, at most, owner-facing wording changes in the form, then a rerun of the tests.

## Objective

Take Brad through part 1, record his answer, and make only the corrections he asks for. If he approves, part 2 can start in a new session.

## Sources, in order

1. `02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/revisions/CE-FORMFIRST-20261110/REVIEW.md` in worktree `.claude/worktrees/chatgpt-business`, branch `claude/form-platforms-chatgpt-20261030` (last commit dd521ae6; check `git log -3` and `git status` first).
2. The screenshots linked from REVIEW.md (`screenshots/`).
3. `02_Discovery/Review/CE-SETUPPLAN-PURPOSE-20261110/CHANGE_PLAN.md` on `claude/website-rethink-20261104`, only if Brad questions what was planned or for part 2's wording.

## Approvals in force

- D-SETUPPLAN-FORMFIRST-20261110 (part 1 build; part 2 after Brad's review), D-SETUPPLAN-CHANGEPLAN-20261110, D-SETUPPLAN-COVERAGE-20261110, D-DOCHEADER-20261110, D-OUTPUTSPLAN-20261103, D-AIPOLICY-B1-20261107, D-FORMNEXT-20261109.
- Setup plan step 1 (CE-SETUPPLAN-STEP1-20261110) stays Review; its samples are rebuilt from finished records in part 2.

## Questions for Brad

- Does the owner's last page read kindly, without making the owner feel they have done something wrong?
- Is anything missing from the "kinds of private information" tick list, or worded so an owner would not recognise it?
- Does "Waiting for your review" tell you clearly what you still have to do?
- The "Which towns, regions or countries" hint mentions an "I don't know yet" choice owners do not have. Fix it now, or in part 2?

## Constraints

- Corrections only within what Brad asks. Keep the completeness rule, the retired questions and the old-answer carry-over exactly as built unless he says otherwise. No answer is deleted or rewritten from old text.
- `pack.py` stays unchanged in this session; part 2 changes it.
- Tests: from the worktree form folder, `"<main copy>/02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/.venv/bin/python" -m unittest`. Expect 221 tests with the same 9 local-file failures; any new failure stops the change.
- Fictional sample data only. Plain NZ English, no em dashes. Owner text short and free of AI terms.
- Shared records on `claude/website-rethink-20261104` in the main copy; take `.git/clarity-engine-save.lock` first.

## Output and location

- Brad's answer recorded in REVIEW.md (approval section with date and scope), plus any wording corrections in `web/app.js` or `model.py`, committed and pushed on the form branch.

## Checks

After any change: `node --check web/app.js`, the whole suite, and new screenshots of the changed screen at 375 px and 1000 px. Use Playwright with the local Chromium (`/Users/admin/Library/Caches/ms-playwright/chromium-1248/chrome-mac-arm64/Google Chrome for Testing.app/Contents/MacOS/Google Chrome for Testing`) and a throwaway server outside the repo; the Cursor browser's set widths tiled the captures.

## Next action

Give Brad the review file link, the four screenshot groups and the four questions above.

## Approval gate

Brad's approval permits using the completeness rule, the open-question screens and the four rewritten questions, and starting part 2 (setup plan refuses an unfinished form, shared permission check, "Still to find out" removed, new protection answers turned into settings, samples rebuilt from finished records). It does not permit client use, card rechecks, backup and export provider research, the training plan, workflow sequences, focus pages, the button or the "What we found" tidy-up.

## Close-out

Manifest, checkpoint, successor prompt (part 2 build if approved), NEXT_SESSION_MANIFEST, NEXT_SESSION, FIND_IT if a current file moves, scope summary if Brad's answer changes scope. CE-130 save of shared records on `claude/website-rethink-20261104`.

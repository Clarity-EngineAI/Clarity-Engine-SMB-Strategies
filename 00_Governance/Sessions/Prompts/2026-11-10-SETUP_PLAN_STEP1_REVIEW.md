Setup plan step 1 review: resume Clarity Engine from 00_Governance/Sessions/Prompts/2026-11-10-SETUP_PLAN_STEP1_REVIEW.md.

Written 10 November 2026, 3:35 PM NZDT. Manifest: top entry of `00_Governance/PROJECT_MANIFEST.md` (10 November 2026, 3:35 PM). Checkpoint: `00_Governance/Sessions/Checkpoints/2026-11-10-SETUP_PLAN_STEP1_BUILT.md`. Replaces `2026-11-10-SETUP_PLAN_STEP1_BUILD.md` (kept).

Task ID and status: CE-SETUPPLAN-STEP1-20261110, built, Review. Waiting on Brad.

Recommended next-session model: Claude Sonnet 5.5.
Reasoning level: medium.
Reason: the session is Brad's review of three samples and, at most, wording changes in the two platform cards or builder text, then a rebuild and rerun of the tests.

## Objective

Take Brad through the three step 1 samples, record his answer, and make only the corrections he asks for.

## Sources, in order

1. `02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/revisions/CE-SETUPPLAN-STEP1-20261110/REVIEW.md` in worktree `.claude/worktrees/chatgpt-business`, branch `claude/form-platforms-chatgpt-20261030` (last commit d35e6f35; check `git log -3` and `git status` first).
2. The three samples linked from REVIEW.md: CE-DEMO-03 (ChatGPT Business), CE-DEMO-02 (Claude Team), CE-DEMO-04 (ChatGPT Business and Claude Pro).
3. `02_Discovery/Review/CE-SETUPPLAN-COVERAGE-20261110/CHANGE_PLAN.md` on `claude/website-rethink-20261104`, only if Brad questions what was planned.

## Approvals in force

- D-SETUPPLAN-CHANGEPLAN-20261110 (step 1 build), D-SETUPPLAN-COVERAGE-20261110, D-DOCHEADER-20261110, D-OUTPUTSPLAN-20261103, D-PLATFORMCARDS-20261030, D-DOCSTYLE-MASTER-20261107, D-FORMNEXT-20261109, D-AIPOLICY-B1-20261107.

## Questions for Brad

- Do the three new topics read right for a business that has no folder, connected app or setting yet?
- Does the business rules page read as naming the documents, not as if they are already written?
- In the two-service plan, is it always clear which service a step or box is about?
- Is "Not used. Ask before anyone starts using it." acceptable for Codex when the owner answered the apps question without ticking it (the plan had asked for "not known")?

## Constraints

- Corrections only within what Brad asks. Keep the approved look, header and typing boxes and the safety refusals.
- New topics stay "Not checked". No help-page research in this session.
- Tests: from the worktree form folder, `"<main copy>/02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/.venv/bin/python" -m unittest`. Expect 198 tests with the same 9 local-file failures; any new failure stops the change.
- Fictional sample data only. Plain NZ English, no em dashes.
- Shared records on `claude/website-rethink-20261104` in the main copy; take `.git/clarity-engine-save.lock` first.

## Output and location

- Brad's answer recorded in REVIEW.md (approval section with date and scope), plus any corrected cards, builder text and rebuilt samples, committed and pushed on the builder branch.

## Checks

Rebuild the three samples after any change; rerun the whole suite; check changed pages in the Cursor browser at 375 px and 1000 px.

## Next action

Give Brad the three sample links and the four questions above.

## Approval gate

Brad's approval permits using the new form questions, topics, pages and two-service plans in setup plans. It does not permit client use, step 2, card research (Claude recheck first, then ChatGPT, before step 2), the writing voice and design rules methods, the training plan or the button.

## Close-out

Manifest, checkpoint, successor prompt, NEXT_SESSION_MANIFEST, NEXT_SESSION, FIND_IT if a current file moves, scope summary if Brad's answer changes scope. CE-130 save of shared records on `claude/website-rethink-20261104`.

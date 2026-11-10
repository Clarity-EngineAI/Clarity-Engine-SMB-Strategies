Setup plan step 1 build: resume Clarity Engine from 00_Governance/Sessions/Prompts/2026-11-10-SETUP_PLAN_STEP1_BUILD.md.

Written 10 November 2026, 2:45 PM NZDT. Manifest: top entry of `00_Governance/PROJECT_MANIFEST.md` (10 November 2026, 2:45 PM). Checkpoint: `00_Governance/Sessions/Checkpoints/2026-11-10-SETUP_PLAN_CHANGE_PLAN_APPROVED.md`. Replaces `2026-11-10-SETUP_PLAN_CHANGE_PLAN.md` (kept).

Task ID and status: CE-SETUPPLAN-STEP1-20261110, new, build authorised.

Recommended next-session model: Claude Opus 5.5.
Reasoning level: high.
Reason: the build changes the main assessment form, both platform cards and the setup plan builder together, with old-record carry-over and safety refusals that must stay exact.

## Objective

Build step 1 of the setup plan coverage (record and links) exactly as `02_Discovery/Review/CE-SETUPPLAN-COVERAGE-20261110/CHANGE_PLAN.md` says, in its order: step A the main assessment form, step B the new topics, step C one plan from several cards, step D checks and Brad's review file. Then Brad reviews three samples.

## Sources, in order

1. `02_Discovery/Review/CE-SETUPPLAN-COVERAGE-20261110/CHANGE_PLAN.md`, all of it, including Brad's answers at the end.
2. Worktree `.claude/worktrees/chatgpt-business`, branch `claude/form-platforms-chatgpt-20261030` (last commit 38f165ab; check `git log -3` and `git status` first). Form folder `02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/`: `model.py`, `pack.py`, `platform_cards/`, `test_pack.py`, `test_setup_plan.py`, `web/app.js` (read only, to confirm no change is needed).
3. `02_Discovery/Review/CE-SETUPPLAN-COVERAGE-20261110/BACKGROUND.md` sections 3 and 4 for any source code cited in card text.
4. `01_Brand_System/Current/GUIDE_AND_DOCUMENT_STYLE.md` (Document header, D-DOCHEADER-20261110) for the look the samples must keep.

## Approvals in force

- D-SETUPPLAN-CHANGEPLAN-20261110: build step 1 on the builder branch, including the form change and Claude Ultra as "Check before setting up". Not card research beyond "Check before setting up" entries, step 2, client use, the training plan or the button.
- D-SETUPPLAN-COVERAGE-20261110, D-DOCHEADER-20261110, D-OUTPUTSPLAN-20261103, D-PLATFORMCARDS-20261030, D-DOCSTYLE-MASTER-20261107, D-FORMNEXT-20261109, D-AIPOLICY-B1-20261107.

## Questions and blockers

- None blocking. If a planned detail proves wrong while building, choose the safer option, record it in the revision `REVIEW.md` and tell Brad.

## Constraints

- Work only in the worktree on the builder branch. One commit per step (A, B, C, D), pushed and read back.
- Keep the approved look, header and typing boxes. Keep the safety rules: refuse a card mismatch, refuse another client's name, unchecked topics never print steps, nothing saved on a refusal.
- New topics stay "Not checked" on every plan. No help-page research beyond citing BACKGROUND sources already read.
- Old records must keep working; never delete legacy answers.
- Fictional sample data only. Plain NZ English, no em dashes.
- Tests: run with the main copy's private Python, `"<main copy>/02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/.venv/bin/python" -m unittest`, from the worktree's form folder. Baseline: 151 tests, 144 pass, 7 known failures from local-only files (`test_download_permissions` 1, `test_four_corrections` 1, `test_opening` 1, `test_outputs` 3, `test_solo_owner` 1). Run the whole suite before and after each step; any new failure stops the step.
- Shared records on `claude/website-rethink-20261104` in the main working copy; take `.git/clarity-engine-save.lock` first.

## Output and location

- Builder changes on the branch as listed in CHANGE_PLAN.md.
- New revision folder `revisions/CE-SETUPPLAN-STEP1-<date>/` in the form folder: `REVIEW.md` and samples CE-DEMO-03 (ChatGPT 1.4), CE-DEMO-02 (Claude 0.5) and CE-DEMO-04 (ChatGPT and Claude together).

## Checks

The 32 builder tests pass, with only the two counted expectations named in CHANGE_PLAN.md changed. The 12 new tests pass. No new failures in the full suite. Samples checked in the Cursor browser at 375 px and 1000 px: typing, picking, reload, print, header unchanged. Read each sample as a non-technical owner; a read-through is not a trial.

## Next action

Read the sources, then build step A.

## Approval gate

Brad reviews the three samples. His approval permits using the new pages and topics in setup plans. It does not permit client use, step 2, card research, the training plan or the button.

## Close-out

Manifest, checkpoint, successor prompt, NEXT_SESSION_MANIFEST, NEXT_SESSION, FIND_IT line for the new review file, scope summary if scope changes. CE-130 save of shared records on `claude/website-rethink-20261104`.

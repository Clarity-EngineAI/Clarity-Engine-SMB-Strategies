Finish the form first, part 1 build: resume Clarity Engine from 00_Governance/Sessions/Prompts/2026-11-10-FORM_FIRST_PART1_BUILD.md.

Written 10 November 2026, 4:55 PM NZDT. Manifest: top entry of `00_Governance/PROJECT_MANIFEST.md` (10 November 2026, 4:55 PM). Checkpoint: `00_Governance/Sessions/Checkpoints/2026-11-10-FORM_FIRST_PLAN_APPROVED.md`. Replaces `2026-11-10-SETUP_PLAN_PURPOSE_REALIGN.md` and `2026-11-10-SETUP_PLAN_STEP1_REVIEW.md` as the next step (both kept).

Task ID and status: CE-FORMFIRST-PART1-20261110, new, build authorised.

Recommended next-session model: Claude Opus 5.5.
Reasoning level: high.
Reason: the build adds one completeness rule used by the form, Brad's screen and later every document builder, and rewrites four questions with old-record carry-over that must stay exact.

## Why

Brad, 10 November 2026: the main form must be completed in full. If questions are unanswered it is not complete, and it must say so and list them. Documents (setup plan, staff training guide and the rest) are generated only from a complete form. The fix belongs in the form, not the setup plan.

## Objective

Build part 1 of `02_Discovery/Review/CE-SETUPPLAN-PURPOSE-20261110/CHANGE_PLAN.md` (approved, D-SETUPPLAN-FORMFIRST-20261110), in its order:

1. One completeness check in `model.py`. Open means blank, "I don't know yet", "Leave for later" or "Conflicting answers". "Prefer not to answer" counts as answered. Questions shown only after a choice count only when showing. Main questions only (not follow-ups, staff or permission questions). Two levels: the owner's part complete; ready for documents, which also needs the Summary questions and at least one workflow with a name and at least one task.
2. Form screens in `web/app.js`: an open-question count with links at the top of each section; the finish screen lists every open question and loses "Leaving a question blank is fine" (the owner can still save and finish later); Brad's screen shows owner part open (with count), waiting for Brad's review, or ready to make documents. The server sends the open list so the screen and builders use the same rule.
3. The four question rewrites in the plan's table: remove `platform.seen_date` and `protection.setup` from the form (kept in history the same way earlier questions were retired); `protection.information` becomes a tick list from the AI policy's "Never put these into AI" list plus "None of these" and "Something else" with a typed detail; `protection.backup_help` and `protection.signin_help` become choices (me, the owner; someone else in the business; an outside IT company; nobody does this yet). Old typed answers stay visible to Brad; nothing is guessed from them.

Part 2 (the builders) is a later session after Brad reviews part 1. Do not change `pack.py` in this session beyond what the question rewrites need to keep tests passing; if `pack.py` reads a changed question, keep it reading safely and record that in the review file.

## Sources, in order

1. `02_Discovery/Review/CE-SETUPPLAN-PURPOSE-20261110/CHANGE_PLAN.md` and `ASSESSMENT.md` (main copy).
2. Worktree `.claude/worktrees/chatgpt-business`, branch `claude/form-platforms-chatgpt-20261030` (check `git log -3` and `git status` first; the outputs plan amendment is the newest commit). Form folder `02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/`: `model.py` (FIELDS, `permitted`, `carry_platform`), `web/app.js` (sections, `question`, finish panel near line 205), `server.py`, `pack.py` (read for fields it uses), tests.
3. `09_Document_Templates/Review/CE-AIPOLICY-20261106-b1e4/AI_POLICY_TEMPLATE_v0.1_Review.md` section 3 for the tick list wording.
4. `01_Brand_System/Current/GUIDE_AND_DOCUMENT_STYLE.md` for any new screen text styling.

## Approvals in force

D-SETUPPLAN-FORMFIRST-20261110 (this build, parts 1 and 2 in order, with Brad's review between), D-OUTPUTSPLAN-20261103 as amended the same day, D-SETUPPLAN-CHANGEPLAN-20261110, D-DOCHEADER-20261110, D-PLATFORMCARDS-20261030, D-AIPOLICY-B1-20261107. Setup plan step 1 contents stay Review.

## Constraints

- Owner-facing text: plain NZ English, short, no em dashes or emojis, written for someone with no AI knowledge. Keep "I don't know yet" as a choice; it simply counts as open.
- Keep old records readable. No answer is deleted or rewritten from old text.
- No client data. Fictional samples only.
- Tests: from the worktree form folder, `"<main copy>/02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/.venv/bin/python" -m unittest`. Baseline 198 tests with the same 9 local-file failures. Any new failure stops the change.

## Checks

- New tests for each rule in item 1, the two levels, the retired questions and old-record carry-over.
- The form in the Cursor browser at 375 px and 1000 px: an owner view with open questions, the finish list, and Brad's three states.
- Read the finish screen as an owner with no AI knowledge. Record it as a read-through, not a trial.

## Output and location

Commits on the builder branch, one per item, pushed and read back. A review file `02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/revisions/CE-FORMFIRST-20261110/REVIEW.md` for Brad with screenshots and what to look for.

## Next action and approval gate

Build item 1, then 2, then 3. Brad reviews part 1. Part 2 (builders refuse an unfinished form, shared permission check, plan tidy, samples rebuilt) waits for that review. Still waiting regardless: "What we found" tidy (Brad: later), card rechecks, backup and export provider research, training plan, workflow sequences, focus pages, the button, client use.

## Close-out

Manifest, checkpoint, successor prompt, NEXT_SESSION_MANIFEST, NEXT_SESSION, FIND_IT for the review file, scope summary if scope changes, CE-130 save of shared records on `claude/website-rethink-20261104` with the save lock.

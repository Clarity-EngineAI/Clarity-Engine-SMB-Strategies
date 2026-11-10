# Checkpoint: finish the form first, part 1 built

10 November 2026, 5:55 PM NZDT. Writer: Claude (Cursor). Task CE-FORMFIRST-PART1-20261110, built, Review. Follows `2026-11-10-FORM_FIRST_PLAN_APPROVED.md`. Successor prompt: `00_Governance/Sessions/Prompts/2026-11-10-FORM_FIRST_PART1_REVIEW.md`.

## Done

- Item 1, b9612955: one completeness rule in `model.py` (`shown`, `open_reason`, `completeness`). Open means blank, "I don't know yet", "Leave for later" or "Conflicting answers"; "Prefer not to answer" counts as answered; a question shown after a choice counts only while showing; main questions only. Two levels: owner's part complete, then ready for documents (Summary questions plus one workflow with a name and a named task). `permitted()` and the discovery report now use the same "is it showing" rule.
- Item 2, fa3b5d87: the server sends the open list with the session, each save and shared-response updates. Each section shows its open count with links; the last page lists every open question, "Leaving a question blank is fine" is gone, and "I have finished" only appears when nothing is open. Brad's managed record shows three states.
- Item 3, e6be6efc: `platform.seen_date` and `protection.setup` retired; `protection.information`, `protection.backup_help` and `protection.signin_help` replaced by new questions (`protection.kinds` tick list from the AI policy with `protection.kinds_other`, `protection.backup_by`, `protection.signin_by`). Old answers stay in the record and show to Brad beside the new question; nothing is filled in from them. Links made earlier gain the replacement questions.
- Item 4, dd521ae6: finish-page wording plainer after the owner read-through, a shared-response count test, review file and 16 screenshots at 375 px and 1000 px.
- Review file: `02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/revisions/CE-FORMFIRST-20261110/REVIEW.md` on `claude/form-platforms-chatgpt-20261030` (worktree `.claude/worktrees/chatgpt-business`).

## Status

- Part 1 Review, waiting on Brad. `pack.py` unchanged: it still reads the old protection answers until part 2.
- Tests: 198 before, 221 after (23 new in `test_completeness.py`, one count in `test_first_corrections.py` 147 to 154). Same 9 local-file failures.
- Found, not changed: the "Which towns, regions or countries" hint mentions an "I don't know yet" choice owners do not have on typed questions. Suggested for part 2.
- Browser: Playwright Chromium at both widths; Cursor browser captures were tiled. Shared response not checked in a browser. Read-through only, not an owner trial.

## Next

Brad reviews part 1. Recommended model: Claude Sonnet 5.5, medium reasoning. Part 2 waits for his approval.

## Saves

Form branch `claude/form-platforms-chatgpt-20261030`: b9612955, fa3b5d87, e6be6efc, dd521ae6, pushed and matched to the remote. Shared records b4ea6119 on `claude/website-rethink-20261104`, pushed and matched to the remote, then one receipt commit.

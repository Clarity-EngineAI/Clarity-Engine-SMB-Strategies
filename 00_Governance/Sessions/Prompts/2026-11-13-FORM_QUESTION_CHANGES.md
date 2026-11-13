# Form question changes (ranking, split and tick lists): resume Clarity Engine from 00_Governance/NEXT_SESSION.md.

13 November 2026, 10:55 PM (NZDT).

- Task ID: CE-FORMQUESTIONS-20261113. Status: Brad chose the direction; needs a short plan first. Manifest version: check the header of `PROJECT_MANIFEST.md`.

## Objective
Plan, show Brad before and after, then build four changes (see "Brad's choices from the walkthrough" in `02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/revisions/CE-FORMCONTEXT-20261113/READ_THROUGH.md`):
1. Business areas: owners rank the areas by priority (top 3 in order, the rest "not a priority yet"). Brad: all areas must be understood. Today the answer decides which later `work.*` questions show (`model.shown`, `business.areas`), so the rule for showing them must be rewritten and tested.
2. "How is that work planned, checked and approved?" (`work.marketing_checks`) becomes three short questions: planned, checked, approved.
3. "Which parts need to stay private, and who may use them?" (`work.people_privacy`) becomes a tick list of common private areas, then who may see each.
4. "What feels slow, repeated or frustrating?" (`frustrations.work`) becomes a tick list of common frustrations plus a free-text box.

## Rules to keep
Old answers stay in the record and are shown to Brad; nothing is copied silently (same pattern as the 10 November rewritten protection questions: `replaced_by`, `legacy_hidden`). Completeness (`model.completeness`), the document builders and `outputs.py` must count the new questions the same way. Reuse the existing `staff.*` and follow-up links where they point to a changed question.

## Sources
Worktree `.claude/worktrees/chatgpt-business`, branch `claude/form-platforms-chatgpt-20261030`; `model.py`, `web/app.js`, `outputs.py`, `test_completeness.py`, `test_protect_answers.py` (pattern for retired questions).

## Approvals and limits
Approved: the direction only. Brad approves the plan and the before and after wording before the build. Not approved: release, publication, setup plan builder part 2. NZ English, no em dashes.

## Checks
Tests for the new showing rule and old-answer carry-over; mock record updated for the new questions; screenshots retaken.

## Next action and gate
Write the short plan and show Brad. Build only after he approves.

Recommended next-session model: Claude Opus 5.5
Reasoning level: high
Reason: the ranking changes which questions show, and old answers must carry over exactly.

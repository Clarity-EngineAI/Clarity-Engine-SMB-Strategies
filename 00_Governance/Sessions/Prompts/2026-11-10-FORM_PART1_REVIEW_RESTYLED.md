Finish the form first, part 1 review in the new look: resume Clarity Engine from 00_Governance/Sessions/Prompts/2026-11-10-FORM_PART1_REVIEW_RESTYLED.md.

Written 10 November 2026, 7:20 PM NZDT. Manifest: top entry of `00_Governance/PROJECT_MANIFEST.md` (10 November 2026, 7:20 PM). Checkpoint: `00_Governance/Sessions/Checkpoints/2026-11-10-FORM_RESTYLE_NO_TEAL.md`. Replaces `2026-11-10-FORM_FIRST_PART1_REVIEW.md` (kept; its questions for Brad still apply).

Task ID and status: CE-FORMFIRST-PART1-20261110, built, Review. Form look Approved (D-NOTEAL-DOCS-20261110, guide and document style).

Recommended next-session model: Claude Sonnet 5.5.
Reasoning level: medium.
Reason: the work is retaking screenshots with an existing method and walking Brad through a review, with at most small wording fixes.

## Objective

Retake the part 1 screenshots in the new look, then take Brad through part 1 and record his answer.

## Sources, in order

1. Checkpoint above.
2. `02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/revisions/CE-FORMFIRST-20261110/REVIEW.md` in worktree `.claude/worktrees/chatgpt-business`, branch `claude/form-platforms-chatgpt-20261030` (check `git log -3` and `git status` first).
3. `00_Governance/Sessions/Prompts/2026-11-10-FORM_FIRST_PART1_REVIEW.md` for the four questions for Brad and the approval gate.
4. `01_Brand_System/Current/GUIDE_AND_DOCUMENT_STYLE.md` (main copy) for colour meanings.

## Approvals in force

D-NOTEAL-DOCS-20261110, D-DOCSTYLE-MASTER-20261107, D-DOCHEADER-20261110, D-SETUPPLAN-FORMFIRST-20261110 and those listed in the replaced prompt.

## Constraints

- Before any screenshot, confirm the brand fonts load (`/fonts/PPFrama-Regular.woff2` returns 200) and that the page has no teal. The worktree's `01_Brand_System/Current/fonts/` must exist (it is kept out of git).
- No new design changes without Brad. Keep each fill's meaning: lilac names the record, mint is where you are and a chosen answer, pale grey is still open, yellow is must-know, one gold main button.
- Tests with the main copy's `.venv` Python: expect 221 tests; failures only from missing local files.
- Plain NZ English, no em dashes. Fictional sample data only.

## Output and location

New screenshots replacing those in `revisions/CE-FORMFIRST-20261110/screenshots/`, the out-of-date note in REVIEW.md removed, Brad's answer recorded with date and scope.

## Checks

375 px and 1000 px, Playwright Chromium (path in the replaced prompt), throwaway server outside the repo; no sideways scroll; open-question links still focus the question.

## Next action

Retake the screenshots, then give Brad the review link, the screenshots and the four questions.

## Approval gate

As in the replaced prompt: approval permits using part 1 and starting part 2; nothing else.

## Close-out

Manifest, checkpoint, successor prompt, NEXT_SESSION_MANIFEST, NEXT_SESSION, CE-130 save on both branches.

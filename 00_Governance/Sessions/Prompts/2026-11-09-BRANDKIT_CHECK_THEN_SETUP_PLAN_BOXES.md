Setup plan typing boxes, after a quick brand kit check: resume Clarity Engine from 00_Governance/Sessions/Prompts/2026-11-09-BRANDKIT_CHECK_THEN_SETUP_PLAN_BOXES.md.

Written 9 November 2026, 9:15 PM NZDT. Manifest: top entry of `00_Governance/PROJECT_MANIFEST.md` (9 November 2026, 9:15 PM). Checkpoint: `00_Governance/Sessions/Checkpoints/2026-11-09-WEBSITE_V13_SETUP_ROW_ACCEPTED.md`. Replaces `2026-11-09-SETUP_ROW_CHECK_THEN_WALKTHROUGH.md` and the form question in `2026-11-09-BRANDKIT_V13_CHECK_THEN_FORM.md` (both kept).

Task IDs and status: CE-BRANDKIT-V13-20261109, Review (waiting on Brad). Setup plan typing boxes: new task under CE-CARD-CHATGPT-BUSINESS-20261104, not started.

Recommended next-session model: Claude Opus 5.5.
Reasoning level: high.
Reason: the main job is code and tests in the setup plan builder on a separate branch, keeping the approved layout and the document style intact.

## Objective

1. Ask Brad the two brand kit v13 questions he has not answered yet. Record his answers; make only the corrections he asks for.
2. Then build typing boxes and on/off choices for the remaining setup plan topics, the way Workspace admin already has them, feeding the "What we found" page. Brad chose this on 9 November 2026 (D-FORMNEXT-20261109). Stop at Review for Brad.

## Sources, in order

1. The checkpoint above.
2. Brand kit questions: `00_Governance/Sessions/Prompts/2026-11-09-BRANDKIT_V13_CHECK_THEN_FORM.md` questions 1 and 2, and `00_Governance/Sessions/Checkpoints/2026-11-09-BRANDKIT_V13_UPDATED.md`.
3. Setup plan builder. It is not in the main working copy. It lives on branch `claude/form-platforms-chatgpt-20261030`, checked out in the worktree `.claude/worktrees/chatgpt-business` (tip 4a6c267d). Read there: `02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/pack.py`, `test_setup_plan.py`, `platform_cards/`, and the review `revisions/CE-CARD-CHATGPT-BUSINESS-20261104/REVIEW.md` (sections "Layout change after Brad's first look" and "Approval").
4. `01_Brand_System/Current/GUIDE_AND_DOCUMENT_STYLE.md` (locked; it was taken from this builder, so the two should already agree).
5. Approved outputs plan: `revisions/CE-FORM-PLATFORMS-MACWIN-20261030/OUTPUTS_PLAN.md` on the same branch (D-OUTPUTSPLAN-20261103).

## Approvals in force

- D-OUTPUTSPLAN-20261103: four outputs, then a button that only makes drafts; Brad sends.
- Setup plan format approved 3 November 2026 (output 1 template); missing-privacy warning stays a warning until the button is built.
- ChatGPT Business admin steps approved 4 November 2026 in the current layout: one action per line, coloured bands, typing boxes and the What we found page. Not approved: use with a client, boxes for the other topics (this task).
- D-DOCSTYLE-MASTER-20261107: the document style overrules for forms and documents.
- D-WEBV13-LOOK-20261109, D-WEBV13-SETUPROW-20261109, D-WEBV13-WALK-20261109: website mockup only.

## Questions for Brad

1. Do the updated brand kit records read correctly (`01_Brand_System/CURRENT_DESIGN_GUIDE.md` and the website section at the end of `values.md`)?
2. `GUIDE_AND_DOCUMENT_STYLE.md` line 14 still says the website is "not yet" in the document style. Recommend: leave it. Alternative: a one-line change to that line only.

## Known gaps

- The records on `claude/website-rethink-20261104` were behind the form branch: the form branch saved its work while shared records were held. The manifest entry of 9 November, 9:15 PM records the catch-up. Its own `NEXT_SESSION.md` is old; do not follow it.
- Email drafting, calendar booking help and the daily brief are on the v13 page but not yet built, tested methods. Blocks publication only.

## Constraints

- Build only in the worktree on `claude/form-platforms-chatgpt-20261030`. Do not copy the builder into the main working copy or merge branches.
- Keep the approved layout, colours and band order. Typing boxes save in the browser only; nothing is sent anywhere.
- Demo answers only; no client data.
- Shared records (manifest, NEXT_SESSION, checkpoints, prompts) stay in the main working copy. Take `.git/clarity-engine-save.lock` before writing them.
- NZ English, no em dashes, no decorative underlines.

## Output and location

- Builder, tests and a rebuilt sample in the worktree; a short addition to `CE-CARD-CHATGPT-BUSINESS-20261104/REVIEW.md` saying what changed and what Brad looks at.
- Brad's brand kit answers in the manifest and a checkpoint.

## Checks

- `python3 -m unittest test_pack test_setup_plan` in the worktree; all pass.
- Open the rebuilt sample in a browser: type in boxes, pick on/off, check the What we found page and print view; close and reopen to check answers persist.
- Read every new box label as a non-technical owner.

## Next action

Ask the two brand kit questions with Done / Next / Decision needed. Then start the typing boxes.

## Approval gate

Brad approves the boxes for the other topics. That permits using them in setup plans; it does not permit use with a client, output 2 or the button.

## Close-out

Manifest, checkpoint, successor prompt, NEXT_SESSION_MANIFEST, NEXT_SESSION, FIND_IT if a current file moves. CE-130 save: builder work on `claude/form-platforms-chatgpt-20261030` from the worktree; shared records on `claude/website-rethink-20261104`. Do not save font files, `v5/frames/`, `video-source/`, `__pycache__/` or `.impeccable/`.

Setup plan boxes review: resume Clarity Engine from 00_Governance/Sessions/Prompts/2026-11-10-SETUP_PLAN_BOXES_REVIEW.md.

Written 10 November 2026, 12:30 PM NZDT. Manifest: top entry of `00_Governance/PROJECT_MANIFEST.md` (10 November 2026, 12:30 PM). Checkpoint: `00_Governance/Sessions/Checkpoints/2026-11-10-SETUP_PLAN_BOXES_READY.md`. Replaces `2026-11-09-AUDIT_LEFTOVERS_THEN_SETUP_PLAN_BOXES.md` and `2026-11-09-BRANDKIT_CHECK_THEN_SETUP_PLAN_BOXES.md` (both kept).

Task ID and status: setup plan typing boxes, follow-on to CE-CARD-CHATGPT-BUSINESS-20261104, Review (waiting on Brad). CE-BRANDKIT-V13-20261109 confirmed by Brad. CE-WEB-V13-DOCSTYLE-20261107 audit leftovers done, mockup only.

Recommended next-session model: Claude Sonnet 5.5.
Reasoning level: medium.
Reason: the session is Brad's review of the boxes and, at most, label wording changes in two platform card files and a rebuild.

## Objective

Brad reviews the setup plan typing boxes. Make only the corrections he asks for, rebuild the samples, rerun the tests. If he approves, record the approval and ask which form item comes next.

## Sources, in order

1. The checkpoint above.
2. On branch `claude/form-platforms-chatgpt-20261030`, worktree `.claude/worktrees/chatgpt-business` (tip 330911ee): `02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/revisions/CE-CARD-CHATGPT-BUSINESS-20261104/REVIEW.md`, section "Typing boxes for every topic"; `platform_cards/chatgpt.json` and `claude.json` (the `write` lists); `pack.py`; `test_setup_plan.py`.
3. Approved outputs plan: `revisions/CE-FORM-PLATFORMS-MACWIN-20261030/OUTPUTS_PLAN.md` on the same branch (D-OUTPUTSPLAN-20261103).
4. `01_Brand_System/Current/GUIDE_AND_DOCUMENT_STYLE.md` (locked).

## Approvals in force

- D-OUTPUTSPLAN-20261103: four outputs, then a button that only makes drafts; Brad sends.
- Setup plan format (3 November 2026) and ChatGPT Business admin steps in the banded layout (4 November 2026).
- D-DOCSTYLE-MASTER-20261107: the document style overrules for forms and documents.
- D-FORMNEXT-20261109: typing boxes for the other topics is the current form task.
- Website: D-WEBV13-LOOK, SETUPROW, WALK, QUOTE (9 November 2026), mockup only. Brad on 10 November: rely on copy and design best practice with Impeccable rather than asking him about each size.

## Questions for Brad

1. Do the boxes look right? Open the ChatGPT Business sample (`sample/CE-DEMO-03/outputs/CE-DEMO-03_chatgpt-1.3_setup-plan.html`) and the Claude Team sample (`../CE-CARD-CLAUDE-TEAM-20261103/sample/CE-DEMO-02/outputs/CE-DEMO-02_claude-0.4_setup-plan.html`). Look for a box an owner could not answer, something worth writing down with no box, or a box asking more than the step needs. Brad cannot click file links in chat: open them for him (`cursor -r <path>` or the browser through a local server) and put the key content in the question itself.
2. Added 12:50 PM: does the new header work (logo left, mint "AI SETUP PLAN" block with a gear right, business name below), and may the style guide say that in the header block a colour marks the kind of document (setup plan mint, training plan lilac with a graduation cap)? If yes, add that to `01_Brand_System/Current/GUIDE_AND_DOCUMENT_STYLE.md` as a dated, approved change and list document types with colour and icon. Detail: REVIEW.md section "Document header and label alignment".
3. If approved, which form item next? Candidates from the outputs plan: typing boxes in the change record; output 2. Recommend asking, not assuming.

## Known gaps

- The change record is still a printed table.
- Email drafting, calendar booking help and the daily brief are on the v13 page but not built or tested. Blocks publication only.
- Not tried in other browsers, on a phone, with a screen reader, a real account or a real owner.

## Constraints

- Builder work only in the worktree on `claude/form-platforms-chatgpt-20261030`. Do not copy the builder into the main working copy or merge branches.
- Keep the approved layout, colours and band order. Boxes save in the browser only; nothing is sent anywhere. Demo answers only.
- Shared records stay in the main working copy on `claude/website-rethink-20261104`. Take `.git/clarity-engine-save.lock` first. Another session may write shared records: re-read `NEXT_SESSION.md` and the manifest top before writing.
- NZ English, no em dashes, no decorative underlines.

## Output and location

Card and builder corrections, rebuilt samples and a REVIEW.md note in the worktree. Brad's answer in the manifest and a checkpoint.

## Checks

`python3 -m unittest test_pack test_setup_plan` in the worktree, all pass. Rebuild both samples and open them: type, pick, reload, print view. Read any changed label as a non-technical owner.

## Next action

Ask question 1 with Done / Next / Decision needed.

## Approval gate

Brad approves the boxes for the other topics. That permits using them in setup plans; it does not permit use with a client, output 2 or the button.

## Close-out

Manifest, checkpoint, successor prompt, NEXT_SESSION_MANIFEST, NEXT_SESSION. CE-130 save: builder work from the worktree; shared records on `claude/website-rethink-20261104`. Do not save font files, `v5/frames/`, `video-source/`, `__pycache__/` or `.impeccable/`.

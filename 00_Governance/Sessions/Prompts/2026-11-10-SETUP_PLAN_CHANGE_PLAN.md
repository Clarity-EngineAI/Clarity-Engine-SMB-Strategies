Setup plan change plan: resume Clarity Engine from 00_Governance/Sessions/Prompts/2026-11-10-SETUP_PLAN_CHANGE_PLAN.md.

Written 10 November 2026, 2:10 PM NZDT. Manifest: top entry of `00_Governance/PROJECT_MANIFEST.md` (10 November 2026, 2:10 PM). Checkpoint: `00_Governance/Sessions/Checkpoints/2026-11-10-SETUP_PLAN_COVERAGE_AGREED.md`. Replaces `2026-11-10-SETUP_PLAN_COVERAGE_ASSESSMENT.md` (kept).

Task ID and status: CE-SETUPPLAN-CHANGEPLAN-20261110, new, planning only.

Recommended next-session model: Claude Opus 5.5.
Reasoning level: high.
Reason: the plan changes the form, the card format and the builder together, and must keep the approved look and the safety rules.

## Objective

Write the change plan for step 1 of the agreed setup plan coverage (record and links first). Say exactly what changes in the form, the platform cards and the setup plan builder, in what order, with tests, so a later session can build it. Do not build.

## Sources, in order

1. `02_Discovery/Review/CE-SETUPPLAN-COVERAGE-20261110/ASSESSMENT.md` (Brad's answers at the end) and `BACKGROUND.md` sections 5 to 7.
2. On branch `claude/form-platforms-chatgpt-20261030`, worktree `.claude/worktrees/chatgpt-business`, folder `02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/`: `pack.py`, `model.py` (platform fields, lines 43 to 55), `platform_cards/chatgpt.json` and `claude.json`, `test_setup_plan.py`, `test_pack.py`, `revisions/CE-FORM-PLATFORMS-MACWIN-20261030/OUTPUTS_PLAN.md`. Check the branch's latest commit and review file first (`git log -3`).
3. October material to reuse: `09_Document_Templates/Review/CE-S258-CHECKLIST-PREP-20261025-d3f8/continuations/2026-10-25-f6a3-all-page-corrections/example/` (folder steps, `prepared-pack/00 System/HOW-THIS-WORKS.md`) and `continuations/2026-10-26-c7d2-full-guide-content/full-pair-v0.2/` (Setup record, Writing voice and visual guidance).
4. `09_Document_Templates/Review/CE-AIPOLICY-20261106-b1e4/AI_POLICY_TEMPLATE_v0.1_Review.md` (sections 1 to 3; Part A needs the list of work accounts).
5. `01_Brand_System/Current/GUIDE_AND_DOCUMENT_STYLE.md` (Document header, D-DOCHEADER-20261110).

## Approvals in force

- D-SETUPPLAN-COVERAGE-20261110: one plan per business covering every AI service; coding tools recorded "used / not used" only; writing voice and design style rules as their own documents named on a "Business rules this setup uses" page; trusted folders, connected apps and how much the AI may do without asking recorded inside the plan under "Protect first", folder content rules from the AI policy; record and links first, step-by-step later. Permits planning only.
- D-DOCHEADER-20261110 (look and layout), D-OUTPUTSPLAN-20261103, D-PLATFORMCARDS-20261030, D-DOCSTYLE-MASTER-20261107, D-FORMNEXT-20261109, D-AIPOLICY-B1-20261107.

## Questions and blockers

- How the form asks which AI services and apps are in use (a new multi-select is likely; it is a form change and needs Brad's yes).
- Whether the three new topics print "Check before setting up" with record boxes until each card is researched (recommended, keeps the rule that unchecked topics never print steps).
- How a business with two services gets one plan: list of cards joined in `pack.py`, or one section per card.
- Card recheck order: both cards are stale (Claude Ultra plan missing; ChatGPT Pro tiers; desktop app holds Work and Codex).

## Constraints

- Planning only. No changes to the builder, cards, form or samples.
- Keep the approved look, header and typing boxes. Keep the safety rules: refuse a card mismatch, refuse another client's name, unchecked topics never print steps.
- Plain NZ English, no em dashes. Put the few lines Brad must judge inside each question.
- Shared records on `claude/website-rethink-20261104` in the main working copy; take `.git/clarity-engine-save.lock` first.

## Output and location

`02_Discovery/Review/CE-SETUPPLAN-COVERAGE-20261110/CHANGE_PLAN.md`: one page for Brad (what changes, in what order, what he will see), then the build detail for the next session (files, functions, new card keys, form field, tests).

## Checks

Every change traces to one of Brad's five answers. Every new card topic has a "Not checked" state until researched. The current 32 tests are named as must-still-pass. Read as a non-technical owner.

## Next action

Read the sources, write the change plan, then ask Brad the few questions with Done / Next / Decision needed.

## Approval gate

Brad approves the change plan. That permits building step 1 in its own session on the builder branch. It does not permit card research beyond a "Not checked" entry, client use, the training plan or the button.

## Close-out

Manifest, checkpoint, successor prompt, NEXT_SESSION_MANIFEST, NEXT_SESSION, scope summary if the scope changes. CE-130 save on `claude/website-rethink-20261104`.

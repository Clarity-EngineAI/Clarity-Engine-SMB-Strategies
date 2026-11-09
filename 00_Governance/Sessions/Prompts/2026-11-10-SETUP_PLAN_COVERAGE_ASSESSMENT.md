Setup plan coverage assessment: resume Clarity Engine from 00_Governance/Sessions/Prompts/2026-11-10-SETUP_PLAN_COVERAGE_ASSESSMENT.md.

Written 10 November 2026, 1:10 PM NZDT. Manifest: top entry of `00_Governance/PROJECT_MANIFEST.md` (10 November 2026, 1:10 PM). Checkpoint: `00_Governance/Sessions/Checkpoints/2026-11-10-SETUP_PLAN_COVERAGE_HANDOVER.md`. Replaces `2026-11-10-SETUP_PLAN_BOXES_REVIEW.md` (kept).

Task ID and status: CE-SETUPPLAN-COVERAGE-20261110, new, assessment only.

Recommended next-session model: Claude Opus 5.5.
Reasoning level: high.
Reason: this is a scope and architecture assessment across several AI products whose current behaviour must be checked, with a recommendation Brad will build on.

## Objective

Find out what the setup plan must cover to be the overarching plan for a business's AI setup, and recommend how. Brad's question: what happens when the business uses Cowork, Claude Desktop, Claude Code, or ChatGPT desktop, ChatGPT in the browser, Codex and so on? Where is the trusted folder linked to a desktop app project recorded? Where are the business's brand voice and its design style rules? Are there separate documents, and does the setup plan name them?

Produce one short plain-English assessment for Brad, with a background file for evidence. Do not build or change the setup plan.

## Sources, in order

1. The checkpoint above (Brad's exact words and the quick search).
2. `00_Governance/PROJECT_SCOPE_SUMMARY.md`, top two sections.
3. On branch `claude/form-platforms-chatgpt-20261030`, worktree `.claude/worktrees/chatgpt-business`, folder `02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/`: `platform_cards/chatgpt.json` and `claude.json`, `pack.py` (SETUP_ORDER, what each page holds), `revisions/CE-FORM-PLATFORMS-MACWIN-20261030/OUTPUTS_PLAN.md` (the four outputs: setup plan, training plan, workflow sequences, focus areas), the form questions behind `platform.devices`.
4. Existing related records: `09_Document_Templates/Review/CE-S258-CHECKLIST-PREP-20261025-d3f8/` (Claude setup guides Mac and Windows, Cowork), `06_Project_Architecture/Assessments/CE-UI-103_PLATFORM_ASSESSMENT_REVIEW.md`, `11_Training_and_Adoption/Review/CE-S259-GUIDE-STRATEGY-20261025-f7c2/STRATEGY_v0.1_Review.md`, `02_Discovery/Review/CE-S219-PLAN-EXAMPLE-20261022-d4b8/SETUP_AND_LEARNING_PLAN.md`, CE-OPP-136-05 in `00_Governance/CE-136_WORKFLOW_SKILL_OPPORTUNITIES.md`, and the voice guide and brand kit rules in AGENTS.md.
5. Current provider help pages for each product named, read on the day, with dates. Do not rely on memory for product behaviour.

## What to produce

1. A coverage table: each AI product or surface (Claude web, Claude Desktop, Cowork, Claude Code, ChatGPT web, ChatGPT desktop, Codex, phone apps) against each setup area (account settings, projects, linked folders or files, connectors, instructions, memory, training on chats, sharing, admin). Say covered, partly, not covered, or does not apply, with the source.
2. The business-wide items a setup plan should name even when they live in their own document: brand voice, design style rules, AI policy, trusted folders and what may go in them, connected apps. For each, say whether a document exists, its status, and where the setup plan should point to it.
3. A recommendation: what the setup plan holds itself, what it links to, and what becomes its own document. Keep the approved look and layout (D-DOCHEADER-20261110). Include the main trade-off and what would wait.
4. Questions Brad must answer, each short and answerable.

## Approvals in force

- D-DOCHEADER-20261110: header and setup plan look and layout approved.
- D-OUTPUTSPLAN-20261103, D-PLATFORMCARDS-20261030, D-DOCSTYLE-MASTER-20261107, D-FORMNEXT-20261109.
- Setup plan contents are not approved; coverage is reopened.

## Constraints

- Assessment only. No changes to the builder, cards or samples.
- Plain NZ English, no em dashes. Brad cannot click links while a question form is open: put the few lines he must judge in the question itself.
- Shared records on `claude/website-rethink-20261104` in the main working copy; take `.git/clarity-engine-save.lock` first.

## Output and location

`02_Discovery/Review/CE-SETUPPLAN-COVERAGE-20261110/ASSESSMENT.md` (for Brad) and `BACKGROUND.md` (evidence, sources, dates).

## Checks

Every product statement has a dated source. Every "not covered" names where it would go. Read the assessment as a non-technical owner.

## Next action

Read the sources, check current provider behaviour, write the assessment, then ask Brad the questions with Done / Next / Decision needed.

## Approval gate

Brad agrees the recommended coverage. That permits planning the setup plan changes; it does not permit building them, client use, output 2 or the button.

## Close-out

Manifest, checkpoint, successor prompt, NEXT_SESSION_MANIFEST, NEXT_SESSION, scope summary if the scope changes. CE-130 save on `claude/website-rethink-20261104`.

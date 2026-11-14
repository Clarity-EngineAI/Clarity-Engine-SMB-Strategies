# Learning approach plan: resume Clarity Engine from 00_Governance/NEXT_SESSION.md.

**DONE or replaced (marked 14 Nov 2026). Do not resume from this file. The live prompt is `00_Governance/Sessions/Prompts/2026-11-14-FORENSIC_AUDIT_HANDOFF_AND_TRAINING.md`.**

14 November 2026. Task ID: CE-LEARNAPPROACH-20261114. Status: ready to start. Plan only, nothing built. Manifest version: see PROJECT_MANIFEST.md header. Work in the worktree `.claude/worktrees/chatgpt-business/` (branch `claude/form-platforms-chatgpt-20261030`). Link every file with that full path.

## Objective
Map the whole learning cycle end to end before anything more is built, as one plain plan for Brad: from the big questionnaire Brad runs with the owner, through each staff member's own check, their personal training plan, lessons, a shared workflow library, and Brad's reporting. Say what is done by hand, what is semi-automated, and what each AI tool can actually do on each plan.

## What Brad asked for (14 November 2026, in chat)
1. **Breadcrumbs, never from scratch.** Nobody is asked to create something they do not understand. Offer a few options (for example the 4 reply styles), show what each one is and what it must include (for example no em dashes), have them copy and paste and follow steps. Make it harder only as they show they know it.
2. **Lessons come from each person's own answers.** The questionnaire and quiz answers drive what each person is taught and where they start. Staff should also choose one of the 4 reply styles (today only the owner can, `model.py` line 43; the staff check only asks whether instructions exist).
3. **Hands on, but not micro hands on.** After the big questionnaire with Brad, everything else is semi-automated.
4. **An AI agent may run the staff questionnaire** inside the business's chosen AI tool (ChatGPT or Claude) and produce what is needed for a personal training plan. How simple is that to set up and keep running?
5. **Brad can watch progress** through some kind of reporting.
6. **Harvest and share workflows.** When a staff member improves a taught workflow, Brad can get it, check it and share it to all staff, so everyone learns together and uses the same workflows. Stop everyone doing things differently.
7. **Learning modes.** Can built-in teaching or learning modes (Brad mentioned a Claude "teach" skill; ChatGPT and Claude both have learning modes) be fed each person's information?
8. **A learning project per staff member?** Decide whether each person gets their own project.

## Questions the plan must answer
- The full cycle, step by step, with who or what does each step (name the actor, never "it is done").
- Agent-run questionnaire versus the existing form: setup effort, reliability, how answers get back to Brad, cost, failure cases. Recommend one.
- Shared workflow library: where it lives (shared project, custom GPT, shared prompts, or a file), how a staff improvement is sent in, checked by Brad and shared out, and how version control stays simple.
- Reporting to Brad: what can be seen on each plan (Free, Plus, Team or Business, Enterprise for ChatGPT; Pro, Team, Enterprise for Claude), by what route, and what needs staff consent.
- Breadcrumb ladder: the steps from copy and paste, to choose and edit, to write their own, and what shows a person is ready for the next step.
- Learning modes and per-person projects: what exists today on each plan, with sources.
- What changes in work already approved: staff skills check (D-STAFFCHECK-20261102), outputs plan outputs 2 and 4 (D-OUTPUTSPLAN-20261103), training plan path (D-TRAININGPLAN-PATH-20261114), teaching requirements (on hold).

## Sources
1. `00_Governance/PROJECT_SCOPE_SUMMARY.md` and `CE-005_SERVICE_AND_DISCOVERY_PLAN.md` where present (service order: assess, make safe, train, then workflows).
2. `02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/revisions/CE-FORM-STAFFCHECK-20261102/STAFF_CHECK_STRATEGY.md` (topics, privacy, who sees what, group rule).
3. `.../revisions/CE-FORM-PLATFORMS-MACWIN-20261030/OUTPUTS_PLAN.md` (outputs 2 to 4, the button).
4. `.../revisions/CE-TRAININGPLAN-PLAN-20261114/TRAINING_PLAN_PLAN.md`.
5. `.../revisions/CE-TEACHREQ-20261114/TEACHING_REQUIREMENTS.md` (on hold; keep its sources, fix check 12).
6. `.../platform_cards/chatgpt.json` 1.7 and `claude.json` 0.7.
7. Current product pages for ChatGPT and Claude (projects, custom GPTs, shared projects, learning or study modes, admin and analytics, data export). Check every product claim against a live source and cite it.

## Approvals in force
D-OUTPUTSPLAN-20261103, D-STAFFCHECK-20261102, D-SETUPPLAN-FORMFIRST-20261110, D-TRAININGPLAN-PATH-20261114, D-LEARNAPPROACH-PLAN-20261114 (plan this approach first; teaching requirements on hold).

## Constraints
Plan only. No client use, no builds, no account changes. Staff answers stay private from the owner as approved, unless Brad changes that. Anyone whose work Brad can see must be told first (NZ Privacy Act 2020). No monitoring of anything outside what staff knowingly share. NZ English, no em dashes. Lesson shape stays Do this, Check this, Expected result.

## Output
`02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/revisions/CE-LEARNAPPROACH-20261114/LEARNING_APPROACH_PLAN.md`, status PROPOSED. Plain words first, one recommended path with its cons, alternatives in one line each, what is not checked.

## Checks
Every product claim has a live source and date. Every step names its actor. Nothing promised that a plan cannot do. Privacy and consent covered for each data flow.

## Next action and gate
Brad confirms the recommended path. That permits rewriting the teaching requirements and changing the staff check and outputs plan to match, each as its own session. It does not permit building.

Recommended next-session model: Claude Opus 5.5
Reasoning level: high
Reason: system design across tools, privacy and automation, with product research.

# Training scope documents rewrite: resume Clarity Engine from 00_Governance/NEXT_SESSION.md.

**DONE or replaced (marked 14 Nov 2026). Do not resume from this file. The live prompt is `00_Governance/Sessions/Prompts/2026-11-14-FORENSIC_AUDIT_HANDOFF_AND_TRAINING.md`.**

Saturday 14 November 2026. Task ID: CE-TRAINSCOPE-DOCS-20261114. Status: authorised by D-TRAINSCOPE-20261114. Work in the worktree `.claude/worktrees/chatgpt-business/` (branch `claude/form-platforms-chatgpt-20261030`).

Model: Opus 5.5
Reasoning level: high. Four linked documents must stay consistent with each other.

## Objective
Bring four documents in line with the confirmed training scope plan. Training teaches best-practice use of AI. Clarity Engine setup does the settings, voice, projects, memory, app connections and Admin handoff. No lesson teaches a step the setup plan already did.

## Files to read first, in this order
1. `02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/revisions/CE-TRAINSCOPE-REPLAN-20261114/TRAINING_SCOPE_REPLAN.md` (Approved, D-TRAINSCOPE-20261114). The section "What each document must change" is the work list. The "Recommended plan" has the new nine topics.
2. `.../revisions/CE-TRAININGSYSTEM-20261114/TRAINING_SYSTEM_STRATEGY.md`, lines 42 to 54 (old topics).
3. `.../revisions/CE-TRAININGPLAN-PLAN-20261114/TRAINING_PLAN_PLAN.md`, lines 22 to 31, 41, 55.
4. `.../revisions/CE-FORM-STAFFCHECK-20261102/STAFF_CHECK_STRATEGY.md`, lines 54, 67, 79, 91, 96 to 100, 106, 121, 192.
5. `.../revisions/CE-TEACHREQ-20261114/TEACHING_REQUIREMENTS.md`, lines 44, 98, 104 to 182.

Re-check each line number against the file before editing. They were taken from the replan report and may have moved.

## Approvals in force
D-TRAINSCOPE-20261114 (this work), D-TRAININGSYSTEM-20261114 (everything except its topic list), D-LEARNAPPROACH-PATH-20261114, D-TRAININGPLAN-PATH-20261114, D-STAFFCHECK-20261102, D-OUTPUTSPLAN-20261103, D-SETUPPLAN-FORMFIRST-20261110.

## The new nine topics
1. Privacy and the AI policy
2. Your voice: test and refine it
3. Working in projects
4. Memory habits
5. Asking well (old topics 5 and 6 merged, with the commands table)
6. Ongoing work (plan mode, context limits, next-session prompt)
7. Repeat jobs: commands, skills and artifacts
8. Checking answers
9. Using files and apps safely

## Do
- Training system strategy: swap the topic list; add the rule "a lesson never teaches a step the setup plan already did". Leave the four layers, assembler, progress record and stuck path alone.
- Training plan plan: new topic list; fix the "Lesson 2 puts the style into account instructions" line; move the "accepted voice" dependency to setup.
- Staff check strategy: turn the "Look" questions into setup checks (not scored, sent to the setup plan only, using the existing "setup problem" route); rewrite the best answer in lines 96 to 100; re-cut questions to the new topics; add 2 AI policy questions.
- Teaching requirements: replace the worked lesson with a training lesson ("What can go into the AI", from the AI policy template CE-AIPOLICY-20261106-b1e4); drop line 44's "finds or changes a setting" allowance and line 98's staff reply style; add check 21 "Teaches use, not setup: no step repeats a setup plan step". Checks 1 to 20 stay. Status stays Review.
- Mark each changed file with the decision ID and today's date in its status block.

## Do not
- Do not plan the four new setup steps here. That is the next session.
- Do not write lessons or questions beyond what the documents need. No builds, no client use.
- Do not approve the teaching requirements.
- NZ English, no em dashes. Platform cards stay the only source for menu names.

## Check before closing
Run a search across the four files for "account instructions", "Custom Instructions" and "reply style". Every hit must be either removed or sit in a setup-only context. Quote the search and its result in the checkpoint.

## Next action and gate
Brad reads the four changed documents and confirms. Then the setup steps are planned: `00_Governance/Sessions/Prompts/2026-11-14-SETUP_STEPS_PLAN_TRAINSCOPE.md`.

Recommended next-session model: Claude Opus 5.5
Reasoning level: high

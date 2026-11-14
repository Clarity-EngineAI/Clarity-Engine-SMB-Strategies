# Training scope documents rewritten

Saturday 14 November 2026. Task CE-TRAINSCOPE-DOCS-20261114. Authorised by D-TRAINSCOPE-20261114. Writer: Claude. Branch `claude/form-platforms-chatgpt-20261030`.

**Done:** the four documents now follow the confirmed training scope plan. Training teaches use of AI. Setup does the settings, voice, projects, memory, app connections and Admin handoff. Each file's status block names D-TRAINSCOPE-20261114 and today's date.
**Next:** Brad reads the four documents and confirms in chat. Then plan the setup steps: `00_Governance/Sessions/Prompts/2026-11-14-SETUP_STEPS_PLAN_TRAINSCOPE.md`.
**Decision needed:** Brad confirms the four changed documents.

## What changed

All four sit under `02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/revisions/`.

1. `CE-TRAININGSYSTEM-20261114/TRAINING_SYSTEM_STRATEGY.md`: the nine topics replaced; the setup rule added ("a lesson never teaches a step the setup plan already did"). Four layers, assembler, progress record and stuck path untouched. One example line renamed "Projects" to "Working in projects".
2. `CE-TRAININGPLAN-PLAN-20261114/TRAINING_PLAN_PLAN.md`: new topic list with the setup rule; the reply style row now feeds the guided voice setup, and the voice lesson tests and refines that voice; the voice dependency moved to setup as its own row.
3. `CE-FORM-STAFFCHECK-20261102/STAFF_CHECK_STRATEGY.md`: the five Look questions moved into a "Setup checks (not scored)" section using the existing setup problem route; the voice best answer is now "Edit the draft to how you'd send it, and let the voice learn from it"; questions re-cut to the nine new topics; 2 AI policy questions added (from the AI policy template, sections 3 and 6). Counted after the edit: 3 opening, 5 setup checks, 20 scored, 1 opt-in = 29 questions. Card tailoring lines, open items and the approval record updated to match.
4. `CE-TEACHREQ-20261114/TEACHING_REQUIREMENTS.md`: new topic list; the "finds or changes a setting" allowance replaced with "No lesson is a settings change"; check 21 added ("Teaches use, not setup: no step repeats a setup plan step"); the staff reply style line dropped; worked lesson replaced with "Lesson 1: What can go into the AI" from the AI policy template (CE-AIPOLICY-20261106-b1e4), marked 1 to 21. Checks 1 to 20 kept. Check 12's example changed from "their reply style" to "the kinds of information their business keeps"; the rule is unchanged. Status stays Review.

## Closing search

Command, run from the `revisions/` folder after the last edit:

`grep -n -i "account instructions\|Custom Instructions\|reply style"` across the four files.

Result, four hits, each in a setup-only or change-log line:
- `TEACHING_REQUIREMENTS.md:220`: "The staff reply style line under "What these checks do not cover" is gone. The voice comes from setup." (change log)
- `STAFF_CHECK_STRATEGY.md:15`: "AI not set up: no account instructions, memory never looked at. (Clarity Engine setup now does this. The check only reports it to the setup plan.)" (setup)
- `STAFF_CHECK_STRATEGY.md:265`: "Claude 0.2: only account instructions, projects and the desktop app have steps." (card coverage as of 2 November, marked "Recheck before building")
- `TRAINING_PLAN_PLAN.md:43`: "Reply style (`reply.style`) | Feeds the guided voice setup in the setup plan, not a lesson." (setup)

No hit for "Custom Instructions".

## Not tested or not safe to build on

- The new staff check questions and the worked lesson were read, not tried with anyone.
- The voice best answer says the voice "learns" from edits. How it learns is set by the guided voice setup, which is not planned yet. The staff check strategy flags this for recheck.
- "Open a new chat" in the worked lesson is plain words, not a card line. If check 6 counts it as a button name, no card holds it today.
- A business with no signed AI policy cannot have the lesson. The leave-out rule for that case is not written.
- The AI policy template sits on the website branch, not this one.
- The training system strategy still holds 9 em dashes from before this session. None were added.

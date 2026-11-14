# Training scope replan: resume Clarity Engine from this file.

**DONE or replaced (marked 14 Nov 2026). Do not resume from this file. The live prompt is `00_Governance/Sessions/Prompts/2026-11-14-FORENSIC_AUDIT_HANDOFF_AND_TRAINING.md`.**

Saturday 14 November 2026. Task ID: CE-TRAINSCOPE-REPLAN-20261114. Status: queued, not started. Work in the worktree `.claude/worktrees/chatgpt-business/` (branch `claude/form-platforms-chatgpt-20261030`).

Model: Opus 5.5, high. Planning across several approved documents.

## Why this exists
The teaching requirements review (CE-TEACHREQ-REVIEW-20261114) was stopped. The worked lesson teaches an owner to paste Custom Instructions into ChatGPT settings. Clarity Engine does that in the AI setup service, so the lesson trains people to do work already done for them. Brad's rule: training is best-practice use of AI in the business. Setup tasks are what Clarity Engine delivers. The approved strategy lists nine topics that blur the two. Teaching requirements stay at Review. Nothing was edited or approved.

## First job
Do not touch the teaching requirements yet. Read, then report what must change:
1. `02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/revisions/CE-TRAININGSYSTEM-20261114/TRAINING_SYSTEM_STRATEGY.md` (Approved, D-TRAININGSYSTEM-20261114; nine topics at lines 42 to 54).
2. `.../revisions/CE-TRAININGPLAN-PLAN-20261114/TRAINING_PLAN_PLAN.md`.
3. `.../revisions/CE-FORM-STAFFCHECK-20261102/STAFF_CHECK_STRATEGY.md`.
4. `.../revisions/CE-TEACHREQ-20261114/TEACHING_REQUIREMENTS.md` (worked lesson at lines 104 to 182).
For each topic say: setup (Clarity Engine delivers), training (owner and staff learn), or both, and which documents treat it wrongly. Then recommend, and ask Brad to confirm. Brad's approved strategy may need a new decision; do not change an Approved file without his say.

## Brad's notes, by topic (his words condensed; his source file: "Training Planning Notes_1.txt")
Nine topics plus a tenth, AI Policy.

1. **Privacy.** Training. Best-practice privacy and security for the business: what is and is not okay to put into the AI. The first quiz has a couple of questions to test understanding. If weak, it feeds the training plan.
2. **Account instructions and reply style.** Mostly a Clarity Engine guided process, not a settings lesson. Users upload 6 examples of their writing so the agent defines their voice. They test the voice, give examples of typical work and repeated replies, and learn how to refine it each time. Brad has built a backend "learning" instruction so each edit to an agent-written email improves the voice. Simple, step by step. At the end they email themselves to test quality. Email is connected during this. Open questions: is email connection too complex for simple guidance, or should it be a group training session where Brad helps anyone stuck and shows the human-in-the-loop stages (emails go to drafts; the agent says work is waiting in drafts). Role play: users email a colleague in the new voice and the colleague says if it sounds like them.
3. **Projects.** Setup is Clarity Engine's: define the projects from the form, generate prompts that extract knowledge from the AI's existing memory, load that as "knowledge" plus other context, and generate descriptions and project instructions. Who can see which project needs an access assessment. Training selected staff to set up projects may be valuable, but the extraction process stays Clarity Engine's. "Setting up projects" belongs in at least the Complete User Guide (everything, not tailored). Setup may let up to two people shadow. Best approach is Clarity Engine as an Admin user in their platform until handoff; the business may name an Admin who learns the deeper setup sequences. Each user may have their own project space. **Brad's questions for me:** how are projects joined so information is not isolated? Is there an overarching project, or roles that see all projects? How does knowledge grown in isolated projects feed a company knowledge base?
4. **Memory.** Setup covers the extraction prompt that seeds projects, and memory set for projects only. **Brad's question:** if project memory is locked to the project, how does knowledge grow across departments? He wants the deeper nuances of memory management explained.
5. **Chat habits.** Probably how to prompt and ask. Test users' ability, then train concise, high-quality prompting. Also context window management: project instructions warn when tokens are nearing a limit, with a "next session prompt" naming the advised model and effort. Intermediate and advanced: creating commands and skills for repeated tasks, with a simple, well designed table of the standard commands in each AI. Building skills is intermediate or advanced but must be in the training so users know it is possible.
6. **Asking well.** Brad assumes it connects to Chat habits. Decide whether to merge.
7. **Ongoing work.** Plan mode for larger new tasks. How to know when to build a skill or an artifact (intermediate and advanced), and how to share artifacts. How to set up a spec, manifest and next session prompt to keep context accurate. Putting the right examples in the project so the AI learns the goal.
8. **Checking answers.** Needs careful thought: the user must not conclude that doing it themselves is faster because everything must be checked. Show how to create and highlight efficiencies, and where and when to check. Human in the loop is central. Each department may say where it thinks checking is needed. Reinforce what should and should not go into the AI.
9. **Files and apps.** The owner first approves which apps and files may go into the AI and projects. Once agreed, each user connects their own accounts (Gmail, calendar, Xero finance). The AI policy sets a clear rule for adding apps.
10. **AI Policy.** Once generated, its content goes into the quiz, testing and training. Staff must follow it or there is no point having one.

## Questions Brad wants answered (research, with sources)
- Projects: how to connect projects so company knowledge is not siloed. Check what ChatGPT and Claude actually allow today (shared projects, roles, any company-wide knowledge). Cite current provider pages. Say what is not confirmed.
- Memory: how project-only memory interacts with company-wide knowledge, and what that means for the memory setup.
- Whether shadowing up to two people and an Admin handoff should be part of the service.

## Constraints
No client use. No builds. NZ English, no em dashes. Platform cards stay the only source for menu names, but menu walkthroughs belong in setup, not training lessons. Changes only on the form branch.

## Output
A short report to Brad: topic by topic setup / training / both, what each Approved or Review document must change, answers to the three research questions, and one recommended plan. No file edits to Approved documents until Brad confirms.

## Next action and gate
Brad confirms the recommended plan. Then a separate session rewrites the affected documents.

Recommended next-session model: Claude Opus 5.5
Reasoning level: high

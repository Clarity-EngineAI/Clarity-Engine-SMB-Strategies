# Research programme, Part 2: write Brad's project guide and the Opus brief

**Open this folder first:** `/Users/admin/Developer/____Clarity Engine Business Setup/.claude/worktrees/chatgpt-business` (branch `claude/form-platforms-chatgpt-20261030`). Do not search the main folder first.

In plain words: the plan is approved and all 65 prompts are written. This session writes the guide Brad follows to run the programme, and the brief Opus uses when the research is done. Nothing has been run yet.

Model: Fable 5.2, high effort, on Mac. Paste into Claude Code.
Written: 18 Nov 2026 by the Part 1 writing session.

## Where things stand

1. Done in Part 1, all in `13_Research_Programme/`: `HANDOFF_PROTOCOL.md`, `STATUS.md`, `DECISION_LOG.md`, five files in `Format_Reference_Pack/`, and 65 files in `Prompts/`.
2. Brad approved the plan on 18 Nov 2026 with the words "The plan is approved." It is row D001 in the decision log.
3. Not done: `BRAD_PROJECT_GUIDE.html`, `BRAD_PROJECT_GUIDE.md` and `OPUS_ORCHESTRATOR_BRIEF.md`. Session S55 will not start without the Opus brief.
4. Not checked by anyone: no prompt has been run. The two checker scripts do not exist until S01 builds them.

## Read first, in this order

1. `13_Research_Programme/PROGRAMME_PLAN.md`, all of it.
2. `13_Research_Programme/HANDOFF_PROTOCOL.md`, all of it. Section 8 has the queue rules and section 13 lists what Part 1 added to the plan.
3. `13_Research_Programme/STATUS.md` and `13_Research_Programme/DECISION_LOG.md`.
4. `00_Governance/Sessions/Prompts/2026-11-18-FABLE_RESEARCH_PROGRAMME_PLANNER.md` ("the brief"): section 4, the parts headed "Brad's project guide (the run sheet)" and "The Opus 5.5 orchestrator brief"; then sections 6 and 7.
5. `11_Training_and_Adoption/Field_Guide/field_guide_source.html`, for the guide layout. Read its styles, its contents list, its first two steps and its saved-progress script. The planner never opened this file, so do not lay out the guide before you have.
6. `00_Governance/WRITING_RULES.md`, `00_Governance/USER_GUIDE_FORMAT.md` and `11_Training_and_Adoption/Field_Guide/DIRECTION_NOTE.md`.
7. Six prompts, to see what Brad does in each kind of session: `S01_build-the-checkers.md`, `S05_first-question-anthropic.md`, `S11_writing-standard-research.md`, `L01_live-test-claude.md`, `S10_storage-pattern-verdict.md` and `FIX_from-a-review.md`, all in `13_Research_Programme/Prompts/`. Read the top block and parts 1 and 8 of each.
8. `13_Research_Programme/Prompts/S55_audit-phase-1-and-replan.md`, all of it. The Opus brief must agree with it.

## Write these, all as new files in `13_Research_Programme/`

1. `BRAD_PROJECT_GUIDE.html`: the whole programme as a guide Brad follows step by step. Follow the brief, section 4, "Brad's project guide (the run sheet)", in full.
2. `BRAD_PROJECT_GUIDE.md`: the same steps in Markdown, for Opus and Codex to read.
3. `OPUS_ORCHESTRATOR_BRIEF.md`: follow the brief, section 4, "The Opus 5.5 orchestrator brief", all five items, with plan sections 9, 10, 11 and 13.

## What the guide must carry from Part 1

1. Every session step gives: the app to open, the model and effort, the full path of the prompt file, where the output lands, and how Brad knows it worked. Take these from each prompt's top block and part 1, and from `STATUS.md`. Do not retype a model name from memory.
2. Brad's paste line is always: "Read [full path] and do exactly what it says."
3. The five deep research sessions (S11, S34 to S37) work differently. Brad attaches the prompt file and the files it lists, pastes the line, and saves the report into `13_Research_Programme/Knowledge/_Inbox/` under the name the prompt gives. Each prompt's "For Brad" list has the steps. His Deep research allowance was never checked.
4. The FIX prompt needs two extra things in the paste line: the review file and the session to fix. A re-review needs the words "Re-review after fix round <n>".
5. A session that stops early is carried on by pasting the same prompt again.
6. The stage stops need a step each, because nothing else turns Waiting rows into Ready ones: release Stage 2 after Stage 1; release Microsoft and Google after the first two providers; release Stage 3 after Stage 2. Brad says it to any Claude Code session, which logs it and changes the rows (protocol section 8).
7. The five gates need a step each: Gate 1 in S10, Gate D in S13, Gate F1 in S50, Gate F2 in S52, Gate 2 in S55. S54 ends in one more decision, the website path.
8. Before any live test Brad needs: the accounts in `Live_Tests/ACCOUNTS_PLAN.md` (S03 writes it), the set-up in `Live_Tests/SCREENSHOT_METHOD.md` (S04 writes it), and a Windows computer.
9. L02 runs in Claude Code, not Codex, because Codex's Computer Use lives inside the ChatGPT app it would be testing. The plan gives L06 to Codex. The L06 prompt tells Brad to use whichever tool worked in L02. Say this plainly in the guide.
10. Brad's ten inputs for workstream C are in plan section 12. Mark the step where each is needed.
11. Row D001 reads Brad's approval as covering the plan's provider order: Claude, ChatGPT, Microsoft, Google, with a stop after the first two. He named no change. Show the order early in the guide so he can correct it.
12. The 65 prompts share their rule blocks word for word. A change to a shared rule is one search and replace across `Prompts/`.

## Rules

1. New files only. Never change an existing file. `git status` must show only new files.
2. NZ English. No em dashes, no emojis. Plain "1." numbers. No Arial.
3. The guide is the first real test of the writing rules: numbered action lines, one action on each line, a time on each step, one Done tick on each step, a "You should see" line after each step, no explaining paragraphs, no selling.
4. The look is temporary: black on white, one readable font that is not Arial, marked "temporary look". It must read at 320 px wide with no sideways scroll.
5. The four diagrams are inline SVG in the page, not images: the whole sequence; who does what; the review loop; where the knowledge goes.
6. Never invent a model name, a price or a URL. The plan checked seat prices only, not usage cost (plan section 14, item 8). The honest total says so. It does not guess a dollar figure.
7. No helper agents unless Brad says yes first.

## Checks before closing

These are the brief's section 7, item 2. Run each one and show the output.

1. Every prompt still has all nine parts: a grep for the nine headings, with the count for each file.
2. The pack has five files, each with the format-only line on line 1.
3. The guide has its four diagrams, a Done tick and a "You should see" line on every step, and no sideways scroll at 320 px. Open it in a browser tool to check the last one.
4. Workstream D is scheduled before any Phase 2 writing.
5. The prompts for workstreams F and G exist and sit in the sequence.
6. The project content map covers all six projects at both stages.
7. Every session has a model, an effort and a tool.
8. Every prompt path in the guide exists: run `test -f` on each one.
9. `git status` shows only new files.

## Close

1. Commit the new files by name with a message that says why, and push.
2. Run `open` on `BRAD_PROJECT_GUIDE.html` so Brad sees it in Chrome, and give him its full path.
3. Tell Brad what was written and what was not checked. His next step is the first step of the guide: session S01, pasted into Codex.

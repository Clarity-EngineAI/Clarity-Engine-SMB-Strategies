# Research programme, Part 1: write the prompts, the format pack and the handoff files

**Open this folder first:** `/Users/admin/Developer/____Clarity Engine Business Setup/.claude/worktrees/chatgpt-business` (branch `claude/form-platforms-chatgpt-20261030`). Do not search the main folder first.

In plain words: the plan for the research programme is written and Brad has approved it. This session writes the 65 prompts the plan lists, plus the small files they depend on. A second session then writes Brad's project guide and the Opus brief.

Model: Fable 5.2, high effort, on Mac. Paste into Claude Code.
Written: 18 Nov 2026 by the planner session, which reached its token limit before the writing.

Run this only after Brad has approved the plan. If `13_Research_Programme/DECISION_LOG.md` does not exist yet, ask Brad once: "Is the programme plan approved, and with what changes?" Apply his changes to the plan first.

## Read first, in this order

1. `13_Research_Programme/PROGRAMME_PLAN.md`, all of it. It is the specification. Sections 5, 6, 7, 8, 10 and 15 matter most.
2. `00_Governance/Sessions/Prompts/2026-11-18-FABLE_RESEARCH_PROGRAMME_PLANNER.md`, sections 2, 3, 4 and 6 only. Section 2 holds the question sets (A1 to A12, B1 to B10, C1 to C4, D, E, F, G) that the prompts must carry.
3. `11_Training_and_Adoption/Field_Guide/GEMINI_FACTS_AND_STEP_MAP.md`, as the model of a fact check done well.
4. `00_Governance/WRITING_RULES.md`, for the do and don't pair in the pack.

Do not re-run the planner's web checks. Its results are in section 1 of the plan.

## Write these, all as new files in `13_Research_Programme/`

1. `HANDOFF_PROTOCOL.md`: the task, result and review formats from plan section 10, with one filled-in example of each, the naming rules, the queue rule, and the proposed wording for AGENTS.md and CLAUDE.md (proposed only, not applied).
2. `STATUS.md`: one row per session from plan section 5 (ID, session, tool, model and effort, needs, state, result, review, date). All states start as Ready or Waiting.
3. `DECISION_LOG.md`: the heading row, and one first row for Brad's approval of the plan, with the date and his words.
4. `Format_Reference_Pack/`: the five examples in brief section 4. Every file starts with the line "FORMAT EXAMPLE ONLY. Not facts. Do not cite." Use `https://example.com/...` for every URL so no example can be mistaken for a source.
5. `Prompts/`: one file per row of plan section 5. Names: `S01_build-the-checkers.md` and so on, `L01_...`, `FIX_from-a-review.md`. Each has all nine parts from brief section 4 and the blocks in plan section 15. Deep research prompts (S11, S34 to S37) must stand alone, because that tool cannot read this folder: put the rules, the layout and the self-check inside them, and say which files Brad attaches.
6. For S50, S51, S53 and S54, list the files named in brief section 1, item 7, last bullet. Add `12_Business/Marketing/WEBSITE_STRATEGY_V2.md` (main folder) to S53 and S54. S50 and S53 must use the impeccable skill. S50 assesses the current brand rules; it does not follow them.

## Rules

1. New files only. Never change an existing file. `git status` must show only new files.
2. NZ English. No em dashes, no emojis. Plain "1." numbers.
3. A prompt that a model reads may be technical. Anything Brad reads is plain.
4. Never invent a model name, a price or a URL. Use the names in plan sections 1 and 6, with the fallback beside each.
5. No helper agents unless Brad says yes first.

## Checks before closing

1. Count the prompt files: 65. Run `ls 13_Research_Programme/Prompts | wc -l`.
2. Every prompt has all nine parts. Check with a grep for the nine headings and show the count per file.
3. The pack has five files, each with the format-only line on line 1.
4. Every session ID in `STATUS.md` has a prompt file, and the reverse.
5. `git status` shows only new files.

## Close

1. Commit the new files by name with a message that says why, and push.
2. Write the Part 2 prompt as a new file beside this one: `2026-11-18-RESEARCH_PROGRAMME_WRITE_GUIDE.md`. Part 2 writes `BRAD_PROJECT_GUIDE.html` and `.md` and `OPUS_ORCHESTRATOR_BRIEF.md` from brief section 4 and the plan, then runs the checks in brief section 7, item 2, and opens the guide in Chrome. Part 2 must first read `11_Training_and_Adoption/Field_Guide/field_guide_source.html` for the guide layout, because the planner did not open it. Recommended model for Part 2: Fable 5.2, high effort.
3. Tell Brad what was written, what was not checked, and give him the Part 2 paste line.

# S10: Verdict on the storage pattern, provider by provider (Gate 1)

**Open this folder first:** `/Users/admin/Developer/____Clarity Engine Business Setup/.claude/worktrees/chatgpt-business` (branch `claude/form-platforms-chatgpt-20261030`). Do not search the main folder first.

In plain words: read the research and the live test results, and say for each product whether a shared company library and a personal folder can be used together. Then Brad approves one pattern for each.

Paste into Claude. Model: Opus 5.5, effort high.
Row in `13_Research_Programme/STATUS.md`: S10. Needs: L01, L02, L03, L04 (each Done or Stopped).

---

## 1. Model, effort and tool

1. Tool: Claude Code, opened on this folder.
2. Model and effort: Opus 5.5, high.
3. Why this is the cheapest that works: This session makes a judgement that later work is built on. That is what the plan keeps Opus for.
4. No helper agents and no subagents. Brad has not approved them for this session.

## 2. Question set and what is out

This session answers:

1. For each provider, does Brad's hypothesis hold on the desktop app? Answer with one of: works, works with limits, does not work, not yet tested.
2. What breaks, and on which computer?
3. What is the closest pattern that works? Set it out as what CE sets up once, and what a staff member does each day.
4. What is still unproven, and what would prove it?
5. Across the four providers, what is the same, and what differs?
6. What would have to change in CE's storage explainer and field guides? List the changes. Make none.

Out of scope:

1. Writing guide steps or training. Phase 2 does that.
2. Editing the storage explainer, a field guide or any topic file.
3. New web research. A verdict that needs a fact nobody has is an open item.
4. Topics other than `a04`. The track sessions cover them.

## 3. Read first

1. `13_Research_Programme/STATUS.md`, row S10. If its State is not Ready, or a need is not met, stop and tell Brad which one. If it is clear to run, set the State to Running. `HANDOFF_PROTOCOL.md` section 8 says how a need is met.
2. `13_Research_Programme/HANDOFF_PROTOCOL.md`, sections 3, 6, 7, 8 and 11.
3. `00_Governance/Sessions/Prompts/2026-11-18-FABLE_RESEARCH_PROGRAMME_PLANNER.md`, section 1, the parts headed "Why this programme exists" and "Brad's hypothesis to test first".
4. The four topic files named `a04-shared-plus-personal.md` in `13_Research_Programme/Knowledge/Anthropic/`, `OpenAI/`, `Microsoft/` and `Google/`.
5. The four live test summaries named `t01-live-test-shared-plus-personal.md` in the same folders.
6. `13_Research_Programme/Handoff/Reviews/V-S09.md`, and any `V-S09-r2.md`.
7. The four live test results: `13_Research_Programme/Handoff/Results/R-L01.md` to `R-L04.md`.
8. `11_Training_and_Adoption/Storage_Explainer/storage_explainer_source.html`, to list what would change. Read the headings and the "Good to know" part.
9. `13_Research_Programme/Format_Reference_Pack/02_workflow-diagram-example.md`

Read only what is listed. If a listed file is missing, stop and tell Brad. Do not search the main folder for another copy.

## 4. Sources

1. Only the topic files, the live test summaries and the result files named in part 3.
2. Cite each one as the file name and the claim number, with that claim's label.
3. Do no web research. If a verdict needs a fact that is not in those files, write it as an open item.

## 5. Outputs

1. `13_Research_Programme/Knowledge/General_Information/x01-storage-pattern-verdict.md`, in the report layout. Its Research credits table has no rows, because every fact comes from a topic file.
2. `13_Research_Programme/Knowledge/General_Information/INDEX.md`: create it if it is missing, and add one row.
3. `13_Research_Programme/Handoff/Results/R-S10.md`

Create a folder if it is missing. Write no other file.

Parts of the verdict file, after the header block:

1. `## Decisions for Brad`: one line for each provider with the recommended pattern, then "Confirm the recommended path". Plain words. Brad reads this part.
2. One part for each provider: the verdict; what works, with the claim and its label beside each line; what breaks; the closest working pattern as two numbered lists (CE sets up once, staff do each day); one Mermaid diagram of that pattern; what is unproven.
3. `## Across the four providers`
4. `## What would change in CE's explainer and guides`
5. `## Not checked`, the Back to index line, and `## Research credits`.

## 6. Do and do not

Do:

1. Base every line a staff member would click on a Verified live claim. Base set-up lines on Documented or better.
2. Put the label beside every line of a pattern. Where the live test was done on the Mac only, say "Mac only".
3. Where a live test did not run, the verdict is "not yet tested". Say what is missing.
4. Give one recommended pattern for each provider, with the reason and its honest downside.
5. Draw one diagram for each provider in the layout of the pack's second example.
6. Where the review and the live test disagree with a topic file, say so and say which you relied on.
7. Write in NZ English. No em dashes, no emojis, and plain "1." numbers.
8. Put every date as `2026-11-20`, and every price with its currency, its billing period and whether GST is included.
9. Say what you did not check and what could go wrong. Put it in the "Not checked" part of each file and of the result file.

Do not:

1. Raise a label, or treat a Documented claim as proven for a clicked step.
2. Fill a gap with a guess. Write "not yet tested".
3. Recommend a pattern that tells staff to copy company files into their own AI space.
4. Edit any file this prompt does not list as an output.
5. Change an existing project file. Outside `13_Research_Programme/` nothing changes at all.

## 7. Self-check

1. Run `python3 13_Research_Programme/Tools/check_topic.py --report 13_Research_Programme/Knowledge/General_Information/x01-storage-pattern-verdict.md` and paste the output into the result file.
2. List every claim the verdict cites: the file, the claim number and its label. Open each one and confirm the label matches. Paste the list.
3. Show that each provider has a verdict, a pattern, a diagram and an unproven list.
4. List every line in a pattern that rests on less than Verified live.
5. Report what you checked, with the output. Do not report only that you checked.

## 8. Hand-off

1. Write `13_Research_Programme/Handoff/Results/R-S10.md` in the layout in `HANDOFF_PROTOCOL.md` section 3.
2. In `STATUS.md`, edit row S10 only: the State (Done, or Stopped), the result file name and today's date.
3. Run `git add` on each of your files by name. Commit with one sentence that says why, ending with the date. Run `git push`. Never use `git add -A` or `git add .`.
4. Run `git status --short` after the push and paste what it prints into your reply to Brad.
5. What the next session needs from this one: the approved pattern for each provider. Sessions S14 to S29 read this file before they write about storage, and Phase 2 builds the guides on it.
6. Tell Brad, in plain words and in under 150 words: the verdict for each provider in one line each, then the recommended pattern, then what is still unproven. Ask Brad to confirm the recommended path.

**Gate 1.** Stop here and show Brad the decision: the storage pattern for each provider. Give one recommended path, the reason for it and its honest downside, and ask him to confirm the recommended path. If he approves in this chat, add a row to `13_Research_Programme/DECISION_LOG.md` with the next number, today's date, the decision, and his exact words. If he asks for changes, make them and ask again. If he does not answer in this session, say so in the result file. The next session that needs Gate 1 will ask him.

## 9. Size

1. Four providers, about twelve files to read, one file to write. This fits one session.
2. If the stop rule hits, finish whole providers in this order: Anthropic, OpenAI, Microsoft, Google.
3. Stop at 60 percent of the context or 90 minutes, whichever comes first. Then write the result file with what is unfinished, and set your row to Stopped. `HANDOFF_PROTOCOL.md` section 8 says how the next session carries on.

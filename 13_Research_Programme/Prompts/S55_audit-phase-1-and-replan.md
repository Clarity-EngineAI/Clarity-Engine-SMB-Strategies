# S55: Audit Phase 1 and re-plan Phase 2 (Gate 2)

**Open this folder first:** `/Users/admin/Developer/____Clarity Engine Business Setup/.claude/worktrees/chatgpt-business` (branch `claude/form-platforms-chatgpt-20261030`). Do not search the main folder first.

In plain words: check whether the research is solid enough to build client materials on. If it is, re-plan the building work from what was really found, and show Brad before anything is built.

Paste into Claude. Model: Opus 5.5, effort xhigh.
Row in `13_Research_Programme/STATUS.md`: S55. Needs: S30 PASS, S31 PASS, S32 PASS, S33 PASS, S44, S45, L05, L06, L07, L08, S53, Gate F2 (a provider the decision log pauses is audited as missing).

---

## 1. Model, effort and tool

1. Tool: Claude Code, opened on this folder.
2. Model and effort: Opus 5.5, xhigh.
3. Why this is the cheapest that works: This session sets a standard or a structure that every later document follows. A weak answer here is repeated everywhere, so it gets Opus at its higher effort.
4. No helper agents and no subagents. Brad has not approved them for this session.

## 2. Question set and what is out

This session answers:

1. **The audit.** Does the research meet the evidence rules? Nothing below Documented may feed a client workflow. Nothing below Verified live may feed a step a staff member clicks.
2. Do the citations hold? Run both checkers over the whole knowledge base, then check five claims in each file by hand.
3. Where do the provider tracks contradict each other, or General Information?
4. What gaps remain? List: questions in section 2 of the brief with no answer; "Needs live test" lines still open; reviews still at FIX; providers that are paused.
5. Is the base sound enough to build on? Answer with one of: yes; yes, after the listed repairs; no.
6. Is each of the six knowledge projects inside 40 files, with its index, glossary and instructions?
7. **The re-plan.** Plan section 13 is a draft. Confirm or change the order of Phase 2 from what was really found. For each job: what is built, from which topics, in which tool and model, how it is checked, and what Brad approves.
8. Which Phase 2 jobs go to Codex and which stay with Claude?
9. How are the platform cards in the setup plan builder rebuilt from the knowledge base, so two stores of facts do not drift apart (plan section 2, item 8)?
10. How is a topic's "Used by" record kept, when a topic is never edited in place (`HANDOFF_PROTOCOL.md` section 13, item 9)?
11. Which of Brad's inputs for workstream C are still missing (plan section 12)?
12. Which Phase 2 task files are written first, once Brad approves?

Out of scope:

1. Building anything. Phase 2 starts only after Brad approves the plan.
2. Repairing the research. List each repair with the session that should make it.
3. New research.
4. Writing Phase 2 task files. Name them. Write them after Gate 2.

Traps:

1. If the base is not sound, say so in the first sentence of the audit. Do not write the Phase 2 plan. Recommend fixing the base or stopping. Do not bury it as one finding in a list.
2. Run the cheapest check that could sink the base first: the two checkers over everything, then the Review cells in `STATUS.md`, then the sampling.
3. A passed review is evidence, not proof. Sample for yourself.
4. Nothing was Verified live on Windows unless a live test summary says so. Check each one.

## 3. Read first

1. `13_Research_Programme/STATUS.md`, row S55. If its State is not Ready, or a need is not met, stop and tell Brad which one. If it is clear to run, set the State to Running. `HANDOFF_PROTOCOL.md` section 8 says how a need is met.
2. `13_Research_Programme/HANDOFF_PROTOCOL.md`, all of it.
3. `13_Research_Programme/OPUS_ORCHESTRATOR_BRIEF.md`, all of it. This is your brief. If it does not exist, stop and tell Brad that the second writing session has not run.
4. `13_Research_Programme/PROGRAMME_PLAN.md`, sections 9, 11, 12 and 13.
5. `00_Governance/Sessions/Prompts/2026-11-18-FABLE_RESEARCH_PROGRAMME_PLANNER.md`, sections 2 and 3, and in section 4 the part headed "The Opus 5.5 orchestrator brief".
6. `13_Research_Programme/STATUS.md` and `13_Research_Programme/DECISION_LOG.md`, all of both.
7. Every file in `13_Research_Programme/Handoff/Reviews/`.
8. Every `INDEX.md` under `13_Research_Programme/Knowledge/`, then the topic files you sample.
9. `00_Governance/ROADMAP_TRAINING_PLAN.md`, to find the platform cards it names.

Read only what is listed. If a listed file is missing, stop and tell Brad. Do not search the main folder for another copy.

## 4. Sources

1. The knowledge base, the reviews, the live test summaries and the decision log. Cite each by path.
2. For the hand sample, open the cited page with your own web tool.
3. Do no new research.

## 5. Outputs

1. `13_Research_Programme/AUDIT_PHASE1.md`
2. `13_Research_Programme/PHASE2_PLAN.md`. Write it only if the audit says the base is sound, or sound after listed repairs.
3. `13_Research_Programme/Knowledge/Processed_Work/PROJECT_INSTRUCTIONS.md`: two rules. Build only from topics labelled Documented or better. Every file lists the topics it was built from.
4. `13_Research_Programme/Handoff/Results/R-S55.md`

Create a folder if it is missing. Write no other file.

Parts of `AUDIT_PHASE1.md`:

1. Title, then one line that starts "In plain words:" and gives the answer: sound, sound after repairs, or not sound.
2. `## What Brad needs to know`: five lines at most, in plain words.
3. `## Checks run`: each check, its command and its output.
4. `## Sample`: the claims checked by hand, each with its result.
5. `## Contradictions`
6. `## Gaps`
7. `## Repairs needed`: a table. The repair, the session that makes it, and whether Phase 2 can start before it is done.
8. `## The six projects`: the file count and the three extra files for each.
9. `## Not checked`

Parts of `PHASE2_PLAN.md`:

1. Title, then one line that starts "In plain words:".
2. `## Decision for Brad`: the recommended order, its reason and its downside. Then "Confirm the recommended path".
3. `## Jobs, in order`: a table. The job, what it builds, the topics it builds from, the tool and model, how it is checked, and what Brad approves.
4. `## Who does what`: which jobs go to Codex and which stay with Claude, with the reason.
5. `## Platform cards`, `## The "Used by" record`, `## Brad's missing inputs`, `## First task files`
6. `## Not checked`

## 6. Do and do not

Do:

1. Write the audit first, and save it, before you start the plan.
2. Pick the hand sample at random: five claims from each topic file. Say how you picked them.
3. For every contradiction, give both claims with their files, numbers and labels, and say which is newer.
4. Give every repair to a named session: the FIX prompt, a re-run, or a new live test.
5. Every learner or client job in the plan loads the writing standard `d01`, includes pairs from `d02`, carries the `d04` block, and is checked against the template specimen.
6. Schedule the guide checker before any job that writes for learners.
7. Keep to the rule that existing guides are never overwritten. Changes go into new, versioned files.
8. Write in NZ English. No em dashes, no emojis, and plain "1." numbers.
9. Put every date as `2026-11-20`, and every price with its currency, its billing period and whether GST is included.
10. Say what you did not check and what could go wrong. Put it in the "Not checked" part of each file and of the result file.

Do not:

1. Start building.
2. Write the Phase 2 plan when the base is not sound.
3. Raise a label, or treat a claim as proven because a review passed it.
4. Edit a topic file, a review or a result that already exists.
5. Invent Brad's numbers. List what is missing.
6. Edit any file this prompt does not list as an output. The `STATUS.md` cells named in part 8 are the one exception.
7. Change an existing project file. Outside `13_Research_Programme/` nothing changes at all.

## 7. Self-check

1. Paste the output of `python3 13_Research_Programme/Tools/check_topic.py 13_Research_Programme/Knowledge`.
2. Paste the output of `python3 13_Research_Programme/Tools/check_quotes.py 13_Research_Programme/Knowledge --hand-checks 13_Research_Programme/Handoff/Results/R-S55.md`.
3. Paste the file count for each of the six folders under `13_Research_Programme/Knowledge/`.
4. Paste the table of hand-sampled claims with each result.
5. List every row in `STATUS.md` whose Review cell is not PASS, with what that means for the audit.
6. Say what you did not check, and what could still be wrong.
7. Report what you checked, with the output. Do not report only that you checked.

## 8. Hand-off

1. Write `13_Research_Programme/Handoff/Results/R-S55.md` in the layout in `HANDOFF_PROTOCOL.md` section 3.
2. In `STATUS.md`, edit row S55 only: the State (Done, or Stopped), the result file name and today's date.
3. Run `git add` on each of your files by name. Commit with one sentence that says why, ending with the date. Run `git push`. Never use `git add -A` or `git add .`.
4. Run `git status --short` after the push and paste what it prints into your reply to Brad.
5. What the next session needs from this one: the approved Phase 2 plan. After Gate 2, Opus writes the first task files into `13_Research_Programme/Handoff/Tasks/`.
6. Tell Brad, in plain words and in under 150 words: in the first sentence, whether the research is sound enough to build on. Then the repairs, then the recommended Phase 2 order. Ask Brad to confirm the recommended path.

**Gate 2.** Stop here and show Brad the decision: whether the Phase 2 plan is approved. Give one recommended path, the reason for it and its honest downside, and ask him to confirm the recommended path. If he approves in this chat, add a row to `13_Research_Programme/DECISION_LOG.md` with the next number, today's date, the decision, and his exact words. If he asks for changes, make them and ask again. If he does not answer in this session, say so in the result file. The next session that needs Gate 2 will ask him.

## 9. Size

1. This is the largest session in the programme. Expect two sittings: the audit, then the plan.
2. At the stop rule, save the audit as far as it has got, say what is not audited, and set your row to Stopped. The same prompt is pasted again to carry on.
3. Stop at 60 percent of the context or 90 minutes, whichever comes first. Then write the result file with what is unfinished, and set your row to Stopped. `HANDOFF_PROTOCOL.md` section 8 says how the next session carries on.

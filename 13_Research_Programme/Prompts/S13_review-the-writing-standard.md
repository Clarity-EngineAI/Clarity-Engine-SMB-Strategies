# S13: Review the writing standard (Gate D)

**Open this folder first:** `/Users/admin/Developer/____Clarity Engine Business Setup/.claude/worktrees/chatgpt-business` (branch `claude/form-platforms-chatgpt-20261030`). Do not search the main folder first.

In plain words: check the new writing standard against what Brad asked for, and try its checks on two real guides to see whether they catch the right lines.

Paste into Codex. Model: GPT-6.2-Astra, effort high.
Row in `13_Research_Programme/STATUS.md`: S13. Needs: S12.

---

## 1. Model, effort and tool

1. Tool: Codex, which is the ChatGPT desktop app with Codex selected, running Local on this folder. Never Worktree, because a Worktree chat starts on no branch.
2. Model and effort: GPT-6.2-Astra, high. If GPT-6.2-Astra is not in the picker, use GPT-6-Astra, high.
3. Why this is the cheapest that works: A wrong reading here is costly. Astra's allowance is far smaller than Sol's, so the plan uses it in three sessions only: S13, S41 and S52.
4. If the picker words the effort differently, pick the nearest one and say which in the result file.
5. No helper agents and no subagents. Brad has not approved them for this session.

## 2. Question set and what is out

This session answers:

1. Does the standard deliver all six items in section 2, part D of the brief?
2. Is each rule's basis real? Is the quote on its page, and does the quote support the rule?
3. Does every rule have a do and don't pair? Does each "don't" read the way an AI model really writes?
4. Try the checks in `d03` on two existing guides. Which lines does each check flag? Which flags are false alarms? Which faults would a reader see that no check catches?
5. Can each check in `d03` be built as a script exactly as specified?
6. Does `d04` cover every rule, and is it short enough to paste into a prompt?
7. Are the three clashes in plan section 2, item 6 settled, each with a reason?

Out of scope:

1. Rewriting the standard. Write findings.
2. Building the real checking script. A throwaway script in a temporary folder outside the repo is allowed, to try the checks.
3. Changing either guide.

Traps:

1. Check whether the Plain Language Act 2022 is still in force before quoting it. Quote legislation.govt.nz for its status on the day you read it.

## 3. Read first

1. `13_Research_Programme/STATUS.md`, row S13. If its State is not Ready, or a need is not met, stop and tell Brad which one. If it is clear to run, set the State to Running. `HANDOFF_PROTOCOL.md` section 8 says how a need is met.
2. `13_Research_Programme/HANDOFF_PROTOCOL.md`, sections 4, 5, 6, 7, 8 and 11.
3. `00_Governance/Sessions/Prompts/2026-11-18-FABLE_RESEARCH_PROGRAMME_PLANNER.md`, section 2, part D only.
4. The four files `d01` to `d04` in `13_Research_Programme/Knowledge/General_Information/`.
5. `13_Research_Programme/Handoff/Results/R-S12.md`
6. `00_Governance/WRITING_RULES.md`
7. `11_Training_and_Adoption/Field_Guide/field_guide_source.html`: the first three steps only.
8. `11_Training_and_Adoption/Field_Guide/field_guide_source_gemini.html`: the first three steps only.
9. `13_Research_Programme/PROGRAMME_PLAN.md`, section 2, item 6.

Read only what is listed. If a listed file is missing, stop and tell Brad. Do not search the main folder for another copy.

## 4. Sources

1. Only the pages the four files cite. Open each sampled page with your own web tool.
2. Open every quote the author marked as checked by hand.

## 5. Outputs

1. `13_Research_Programme/Handoff/Reviews/V-S13.md`, with one verdict for S12.

Create a folder if it is missing. Write no other file.

## 6. Do and do not

Do:

1. Run both checkers on the four files and paste the output.
2. Pick the quote sample with `--list-sample 20 --seed 13` and open each one.
3. Try each check in `d03` on the first three steps of both guides. Give a table: the check, the guide, the lines flagged, how many were real faults, how many were false alarms.
4. List any rule with no pair, any pair whose "do" changes the content, and any rule that `d04` leaves out.
5. For each check that cannot be built as written, say what is missing from its specification.
6. Write each finding with its file, its line, the problem and a suggested fix.
7. Write in NZ English. No em dashes, no emojis, and plain "1." numbers.
8. Put every date as `2026-11-20`, and every price with its currency, its billing period and whether GST is included.
9. Say what you did not check and what could go wrong. Put it in the "Not checked" part of each file and of the result file.

Do not:

1. Edit any of the four files, or either guide.
2. Give PASS while a rule rests on a quote that is not on its page.
3. Leave a throwaway script in the repo.
4. Invent a URL, or quote from memory.
5. Edit any file this prompt does not list as an output. The `STATUS.md` cells named in part 8 are the one exception.
6. Change an existing project file. Outside `13_Research_Programme/` nothing changes at all.

## 7. Self-check

1. Paste the output of `python3 13_Research_Programme/Tools/check_topic.py --report 13_Research_Programme/Knowledge/General_Information/d01-instructional-writing-standard.md 13_Research_Programme/Knowledge/General_Information/d02-do-and-dont-pairs.md 13_Research_Programme/Knowledge/General_Information/d03-mechanical-check-specification.md 13_Research_Programme/Knowledge/General_Information/d04-self-check-block.md`.
2. Paste the output of `python3 13_Research_Programme/Tools/check_quotes.py 13_Research_Programme/Knowledge/General_Information/d01-instructional-writing-standard.md 13_Research_Programme/Knowledge/General_Information/d02-do-and-dont-pairs.md 13_Research_Programme/Knowledge/General_Information/d03-mechanical-check-specification.md 13_Research_Programme/Knowledge/General_Information/d04-self-check-block.md --hand-checks 13_Research_Programme/Handoff/Reviews/V-S13.md`.
3. Paste the table of checks tried on the two guides.
4. Paste the six items of brief section 2, part D, each with "delivered", "partly" or "missing" and where.
5. Count the findings by level.
6. Report what you checked, with the output. Do not report only that you checked.

## 8. Hand-off

1. Write `13_Research_Programme/Handoff/Reviews/V-S13.md` in the layout in `HANDOFF_PROTOCOL.md` section 4. A review session writes no result file.
2. In `STATUS.md`, set row S13 to Done with the review file name and today's date. In the Review cell of each row you reviewed (S12), write the verdict and `V-S13`. Where the verdict is FIX or FAIL, set that row's State to Fix. Edit no other cell.
3. Run `git add` on each of your files by name. Commit with one sentence that says why, ending with the date. Run `git push`. Never use `git add -A` or `git add .`.
4. Run `git status --short` after the push and paste what it prints into your reply to Brad.
5. What the next session needs from this one: S51 writes the template specimen to this standard, so it needs Gate D logged.
6. What the next session needs from this one: Every Phase 2 writing prompt loads `d01`, includes the pairs from `d02`, and carries the `d04` block.
7. Tell Brad, in plain words and in under 150 words: the verdict first, then what the checks caught and missed on the two guides, then the decisions waiting on Brad. Ask him to confirm the recommended path.

**Gate D.** Stop here and show Brad the decision: whether the writing standard is approved, and the answer to each of the three clashes. Give one recommended path, the reason for it and its honest downside, and ask him to confirm the recommended path. If he approves in this chat, add a row to `13_Research_Programme/DECISION_LOG.md` with the next number, today's date, the decision, and his exact words. If he asks for changes, make them and ask again. If he does not answer in this session, say so in the result file. The next session that needs Gate D will ask him.

## 9. Size

1. Four files to review and six steps of real guide text to test. This fits one session.
2. If the stop rule hits, finish questions 1, 2 and 4 first.
3. Stop at 60 percent of the context or 90 minutes, whichever comes first. Then write the result file with what is unfinished, and set your row to Stopped. `HANDOFF_PROTOCOL.md` section 8 says how the next session carries on.

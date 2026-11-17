# S12: Write CE's Instructional Writing Standard

**Open this folder first:** `/Users/admin/Developer/____Clarity Engine Business Setup/.claude/worktrees/chatgpt-business` (branch `claude/form-platforms-chatgpt-20261030`). Do not search the main folder first.

In plain words: write the one standard that says how every CE guide, card, slide and script must read, with a wrong and a right example for each rule, and a list of checks a script can run.

Paste into Claude. Model: Opus 5.5, effort xhigh.
Row in `13_Research_Programme/STATUS.md`: S12. Needs: S01 PASS, S11 report saved in `Knowledge/_Inbox/` (Brad).

---

## 1. Model, effort and tool

1. Tool: Claude Code, opened on this folder.
2. Model and effort: Opus 5.5, xhigh.
3. Why this is the cheapest that works: This session sets a standard or a structure that every later document follows. A weak answer here is repeated everywhere, so it gets Opus at its higher effort.
4. No helper agents and no subagents. Brad has not approved them for this session.

## 2. Question set and what is out

This session answers:

1. What is CE's Instructional Writing Standard for each kind of content CE makes: step-by-step guide, quick reference card, explainer for a business owner, slide, video script, prompt library card, and glossary entry? For each one: its purpose, its structure, its line and length limits, and what it must never contain.
2. What is the do and don't pair for every rule? Each "don't" is a real failure, written the way an AI model writes it: a paragraph where steps belong, a sales line, a hedge, a stack of reasons, a step with two actions, a vague "navigate to". Each "do" is the same content, fixed.
3. Which checks can a script run over any guide? Specify each one. Phase 2 builds the script.
4. What is the self-check block that every writing prompt must carry, so a model reviews its own draft against the standard and reports what failed and what it fixed?
5. Where does the standard agree with CE's approved rules, and where does it propose a change? Settle the three clashes in plan section 2, item 6: how menu paths are marked; number tiles and tick boxes; 12 words or 20.

Out of scope:

1. Editing `WRITING_RULES.md`, `USER_GUIDE_FORMAT.md`, the direction note or any guide. A change to an approved rule is a proposal in the new files.
2. Building the checking script. Write the specification only.
3. Visual design: colours, fonts and layout. Workstream F owns those.
4. Rewriting any existing guide to the new standard.

Traps:

1. Check whether the Plain Language Act 2022 is still in force before quoting it. Quote legislation.govt.nz for its status on the day you read it.
2. `WRITING_RULES.md` was approved by Brad on 17 November 2026. Start from it. Do not quietly replace it.
3. Brad ruled out boxed numbers on 17 November 2026. Plain "1." numbers only.
4. The deep research report is not a source. It can be wrong. Open each source it cites before you rely on it.

## 3. Read first

1. `13_Research_Programme/STATUS.md`, row S12. If its State is not Ready, or a need is not met, stop and tell Brad which one. If it is clear to run, set the State to Running. `HANDOFF_PROTOCOL.md` section 8 says how a need is met.
2. `13_Research_Programme/HANDOFF_PROTOCOL.md`, sections 3, 6, 7, 8 and 11.
3. The S11 report in `13_Research_Programme/Knowledge/_Inbox/`. Its name starts `S11-report`.
4. `00_Governance/Sessions/Prompts/2026-11-18-FABLE_RESEARCH_PROGRAMME_PLANNER.md`, section 2, part D only, and section 6.
5. `00_Governance/WRITING_RULES.md`, all of it.
6. `00_Governance/USER_GUIDE_FORMAT.md`, all of it.
7. `11_Training_and_Adoption/Field_Guide/DIRECTION_NOTE.md`, all of it.
8. `/Users/admin/Developer/____Clarity Engine Business Setup/01_Brand_System/Current/GUIDE_AND_DOCUMENT_STYLE.md` in the main folder: only the parts about steps, numbers and tick boxes.
9. `11_Training_and_Adoption/Field_Guide/field_guide_source.html`: the first two steps only, to see CE's benchmark. Do not read the whole file.
10. `13_Research_Programme/PROGRAMME_PLAN.md`, section 2, item 6.
11. `13_Research_Programme/Format_Reference_Pack/05_do-and-dont-example.md` and `13_Research_Programme/Format_Reference_Pack/01_topic-file-example.md`

Read only what is listed. If a listed file is missing, stop and tell Brad. Do not search the main folder for another copy.

## 4. Sources

1. The sources the S11 report cites, each opened again by you in this session.
2. CE's own rule files, cited by file name and rule number.
3. Brad's decisions, cited with their date.
4. Use the official pages first. Open each page yourself in this session. A search result's summary of a page is not the page.
5. After the official pages: named experts and reputable publications, each with an author and a date. These are labelled Reported, never Documented.
6. Avoid content farms, undated listicles and AI-written summaries. A page with no author and no date is not a source.
7. Labels: Verified live, Documented, Reported, Unconfirmed. Their meanings are in `13_Research_Programme/HANDOFF_PROTOCOL.md` section 6. Desk research can give Documented, Reported or Unconfirmed only.

## 5. Outputs

1. `13_Research_Programme/Knowledge/General_Information/d01-instructional-writing-standard.md`: the standard. Report layout.
2. `13_Research_Programme/Knowledge/General_Information/d02-do-and-dont-pairs.md`: one pair for every rule, in the layout of the pack's fifth example.
3. `13_Research_Programme/Knowledge/General_Information/d03-mechanical-check-specification.md`: the checks a script can run.
4. `13_Research_Programme/Knowledge/General_Information/d04-self-check-block.md`: the block every writing prompt pastes in. 40 lines at most.
5. `13_Research_Programme/Knowledge/General_Information/INDEX.md`: create it if it is missing, and add four rows.
6. `13_Research_Programme/Handoff/Results/R-S12.md`

Create a folder if it is missing. Write no other file.

Rules for the four files:

1. Give every rule an ID, `W01`, `W02` and so on. The pairs, the checks and the self-check block all refer to rules by ID.
2. After each rule, state its basis: a source number, or a CE rule by file and number, or a decision of Brad's with its date. A rule with no evidence behind it is marked "CE house rule".
3. Start `d01` with `## Decisions for Brad`, in plain words: each proposed change to an approved rule, and each of the three clashes, with one recommended answer, its reason and its downside.
4. In `d03`, give each check: an ID, the rule it enforces, what it reads (the Markdown source, the HTML, or both), how it detects the fault, the limit, whether it fails or warns, its known false alarms, and three test cases (a pass, a fail and an edge).
5. `d03` must cover at least: paragraph length inside a step; more than one verb in an action line; a line that does not start with an action or a place; banned marketing and filler words; a step with no "You should see" line; sentence length; and every limit in `WRITING_RULES.md` section 3.

## 6. Do and do not

Do:

1. Open every source the S11 report cites before you use it. Copy the quote from the page yourself. Drop a rule's evidence if its source cannot be opened, and say so.
2. Keep CE's known rules unless the evidence is against one: numbered action lines, one action in each line, a "You should see" check after each step, one Done tick for each step, no explaining paragraphs, plain "1." numbers, NZ English.
3. Write the standard itself to the standard. Short rules, one rule on each line, no paragraph that explains.
4. Search this folder for tests that already enforce writing rules, starting in `11_Training_and_Adoption/`. If you find any, name them in `d03` so Phase 2 extends them and does not start again.
5. Make every "don't" sound like a real model wrote it. Do not write a cartoon.
6. Set the "Used by" line in each header block to "none yet".
7. Write in NZ English. No em dashes, no emojis, and plain "1." numbers.
8. Put every date as `2026-11-20`, and every price with its currency, its billing period and whether GST is included.
9. Say what you did not check and what could go wrong. Put it in the "Not checked" part of each file and of the result file.

Do not:

1. Invent a URL. Every URL is copied from the address bar of a page you opened.
2. Quote from memory. Every quote is copied from the page while it is open.
3. Fill a gap with a guess. Write "not found", label the claim Unconfirmed, and say what would settle it.
4. Show a third-party price as official. A price is Documented only from the provider's own page.
5. Raise a label. Nothing becomes Verified live without a screenshot from a live test.
6. Edit any file this prompt does not list as an output. The `STATUS.md` cells named in part 8 are the one exception.
7. Change an existing project file. Outside `13_Research_Programme/` nothing changes at all.

## 7. Self-check

1. Run `python3 13_Research_Programme/Tools/check_topic.py --report 13_Research_Programme/Knowledge/General_Information/d01-instructional-writing-standard.md 13_Research_Programme/Knowledge/General_Information/d02-do-and-dont-pairs.md 13_Research_Programme/Knowledge/General_Information/d03-mechanical-check-specification.md 13_Research_Programme/Knowledge/General_Information/d04-self-check-block.md` and paste the output into the result file.
2. Run `python3 13_Research_Programme/Tools/check_quotes.py 13_Research_Programme/Knowledge/General_Information/d01-instructional-writing-standard.md 13_Research_Programme/Knowledge/General_Information/d02-do-and-dont-pairs.md 13_Research_Programme/Knowledge/General_Information/d03-mechanical-check-specification.md 13_Research_Programme/Knowledge/General_Information/d04-self-check-block.md --hand-checks 13_Research_Programme/Handoff/Results/R-S12.md` and paste the output into the result file.
3. For each quote the script marks UNREACHABLE or NOT FOUND, open the page with your own web tool. If the words are there, paste the sentence around them into part 6 of the result file and run the script again. If they are not there, correct the claim or relabel it Unconfirmed.
4. Both scripts must exit clean before you hand off. If one cannot, say why in the result file and set your row to Stopped.
5. Show that every rule ID in `d01` has a pair in `d02` and is named in `d04`. Paste the list of rule IDs with a yes or no beside each.
6. Show which rules have a check in `d03`, and say why each of the others cannot be checked by script.
7. Run the `d04` self-check block on `d01` itself and paste what it reports.
8. Count the rules that rest on a source, on a CE rule, on a decision of Brad's, and on nothing ("CE house rule").
9. Give the claim and label counts for each file.
10. List every Unconfirmed item with what would settle it.
11. Re-read each output against `13_Research_Programme/Format_Reference_Pack/` and fix what does not match.
12. Report what you checked, with the output. Do not report only that you checked.

## 8. Hand-off

1. Write `13_Research_Programme/Handoff/Results/R-S12.md` in the layout in `HANDOFF_PROTOCOL.md` section 3.
2. In `STATUS.md`, edit row S12 only: the State (Done, or Stopped), the result file name and today's date.
3. In `STATUS.md`, also set row S11 to Done with today's date. A deep research task cannot do this itself (`HANDOFF_PROTOCOL.md` section 8, exception 3).
4. Run `git add` on each of your files by name. Commit with one sentence that says why, ending with the date. Run `git push`. Never use `git add -A` or `git add .`.
5. Run `git status --short` after the push and paste what it prints into your reply to Brad.
6. What the next session needs from this one: S13 reviews all four files and tries the checks on two existing guides. It needs the rule IDs to be stable.
7. Tell Brad, in plain words and in under 150 words: what the standard decides on the three clashes, how many rules it has, and what was not checked. Gate D comes after the review, not now.

## 9. Size

1. Four files. This is a large session. Write them in this order: `d01`, `d03`, `d02`, `d04`.
2. If the stop rule hits, a finished `d01` on its own is still useful. Say which files are not written.
3. Stop at 60 percent of the context or 90 minutes, whichever comes first. Then write the result file with what is unfinished, and set your row to Stopped. `HANDOFF_PROTOCOL.md` section 8 says how the next session carries on.

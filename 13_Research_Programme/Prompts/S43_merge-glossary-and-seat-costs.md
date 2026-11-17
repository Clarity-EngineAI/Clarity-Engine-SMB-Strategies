# S43: Merge jobs: the combined glossary and the cost-per-seat table

**Open this folder first:** `/Users/admin/Developer/____Clarity Engine Business Setup/.claude/worktrees/chatgpt-business` (branch `claude/form-platforms-chatgpt-20261030`). Do not search the main folder first.

In plain words: join the four provider word lists into one, and build one table of what a seat costs at each provider. Nothing new is researched.

Paste into Codex. Model: GPT-6-Luna, effort medium.
Row in `13_Research_Programme/STATUS.md`: S43. Needs: S30 PASS, S31 PASS, and S32 PASS and S33 PASS unless the decision log pauses Microsoft and Google.

---

## 1. Model, effort and tool

1. Tool: Codex, which is the ChatGPT desktop app with Codex selected, running Local on this folder. Never Worktree, because a Worktree chat starts on no branch.
2. Model and effort: GPT-6-Luna, medium. If GPT-6-Luna is not in the picker, use GPT-6.2-Sol, medium, which is the plan's model for scripts and merge jobs.
3. Why this is the cheapest that works: A merge job adds no new facts. It copies lines that other sessions have already checked, so the smallest model does it.
4. If the picker words the effort differently, pick the nearest one and say which in the result file.
5. No helper agents and no subagents. Brad has not approved them for this session.

## 2. Question set and what is out

This session answers:

1. Merge the four provider glossaries into one combined glossary: one entry for each idea, showing each provider's own name for it.
2. Does the combined glossary define every term on Brad's list: tokens, context window, memory, project, agent, autonomous agent versus standard agent, connector, MCP, skill, hallucination, prompt injection? List any that no topic file defines.
3. Build the cost-per-seat table from the four `a01-plans-and-prices.md` files.
4. Write the General Information project instructions, and check the General Information index lists every file.

Out of scope:

1. Any research. Open no web page in this session.
2. Any new fact. Every line you write comes from a topic file that has passed review.
3. Converting a price to another currency, or adding up prices in different currencies.
4. Defining a term yourself. A term with no source goes in the open items.

Traps:

1. The same word can mean different things at different providers. "Project" is the main one. Keep each provider's meaning under its own name.
2. If Microsoft and Google are paused, merge the providers that have passed review, and list the paused ones under "Not checked". The session is run again when they pass.

## 3. Read first

1. `13_Research_Programme/STATUS.md`, row S43. If its State is not Ready, or a need is not met, stop and tell Brad which one. If it is clear to run, set the State to Running. `HANDOFF_PROTOCOL.md` section 8 says how a need is met.
2. `13_Research_Programme/HANDOFF_PROTOCOL.md`, sections 3, 6, 7, 8 and 11.
3. `13_Research_Programme/Knowledge/Anthropic/GLOSSARY.md`, `13_Research_Programme/Knowledge/OpenAI/GLOSSARY.md`, `13_Research_Programme/Knowledge/Microsoft/GLOSSARY.md` and `13_Research_Programme/Knowledge/Google/GLOSSARY.md`
4. The four `a01-plans-and-prices.md` files in the same folders: the Claims part of each.
5. `13_Research_Programme/Knowledge/General_Information/INDEX.md`, as it stands now.
6. `13_Research_Programme/DECISION_LOG.md`, to see whether a provider is paused.
7. `13_Research_Programme/Format_Reference_Pack/04_glossary-entry-and-prompt-card-example.md`
8. `13_Research_Programme/PROGRAMME_PLAN.md`, section 9.

Read only what is listed. If a listed file is missing, stop and tell Brad. Do not search the main folder for another copy.

## 4. Sources

1. Only the provider glossaries and the `a01` topic files. Cite each as the file and the claim number, with that claim's label.

## 5. Outputs

1. `13_Research_Programme/Knowledge/General_Information/GLOSSARY.md`: the combined glossary, in the layout of the pack's fourth example, with one "What the provider calls it" line for each of the four providers.
2. `13_Research_Programme/Knowledge/General_Information/e-cost-per-seat.md`: in the report layout. One table with these columns: Provider, Plan, Price as published, Currency, For each, Billing, Smallest number of seats, GST or tax, Source (topic file and claim), Date read. Its Research credits table has no rows.
3. `13_Research_Programme/Knowledge/General_Information/PROJECT_INSTRUCTIONS.md`: the five rules from plan section 9, each on its own line, plus this one: for any writing job, load the writing standard `d01` first. Then list the files in the folder.
4. `13_Research_Programme/Knowledge/General_Information/INDEX.md`: add rows for the new files, and add any file in the folder that has no row.
5. `13_Research_Programme/Handoff/Results/R-S43.md`

Create a folder if it is missing. Write no other file.

## 6. Do and do not

Do:

1. Copy each meaning and each price exactly as its topic file has it. Carry its label across unchanged.
2. Where two providers define the same idea differently, show each one under its own name.
3. Sort the combined glossary by the plain term, A to Z.
4. Put a term from Brad's list that no file defines into the open items, with the words "no source yet".
5. In the cost table, write "not published" where a topic file says so. Leave no cell empty.
6. Write in NZ English. No em dashes, no emojis, and plain "1." numbers.
7. Put every date as `2026-11-20`, and every price with its currency, its billing period and whether GST is included.
8. Say what you did not check and what could go wrong. Put it in the "Not checked" part of each file and of the result file.

Do not:

1. Invent a URL. Every URL is copied from the address bar of a page you opened.
2. Quote from memory. Every quote is copied from the page while it is open.
3. Fill a gap with a guess. Write "not found", label the claim Unconfirmed, and say what would settle it.
4. Show a third-party price as official. A price is Documented only from the provider's own page.
5. Raise a label. Nothing becomes Verified live without a screenshot from a live test.
6. Edit any file this prompt does not list as an output. The `STATUS.md` cells named in part 8 are the one exception.
7. Change an existing project file. Outside `13_Research_Programme/` nothing changes at all.

## 7. Self-check

1. Run `python3 13_Research_Programme/Tools/check_topic.py --report 13_Research_Programme/Knowledge/General_Information/e-cost-per-seat.md` and paste the output into the result file.
2. Run `python3 13_Research_Programme/Tools/check_quotes.py 13_Research_Programme/Knowledge/General_Information/e-cost-per-seat.md --hand-checks 13_Research_Programme/Handoff/Results/R-S43.md` and paste the output into the result file.
3. For each quote the script marks UNREACHABLE or NOT FOUND, open the page with your own web tool. If the words are there, paste the sentence around them into part 6 of the result file and run the script again. If they are not there, correct the claim or relabel it Unconfirmed.
4. Both scripts must exit clean before you hand off. If one cannot, say why in the result file and set your row to Stopped.
5. Paste each row of the cost table beside the `a01` claim it came from. The numbers and currencies must match.
6. Count the glossary entries. List Brad's eleven terms, each marked "defined" or "no source yet".
7. Count the files in the folder with `ls 13_Research_Programme/Knowledge/General_Information | wc -l`, and paste the number. It must be 40 or fewer.
8. Run `git status --short` and confirm you opened no web page and changed no topic file.
9. Give the claim and label counts for each file.
10. List every Unconfirmed item with what would settle it.
11. Re-read each output against `13_Research_Programme/Format_Reference_Pack/` and fix what does not match.
12. Report what you checked, with the output. Do not report only that you checked.

## 8. Hand-off

1. Write `13_Research_Programme/Handoff/Results/R-S43.md` in the layout in `HANDOFF_PROTOCOL.md` section 3.
2. In `STATUS.md`, edit row S43 only: the State (Done, or Stopped), the result file name and today's date.
3. Run `git add` on each of your files by name. Commit with one sentence that says why, ending with the date. Run `git push`. Never use `git add -A` or `git add .`.
4. Run `git status --short` after the push and paste what it prints into your reply to Brad.
5. What the next session needs from this one: S44 checks that every glossary entry and every cost row traces back to a topic claim.
6. Tell Brad, in plain words and in under 150 words: what was written, what was not checked, and which row in `STATUS.md` runs next.

## 9. Size

1. One glossary, one table and two small files. This fits one session.
2. Stop at 60 percent of the context or 90 minutes, whichever comes first. Then write the result file with what is unfinished, and set your row to Stopped. `HANDOFF_PROTOCOL.md` section 8 says how the next session carries on.

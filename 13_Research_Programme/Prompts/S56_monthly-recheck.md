# S56: Monthly re-check

**Open this folder first:** `/Users/admin/Developer/____Clarity Engine Business Setup/.claude/worktrees/chatgpt-business` (branch `claude/form-platforms-chatgpt-20261030`). Do not search the main folder first.

In plain words: once a month, check that every quoted sentence in the knowledge base is still on its web page, and list the topics that have gone out of date.

Paste into Codex. Model: GPT-6.2-Sol, effort medium.
Row in `13_Research_Programme/STATUS.md`: S56. Needs: S55 (run again each month).

---

## 1. Model, effort and tool

1. Tool: Codex, which is the ChatGPT desktop app with Codex selected, running Local on this folder. Never Worktree, because a Worktree chat starts on no branch.
2. Model and effort: GPT-6.2-Sol, medium. If GPT-6.2-Sol is not in the picker, use GPT-6.1-Sol, medium.
3. Why this is the cheapest that works: This is small, testable work. The everyday model at medium effort is enough.
4. If the picker words the effort differently, pick the nearest one and say which in the result file.
5. No helper agents and no subagents. Brad has not approved them for this session.

## 2. Question set and what is out

This session answers:

1. Which topics are due? A topic is due when its "Re-check by" date has passed, or falls in the next seven days.
2. For every topic, due or not: does the quote script still find each quote on its page? A quote that is gone makes the topic stale.
3. For each stale or due topic: what does the page say now, and is the claim still true, changed or gone?
4. Which built files depend on each stale topic? Use the "Used by" record, kept the way the Phase 2 plan decided.

Out of scope:

1. Editing any topic. A topic is never edited in place.
2. Writing the new version of a topic, or changing a guide. Opus owns the update, and Brad approves it.
3. Research on anything a topic does not already cover.

Traps:

1. A page can move while its words stay the same. If the script cannot reach a page, open it yourself before you call the topic stale.
2. A provider can reword a sentence without changing the fact. Say "reworded, fact unchanged" when that is the case, and give the new words.

## 3. Read first

1. `13_Research_Programme/STATUS.md`, row S56. If its State is not Ready, or a need is not met, stop and tell Brad which one. If it is clear to run, set the State to Running. `HANDOFF_PROTOCOL.md` section 8 says how a need is met.
2. `13_Research_Programme/HANDOFF_PROTOCOL.md`, sections 3, 6, 7, 8 and 11.
3. `13_Research_Programme/PHASE2_PLAN.md`, the part about the "Used by" record.
4. Every `INDEX.md` under `13_Research_Programme/Knowledge/`, for the re-check dates.
5. The last monthly result in `13_Research_Programme/Handoff/Results/`, if there is one. Its name starts `R-S56-`.

Read only what is listed. If a listed file is missing, stop and tell Brad. Do not search the main folder for another copy.

## 4. Sources

1. Only the pages the topics already cite. Open a page with your own web tool when the script cannot reach it, or when a quote is gone.

## 5. Outputs

1. `13_Research_Programme/Handoff/Results/R-S56-<year>-<month>.md`, for example `R-S56-2027-01.md`. It follows the result layout, and its open items hold the stale list.

Create a folder if it is missing. Write no other file.

The stale list is one table: the topic file, the claim number, the source number, what is gone or changed, what the page says now (quoted), the built files that depend on it, and the suggested action.

Under the table, give three counts: topics checked, topics due, topics stale.

## 6. Do and do not

Do:

1. Run the quote script over the whole knowledge base first. Work from its output.
2. Check the topics that are due first, then the rest.
3. For each quote that is gone, open the page and copy what it says now.
4. Keep to the re-check rhythm in plan section 11: plans, prices, limits and features each month; privacy terms and New Zealand guidance each quarter; teaching research each year.
5. Sort the stale list so the topics with the most built files depending on them come first.
6. Write in NZ English. No em dashes, no emojis, and plain "1." numbers.
7. Put every date as `2026-11-20`, and every price with its currency, its billing period and whether GST is included.
8. Say what you did not check and what could go wrong. Put it in the "Not checked" part of each file and of the result file.

Do not:

1. Edit a topic, an index or a built file.
2. Call a topic stale because a page was slow or blocked. Open it yourself first.
3. Invent a URL, or quote from memory.
4. Edit any file this prompt does not list as an output. The `STATUS.md` cells named in part 8 are the one exception.
5. Change an existing project file. Outside `13_Research_Programme/` nothing changes at all.

## 7. Self-check

1. Paste the output of `python3 13_Research_Programme/Tools/check_quotes.py 13_Research_Programme/Knowledge --hand-checks <this month's result file>`.
2. Paste the three counts: topics checked, topics due, topics stale.
3. For each stale topic, paste the old quote beside what the page says now.
4. Say which hosts the script could not reach, and how many quotes you opened by hand.
5. Report what you checked, with the output. Do not report only that you checked.

## 8. Hand-off

1. Write this month's result file in `13_Research_Programme/Handoff/Results/`, in the layout in `HANDOFF_PROTOCOL.md` section 3.
2. In `STATUS.md`, edit row S56 only. Leave its State as Ready, because it runs again next month. Put this month's result file name and today's date in its cells.
3. Run `git add` on your result file and `STATUS.md` by name. Commit with one sentence that says why, ending with the date. Run `git push`. Never use `git add -A` or `git add .`.
4. Run `git status --short` after the push and paste what it prints into your reply to Brad.
5. What the next session needs from this one: the stale list. Opus writes the new dated version of each stale topic and updates the built files that depend on it.
6. Tell Brad, in plain words and in under 150 words: how many topics are stale, which guides they touch, and what should be updated first.

## 9. Size

1. The script does most of the work. This fits one session.
2. If many pages need opening by hand, do the due topics first and list the rest as not checked this month.
3. Stop at 60 percent of the context or 90 minutes, whichever comes first. Then write the result file with what is unfinished, and set your row to Stopped. `HANDOFF_PROTOCOL.md` section 8 says how the next session carries on.

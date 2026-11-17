# S44: Review the General Information files

**Open this folder first:** `/Users/admin/Developer/____Clarity Engine Business Setup/.claude/worktrees/chatgpt-business` (branch `claude/form-platforms-chatgpt-20261030`). Do not search the main folder first.

In plain words: check the general research files. Are the quotes and prices real, and was anything filed from a deep research report without its source being opened?

Paste into Claude. Model: Sonnet 5.5, effort high.
Row in `13_Research_Programme/STATUS.md`: S44. Needs: S38, S39, S40, S42, S43.

---

## 1. Model, effort and tool

1. Tool: Claude Code, opened on this folder.
2. Model and effort: Sonnet 5.5, high.
3. Why this is the cheapest that works: This is sampling, comparing and turning findings into scripts. It is not design work, so Sonnet does it for less than Opus.
4. No helper agents and no subagents. Brad has not approved them for this session.

## 2. Question set and what is out

This session answers:

1. For each file: is every sampled quote on its page, and does it support its claim? Check every price, not a sample.
2. For S38 and S39: was any claim filed from the deep research report without its source being opened? Signs: a quote that is not on the page, a URL that is only a home page, or the report named as a source.
3. Are New Zealand and Australian figures kept apart? Does every figure carry its currency and whether GST is included? Is every assumption labelled?
4. For S43: does every glossary entry and every cost row trace to a topic claim, with the same words, number and label?
5. Did each session answer the questions in part 2 of its own prompt?
6. Do these files clash with each other or with the provider topics?
7. Is the General Information folder at 40 files or fewer, and does its index list every file?

Out of scope:

1. Fixing the files. Write findings.
2. The NZ law files `b09` and `b10`. S45 reviews those.
3. The standard files `d01` to `d04`. S13 reviewed those.
4. New research.

## 3. Read first

1. `13_Research_Programme/STATUS.md`, row S44. If its State is not Ready, or a need is not met, stop and tell Brad which one. If it is clear to run, set the State to Running. `HANDOFF_PROTOCOL.md` section 8 says how a need is met.
2. `13_Research_Programme/HANDOFF_PROTOCOL.md`, sections 4, 5, 6, 7, 8 and 11.
3. Part 2 of each prompt: the `13_Research_Programme/Prompts/` files that start S38, S39, S40, S42 and S43.
4. The five result files: `R-S38.md`, `R-S39.md`, `R-S40.md`, `R-S42.md` and `R-S43.md` in `13_Research_Programme/Handoff/Results/`.
5. In `13_Research_Programme/Knowledge/General_Information/`: `b02` to `b08`, `c01` to `c04`, `e01` to `e04`, `e-adoption.md`, `e-cost-per-seat.md`, `GLOSSARY.md`, `INDEX.md` and `PROJECT_INSTRUCTIONS.md`.
6. The four reports in `13_Research_Programme/Knowledge/_Inbox/`, only to compare a doubtful claim with what the report said.

Read only what is listed. If a listed file is missing, stop and tell Brad. Do not search the main folder for another copy.

## 4. Sources

1. Only the pages the files cite. Open each sampled page with your own web tool, in this session.
2. Open every quote the author marked as checked by hand, and every price.

## 5. Outputs

1. `13_Research_Programme/Handoff/Reviews/V-S44.md`, with one verdict for each of S38, S39, S40, S42 and S43.

Create a folder if it is missing. Write no other file.

## 6. Do and do not

Do:

1. Run both checkers again on the files and paste the output.
2. Pick each file's sample with `--list-sample 20 --seed 44` and paste what it prints.
3. For each sampled quote and every price, open the page and compare the words.
4. For the glossary and the cost table, open the topic claim each line names and compare the two.
5. Write each finding with its session, its file, its line, the problem and a suggested fix.
6. Write in NZ English. No em dashes, no emojis, and plain "1." numbers.
7. Put every date as `2026-11-20`, and every price with its currency, its billing period and whether GST is included.
8. Say what you did not check and what could go wrong. Put it in the "Not checked" part of each file and of the result file.

Do not:

1. Edit any file you review.
2. Give PASS to a session with a price that is not on its page, or a claim filed from the report alone.
3. Invent a URL, or quote from memory.
4. Edit any file this prompt does not list as an output. The `STATUS.md` cells named in part 8 are the one exception.
5. Change an existing project file. Outside `13_Research_Programme/` nothing changes at all.

## 7. Self-check

1. Paste the output of `python3 13_Research_Programme/Tools/check_topic.py 13_Research_Programme/Knowledge/General_Information/b04-proven-workflows.md 13_Research_Programme/Knowledge/General_Information/b05-common-themes.md 13_Research_Programme/Knowledge/General_Information/b06-where-the-tools-are-heading.md 13_Research_Programme/Knowledge/General_Information/b07-teaching-adults-ai.md 13_Research_Programme/Knowledge/General_Information/b08-delivery-media.md 13_Research_Programme/Knowledge/General_Information/c01-nz-market-rates-and-pricing.md 13_Research_Programme/Knowledge/General_Information/c02-income-that-scales.md 13_Research_Programme/Knowledge/General_Information/e01-people-and-accounts.md 13_Research_Programme/Knowledge/General_Information/e02-data-safety.md 13_Research_Programme/Knowledge/General_Information/e03-access-and-maori-data.md 13_Research_Programme/Knowledge/General_Information/e04-insurance-and-terms.md 13_Research_Programme/Knowledge/General_Information/b02-prompting-best-practice.md 13_Research_Programme/Knowledge/General_Information/b03-prompt-sources.md 13_Research_Programme/Knowledge/General_Information/c03-billing-and-automation.md 13_Research_Programme/Knowledge/General_Information/c04-client-management-tools.md 13_Research_Programme/Knowledge/General_Information/e-adoption.md`.
2. Paste the output of `python3 13_Research_Programme/Tools/check_topic.py --report 13_Research_Programme/Knowledge/General_Information/e-cost-per-seat.md`.
3. Paste the output of `python3 13_Research_Programme/Tools/check_quotes.py 13_Research_Programme/Knowledge/General_Information --hand-checks 13_Research_Programme/Handoff/Reviews/V-S44.md`.
4. Paste each sample list, and a table of every sampled quote and every price with its result.
5. Paste the file count from `ls 13_Research_Programme/Knowledge/General_Information | wc -l`.
6. Count: quotes sampled, prices checked, findings by level.
7. Report what you checked, with the output. Do not report only that you checked.

## 8. Hand-off

1. Write `13_Research_Programme/Handoff/Reviews/V-S44.md` in the layout in `HANDOFF_PROTOCOL.md` section 4. A review session writes no result file.
2. In `STATUS.md`, set row S44 to Done with the review file name and today's date. In the Review cell of each row you reviewed (S38, S39, S40, S42 and S43), write the verdict and `V-S44`. Where the verdict is FIX or FAIL, set that row's State to Fix. Edit no other cell.
3. Run `git add` on each of your files by name. Commit with one sentence that says why, ending with the date. Run `git push`. Never use `git add -A` or `git add .`.
4. Run `git status --short` after the push and paste what it prints into your reply to Brad.
5. What the next session needs from this one: S55 audits the whole knowledge base, so every session here needs a PASS or a logged decision first.
6. Tell Brad, in plain words and in under 150 words: the five verdicts first, then the worst finding, then what was not checked.

## 9. Size

1. About eighteen files. This is the largest review. Work in this order: prices first (`c01`, `c02`, `c04`, `e-cost-per-seat`), then `e01` to `e04` and `e-adoption`, then `b02` to `b08` and `c03`, then the glossary.
2. If the stop rule hits, give verdicts for the sessions whose files you finished and list the rest. Your row is then Stopped, and the same prompt is pasted again to carry on.
3. Stop at 60 percent of the context or 90 minutes, whichever comes first. Then write the result file with what is unfinished, and set your row to Stopped. `HANDOFF_PROTOCOL.md` section 8 says how the next session carries on.

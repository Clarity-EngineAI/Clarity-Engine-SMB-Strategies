# S30: Review the Anthropic track

**Open this folder first:** `/Users/admin/Developer/____Clarity Engine Business Setup/.claude/worktrees/chatgpt-business` (branch `claude/form-platforms-chatgpt-20261030`). Do not search the main folder first.

In plain words: check the eleven Anthropic research files. Are the quotes real, do the files agree, and can each open question be tested?

Paste into Claude. Model: Sonnet 5.5, effort high.
Row in `13_Research_Programme/STATUS.md`: S30. Needs: S14, S15, S16, S17.

---

## 1. Model, effort and tool

1. Tool: Claude Code, opened on this folder.
2. Model and effort: Sonnet 5.5, high.
3. Why this is the cheapest that works: This is sampling, comparing and turning findings into scripts. It is not design work, so Sonnet does it for less than Opus.
4. No helper agents and no subagents. Brad has not approved them for this session.

## 2. Question set and what is out

This session answers:

1. For each of the eleven topic files: is every sampled quote on its page, and does it support its claim?
2. Did each session answer the questions in part 2 of its own prompt?
3. Do the topic files clash with each other, with the `a04` topic, with the live test summary, or with the verdict?
4. Did any file fall into one of this provider's traps?
5. Is each "Needs live test" line something a person could do and see? Session S46 builds tests from them.
6. Is every price from the provider's own page, with its currency, its period and whether GST is included?
7. Are `INDEX.md`, `GLOSSARY.md` and `PROJECT_INSTRUCTIONS.md` complete and right? Every file listed; every term defined once, in one plain sentence, never with itself; 40 files or fewer.

Out of scope:

1. Fixing the files. Write findings. The FIX prompt does repairs.
2. New research. If a file missed something, say what, and do not go and find it.
3. Any live testing.

Traps:

1. "Project" means three things at Anthropic: chat Projects in claude.ai, Cowork projects that attach local folders, and Claude Code Projects with a Library. Say which one every time.
2. Claude's computer use is not on Team or Enterprise plans (plan section 1, fact 15). Do not write a team workflow that needs it.

## 3. Read first

1. `13_Research_Programme/STATUS.md`, row S30. If its State is not Ready, or a need is not met, stop and tell Brad which one. If it is clear to run, set the State to Running. `HANDOFF_PROTOCOL.md` section 8 says how a need is met.
2. `13_Research_Programme/HANDOFF_PROTOCOL.md`, sections 4, 5, 6, 7, 8 and 11.
3. The four prompts, part 2 of each: `13_Research_Programme/Prompts/` files that start S14, S15, S16 and S17.
4. The four result files: `13_Research_Programme/Handoff/Results/R-S14.md` to `R-S17.md`.
5. Every file in `13_Research_Programme/Knowledge/Anthropic/`.
6. `13_Research_Programme/Knowledge/General_Information/x01-storage-pattern-verdict.md`: the part for Anthropic.
7. `13_Research_Programme/PROGRAMME_PLAN.md`, section 1.

Read only what is listed. If a listed file is missing, stop and tell Brad. Do not search the main folder for another copy.

## 4. Sources

1. Only the pages the topic files cite. Open each sampled page with your own web tool, in this session.
2. Do not use the author's hand checks as proof. Open every one of those pages yourself.

## 5. Outputs

1. `13_Research_Programme/Handoff/Reviews/V-S30.md`, with one verdict for each of S14, S15, S16 and S17.

Create a folder if it is missing. Write no other file.

## 6. Do and do not

Do:

1. Run both checkers again on the whole folder and paste the output.
2. Pick each file's sample with `python3 13_Research_Programme/Tools/check_quotes.py <file> --list-sample 20 --seed 14` and paste what it prints. The sample is every quote when a file has 20 or fewer, otherwise 20 plus every price.
3. For each sampled quote, open the page and compare the words. Record: found as quoted, found with different words, or not found.
4. Read each claim against its quote. A quote that is on the page but does not support the claim is a finding.
5. Check that no label is higher than its source allows.
6. Compare the files for clashes, two at a time where they touch the same subject: prices with limits, storage with privacy, agents with connectors.
7. Write each finding with its session, its file, its line, the problem and a suggested fix.
8. Write in NZ English. No em dashes, no emojis, and plain "1." numbers.
9. Put every date as `2026-11-20`, and every price with its currency, its billing period and whether GST is included.
10. Say what you did not check and what could go wrong. Put it in the "Not checked" part of each file and of the result file.

Do not:

1. Edit a topic file, the index, the glossary or the project instructions.
2. Give PASS to a session with a quote that is not on its page, or a label raised above its source.
3. Invent a URL, or quote from memory.
4. Edit any file this prompt does not list as an output. The `STATUS.md` cells named in part 8 are the one exception.
5. Change an existing project file. Outside `13_Research_Programme/` nothing changes at all.

## 7. Self-check

1. Paste the output of `python3 13_Research_Programme/Tools/check_topic.py 13_Research_Programme/Knowledge/Anthropic`.
2. Paste the output of `python3 13_Research_Programme/Tools/check_quotes.py 13_Research_Programme/Knowledge/Anthropic --hand-checks 13_Research_Programme/Handoff/Reviews/V-S30.md`.
3. Paste each sample list, and a table of every sampled quote with its result.
4. Paste the file count from `ls 13_Research_Programme/Knowledge/Anthropic | wc -l`.
5. Count: quotes sampled, quotes found as quoted, findings by level, clashes found.
6. List what you did not open and why.
7. Report what you checked, with the output. Do not report only that you checked.

## 8. Hand-off

1. Write `13_Research_Programme/Handoff/Reviews/V-S30.md` in the layout in `HANDOFF_PROTOCOL.md` section 4. A review session writes no result file.
2. In `STATUS.md`, set row S30 to Done with the review file name and today's date. In the Review cell of each row you reviewed (S14, S15, S16 and S17), write the verdict and `V-S30`. Where the verdict is FIX or FAIL, set that row's State to Fix. Edit no other cell.
3. Run `git add` on each of your files by name. Commit with one sentence that says why, ending with the date. Run `git push`. Never use `git add -A` or `git add .`.
4. Run `git status --short` after the push and paste what it prints into your reply to Brad.
5. What the next session needs from this one: S46 needs a PASS for all four sessions before it builds the test pack.
6. What the next session needs from this one: S43 merges this folder's glossary and its `a01` prices, so both must be right.
7. Tell Brad, in plain words and in under 150 words: the four verdicts first, then the worst finding, then what was not checked.

## 9. Size

1. Eleven topic files. Work one session at a time, in the order S14, S15, S16, S17.
2. If the stop rule hits, give verdicts for the sessions you finished and list the rest. Your row is then Stopped, and the same prompt is pasted again to carry on.
3. Stop at 60 percent of the context or 90 minutes, whichever comes first. Then write the result file with what is unfinished, and set your row to Stopped. `HANDOFF_PROTOCOL.md` section 8 says how the next session carries on.

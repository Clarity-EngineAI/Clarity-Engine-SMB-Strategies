# S45: Review the NZ law and privacy files

**Open this folder first:** `/Users/admin/Developer/____Clarity Engine Business Setup/.claude/worktrees/chatgpt-business` (branch `claude/form-platforms-chatgpt-20261030`). Do not search the main folder first.

In plain words: check the two New Zealand law files line by line against the Act itself, because a wrong reading here would put a client at risk.

Paste into Claude. Model: Opus 5.5, effort high.
Row in `13_Research_Programme/STATUS.md`: S45. Needs: S41.

---

## 1. Model, effort and tool

1. Tool: Claude Code, opened on this folder.
2. Model and effort: Opus 5.5, high.
3. Why this is the cheapest that works: This session makes a judgement that later work is built on. That is what the plan keeps Opus for.
4. No helper agents and no subagents. Brad has not approved them for this session.

## 2. Question set and what is out

This session answers:

1. Is every "Must (law)" claim backed by the Act's own words on legislation.govt.nz, in the version in force today? Open each section.
2. Is any guidance presented as law, or any legal duty presented as optional?
3. Are the titles, dates and versions of the Privacy Commissioner's guidance and the government framework current?
4. Does anything read as legal advice? Is every point a lawyer must check marked?
5. Are the parts on sending information overseas and on privacy breaches complete and correct against the Act?
6. Did the session miss an amendment, a code of practice or newer guidance? Look on legislation.govt.nz and the Privacy Commissioner's own site.
7. Is the comparison with CE's AI policy template fair and complete?

Out of scope:

1. Fixing the files. Write findings.
2. Giving legal advice yourself. Say where a lawyer must check.
3. The providers' own privacy terms, which are in the `a09` topics.

Traps:

1. Check whether the Plain Language Act 2022 is still in force before quoting it. Quote legislation.govt.nz for its status on the day you read it.
2. This file is about law. Check every quote, not a sample.
3. An announced change is not yet law. Check the date it takes effect.

## 3. Read first

1. `13_Research_Programme/STATUS.md`, row S45. If its State is not Ready, or a need is not met, stop and tell Brad which one. If it is clear to run, set the State to Running. `HANDOFF_PROTOCOL.md` section 8 says how a need is met.
2. `13_Research_Programme/HANDOFF_PROTOCOL.md`, sections 4, 5, 6, 7, 8 and 11.
3. `13_Research_Programme/Prompts/S41_nz-ai-policy-and-privacy.md`, part 2.
4. `13_Research_Programme/Handoff/Results/R-S41.md`
5. `13_Research_Programme/Knowledge/General_Information/b09-nz-ai-policy.md` and `13_Research_Programme/Knowledge/General_Information/b10-nz-privacy-and-security.md`
6. The files in `/Users/admin/Developer/____Clarity Engine Business Setup/09_Document_Templates/Review/CE-AIPOLICY-20261106-b1e4/` in the main folder. Read them. Do not change them.

Read only what is listed. If a listed file is missing, stop and tell Brad. Do not search the main folder for another copy.

## 4. Sources

1. New Zealand, official: the Office of the Privacy Commissioner's own site, legislation.govt.nz, digital.govt.nz.
2. Open every cited page yourself. For question 6 only, you may search those official sites for something the session missed.

## 5. Outputs

1. `13_Research_Programme/Handoff/Reviews/V-S45.md`, with one verdict for S41.

Create a folder if it is missing. Write no other file.

## 6. Do and do not

Do:

1. Run both checkers on the two files and paste the output.
2. Open every source in both Research credits tables. Compare each quote with the page, word for word.
3. For each "Must (law)" claim, read the whole section it quotes, not only the quoted words, and say whether the claim reads it fairly.
4. Record the "as at" date legislation.govt.nz shows for the Act.
5. Write each finding with its file, its line, the problem and a suggested fix.
6. List, under part 5 of the review, the points a lawyer should check before CE relies on these files.
7. Write in NZ English. No em dashes, no emojis, and plain "1." numbers.
8. Put every date as `2026-11-20`, and every price with its currency, its billing period and whether GST is included.
9. Say what you did not check and what could go wrong. Put it in the "Not checked" part of each file and of the result file.

Do not:

1. Edit either file, or CE's policy template.
2. Give PASS while any "Must (law)" claim lacks the Act's own words.
3. Rely on a law firm's summary to confirm a must.
4. Invent a URL, or quote from memory.
5. Edit any file this prompt does not list as an output. The `STATUS.md` cells named in part 8 are the one exception.
6. Change an existing project file. Outside `13_Research_Programme/` nothing changes at all.

## 7. Self-check

1. Paste the output of `python3 13_Research_Programme/Tools/check_topic.py 13_Research_Programme/Knowledge/General_Information/b09-nz-ai-policy.md 13_Research_Programme/Knowledge/General_Information/b10-nz-privacy-and-security.md`.
2. Paste the output of `python3 13_Research_Programme/Tools/check_quotes.py 13_Research_Programme/Knowledge/General_Information/b09-nz-ai-policy.md 13_Research_Programme/Knowledge/General_Information/b10-nz-privacy-and-security.md --hand-checks 13_Research_Programme/Handoff/Reviews/V-S45.md`.
3. Paste a table of every quote in both files with its result: found as quoted, found with different words, or not found.
4. Paste the list of "Must (law)" claims, each with the section you read and your reading of it.
5. Count the findings by level.
6. Report what you checked, with the output. Do not report only that you checked.

## 8. Hand-off

1. Write `13_Research_Programme/Handoff/Reviews/V-S45.md` in the layout in `HANDOFF_PROTOCOL.md` section 4. A review session writes no result file.
2. In `STATUS.md`, set row S45 to Done with the review file name and today's date. In the Review cell of each row you reviewed (S41), write the verdict and `V-S45`. Where the verdict is FIX or FAIL, set that row's State to Fix. Edit no other cell.
3. Run `git add` on each of your files by name. Commit with one sentence that says why, ending with the date. Run `git push`. Never use `git add -A` or `git add .`.
4. Run `git status --short` after the push and paste what it prints into your reply to Brad.
5. What the next session needs from this one: Phase 2 builds the AI policy template and the set-up checklist from these two files, so a PASS here is needed first.
6. Tell Brad, in plain words and in under 150 words: the verdict first, then any must-do that is wrong or missing, then the points a lawyer should check.

## 9. Size

1. Two files, every quote checked. This fits one session.
2. Stop at 60 percent of the context or 90 minutes, whichever comes first. Then write the result file with what is unfinished, and set your row to Stopped. `HANDOFF_PROTOCOL.md` section 8 says how the next session carries on.

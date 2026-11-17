# S02: Review the checkers and try to break them

**Open this folder first:** `/Users/admin/Developer/____Clarity Engine Business Setup/.claude/worktrees/chatgpt-business` (branch `claude/form-platforms-chatgpt-20261030`). Do not search the main folder first.

In plain words: test the two scripts hard. Find any bad file they let through, and find out whether they can read each provider's help pages from this Mac.

Paste into Claude. Model: Sonnet 5.5, effort medium.
Row in `13_Research_Programme/STATUS.md`: S02. Needs: S01.

---

## 1. Model, effort and tool

1. Tool: Claude Code, opened on this folder.
2. Model and effort: Sonnet 5.5, medium.
3. Why this is the cheapest that works: A review of two small scripts is running tests and trying edge cases. Sonnet at medium effort does that.
4. No helper agents and no subagents. Brad has not approved them for this session.

## 2. Question set and what is out

This session answers:

1. Do the two scripts do what `13_Research_Programme/Prompts/S01_build-the-checkers.md` part 2 specifies, rule by rule?
2. Can a bad topic file get past `check_topic.py`? Can a quote that is not on its page get past `check_quotes.py`?
3. Does either script fail a good file?
4. Can `check_quotes.py` read the four providers' help pages from this Mac? The plan could not check this (section 14, item 5).

Out of scope:

1. Rewriting the scripts. This session writes findings. The FIX prompt does repairs.
2. The guide checker, which belongs to Phase 2.

## 3. Read first

1. `13_Research_Programme/STATUS.md`, row S02. If its State is not Ready, or a need is not met, stop and tell Brad which one. If it is clear to run, set the State to Running. `HANDOFF_PROTOCOL.md` section 8 says how a need is met.
2. `13_Research_Programme/HANDOFF_PROTOCOL.md`, sections 4, 5, 7, 8 and 11.
3. `13_Research_Programme/Prompts/S01_build-the-checkers.md`, part 2. This is the specification you review against.
4. `13_Research_Programme/Handoff/Results/R-S01.md`
5. Every file in `13_Research_Programme/Tools/`
6. `13_Research_Programme/Format_Reference_Pack/01_topic-file-example.md`

Read only what is listed. If a listed file is missing, stop and tell Brad. Do not search the main folder for another copy.

## 4. Sources

1. No research sources. Question 4 uses four probe pages that CE's own files already name, with words those files quote.
2. Anthropic: `support.claude.com/en/articles/9266767-what-is-the-team-plan`, the words "Team plans require a minimum of two members." (plan section 1, fact 12).
3. OpenAI: `help.openai.com/en/articles/10169521-projects-in-chatgpt`, the words "only 10 files can be uploaded at the same time" (fact 9).
4. Microsoft: `microsoft.com/en-nz/microsoft-365/business/microsoft-365-plans-and-pricing`, the words "Price does not include tax." (fact 14).
5. Google: `support.google.com/gemini/answer/14620100`, the words "Make sure you're signed into your work or school account." (`11_Training_and_Adoption/Field_Guide/GEMINI_FACTS_AND_STEP_MAP.md`, Part 1, section 2).
6. Put those four rows in a topic file in a temporary folder outside the repo, add `https://` to each, and run `check_quotes.py` on it.
7. If a page no longer holds the words, open it with your own web tool and say what it says now. That is a finding about the fact, for Brad. It is not a fault in the script.

## 5. Outputs

1. `13_Research_Programme/Handoff/Reviews/V-S02.md`. Nothing else goes in the repo. Every test file you make stays in a temporary folder outside it.

Create a folder if it is missing. Write no other file.

## 6. Do and do not

Do:

1. Run the S01 tests first and paste the output.
2. Read both scripts against the specification, one rule at a time. Note any rule that is missing, weaker or stricter than specified.
3. Build at least these attack files and run each one: a label in the middle of a claim; two labels on one claim; claim numbers that restart under a sub-heading; a Documented claim that cites a source with no row; an Unconfirmed claim with no "Would settle it" line; "Labels used" that is off by one; a credits row with six cells; a quote of two words; a quote with three dots in it; a URL that starts `http://`; a Verified live label with no screenshot file; an empty Claims part; a file with Windows line endings; an em dash inside a quote (allowed) and one outside (not allowed).
4. For `check_quotes.py`, start a local test server and try: a quote that differs from the page by one word; words that appear only in a script block; a redirect; a hand check whose sentence lacks the words; a hand check filed under the wrong source number.
5. Give each case a row in a table: the case, what should happen, what did happen.
6. Say for each of the four hosts whether the script got FOUND, NOT FOUND or UNREACHABLE, and why.
7. Write in NZ English. No em dashes, no emojis, and plain "1." numbers.
8. Put every date as `2026-11-20`, and every price with its currency, its billing period and whether GST is included.
9. Say what you did not check and what could go wrong. Put it in the "Not checked" part of each file and of the result file.

Do not:

1. Fix the scripts yourself. Write the finding and a suggested fix.
2. Leave an attack file in the repo.
3. Give PASS while any bad file gets through. A bad file that passes is a "Must fix".
4. Edit any file this prompt does not list as an output.
5. Change an existing project file. Outside `13_Research_Programme/` nothing changes at all.

## 7. Self-check

1. Paste the output of `python3 -m unittest discover -s 13_Research_Programme/Tools/tests -v`.
2. Paste the case table, with one row for every attack listed in part 6.
3. Paste the four-host table for question 4, with the output of the run.
4. Count the findings by level: Must fix and Should fix.
5. Run `git status --short` and confirm the only new file is the review file.
6. Report what you checked, with the output. Do not report only that you checked.

## 8. Hand-off

1. Write `13_Research_Programme/Handoff/Reviews/V-S02.md` in the layout in `HANDOFF_PROTOCOL.md` section 4. A review session writes no result file.
2. In `STATUS.md`, set row S02 to Done with the review file name and today's date. In the Review cell of each row you reviewed (S01), write the verdict and `V-S02`. Where the verdict is FIX or FAIL, set that row's State to Fix. Edit no other cell.
3. Run `git add` on each of your files by name. Commit with one sentence that says why, ending with the date. Run `git push`. Never use `git add -A` or `git add .`.
4. Run `git status --short` after the push and paste what it prints into your reply to Brad.
5. What the next session needs from this one: a PASS for S01, or a list of findings for the FIX prompt. Later sessions also need the four-host table: when the script cannot read a host, every quote from that host is checked by hand.
6. Tell Brad, in plain words and in under 150 words: the verdict first, then how many findings, then which of the four providers' pages the script can and cannot read.

## 9. Size

1. Two scripts and about twenty attack cases. This fits one session.
2. Stop at 60 percent of the context or 90 minutes, whichever comes first. Then write the result file with what is unfinished, and set your row to Stopped. `HANDOFF_PROTOCOL.md` section 8 says how the next session carries on.

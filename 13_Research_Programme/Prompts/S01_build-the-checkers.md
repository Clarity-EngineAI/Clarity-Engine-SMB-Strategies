# S01: Build the two checkers, with tests

**Open this folder first:** `/Users/admin/Developer/____Clarity Engine Business Setup/.claude/worktrees/chatgpt-business` (branch `claude/form-platforms-chatgpt-20261030`). Do not search the main folder first.

In plain words: write two small scripts. One proves a research file has the right layout. The other proves every quoted sentence is really on its web page.

Paste into Codex. Model: GPT-6.2-Sol, effort medium.
Row in `13_Research_Programme/STATUS.md`: S01. Needs: none.

---

## 1. Model, effort and tool

1. Tool: Codex, which is the ChatGPT desktop app with Codex selected, running Local on this folder. Never Worktree, because a Worktree chat starts on no branch.
2. Model and effort: GPT-6.2-Sol, medium. If GPT-6.2-Sol is not in the picker, use GPT-6.1-Sol, medium.
3. Why this is the cheapest that works: This is small, testable work. The everyday model at medium effort is enough.
4. If the picker words the effort differently, pick the nearest one and say which in the result file.
5. No helper agents and no subagents. Brad has not approved them for this session.

## 2. Question set and what is out

This session answers:

1. Build `check_topic.py`, which proves that a topic file or a report file has the layout in `HANDOFF_PROTOCOL.md` section 7.
2. Build `check_quotes.py`, which proves that each quoted passage in a file is on the page it cites.
3. Build tests for both, and a one-page README.

Out of scope:

1. Research. Open no provider page in this session.
2. The guide checker. Phase 2 builds that from the writing standard.
3. Any change to the Format Reference Pack or the protocol. If either disagrees with the specification below, follow the specification and say so in the result file.

### Specification

Both scripts: Python 3, standard library only, no installs, and no writing to any file. Each takes one or more paths. A path may be a file or a folder. For a folder, check every `.md` file in it and below it, but skip `INDEX.md`, `GLOSSARY.md`, `PROJECT_INSTRUCTIONS.md` and anything inside `_Inbox/`.

**`check_topic.py`** proves the layout in `HANDOFF_PROTOCOL.md` section 7. It prints one line for each failure: `FAIL <file>:<line>: <rule> <what is wrong>`.

| Rule | Fails when |
|---|---|
| T01 | The first line that is not blank is not a `# ` title. One line reading "FORMAT EXAMPLE ONLY. Not facts. Do not cite." is allowed before it. |
| T02 | The first line of text after the title does not start "In plain words:". |
| T03 | The header block is missing, a field is missing or empty, or the seven fields are out of order. |
| T04 | "Researched on" or "Re-check by" is not a date written `YYYY-MM-DD`, or the re-check date is not later than the research date. |
| T05 | A part is missing or out of order: `## Claims`, `## What it means for CE`, `## Needs live test`, `## Not checked`, a line that starts `[Back to index](`, `## Research credits`. |
| T06 | The Claims part has no claims, the numbers restart or skip, or a claim does not end with exactly one label followed only by source numbers. |
| T07 | A Documented or Reported claim cites no source number, or cites one that has no row in Research credits. |
| T08 | An Unconfirmed claim is not followed by an indented line that starts "Would settle it:". |
| T09 | A Verified live label does not name Mac or Windows, an app version, a date and a `.png` file, or that file is not somewhere under `13_Research_Programme/Live_Tests/`. |
| T10 | "Labels used" does not match the real counts. |
| T11 | A Research credits row does not have seven cells, has an empty cell, has a URL that does not start `https://`, or has a quote that is not in double quotes, is not 3 to 40 words long, or holds three dots in a row or the ellipsis character. |
| T12 | A file under `Knowledge/`, outside `_Inbox/`, has a name that does not match `^[a-gtx]([0-9]{2})?-[a-z0-9-]+(_[0-9]{4}-[0-9]{2}-[0-9]{2})?[.]md$`. The number is optional because the plan names two files without one: `e-adoption.md` and `e-cost-per-seat.md`. |
| T13 | An em dash or an emoji appears anywhere outside the Quoted words column. |

Other behaviour:

1. Print `WARN`, and do not fail, for a credits row that no claim cites.
2. `--report` mode is for report files. It checks T01 to T04, `## Not checked`, the Back to index line, `## Research credits`, T11 and T13, and that every `[S<n>]` in the body has a row. It skips the claims rules.
3. In either mode, the credits table may have no rows when nothing in the file cites a source number. A live test summary is like that: its claims are Verified live or Unconfirmed.
4. Format-example mode: when line 1 is the format-only line, skip the file look-up in T09 and skip T12.
5. For each file that passes, print `OK   <file>: claims 9 (Verified live 0, Documented 7, Reported 1, Unconfirmed 1), sources 8`. In report mode print `OK   <file>: report, sources 8`.
6. End with `Files <n>, failed <n>`. Exit 0 when no file failed, 1 when one did, 2 for a usage error.

**`check_quotes.py`** reads the Research credits table of each file. It fetches each URL once in a run and looks for the quoted words in the page text.

1. Fetching: HTTP GET with `urllib`, a 20 second timeout (changed with `--timeout`), redirects followed, one second between requests to the same host, and a plain browser-style User-Agent that names no person and no project.
2. Page text: drop the contents of `script` and `style`, drop the tags, and unescape the entities.
3. Matching: before comparing, do the same to both sides. Collapse any run of white space to one space. Treat a non-breaking space as a space. Treat curly quotes and curly apostrophes as straight ones. Ignore case.
4. Print one line for each row: `<RESULT> <file> <source number> <URL>`. The results:

| Result | Means |
|---|---|
| `FOUND` | The words are in the page text. |
| `NOT FOUND` | The page came back with 200 or more words of text, and the words are not in it. |
| `UNREACHABLE` | A network error, a status other than 200, or fewer than 200 words of text. The last one means a page drawn by script, or a block page. |
| `FOUND BY HAND` | The row was NOT FOUND or UNREACHABLE, and the file named with `--hand-checks` has a row for this file and this source number, under the heading "Quotes checked by hand", whose pasted sentence contains the quoted words by the same matching rules. |
| `SKIPPED (format example)` | The URL is on example.com. It is never fetched. |

5. `--list-sample N --seed K` fetches nothing. It prints the rows a reviewer must open: every row when the file has 20 or fewer, otherwise N rows picked with the seed, plus every row whose quote holds a `$` sign or one of NZD, AUD, USD.
6. End with `Quotes <n>: found <n>, found by hand <n>, not found <n>, unreachable <n>`, and add `, skipped <n>` when any row was skipped. Exit 0 when no row is left NOT FOUND or UNREACHABLE, 1 otherwise, 2 for a usage error.

**Tests**, in `13_Research_Programme/Tools/tests/`, written with `unittest`:

1. `check_topic.py`: one file that passes, and one broken file for each rule T01 to T13. Build the broken files inside the test from the good one, in a temporary folder. Also assert that `Format_Reference_Pack/01_topic-file-example.md` passes with `claims 7 (Verified live 1, Documented 4, Reported 1, Unconfirmed 1), sources 5`.
2. `check_quotes.py`: start a small web server on 127.0.0.1 inside the test. Cover: found; found when a tag splits the words; found when the page uses curly quotes; words that appear only inside a `script` block (must not match); a quote that differs from the page by one word (must be NOT FOUND); status 404; a page with fewer than 200 words; a closed port; a hand check that is accepted; a hand check refused because its sentence lacks the words; an example.com row skipped with no fetch.
3. No test may fetch a real website.

Run them with `python3 -m unittest discover -s 13_Research_Programme/Tools/tests -v`.

## 3. Read first

1. `13_Research_Programme/STATUS.md`, row S01. If its State is not Ready, or a need is not met, stop and tell Brad which one. If it is clear to run, set the State to Running. `HANDOFF_PROTOCOL.md` section 8 says how a need is met.
2. `13_Research_Programme/HANDOFF_PROTOCOL.md`, sections 3, 7 and 11.
3. `13_Research_Programme/Format_Reference_Pack/01_topic-file-example.md`. This is the layout the first script enforces, and it must pass.
4. `13_Research_Programme/PROGRAMME_PLAN.md`, section 7, the paragraph headed "Checkers", and section 8, the paragraph headed "Topic file".

Read only what is listed. If a listed file is missing, stop and tell Brad. Do not search the main folder for another copy.

## 4. Sources

1. This session uses no web sources. The specification is in part 2.
2. The layout comes from `HANDOFF_PROTOCOL.md` section 7 and the pack's first example.
3. Python's own documentation is the only reference you may open, and only for the standard library.

## 5. Outputs

1. `13_Research_Programme/Tools/check_topic.py`
2. `13_Research_Programme/Tools/check_quotes.py`
3. `13_Research_Programme/Tools/tests/test_check_topic.py` and `13_Research_Programme/Tools/tests/test_check_quotes.py`, with any small fixture files beside them.
4. `13_Research_Programme/Tools/README.md`: one page. What each script does, how to run it, every rule with its number, and the exit codes.
5. `13_Research_Programme/Handoff/Results/R-S01.md`

Create a folder if it is missing. Write no other file.

## 6. Do and do not

Do:

1. Keep each rule in its own small function, named for its rule number.
2. Put the rule number in every failure message, so a reader can look it up.
3. Make the output lines exactly as the specification words them. Other prompts paste and read them.
4. Write the tests before you call a rule finished, and run them after every change.
5. Write in NZ English. No em dashes, no emojis, and plain "1." numbers.
6. Put every date as `2026-11-20`, and every price with its currency, its billing period and whether GST is included.
7. Say what you did not check and what could go wrong. Put it in the "Not checked" part of each file and of the result file.

Do not:

1. Use a package that is not in the standard library.
2. Fetch a real website in any test.
3. Weaken a rule so the pack example passes. If the example breaks a rule, say so in the result file.
4. Write to any file from inside either script. They read and print only.
5. Edit any file this prompt does not list as an output.
6. Change an existing project file. Outside `13_Research_Programme/` nothing changes at all.

## 7. Self-check

1. Run `python3 --version` and paste the output into the result file.
2. Run `python3 -m unittest discover -s 13_Research_Programme/Tools/tests -v` and paste the full output. Every test must pass.
3. Run `python3 13_Research_Programme/Tools/check_topic.py 13_Research_Programme/Format_Reference_Pack/01_topic-file-example.md` and paste the output. It must print OK with `claims 7 (Verified live 1, Documented 4, Reported 1, Unconfirmed 1), sources 5`.
4. Run `python3 13_Research_Programme/Tools/check_quotes.py 13_Research_Programme/Format_Reference_Pack/01_topic-file-example.md` and paste the output. All five rows must be SKIPPED.
5. Copy the pack example to a temporary folder outside the repo, break one rule in the copy, run `check_topic.py` on it, and paste the FAIL line.
6. List every rule from T01 to T13 with the name of the test that covers it.
7. List anything in the specification you could not build as written, with the reason.
8. Report what you checked, with the output. Do not report only that you checked.

## 8. Hand-off

1. Write `13_Research_Programme/Handoff/Results/R-S01.md` in the layout in `HANDOFF_PROTOCOL.md` section 3.
2. In `STATUS.md`, edit row S01 only: the State (Done, or Stopped), the result file name and today's date.
3. Run `git add` on each of your files by name. Commit with one sentence that says why, ending with the date. Run `git push`. Never use `git add -A` or `git add .`.
4. Run `git status --short` after the push and paste what it prints into your reply to Brad.
5. What the next session needs from this one: the test command, the list of rules with their tests, and anything you could not build as specified. S02 tries to break both scripts.
6. Tell Brad, in plain words and in under 150 words: what was written, what was not checked, and which row in `STATUS.md` runs next.

## 9. Size

1. Two scripts of a few hundred lines each, their tests and one README. This fits one session.
2. If time runs short, finish `check_topic.py` and its tests first.
3. Stop at 60 percent of the context or 90 minutes, whichever comes first. Then write the result file with what is unfinished, and set your row to Stopped. `HANDOFF_PROTOCOL.md` section 8 says how the next session carries on.

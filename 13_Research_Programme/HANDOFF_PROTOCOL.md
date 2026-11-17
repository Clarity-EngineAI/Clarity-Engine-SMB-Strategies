# Handoff protocol: how Claude Code and Codex pass work to each other

In plain words: every job in the research programme moves through three files. A task file says what to do. A result file says what was done and proves it. A review file is the second set of eyes. This page gives the layout of each one, how files are named, and how a session knows what runs next.

Status: written 18 Nov 2026 from `PROGRAMME_PLAN.md` section 10. If this page and the plan disagree, the plan wins. Section 13 lists where this page adds detail the plan left open.

Everything below this line is for the sessions that run the programme.

---

## 1. The three files

| File | Lives in | Named | Written by |
|---|---|---|---|
| Task | `13_Research_Programme/Prompts/` in Phase 1. `13_Research_Programme/Handoff/Tasks/` in Phase 2. | Phase 1: `S05_first-question-anthropic.md`. Phase 2: `T-<ID>_<short-name>.md`. | Phase 1: the writing session of 18 Nov 2026. Phase 2: Opus. |
| Result | `13_Research_Programme/Handoff/Results/` | `R-<ID>.md` | The session that did the work. |
| Review | `13_Research_Programme/Handoff/Reviews/` | `V-<ID>.md`, where the ID is the review session's own ID | The review session. |

Brad's paste line is always one sentence: "Read [full path] and do exactly what it says."

A session creates a folder when it is missing. It never writes a file its task does not list as an output.

## 2. Task file

A task file has a top block and nine numbered parts. The nine headings are fixed, word for word, so a script can count them.

Top block:

1. The title: the session ID and its name.
2. The bold line "Open this folder first" with the full worktree path.
3. One line that starts "In plain words:".
4. "Paste into Codex" or "Paste into Claude", with the tool, model and effort.
5. The session's row in `STATUS.md` and what it needs.

The nine parts:

| Heading | Holds |
|---|---|
| `## 1. Model, effort and tool` | The tool, the model, the effort, the fallback, and one line on why this is the cheapest that works. |
| `## 2. Question set and what is out` | The questions this session answers. What it must leave alone. The traps for this provider. |
| `## 3. Read first` | Files to read, in order. The first is always the session's row in `STATUS.md`. |
| `## 4. Sources` | Where facts may come from, official first. What to avoid. |
| `## 5. Outputs` | Every file the session may write, with its full path and its layout. |
| `## 6. Do and do not` | The working rules. |
| `## 7. Self-check` | The checks to run, with their commands. The output is pasted, not described. |
| `## 8. Hand-off` | The result file, the `STATUS.md` row, the commit, and what the next session needs. |
| `## 9. Size` | How big the job is, the stop rule, and what to drop first. |

### Example task file (made-up content, format only)

```markdown
# X99: Desktop app, Examplo

**Open this folder first:** `/Users/admin/Developer/____Clarity Engine Business Setup/.claude/worktrees/chatgpt-business` (branch `claude/form-platforms-chatgpt-20261030`). Do not search the main folder first.

In plain words: find out what the Examplo desktop app can reach on a person's computer, and write it up as one topic file.

Paste into Codex. Tool: ChatGPT desktop app, Codex selected, Local on this folder. Model: GPT-6.2-Sol, effort high.
Row in `13_Research_Programme/STATUS.md`: X99. Needs: X98.

## 1. Model, effort and tool

1. Tool: Codex, Local, never Worktree.
2. Model and effort: GPT-6.2-Sol, high. If it is not in the picker, use GPT-6.1-Sol, high.
3. Why this is the cheapest that works: the job is reading and quoting official pages into a fixed layout, and two scripts catch slips.

## 2. Question set and what is out

This session answers:

1. How is the app installed, and how does a person sign in with a work account?
2. Which folders on the computer can it read and save into?

Out of scope:

1. Plans and prices. Session X97 covers them.

## 3. Read first

1. `13_Research_Programme/STATUS.md`, row X99.
2. `13_Research_Programme/Format_Reference_Pack/01_topic-file-example.md`.

## 4. Sources

1. Official first: https://example.com/help and https://example.com/docs.
2. Avoid content farms, undated listicles and AI-written summaries.

## 5. Outputs

1. `13_Research_Programme/Knowledge/Examplo/a02-desktop-app.md`, in the topic layout.
2. `13_Research_Programme/Handoff/Results/R-X99.md`.

## 6. Do and do not

Do:

1. Quote the page's own words for every Documented claim.

Do not:

1. Invent a URL, or quote from memory.

## 7. Self-check

1. Run both checkers on the topic file and paste the output into the result file.
2. Report what you checked, with the output. Do not report only that you checked.

## 8. Hand-off

1. Write `R-X99.md`. Set row X99 to Done. Commit your own files by name and push.
2. The next session needs: the "Needs live test" list in the topic file.

## 9. Size

1. One topic file. Stop at 60 percent of the context or 90 minutes, whichever comes first.
```

## 3. Result file

Path: `13_Research_Programme/Handoff/Results/R-<ID>.md`. Every session that does work writes one. A review session writes a review file instead.

Parts, in this order:

1. Title: `# R-<ID>: <session name>`.
2. One line that starts "In plain words:".
3. A facts table: Session, Task file, Tool, Model and effort as really used, Started, Finished, Stopped early (No, or Yes and why).
4. `## 1. What was done`
5. `## 2. Files written`: every file, with its full path from the worktree root.
6. `## 3. Checks`: each check as its command, then the pasted output in a code block.
7. `## 4. Claim and label counts`: one row per topic file.
8. `## 5. Unconfirmed items`: each one, with what would settle it.
9. `## 6. Quotes checked by hand`: one row per quote the script could not confirm. See the table layout in the example.
10. `## 7. Open items`: what the next session or Brad must pick up.
11. `## 8. Not checked`: what this session did not check, and what could go wrong.

A part with nothing in it says "None." It is never left out.

### Example result file (made-up content, format only)

````markdown
# R-X99: Desktop app, Examplo

In plain words: the topic file is written and both checkers pass. One claim is still unconfirmed.

| Field | Value |
|---|---|
| Session | X99 |
| Task file | `13_Research_Programme/Prompts/X99_desktop-app-examplo.md` |
| Tool | Codex, Local |
| Model and effort | GPT-6.2-Sol, high |
| Started | 2026-11-20 09:10 |
| Finished | 2026-11-20 10:05 |
| Stopped early | No |

## 1. What was done

1. Read 6 official pages on example.com.
2. Wrote one topic file with 9 claims.

## 2. Files written

1. `13_Research_Programme/Knowledge/Examplo/a02-desktop-app.md`
2. `13_Research_Programme/Handoff/Results/R-X99.md`

## 3. Checks

Command:

```
python3 13_Research_Programme/Tools/check_topic.py 13_Research_Programme/Knowledge/Examplo/a02-desktop-app.md
```

Output:

```
OK   13_Research_Programme/Knowledge/Examplo/a02-desktop-app.md: claims 9 (Verified live 0, Documented 7, Reported 1, Unconfirmed 1), sources 8
Files 1, failed 0
```

Command:

```
python3 13_Research_Programme/Tools/check_quotes.py 13_Research_Programme/Knowledge/Examplo/a02-desktop-app.md --hand-checks 13_Research_Programme/Handoff/Results/R-X99.md
```

Output:

```
FOUND          a02-desktop-app.md S1 https://example.com/help/install
FOUND BY HAND  a02-desktop-app.md S4 https://example.com/help/folders
Quotes 8: found 7, found by hand 1, not found 0, unreachable 0
```

## 4. Claim and label counts

| File | Claims | Verified live | Documented | Reported | Unconfirmed |
|---|---|---|---|---|---|
| `a02-desktop-app.md` | 9 | 0 | 7 | 1 | 1 |

## 5. Unconfirmed items

1. `a02-desktop-app.md`, claim 6: whether the app reads files kept online only. Would settle it: a live test on a Mac with one online-only file.

## 6. Quotes checked by hand

| Topic file | Source | Opened with | Date | Sentence around the quote, pasted from the page |
|---|---|---|---|---|
| `a02-desktop-app.md` | S4 | Codex web tool | 2026-11-20 | "To add a folder, open Settings. Attach the folders the assistant may read. You can remove a folder at any time." |

## 7. Open items

1. Claim 6 needs a live test.

## 8. Not checked

1. No page was opened in a signed-in account.
2. The Windows app was not looked at.
````

## 4. Review file

Path: `13_Research_Programme/Handoff/Reviews/V-<ID>.md`. One file per review session, even when it reviews several sessions. It gives one verdict for each session it reviews.

Parts, in this order:

1. Title: `# V-<ID>: review of <sessions>`.
2. One line that starts "In plain words:".
3. A facts table: Review session, Reviews, Tool, Model and effort, Date.
4. `## 1. Verdicts`: one row per reviewed session: PASS, FIX or FAIL, and one line saying why.
5. `## 2. What was sampled and how`: the files, how many quotes, how they were picked (the seed, when a script picked them), and the tool used to open pages.
6. `## 3. Checks re-run`: each command, then the pasted output.
7. `## 4. Findings`: a table. Each finding has a number, the session, the file, the line, the problem, a suggested fix, and "Must fix" or "Should fix".
8. `## 5. Where the reviewer and the author disagree`: both views, then the reviewer's recommendation.
9. `## 6. Not checked`

A reviewer who confirms a quote by hand records it in part 2, under a sub-heading "Quotes checked by hand", in the same table layout a result file uses. The quote script reads it from there.

The three verdicts:

1. **PASS**: the work meets section 5.
2. **FIX**: the work is sound but has findings. The tool that wrote it can fix them in one round without redoing the research.
3. **FAIL**: the work cannot be trusted as a base. Examples: quotes that are not on their pages, the wrong question answered, labels raised. It goes to Brad with a recommendation.

### Example review file (made-up content, format only)

```markdown
# V-X98: review of X99

In plain words: the topic file is sound. Two lines need fixing before it is used.

| Field | Value |
|---|---|
| Review session | X98 |
| Reviews | X99 |
| Tool | Claude Code |
| Model and effort | Sonnet 5.5, high |
| Date | 2026-11-21 |

## 1. Verdicts

| Session | Verdict | Why |
|---|---|---|
| X99 | FIX | One quote is not on its page. One claim holds two facts. |

## 2. What was sampled and how

1. `a02-desktop-app.md` has 8 quotes, so all 8 were checked.
2. Each page was opened with the web tool in this session, not with the script alone.

## 3. Checks re-run

Both checkers were run again on 2026-11-21. Output pasted below each command.

## 4. Findings

| No. | Session | File | Line | Problem | Suggested fix | Level |
|---|---|---|---|---|---|---|
| 1 | X99 | `Knowledge/Examplo/a02-desktop-app.md` | 31 | The quote for S5 is not on the page. The page now says "up to 20 folders". | Re-open the page, replace the quote, and change claim 7 to match. | Must fix |
| 2 | X99 | `Knowledge/Examplo/a02-desktop-app.md` | 24 | Claim 4 holds two facts with one label. | Split it into two claims. | Should fix |

## 5. Where the reviewer and the author disagree

None.

## 6. Not checked

1. No live account was used.
```

## 5. What PASS means

A reviewer gives PASS only when all of these are true:

1. Both checkers exit clean on every output file.
2. Every sampled quote is on its page. The sample is all the quotes when a file has 20 or fewer. Otherwise it is 20 picked at random plus every price.
3. Every quote the author marked "found by hand" was opened by the reviewer. These are never sampled. All are checked.
4. No claim is without a label, and no label is higher than its source allows.
5. The layout matches `Format_Reference_Pack/`.
6. The session answered its own question set, and said plainly what it did not find.

## 6. Evidence labels

Every claim carries one label.

1. **Verified live**: someone did it in a real account on the desktop app, on a stated date, and kept a screenshot. The label names the computer (Mac or Windows), the app version, the date and the screenshot file.
2. **Documented**: the provider's current official page says so. The page's own words are quoted, with the URL and the date read.
3. **Reported**: a credible third party says so: a named expert, a reputable publication, a provider's partner. The URL, the author and the date are given.
4. **Unconfirmed**: no source was found, or the sources disagree. The claim says what would settle it.

Rules:

1. Nothing below Documented goes into a client workflow. Nothing below Verified live goes into a step a staff member clicks.
2. A label is never raised without new evidence. Desk research cannot make anything Verified live.
3. Every fact has a date. Every topic has a re-check date.
4. When sources disagree, show both and say which is newer.

## 7. File layouts and names

### Topic file

Used for research facts. Model: `Format_Reference_Pack/01_topic-file-example.md`. Both checkers run on it.

Parts, in this order:

1. Title: `# <id> <Topic>: <provider or scope>`.
2. One line that starts "In plain words:".
3. The header block, a two-column table with these seven fields in this order: Topic, Provider, Labels used, Researched on, Re-check by, Author model, Used by. Dates are written `2026-11-20`. "Labels used" gives all four counts, for example `Verified live 0, Documented 7, Reported 1, Unconfirmed 1`.
4. `## Claims`: numbered lines. One fact per claim. The numbers run on through the whole section and never restart, even under sub-headings. Each claim ends with its label in square brackets, then its source numbers: `[Documented] [S1]`.
5. An Unconfirmed claim has no source, or cites the sources that disagree. The next line is indented and starts "Would settle it:".
6. A Verified live label is written `[Verified live: Mac, <app and version>, 2026-11-22, a04-step-03.png]`.
7. `## What it means for CE`
8. `## Needs live test`: each line names the claim it tests.
9. `## Not checked`
10. The line `[Back to index](INDEX.md)`. A file outside `Knowledge/` points the link at the queue instead: `[Back to index](../STATUS.md)`.
11. `## Research credits`: a table with seven columns: No., Publisher or author, Title, URL, Page dated, Date read, Quoted words. One row per quoted passage. A quote is the page's own words, 3 to 40 words, in double quotes, with no words left out of the middle. "Page dated" may say "not shown".

After a topic file passes review it is never edited in place. A re-check writes a new dated file: `a01-plans-and-prices_2026-12-18.md`.

### Report file

Used for standards, assessments, verdict write-ups and audits (the `d`, `f` and `g` files, and the audit). The body is free, because these files argue a case.

A report file still has: the title, the "In plain words:" line, the same header block, `## Not checked`, the Back to index line, and `## Research credits` in the same table layout. Every outside fact in the body cites a source number, like `[S3]`. Run `check_topic.py --report` and `check_quotes.py` on it.

### Names

| Thing | Name | Example |
|---|---|---|
| Prompt | `<ID>_<short-name>.md` | `S05_first-question-anthropic.md` |
| Result | `R-<ID>.md` | `R-S05.md` |
| Result of a fix round | `R-<ID>-fix<n>.md` | `R-S05-fix1.md` |
| Review | `V-<ID>.md` | `V-S09.md` |
| Review after a fix | `V-<ID>-r<n>.md` | `V-S09-r2.md` |
| Monthly re-check result | `R-S56-<year>-<month>.md` | `R-S56-2027-01.md` |
| Topic file | workstream letter, two-digit number, short name. The plan names two files with no number: `e-adoption.md` and `e-cost-per-seat.md`. | `a01-plans-and-prices.md` |
| Live test summary | `t`, number, short name | `t01-live-test-shared-plus-personal.md` |
| Cross-provider verdict | `x`, number, short name | `x01-storage-pattern-verdict.md` |
| Live test script | `T-<topic id>-<short-name>.md` | `T-a04-shared-plus-personal.md` |
| Screenshot, Mac | `<topic id>-step-<nn>.png` | `a04-step-01.png` |
| Screenshot, Windows | `<topic id>-win-step-<nn>.png` | `a04-win-step-01.png` |
| Deep research report | `<ID>-report`, in the format the export gives | `S11-report.md` |

Topic letters: `a` provider knowledge, `b` cross-provider knowledge, `c` CE's business, `d` writing standard, `e` added areas, `f` brand and templates, `g` website, `t` live test summary, `x` cross-provider verdict.

Screenshots live in `13_Research_Programme/Live_Tests/<Provider>/`, never in `Knowledge/`.

### Index, glossary and project instructions

Each folder under `Knowledge/` (except `_Inbox/`) has three extra files. A session that writes into a folder creates each one if it is missing, and otherwise adds its own rows.

1. `INDEX.md`: a table with one row per file: File, What it answers, Labels, Researched on, Re-check by, State (Current or Superseded).
2. `GLOSSARY.md`: one entry per term, in the layout in `Format_Reference_Pack/04_glossary-entry-and-prompt-card-example.md`.
3. `PROJECT_INSTRUCTIONS.md`: what an AI loaded with this folder must do. The wording is in `PROGRAMME_PLAN.md` section 9.

No folder under `Knowledge/` holds more than 40 files, counting these three.

## 8. The queue

`13_Research_Programme/STATUS.md` is the queue. It has one row per session.

### States

| State | Means |
|---|---|
| Waiting | Held behind a stage stop that Brad has not released. |
| Ready | Cleared to run as soon as everything in its Needs cell is met. |
| Running | A session has started it and not finished. |
| Done | Finished. Its result file or review file is written and committed. |
| Stopped | Ended early under the stop rule, or could not run. Its result file says what is unfinished. |
| Fix | A review said FIX or FAIL. It waits for the FIX prompt or for Brad. |

### Which session runs next

The next session is the first row marked Ready whose needs are met. Any other Ready row whose needs are met may run instead. One session writes to the repo at a time. A deep research task may run beside it, because it does not write to the repo.

### How a need is met

| The Needs cell says | It is met when |
|---|---|
| A session ID, such as `S05` | That row's State is Done. |
| A session ID with PASS, such as `S05 PASS` | That row's Review cell says PASS. |
| A gate, such as `Gate 1` | `DECISION_LOG.md` has a row for that gate. |
| Something from Brad, marked `(Brad)` | Brad says so in the chat at the start of the session. |

At the start, a session reads its own row. If a need is not met, it stops and tells Brad which one. If a gate is missing from the decision log, it asks Brad once: "Is [gate] approved, and with what changes?" If he says yes, it adds the row with his words and the date, then carries on.

### Who may edit a row

A session edits its own row only. There are four exceptions, and no others:

1. A review session fills in the Review cell of each row it reviewed. If the verdict is FIX or FAIL, it also sets that row's State to Fix.
2. A FIX run works for the session it fixes. It edits that session's row, not the FIX row.
3. A deep research task cannot write to the repo. The session that files its report sets that row to Done.
4. When Brad releases a stage, the session he says it to adds a row to `DECISION_LOG.md` and changes that stage's rows from Waiting to Ready.

### Stage stops

1. Stage 1 is Phases 0, 1a and 1b. Its rows start as Ready.
2. Stage 2 is Phases 1c to 1f. Its rows start as Waiting. Brad reviews Stage 1 before he releases it.
3. Inside Stage 2, the Microsoft and Google rows wait for a second release. The plan stops after the first two providers.
4. Stage 3 is the Opus audit and Phase 2. Its rows start as Waiting.

### A session that stops early

A session that hits the stop rule writes its result file, lists what is unfinished, and sets its row to Stopped. Brad pastes the same prompt into a new session. That session reads the result file, carries on from the unfinished list, and adds to the same result file under a heading "Continued on <date>".

## 9. Live test scripts

A live test script is written before the test and filled in during it. Path: `13_Research_Programme/Live_Tests/<Provider>/T-<topic id>-<short-name>.md`.

Parts, in this order:

1. Title, and one line that starts "In plain words:".
2. **What this proves**: the claim numbers it tests, with their topic file.
3. **Accounts and roles**: every test uses two users, an owner and one staff member. The script names the plan each needs.
4. **Set-up**: the made-up business is Ridgeline Builders. The script lists every demo file to make, by name, and what goes in it. No real email, no client data.
5. **Steps**: a table with these columns: No., Who (Owner or Staff), Action, Look for, Pass if, Windows (Yes when a staff member clicks this step, so it is repeated on Windows), Result, Screenshot.
6. **If it fails**: what to try next, and what to record.

The Result and Screenshot cells stay empty until the test runs. The session that runs the test copies the filled table into its result file. It does not edit the script.

Rules for every capture:

1. Demo accounts only.
2. Other apps closed. A separate Mac user account is recommended, so nothing personal can be on screen.
3. If anything private shows, the capture is deleted and taken again.
4. The app name, the app version, the computer and the date go in the result file.

## 10. Disagreement and fix rounds

1. When the reviewer and the author disagree, both views go in the review file. Claude recommends. Brad decides. The decision log records it.
2. A FIX verdict is handled with `Prompts/FIX_from-a-review.md`, run in the tool that wrote the work.
3. After a fix, the review prompt is pasted again with the words "Re-review after fix round <n>". The reviewer checks only the findings and whatever the fix touched, and writes `V-<ID>-r<n+1>.md`.
4. Two fix rounds at most for one task. A third goes to Brad with a recommendation.

## 11. Git

1. Each session commits only its own files, added by name, and pushes. Never `git add -A` and never `git add .`.
2. The commit message says why, in one sentence, and ends with the date.
3. Codex runs Local on this folder, never Worktree. A Worktree chat starts on no branch (plan section 1, fact 3).
4. One writer at a time. If `git status` shows changes this session did not make, leave them alone and name them in the result file.
5. Never force-push, never rewrite history, never stash, never skip a hook. If a push fails, say so in the result file and stop.
6. The folder `.impeccable/` is not tracked. Leave it alone.

## 12. Proposed wording for AGENTS.md and CLAUDE.md

Proposed only. Nothing here has been applied. The prompts carry their own rules, so the programme runs without it.

Where it would go: this branch has no `AGENTS.md` and no `CLAUDE.md` (plan section 1, fact 19). `AGENTS.md` is in the main folder only, and the project has no `CLAUDE.md` in either place. Recommended: add the block to the main `AGENTS.md` and a new project `CLAUDE.md` when this branch is merged. Until then, do nothing. The cost of waiting is that Codex, opened on this folder, reads only Brad's global file, so each prompt has to repeat the rules.

Block for `AGENTS.md`:

```markdown
## RESEARCH PROGRAMME

Work inside `13_Research_Programme/` follows `13_Research_Programme/HANDOFF_PROTOCOL.md`.

- Brad starts each job with one line that names a task file. Read that file and do exactly what it says.
- Find the job's row in `13_Research_Programme/STATUS.md`. Do not start if a need is not met.
- Write only the files the task lists as outputs. Never change an existing project file.
- Close with a result file in `13_Research_Programme/Handoff/Results/`. Commit your own files by name and push.
- Run Local on this folder, never Worktree.
- Inside this programme Codex does desk research. That is an agreed exception to "simple, repeatable jobs": Codex reads and quotes official pages into a fixed layout, and scripts check it. Judgement stays with Claude.
- Subagents still need Brad's recorded yes.
```

Block for `CLAUDE.md`:

```markdown
## Research programme

Work inside `13_Research_Programme/` follows `13_Research_Programme/HANDOFF_PROTOCOL.md`.

- Brad starts each job with one line that names a task file. Read that file and do exactly what it says.
- Find the job's row in `13_Research_Programme/STATUS.md`. Do not start if a need is not met.
- Claude reviews Codex's research, writes the verdicts and the standards, and recommends at each gate. Brad decides.
- A review ends in a file in `13_Research_Programme/Handoff/Reviews/` with a verdict of PASS, FIX or FAIL.
- Write only the files the task lists as outputs. Never change an existing project file.
- An approved decision goes in `13_Research_Programme/DECISION_LOG.md`. A logged decision is not reopened without Brad.
```

## 13. Where this page adds to the plan

The plan left these open. This page settles them so the prompts agree with each other. Opus may change any of them at the audit (S55), with Brad's approval.

1. **One review file per review session.** `V-<ID>` uses the review session's ID and holds one verdict per session reviewed.
2. **Four exceptions to "a session edits its own row only".** See section 8. Without them a review could not record its verdict, and a deep research task could never be marked Done.
3. **Stage release is how Waiting becomes Ready.** Gates are written as needs, and are met by a row in the decision log.
4. **Hand checks.** When the quote script cannot read a page, the session opens the page itself and pastes the sentence into its result file. The reviewer opens every one of these.
5. **The report layout**, for files that argue a case and cannot be a list of claims.
6. **Live test summaries** (`t` files). A topic is never edited in place, so what a live test proved is written as a new file beside it.
7. **Names** for screenshots on Windows, fix rounds, re-reviews, dated re-checks and deep research reports.
8. **The "In plain words" line** and the "Page dated" column in a topic file.
9. **Not settled:** the plan says a topic is never edited in place, and also that its "Used by" line lists the files built from it. Both cannot hold once Phase 2 builds from a topic. Until S55 decides, "Used by" says "none yet".

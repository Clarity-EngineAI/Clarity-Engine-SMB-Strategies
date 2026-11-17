# S47: Test pack, OpenAI

**Open this folder first:** `/Users/admin/Developer/____Clarity Engine Business Setup/.claude/worktrees/chatgpt-business` (branch `claude/form-platforms-chatgpt-20261030`). Do not search the main folder first.

In plain words: turn every open question in the OpenAI research into a test Brad can run in the real app, and put the tests in the order that matters most.

Paste into Claude. Model: Sonnet 5.5, effort high.
Row in `13_Research_Programme/STATUS.md`: S47. Needs: S18 PASS, S19 PASS, S20 PASS, S21 PASS.

---

## 1. Model, effort and tool

1. Tool: Claude Code, opened on this folder.
2. Model and effort: Sonnet 5.5, high.
3. Why this is the cheapest that works: This is sampling, comparing and turning findings into scripts. It is not design work, so Sonnet does it for less than Opus.
4. No helper agents and no subagents. Brad has not approved them for this session.

## 2. Question set and what is out

This session answers:

1. Which "Needs live test" lines are in the OpenAI topic files `a01` to `a12`, and which are still open after the first live test?
2. Which of them does a workflow that CE teaches depend on? Those tests come first.
3. Turn each open line into a test, and group the tests into scripts, one script for each workflow.
4. In what order should Brad run the scripts, how long does each take on the Mac and on Windows, and which accounts does each need?
5. Which lines cannot be tested with the accounts Brad has, and what would each one need?

Out of scope:

1. Running any test. The live session does that.
2. New research, and any change to a topic file.
3. Writing guide steps. A test script proves a claim. It is not a guide.

Traps:

1. Codex is a mode inside the ChatGPT desktop app. There is no separate Codex app (plan section 1, fact 1).
2. The cloud agent is called ChatGPT Work. It uses its own browser in the cloud and cannot see the person's desktop apps (fact 7).
3. ChatGPT Business was called Team. An older page that says Team may mean the same plan. Check the page's date.
4. A ChatGPT Business project holds 40 files, and only 10 can be uploaded at one time (fact 9).

## 3. Read first

1. `13_Research_Programme/STATUS.md`, row S47. If its State is not Ready, or a need is not met, stop and tell Brad which one. If it is clear to run, set the State to Running. `HANDOFF_PROTOCOL.md` section 8 says how a need is met.
2. `13_Research_Programme/HANDOFF_PROTOCOL.md`, sections 3, 6, 7, 8, 9 and 11.
3. Every topic file in `13_Research_Programme/Knowledge/OpenAI/`: the "Needs live test" part, and each claim those lines name.
4. `13_Research_Programme/Knowledge/OpenAI/t01-live-test-shared-plus-personal.md`: what the first live test already settled.
5. `13_Research_Programme/Knowledge/General_Information/x01-storage-pattern-verdict.md`: the part for OpenAI.
6. `13_Research_Programme/Handoff/Reviews/` : the review of this provider's track, and any re-review.
7. `11_Training_and_Adoption/Field_Guide/field_guide_source_chatgpt.html`: the step headings only, to see what CE teaches for this provider now. Do not read the whole file.
8. `13_Research_Programme/Live_Tests/SCREENSHOT_METHOD.md` and `13_Research_Programme/Live_Tests/ACCOUNTS_PLAN.md`, the part for OpenAI.
9. `13_Research_Programme/Live_Tests/OpenAI/T-a04-shared-plus-personal.md`: a script that has already been run. Use it as the model.
10. `13_Research_Programme/Format_Reference_Pack/03_screenshot-sequence-example.md`

Read only what is listed. If a listed file is missing, stop and tell Brad. Do not search the main folder for another copy.

## 4. Sources

1. Only the topic files, the live test summary and the verdict. Cite each claim as its file and number.
2. Do no web research. If a test cannot be written without a fact nobody has, say so in the index.

## 5. Outputs

1. Test scripts in `13_Research_Programme/Live_Tests/OpenAI/`, one for each workflow, each named `T-<topic id>-<short-name>.md` after the main topic it tests, in the layout in `HANDOFF_PROTOCOL.md` section 9.
2. `13_Research_Programme/Live_Tests/OpenAI/TEST_PACK_INDEX.md`: a table of the scripts in run order, with what each proves, the claims it covers, the accounts it needs, and the minutes it takes on the Mac and on Windows. Under the table, the lines that cannot be tested, each with what it would need. Brad reads this file, so start it with one line that begins "In plain words:".
3. `13_Research_Programme/Handoff/Results/R-S47.md`

Create a folder if it is missing. Write no other file.

## 6. Do and do not

Do:

1. Give every test the claim it settles, by file and number. Say what on the screen would prove the claim, and what would disprove it.
2. Use two users, an owner and one staff member, wherever sharing or permissions are tested. Say when one user is enough.
3. Write set-up jobs, such as admin settings and connecting storage, as steps the owner does once.
4. Mark "Yes" in the Windows column for every step a staff member clicks.
5. Use the made-up business Ridgeline Builders and demo files only. List each demo file by name, with what goes in it.
6. Order the scripts by value: first what CE's current guide for this provider already teaches, then the settings CE must switch on or off, then the rest.
7. Keep each script to about 45 minutes on the Mac.
8. Design every test so nothing leaves the demo accounts. No email goes to a real address, and nothing is deleted that the script did not make.
9. A line that no screen can settle, such as a price or a roadmap date, goes in the index as "re-check, not a live test".
10. Write in NZ English. No em dashes, no emojis, and plain "1." numbers.
11. Put every date as `2026-11-20`, and every price with its currency, its billing period and whether GST is included.
12. Say what you did not check and what could go wrong. Put it in the "Not checked" part of each file and of the result file.

Do not:

1. Write a test whose pass a person cannot see on the screen.
2. Add a test that needs a plan, a purchase or a billing change that `ACCOUNTS_PLAN.md` does not list.
3. Edit a topic file, the first test script or its results.
4. Fill a gap with a guess about how the app behaves. Write the test so the screen answers it.
5. Edit any file this prompt does not list as an output. The `STATUS.md` cells named in part 8 are the one exception.
6. Change an existing project file. Outside `13_Research_Programme/` nothing changes at all.

## 7. Self-check

1. Paste a table with one row for every open "Needs live test" line: the topic file, the line, and the script and test that covers it, or "cannot test" with the reason.
2. Count the open lines and the rows in that table. The two numbers must match.
3. Show that every script has the six parts and the eight step columns from `HANDOFF_PROTOCOL.md` section 9.
4. Add up the minutes in the index, for the Mac and for Windows.
5. Report what you checked, with the output. Do not report only that you checked.

## 8. Hand-off

1. Write `13_Research_Programme/Handoff/Results/R-S47.md` in the layout in `HANDOFF_PROTOCOL.md` section 3.
2. In `STATUS.md`, edit row S47 only: the State (Done, or Stopped), the result file name and today's date.
3. Run `git add` on each of your files by name. Commit with one sentence that says why, ending with the date. Run `git push`. Never use `git add -A` or `git add .`.
4. Run `git status --short` after the push and paste what it prints into your reply to Brad.
5. What the next session needs from this one: L06 runs the pack with Brad, in the order in `TEST_PACK_INDEX.md`.
6. Tell Brad, in plain words and in under 150 words: how many tests there are, how long the pack takes, which accounts it needs, and what cannot be tested.

## 9. Size

1. A provider may have 30 to 80 open lines. Group them into four to eight scripts. This fits one session.
2. If time runs short, write the scripts for the workflows CE already teaches first.
3. Stop at 60 percent of the context or 90 minutes, whichever comes first. Then write the result file with what is unfinished, and set your row to Stopped. `HANDOFF_PROTOCOL.md` section 8 says how the next session carries on.

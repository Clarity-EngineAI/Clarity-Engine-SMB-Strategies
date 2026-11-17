# L03: Live test, Microsoft 365 Copilot

**Open this folder first:** `/Users/admin/Developer/____Clarity Engine Business Setup/.claude/worktrees/chatgpt-business` (branch `claude/form-platforms-chatgpt-20261030`). Do not search the main folder first.

In plain words: run the two-folder test in the real app with two demo accounts, save a picture of every step, and write down what really happened.

Paste into Codex. Model: GPT-6.1 Terra, effort medium.
Row in `13_Research_Programme/STATUS.md`: L03. Needs: S03, S04, S07 PASS, Microsoft test accounts (Brad).

**For Brad, before you start:**

1. Read `13_Research_Programme/Live_Tests/SCREENSHOT_METHOD.md`, the part headed "Before every live test", and do each line.
2. Sign in to both demo accounts yourself: the owner and the staff member. The AI never types a password.
3. Close every app the test does not use. Close Mail, Messages and your own browser windows.
4. Stay at the computer for the whole session. Have the Windows computer ready for the second part.

---

## 1. Model, effort and tool

1. Tool: Codex with Computer Use, which is the ChatGPT desktop app with Codex selected, running Local on this folder. Brad is at the Mac for the whole session.
2. Model and effort: GPT-6.1 Terra, medium. The plan names no fallback for this model. If it is not in the picker, stop and ask Brad.
3. Why this is the cheapest that works: The app describes Terra as the model that "excels at visual understanding and computer use". Driving an app and reading its screen is all this session does.
4. If the picker words the effort differently, pick the nearest one and say which in the result file.
5. No helper agents and no subagents. Brad has not approved them for this session.
6. Brad grants Screen Recording and Accessibility when macOS asks, and allows only the apps the test script names. Computer Use acts "only in the apps you allow" (plan section 1, fact 6).
7. If Computer Use cannot do a step, Brad clicks it. Say so in the result file.

## 2. Question set and what is out

Provider: Microsoft. Apps in this test: the Microsoft 365 Copilot app and the Office apps the script names, with OneDrive.

This session answers:

1. Run every test in `13_Research_Programme/Live_Tests/Microsoft/T-a04-shared-plus-personal.md` on the Mac, as the owner and as the staff member.
2. Repeat on Windows every step marked "Yes" in the Windows column.
3. For each step, record pass or fail, what was on the screen, and the screenshot file.

Out of scope:

1. Any test that is not in the script. Put new ideas under Open items.
2. Buying or changing a plan.
3. Anything in a real client account or in Brad's personal account.
4. Explaining why a step failed. Record it. S10 does the judging.

## 3. Read first

1. `13_Research_Programme/STATUS.md`, row L03. If its State is not Ready, or a need is not met, stop and tell Brad which one. If it is clear to run, set the State to Running. `HANDOFF_PROTOCOL.md` section 8 says how a need is met.
2. `13_Research_Programme/HANDOFF_PROTOCOL.md`, sections 3, 6, 7, 8, 9 and 11.
3. `13_Research_Programme/Live_Tests/SCREENSHOT_METHOD.md`, all of it.
4. `13_Research_Programme/Live_Tests/ACCOUNTS_PLAN.md`, the part for Microsoft.
5. `13_Research_Programme/Live_Tests/Microsoft/T-a04-shared-plus-personal.md`, all of it. This is what you run.
6. `13_Research_Programme/Knowledge/Microsoft/a04-shared-plus-personal.md`: the claims the script tests. Read the Claims and "Needs live test" parts.
7. `13_Research_Programme/Format_Reference_Pack/03_screenshot-sequence-example.md` and `13_Research_Programme/Format_Reference_Pack/01_topic-file-example.md`

Read only what is listed. If a listed file is missing, stop and tell Brad. Do not search the main folder for another copy.

## 4. Sources

1. The screen is the only source in this session.
2. If the screen differs from the topic file, record what the screen shows. Do not correct the topic file.

## 5. Outputs

1. Screenshots in `13_Research_Programme/Live_Tests/Microsoft/`, named `a04-step-01.png` and so on for the Mac, and `a04-win-step-01.png` and so on for Windows.
2. `13_Research_Programme/Knowledge/Microsoft/t01-live-test-shared-plus-personal.md`: the live test summary, in the topic layout. Each claim says what was seen, names the `a04` claim it settles, and carries a Verified live label with the computer, the app version, the date and the screenshot. A test that could not run is an Unconfirmed claim with what would settle it. Its Research credits table has no rows.
3. `13_Research_Programme/Knowledge/Microsoft/INDEX.md`: add one row for the summary file.
4. `13_Research_Programme/Handoff/Results/R-L03.md`, with the filled step table copied from the script.

Create a folder if it is missing. Write no other file.

## 6. Do and do not

Do:

1. Before step 1, ask Brad to confirm the four lines in the "For Brad" list. Do not start until he does.
2. Write down the app name and version from its About screen, the macOS or Windows version, and the plan each demo account is on.
3. Follow the script in order, one step at a time. After each step: capture, check the "Pass if" line, write the result.
4. When a step fails, capture the failure, try the script's "If it fails" line once, and move on.
5. Show Brad each capture you mean to keep. Keep it only when he says it is clean.
6. If no Windows computer is ready in this sitting, say so. The claims then stay Mac only, and the Windows steps go under Open items.
7. If an account or a plan is missing, stop. Write the result file saying which, and set your row to Stopped.
8. Write what happened as plain claims: "A second folder was attached to one task, and the app read one file from each."
9. Write in NZ English. No em dashes, no emojis, and plain "1." numbers.
10. Put every date as `2026-11-20`, and every price with its currency, its billing period and whether GST is included.
11. Say what you did not check and what could go wrong. Put it in the "Not checked" part of each file and of the result file.

Do not:

1. Type a password, a payment detail or a verification code. Brad does those.
2. Open Mail, Messages, a personal browser profile or any app the script does not name.
3. Keep a capture that shows a real name, a real email address or client data. Delete it and take it again.
4. Change a setting, a plan or a billing detail that the script does not list.
5. Mark a step as passed because the documentation says it should pass. Only the screen counts.
6. Look anything up on the web to explain a result. Record what the screen shows.
7. Edit the test script or any topic file that already exists. Results go in the result file and the new summary file.
8. Edit any file this prompt does not list as an output.
9. Change an existing project file. Outside `13_Research_Programme/` nothing changes at all.

## 7. Self-check

1. Run `python3 13_Research_Programme/Tools/check_topic.py 13_Research_Programme/Knowledge/Microsoft/t01-live-test-shared-plus-personal.md` and paste the output. Rule T09 proves each screenshot file exists.
2. Count the steps in the script and the steps with a result. The two numbers must match, or the gap is listed.
3. List every PNG kept, with the step it belongs to.
4. Say for each test whether the Windows pass was done.
5. Write down Brad's "clean" for the captures, in his words.
6. Report what you checked, with the output. Do not report only that you checked.

## 8. Hand-off

1. Write `13_Research_Programme/Handoff/Results/R-L03.md` in the layout in `HANDOFF_PROTOCOL.md` section 3.
2. In `STATUS.md`, edit row L03 only: the State (Done, or Stopped), the result file name and today's date.
3. Run `git add` on each of your files by name. Commit with one sentence that says why, ending with the date. Run `git push`. Never use `git add -A` or `git add .`.
4. Run `git status --short` after the push and paste what it prints into your reply to Brad.
5. What the next session needs from this one: S10 reads the summary file and the result file to write the verdict for Microsoft.
6. Tell Brad, in plain words and in under 150 words: which tests passed and which failed, whether the Windows pass was done, and what was not tested.

## 9. Size

1. One test script. Expect one sitting of about an hour on the Mac, then the Windows steps.
2. If the script has more steps than fit, run the tests in the order written. The first tests are the ones that matter most.
3. Stop at 60 percent of the context or 90 minutes, whichever comes first. Then write the result file with what is unfinished, and set your row to Stopped. `HANDOFF_PROTOCOL.md` section 8 says how the next session carries on.

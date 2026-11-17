# S04: Screenshot pilot

**Open this folder first:** `/Users/admin/Developer/____Clarity Engine Business Setup/.claude/worktrees/chatgpt-business` (branch `claude/form-platforms-chatgpt-20261030`). Do not search the main folder first.

In plain words: find out whether Codex can click through five steps in the Claude app and save a clean picture of each one. If it cannot, Brad takes the pictures by hand from a list.

Paste into Codex. Model: GPT-6.1 Terra, effort medium.
Row in `13_Research_Programme/STATUS.md`: S04. Needs: Brad at the Mac (Brad).

**For Brad, before you start:**

1. Stay at the Mac for the whole session.
2. Close every app except ChatGPT and Claude. Close Mail, Messages and your browser.
3. When macOS asks, grant Screen Recording and Accessibility. Allow Codex to use the Claude app only.
4. Look at each picture when Codex shows it. Say "clean" only if it shows nothing of yours.

---

## 1. Model, effort and tool

1. Tool: Codex with Computer Use, which is the ChatGPT desktop app with Codex selected, running Local on this folder. Brad is at the Mac for the whole session.
2. Model and effort: GPT-6.1 Terra, medium. The plan names no fallback for this model. If it is not in the picker, stop and ask Brad.
3. Why this is the cheapest that works: The app describes Terra as the model that "excels at visual understanding and computer use". Driving an app and reading its screen is all this session does.
4. If the picker words the effort differently, pick the nearest one and say which in the result file.
5. No helper agents and no subagents. Brad has not approved them for this session.
6. Brad grants Screen Recording and Accessibility when macOS asks, and allows the Claude app only. Computer Use acts "only in the apps you allow" (plan section 1, fact 6).

## 2. Question set and what is out

This session answers:

1. Can Codex with Computer Use open the Claude desktop app, carry out five steps, and save one PNG for each step under the name it is given?
2. Which way of saving the picture works? Try in this order: Computer Use's own capture saved to a file; the macOS `screencapture` command run from the Codex terminal; Brad pressing the keys from a shot list.
3. What does Brad have to approve or do himself, and how long does one step take?
4. What makes a capture clean every time: the window size, what must be closed, and what must not be on screen?

Out of scope:

1. Testing any Claude feature. The five steps exist only to try the capture method.
2. Buying anything, changing a setting, or signing in to another account.
3. Any app other than Claude.

The five steps. They are written by what they do, not by menu name. Write down the real name of each thing as you see it.

1. Open the Claude desktop app at a new, empty chat.
2. Open the list where a person picks the model.
3. Switch from Chat to Cowork.
4. Open the place where a folder is attached, and stop at the folder picker. Point it at `~/CE_Live_Test/Ridgeline Builders/Company Library`. Make that empty folder first. It is outside the repo.
5. Type "Say hello to Ridgeline Builders in one line." and capture the answer.

A capture is clean when all of these are true:

1. Only the Claude window is in the picture.
2. No real name, email address, chat title or file name of Brad's can be read.
3. The window is the same size in every capture.
4. No notification is on screen.

If Brad's own chat history shows in a side panel, the capture is not clean. That is the finding: live tests then need a demo account or a separate Mac user account. Do not hide it by cropping unless you write the crop rule into the method.

## 3. Read first

1. `13_Research_Programme/STATUS.md`, row S04. If its State is not Ready, or a need is not met, stop and tell Brad which one. If it is clear to run, set the State to Running. `HANDOFF_PROTOCOL.md` section 8 says how a need is met.
2. `13_Research_Programme/HANDOFF_PROTOCOL.md`, sections 3, 7, 9 and 11.
3. `13_Research_Programme/PROGRAMME_PLAN.md`, section 1, facts 6, 15 and 18, and section 7, the paragraph headed "Screenshots".
4. `13_Research_Programme/Format_Reference_Pack/03_screenshot-sequence-example.md`

Read only what is listed. If a listed file is missing, stop and tell Brad. Do not search the main folder for another copy.

## 4. Sources

1. The screen is the only source. Do no web research in this session.
2. The outside facts you may rely on are plan section 1, facts 6, 15 and 18.

## 5. Outputs

1. `13_Research_Programme/Live_Tests/SCREENSHOT_METHOD.md`. Brad reads it, so it is in plain words.
2. `13_Research_Programme/Live_Tests/_Pilot/pilot-step-01.png` to `pilot-step-05.png`. Keep only the captures Brad calls clean. If none is clean, keep none and say so.
3. `13_Research_Programme/Handoff/Results/R-S04.md`

Create a folder if it is missing. Write no other file.

Parts of `SCREENSHOT_METHOD.md`, in this order:

1. Title, and one line that starts "In plain words:" saying which method won.
2. `## Before every live test`: numbered lines. What Brad sets up, one action on each line.
3. `## How a picture is taken`: the method that worked, as numbered lines, with the exact command or keys.
4. `## Rules for a clean picture`
5. `## If the agent cannot capture`: the shot list layout Brad fills by hand: step number, what to click, the file name to save as.
6. `## What was tried`: each method, what happened, and the time one step took.
7. `## Not checked`

## 6. Do and do not

Do:

1. Try the first capture method on step 1 only. Move to the next method when it fails twice.
2. Show Brad each PNG before you keep it. Keep it only when he says it is clean.
3. Record for each kept PNG its size in pixels. `sips -g pixelWidth -g pixelHeight <file>` prints it.
4. Record the Claude app version from its About screen, and the macOS version.
5. Time one step from the click to the saved file, and write it down.
6. Write in NZ English. No em dashes, no emojis, and plain "1." numbers.
7. Put every date as `2026-11-20`, and every price with its currency, its billing period and whether GST is included.
8. Say what you did not check and what could go wrong. Put it in the "Not checked" part of each file and of the result file.

Do not:

1. Type a password, a payment detail or a verification code. Brad does those.
2. Open Mail, Messages, a browser or any app other than Claude.
3. Keep or commit a capture that shows a real name, a real email address or a chat title of Brad's. Delete it.
4. Accept a macOS permission prompt that is not Screen Recording or Accessibility. Stop and ask Brad.
5. Change any setting in the Claude app.
6. Edit any file this prompt does not list as an output.
7. Change an existing project file. Outside `13_Research_Programme/` nothing changes at all.

## 7. Self-check

1. List each PNG that was kept, with its pixel size and the output of `sips`.
2. Say, for each of the four clean rules, whether every kept PNG meets it.
3. Write down Brad's answer for each PNG, in his words.
4. Re-read `SCREENSHOT_METHOD.md` against the four questions in part 2. Each must have an answer.
5. Report what you checked, with the output. Do not report only that you checked.

## 8. Hand-off

1. Write `13_Research_Programme/Handoff/Results/R-S04.md` in the layout in `HANDOFF_PROTOCOL.md` section 3.
2. In `STATUS.md`, edit row S04 only: the State (Done, or Stopped), the result file name and today's date.
3. Run `git add` on each of your files by name. Commit with one sentence that says why, ending with the date. Run `git push`. Never use `git add -A` or `git add .`.
4. Run `git status --short` after the push and paste what it prints into your reply to Brad.
5. What the next session needs from this one: the method that won, the rules for a clean picture, and the set-up Brad does before a test. L01 to L08 follow this file.
6. Tell Brad, in plain words and in under 150 words: which method won, what Brad must do before each live test, and what was not checked.

## 9. Size

1. Five steps and one short method file. This fits one session of under an hour.

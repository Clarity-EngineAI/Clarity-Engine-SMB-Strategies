# Research programme: Brad's project guide (Markdown copy)

In plain words: these are the same 77 steps as `13_Research_Programme/BRAD_PROJECT_GUIDE.html`, written out for Opus and Codex to read. Brad follows the HTML page. Nothing has been run yet.

Status: written 18 Nov 2026 from `PROGRAMME_PLAN.md`, `STATUS.md` and the 65 prompts. Models, efforts, paths and needs were read from those files by script. If this page and a prompt disagree, the prompt wins.

Project folder: `/Users/admin/Developer/____Clarity Engine Business Setup/.claude/worktrees/chatgpt-business`

## The honest total

| What | The figure |
|---|---|
| AI sessions | 56, plus 8 live tests. 65 prompt files with the FIX prompt. |
| Steps on this page | 77. Each gate and each stop is a step of its own. |
| Your time | About 30 hours. This is an estimate: 10 to 20 minutes for each step you start and check, 1 hour for each first live test, and 3 hours for each test pack. |
| Not in that figure | The Windows part of each live test, buying accounts, fix rounds, and all of Phase 2. |
| Running time | Up to 90 minutes for each of 48 sessions that run alone. One session writes to the project at a time. |
| OpenAI side | 31 Codex sessions, 8 sessions with Computer Use, 5 Deep research tasks. |
| Anthropic side | 20 Claude Code sessions: Fable 5.2 1, Opus 5.5 7, Sonnet 5.5 12. |
| Usage cost in dollars | Not checked, on either side. The plan checked seat prices only, so this page gives no dollar figure for usage. |
| Seat prices in the plan | Claude Team: 2 seats, US$25 each a month. ChatGPT Business: 2 seats, US$25 each a month. Microsoft 365 Business Standard with Copilot: 2 users, NZ$38.00 each a month on yearly billing, before tax. Google Workspace: not checked. Step 4 confirms all four before you buy. |
| Order | Stage 1: Phases 0, 1a, 1b. Stage 2: Phases 1c, 1d, 1e, 1f, then Microsoft and Google. Stage 3: the audit, then Phase 2. |

## What Brad needs

1. The ChatGPT desktop app. Codex and Deep research are both inside it.
2. Claude Code.
3. The project folder: `/Users/admin/Developer/____Clarity Engine Business Setup/.claude/worktrees/chatgpt-business`
4. A Windows computer, for the second part of each live test.
5. Two test accounts for each product. Step 4 lists them. Step 5 is where you buy them.
6. Your personal Claude plan, for Step 13.
7. Your Deep research allowance. Nobody has checked it. This plan uses five tasks.

## Rules for every step

1. Do the steps in order. One session writes to the project at a time.
2. A Deep research step may run beside another session.
3. Blocked on a step? Do the next step whose "Needs first" line is met.
4. Every paste line has one shape: Read [full path] and do exactly what it says.
5. Every session ends by telling you what it wrote and which row runs next.
6. Tick Done when the "You should see" line is true.

## The four diagrams, in words

1. **The whole sequence.** One column, top to bottom: Phase 0: set up S01 to S04: checkers, test accounts, screenshot pilot; then Phase 1a: the first question S05 to S09. Live tests L01 to L04; then Gate 1: you approve the storage pattern (after S10); then Phase 1b: the writing standard S11 to S13; then Gate D: you approve the writing standard; then Stage stop: you release Stage 2; then Phase 1c: Claude and ChatGPT S14 to S21, reviews S30 and S31; then Phase 1d: General Information S34 to S42, review S45; then Phase 1e: test packs S46, S47. Live tests L05 and L06; then Phase 1f: brand and template S50 to S52. Website early look S53; then Gates F1 and F2: you approve the brand findings, then the template; then Provider stop: you release or pause Microsoft and Google; then Microsoft and Google S22 to S29, S32, S33, S48, S49. Live tests L07 and L08; then Merge and review S43 and S44; then Stage stop: you release Stage 3; then S55: Opus audits the research; then Gate 2: you approve the Phase 2 plan; then Phase 2: build client materials and tools, from PHASE2_PLAN.md; then Clarity Engine runs on it first; then Pilot with one friendly client; then Sell. Thick borders are gates you approve. Grey boxes are stops you release.
2. **Who does what.** Fable 5.2 wrote the plan and the 65 prompts. You send one line for each job. Codex reads and quotes official pages, and Deep research reads widely and writes a report. Their topic files, result files and reports go to Claude Code. Sonnet 5.5 reviews the research and builds the test packs. Opus 5.5 writes verdicts, the standard and the audit. You approve at five gates, and each approval is a row in the decision log. Opus 5.5 then plans and runs Phase 2 with Codex.
3. **The review loop.** A task file, which is one prompt, goes out when you send one line. A session does the work and writes a result file with its checks pasted in. A second tool reviews it: Claude checks Codex, and Codex checks Claude. The review file gives one verdict. PASS: go to the next step. FIX: the FIX prompt, then a re-review, two rounds at most. FAIL, a third round, or a disagreement comes to you. Your decision is written in the decision log.
4. **Where the knowledge goes.** Codex and Claude sessions write checked topic files into five folders under Knowledge: Anthropic, OpenAI, Google, Microsoft and General Information. Deep research reports wait in the Inbox folder until Codex files them into General Information. Phase 2 builds from topics labelled Documented or better, and what it builds goes into the sixth project, Processed Work. No project holds more than 40 files.

## Phase 0: set up

### 1. Check the provider order

- Kind: Your step [Your decision]
- Time: 2 min

1. Read the order: Claude, ChatGPT, Microsoft, Google.
2. Read the stop: the plan pauses after Claude and ChatGPT (Step 53).
3. To change the order, say so in Claude Code before Step 2. It adds a new row to the decision log.

You should see: Row D001 in `13_Research_Programme/DECISION_LOG.md`. It reads your approval as covering this order.

### 2. Build the checkers

- Kind: Session S01
- Time: 10 min, then up to 90 min running
- Model and effort: GPT-6.2-Sol, medium (fallback GPT-6.1-Sol)

1. In the ChatGPT desktop app, select **Codex** from the ChatGPT dropdown.
2. Choose **Local** on the project folder. Do not choose Worktree.
3. Choose the model **GPT-6.2-Sol** and the effort **medium**. If GPT-6.2-Sol is missing, choose GPT-6.1-Sol.
4. Send the line below as your message.
5. Wait for the reply. The prompt tells it to stop within 90 minutes.

Build the two checkers, with tests. Paste into the ChatGPT desktop app, Codex:

```
Read /Users/admin/Developer/____Clarity Engine Business Setup/.claude/worktrees/chatgpt-business/13_Research_Programme/Prompts/S01_build-the-checkers.md and do exactly what it says.
```

The output lands in: `13_Research_Programme/Tools/check_topic.py`, `13_Research_Programme/Tools/check_quotes.py`, `13_Research_Programme/Tools/tests/test_check_topic.py`, `13_Research_Programme/Tools/tests/test_check_quotes.py`, `13_Research_Programme/Tools/README.md`, `13_Research_Programme/Handoff/Results/R-S01.md`

You should see: The reply names `R-S01.md`. Row S01 says Done in `13_Research_Programme/STATUS.md`.

### 3. Review the checkers

- Kind: Session S02
- Time: 10 min, then up to 90 min running
- Model and effort: Sonnet 5.5, medium
- Needs first: S01 (Step 2)

1. Open Claude Code on the project folder.
2. Choose the model **Sonnet 5.5** and the effort **medium**.
3. Send the line below as your message.
4. Wait for the reply. The prompt tells it to stop within 90 minutes.

Review the checkers and try to break them. Paste into Claude Code:

```
Read /Users/admin/Developer/____Clarity Engine Business Setup/.claude/worktrees/chatgpt-business/13_Research_Programme/Prompts/S02_review-the-checkers.md and do exactly what it says.
```

The output lands in: `13_Research_Programme/Handoff/Reviews/V-S02.md`

You should see: The reply starts with the verdict: PASS, FIX or FAIL. Row S02 says Done in `13_Research_Programme/STATUS.md`.

### 4. Plan the test accounts

- Kind: Session S03 [Your answers]
- Time: 15 min, then up to 90 min running
- Model and effort: GPT-6.2-Sol, medium (fallback GPT-6.1-Sol)
- Needs first: S01 PASS (Step 2)

1. In the ChatGPT desktop app, select **Codex** from the ChatGPT dropdown.
2. Choose **Local** on the project folder. Do not choose Worktree.
3. Choose the model **GPT-6.2-Sol** and the effort **medium**. If GPT-6.2-Sol is missing, choose GPT-6.1-Sol.
4. Send the line below as your message.
5. Answer the three questions Codex asks. They cover your plans, your Windows computer and a second email.
6. Wait for the reply. The prompt tells it to stop within 90 minutes.

Test-account plan. Paste into the ChatGPT desktop app, Codex:

```
Read /Users/admin/Developer/____Clarity Engine Business Setup/.claude/worktrees/chatgpt-business/13_Research_Programme/Prompts/S03_test-account-plan.md and do exactly what it says.
```

The output lands in: `13_Research_Programme/Live_Tests/ACCOUNTS_PLAN.md`, `13_Research_Programme/Handoff/Results/R-S03.md`

You should see: The reply lists what to buy and install, in order, with the month's total. Nothing is bought yet.

### 5. Buy the test accounts

- Kind: Your step [Costs money] [Your accounts]
- Time: Not timed. Step 4 lists the work.
- Needs first: S03 (Step 4)
- Why: No live test starts without these. While you wait, do Steps 6 to 11.

1. Open `13_Research_Programme/Live_Tests/ACCOUNTS_PLAN.md`.
2. Read the part headed "What Brad buys, in order".
3. Buy each account in that order: an owner and one staff member.
4. Install each app the list names.
5. Get a Windows computer ready for the second part of each test.

You should see: You can sign in as the owner and as the staff member in each product.

### 6. Run the screenshot pilot

- Kind: Session S04 [Stay at the Mac]
- Time: Under 1 hour, at the Mac
- Model and effort: GPT-6.1 Terra, medium
- Needs first: Brad at the Mac (you say so in the chat)

1. Close every app except ChatGPT and Claude.
2. In the ChatGPT desktop app, select **Codex** from the ChatGPT dropdown.
3. Choose **Local**, the model **GPT-6.1 Terra** and the effort **medium**.
4. Send the line below as your message.
5. When macOS asks, allow **Screen Recording** and **Accessibility**. Allow Codex to use the Claude app only.
6. Look at each picture Codex shows you. Say "clean" only if it shows nothing of yours.
7. Stay at the Mac until the session ends.

Screenshot pilot. Paste into the ChatGPT desktop app, Codex:

```
Read /Users/admin/Developer/____Clarity Engine Business Setup/.claude/worktrees/chatgpt-business/13_Research_Programme/Prompts/S04_screenshot-pilot.md and do exactly what it says.
```

The output lands in: `13_Research_Programme/Live_Tests/SCREENSHOT_METHOD.md`, `13_Research_Programme/Live_Tests/_Pilot/pilot-step-01.png`, `13_Research_Programme/Handoff/Results/R-S04.md`

You should see: The reply names the method that won. `13_Research_Programme/Live_Tests/SCREENSHOT_METHOD.md` lists your set-up before each live test.

## Phase 1a: the first question

### 7. Answer the first question: Anthropic

- Kind: Session S05
- Time: 10 min, then up to 90 min running
- Model and effort: GPT-6.2-Sol, high (fallback GPT-6.1-Sol)
- Needs first: S01 PASS (Step 2)

1. In the ChatGPT desktop app, select **Codex** from the ChatGPT dropdown.
2. Choose **Local** on the project folder. Do not choose Worktree.
3. Choose the model **GPT-6.2-Sol** and the effort **high**. If GPT-6.2-Sol is missing, choose GPT-6.1-Sol.
4. Send the line below as your message.
5. Wait for the reply. The prompt tells it to stop within 90 minutes.

First question, Anthropic. Paste into the ChatGPT desktop app, Codex:

```
Read /Users/admin/Developer/____Clarity Engine Business Setup/.claude/worktrees/chatgpt-business/13_Research_Programme/Prompts/S05_first-question-anthropic.md and do exactly what it says.
```

The output lands in: `13_Research_Programme/Knowledge/Anthropic/a04-shared-plus-personal.md`, `13_Research_Programme/Live_Tests/Anthropic/T-a04-shared-plus-personal.md`, `13_Research_Programme/Handoff/Results/R-S05.md`

You should see: The reply names `R-S05.md`. Row S05 says Done in `13_Research_Programme/STATUS.md`.

### 8. Answer the first question: OpenAI

- Kind: Session S06
- Time: 10 min, then up to 90 min running
- Model and effort: GPT-6.2-Sol, high (fallback GPT-6.1-Sol)
- Needs first: S01 PASS (Step 2)

1. In the ChatGPT desktop app, select **Codex** from the ChatGPT dropdown.
2. Choose **Local** on the project folder. Do not choose Worktree.
3. Choose the model **GPT-6.2-Sol** and the effort **high**. If GPT-6.2-Sol is missing, choose GPT-6.1-Sol.
4. Send the line below as your message.
5. Wait for the reply. The prompt tells it to stop within 90 minutes.

First question, OpenAI. Paste into the ChatGPT desktop app, Codex:

```
Read /Users/admin/Developer/____Clarity Engine Business Setup/.claude/worktrees/chatgpt-business/13_Research_Programme/Prompts/S06_first-question-openai.md and do exactly what it says.
```

The output lands in: `13_Research_Programme/Knowledge/OpenAI/a04-shared-plus-personal.md`, `13_Research_Programme/Live_Tests/OpenAI/T-a04-shared-plus-personal.md`, `13_Research_Programme/Handoff/Results/R-S06.md`

You should see: The reply names `R-S06.md`. Row S06 says Done in `13_Research_Programme/STATUS.md`.

### 9. Answer the first question: Microsoft

- Kind: Session S07
- Time: 10 min, then up to 90 min running
- Model and effort: GPT-6.2-Sol, high (fallback GPT-6.1-Sol)
- Needs first: S01 PASS (Step 2)

1. In the ChatGPT desktop app, select **Codex** from the ChatGPT dropdown.
2. Choose **Local** on the project folder. Do not choose Worktree.
3. Choose the model **GPT-6.2-Sol** and the effort **high**. If GPT-6.2-Sol is missing, choose GPT-6.1-Sol.
4. Send the line below as your message.
5. Wait for the reply. The prompt tells it to stop within 90 minutes.

First question, Microsoft. Paste into the ChatGPT desktop app, Codex:

```
Read /Users/admin/Developer/____Clarity Engine Business Setup/.claude/worktrees/chatgpt-business/13_Research_Programme/Prompts/S07_first-question-microsoft.md and do exactly what it says.
```

The output lands in: `13_Research_Programme/Knowledge/Microsoft/a04-shared-plus-personal.md`, `13_Research_Programme/Live_Tests/Microsoft/T-a04-shared-plus-personal.md`, `13_Research_Programme/Handoff/Results/R-S07.md`

You should see: The reply names `R-S07.md`. Row S07 says Done in `13_Research_Programme/STATUS.md`.

### 10. Answer the first question: Google

- Kind: Session S08
- Time: 10 min, then up to 90 min running
- Model and effort: GPT-6.2-Sol, high (fallback GPT-6.1-Sol)
- Needs first: S01 PASS (Step 2)

1. In the ChatGPT desktop app, select **Codex** from the ChatGPT dropdown.
2. Choose **Local** on the project folder. Do not choose Worktree.
3. Choose the model **GPT-6.2-Sol** and the effort **high**. If GPT-6.2-Sol is missing, choose GPT-6.1-Sol.
4. Send the line below as your message.
5. Wait for the reply. The prompt tells it to stop within 90 minutes.

First question, Google. Paste into the ChatGPT desktop app, Codex:

```
Read /Users/admin/Developer/____Clarity Engine Business Setup/.claude/worktrees/chatgpt-business/13_Research_Programme/Prompts/S08_first-question-google.md and do exactly what it says.
```

The output lands in: `13_Research_Programme/Knowledge/Google/a04-shared-plus-personal.md`, `13_Research_Programme/Live_Tests/Google/T-a04-shared-plus-personal.md`, `13_Research_Programme/Handoff/Results/R-S08.md`

You should see: The reply names `R-S08.md`. Row S08 says Done in `13_Research_Programme/STATUS.md`.

### 11. Review the four answers

- Kind: Session S09 [Your decision]
- Time: 10 min, then up to 90 min running
- Model and effort: Sonnet 5.5, high
- Needs first: S05 (Step 7), S06 (Step 8), S07 (Step 9), S08 (Step 10)

1. Open Claude Code on the project folder.
2. Choose the model **Sonnet 5.5** and the effort **high**.
3. Send the line below as your message.
4. Wait for the reply. The prompt tells it to stop within 90 minutes.
5. Reply "Confirmed" to the recommendation on Codex's role, or name your change.

Review the first question, all four providers. Paste into Claude Code:

```
Read /Users/admin/Developer/____Clarity Engine Business Setup/.claude/worktrees/chatgpt-business/13_Research_Programme/Prompts/S09_review-the-first-question.md and do exactly what it says.
```

The output lands in: `13_Research_Programme/Handoff/Reviews/V-S09.md`

You should see: The reply starts with the verdict: PASS, FIX or FAIL. Row S09 says Done in `13_Research_Programme/STATUS.md`.

### 12. Run the live test: Claude

- Kind: Live test L01 [Your accounts] [Stay at the computer] [Windows computer]
- Time: About 1 hour on the Mac, then Windows
- Model and effort: GPT-6.1 Terra, medium
- Needs first: S03 (Step 4), S04 (Step 6), S05 PASS (Step 7), Claude test accounts (you say so in the chat)

1. Do each line under "Before every live test" in `13_Research_Programme/Live_Tests/SCREENSHOT_METHOD.md`.
2. Sign in to both demo accounts yourself: owner and staff member. The AI never types a password.
3. Close every app the test does not use.
4. In the ChatGPT desktop app, select **Codex** from the ChatGPT dropdown.
5. Choose **Local**, the model **GPT-6.1 Terra** and the effort **medium**.
6. Send the line below as your message.
7. Stay at the Mac. Do the Windows steps when the session asks.

Live test, Claude Desktop and Cowork. Paste into the ChatGPT desktop app, Codex:

```
Read /Users/admin/Developer/____Clarity Engine Business Setup/.claude/worktrees/chatgpt-business/13_Research_Programme/Prompts/L01_live-test-claude.md and do exactly what it says.
```

The output lands in: `13_Research_Programme/Live_Tests/Anthropic/`, `13_Research_Programme/Knowledge/Anthropic/t01-live-test-shared-plus-personal.md`, `13_Research_Programme/Handoff/Results/R-L01.md`

You should see: The reply lists which tests passed and which failed. Screenshots sit in `13_Research_Programme/Live_Tests/Anthropic/`.

### 13. Run the live test: ChatGPT

- Kind: Live test L02 [Your accounts] [Stay at the computer] [Windows computer]
- Time: About 1 hour on the Mac, then Windows
- Model and effort: Sonnet 5.5, medium
- Needs first: S03 (Step 4), S04 (Step 6), S06 PASS (Step 8), ChatGPT test accounts (you say so in the chat)
- Why: This test runs in Claude Code, not Codex. Codex's Computer Use lives inside the ChatGPT app being tested.

1. Do each line under "Before every live test" in `13_Research_Programme/Live_Tests/SCREENSHOT_METHOD.md`.
2. Sign in to both demo accounts yourself: owner and staff member. The AI never types a password.
3. Close every app the test does not use.
4. Open Claude Code on the project folder, on your personal plan. Claude's computer use is not on Team plans.
5. Choose the model **Sonnet 5.5** and the effort **medium**.
6. Send the line below as your message.
7. If Claude cannot click, click each step yourself. It gives you one step at a time.

Live test, ChatGPT desktop. Paste into Claude Code:

```
Read /Users/admin/Developer/____Clarity Engine Business Setup/.claude/worktrees/chatgpt-business/13_Research_Programme/Prompts/L02_live-test-chatgpt.md and do exactly what it says.
```

The output lands in: `13_Research_Programme/Live_Tests/OpenAI/`, `13_Research_Programme/Knowledge/OpenAI/t01-live-test-shared-plus-personal.md`, `13_Research_Programme/Handoff/Results/R-L02.md`

You should see: The reply lists which tests passed and which failed. Screenshots sit in `13_Research_Programme/Live_Tests/OpenAI/`.

### 14. Run the live test: Copilot

- Kind: Live test L03 [Your accounts] [Stay at the computer] [Windows computer]
- Time: About 1 hour on the Mac, then Windows
- Model and effort: GPT-6.1 Terra, medium
- Needs first: S03 (Step 4), S04 (Step 6), S07 PASS (Step 9), Microsoft test accounts (you say so in the chat)

1. Do each line under "Before every live test" in `13_Research_Programme/Live_Tests/SCREENSHOT_METHOD.md`.
2. Sign in to both demo accounts yourself: owner and staff member. The AI never types a password.
3. Close every app the test does not use.
4. In the ChatGPT desktop app, select **Codex** from the ChatGPT dropdown.
5. Choose **Local**, the model **GPT-6.1 Terra** and the effort **medium**.
6. Send the line below as your message.
7. Stay at the Mac. Do the Windows steps when the session asks.

Live test, Microsoft 365 Copilot. Paste into the ChatGPT desktop app, Codex:

```
Read /Users/admin/Developer/____Clarity Engine Business Setup/.claude/worktrees/chatgpt-business/13_Research_Programme/Prompts/L03_live-test-copilot.md and do exactly what it says.
```

The output lands in: `13_Research_Programme/Live_Tests/Microsoft/`, `13_Research_Programme/Knowledge/Microsoft/t01-live-test-shared-plus-personal.md`, `13_Research_Programme/Handoff/Results/R-L03.md`

You should see: The reply lists which tests passed and which failed. Screenshots sit in `13_Research_Programme/Live_Tests/Microsoft/`.

### 15. Run the live test: Gemini

- Kind: Live test L04 [Your accounts] [Stay at the computer] [Windows computer]
- Time: About 1 hour on the Mac, then Windows
- Model and effort: GPT-6.1 Terra, medium
- Needs first: S03 (Step 4), S04 (Step 6), S08 PASS (Step 10), Google test accounts (you say so in the chat)

1. Do each line under "Before every live test" in `13_Research_Programme/Live_Tests/SCREENSHOT_METHOD.md`.
2. Sign in to both demo accounts yourself: owner and staff member. The AI never types a password.
3. Close every app the test does not use.
4. In the ChatGPT desktop app, select **Codex** from the ChatGPT dropdown.
5. Choose **Local**, the model **GPT-6.1 Terra** and the effort **medium**.
6. Send the line below as your message.
7. Stay at the Mac. Do the Windows steps when the session asks.

Live test, Gemini and Google Drive. Paste into the ChatGPT desktop app, Codex:

```
Read /Users/admin/Developer/____Clarity Engine Business Setup/.claude/worktrees/chatgpt-business/13_Research_Programme/Prompts/L04_live-test-gemini.md and do exactly what it says.
```

The output lands in: `13_Research_Programme/Live_Tests/Google/`, `13_Research_Programme/Knowledge/Google/t01-live-test-shared-plus-personal.md`, `13_Research_Programme/Handoff/Results/R-L04.md`

You should see: The reply lists which tests passed and which failed. Screenshots sit in `13_Research_Programme/Live_Tests/Google/`.

### 16. Write the storage verdict

- Kind: Session S10
- Time: 10 min, then up to 90 min running
- Model and effort: Opus 5.5, high
- Needs first: L01 (Step 12), L02 (Step 13), L03 (Step 14), L04 (Step 15) (each Done or Stopped)

1. Open Claude Code on the project folder.
2. Choose the model **Opus 5.5** and the effort **high**.
3. Send the line below as your message.
4. Wait for the reply. The prompt tells it to stop within 90 minutes.

Verdict on the storage pattern, provider by provider (Gate 1). Paste into Claude Code:

```
Read /Users/admin/Developer/____Clarity Engine Business Setup/.claude/worktrees/chatgpt-business/13_Research_Programme/Prompts/S10_storage-pattern-verdict.md and do exactly what it says.
```

The output lands in: `13_Research_Programme/Knowledge/General_Information/x01-storage-pattern-verdict.md`, `13_Research_Programme/Handoff/Results/R-S10.md`

You should see: The reply asks you to confirm the recommended path. Row S10 says Done in `13_Research_Programme/STATUS.md`.

### 17. Approve the storage pattern

- Kind: Gate 1 [Your decision]
- Time: 20 min
- Needs first: S10 (Step 16)

1. Read "Decisions for Brad" in `13_Research_Programme/Knowledge/General_Information/x01-storage-pattern-verdict.md`.
2. In the same chat, reply "Confirmed" or name your changes.
3. If you asked for changes, read the new version. Reply again.

The output lands in: `13_Research_Programme/DECISION_LOG.md`

You should see: A new row for Gate 1 in `13_Research_Programme/DECISION_LOG.md`, holding your exact words.

## Phase 1b: the writing standard

### 18. Research the writing standard

- Kind: Session S11 [Your Deep research allowance]
- Time: 15 min, then it runs alone
- Model and effort: the default
- Why: This step may run beside another session. It cannot write to the project folder.

1. In ChatGPT, read your Deep research counter. This plan uses five tasks: Steps 18, 33, 34, 35, 36.
2. Choose **Deep research**.
3. Attach the prompt file: `/Users/admin/Developer/____Clarity Engine Business Setup/.claude/worktrees/chatgpt-business/13_Research_Programme/Prompts/S11_writing-standard-research.md`.
4. Attach three more files: `00_Governance/WRITING_RULES.md`, `00_Governance/USER_GUIDE_FORMAT.md` and `11_Training_and_Adoption/Field_Guide/DIRECTION_NOTE.md`.
5. Send the line below as your message.
6. If a plan shows first, check it covers the prompt's part 2.
7. Save the whole report as `S11-report` in `13_Research_Programme/Knowledge/_Inbox/`. Make the folder if it is missing.

Writing standard: research the evidence. Paste into ChatGPT, with Deep research chosen:

```
Read the attached file S11_writing-standard-research.md and do exactly what it says.
```

The output lands in: `13_Research_Programme/Knowledge/_Inbox/S11-report`

You should see: A file named `S11-report` in `13_Research_Programme/Knowledge/_Inbox/`, with its table of sources. Markdown, if the export offers it.

### 19. Write the writing standard

- Kind: Session S12
- Time: 10 min, then up to 90 min running
- Model and effort: Opus 5.5, xhigh
- Needs first: S01 PASS (Step 2), S11 (Step 18) report saved in `Knowledge/_Inbox/` (you say so in the chat)

1. Open Claude Code on the project folder.
2. Choose the model **Opus 5.5** and the effort **xhigh**.
3. Send the line below as your message.
4. Wait for the reply. The prompt tells it to stop within 90 minutes.

Write CE's Instructional Writing Standard. Paste into Claude Code:

```
Read /Users/admin/Developer/____Clarity Engine Business Setup/.claude/worktrees/chatgpt-business/13_Research_Programme/Prompts/S12_write-the-writing-standard.md and do exactly what it says.
```

The output lands in: `13_Research_Programme/Knowledge/General_Information/d01-instructional-writing-standard.md`, `13_Research_Programme/Knowledge/General_Information/d02-do-and-dont-pairs.md`, `13_Research_Programme/Knowledge/General_Information/d03-mechanical-check-specification.md`, `13_Research_Programme/Knowledge/General_Information/d04-self-check-block.md`, `13_Research_Programme/Handoff/Results/R-S12.md`

You should see: The reply names `R-S12.md`. Row S12 says Done in `13_Research_Programme/STATUS.md`.

### 20. Review the writing standard

- Kind: Session S13
- Time: 10 min, then up to 90 min running
- Model and effort: GPT-6.2-Astra, high (fallback GPT-6-Astra)
- Needs first: S12 (Step 19)

1. In the ChatGPT desktop app, select **Codex** from the ChatGPT dropdown.
2. Choose **Local** on the project folder. Do not choose Worktree.
3. Choose the model **GPT-6.2-Astra** and the effort **high**. If GPT-6.2-Astra is missing, choose GPT-6-Astra.
4. Send the line below as your message.
5. Wait for the reply. The prompt tells it to stop within 90 minutes.

Review the writing standard (Gate D). Paste into the ChatGPT desktop app, Codex:

```
Read /Users/admin/Developer/____Clarity Engine Business Setup/.claude/worktrees/chatgpt-business/13_Research_Programme/Prompts/S13_review-the-writing-standard.md and do exactly what it says.
```

The output lands in: `13_Research_Programme/Handoff/Reviews/V-S13.md`

You should see: The reply asks you to confirm the recommended path. Row S13 says Done in `13_Research_Programme/STATUS.md`.

### 21. Approve the writing standard

- Kind: Gate D [Your decision]
- Time: 20 min
- Needs first: S13 (Step 20)

1. Read "Decisions for Brad" in `13_Research_Programme/Knowledge/General_Information/d01-instructional-writing-standard.md`.
2. Read the verdict in `13_Research_Programme/Handoff/Reviews/V-S13.md`.
3. In the same chat, reply "Confirmed" or name your changes.
4. If you asked for changes, read the new version. Reply again.

The output lands in: `13_Research_Programme/DECISION_LOG.md`

You should see: A new row for Gate D in `13_Research_Programme/DECISION_LOG.md`, holding your exact words.

### 22. Release Stage 2

- Kind: Stage stop [Your decision]
- Time: 15 min
- Needs first: Gate 1 (Step 17), Gate D (Step 21)

1. Open `13_Research_Programme/STATUS.md`. Check every Stage 1 row says Done.
2. Read the recommendation on Codex's role in `13_Research_Programme/Handoff/Reviews/V-S09.md`.
3. Open Claude Code on the project folder. Any model does this job.
4. Send the line below as your message.

Release the next rows. Paste into Claude Code:

```
I have reviewed Stage 1 and I release Stage 2. Read /Users/admin/Developer/____Clarity Engine Business Setup/.claude/worktrees/chatgpt-business/13_Research_Programme/HANDOFF_PROTOCOL.md section 8 and do what it says for a stage release: add a row to DECISION_LOG.md with my words, and change the rows under the heading "Stage 2: Phases 1c to 1f, the first two providers and the shared work" in STATUS.md from Waiting to Ready. Leave the Microsoft and Google rows and the Stage 3 rows as Waiting. Commit both files by name and push.
```

The output lands in: `13_Research_Programme/DECISION_LOG.md`, `13_Research_Programme/STATUS.md`

You should see: The 30 rows under that heading say Ready in `13_Research_Programme/STATUS.md`. `13_Research_Programme/DECISION_LOG.md` has a new row.

## Phase 1c: Claude and ChatGPT tracks

### 23. Research Anthropic plans and limits

- Kind: Session S14
- Time: 10 min, then up to 90 min running
- Model and effort: GPT-6.2-Sol, high (fallback GPT-6.1-Sol)
- Needs first: Gate 1 (Step 17)

1. In the ChatGPT desktop app, select **Codex** from the ChatGPT dropdown.
2. Choose **Local** on the project folder. Do not choose Worktree.
3. Choose the model **GPT-6.2-Sol** and the effort **high**. If GPT-6.2-Sol is missing, choose GPT-6.1-Sol.
4. Send the line below as your message.
5. Wait for the reply. The prompt tells it to stop within 90 minutes.

Anthropic track, part 1: plans, desktop app, limits. Paste into the ChatGPT desktop app, Codex:

```
Read /Users/admin/Developer/____Clarity Engine Business Setup/.claude/worktrees/chatgpt-business/13_Research_Programme/Prompts/S14_anthropic-plans-app-limits.md and do exactly what it says.
```

The output lands in: `13_Research_Programme/Knowledge/Anthropic/a01-plans-and-prices.md`, `13_Research_Programme/Knowledge/Anthropic/a02-desktop-app.md`, `13_Research_Programme/Knowledge/Anthropic/a10-limits.md`, `13_Research_Programme/Handoff/Results/R-S14.md`

You should see: The reply names `R-S14.md`. Row S14 says Done in `13_Research_Programme/STATUS.md`.

### 24. Research Anthropic storage and teams

- Kind: Session S15
- Time: 10 min, then up to 90 min running
- Model and effort: GPT-6.2-Sol, high (fallback GPT-6.1-Sol)
- Needs first: S14 (Step 23)

1. In the ChatGPT desktop app, select **Codex** from the ChatGPT dropdown.
2. Choose **Local** on the project folder. Do not choose Worktree.
3. Choose the model **GPT-6.2-Sol** and the effort **high**. If GPT-6.2-Sol is missing, choose GPT-6.1-Sol.
4. Send the line below as your message.
5. Wait for the reply. The prompt tells it to stop within 90 minutes.

Anthropic track, part 2: storage, team set-up, instructions and memory. Paste into the ChatGPT desktop app, Codex:

```
Read /Users/admin/Developer/____Clarity Engine Business Setup/.claude/worktrees/chatgpt-business/13_Research_Programme/Prompts/S15_anthropic-storage-team-instructions.md and do exactly what it says.
```

The output lands in: `13_Research_Programme/Knowledge/Anthropic/a03-storage.md`, `13_Research_Programme/Knowledge/Anthropic/a05-team-set-up.md`, `13_Research_Programme/Knowledge/Anthropic/a06-instructions-and-memory.md`, `13_Research_Programme/Handoff/Results/R-S15.md`

You should see: The reply names `R-S15.md`. Row S15 says Done in `13_Research_Programme/STATUS.md`.

### 25. Research Anthropic skills and agents

- Kind: Session S16
- Time: 10 min, then up to 90 min running
- Model and effort: GPT-6.2-Sol, high (fallback GPT-6.1-Sol)
- Needs first: S15 (Step 24)

1. In the ChatGPT desktop app, select **Codex** from the ChatGPT dropdown.
2. Choose **Local** on the project folder. Do not choose Worktree.
3. Choose the model **GPT-6.2-Sol** and the effort **high**. If GPT-6.2-Sol is missing, choose GPT-6.1-Sol.
4. Send the line below as your message.
5. Wait for the reply. The prompt tells it to stop within 90 minutes.

Anthropic track, part 3: skills, automations, connectors, agents. Paste into the ChatGPT desktop app, Codex:

```
Read /Users/admin/Developer/____Clarity Engine Business Setup/.claude/worktrees/chatgpt-business/13_Research_Programme/Prompts/S16_anthropic-skills-connectors-agents.md and do exactly what it says.
```

The output lands in: `13_Research_Programme/Knowledge/Anthropic/a07-skills-automations-connectors.md`, `13_Research_Programme/Knowledge/Anthropic/a08-agents.md`, `13_Research_Programme/Handoff/Results/R-S16.md`

You should see: The reply names `R-S16.md`. Row S16 says Done in `13_Research_Programme/STATUS.md`.

### 26. Research Anthropic privacy and roadmap

- Kind: Session S17
- Time: 10 min, then up to 90 min running
- Model and effort: GPT-6.2-Sol, high (fallback GPT-6.1-Sol)
- Needs first: S16 (Step 25)

1. In the ChatGPT desktop app, select **Codex** from the ChatGPT dropdown.
2. Choose **Local** on the project folder. Do not choose Worktree.
3. Choose the model **GPT-6.2-Sol** and the effort **high**. If GPT-6.2-Sol is missing, choose GPT-6.1-Sol.
4. Send the line below as your message.
5. Wait for the reply. The prompt tells it to stop within 90 minutes.

Anthropic track, part 4: privacy, known failures, roadmap. Paste into the ChatGPT desktop app, Codex:

```
Read /Users/admin/Developer/____Clarity Engine Business Setup/.claude/worktrees/chatgpt-business/13_Research_Programme/Prompts/S17_anthropic-privacy-failures-roadmap.md and do exactly what it says.
```

The output lands in: `13_Research_Programme/Knowledge/Anthropic/a09-privacy-and-security.md`, `13_Research_Programme/Knowledge/Anthropic/a11-known-failures.md`, `13_Research_Programme/Knowledge/Anthropic/a12-roadmap.md`, `13_Research_Programme/Handoff/Results/R-S17.md`

You should see: The reply names `R-S17.md`. Row S17 says Done in `13_Research_Programme/STATUS.md`.

### 27. Research OpenAI plans and limits

- Kind: Session S18
- Time: 10 min, then up to 90 min running
- Model and effort: GPT-6.2-Sol, high (fallback GPT-6.1-Sol)
- Needs first: Gate 1 (Step 17)

1. In the ChatGPT desktop app, select **Codex** from the ChatGPT dropdown.
2. Choose **Local** on the project folder. Do not choose Worktree.
3. Choose the model **GPT-6.2-Sol** and the effort **high**. If GPT-6.2-Sol is missing, choose GPT-6.1-Sol.
4. Send the line below as your message.
5. Wait for the reply. The prompt tells it to stop within 90 minutes.

OpenAI track, part 1: plans, desktop app, limits. Paste into the ChatGPT desktop app, Codex:

```
Read /Users/admin/Developer/____Clarity Engine Business Setup/.claude/worktrees/chatgpt-business/13_Research_Programme/Prompts/S18_openai-plans-app-limits.md and do exactly what it says.
```

The output lands in: `13_Research_Programme/Knowledge/OpenAI/a01-plans-and-prices.md`, `13_Research_Programme/Knowledge/OpenAI/a02-desktop-app.md`, `13_Research_Programme/Knowledge/OpenAI/a10-limits.md`, `13_Research_Programme/Handoff/Results/R-S18.md`

You should see: The reply names `R-S18.md`. Row S18 says Done in `13_Research_Programme/STATUS.md`.

### 28. Research OpenAI storage and teams

- Kind: Session S19
- Time: 10 min, then up to 90 min running
- Model and effort: GPT-6.2-Sol, high (fallback GPT-6.1-Sol)
- Needs first: S18 (Step 27)

1. In the ChatGPT desktop app, select **Codex** from the ChatGPT dropdown.
2. Choose **Local** on the project folder. Do not choose Worktree.
3. Choose the model **GPT-6.2-Sol** and the effort **high**. If GPT-6.2-Sol is missing, choose GPT-6.1-Sol.
4. Send the line below as your message.
5. Wait for the reply. The prompt tells it to stop within 90 minutes.

OpenAI track, part 2: storage, team set-up, instructions and memory. Paste into the ChatGPT desktop app, Codex:

```
Read /Users/admin/Developer/____Clarity Engine Business Setup/.claude/worktrees/chatgpt-business/13_Research_Programme/Prompts/S19_openai-storage-team-instructions.md and do exactly what it says.
```

The output lands in: `13_Research_Programme/Knowledge/OpenAI/a03-storage.md`, `13_Research_Programme/Knowledge/OpenAI/a05-team-set-up.md`, `13_Research_Programme/Knowledge/OpenAI/a06-instructions-and-memory.md`, `13_Research_Programme/Handoff/Results/R-S19.md`

You should see: The reply names `R-S19.md`. Row S19 says Done in `13_Research_Programme/STATUS.md`.

### 29. Research OpenAI skills and agents

- Kind: Session S20
- Time: 10 min, then up to 90 min running
- Model and effort: GPT-6.2-Sol, high (fallback GPT-6.1-Sol)
- Needs first: S19 (Step 28)

1. In the ChatGPT desktop app, select **Codex** from the ChatGPT dropdown.
2. Choose **Local** on the project folder. Do not choose Worktree.
3. Choose the model **GPT-6.2-Sol** and the effort **high**. If GPT-6.2-Sol is missing, choose GPT-6.1-Sol.
4. Send the line below as your message.
5. Wait for the reply. The prompt tells it to stop within 90 minutes.

OpenAI track, part 3: skills, automations, connectors, agents. Paste into the ChatGPT desktop app, Codex:

```
Read /Users/admin/Developer/____Clarity Engine Business Setup/.claude/worktrees/chatgpt-business/13_Research_Programme/Prompts/S20_openai-skills-connectors-agents.md and do exactly what it says.
```

The output lands in: `13_Research_Programme/Knowledge/OpenAI/a07-skills-automations-connectors.md`, `13_Research_Programme/Knowledge/OpenAI/a08-agents.md`, `13_Research_Programme/Handoff/Results/R-S20.md`

You should see: The reply names `R-S20.md`. Row S20 says Done in `13_Research_Programme/STATUS.md`.

### 30. Research OpenAI privacy and roadmap

- Kind: Session S21
- Time: 10 min, then up to 90 min running
- Model and effort: GPT-6.2-Sol, high (fallback GPT-6.1-Sol)
- Needs first: S20 (Step 29)

1. In the ChatGPT desktop app, select **Codex** from the ChatGPT dropdown.
2. Choose **Local** on the project folder. Do not choose Worktree.
3. Choose the model **GPT-6.2-Sol** and the effort **high**. If GPT-6.2-Sol is missing, choose GPT-6.1-Sol.
4. Send the line below as your message.
5. Wait for the reply. The prompt tells it to stop within 90 minutes.

OpenAI track, part 4: privacy, known failures, roadmap. Paste into the ChatGPT desktop app, Codex:

```
Read /Users/admin/Developer/____Clarity Engine Business Setup/.claude/worktrees/chatgpt-business/13_Research_Programme/Prompts/S21_openai-privacy-failures-roadmap.md and do exactly what it says.
```

The output lands in: `13_Research_Programme/Knowledge/OpenAI/a09-privacy-and-security.md`, `13_Research_Programme/Knowledge/OpenAI/a11-known-failures.md`, `13_Research_Programme/Knowledge/OpenAI/a12-roadmap.md`, `13_Research_Programme/Handoff/Results/R-S21.md`

You should see: The reply names `R-S21.md`. Row S21 says Done in `13_Research_Programme/STATUS.md`.

### 31. Review the Anthropic track

- Kind: Session S30
- Time: 10 min, then up to 90 min running
- Model and effort: Sonnet 5.5, high
- Needs first: S14 (Step 23), S15 (Step 24), S16 (Step 25), S17 (Step 26)

1. Open Claude Code on the project folder.
2. Choose the model **Sonnet 5.5** and the effort **high**.
3. Send the line below as your message.
4. Wait for the reply. The prompt tells it to stop within 90 minutes.

Review the Anthropic track. Paste into Claude Code:

```
Read /Users/admin/Developer/____Clarity Engine Business Setup/.claude/worktrees/chatgpt-business/13_Research_Programme/Prompts/S30_review-anthropic-track.md and do exactly what it says.
```

The output lands in: `13_Research_Programme/Handoff/Reviews/V-S30.md`

You should see: The reply starts with the verdict: PASS, FIX or FAIL. Row S30 says Done in `13_Research_Programme/STATUS.md`.

### 32. Review the OpenAI track

- Kind: Session S31
- Time: 10 min, then up to 90 min running
- Model and effort: Sonnet 5.5, high
- Needs first: S18 (Step 27), S19 (Step 28), S20 (Step 29), S21 (Step 30)

1. Open Claude Code on the project folder.
2. Choose the model **Sonnet 5.5** and the effort **high**.
3. Send the line below as your message.
4. Wait for the reply. The prompt tells it to stop within 90 minutes.

Review the OpenAI track. Paste into Claude Code:

```
Read /Users/admin/Developer/____Clarity Engine Business Setup/.claude/worktrees/chatgpt-business/13_Research_Programme/Prompts/S31_review-openai-track.md and do exactly what it says.
```

The output lands in: `13_Research_Programme/Handoff/Reviews/V-S31.md`

You should see: The reply starts with the verdict: PASS, FIX or FAIL. Row S31 says Done in `13_Research_Programme/STATUS.md`.

## Phase 1d: General Information

### 33. Research proven workflows

- Kind: Session S34 [Your Deep research allowance]
- Time: 15 min, then it runs alone
- Model and effort: the default
- Needs first: Gate D (Step 21)
- Why: This step may run beside another session. It cannot write to the project folder.

1. In ChatGPT, read your Deep research counter. This plan uses five tasks: Steps 18, 33, 34, 35, 36.
2. Choose **Deep research**.
3. Attach the prompt file: `/Users/admin/Developer/____Clarity Engine Business Setup/.claude/worktrees/chatgpt-business/13_Research_Programme/Prompts/S34_research-workflows-themes-direction.md`.
4. Send the line below as your message.
5. If a plan shows first, check it covers the prompt's part 2.
6. Save the whole report as `S34-report` in `13_Research_Programme/Knowledge/_Inbox/`. Make the folder if it is missing.

Deep research: proven workflows, common themes, where the tools are heading. Paste into ChatGPT, with Deep research chosen:

```
Read the attached file S34_research-workflows-themes-direction.md and do exactly what it says.
```

The output lands in: `13_Research_Programme/Knowledge/_Inbox/S34-report`

You should see: A file named `S34-report` in `13_Research_Programme/Knowledge/_Inbox/`, with its table of sources. Markdown, if the export offers it.

### 34. Research teaching and media

- Kind: Session S35 [Your Deep research allowance]
- Time: 15 min, then it runs alone
- Model and effort: the default
- Needs first: Gate D (Step 21)
- Why: This step may run beside another session. It cannot write to the project folder.

1. In ChatGPT, read your Deep research counter. This plan uses five tasks: Steps 18, 33, 34, 35, 36.
2. Choose **Deep research**.
3. Attach the prompt file: `/Users/admin/Developer/____Clarity Engine Business Setup/.claude/worktrees/chatgpt-business/13_Research_Programme/Prompts/S35_research-teaching-and-media.md`.
4. Send the line below as your message.
5. If a plan shows first, check it covers the prompt's part 2.
6. Save the whole report as `S35-report` in `13_Research_Programme/Knowledge/_Inbox/`. Make the folder if it is missing.

Deep research: teaching adults AI, and which media to use. Paste into ChatGPT, with Deep research chosen:

```
Read the attached file S35_research-teaching-and-media.md and do exactly what it says.
```

The output lands in: `13_Research_Programme/Knowledge/_Inbox/S35-report`

You should see: A file named `S35-report` in `13_Research_Programme/Knowledge/_Inbox/`, with its table of sources. Markdown, if the export offers it.

### 35. Research NZ rates and income

- Kind: Session S36 [Your Deep research allowance]
- Time: 15 min, then it runs alone
- Model and effort: the default
- Needs first: Gate D (Step 21)
- Why: This step may run beside another session. It cannot write to the project folder.

1. In ChatGPT, read your Deep research counter. This plan uses five tasks: Steps 18, 33, 34, 35, 36.
2. Choose **Deep research**.
3. Attach the prompt file: `/Users/admin/Developer/____Clarity Engine Business Setup/.claude/worktrees/chatgpt-business/13_Research_Programme/Prompts/S36_research-nz-rates-and-income.md`.
4. Send the line below as your message.
5. If a plan shows first, check it covers the prompt's part 2.
6. Save the whole report as `S36-report` in `13_Research_Programme/Knowledge/_Inbox/`. Make the folder if it is missing.

Deep research: NZ market rates, pricing models, income that scales. Paste into ChatGPT, with Deep research chosen:

```
Read the attached file S36_research-nz-rates-and-income.md and do exactly what it says.
```

The output lands in: `13_Research_Programme/Knowledge/_Inbox/S36-report`

You should see: A file named `S36-report` in `13_Research_Programme/Knowledge/_Inbox/`, with its table of sources. Markdown, if the export offers it.

### 36. Research the added areas

- Kind: Session S37 [Your Deep research allowance]
- Time: 15 min, then it runs alone
- Model and effort: the default
- Needs first: Gate D (Step 21)
- Why: This step may run beside another session. It cannot write to the project folder.

1. In ChatGPT, read your Deep research counter. This plan uses five tasks: Steps 18, 33, 34, 35, 36.
2. Choose **Deep research**.
3. Attach the prompt file: `/Users/admin/Developer/____Clarity Engine Business Setup/.claude/worktrees/chatgpt-business/13_Research_Programme/Prompts/S37_research-added-areas.md`.
4. Send the line below as your message.
5. If a plan shows first, check it covers the prompt's part 2.
6. Save the whole report as `S37-report` in `13_Research_Programme/Knowledge/_Inbox/`. Make the folder if it is missing.

Deep research: the ten added areas. Paste into ChatGPT, with Deep research chosen:

```
Read the attached file S37_research-added-areas.md and do exactly what it says.
```

The output lands in: `13_Research_Programme/Knowledge/_Inbox/S37-report`

You should see: A file named `S37-report` in `13_Research_Programme/Knowledge/_Inbox/`, with its table of sources. Markdown, if the export offers it.

### 37. File the workflow and teaching reports

- Kind: Session S38
- Time: 10 min, then up to 90 min running
- Model and effort: GPT-6.2-Sol, high (fallback GPT-6.1-Sol)
- Needs first: Gate D (Step 21), S34 (Step 33) and S35 (Step 34) reports saved in `Knowledge/_Inbox/` (you say so in the chat)

1. In the ChatGPT desktop app, select **Codex** from the ChatGPT dropdown.
2. Choose **Local** on the project folder. Do not choose Worktree.
3. Choose the model **GPT-6.2-Sol** and the effort **high**. If GPT-6.2-Sol is missing, choose GPT-6.1-Sol.
4. Send the line below as your message.
5. Wait for the reply. The prompt tells it to stop within 90 minutes.

File and verify the S34 and S35 reports. Paste into the ChatGPT desktop app, Codex:

```
Read /Users/admin/Developer/____Clarity Engine Business Setup/.claude/worktrees/chatgpt-business/13_Research_Programme/Prompts/S38_file-workflow-and-teaching-reports.md and do exactly what it says.
```

The output lands in: `13_Research_Programme/Knowledge/General_Information/b04-proven-workflows.md`, `13_Research_Programme/Knowledge/General_Information/b05-common-themes.md`, `13_Research_Programme/Knowledge/General_Information/b06-where-the-tools-are-heading.md`, `13_Research_Programme/Knowledge/General_Information/b07-teaching-adults-ai.md`, `13_Research_Programme/Knowledge/General_Information/b08-delivery-media.md`, `13_Research_Programme/Handoff/Results/R-S38.md`

You should see: The reply names `R-S38.md`. Row S38 says Done in `13_Research_Programme/STATUS.md`.

### 38. File the pricing and added-area reports

- Kind: Session S39
- Time: 10 min, then up to 90 min running
- Model and effort: GPT-6.2-Sol, high (fallback GPT-6.1-Sol)
- Needs first: Gate D (Step 21), S36 (Step 35) and S37 (Step 36) reports saved in `Knowledge/_Inbox/` (you say so in the chat)

1. In the ChatGPT desktop app, select **Codex** from the ChatGPT dropdown.
2. Choose **Local** on the project folder. Do not choose Worktree.
3. Choose the model **GPT-6.2-Sol** and the effort **high**. If GPT-6.2-Sol is missing, choose GPT-6.1-Sol.
4. Send the line below as your message.
5. Wait for the reply. The prompt tells it to stop within 90 minutes.

File and verify the S36 and S37 reports. Paste into the ChatGPT desktop app, Codex:

```
Read /Users/admin/Developer/____Clarity Engine Business Setup/.claude/worktrees/chatgpt-business/13_Research_Programme/Prompts/S39_file-pricing-and-added-area-reports.md and do exactly what it says.
```

The output lands in: `13_Research_Programme/Knowledge/General_Information/c01-nz-market-rates-and-pricing.md`, `13_Research_Programme/Knowledge/General_Information/c02-income-that-scales.md`, `13_Research_Programme/Knowledge/General_Information/e01-people-and-accounts.md`, `13_Research_Programme/Knowledge/General_Information/e02-data-safety.md`, `13_Research_Programme/Knowledge/General_Information/e03-access-and-maori-data.md`, `13_Research_Programme/Knowledge/General_Information/e04-insurance-and-terms.md`, `13_Research_Programme/Handoff/Results/R-S39.md`

You should see: The reply names `R-S39.md`. Row S39 says Done in `13_Research_Programme/STATUS.md`.

### 39. Research prompting and prompt sources

- Kind: Session S40
- Time: 10 min, then up to 90 min running
- Model and effort: GPT-6.2-Sol, high (fallback GPT-6.1-Sol)
- Needs first: Gate D (Step 21)

1. In the ChatGPT desktop app, select **Codex** from the ChatGPT dropdown.
2. Choose **Local** on the project folder. Do not choose Worktree.
3. Choose the model **GPT-6.2-Sol** and the effort **high**. If GPT-6.2-Sol is missing, choose GPT-6.1-Sol.
4. Send the line below as your message.
5. Wait for the reply. The prompt tells it to stop within 90 minutes.

Prompting best practice and prompt sources. Paste into the ChatGPT desktop app, Codex:

```
Read /Users/admin/Developer/____Clarity Engine Business Setup/.claude/worktrees/chatgpt-business/13_Research_Programme/Prompts/S40_prompting-and-prompt-sources.md and do exactly what it says.
```

The output lands in: `13_Research_Programme/Knowledge/General_Information/b02-prompting-best-practice.md`, `13_Research_Programme/Knowledge/General_Information/b03-prompt-sources.md`, `13_Research_Programme/Handoff/Results/R-S40.md`

You should see: The reply names `R-S40.md`. Row S40 says Done in `13_Research_Programme/STATUS.md`.

### 40. Research NZ policy and privacy

- Kind: Session S41
- Time: 10 min, then up to 90 min running
- Model and effort: GPT-6.2-Astra, high (fallback GPT-6-Astra)
- Needs first: Gate D (Step 21)

1. In the ChatGPT desktop app, select **Codex** from the ChatGPT dropdown.
2. Choose **Local** on the project folder. Do not choose Worktree.
3. Choose the model **GPT-6.2-Astra** and the effort **high**. If GPT-6.2-Astra is missing, choose GPT-6-Astra.
4. Send the line below as your message.
5. Wait for the reply. The prompt tells it to stop within 90 minutes.

NZ AI policy, privacy and security. Paste into the ChatGPT desktop app, Codex:

```
Read /Users/admin/Developer/____Clarity Engine Business Setup/.claude/worktrees/chatgpt-business/13_Research_Programme/Prompts/S41_nz-ai-policy-and-privacy.md and do exactly what it says.
```

The output lands in: `13_Research_Programme/Knowledge/General_Information/b09-nz-ai-policy.md`, `13_Research_Programme/Knowledge/General_Information/b10-nz-privacy-and-security.md`, `13_Research_Programme/Handoff/Results/R-S41.md`

You should see: The reply names `R-S41.md`. Row S41 says Done in `13_Research_Programme/STATUS.md`.

### 41. Research tools, billing and adoption

- Kind: Session S42
- Time: 10 min, then up to 90 min running
- Model and effort: GPT-6.2-Sol, high (fallback GPT-6.1-Sol)
- Needs first: Gate D (Step 21)

1. In the ChatGPT desktop app, select **Codex** from the ChatGPT dropdown.
2. Choose **Local** on the project folder. Do not choose Worktree.
3. Choose the model **GPT-6.2-Sol** and the effort **high**. If GPT-6.2-Sol is missing, choose GPT-6.1-Sol.
4. Send the line below as your message.
5. Wait for the reply. The prompt tells it to stop within 90 minutes.

Client management tools, billing, and measuring adoption. Paste into the ChatGPT desktop app, Codex:

```
Read /Users/admin/Developer/____Clarity Engine Business Setup/.claude/worktrees/chatgpt-business/13_Research_Programme/Prompts/S42_client-tools-billing-adoption.md and do exactly what it says.
```

The output lands in: `13_Research_Programme/Knowledge/General_Information/c03-billing-and-automation.md`, `13_Research_Programme/Knowledge/General_Information/c04-client-management-tools.md`, `13_Research_Programme/Knowledge/General_Information/e-adoption.md`, `13_Research_Programme/Handoff/Results/R-S42.md`

You should see: The reply names `R-S42.md`. Row S42 says Done in `13_Research_Programme/STATUS.md`.

### 42. Review the NZ law files

- Kind: Session S45
- Time: 10 min, then up to 90 min running
- Model and effort: Opus 5.5, high
- Needs first: S41 (Step 40)

1. Open Claude Code on the project folder.
2. Choose the model **Opus 5.5** and the effort **high**.
3. Send the line below as your message.
4. Wait for the reply. The prompt tells it to stop within 90 minutes.

Review the NZ law and privacy files. Paste into Claude Code:

```
Read /Users/admin/Developer/____Clarity Engine Business Setup/.claude/worktrees/chatgpt-business/13_Research_Programme/Prompts/S45_review-nz-law-and-privacy.md and do exactly what it says.
```

The output lands in: `13_Research_Programme/Handoff/Reviews/V-S45.md`

You should see: The reply starts with the verdict: PASS, FIX or FAIL. Row S45 says Done in `13_Research_Programme/STATUS.md`.

## Phase 1e: test packs and live tests

### 43. Build the Anthropic test pack

- Kind: Session S46
- Time: 10 min, then up to 90 min running
- Model and effort: Sonnet 5.5, high
- Needs first: S14 PASS (Step 23), S15 PASS (Step 24), S16 PASS (Step 25), S17 PASS (Step 26)

1. Open Claude Code on the project folder.
2. Choose the model **Sonnet 5.5** and the effort **high**.
3. Send the line below as your message.
4. Wait for the reply. The prompt tells it to stop within 90 minutes.

Test pack, Anthropic. Paste into Claude Code:

```
Read /Users/admin/Developer/____Clarity Engine Business Setup/.claude/worktrees/chatgpt-business/13_Research_Programme/Prompts/S46_test-pack-anthropic.md and do exactly what it says.
```

The output lands in: `13_Research_Programme/Live_Tests/Anthropic/`, `13_Research_Programme/Handoff/Results/R-S46.md`

You should see: The reply names `R-S46.md`. Row S46 says Done in `13_Research_Programme/STATUS.md`.

### 44. Build the OpenAI test pack

- Kind: Session S47
- Time: 10 min, then up to 90 min running
- Model and effort: Sonnet 5.5, high
- Needs first: S18 PASS (Step 27), S19 PASS (Step 28), S20 PASS (Step 29), S21 PASS (Step 30)

1. Open Claude Code on the project folder.
2. Choose the model **Sonnet 5.5** and the effort **high**.
3. Send the line below as your message.
4. Wait for the reply. The prompt tells it to stop within 90 minutes.

Test pack, OpenAI. Paste into Claude Code:

```
Read /Users/admin/Developer/____Clarity Engine Business Setup/.claude/worktrees/chatgpt-business/13_Research_Programme/Prompts/S47_test-pack-openai.md and do exactly what it says.
```

The output lands in: `13_Research_Programme/Live_Tests/OpenAI/`, `13_Research_Programme/Handoff/Results/R-S47.md`

You should see: The reply names `R-S47.md`. Row S47 says Done in `13_Research_Programme/STATUS.md`.

### 45. Run the Anthropic test pack

- Kind: Live test L05 [Your accounts] [Stay at the computer] [Windows computer]
- Time: Several sittings of about 1 hour
- Model and effort: GPT-6.1 Terra, medium
- Needs first: S46 (Step 43), S04 (Step 6), Claude test accounts (you say so in the chat)

1. Do each line under "Before every live test" in `13_Research_Programme/Live_Tests/SCREENSHOT_METHOD.md`.
2. Sign in to both demo accounts yourself: owner and staff member. The AI never types a password.
3. Close every app the test does not use.
4. In the ChatGPT desktop app, select **Codex** from the ChatGPT dropdown.
5. Choose **Local**, the model **GPT-6.1 Terra** and the effort **medium**.
6. Send the line below as your message.
7. Stay at the Mac. Do the Windows steps when the session asks.

Run the test pack, Anthropic. Paste into the ChatGPT desktop app, Codex:

```
Read /Users/admin/Developer/____Clarity Engine Business Setup/.claude/worktrees/chatgpt-business/13_Research_Programme/Prompts/L05_run-test-pack-claude.md and do exactly what it says.
```

The output lands in: `13_Research_Programme/Live_Tests/Anthropic/`, `13_Research_Programme/Knowledge/Anthropic/t02-live-test-taught-workflows.md`, `13_Research_Programme/Handoff/Results/R-L05.md`

You should see: The reply lists which tests passed and which failed. Screenshots sit in `13_Research_Programme/Live_Tests/Anthropic/`.

### 46. Run the OpenAI test pack

- Kind: Live test L06 [Your accounts] [Stay at the computer] [Windows computer]
- Time: Several sittings of about 1 hour
- Model and effort: GPT-6.1 Terra, medium
- Needs first: S47 (Step 44), S04 (Step 6), ChatGPT test accounts (you say so in the chat)
- Why: The plan gives this step to Codex. Codex's Computer Use lives inside the ChatGPT app being tested, so use whichever tool worked in Step 13.

1. Open `13_Research_Programme/Handoff/Results/R-L02.md`. Find which tool worked for the ChatGPT app.
2. Do each line under "Before every live test" in `13_Research_Programme/Live_Tests/SCREENSHOT_METHOD.md`.
3. Sign in to both demo accounts yourself: owner and staff member. The AI never types a password.
4. Close every app the test does not use.
5. If Codex worked: choose **Codex**, **Local**, **GPT-6.1 Terra**, effort **medium**.
6. If Claude Code worked: choose **Sonnet 5.5**, effort **medium**, your personal plan.
7. Send the line below as your message.

Run the test pack, OpenAI. Paste into the tool that worked in Step 13:

```
Read /Users/admin/Developer/____Clarity Engine Business Setup/.claude/worktrees/chatgpt-business/13_Research_Programme/Prompts/L06_run-test-pack-chatgpt.md and do exactly what it says.
```

The output lands in: `13_Research_Programme/Live_Tests/OpenAI/`, `13_Research_Programme/Knowledge/OpenAI/t02-live-test-taught-workflows.md`, `13_Research_Programme/Handoff/Results/R-L06.md`

You should see: The reply lists which tests passed and which failed. Screenshots sit in `13_Research_Programme/Live_Tests/OpenAI/`.

## Phase 1f: brand, template and website

### 47. Assess the brand

- Kind: Session S50
- Time: 10 min, then up to 90 min running
- Model and effort: Opus 5.5, xhigh
- Needs first: S01 PASS (Step 2)

1. Open Claude Code on the project folder. The prompt uses the impeccable skill.
2. Choose the model **Opus 5.5** and the effort **xhigh**.
3. Send the line below as your message.
4. Wait for the reply. The prompt tells it to stop within 90 minutes.

Brand assessment (Gate F1). Paste into Claude Code:

```
Read /Users/admin/Developer/____Clarity Engine Business Setup/.claude/worktrees/chatgpt-business/13_Research_Programme/Prompts/S50_brand-assessment.md and do exactly what it says.
```

The output lands in: `13_Research_Programme/Knowledge/General_Information/f01-brand-assessment.md`, `13_Research_Programme/Handoff/Results/R-S50.md`

You should see: The reply asks you to confirm the recommended path. Row S50 says Done in `13_Research_Programme/STATUS.md`.

### 48. Approve the brand findings

- Kind: Gate F1 [Your decision]
- Time: 20 min
- Needs first: S50 (Step 47)

1. Read the three faults and the recommended changes in the reply.
2. In the same chat, reply "Confirmed" or name your changes.
3. If you asked for changes, read the new version. Reply again.

The output lands in: `13_Research_Programme/DECISION_LOG.md`

You should see: A new row for Gate F1 in `13_Research_Programme/DECISION_LOG.md`, holding your exact words.

### 49. Design the document template

- Kind: Session S51
- Time: 10 min, then up to 90 min running
- Model and effort: Fable 5.2, high
- Needs first: Gate F1 (Step 48), Gate D (Step 21)

1. Open Claude Code on the project folder.
2. Choose the model **Fable 5.2** and the effort **high**.
3. Send the line below as your message.
4. Wait for the reply. The prompt tells it to stop within 90 minutes.

The document template system and its specimen page. Paste into Claude Code:

```
Read /Users/admin/Developer/____Clarity Engine Business Setup/.claude/worktrees/chatgpt-business/13_Research_Programme/Prompts/S51_document-template-system.md and do exactly what it says.
```

The output lands in: `13_Research_Programme/Knowledge/General_Information/f02-document-template-system.md`, `13_Research_Programme/Knowledge/General_Information/f02-template-specimen.html`, `13_Research_Programme/Handoff/Results/R-S51.md`

You should see: The specimen page opens in Chrome. The reply names two decisions waiting on you.

### 50. Review the template

- Kind: Session S52
- Time: 10 min, then up to 90 min running
- Model and effort: GPT-6.2-Astra, high (fallback GPT-6-Astra)
- Needs first: S51 (Step 49)

1. In the ChatGPT desktop app, select **Codex** from the ChatGPT dropdown.
2. Choose **Local** on the project folder. Do not choose Worktree.
3. Choose the model **GPT-6.2-Astra** and the effort **high**. If GPT-6.2-Astra is missing, choose GPT-6-Astra.
4. Send the line below as your message.
5. Wait for the reply. The prompt tells it to stop within 90 minutes.

Review the template system (Gate F2). Paste into the ChatGPT desktop app, Codex:

```
Read /Users/admin/Developer/____Clarity Engine Business Setup/.claude/worktrees/chatgpt-business/13_Research_Programme/Prompts/S52_review-the-template-system.md and do exactly what it says.
```

The output lands in: `13_Research_Programme/Handoff/Reviews/V-S52.md`

You should see: The reply asks you to confirm the recommended path. Row S52 says Done in `13_Research_Programme/STATUS.md`.

### 51. Approve the document template

- Kind: Gate F2 [Your decision]
- Time: 20 min
- Needs first: S52 (Step 50)

1. Open `13_Research_Programme/Knowledge/General_Information/f02-template-specimen.html` in Chrome.
2. Read the verdict in `13_Research_Programme/Handoff/Reviews/V-S52.md`.
3. In the same chat, reply "Confirmed" or name your changes.
4. If you asked for changes, read the new version. Reply again.

The output lands in: `13_Research_Programme/DECISION_LOG.md`

You should see: A new row for Gate F2 in `13_Research_Programme/DECISION_LOG.md`, holding your exact words.

### 52. Assess the website early

- Kind: Session S53
- Time: 10 min, then up to 90 min running
- Model and effort: Opus 5.5, high
- Needs first: S01 PASS (Step 2)

1. Open Claude Code on the project folder. The prompt uses the impeccable skill.
2. Choose the model **Opus 5.5** and the effort **high**.
3. Send the line below as your message.
4. Wait for the reply. The prompt tells it to stop within 90 minutes.

Website early look. Paste into Claude Code:

```
Read /Users/admin/Developer/____Clarity Engine Business Setup/.claude/worktrees/chatgpt-business/13_Research_Programme/Prompts/S53_website-early-look.md and do exactly what it says.
```

The output lands in: `13_Research_Programme/Knowledge/General_Information/g01-website-early-assessment.md`, `13_Research_Programme/Handoff/Results/R-S53.md`

You should see: The reply names `R-S53.md`. Row S53 says Done in `13_Research_Programme/STATUS.md`.

## Provider stop: Microsoft and Google

### 53. Decide on Microsoft and Google

- Kind: Provider stop [Your decision]
- Time: 15 min
- Needs first: S30 (Step 31), S31 (Step 32)

1. Read the two track reviews: `13_Research_Programme/Handoff/Reviews/V-S30.md` and `V-S31.md`.
2. To carry on with Microsoft and Google, use the line below.
3. To pause them, send this instead: `I pause Microsoft and Google. Add a row to DECISION_LOG.md with my words. Commit it and push.` Then go to Step 68.
4. Open Claude Code on the project folder. Any model does this job.
5. Send the line below as your message.

Release the next rows. Paste into Claude Code:

```
I release Microsoft and Google. Read /Users/admin/Developer/____Clarity Engine Business Setup/.claude/worktrees/chatgpt-business/13_Research_Programme/HANDOFF_PROTOCOL.md section 8 and do what it says for a stage release: add a row to DECISION_LOG.md with my words, and change the rows under the heading "Stage 2, after the provider stop: Microsoft and Google" in STATUS.md from Waiting to Ready. Leave the Stage 3 rows as Waiting. Commit both files by name and push.
```

The output lands in: `13_Research_Programme/DECISION_LOG.md`, `13_Research_Programme/STATUS.md`

You should see: The 14 rows under that heading say Ready in `13_Research_Programme/STATUS.md`. `13_Research_Programme/DECISION_LOG.md` has a new row.

### 54. Research Microsoft plans and limits

- Kind: Session S22
- Time: 10 min, then up to 90 min running
- Model and effort: GPT-6.2-Sol, high (fallback GPT-6.1-Sol)
- Needs first: Gate 1 (Step 17)

1. In the ChatGPT desktop app, select **Codex** from the ChatGPT dropdown.
2. Choose **Local** on the project folder. Do not choose Worktree.
3. Choose the model **GPT-6.2-Sol** and the effort **high**. If GPT-6.2-Sol is missing, choose GPT-6.1-Sol.
4. Send the line below as your message.
5. Wait for the reply. The prompt tells it to stop within 90 minutes.

Microsoft track, part 1: plans, desktop app, limits. Paste into the ChatGPT desktop app, Codex:

```
Read /Users/admin/Developer/____Clarity Engine Business Setup/.claude/worktrees/chatgpt-business/13_Research_Programme/Prompts/S22_microsoft-plans-app-limits.md and do exactly what it says.
```

The output lands in: `13_Research_Programme/Knowledge/Microsoft/a01-plans-and-prices.md`, `13_Research_Programme/Knowledge/Microsoft/a02-desktop-app.md`, `13_Research_Programme/Knowledge/Microsoft/a10-limits.md`, `13_Research_Programme/Handoff/Results/R-S22.md`

You should see: The reply names `R-S22.md`. Row S22 says Done in `13_Research_Programme/STATUS.md`.

### 55. Research Microsoft storage and teams

- Kind: Session S23
- Time: 10 min, then up to 90 min running
- Model and effort: GPT-6.2-Sol, high (fallback GPT-6.1-Sol)
- Needs first: S22 (Step 54)

1. In the ChatGPT desktop app, select **Codex** from the ChatGPT dropdown.
2. Choose **Local** on the project folder. Do not choose Worktree.
3. Choose the model **GPT-6.2-Sol** and the effort **high**. If GPT-6.2-Sol is missing, choose GPT-6.1-Sol.
4. Send the line below as your message.
5. Wait for the reply. The prompt tells it to stop within 90 minutes.

Microsoft track, part 2: storage, team set-up, instructions and memory. Paste into the ChatGPT desktop app, Codex:

```
Read /Users/admin/Developer/____Clarity Engine Business Setup/.claude/worktrees/chatgpt-business/13_Research_Programme/Prompts/S23_microsoft-storage-team-instructions.md and do exactly what it says.
```

The output lands in: `13_Research_Programme/Knowledge/Microsoft/a03-storage.md`, `13_Research_Programme/Knowledge/Microsoft/a05-team-set-up.md`, `13_Research_Programme/Knowledge/Microsoft/a06-instructions-and-memory.md`, `13_Research_Programme/Handoff/Results/R-S23.md`

You should see: The reply names `R-S23.md`. Row S23 says Done in `13_Research_Programme/STATUS.md`.

### 56. Research Microsoft skills and agents

- Kind: Session S24
- Time: 10 min, then up to 90 min running
- Model and effort: GPT-6.2-Sol, high (fallback GPT-6.1-Sol)
- Needs first: S23 (Step 55)

1. In the ChatGPT desktop app, select **Codex** from the ChatGPT dropdown.
2. Choose **Local** on the project folder. Do not choose Worktree.
3. Choose the model **GPT-6.2-Sol** and the effort **high**. If GPT-6.2-Sol is missing, choose GPT-6.1-Sol.
4. Send the line below as your message.
5. Wait for the reply. The prompt tells it to stop within 90 minutes.

Microsoft track, part 3: skills, automations, connectors, agents. Paste into the ChatGPT desktop app, Codex:

```
Read /Users/admin/Developer/____Clarity Engine Business Setup/.claude/worktrees/chatgpt-business/13_Research_Programme/Prompts/S24_microsoft-skills-connectors-agents.md and do exactly what it says.
```

The output lands in: `13_Research_Programme/Knowledge/Microsoft/a07-skills-automations-connectors.md`, `13_Research_Programme/Knowledge/Microsoft/a08-agents.md`, `13_Research_Programme/Handoff/Results/R-S24.md`

You should see: The reply names `R-S24.md`. Row S24 says Done in `13_Research_Programme/STATUS.md`.

### 57. Research Microsoft privacy and roadmap

- Kind: Session S25
- Time: 10 min, then up to 90 min running
- Model and effort: GPT-6.2-Sol, high (fallback GPT-6.1-Sol)
- Needs first: S24 (Step 56)

1. In the ChatGPT desktop app, select **Codex** from the ChatGPT dropdown.
2. Choose **Local** on the project folder. Do not choose Worktree.
3. Choose the model **GPT-6.2-Sol** and the effort **high**. If GPT-6.2-Sol is missing, choose GPT-6.1-Sol.
4. Send the line below as your message.
5. Wait for the reply. The prompt tells it to stop within 90 minutes.

Microsoft track, part 4: privacy, known failures, roadmap. Paste into the ChatGPT desktop app, Codex:

```
Read /Users/admin/Developer/____Clarity Engine Business Setup/.claude/worktrees/chatgpt-business/13_Research_Programme/Prompts/S25_microsoft-privacy-failures-roadmap.md and do exactly what it says.
```

The output lands in: `13_Research_Programme/Knowledge/Microsoft/a09-privacy-and-security.md`, `13_Research_Programme/Knowledge/Microsoft/a11-known-failures.md`, `13_Research_Programme/Knowledge/Microsoft/a12-roadmap.md`, `13_Research_Programme/Handoff/Results/R-S25.md`

You should see: The reply names `R-S25.md`. Row S25 says Done in `13_Research_Programme/STATUS.md`.

### 58. Research Google plans and limits

- Kind: Session S26
- Time: 10 min, then up to 90 min running
- Model and effort: GPT-6.2-Sol, high (fallback GPT-6.1-Sol)
- Needs first: Gate 1 (Step 17)

1. In the ChatGPT desktop app, select **Codex** from the ChatGPT dropdown.
2. Choose **Local** on the project folder. Do not choose Worktree.
3. Choose the model **GPT-6.2-Sol** and the effort **high**. If GPT-6.2-Sol is missing, choose GPT-6.1-Sol.
4. Send the line below as your message.
5. Wait for the reply. The prompt tells it to stop within 90 minutes.

Google track, part 1: plans, desktop app, limits. Paste into the ChatGPT desktop app, Codex:

```
Read /Users/admin/Developer/____Clarity Engine Business Setup/.claude/worktrees/chatgpt-business/13_Research_Programme/Prompts/S26_google-plans-app-limits.md and do exactly what it says.
```

The output lands in: `13_Research_Programme/Knowledge/Google/a01-plans-and-prices.md`, `13_Research_Programme/Knowledge/Google/a02-desktop-app.md`, `13_Research_Programme/Knowledge/Google/a10-limits.md`, `13_Research_Programme/Handoff/Results/R-S26.md`

You should see: The reply names `R-S26.md`. Row S26 says Done in `13_Research_Programme/STATUS.md`.

### 59. Research Google storage and teams

- Kind: Session S27
- Time: 10 min, then up to 90 min running
- Model and effort: GPT-6.2-Sol, high (fallback GPT-6.1-Sol)
- Needs first: S26 (Step 58)

1. In the ChatGPT desktop app, select **Codex** from the ChatGPT dropdown.
2. Choose **Local** on the project folder. Do not choose Worktree.
3. Choose the model **GPT-6.2-Sol** and the effort **high**. If GPT-6.2-Sol is missing, choose GPT-6.1-Sol.
4. Send the line below as your message.
5. Wait for the reply. The prompt tells it to stop within 90 minutes.

Google track, part 2: storage, team set-up, instructions and memory. Paste into the ChatGPT desktop app, Codex:

```
Read /Users/admin/Developer/____Clarity Engine Business Setup/.claude/worktrees/chatgpt-business/13_Research_Programme/Prompts/S27_google-storage-team-instructions.md and do exactly what it says.
```

The output lands in: `13_Research_Programme/Knowledge/Google/a03-storage.md`, `13_Research_Programme/Knowledge/Google/a05-team-set-up.md`, `13_Research_Programme/Knowledge/Google/a06-instructions-and-memory.md`, `13_Research_Programme/Handoff/Results/R-S27.md`

You should see: The reply names `R-S27.md`. Row S27 says Done in `13_Research_Programme/STATUS.md`.

### 60. Research Google skills and agents

- Kind: Session S28
- Time: 10 min, then up to 90 min running
- Model and effort: GPT-6.2-Sol, high (fallback GPT-6.1-Sol)
- Needs first: S27 (Step 59)

1. In the ChatGPT desktop app, select **Codex** from the ChatGPT dropdown.
2. Choose **Local** on the project folder. Do not choose Worktree.
3. Choose the model **GPT-6.2-Sol** and the effort **high**. If GPT-6.2-Sol is missing, choose GPT-6.1-Sol.
4. Send the line below as your message.
5. Wait for the reply. The prompt tells it to stop within 90 minutes.

Google track, part 3: skills, automations, connectors, agents. Paste into the ChatGPT desktop app, Codex:

```
Read /Users/admin/Developer/____Clarity Engine Business Setup/.claude/worktrees/chatgpt-business/13_Research_Programme/Prompts/S28_google-skills-connectors-agents.md and do exactly what it says.
```

The output lands in: `13_Research_Programme/Knowledge/Google/a07-skills-automations-connectors.md`, `13_Research_Programme/Knowledge/Google/a08-agents.md`, `13_Research_Programme/Handoff/Results/R-S28.md`

You should see: The reply names `R-S28.md`. Row S28 says Done in `13_Research_Programme/STATUS.md`.

### 61. Research Google privacy and roadmap

- Kind: Session S29
- Time: 10 min, then up to 90 min running
- Model and effort: GPT-6.2-Sol, high (fallback GPT-6.1-Sol)
- Needs first: S28 (Step 60)

1. In the ChatGPT desktop app, select **Codex** from the ChatGPT dropdown.
2. Choose **Local** on the project folder. Do not choose Worktree.
3. Choose the model **GPT-6.2-Sol** and the effort **high**. If GPT-6.2-Sol is missing, choose GPT-6.1-Sol.
4. Send the line below as your message.
5. Wait for the reply. The prompt tells it to stop within 90 minutes.

Google track, part 4: privacy, known failures, roadmap. Paste into the ChatGPT desktop app, Codex:

```
Read /Users/admin/Developer/____Clarity Engine Business Setup/.claude/worktrees/chatgpt-business/13_Research_Programme/Prompts/S29_google-privacy-failures-roadmap.md and do exactly what it says.
```

The output lands in: `13_Research_Programme/Knowledge/Google/a09-privacy-and-security.md`, `13_Research_Programme/Knowledge/Google/a11-known-failures.md`, `13_Research_Programme/Knowledge/Google/a12-roadmap.md`, `13_Research_Programme/Handoff/Results/R-S29.md`

You should see: The reply names `R-S29.md`. Row S29 says Done in `13_Research_Programme/STATUS.md`.

### 62. Review the Microsoft track

- Kind: Session S32
- Time: 10 min, then up to 90 min running
- Model and effort: Sonnet 5.5, high
- Needs first: S22 (Step 54), S23 (Step 55), S24 (Step 56), S25 (Step 57)

1. Open Claude Code on the project folder.
2. Choose the model **Sonnet 5.5** and the effort **high**.
3. Send the line below as your message.
4. Wait for the reply. The prompt tells it to stop within 90 minutes.

Review the Microsoft track. Paste into Claude Code:

```
Read /Users/admin/Developer/____Clarity Engine Business Setup/.claude/worktrees/chatgpt-business/13_Research_Programme/Prompts/S32_review-microsoft-track.md and do exactly what it says.
```

The output lands in: `13_Research_Programme/Handoff/Reviews/V-S32.md`

You should see: The reply starts with the verdict: PASS, FIX or FAIL. Row S32 says Done in `13_Research_Programme/STATUS.md`.

### 63. Review the Google track

- Kind: Session S33
- Time: 10 min, then up to 90 min running
- Model and effort: Sonnet 5.5, high
- Needs first: S26 (Step 58), S27 (Step 59), S28 (Step 60), S29 (Step 61)

1. Open Claude Code on the project folder.
2. Choose the model **Sonnet 5.5** and the effort **high**.
3. Send the line below as your message.
4. Wait for the reply. The prompt tells it to stop within 90 minutes.

Review the Google track. Paste into Claude Code:

```
Read /Users/admin/Developer/____Clarity Engine Business Setup/.claude/worktrees/chatgpt-business/13_Research_Programme/Prompts/S33_review-google-track.md and do exactly what it says.
```

The output lands in: `13_Research_Programme/Handoff/Reviews/V-S33.md`

You should see: The reply starts with the verdict: PASS, FIX or FAIL. Row S33 says Done in `13_Research_Programme/STATUS.md`.

### 64. Build the Microsoft test pack

- Kind: Session S48
- Time: 10 min, then up to 90 min running
- Model and effort: Sonnet 5.5, high
- Needs first: S22 PASS (Step 54), S23 PASS (Step 55), S24 PASS (Step 56), S25 PASS (Step 57)

1. Open Claude Code on the project folder.
2. Choose the model **Sonnet 5.5** and the effort **high**.
3. Send the line below as your message.
4. Wait for the reply. The prompt tells it to stop within 90 minutes.

Test pack, Microsoft. Paste into Claude Code:

```
Read /Users/admin/Developer/____Clarity Engine Business Setup/.claude/worktrees/chatgpt-business/13_Research_Programme/Prompts/S48_test-pack-microsoft.md and do exactly what it says.
```

The output lands in: `13_Research_Programme/Live_Tests/Microsoft/`, `13_Research_Programme/Handoff/Results/R-S48.md`

You should see: The reply names `R-S48.md`. Row S48 says Done in `13_Research_Programme/STATUS.md`.

### 65. Build the Google test pack

- Kind: Session S49
- Time: 10 min, then up to 90 min running
- Model and effort: Sonnet 5.5, high
- Needs first: S26 PASS (Step 58), S27 PASS (Step 59), S28 PASS (Step 60), S29 PASS (Step 61)

1. Open Claude Code on the project folder.
2. Choose the model **Sonnet 5.5** and the effort **high**.
3. Send the line below as your message.
4. Wait for the reply. The prompt tells it to stop within 90 minutes.

Test pack, Google. Paste into Claude Code:

```
Read /Users/admin/Developer/____Clarity Engine Business Setup/.claude/worktrees/chatgpt-business/13_Research_Programme/Prompts/S49_test-pack-google.md and do exactly what it says.
```

The output lands in: `13_Research_Programme/Live_Tests/Google/`, `13_Research_Programme/Handoff/Results/R-S49.md`

You should see: The reply names `R-S49.md`. Row S49 says Done in `13_Research_Programme/STATUS.md`.

### 66. Run the Microsoft test pack

- Kind: Live test L07 [Your accounts] [Stay at the computer] [Windows computer]
- Time: Several sittings of about 1 hour
- Model and effort: GPT-6.1 Terra, medium
- Needs first: S48 (Step 64), S04 (Step 6), Microsoft test accounts (you say so in the chat)

1. Do each line under "Before every live test" in `13_Research_Programme/Live_Tests/SCREENSHOT_METHOD.md`.
2. Sign in to both demo accounts yourself: owner and staff member. The AI never types a password.
3. Close every app the test does not use.
4. In the ChatGPT desktop app, select **Codex** from the ChatGPT dropdown.
5. Choose **Local**, the model **GPT-6.1 Terra** and the effort **medium**.
6. Send the line below as your message.
7. Stay at the Mac. Do the Windows steps when the session asks.

Run the test pack, Microsoft. Paste into the ChatGPT desktop app, Codex:

```
Read /Users/admin/Developer/____Clarity Engine Business Setup/.claude/worktrees/chatgpt-business/13_Research_Programme/Prompts/L07_run-test-pack-copilot.md and do exactly what it says.
```

The output lands in: `13_Research_Programme/Live_Tests/Microsoft/`, `13_Research_Programme/Knowledge/Microsoft/t02-live-test-taught-workflows.md`, `13_Research_Programme/Handoff/Results/R-L07.md`

You should see: The reply lists which tests passed and which failed. Screenshots sit in `13_Research_Programme/Live_Tests/Microsoft/`.

### 67. Run the Google test pack

- Kind: Live test L08 [Your accounts] [Stay at the computer] [Windows computer]
- Time: Several sittings of about 1 hour
- Model and effort: GPT-6.1 Terra, medium
- Needs first: S49 (Step 65), S04 (Step 6), Google test accounts (you say so in the chat)

1. Do each line under "Before every live test" in `13_Research_Programme/Live_Tests/SCREENSHOT_METHOD.md`.
2. Sign in to both demo accounts yourself: owner and staff member. The AI never types a password.
3. Close every app the test does not use.
4. In the ChatGPT desktop app, select **Codex** from the ChatGPT dropdown.
5. Choose **Local**, the model **GPT-6.1 Terra** and the effort **medium**.
6. Send the line below as your message.
7. Stay at the Mac. Do the Windows steps when the session asks.

Run the test pack, Google. Paste into the ChatGPT desktop app, Codex:

```
Read /Users/admin/Developer/____Clarity Engine Business Setup/.claude/worktrees/chatgpt-business/13_Research_Programme/Prompts/L08_run-test-pack-gemini.md and do exactly what it says.
```

The output lands in: `13_Research_Programme/Live_Tests/Google/`, `13_Research_Programme/Knowledge/Google/t02-live-test-taught-workflows.md`, `13_Research_Programme/Handoff/Results/R-L08.md`

You should see: The reply lists which tests passed and which failed. Screenshots sit in `13_Research_Programme/Live_Tests/Google/`.

## Finish Stage 2

### 68. Merge the glossary and seat costs

- Kind: Session S43
- Time: 10 min, then up to 90 min running
- Model and effort: GPT-6-Luna, medium (fallback GPT-6.2-Sol)
- Needs first: S30 PASS (Step 31), S31 PASS (Step 32), and S32 PASS (Step 62) and S33 PASS (Step 63) unless the decision log pauses Microsoft and Google

1. In the ChatGPT desktop app, select **Codex** from the ChatGPT dropdown.
2. Choose **Local** on the project folder. Do not choose Worktree.
3. Choose the model **GPT-6-Luna** and the effort **medium**. If GPT-6-Luna is missing, choose GPT-6.2-Sol.
4. Send the line below as your message.
5. Wait for the reply. The prompt tells it to stop within 90 minutes.

Merge jobs: the combined glossary and the cost-per-seat table. Paste into the ChatGPT desktop app, Codex:

```
Read /Users/admin/Developer/____Clarity Engine Business Setup/.claude/worktrees/chatgpt-business/13_Research_Programme/Prompts/S43_merge-glossary-and-seat-costs.md and do exactly what it says.
```

The output lands in: `13_Research_Programme/Knowledge/General_Information/GLOSSARY.md`, `13_Research_Programme/Knowledge/General_Information/e-cost-per-seat.md`, `13_Research_Programme/Knowledge/General_Information/PROJECT_INSTRUCTIONS.md`, `13_Research_Programme/Handoff/Results/R-S43.md`

You should see: The reply names `R-S43.md`. Row S43 says Done in `13_Research_Programme/STATUS.md`.

### 69. Review General Information

- Kind: Session S44
- Time: 10 min, then up to 90 min running
- Model and effort: Sonnet 5.5, high
- Needs first: S38 (Step 37), S39 (Step 38), S40 (Step 39), S42 (Step 41), S43 (Step 68)

1. Open Claude Code on the project folder.
2. Choose the model **Sonnet 5.5** and the effort **high**.
3. Send the line below as your message.
4. Wait for the reply. The prompt tells it to stop within 90 minutes.

Review the General Information files. Paste into Claude Code:

```
Read /Users/admin/Developer/____Clarity Engine Business Setup/.claude/worktrees/chatgpt-business/13_Research_Programme/Prompts/S44_review-general-information.md and do exactly what it says.
```

The output lands in: `13_Research_Programme/Handoff/Reviews/V-S44.md`

You should see: The reply starts with the verdict: PASS, FIX or FAIL. Row S44 says Done in `13_Research_Programme/STATUS.md`.

### 70. Collect your ten numbers

- Kind: Your step [Your numbers]
- Time: About 30 min
- Why: Step 72 lists any that are missing. No session may guess them.

1. Write an answer beside each of the ten lines below.
2. Keep the answers in one note.
3. Paste the note into the chat at the start of Step 72.

| No. | Brad's answer to | Needed for |
|---|---|---|
| 1 | Whether Clarity Engine is registered for GST | Pricing |
| 2 | Hours a week you can give Clarity Engine | Pricing |
| 3 | The income you want Clarity Engine to make in a year | Pricing |
| 4 | Running costs each month: AI plans, software, insurance, accounting | Pricing |
| 5 | Costs passed on to clients: tools, travel | Pricing |
| 6 | Current clients and anyone in talks, with the stage of each | Pricing |
| 7 | New clients a month you want, and how many you can serve | Pricing |
| 8 | The tools you use now for invoices, accounts, calendar and client records | Pricing and back-end tools |
| 9 | Time you would put into courses or templates that sell without you | Pricing |
| 10 | One friendly client for the pilot | The pilot |

You should see: One note with ten answers.

### 71. Release Stage 3

- Kind: Stage stop [Your decision]
- Time: 15 min
- Needs first: S44 (Step 69), Gate F2 (Step 51)

1. Open `13_Research_Programme/STATUS.md`. Check every Stage 2 row says Done, or is paused in `13_Research_Programme/DECISION_LOG.md`.
2. Open Claude Code on the project folder. Any model does this job.
3. Send the line below as your message.

Release the next rows. Paste into Claude Code:

```
I have reviewed Stage 2 and I release Stage 3. Read /Users/admin/Developer/____Clarity Engine Business Setup/.claude/worktrees/chatgpt-business/13_Research_Programme/HANDOFF_PROTOCOL.md section 8 and do what it says for a stage release: add a row to DECISION_LOG.md with my words, and change the rows under the heading "Stage 3: the audit and Phase 2" in STATUS.md from Waiting to Ready. Commit both files by name and push.
```

The output lands in: `13_Research_Programme/DECISION_LOG.md`, `13_Research_Programme/STATUS.md`

You should see: The 3 rows under that heading say Ready in `13_Research_Programme/STATUS.md`. `13_Research_Programme/DECISION_LOG.md` has a new row.

## Stage 3: the audit and Phase 2

### 72. Audit Phase 1 and re-plan

- Kind: Session S55
- Time: 10 min, then two sittings
- Model and effort: Opus 5.5, xhigh
- Needs first: S30 PASS (Step 31), S31 PASS (Step 32), S32 PASS (Step 62), S33 PASS (Step 63), S44 (Step 69), S45 (Step 42), L05 (Step 45), L06 (Step 46), L07 (Step 66), L08 (Step 67), S53 (Step 52), Gate F2 (Step 51) (a provider the decision log pauses is audited as missing)

1. Open Claude Code on the project folder.
2. Choose the model **Opus 5.5** and the effort **xhigh**.
3. Send the line below as your message.
4. Paste your ten answers from Step 70 under the line.
5. Wait for the reply. The prompt tells it to stop within 90 minutes.

Audit Phase 1 and re-plan Phase 2 (Gate 2). Paste into Claude Code:

```
Read /Users/admin/Developer/____Clarity Engine Business Setup/.claude/worktrees/chatgpt-business/13_Research_Programme/Prompts/S55_audit-phase-1-and-replan.md and do exactly what it says.
```

The output lands in: `13_Research_Programme/AUDIT_PHASE1.md`, `13_Research_Programme/PHASE2_PLAN.md`, `13_Research_Programme/Knowledge/Processed_Work/PROJECT_INSTRUCTIONS.md`, `13_Research_Programme/Handoff/Results/R-S55.md`

You should see: The reply asks you to confirm the recommended path. Row S55 says Done in `13_Research_Programme/STATUS.md`.

### 73. Approve the Phase 2 plan

- Kind: Gate 2 [Your decision]
- Time: 20 min
- Needs first: S55 (Step 72)

1. Read "What Brad needs to know" in `13_Research_Programme/AUDIT_PHASE1.md`.
2. Read "Decision for Brad" in `13_Research_Programme/PHASE2_PLAN.md`.
3. In the same chat, reply "Confirmed" or name your changes.
4. If you asked for changes, read the new version. Reply again.

The output lands in: `13_Research_Programme/DECISION_LOG.md`

You should see: A new row for Gate 2 in `13_Research_Programme/DECISION_LOG.md`, holding your exact words.

### 74. Run the Phase 2 tasks

- Kind: Phase 2 [Your numbers]
- Time: Not planned yet. Step 72 sets it.
- Needs first: Gate 2 (Step 73)
- Why: Opus writes one task file for each job after Gate 2. The pricing job needs your numbers 1 to 9, and the pilot needs number 10.

1. Open `13_Research_Programme/PHASE2_PLAN.md`. Find the first job not yet done.
2. Open the tool that job names, with its model and effort.
3. Put the task file's full path into the line below.
4. Send the line as your message.
5. Repeat for each job, in the plan's order.

Run one Phase 2 task. Paste into the tool the job names:

```
Read [full path of the task file in 13_Research_Programme/Handoff/Tasks/] and do exactly what it says.
```

The output lands in: `13_Research_Programme/Knowledge/Processed_Work/`

You should see: Each job ends with a result file in `13_Research_Programme/Handoff/Results/` and a review with a verdict.

### 75. Write the website strategy

- Kind: Session S54
- Time: 10 min, then up to 90 min running
- Model and effort: Opus 5.5, xhigh
- Needs first: Gate 2 (Step 73), Gate F2 (Step 51), S53 (Step 52), offer and prices approved in Phase 2 (you say so in the chat)

1. Open Claude Code on the project folder.
2. Choose the model **Opus 5.5** and the effort **xhigh**.
3. Send the line below as your message.
4. Wait for the reply. The prompt tells it to stop within 90 minutes.

Website final strategy. Paste into Claude Code:

```
Read /Users/admin/Developer/____Clarity Engine Business Setup/.claude/worktrees/chatgpt-business/13_Research_Programme/Prompts/S54_website-final-strategy.md and do exactly what it says.
```

The output lands in: `13_Research_Programme/Knowledge/General_Information/g02-website-strategy.md`, `13_Research_Programme/Handoff/Results/R-S54.md`

You should see: The reply asks you to confirm the recommended path. Row S54 says Done in `13_Research_Programme/STATUS.md`.

### 76. Choose the website path

- Kind: Decision [Your decision]
- Time: 20 min
- Needs first: S54 (Step 75)

1. Read the recommended path, its downside and its effort in the reply.
2. In the same chat, reply "Confirmed" or name your changes.
3. If you asked for changes, read the new version. Reply again.

The output lands in: `13_Research_Programme/DECISION_LOG.md`

You should see: A new row for the website path in `13_Research_Programme/DECISION_LOG.md`, holding your exact words.

### 77. Run the monthly re-check

- Kind: Session S56
- Time: 10 min each month
- Model and effort: GPT-6.2-Sol, medium (fallback GPT-6.1-Sol)
- Needs first: S55 (Step 72) (run again each month)

1. In the ChatGPT desktop app, select **Codex** from the ChatGPT dropdown.
2. Choose **Local** on the project folder. Do not choose Worktree.
3. Choose the model **GPT-6.2-Sol** and the effort **medium**. If GPT-6.2-Sol is missing, choose GPT-6.1-Sol.
4. Send the line below as your message.
5. Wait for the reply. The prompt tells it to stop within 90 minutes.

Monthly re-check. Paste into the ChatGPT desktop app, Codex:

```
Read /Users/admin/Developer/____Clarity Engine Business Setup/.claude/worktrees/chatgpt-business/13_Research_Programme/Prompts/S56_monthly-recheck.md and do exactly what it says.
```

The output lands in: `13_Research_Programme/Handoff/Results/R-S56-<year>-<month>.md`

You should see: The reply says how many topics are stale. Row S56 stays Ready in `13_Research_Programme/STATUS.md`.

## Use when needed

### Fix what a review found

Use this when a review says FIX. Two fix rounds at most for one task.

1. Open the tool that wrote the work: Codex or Claude Code.
2. Choose the model and effort from that session's step on this page.
3. Fill the two blanks in the line below: the review file and the session.
4. Send the line as your message.
5. Send the review step's line again, ending with: `Re-review after fix round 1.` Use 2 for a second round.

Fix only what a review marked FIX. Paste into the tool that wrote the work:

```
Read /Users/admin/Developer/____Clarity Engine Business Setup/.claude/worktrees/chatgpt-business/13_Research_Programme/Prompts/FIX_from-a-review.md and do exactly what it says. Review file: V-___. Session to fix: ___.
```

You should see: The fixed row's Review cell says "fix 1 done, awaiting re-review" in `13_Research_Programme/STATUS.md`. After the re-review it says PASS.

### Carry on a stopped session

1. Find the row marked Stopped in `13_Research_Programme/STATUS.md`.
2. Open a new chat in the same tool, with the same model and effort.
3. Send the same line from that step again.

You should see: The result file has a new heading that starts "Continued on".

### When something goes wrong

| What happened | What to do |
|---|---|
| A model is missing from the picker | Choose the fallback the step names. The session notes it in its result file. |
| GPT-6.1 Terra is missing | Stop. The plan names no fallback for it. In Claude Code, say: "GPT-6.1 Terra is not in the Codex picker. Recommend a model for the live tests." |
| The effort is worded differently | Pick the nearest one. The session says which in its result file. |
| A session says a need is not met | Do the step it names first. |
| A session asks whether a gate is approved | Answer in that chat. It writes your words into the decision log. |
| You closed a chat before approving its gate | The next session that needs the gate asks you. Answer it there. |
| A review says FAIL | Read the recommendation in the review file. Reply with your decision. |
| A third fix round is needed | Stop fixing. Read the recommendation and decide. |
| Attaching a file to Deep research does not work | Paste the whole text of the prompt file into the chat instead. |
| Your Deep research counter shows none left | Wait for it to reset. The steps that file its reports cannot start without them. |
| Computer Use cannot do a step in a live test | Click it yourself. Tell the session what you see. |
| Something private shows in a screenshot | Tell the session. It deletes the picture and takes it again. |
| A push fails | Open Claude Code. Paste the session's reply and ask it to fix the push. |
| You want one rule changed in every prompt | Ask Claude Code for one search and replace across `13_Research_Programme/Prompts/`. The 65 prompts share their rule blocks word for word. |

### Words used on this page

- **Session**: One chat that does one job from one prompt file.
- **Prompt file**: The file a session reads. All 65 are in `13_Research_Programme/Prompts/`.
- **Result file**: What a session did, with its checks. Named `R-` and the session code.
- **Review file**: A second tool's check of that work. Named `V-` and the review's code.
- **PASS, FIX, FAIL**: The three verdicts a review can give.
- **Gate**: A decision only you can make. There are five.
- **Stage stop**: A pause until you release the next rows in `13_Research_Programme/STATUS.md`.
- **Codex**: A mode inside the ChatGPT desktop app. It works on the project folder.
- **Local**: The Codex setting that works in the project folder itself. Never choose Worktree.
- **Deep research**: A ChatGPT tool that reads many sources and writes one report.
- **`STATUS.md`**: The queue. One row for each session, with its state.
- **`DECISION_LOG.md`**: One row for each decision you approve.

## Not checked

1. No prompt has been run. The two checker scripts do not exist until Step 2 builds them.
2. Model names come from the prompts. Whether each one shows in your picker is not confirmed.
3. Your Deep research allowance.
4. Usage cost in dollars, and the Google Workspace price.
5. Step times are estimates. The 90 minutes is each prompt's stop rule, not a measured time.
6. The words the Codex screen uses for Local and for choosing the folder.
7. Whether a Deep research task can run while Codex runs in the same app.
8. The wording of the three release lines is this guide's own. The protocol sets the action, not the words.

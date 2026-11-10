Setup plan purpose check and realignment: resume Clarity Engine from 00_Governance/Sessions/Prompts/2026-11-10-SETUP_PLAN_PURPOSE_REALIGN.md.

Written 10 November 2026, 3:55 PM NZDT. Replaces `2026-11-10-SETUP_PLAN_STEP1_REVIEW.md` as the next step (that prompt is kept; step 1 stays in Review and is not approved).

Task ID and status: CE-SETUPPLAN-PURPOSE-20261110, not started. Assessment first, then a short plan, then (only after Brad agrees) the changes.

Recommended next-session model: Claude Opus 5.5.
Reasoning level: high.
Reason: this re-examines what the setup plan is for and how it relates to the main assessment form, so the answer reshapes the form, the cards and the builder together.

## Why this session exists

Brad opened the ChatGPT Business sample (CE-DEMO-03) and said parts of the plan "don't make a lot of sense". His words, kept close:

1. "Plan last seen in the account": "what does this mean?"
2. "What information needs protecting?": is this the result of asking the client, or a fixed best practice list? "The way this is positioned doesn't seem right. What is supposed to be done with that info? Just tell the client, or if it is asking the client, they may have no idea?"
3. "Who checks your backups or can help confirm how files would be recovered?": "How is this an executable part of the plan? Isn't that information part of the larger initial form? In this form it should be the solution and best practice setup advice and steps to achieve the recommended setup."
4. The general point: "This doc is supposed to be a setup guide. Why are there still questions to ask when it is supposed to be the executable plan? Am I missing something?"

Brad asked for: examine these things, assess the overall Setup Plan and its purpose, align the purpose to the current setup plan, and address the issues.

Brad's instinct looks right on the evidence below. Do not defend the current design. Test it, and say plainly where he is right.

## What the code does today (checked on 10 November 2026, builder branch `claude/form-platforms-chatgpt-20261030`)

- All three lines are questions from the main assessment form, in `model.py` lines 67 to 69: `platform.seen_date` ("When was the plan last seen in the account?"), `protection.information`, `protection.backup_help`.
- `pack.py` (around lines 440 to 470) copies the owner's answers back into the plan as table rows, in "Your AI at a glance" and "Protect first". Any answer the owner left blank prints "I don't know yet" and is added to a "Still to find out" list.
- So the plan mixes two jobs: it replays what the form collected (a record), and it tells the facilitator what to do (a guide). The "Still to find out" lists are the form's unanswered questions showing up again inside the guide.
- The approved outputs plan (`02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/revisions/CE-FORM-PLATFORMS-MACWIN-20261030/OUTPUTS_PLAN.md`, D-OUTPUTSPLAN-20261103) says the setup plan holds "the account profile, then each setup item in a safe order. Protection first ... Each item says available, not on this plan, or check first, and who must agree. A change record at the end." It also says protection gaps the client left blank are listed as "still to find out". Check whether that approved wording itself caused the problem, and say so if it did.
- The October guides and the step 1 coverage work (CHANGE_PLAN.md and ASSESSMENT.md in `02_Discovery/Review/CE-SETUPPLAN-COVERAGE-20261110/` on `claude/website-rethink-20261104`) added more "write down this" boxes and "Check before setting up" topics. Step 1 deliberately made the three new topics record-only. Brad's feedback may apply to those too.

## Objective

1. Decide, with evidence, what the setup plan is for and who uses it, in plain words. Working hypothesis to test, not assume: the plan is the facilitator's executable guide for one business. It takes the answers already collected in the main form as inputs and says what to set, in what order, and how to check it. It does not collect information the form should have collected.
2. Sort every item in the current plan into one of four kinds, and show the list to Brad:
   - Input from the form, shown once as a short "what we know" summary, not as questions.
   - Recommended setting or action, with the best practice reason and the steps to do it (this is the plan's real content).
   - A check the facilitator does on the day, written as Do this, Check this, Expected result, with somewhere to tick or write the result (for example "open Settings, find the plan name, write it down" is a step, not a question).
   - A gap that should have been answered in the form: move it back to the form, or drop it.
3. Answer Brad's three examples specifically:
   - "Plan last seen in the account": decide whether it is a form question at all. Likely meaning: the date someone last looked at the plan in the account, to show the card is still current. If it only exists to keep the card honest, it belongs in the facilitator's first check ("confirm the plan shown in the account matches the card, write today's date"), or in the plan's header, not as a question to the owner.
   - "What information needs protecting": decide if it should be an owner question (their own answer, in their words), a fixed best practice list Clarity Engine supplies (customer details, staff records, prices, banking, passwords, health or legal material, anything under client confidentiality), or both. Likely best: a short standard list the plan shows with the setting each item drives, with the owner's own list as an addition. Say what each item changes in the setup (for example what must never go into a Project, a folder the AI can open or a connected app). An owner who "has no idea" must still get a usable result from it.
   - "Who checks your backups": decide whether this is an assessment question (the form already records it) or a setup action. Brad's view: the plan should give the recommended setup, such as how to export or keep a copy of what is in the AI account, where the real records live (the systems of record stay separate from the AI), and who is named responsible. Check the current provider help pages for export and retention before writing steps; do not invent steps.
4. Check the same four kinds across the whole plan: the at a glance page, Protect first (including the three new topics), the setup steps pages, the business rules page and "What we found". Find every place a question or "Not found out yet" appears inside what should be an executable step, and decide for each: keep as a result box on a step, move to the form, or remove.
5. Rewrite the purpose in one short paragraph for the plan's background record, then align the current plan, the form and the cards to it. Keep the typing boxes where they record a result of doing a step. Remove them where they only repeat a question.
6. Work out what a plan looks like when the owner gave few or no answers. A good plan must still read as a plan with recommended steps, with defaults stated, not as a list of blanks.

## Sources, in order

1. This prompt and Brad's four points above.
2. The builder branch, worktree `.claude/worktrees/chatgpt-business` (last commit d35e6f35; run `git log -3` and `git status` first): `model.py`, `pack.py`, `platform_cards/chatgpt.json` 1.4, `platform_cards/claude.json` 0.5, and the three samples in `02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/revisions/CE-SETUPPLAN-STEP1-20261110/sample/` (CE-DEMO-02, 03, 04). Read the current CE-DEMO-03 page as an owner and as a facilitator.
3. `OUTPUTS_PLAN.md` (D-OUTPUTSPLAN-20261103), `REVIEW.md` for step 1, and `02_Discovery/Review/CE-SETUPPLAN-COVERAGE-20261110/` (ASSESSMENT, CHANGE_PLAN, BACKGROUND) in the main copy on `claude/website-rethink-20261104`.
4. The October Claude guide pair and any other earlier setup guide the assessment listed as having protection or folder steps, to reuse what already reads as an executable step. List earlier Review assets before rebuilding (CE-136 CE-OPP-136-02).
5. `03_Security/` baseline and `09_Document_Templates/Review/CE-AIPOLICY-20261106-b1e4/` for the best practice list of protected information, and for what may go into a folder or connected app. Cite, do not copy.
6. Provider help pages only for the specific settings the new steps name. Record page, date and what was read. Say what was not checked.

## Approvals in force

D-OUTPUTSPLAN-20261103 (the plan, now being questioned), D-DOCHEADER-20261110 (look, header and layout stay as approved), D-SETUPPLAN-COVERAGE-20261110, D-SETUPPLAN-CHANGEPLAN-20261110 (what was built; contents not approved), D-PLATFORMCARDS-20261030, D-DOCSTYLE-MASTER-20261107, D-AIPOLICY-B1-20261107.

Step 1 contents remain Review. Nothing here is approved by Brad's feedback. Do not record it as approval or rejection until he says.

## Constraints

- Assessment and plan first. No changes to the form, cards or builder until Brad agrees the plan for them. Review is separate from permission to change.
- Keep the approved look, header and typing-box styling, the safety refusals and the old-record carry-over.
- Plan content stays "Check before setting up" where the card has not been researched. Do not write executable steps for a setting that has not been checked against the provider's current help page. Say so on the page.
- Do not invent prices, dates, commitments or benefits. No provider claims without a dated source.
- Systems of record stay separate from AI. Minimum access. Nothing connects, deletes or changes on the day without the owner's agreement.
- Client-facing copy: less is more. Plain NZ English, no em dashes, no emojis. Explain as to a 10-year-old, respecting an adult. Fictional sample data only.
- Tests (when changes are later approved): from the worktree form folder, `"<main copy>/02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/.venv/bin/python" -m unittest`. Expect 198 tests with the same 9 local-file failures; any new failure stops the change.
- Shared records on `claude/website-rethink-20261104` in the main copy. Take `.git/clarity-engine-save.lock` first.

## Output and location

- `02_Discovery/Review/CE-SETUPPLAN-PURPOSE-20261110/ASSESSMENT.md` in the main copy: one short page for Brad. It leads with Done, Next, Decision needed. It answers his four points in plain words, says where he is right, shows the sorted list of items (four kinds), and recommends one realigned purpose and a change plan in outline. `BACKGROUND.md` beside it holds evidence, sources, dates and the full item-by-item sort.
- Brad's choices recorded in the assessment with date and scope, then a change plan (what changes in the form, the cards and the builder, in what order, with tests), as in the step 1 session.

## Checks

- Every item in the current plan appears once in the sort, with its kind and its decision.
- Every recommended step is traceable to a card feature, a provider page read on a stated date, or the project's security baseline or AI policy. Anything else is marked as not checked.
- Read the realigned outline as a facilitator with no AI knowledge: can they do it in order without asking the owner a new question? Read it as an owner who answered almost nothing in the form. Record that this is a read-through, not a trial.
- If Brad later approves changes: rebuild the three samples, rerun the whole suite, check the changed pages in the Cursor browser at 375 px and 1000 px.

## Next action

Start by reading the CE-DEMO-03 plan page and `pack.py`, then write the ASSESSMENT.md. Give Brad the one-page assessment and a direct recommendation with a choice, using a question form for the options.

## Approval gate

Brad agrees the purpose and the sort. Only then plan, and after the plan is approved, build. Still waiting regardless: client use, step 2 (real steps for folders, connected apps and the permission setting) unless this session's agreed plan folds it in, Claude then ChatGPT card rechecks, the writing voice and design rules methods, the training plan and the button.

## Close-out

Manifest, checkpoint, successor prompt, NEXT_SESSION_MANIFEST, NEXT_SESSION, FIND_IT if a current file is added, scope summary (this may change the setup plan's stated purpose), CE-136 evidence if a pattern repeats (a plan that replays form answers). CE-130 save of shared records on `claude/website-rethink-20261104`.

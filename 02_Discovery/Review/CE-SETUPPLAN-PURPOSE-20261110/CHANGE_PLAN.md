# Change plan: finish the form first, then make the documents

10 November 2026, 4:45 PM NZDT. Task CE-SETUPPLAN-PURPOSE-20261110. Writer: Claude (Cursor). Status: APPROVED as a plan (Brad, 10 November 2026, 4:50 PM, D-SETUPPLAN-FORMFIRST-20261110). Approval covers building parts 1 and 2 as written and the one-line outputs plan change. The "What we found" tidy-up stays for later (Brad's choice).

**Done:** Brad set the rule (the main form must be complete before any document is made), answered what counts as complete and approved this plan. See [ASSESSMENT.md](ASSESSMENT.md).
**Next:** the next session builds part 1 (the completeness check and the form screens), then Brad reviews.
**Decision needed:** None.

## The rule, in plain words

1. The owner fills in the main form. It shows how many questions are still open and lists them. The owner can save and come back.
2. A question is open if it is blank, "I don't know yet", "Leave for later" or "Conflicting answers". "Prefer not to answer" counts as answered, because the owner has the right to say no. The documents then use the safe default and say the owner chose not to answer.
3. Questions that only appear after a choice (such as "Which other part?") count only when they are showing.
4. When nothing is open, the owner's part is complete.
5. Brad then does his review: the Summary questions, and at least one piece of work walked through in the workflow section. Only Brad can add workflows, so this sits in his step.
6. Only then can documents be made: the setup plan, the training plan, the workflow sequences and each person's focus page. Until then the builder refuses and lists what is open.

The discovery report is different. It is Brad's working view of the answers, so it still works on an unfinished form and keeps listing gaps. That is its job.

## Part 1. The form (first)

| Change | Why |
|---|---|
| A status line at the top of each section: "3 questions still open here", with each one linked. | The owner sees what is left without hunting. |
| The finish screen lists every open question. "Leaving a question blank is fine" is removed. The owner can still save and finish later. | Brad's rule. |
| One completeness check in `model.py`, used by the form, by Brad's screen and by every document builder. | One rule, one place. |
| Brad's screen shows three states: owner part open (with count), owner part complete and waiting for Brad's review, ready to make documents. | Brad knows when to step in. |

### Four questions an owner cannot answer, rewritten

| Now | Change to | Why |
|---|---|---|
| "When was the plan last seen in the account?" | Removed from the form. It becomes the first step in the setup plan: open Settings, check the plan name matches, write today's date. | Checking the account is the facilitator's job on the day. |
| "What setup checks are still needed?" | Removed. Working out the checks is what the setup plan does. | An owner cannot know this. |
| "What information needs protecting?" (a typing box) | A tick list taken from the AI policy's "Never put these into AI" list: customer contact details; passwords and login codes; bank, card and payment details; IRD, licence and passport numbers; health information; staff pay and personal matters; anything a customer or contract says is confidential; something else (type it). "None of these" is allowed. | An owner with no idea can still tick what the business holds. Each tick drives a setting in the plan. |
| "Who checks your backups or can help confirm how files would be recovered?" | "Who looks after backups of the business's files?" with choices: me (the owner); someone else in the business; an outside IT company; nobody does this yet. | "Nobody yet" is a real answer. It tells the plan to recommend a backup step. |

"Who can help with signing in?" gets the same choices as backups.

Old records keep their earlier typed answers in history (the same way earlier questions were retired). Brad sees the old wording and picks the new answer with the owner. Nothing is guessed from old text.

## Part 2. The documents

| Change | Why |
|---|---|
| The setup plan builder refuses an unfinished form and lists the open questions. Nothing is saved, the same as its other refusals. | Brad's rule. |
| The builder uses the same permission check as the discovery report. | It skips that check now. All three samples would be refused by the report but still build a plan. |
| "I don't know yet", "Still to find out" and "Plan last seen in the account" come out of the plan. | They cannot happen once the form is complete. |
| "What needs protecting" becomes a short "what we know" summary plus what each answer changes in the setup. For example, ticking customer details sets the rule for what goes into a project. "Nobody looks after backups" adds a backup step. | The plan gives advice and steps, not questions. |
| The three samples are rebuilt from fully answered made-up records. | They should show what a finished plan looks like. |

The backup and export steps need checking against each provider's help pages before they are written. Until then that step prints as "Check before setting up". No steps are invented.

## Not in this plan (kept for later)

- "Check before setting up" topics that come from Clarity Engine's unfinished card research (3 in CE-DEMO-03, 14 in CE-DEMO-04). These are our homework, not the client's. Already queued as the Claude then ChatGPT card rechecks.
- The "What we found" page has about 50 "Not found out yet" lines before the day starts. A follow-up could show only what was actually recorded, or fold it into the change record. Brad to say if he wants it in this round.
- The training plan, workflow sequences and focus pages are not built yet. They will use the same completeness check when they are.

## Change to an approved plan

The outputs plan (D-OUTPUTSPLAN-20261103) says "every protection gap the client left blank is listed as still to find out". Approving this plan replaces that line with: "The setup plan is made only from a finished form. It holds no unanswered questions." The rest of the outputs plan stays as approved.

## Order and checks

1. Completeness check in `model.py`, with tests: blank, "I don't know yet", "Leave for later" and conflict count as open; "Prefer not to answer" counts as answered; hidden follow-on questions do not count; Summary and a workflow are needed for documents but not for the owner's part.
2. Form screens: status lines, the finish list and Brad's three states. Checked in the browser at 375 px and 1000 px.
3. The four question rewrites, with old-record carry-over tests.
4. Builder: refusal, permission check, removed lines, protection summary. Samples rebuilt.
5. Whole test suite: expect today's 198 tests with the same 9 local-file failures, plus the new tests passing. Any new failure stops the change.

Each part goes to Brad for review before the next. Built on branch `claude/form-platforms-chatgpt-20261030`.

## What approval permits and what still waits

Approval permits: building parts 1 and 2 as written, and the one-line change to the outputs plan.

Still waits: client use, card rechecks, provider research for backup and export steps, the training plan, workflow sequences, focus pages and the button.

Sources: [ASSESSMENT.md](ASSESSMENT.md); `model.py`, `pack.py` and `web/app.js` on `claude/form-platforms-chatgpt-20261030` at d35e6f35; `OUTPUTS_PLAN.md` (D-OUTPUTSPLAN-20261103); AI policy template section 3 (`09_Document_Templates/Review/CE-AIPOLICY-20261106-b1e4/AI_POLICY_TEMPLATE_v0.1_Review.md`).

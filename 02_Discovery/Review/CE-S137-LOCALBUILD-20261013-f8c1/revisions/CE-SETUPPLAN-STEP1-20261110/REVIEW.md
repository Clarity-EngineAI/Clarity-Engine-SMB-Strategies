# Setup plan coverage, step 1: review

CE-SETUPPLAN-STEP1-20261110. 10 November 2026, 3:25 PM NZDT. Status: Review. Built from the prompt `00_Governance/Sessions/Prompts/2026-11-10-SETUP_PLAN_STEP1_BUILD.md`, following the approved plan `02_Discovery/Review/CE-SETUPPLAN-COVERAGE-20261110/CHANGE_PLAN.md` in the main copy, branch `claude/website-rethink-20261104` (Brad, 10 November 2026, D-SETUPPLAN-CHANGEPLAN-20261110). Branch `claude/form-platforms-chatgpt-20261030`.

## In plain words

- **The main assessment form** now asks the owner to tick every AI service the business uses, then asks the plan, whose account it is and who can change the settings for each one. It also asks which apps that work on the computer or write code are used (ChatGPT Work, Codex, Claude Cowork, Claude Code). Claude Ultra is now a plan choice.
- **Three new topics** sit under Protect first in every setup plan: Connected apps, Folders the AI can open, and How much it may do without asking. Each is "Check before setting up": no steps yet, only boxes to write down what is there. The first box always asks whether there is one yet, because many businesses will not have one. Nothing is made, connected or changed on the day.
- **Your AI at a glance** replaces the old account profile page. It adds a box for who uses it and on which computer, and a line for each work app.
- **Business rules this setup uses** replaces the account instructions page. It names the AI policy, writing voice, design style rules and account instructions, with boxes for version, where each is kept and whether the owner agreed. It never copies the documents themselves. It lists the work accounts, such as "ChatGPT Business" and "Claude Pro".
- **One plan for several services.** A business using ChatGPT and Claude gets one file with a steps page for each. Boxes on the two pages are separate, so writing about ChatGPT memory never fills in Claude memory.

## Look at

1. [CE-DEMO-03, ChatGPT Business](sample/CE-DEMO-03/outputs/CE-DEMO-03_chatgpt-1.4_setup-plan.html). The one-service plan, ChatGPT.
2. [CE-DEMO-02, Claude Team](sample/CE-DEMO-02/outputs/CE-DEMO-02_claude-0.5_setup-plan.html). The one-service plan, Claude.
3. [CE-DEMO-04, ChatGPT Business and Claude Pro](sample/CE-DEMO-04/outputs/CE-DEMO-04_chatgpt-1.4_claude-0.5_setup-plan.html). Two services in one plan. Cowork is used.

All three are the same made-up business, Kererū Lane Framing.

Look for:
- A new topic or box an owner could not answer, especially one that assumes a folder, connected app or setting already exists.
- Anything on the business rules page that reads as if the policy, voice or design rules are already written.
- In the two-service plan: anything that makes it unclear which service a step or box is about.

## What approval permits

Approving permits using the new form questions, the three new topics, the at a glance and business rules pages, and two-service plans in setup plans. It does not permit: use with a client, step 2 (real steps for folders, connected apps and the permission setting), card research beyond "Check before setting up", the writing voice and design rules methods, the training plan or the button.

## Choices made while building

The plan said to choose the safer option if a detail proved wrong, and to say so here.

1. **Codex "not known" in CE-DEMO-04 could not be shown.** The plan asked for Codex as not known. Once the owner answers the work apps question, any app not ticked reads "Not used. Ask before anyone starts using it." So Codex shows as not used, with the line to ask first. "Not known yet" only shows when the question is unanswered or answered "I don't know yet".
2. **The same card given twice is refused.** Not in the plan. It stops a plan printing one service's steps twice.
3. **The two "who uses it" boxes name their service** in a two-service plan ("Who uses ChatGPT, and on which computer"). Two boxes with the same name next to each other would sound the same to a screen reader.
4. **Warnings name their service** in a two-service plan, such as "Claude: Which account types the Pro plan covers has not been checked."
5. **A service without a card** (such as Gemini) gets one line on the at a glance page and its name only in the work accounts list ("Gemini"), with no plan name, because Clarity Engine has not checked its plans.
6. **How much it may do without asking**: its plain line gained "If it does not show in the account yet, tick no. Nothing is changed today." so it matches the other two new topics.
7. **Business rules boxes** on What we found carry their row name, such as "Writing voice: Version or date", because the three rows share box names.
8. **Still to find out** lists each service's plan, account and settings answers, then the shared ones (where it is used, plan last seen).
9. **Claude card 0.5** was made in step A (Ultra added, so the form and card agree) and the three new topics were added to the same version in step B. ChatGPT card is 1.4.
10. **The form's browser code changed by one line** (`web/app.js`) so "None yet" and "None of these" clear the other ticks, the same way "I don't know yet" already did.
11. **One older test changed**: `test_first_corrections.py` counts the form's questions (112 to 147) and now gives tick-box questions a list answer. The plan said no other test would change; this one counts every question, so it had to.

## Checks

- Python tests, whole suite, before and after each step: 183 before, 190 after step A, 195 after step B, 198 after step C. The same 9 fail every time, all needing files this separate copy does not have (PDF fonts and picture add-ons, the logo file, a local blank database). The plan expected 151 and 7; the suite had grown since, and 2 more need the PDF font. No new failure.
- `test_coverage.py`: 15 new tests, all pass, covering plan tests 1 to 11 (test 12 was replaced by test 5 in step C, as the plan said).
- Old records: a record saved with only the old one-service answers builds exactly the same plan as the new answers, and keeps its old answers.
- One-service plans did not change in step C: CE-DEMO-02 and CE-DEMO-03 rebuilt byte for byte the same.
- Form, in the Cursor browser: ticked services, saw each service's questions appear, saw "None yet" and "None of these" clear the other ticks and the reverse, saved and reloaded Claude Ultra.
- CE-DEMO-04 in the Cursor browser at 375 px: typed into a box, picked choices on both services' pages, reloaded and the answers were still there. A Claude choice did not tick the ChatGPT one. No sideways scroll. At 1000 px: header unchanged, at a glance split by service, print view with What we found grouped under each service. Test answers cleared afterwards.
- Read through the new topics, at a glance and business rules text as a non-technical owner.

## Not checked

- The Node browser checks (`test_question_retention.cjs`, `test_save_feedback.cjs`, `browser_check.mjs`). The first fails the same way on the unchanged code; the other two need settings and a browser runtime this separate copy does not have. The form was tried by hand instead.
- Help pages: no new reading. The three new topics are "Not checked" on every plan, citing only sources already read for the assessment.
- Printing to paper, other browsers, a real phone, a real screen reader, a real account or a real owner. A read-through is not a trial with an owner.

## Files

- `model.py`: services question, per-service plan, account and settings questions, work apps question, Claude Ultra, old records carried forward.
- `web/app.js`: one line, "on its own" choices.
- `pack.py`: three new topics, at a glance and business rules pages, several cards in one plan.
- `platform_cards/chatgpt.json` 1.3 to 1.4, `platform_cards/claude.json` 0.4 to 0.5.
- `test_coverage.py` (new), `test_setup_plan.py` (two counts, as planned), `test_first_corrections.py` (see 11 above).
- Samples in `sample/`. Older samples in other revision folders are untouched.

Commits: c476f3eb (step A), c08da06e (step B), 945bf043 (step C), and this file (step D).

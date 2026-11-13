# Form wording fixes: resume Clarity Engine from 00_Governance/NEXT_SESSION.md.

13 November 2026, 10:55 PM (NZDT).

- Task ID: CE-FORMWORDING-20261113. Status: Brad chose the wording; ready to apply. Manifest version: check the header of `PROJECT_MANIFEST.md`.

## Objective
Apply Brad's chosen wording from the table "Brad's choices from the walkthrough" in `02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/revisions/CE-FORMCONTEXT-20261113/READ_THROUGH.md`. This session covers wording and hints only:
1. Examples and hints: "What would you like help understanding", reply style (one example per style plus "This sets how the AI answers you"), "Where will people use it", "Which plan is each one", enquiries missed or delayed, what changes when usual steps fail.
2. Reword the AI-on-the-computer question to: "Do you currently have any AI tools that open your files or run tasks by themselves?" Keep the plain line per tool name.
3. "Follow one ordinary piece of work": replace "workflow" with "Add the steps below" and a short example.
4. Workflow builder: plain hint and a short example on each field. Keep the builder itself.
5. Ask / Check / Write down facilitator notes on every section, shown to Brad only (the Summary note is the pattern).

## Sources
Worktree `.claude/worktrees/chatgpt-business`, branch `claude/form-platforms-chatgpt-20261030`; `model.py`, `web/app.js`, `outputs.py`. Read `READ_THROUGH.md` first.

## Approvals and limits
Approved: the wording in Brad's table (chat, 13 November 2026). Not in this session (see `2026-11-13-FORM_QUESTION_CHANGES.md`): business areas ranking, planned/checked/approved split, private areas tick list, frustrations tick list. Not approved: release, publication, setup plan builder part 2. NZ English, no em dashes. Edit in place, no backup copies. Do not commit unless asked.

## Checks
Update any test that names a changed label. Rerun the form tests (the 7 known failures come from missing PNG/PDF libraries). Retake screenshots of changed sections with the mock record (`mock/README.md`).

## Next action and gate
Brad reviews the screenshots. The bigger changes wait for his go-ahead.

Recommended next-session model: Claude Sonnet 5.5
Reasoning level: medium
Reason: wording and hint edits in the existing form.

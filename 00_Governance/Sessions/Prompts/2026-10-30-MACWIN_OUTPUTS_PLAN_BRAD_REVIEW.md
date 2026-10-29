Outputs plan review and setup plan build: resume Clarity Engine from 02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/revisions/CE-FORM-PLATFORMS-MACWIN-20261030/REVIEW.md.

In plain words: both platform cards now hold Mac and Windows steps, and the four one-button outputs are planned. Brad's review of the plan is open. Nothing is built.

Model: Claude Opus 5.5, reasoning high. Reason: the first output (setup plan) changes the pack builder and its tests.

## Status

- Task CE-FORM-PLATFORMS-MACWIN is in REVIEW. Commit 2db1b629 on branch `claude/form-platforms-chatgpt-20261030`, in the separate copy at `/private/tmp/ce-platforms-macwin-save`. Not pushed: the save lock could not be read (a deny rule blocks it) and Codex held it earlier on 30 October.
- 166 tests pass.
- The ChatGPT card and sample pack review (CE-FORM-PLATFORMS-CHATGPT) is still open too.
- Shared records (PROJECT_MANIFEST.md, NEXT_SESSION.md, NEXT_SESSION_MANIFEST.md, FIND_IT.md) not updated. Add both tasks when the lock is free, and fix FIND_IT.md line 42 to point at the current form.

## Decisions waiting on Brad

1. Approve the outputs plan and its build order (setup plan first).
2. The new staff question "How comfortable are you using AI?" for the focus-areas output.
3. Who sees each person's focus page. Proposed: the owner and that person only.

Approval of the plan permits building output 1, the setup plan, only.

## Next action

1. Check the save lock is free, then push the branch and update the shared records.
2. Ask Brad to review, using the review file above.
3. Once approved, build the setup plan from OUTPUTS_PLAN.md section 1, with tests, then Brad's review.

## Rules

- No real client data. No changes to any real account.
- A card is written from that provider's own pages, never copied from another card.

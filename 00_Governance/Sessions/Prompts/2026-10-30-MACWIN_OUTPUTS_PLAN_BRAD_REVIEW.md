Staff skills check strategy, then outputs plan review: resume Clarity Engine from 02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/revisions/CE-FORM-PLATFORMS-MACWIN-20261030/REVIEW.md.

**DONE (marked 14 Nov 2026 by audit 2 part 2, CE-AUDIT2-20261114; evidence: 703e7ae2, 27f81cae). Do not resume from this file. The live handoff is `00_Governance/NEXT_SESSION.md`.**

In plain words: both platform cards now hold Mac and Windows steps, and the four one-button outputs are planned. Brad's review of the plan is open. Nothing is built.

Model: Claude Opus 5.5, reasoning high. Reason: the first output (setup plan) changes the pack builder and its tests.

## Status

- Task CE-FORM-PLATFORMS-MACWIN is in REVIEW. Commit 2db1b629 on branch `claude/form-platforms-chatgpt-20261030`, in the separate copy at `/private/tmp/ce-platforms-macwin-save`. Not pushed: the save lock could not be read (a deny rule blocks it) and Codex held it earlier on 30 October.
- 166 tests pass.
- The ChatGPT card and sample pack review (CE-FORM-PLATFORMS-CHATGPT) is still open too.
- Shared records (PROJECT_MANIFEST.md, NEXT_SESSION.md, NEXT_SESSION_MANIFEST.md, FIND_IT.md) not updated. Add both tasks when the lock is free, and fix FIND_IT.md line 42 to point at the current form.

## Brad's direction, 30 October 2026 (plan approval held until this has a strategy)

Brad will not approve the outputs plan until there is a strategy for a staff skills check. His words, in short: a quick, simple test for each staff member, perhaps multiple choice, giving a competency score. Separate from the form but linked to it: when the owner lists staff, a test goes to each. After the form and tests, one button builds a group training plan (common gaps, so a group of more than about 5 is not taught what half already know) and a plan for each person, tailored to the AI service they use. Plug and play, no ongoing admin for Brad. Stage one brainstorm only.

What he sees in most people: no projects, memory not set, weak prompting, chats that run too long, one huge chat list nobody can search, no tuning for short answers, no next-session prompts for ongoing work.

Claude's proposal, given in chat and not yet confirmed: a 5-minute phone check linked by client code and person number; "look and tick" plus "which would you do" questions; a score for each topic, not one total; topics: account instructions and reply style, projects, memory, chat habits, prompting, ongoing work, checking answers, privacy, files and apps; a topic goes to group training when about half score low, otherwise one-to-one; staff who know a topic skip it or help; retest after 6 weeks. Concerns: staff privacy (owner sees group summary and focus lists, no side-by-side scores), sending links needs hosting and email (a separate decision), only ChatGPT and Claude have cards, staff may use a different AI or plan.

Recommended next step: write the topic list and 2 or 3 sample questions per topic for Brad's review, before any build.

## Decisions waiting on Brad

1. Confirm the skills check path above, then approve the outputs plan and its build order (setup plan first).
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

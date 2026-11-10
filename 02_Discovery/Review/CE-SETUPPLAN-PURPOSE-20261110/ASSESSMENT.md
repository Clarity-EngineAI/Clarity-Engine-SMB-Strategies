# Setup plan purpose: the form must be complete first

10 November 2026, 4:30 PM NZDT. Task CE-SETUPPLAN-PURPOSE-20261110. Writer: Claude (Cursor). Status: Review. Assessment only. Nothing in the form, cards or builder has changed.

**Done:** checked how the main form, the setup plan builder and the approved outputs plan connect.
**Next:** Brad answers the decisions at the end. Then Claude writes a change plan for the form first.
**Decision needed:** what counts as a finished form (see the end).

## Brad's direction (10 November 2026, his words kept close)

"The initial larger form is supposed to be completed in full. If there are unanswered questions in that form, then it is not complete and should indicate this and list unanswered questions. Once that form is fully completed, these sorts of documents (AI Setup Plan, Training Guide for staff and so on) should all be automatically generated. So it's the main form that needs to be amended, not the setup guide."

## Is Brad right?

Yes. The last handover aimed the fix at the setup plan (sort its items, design a plan for an owner who answered almost nothing). That treats missing answers as the plan's problem. They are the form's problem. With Brad's rule, a plan built from a half-empty form never exists, so it never needs "Still to find out" or "I don't know yet".

## What the code does today

| Part | What happens now |
|---|---|
| Form finish screen (`web/app.js` line 207) | Tells the owner "Leaving a question blank is fine". Nothing says the form is incomplete or lists what is open. |
| Form questions (`model.py`) | The form already knows which questions are required (main questions, not follow-ups, staff or permissions). Nobody checks them. |
| Setup plan builder (`pack.py`) | Builds from any saved record. Blanks print as "I don't know yet" and a "Still to find out" list. |
| Approved outputs plan (D-OUTPUTSPLAN-20261103) | Says "when a client's form is finished, one button makes four documents", but never defines finished. Its setup plan check requires blanks to be listed as "still to find out". That wording caused the problem and needs Brad's amendment. |

Evidence: the CE-DEMO-03 sample has 33 required questions. 12 are answered, 20 are blank and 1 is "I don't know yet". A full plan was still built from it. CE-DEMO-02 and 04 are the same.

## Two things Brad's rule does not fix on its own

1. **Questions an owner cannot answer.** "When was the plan last seen in the account?" and "What setup checks are still needed?" are facilitator jobs, not owner questions. "What information needs protecting?" and "Who checks your backups?" leave an owner with no idea stuck. If completeness is required, these must be rewritten so every question has a real answer an owner can give, such as a tick list of common information types, or "Nobody does this yet". "Nobody yet" is a proper answer: it tells the plan to recommend the step.
2. **"Check before setting up" topics.** These come from Clarity Engine's own unfinished research on the platform cards (3 in CE-DEMO-03, 14 in CE-DEMO-04), not from the client. A complete form will not remove them. They need the card research, which is already queued.

## Side finding

The setup plan builder does not apply the same permission check as the discovery report. All three samples would be refused by the report because "No extra limits" is not ticked, but the plan still builds. The fix is one shared check used by every document.

## Recommended shape

- One check for "is the form complete". Every document (setup plan, training plan, workflow sequences, focus areas) uses the same check and refuses to build until it passes, listing the open questions.
- The form shows a plain status on every screen: "Not complete yet: 20 questions still open", with each one linked. The owner can still save and stop part-way.
- Rewrite the few questions an owner cannot answer, so completeness is reachable.
- The setup plan then only holds recommended settings and steps, plus a box to record what was done on the day (the change record). The form answers appear once, as a short "what we know" summary, with no blanks.

## Decisions for Brad

1. Does "I don't know yet" count as a finished answer, or as still open?
2. Are the Summary questions (Brad's own review after reading the answers) part of "complete", or a separate step after the owner finishes?
3. Is at least one workflow ("Follow one ordinary piece of work") required before documents can be made?

## Brad's answers (10 November 2026, in this session)

1. "I don't know yet" is still open. It stays open until Brad and the owner sort it out.
2. The Summary questions are not part of "complete". The owner finishes first, then Brad reviews as a separate step before documents are made.
3. At least one workflow ("Follow one ordinary piece of work") is required before documents can be made.

Scope: these define "finished form" for the change plan. They do not approve building anything. The amendment to the approved outputs plan wording is part of the change plan for Brad's approval.

Background and sources: `00_Governance/Sessions/Prompts/2026-11-10-SETUP_PLAN_PURPOSE_REALIGN.md`; builder branch `claude/form-platforms-chatgpt-20261030` at d35e6f35 (`model.py`, `pack.py`, `web/app.js`); `OUTPUTS_PLAN.md` in `CE-FORM-PLATFORMS-MACWIN-20261030`. Counts were run read-only against the three step 1 samples with the form's own required-question rule.

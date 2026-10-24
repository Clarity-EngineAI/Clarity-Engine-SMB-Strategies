# Clarity Engine answer retention review

23 October 2026. CE-S239-ANSWERRETENTION-20261023-b8e2; CE-ANSWERRETENTION-239 v0.1 Review. Brad chose Keep these for the six saved target fields. During the authorised same-record walkthrough he reported manually selecting Answer provided and losing the service-area answer after moving through the form. Source inspection and a failing production-handler test reproduced the fault. This is a focused correction within the local walkthrough, not new build approval or acceptance of a standard.

Cause: each question captured its answer at render time. Typing replaced the record's answer object without refreshing the displayed status. Selecting a status then wrote the captured earlier value back and rendered the form, losing the new text. Scrolling itself is not established as the trigger. The correction reads the latest record value when status changes and updates the visible status after input, without replacing the text control or moving the cursor. Multi-choice handling also reads the latest value. Existing consent clearing is retained.

Before any page refresh, the remaining visible entries were recorded locally and the neutral database copied using SQLite backup. The assistant saved the same record as version 5, checked full displayed values/selections against the observation before and after reopening, and compared saved history and instruction setup. Every earlier version is intact; the service-area text is absent from all saved versions. It cannot be recovered from these sources. Keep its blank visible and ask Brad to re-enter it; never reconstruct it from the business base or assumptions.

Eight new simulated-form handler checks pass after reproducing the failure against the before source. JavaScript syntax and 36 existing affected Python executions pass. They cover application, instruction and download boundaries; existing warnings did not fail the suite. New native browser typing/status behaviour remains for Brad's next small step. The live form has loaded the correction and is open at Your business/version 5. Do not claim the end-to-end walkthrough or result acceptance complete.

Browser URL policy rejected a local-file test entry. No retry through an alternate surface or policy workaround was attempted. That separate disposable service was stopped. The existing authorised live form was used only to preserve and reopen Brad's entries. Exact local record routes, keys, snapshots and raw values remain protected local-only. Earlier original/private recovery was not opened or modified.

Skill used: security-review at /Users/admin/.agents/skills/security-review/SKILL.md, limited to input preservation, plain-text rendering and unchanged permission boundaries. No new tool, dependency, settings, agents, monitoring, client/account action or publication.

Workflow opportunity: refine the existing beginner/opening checklist with type -> observe automatic status -> deliberately change status -> move away/back -> save/reopen -> compare exact text. This is a checklist addition to CE-OPP-136-02/03, not a new skill proposal.

One next task: Brad re-enters only the missing service-area answer and reports whether the text stays visible and Answer provided appears automatically. Then guide save and return to permitted source reuse one small action at a time. No repeat target choice or settled build approval.

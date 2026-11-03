# Clarity Engine | Whole-form review

- **Done:** Investigated the form using separate neutral records. Recorded 14 findings, test coverage and a field-by-field proposal for reusing answers and showing relevant questions. Existing answers, wording and application code are unchanged.
- **Next:** Brad reviews the [three proposed first corrections](FIRST_IMPROVEMENT_GROUP.md).
- **Decision needed:** Should I make just those three corrections in the local review form?

The three most important faults are:

1. Text typed while a save is running can be replaced by the earlier saved text.
2. Reports and diagrams can be prepared when information limits are marked unknown or unresolved.
3. An earlier answer hidden by a changed choice can still enter a newly assigned view.

I recommend correcting these first. They protect answers and permission choices before we simplify the form. The trade-off is that the longer questionnaire and visual improvements wait for the next group.

The wider findings include missing handover names in assigned exports, misleading blank-answer status, lost handling-detail drafts, hidden phone save feedback, keyboard focus loss and difficult follow-up navigation. The proposed structure keeps business, experience, people, accounts and protected information first. It suggests existing answers where safe, keeps unknowns visible and never fills in consent or authority.

**Checked:** all available managed, owner and staff sections; 201 stored field definitions; 106 existing test executions; 1,422 answer-state/option validation cases; exact saving/reopening across all six answer states; representative shared editing; every implemented output format; both instruction copies and matching downloads; desktop and two phone widths. These checks exposed faults despite the existing tests passing.

**Limits:** no beginner or screen-reader trial, live AI-account work, private recovery test or full device/browser combination test. Not every export page was visually inspected. The save-during-typing fault was reproduced with the actual save handler under a controlled delay, not a delayed live browser connection. [Coverage and remaining checks](COVERAGE.md).

Agreeing the three corrections permits only that local correction and neutral verification scope. Client use, installed copies, account changes, rebuilding, wider access and publication still wait. Earlier build approvals remain in place.

[Prioritised findings](FINDINGS.md) · [Reuse and relevant-question proposal](REUSE_AND_CONDITIONS.md) · [Evidence and limits](BACKGROUND.md)

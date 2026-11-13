# Change plan: four form question changes

13 November 2026, 11:40 PM NZDT. Task CE-FORMQUESTIONS-20261113. Writer: Claude (Cursor). Status: APPROVED as a plan (Brad, 13 November 2026, 11:43 PM, D-FORMQUESTIONS-20261113: "yes apperoved"). Built 11:54 PM; screenshots in REVIEW.md. Wording set Approved (D-FORMWORDING-20261113).

**Done:** plan approved and built.
**Next:** Brad reviews the built screenshots.
**Decision needed:** Approve the built four changes, or name fixes.

## In plain words

Four questions change shape so an owner can answer them without jargon. Old answers stay in the record and show to Brad only; nothing is copied into the new boxes. The same completeness rule keeps counting only questions that are showing.

Not in this plan: setup plan builder part 2, release, publication, client use.

## 1. Business areas: rank instead of tick

| | Now | After |
|---|---|---|
| Question | Which parts of the business should we understand? | Which three parts matter most right now? |
| How you answer | Tick any parts, or "The whole business". | Pick 1st, 2nd and 3rd from the same area list. The rest show as "not a priority yet". |
| Hint | Choose the whole business or select particular parts. | We still ask about every part. Your ranking only sets what we tackle first. |
| Follow-on | "Which other part?" if Something else is ticked. | Same, if Something else is in the top three. |

**Showing rule (important):** today, sales / marketing / people questions only appear for the parts you ticked. After this change they appear for every named part, because Brad said we need to understand all the areas. Ranking is for order of attention, not for hiding questions.

**"The whole business":** removed as a shortcut. Ranking covers priority; every area still gets its questions.

## 2. Planned, checked and approved: one question becomes three

Shows only when Marketing and promotion is in play (same as today: once areas are answered, marketing questions show for everyone under the new rule above).

| | Now | After |
|---|---|---|
| One box | How is that work planned, checked and approved? | Split into three short text questions. |

| New id (proposed) | Question | Hint / example |
|---|---|---|
| `work.marketing_planned` | How is that promotional work planned? | For example: we plan posts each Monday. |
| `work.marketing_checked` | Who checks it before it goes out? | For example: I read every post before it goes out. |
| `work.marketing_approved` | Who gives the final say? | For example: only I approve paid ads. |

Old `work.marketing_checks` is retired and shown to Brad beside the first new question.

## 3. Private people-work parts: tick list, then who may see each

Shows with the People and HR questions (same showing rule as above).

| | Now | After |
|---|---|---|
| One typing box | Which parts need to stay private, and who may use them? | Tick common private areas, then say who may see each ticked area. |

**Tick list (proposed):** Pay and wages; Performance or warnings; Leave and sick leave; Hiring and job applications; Health or injury notes; Something else; None of these; I don't know yet.

| New id (proposed) | Question | Hint |
|---|---|---|
| `work.people_private_kinds` | Which people-related parts need to stay private? | Tick every kind. Never type the private details themselves. |
| `work.people_private_other` | What else needs to stay private? | Name the kind only. (Only if Something else.) |
| `work.people_private_who` | Who may see each kind you ticked? | For example: pay stays with me and the bookkeeper. |

Old `work.people_privacy` is retired and shown to Brad beside the new tick list.

## 4. Slow or frustrating work: tick list plus a free box

| | Now | After |
|---|---|---|
| One typing box | What work feels slow, repeated or frustrating? | Tick common frustrations, plus an optional free-text box. |

**Tick list (proposed):** Replying to the same questions; Chasing quotes or unpaid invoices; Reworking jobs that come back; Finding the latest file or price; Booking or changing appointments; Writing the same kind of message again; Something else; None of these; I don't know yet.

| New id (proposed) | Question | Hint |
|---|---|---|
| `frustrations.kinds` | What work feels slow, repeated or frustrating? | Tick every one that fits. You can add more in the next box. |
| `frustrations.kinds_other` | What else feels slow or frustrating? | In your own words. (Only if Something else, or always as an optional extra box: see question below.) |
| `frustrations.extra` | Anything else to add? | Optional. Leave blank if the ticks cover it. |

**Choice for Brad in this plan:** keep `frustrations.extra` always visible as a free box after the ticks (recommended), so "Something else" is not required to type more. Old `frustrations.work` is retired and shown to Brad beside the new tick list. The follow-up frequency question (`frustrations.frequency`) stays and still applies once a frustration is recorded.

## Old answers and completeness

Same pattern as the 10 November protection rewrites:

- Retired questions keep `legacy_hidden` and `replaced_by`.
- Brad sees "Earlier answer to the older question" under the new question; nothing is filled in from it.
- Completeness counts only showing questions.
- Assigned-section links that pointed at a retired question gain the replacement ids.
- Document builders and `outputs.py` use the new ids the same way they use today's answers.
- Mock framing-shop answers updated so screenshots still make sense.

## Build order and checks

1. Business-areas ranking and the new showing rule, with tests (all area work questions show once ranking is answered; top-three order stored; rest "not a priority yet").
2. Marketing split into three, with old-answer carry-over test.
3. People-privacy tick list and who-may-see, with carry-over test.
4. Frustrations tick list and free box, with carry-over test.
5. Mock record and screenshots retaken at Brad width.
6. Related tests pass; no new failures beyond the known local-file ones.

Built on branch `claude/form-platforms-chatgpt-20261030` (worktree `.claude/worktrees/chatgpt-business`). Files: `model.py`, `web/app.js`, `outputs.py`, completeness and protect-answer tests, mock under `CE-FORMCONTEXT-20261113/mock/` or this folder.

## What approval permits and what still waits

**Approval of this plan permits:** building the four changes as written (including always-visible `frustrations.extra`, and area work questions for every named area after ranking).

**Still waits:** your review of the built screenshots; setup plan builder part 2; release; publication; client use.

## Sources

- Choices: [READ_THROUGH.md](../CE-FORMCONTEXT-20261113/READ_THROUGH.md) (Still waiting table).
- Pattern: protection rewrites in `model.py` (`replaced_by`, `legacy_hidden`) and Brad-only earlier-answer notes in `web/app.js`.
- Showing and completeness: `model.shown`, `model.completeness`.
- Prompt: `00_Governance/Sessions/Prompts/2026-11-13-FORM_QUESTION_CHANGES.md`.

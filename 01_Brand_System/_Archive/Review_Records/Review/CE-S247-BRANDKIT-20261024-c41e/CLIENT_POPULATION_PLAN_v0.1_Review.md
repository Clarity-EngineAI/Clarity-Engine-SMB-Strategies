# Clarity Engine form-to-PDF requirements

Your requirement is one reusable set of templates that takes checked information from the master form and produces the right PDF pack for each client. You review the result before handing it over.

## How the parts work together

1. **Master form:** holds the saved answers and their current permissions. It remains the source of the client information.
2. **Answer map:** names exactly which answer can fill each placeholder. It also records which choices need your confirmation.
3. **Document content:** combines the relevant answers with accepted reusable wording. Repeated people, tools or steps become rows or lists.
4. **Shared brand style:** applies the same type, colour, spacing, tables and page structure to every template.
5. **PDF preparation and check:** produces the selected documents, checks missing information and page layout, and presents the result for your review.

Preparing a PDF, approving its contents and handing it to a client are separate actions. This analysis does not connect the generator or prepare a real client pack.

## Examples grounded in the existing form

| Placeholder or repeated part | Existing evidence | Required treatment |
| --- | --- | --- |
| `{{business.name}}` | Direct form field, stored as the key `business.name` in the answers collection. | Use the selected client’s current permitted, answered value. |
| `{{business.work}}` | Direct form field with an existing reuse alias. | Reuse one checked answer; do not merge a second invented answer. |
| `{{business.owner_name}}` | Required project placeholder convention; no direct owner-name field established by this source check. | Select and confirm the correct person/role if available. Keep unresolved if absent. Never assume the first person is the owner. |
| `{{business.systems}}` | Existing tools list and tools-overview answer. | Select relevant systems for this document. A tool name does not prove access or a connection. |
| `{{project.name}}` | Existing instruction setup has a selected project target and a matching-value check. | Use the confirmed target for this client setup. A discovery workflow title alone is insufficient. |
| People and responsibilities | Existing people collection and role-related answers. | Include relevant confirmed people, roles and responsibilities only. A named person is not automatically an approver. |
| Task steps and checks | Existing workflow/task records and recorded links. | Use the agreed task and recorded relationships. A list order does not prove a sequence. |
| Dates, prices and commitments | Not established simply by discovery answers. | Use separately confirmed values for the correct document, or hold the affected document for completion. |
| Accepted instruction blocks | Existing instruction assembly preserves accepted wording around inserted literal values. | Reuse the accepted block exactly; keep its source/version. Brand styling must not rewrite it. |

This is a representative map, not a complete field contract. The existing S232 field map supplies useful source routes, but each document needs its own minimal set of fields. Do not require every instruction field merely to make a cover, and do not include the complete form in every PDF.

## Missing answers and changing answers

- Preserve the six recorded answer states: answered, unanswered, unknown, declined, deferred and conflict. They are not equivalent to an empty string.
- A required gap produces a clear item for Brad to resolve and holds the affected client PDF from being marked ready.
- Optional sections may be omitted only under an explicit rule. Keep a note of the omission in the internal preparation record.
- A restriction or changed permission must hold generation wherever the selected information is no longer permitted. Reuse the existing permission checks; do not bypass them in a new export route.
- Treat inserted values as plain content. Escape markup where needed; never execute them or expand another placeholder hidden inside an answer.
- Record the client selection, saved-answer revision, template version and style version. If an answer changes, identify affected outputs and regenerate after the relevant check.
- Keep earlier checked output versions. Do not silently overwrite original answers or send a pack automatically.

## Recommendation for the first build

Extend the existing local form and PDF foundations after agreement on the sample and implementation scope. Use one shared style definition, a small template for each document and a checked answer map. Keep approved reusable wording separate from client values. This avoids another manual data-entry process and a separate Word merge system.

The existing form has text-template filling and PDF discovery exports. It does **not** yet demonstrate the proposed complete branded client pack. The current PDF renderer uses a different colour set and a bundled fallback font. Any brand extension needs an isolated sample and preservation of the operational route until its own change is approved.

No AI writing call is needed to insert a business name or repeat a recorded list. New recommendations, a learning plan or client voice guidance require their own reviewed content and acceptance. A placeholder cannot supply facts or decisions that have not been recorded.

## What the later implementation must prove

- Two neutral clients produce different correct values from the same template, with no information crossing between them.
- One client with multiple people, accounts or projects receives only the intended subset.
- Missing, unknown, declined, deferred, conflicting and restricted inputs follow the declared rules.
- Long names, macrons, apostrophes, lists, tables and multi-page answers remain complete and readable.
- Literal braces and markup remain content; they do not change the template or instructions.
- Changed answers or permissions make the relevant old preparation stale.
- The final PDFs contain no unresolved placeholders, hidden private extras, truncated text or accidental blank pages.
- Bookmarks, headings, reading order, links, actual fonts and greyscale are checked as appropriate. Visually attractive PDFs alone do not prove accessibility.
- Brad can review, correct the source and prepare a new copy without editing every document by hand.

These are proposed acceptance checks. No generator or client PDF was built or tested in this analysis.

[Back to the recommendation](BRAND_KIT_RECOMMENDATION_v0.1_Review.md)

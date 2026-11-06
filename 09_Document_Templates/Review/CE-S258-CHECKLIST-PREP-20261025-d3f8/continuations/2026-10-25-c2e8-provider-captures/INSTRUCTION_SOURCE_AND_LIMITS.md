# Clarity Engine | Instruction sources and length checks

CE-S266-CLAUDE-SCREENS-20261025-c2e8. 25 October 2026, Pacific/Auckland. Specification v0.1, Review. Local example checks implemented; live form not changed.

## Authority

D-FORMINSTRUCTIONS-266-c2e8 records Brad's direct feedback: account instructions, Project instructions and specific skill instructions beyond the suggested starting set must come from the main form. Brad understood the limits to be 8,000 account characters and 5,000 Project characters and required that neither be exceeded. Preserve this as a product-limit assumption plus a binding upper-ceiling requirement, not a verified vendor fact. D-GUIDEBUILD-261-b6d2 and D-GUIDECONTINUE-265-d9c7 remain the example/capture authority. No new skill installation or live connection is inferred.

## Single preparation route

| Instruction destination | Source and preparation | Guide use |
| --- | --- | --- |
| Account | Accepted common starter version plus permitted current main-form answers and separately preserved existing account text. Resolve conflicts and review one final combined block. | Step 4 and the exact matching account TXT. This example's starter is illustrative common behaviour, not a completed personalised client set or newly accepted master. |
| Each app Project | Selected Project's main-form purpose, audience, scope, permitted sources, outputs, checker, memory/access choices and exact accepted instruction version. | Projects section and its exact TXT. Local folder instructions and app Project instructions are distinct destinations. |
| Common starting skills | Record which existing suggestions are selected, declined, deferred or unnecessary, and why they fit the client's permitted tasks. | Later learning only until the method and installation scope are agreed. No compulsory starter pack is invented. |
| Additional specific skills | Main-form task need, trigger, inputs, expected result, allowed tools/actions, exclusions, checker, acceptance test, selected product and owner. Reuse existing answers and permitted material; do not infer a skill from a tone preference. | Prepared instructions or a linked accepted component. Actual creation/installation needs its bounded authority and platform checks. A skill is not pasted into account/Project text by default. |

Required missing, conflicting, withdrawn or stale information holds the affected output. Keep receipt, per-use permission, preparation/testing and acceptance separate. Raw email/document samples stay outside guide HTML, browser storage, reusable masters and GitHub.

## Proposed preparation records

Extend the preserved field contract, rather than a second form:

- `guide.instruction_sets.account`: source response revision/permission fingerprint, accepted baseline ID/version, preserved existing text reference, reviewed merged text, checker, exact version/hash and accepted state.
- `guide.instruction_sets.projects[]`: selected Project ID, prepared brief, exact instruction version/hash, source revision, destination, checker and accepted state. Never select the first Project automatically.
- `guide.skills[]`: selected/common/additional requirement, source answer IDs, purpose/trigger/inputs/output, allowed actions, exclusions, method evidence, product/plan/version, approval and normal/failure checks. These are proposed preparation fields, not implemented live schema.
- `guide.instruction_limits[]`: destination, Brad ceiling, verified provider limit or unknown, character-count rule, check source/date/platform/plan, effective limit, measured final length, pass/hold reason and owner. Current selected-client limit remains unknown.

## Exact length rule

1. Assemble the complete accepted block first, including headings, any retained account text, selected common rules, client additions, spaces, punctuation and line breaks. Do not measure only the client additions.
2. Count the final literal text and companion file. This example uses the larger of Unicode character count and UTF-16 units, the units used by many browser fields. Line endings count as actually delivered. A provider's more restrictive verified count wins.
3. Apply at most 8,000 for account instructions and 5,000 for Project instructions. When a provider's confirmed limit is lower, use that lower value. Unknown provider limits produce HOLD for client delivery, even when below Brad's ceiling.
4. Too long means stop preparation. Return a shorter version for review and recheck it. Never truncate, omit privacy/authority rules silently, split text to evade a field limit or claim saving succeeded because text was pasted.
5. Any later edit, merge, source-revision change or destination change invalidates the length/fit check. Check again before issue and before a separately authorised account save/reopen comparison.

Local build-time assertions test 8,000/8,001 and 5,000/5,001, whitespace and UTF-16 handling. Both editions retain exact account/project copy text and companions, measuring 1,335/563. The copy guard blocks a later local edit exceeding Brad's ceiling. It does not validate a live form or prove provider acceptance. Copying is still distinct from authorisation to apply instructions.

## Provider evidence and limits

Current [personalisation help](https://support.claude.com/en/articles/10185728-understanding-claude-s-personalization-features) describes account versus Project scope and both Settings variants. Current [Project help](https://support.claude.com/en/articles/9519177-how-can-i-create-and-manage-projects) describes instruction and reference controls. Neither checked article confirms Brad's proposed account/Project character figures. Official searches also did not establish those figures. A separate organisation-wide instruction feature has different documented rules and is outside this Pro/Max guide; do not borrow its limit.

The Mac account field was viewed without changing its existing content. Its accessibility view showed no maximum or counter. No over-length paste/save experiment was attempted, and no private existing text was put in distributed crops. Project instruction capacity was not tested because no Project was created or private Project opened. Exact field capacities remain NOT CONFIRMED. No claim is made that an absence of a visible limit means unlimited capacity.

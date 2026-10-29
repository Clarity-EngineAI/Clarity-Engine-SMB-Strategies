# Clarity Engine | All-issue continuation

24 October 2026. Internal working route for CE-FIRSTFIX-242 v0.1 Review. S241 findings and evidence remain unchanged. F01/F02/F03 are now locally corrected and tested; result acceptance and wider release are separate.

| Finding | Current state | Proposed next work |
| --- | --- | --- |
| F01 save response loses newer typing | Locally corrected; 14 handler checks and delayed browser save/reopen pass | Retest after save/state changes. Keep earlier versions and the separate newer draft. |
| F02 unresolved limits allow outputs | Locally corrected; general/shared/download/instruction gates checked | Retest all relevant preparation/sharing paths when gates change. |
| F03 inactive answer copied into assigned context | Locally corrected; creation rejects unavailable sources; read filter preserves original snapshot | Retest active/inactive and scope/version effects after reuse changes. |
| F04 handover-only person missing from assigned export | Open confirmed fault | Proposed next group: gather the exact linked people consistently for view/export, with excluded-marker checks. |
| F05 blank value marked Answer provided | Open confirmed state/feedback fault | Proposed next group: truthful validation/feedback; preserve old mismatches and never invent missing text. |
| F10 changed linked destination blocks save without location | Open confirmed validation/recovery fault | Proposed next group: specific field location and deliberate child-reference correction; preserve draft links. |
| F11 long-answer rejection has no question location | Open confirmed validation/recovery fault | Proposed next group: locate the answer and communicate limits, preserving full text and other drafts. |
| F06 handling-detail draft disappears | Open confirmed fault; assignment draft behaviour source-only | Later group: separate administrative draft/saved state, guarded navigation and safe retry. Do not merge it with acceptance. |
| F07 phone main saved-status hidden | Open confirmed layout/feedback issue; reconfirmed at 390 px | Later group: visible compact saved/saving/failed status for every role. |
| F08 checkbox rerender loses focus | Open confirmed keyboard issue | Later group: stable question/option focus, including changing conditions. |
| F12 input border contrast | Open measured accessibility issue | Later group: restrained contrast correction and tested states; no new brand direction. |
| F09 flat follow-up list and role-dependent reuse | Open structure/source behaviour; redesign proposal | Later separate scope: relevant topic groups and canonical-source policy; preserve all questions and differing legacy answers. |
| F13 disconnected/lengthy export opening | Open observed reader-effort issue; design proposal | Later representative output design with traceable connected overview/full permitted background. No fixed page count. |
| F14 repeated items cannot be retired | Open feature limitation; proposal | Later reversible archive/undo design with dependency and recovery checks, not irreversible deletion. |

Recommendation for the next decision: one bounded correctness group, F04/F05/F10/F11. Reason: it improves the truth and recoverability of saved answers and outputs before adding structure or new features. Trade-off: the form will still need navigation/accessibility polish after this group. This is a recommendation, not current implementation authority.

For every group: verify evidence against current source; prepare exact affected parts, tests, preservation/rollback and exclusions; obtain only the missing group decision; implement/test independently in neutral records; read back results and update the issue matrix. Do not ask Brad to operate the test plan, repeat settled build approval or treat participant/screen-reader checks as passed when unavailable.

[Full continuation prompt](../../Sessions/Prompts/2026-10-24-242-b4d7_RESOLVE_REMAINING_FORM_ISSUES.md).

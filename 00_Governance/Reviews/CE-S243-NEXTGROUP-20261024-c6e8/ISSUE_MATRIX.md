# Clarity Engine | Current form issue matrix

24 October 2026. Internal state record for CE-S243-NEXTGROUP-20261024-c6e8. Original [S241 findings](../CE-S241-FORMAUDIT-20261023-e6b2/FINDINGS.md) and [S242 corrections](../CE-S242-FIRSTFIX-20261024-b4d7/RESULT.md) remain preserved. This is the current matrix; earlier matrices remain historical evidence.

| Issue | Current outcome | Next gate |
| --- | --- | --- |
| F01 later typing lost at save completion | Locally corrected in S242; 14 handler checks pass again in S243 | Retest after state/save changes; no repeat build approval |
| F02 unresolved limits allow output | Locally corrected in S242; targeted tests pass again | Retest affected gates; acceptance/release separate |
| F03 inactive source enters assigned context | Locally corrected in S242; targeted tests pass again | Preserve snapshot/source boundaries |
| F04 names lost in assigned downloads | Open, reconfirmed for handover/continuation in all four written companions; nested unreferenced account marker also exposed | Approve bounded group, including account exclusion, before code change |
| F05 empty answered value | Open, reconfirmed for managed/owner/staff, whitespace and empty selections | Approve baseline-aware handling without historic rewrite |
| F10 incompatible references have no location | Open, nine neutral rejection cases reconfirmed | Approve located errors and deliberate correction |
| F11 long answer has no question location | Open, role/boundary and repeated-row cases reconfirmed | Approve located limit feedback without truncation |
| F06 administrative draft loss | Open confirmed handling fault; assignment draft remains source-only | Later separate draft/feedback/accessibility group |
| F07 phone save status hidden | Open confirmed; no fresh S243 visual check | Later same group |
| F08 checkbox focus lost | Open confirmed; no new implementation | Later same group |
| F12 input border contrast | Open measured; no new implementation | Later same group; current W3C check before correction |
| F09 topic structure and role-dependent reuse | Open observed issue/design proposal | Separate exact representative design/source rules and acceptance |
| F13 disconnected lengthy output | Open observed reader-effort issue/design proposal | Separate connected overview example and content checks |
| F14 retirement unavailable | Open feature limitation/design proposal | Separate reversible archive/undo/dependency design |

None of the eleven remaining issues is marked fixed, accepted as a limitation or deferred by Brad in this session. Their staged order is a recommendation. One next task: Brad's exact decision on [CORRECTION_GROUP_REVIEW.md](CORRECTION_GROUP_REVIEW.md). The assistant carries out implementation checks after authority, not Brad.

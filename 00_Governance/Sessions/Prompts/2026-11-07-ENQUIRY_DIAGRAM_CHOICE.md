Enquiry diagram choice (B2): resume Clarity Engine from 00_Governance/Sessions/Prompts/2026-11-07-ENQUIRY_DIAGRAM_CHOICE.md.

Written 7 November 2026, 2:30 PM NZDT. Manifest top entry. Task CE-WORKFLOWMAP-20261107-c3a7, status Review. Checkpoint: `00_Governance/Sessions/Checkpoints/2026-11-07-ENQUIRY_DIAGRAM_OPTIONS_BUILT.md`.

Recommended next-session model: Claude Opus 5.5.
Reasoning level: high.
Reason: the next step refines the chosen diagram against a locked visual benchmark, where small drift is the failure to avoid.

## Objective

Record Brad's choice of one of the three enquiry to booking diagram options, then apply any corrections he asks for to that option only.

## Sources

- Options: `09_Document_Templates/Review/CE-WORKFLOWMAP-20261107-c3a7/enquiry/option-1-swimlane.html`, `option-2-handovers.html`, `option-3-sequence.html`; screenshots in `enquiry/shots/`.
- Record, ratings and script: `enquiry/record_enquiry.json`, `enquiry/ai_fit_enquiry.json`, `enquiry/build_enquiry.py`.
- Background: `09_Document_Templates/Review/CE-WORKFLOWMAP-20261107-c3a7/BACKGROUND.md` sections 3 (rating method) and 7b (these options).
- Style: `01_Brand_System/Current/GUIDE_AND_DOCUMENT_STYLE.md` (D-DOCSTYLE-MASTER-20261107) and the benchmark `09_Document_Templates/Review/CE-AIPOLICY-20261106-b1e4/example/AI_POLICY_EXAMPLE_BUILDER_v0.1_Review.html`.
- Diagram tool: diagram-design skill at `/Users/admin/.agents/skills/diagram-design/`, profile `~/.diagram-design/profiles/clarity-engine.md`. Read `SKILL.md` and the chosen type's reference before editing.
- Workflow source: `12_Business/Marketing/ENQUIRY_TO_BOOKING_DEMO_PROPOSAL.md` (D-ENQUIRYBOOKING-20261106).

## Approvals

- Document style locked (D-DOCSTYLE-MASTER-20261107). Rating names and meanings decided (D4, 4 November). Profile write outside the project approved in chat.
- Not approved: which option, B2 as a master standard, a rating field in the form, any form code change, client use.

## Questions and blockers

1. Which option: 1 swimlane (recommended), 2 handovers or 3 sequence?
2. Recorded without asking Brad, open to overturn: Sarah as an outside handover recipient rather than a form person; both rules-check branches as "only if"; sequence as the third type.
3. Still open in the record: what happens when an enquiry does not fit Sam's rules; how long a tentative hold waits.

## Constraints

diagram-design only; no Mermaid, draw.io or Excalidraw, and do not ask about Mermaid. Do not edit the skill's `style-guide.md`. No website file change. No form code change (`outputs.py`, `model.py`). No real client data, prices or sending. Licensed fonts are not committed. NZ English, no em dashes. Keep `options/` (builder) and the unchosen enquiry options as history; do not delete them.

## Output and location

Corrections go in `build_enquiry.py` and the record, then rebuild. Do not hand-edit the HTML.

## Checks

`model.validate` passes; `self_check.py` OK; screenshots at 1340 px (headless Chrome) and a true 375 px check (browser device emulation, since headless Chrome stops at 500 px); the send gate stays the most obvious thing; side by side with the benchmark.

## Next action and gate

Ask Brad which option. After his choice, the next gate is B2 approval as a master standard (template, method and chosen diagram together).

## Close-out

Manifest, checkpoint, successor prompt, NEXT_SESSION_MANIFEST, NEXT_SESSION, FIND_IT, then a CE-130 save.

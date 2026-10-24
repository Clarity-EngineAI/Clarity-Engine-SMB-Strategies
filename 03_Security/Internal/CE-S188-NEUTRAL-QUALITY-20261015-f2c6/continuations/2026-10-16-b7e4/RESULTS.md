# Clarity Engine | SVG evidence and formatting review

Task CE-S188-NEUTRAL-QUALITY-20261015-f2c6. Continuation 2026-10-16-b7e4. Asset CE-NEUTRALQUALITY-188 v1.2 Review. Manifest v2.96 REVIEW; context v1.93. 16 October 2026, Pacific/Auckland. Neutral review authority D-UNTIMED-188-f2c6; routine saving D-SAVE-130-3f82. This is a review result, not output acceptance or repair approval.

## Outcome

Eight-panel SVG appearance review is covered by Brad's attachment and reply: Panel 7 Fail; Panels 1-6 and 8 appear as intended (operator visual report). The exact viewer/browser was not explicitly confirmed. Independent native-browser opening/rendering remains Not checked. Do not convert the operator result into an independent browser test or an all-format pass.

Brad's new screenshot exposes a shared placement defect. Reinspection of the existing PNG Panel 7 and existing workflow PDF page 7 confirms it there too. The prior broad PNG/PDF diagram-layout Pass is superseded for Panel 7 only; the earlier stage remains preserved. This review is COMPLETE with failures. Overall output acceptance remains Fail; correction authority is NOT CONFIRMED. Private recovery remains held.

| Evidence | Result | Scope |
| --- | --- | --- |
| SVG Panels 1-6 and 8 | Pass, operator appearance report | Brad: “the other 7 panels appear as intended.” No independent rendering claimed. |
| SVG Panel 7 | Fail | Supplied whole-panel image and Brad's placement report, in SVG-review context. Exact viewer not identified. |
| PNG Panel 7 | Fail | Existing full-panel image reinspected; same offset and edge crowding. |
| Workflow PDF page 7 | Fail | Existing rendered page reinspected; same placement. |
| Discovery PDF page 7 | Fail, shared output evidence | Prior byte-identical paired-page result retained; no repeat full PDF trial. |
| Remaining PNG/PDF diagrams | Prior Pass retained | No new contradictory evidence; no repeat full review. |
| HTML and both PDF narratives | Fail retained | Flat hierarchy, repeated title, lost grouping/indentation and split headings. |
| Content parity | Prior Pass retained | No source/output modification, regeneration or new factual-correctness claim. |

## Cause and affected parts

Frozen S185 final-readback outputs.py lines 376-382 draw the decision shape and text. The 320 by 124 diamond has its centre at (200, 226). Each title line starts at x=110.4 because the code uses x + width * 0.22. SVG text has its default start alignment; the group is not centred within the shape. The identifier baseline is (110.4, 253.28), exactly on the lower-left sloping boundary at that height. Glyph height makes the text crowd that edge. The screenshot establishes weak placement; it does not prove a lost word or missing connection.

All eight existing SVGs were searched for decision polygons; only Panel 7 contains one. This is a bounded XML inspection prompted by new evidence, not a rerun of completed export parity. The shared _panels/_box coordinates feed SVG, PNG and PDF. _svg lines 463-482 emit the coordinates unchanged; PNG and PDF draw the same primitives. The affected Panel 7 connection is C4. C5 and C6 remain present and were not identified as faulty.

HTML report construction at lines 603-615 places its entire narrative in one preformatted block, after the report header. PDF lines 721-747 uses one paragraph style for all narrative lines and does not keep headings with their following details. Existing evidence supports the hierarchy/pagination failures. Source ordering explains diagrams first in PDF and narrative first in HTML. Brad's earlier header-at-end observation remains unexplained, so it must not be presented as a reproduced diagnosis.

The separate background record is present in HTML/JSON but omitted from PDFs and workflow bundles by the current exporter. This is an existing scope difference, not lost report words. Standalone references need an available, permission-checked background route. Internal task, connection and field codes remain a separate reader-facing simplicity failure.

## Recommendation and gate

Review [the concrete correction scope](CORRECTION_SCOPE_REVIEW.md). Recommend one separate local neutral revision: shared diamond placement, structured HTML/PDF narrative, consistent section ordering and a minimal permitted background companion. Benefit: readable outputs without altering answers or recorded relationships. Trade-off: maintain a small shared layout/content structure and repeat the affected output checks.

No helper rerun, service start, implementation, installation, settings/access expansion, overwrite, deletion, target update or private recovery was performed. Existing package, generated files and earlier evidence stay intact. Model catalogue confirms the recommended exact name/level; no model-change claim.

## Records and limits

OUTPUT_MATRIX.json carries the prior 125-row matrix plus this evidence overlay. Opening/content results are retained with their original methods; new visual rows name operator versus independent evidence. CHECKS.json records this stage. Protected local evidence contains the original attachment, exact operator reply, shared before-copies, readback/hashes and save proof. Raw/generated/private data remains local-only and is not claimed to be Git-ignored or backed up.

Independent native-browser/target Archive Utility/Preview behaviour, original database correctness, participant usability, timed recovery and wider private recovery remain unverified. Prior saved 36-check, closure, inventory, all-page narrative and parity results were not repeated. Early over-large startup reads were truncated; current routing, relevant source functions, authority, saving policy and affected guide sections were subsequently read in bounded extracts. The unrelated historical record was not re-audited. Writing Clearly and Concisely skill applied; no agents, skill build or schedule.

Checkpoint: 00_Governance/Sessions/Checkpoints/2026-10-16-188-b7e4_SVG_FORMATTING_REVIEW.md. Prompt: 00_Governance/Sessions/Prompts/2026-10-16-188-b7e4_CE-R188-FORMATTING-REVIEW.md. Eligible scope and exclusions: INCLUSION.json. One new content plus one receipt save, from the verified prior final; no third prior-stage commit or merge. Scoped saving is not a complete backup.

Recommended next-session model: gpt-6.1-sol.
Reasoning level: high.
Reason: Review the bounded exporter correction and preserve content, privacy and recovery gates.

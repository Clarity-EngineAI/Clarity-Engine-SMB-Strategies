# Clarity Engine workflow field changes

Use this map to see which existing answers supply the revised questions. Reuse means linking an existing matching entry. Replace means changing the collection question or logic after review, while preserving old labels and answers. Retain means keeping the distinct existing meaning or control.

This map is a review overlay. It changes no source form, schema or saved client record.

## Collection points and their destinations

| Existing collection point | Treatment | Revised destination and reason |
| --- | --- | --- |
| Early work/problem list, owner workflow choice, staff task choice, pilot workflow list and activity links | Replace collection logic | Short workflow list and one selected existing workflow. Confirm whether an older “task” means the overall workflow or a particular task. Keep problem, reason and improvement interest distinct. |
| Full CE-Q05-08, CE-Q10-04; owner CE-OWNER-18; staff CE-STAFF-11; pilot rough list and artwork walkthrough | Replace repeated walkthrough | Open the same task sequence. Keep the old narrative and confirm its task/connection meanings; use questions only for missing relevant facts. |
| Pilot workflow name, trigger and finished; owner start/finish details | Replace wording, reuse meaning | Workflow name, starting event and intended finish. Task start conditions stay with tasks. A known intended finish does not close an unknown last connection. |
| Pilot otherInvolvement, owner team/roles and current workflow-owner wording | Retain facts, revise workflow question | Normal performer answer: One person / More than one person / Software only / I don't know yet, with linked people where relevant. Known automatic performance has no invented human; checking, responsibility and authority stay separate. Historical otherInvolvement keeps its broader meaning and cannot supply a new performer choice automatically. Confirm combined old owner answers before assigning a performer. |
| Full CE-Q10-05 to CE-Q10-14, owner dynamic step fields, pilot step name/action | Replace overlapping questions | One task description, with optional missing detail. Inputs, task start, outputs, tools, recipients, checks and exception paths keep their own meanings. Do not ask three times for task/step/action. |
| Full CE-Q10-07; pilot step owner/person; current R03 stage contributions | Replace single-performer limit | Task contributions from several people/teams or software. Select which contributors continue. Keep responsibility separate. |
| Full CE-Q10-08; pilot tool/software; quote/invoice creation and sending tools | Reuse shared tool, replace local limit | Many software uses per task/contribution, with local purpose. Keep manual/paper, none and unknown distinct. Do not infer a technical connection or permission to send. |
| Full CE-Q10-06/09/11; pilot input/output/transfer | Reuse meaning, link once | Task inputs, outputs, their source/location and copying detail. Reuse matching received output on each handover. |
| Full CE-Q10-10; current R03 next recipient/stage | Replace single-next model | Explicit connection plus zero/many handover recipients, what each receives and their next work. Same-person continuation needs no handover. |
| Full CE-Q10-13/14; pilot failure, exceptions, approvedNext and nextWorkflow | Reuse facts, extend connection logic | Conditional paths, parallel work, joins and correction returns. Preserve unknowns, cancellation and cross-workflow entry gaps. |
| Full CE-Q03; owner CE-TOOLS/CE-AI; pilot systems/accounts | Reuse shared inventory | Store software name/general use, official website/help, support and relevant product facts once. Keep account use, control, settings and access distinct under D134. Task-specific purpose lives on the use link. |
| Full CE-Q07 and CE-Q08; pilot material name/type/useBasis/reference/links; owner material references | Reuse, broaden asset coverage | Shared asset, relevant version and task Uses/Creates/Updates links. Include forms, spreadsheets, checklists, wording, images and brand files. Keep blank templates and completed records distinct. |
| Full CE-Q08 readers/creator/filler/checker/approver/sender/source/fields | Retain distinct facts and reuse links | Link to asset or relevant task/contribution, check or required approval. Do not promote a reader, preparer or sender to an authority. |
| Full CE-Q08-18; owner material availability/owner/use; pilot willingness/request/status/copies | Retain separately | Specific evidence question, reason, availability/willingness, request, permitted copy/version, actual review and per-use permission. Asset listing alone triggers none of these. |
| Full CE-Q10-12, owner CE-OWNER-25, staff CE-STAFF-12, pilot check/approval | Retain distinctions, split combined answers | Reported methods, checker/timing, responsibility, required approval and actual evidence/authority remain separate. Preserve current checking wording pending exact acceptance. |
| Current R07 and copy review limits | Retain accepted treatment | Empty actual-limit answer, exact instruction, no sample observation. Preserve real historical observations within their scope; a blank is not a pass. |
| Current R08, notes/recording/AI/sharing and staff restrictions | Retain accepted treatment | One short agreement; separate initially unselected choices only for actually proposed uses. No inherited Yes, sample consent or actual client terms. |
| Coverage/examples/sequence basis, gaps and review notes | Retain and reuse record identity | Link actual scope/variation/evidence/corrections to the affected workflow/task/asset. Reported progress is not verified coverage. |
| Slow work, effort, desired improvements and future route | Retain separately | Link to workflow/task, but preserve current practice versus proposal and actual evidence versus estimate. No AI option assumed. |

## Exact field and version coverage

The [individual field map](Background/AFFECTED_FIELD_MAP.json) contains all 722 registered variants and all 2,447 source occurrences from the S118 blueprint. Each row retains its exact original definition, source paths/positions, IDs, context, treatment, destination meaning and preservation rule.

- 382 variants cover people, software, workflow choice, current work, activity detail and materials. These collection points received the targeted design review.
- 41 related variants in other modules received a reference/control review, including effort, gaps, evidence and review links. Excluded pilot competency fields stay excluded.
- 299 other variants are recorded as retained outside this revision. This is not a new semantic assessment of every unrelated question.
- Across the complete map, 70 variants have replacement treatments, 89 have reuse treatments and 563 are retained. These are library counts, not the number of questions any respondent must answer.

Relevant versions include full internal discovery, original and current owner/staff sources, rendered-source definitions, the separate name correction, S108 BOOST and later S112 linked BOOST sources. Their older terminology and pilot details are preserved as evidence. Pilot recency does not establish master authority. All 32 registered source/supporting fingerprints match the S118 register, as recorded in [source verification](Background/SOURCE_VERIFICATION.json).

## Repeats, shared records and added requirements

The [repeat treatment](Background/REPEAT_TREATMENT.json) covers original full/owner/staff repeat groups. The [dynamic map](Background/DYNAMIC_FIELD_TREATMENTS.json) covers all 64 registered paths, including old workflow names, task identities, repeat values, removal/history and review state. Old name/index keys remain aliases, not enough evidence to merge workflows or infer order.

The [shared-record treatments](Background/SHARED_RECORD_TREATMENTS.json) cover all 32 planning records. The [activity treatments](Background/ACTIVITY_FIELD_TREATMENTS.json) cover all 39 branch fields, keeping their conditions and evidence controls while linking to existing tasks. The [13 added requirements](Background/ADDED_DESIGN_REQUIREMENTS.json) specify contributors, assets/versions, connections/joins, outputs, preview and export where the older records are insufficient. A02 now directly collects parent completion after subtasks are added, only when a matching current rule is missing, including one subtask or no join. A03 now includes the Software only workflow choice while keeping human roles separate. The [correction trace](Background/CORRECTION_RECORD.json) links exact source positions and current treatments. These are design requirements, not an executable schema.

No old answer is automatically split, combined, imported or promoted to evidence or consent. A later authorised migration needs explicit version support, matching rules, conflict preservation and tests. [Linked answer structure](LINKED_STRUCTURE_REVIEW.md).

[Background, authority and conflicts](Background/REVIEW_RECORD.md).

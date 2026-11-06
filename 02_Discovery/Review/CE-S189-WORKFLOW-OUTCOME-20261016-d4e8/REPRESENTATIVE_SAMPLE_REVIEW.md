# Clarity Engine representative workflow sample review

Internal review record. Asset CE-WORKFLOWPLAN-189-SAMPLE v1.0 Review, 16 October 2026. This written storyboard uses the existing S185 neutral fixture, revision 0, as design evidence only. It is a bounded intake slice, not a complete workflow package or a rendered client document. No actual client information, corrected exporter output, AI execution or participant evidence is included. The reader copy below deliberately carries no development/status labels. Approval state and provenance remain here and in the manifest.

## Reader copy

**Clarity Engine**

### How a service request becomes recorded work

A coordinator records a new request. A reviewer checks the required details before acceptance. The record names a manager’s approval before a commitment, but does not show that approval has been given.

**Please confirm:** Does this describe what happens? What is missing or wrong?

### Work recorded today

| Part of the work | What happens | What needs confirming |
| --- | --- | --- |
| Receive the request | The coordinator records the request using the tracking tool. The saved result is recorded work. The tool shows its current status. | One contribution is still unknown. |
| Check the details | The reviewer reads the source and checks required details before acceptance. If they are wrong, work returns to the coordinator. | The record does not identify the required fields. |
| Hand over | The reviewer receives the recorded request to review the required fields. | Confirm how the reviewer knows the handover is ready. |
| Prepare the work | The recorded next-task link leads from Receive request to Prepare work. | Inputs, outputs and contributors for Prepare work are not recorded. |

The reviewer’s check and handover are recorded within Receive request. Their detailed order is not recorded. The workflow also links to follow-up work outside this slice; that link does not establish that it happens next. We cannot show a complete route to closure from this information.

### One possible improvement

**First improve the checklist.** This is the improvement already recorded. The expected handover benefit has not been measured.

**AI could help compare a request with that checklist.** It could prepare a list of missing details for the reviewer. The reviewer would compare it with the original request and the agreed checklist before using it. AI would not accept the work or agree its scope.

This assistance is proposed. The checklist’s required fields, permitted inputs, selected tool and performance checks still need agreement. The existing process option may be enough.

### Error and check beside the work

At the request check, AI could miss a required detail or add one that the customer did not provide. That could leave the reviewer working from an incomplete or incorrect request.

**Check:** Compare every listed fact and missing item with the original request and the agreed checklist. Leave unknown details unanswered. If they disagree or the source is unclear, stop and use the existing coordinator and reviewer process.

The likelihood and business consequence are not yet assessed. The proposed check has not been tested.

### Proposed way to try it

1. **Do this:** Agree the checklist, permitted information and who will review the result. **Check this:** The source version and required fields are clear. **Expected result:** A reviewable checklist and a named reviewer. If these are missing, wait.
2. **Do this:** After tool and trial approval, use a permitted request to rehearse the comparison. **Check this:** Compare the result with an answer key prepared from the source. **Expected result:** Correct facts, visible missing details and no invented answers.
3. **Do this:** Try a request with missing or conflicting information and one where the tool is unavailable. **Check this:** The instructions lead to a stop or the existing manual process. **Expected result:** Work can continue without relying on an unchecked AI answer.

No tool has been selected or connected. A working setup needs the exact account, permissions, information-handling arrangements and product instructions checked first.

**Decision to make:** Is this the right step to investigate after confirming the current work and checklist? Agreement to investigate does not give permission to connect tools or use private information in AI.

## Visual specification for the later package

Use an overview with detail maps. For the current intake detail, use a labelled responsibility map, commonly called a swimlane, to show coordinator and reviewer contributions. Show only recorded relationships; use a separate “order not recorded” note for the internal checks. A contribution is not automatically a new sequence step. Keep the recorded Receive request to Prepare work link visible, and distinguish the related follow-up link from next work.

For the full representative package, account for all fourteen main-workflow tasks, including seven subtasks, and all eight recorded relationships. Use panels of at most nine nodes rather than squeezing the workflow onto one page. The related second workflow remains a boundary, not a hidden detail lookup. Show the return, conditional path, parallel work, join requirement, unconnected finish and unknown next work honestly. A finish flag does not repair a missing path.

Use a separate proposed-work map for the AI checklist assistance. Give it proposed-step references and link them back to Receive request. Place its risk/check explanation beside that step. Do not overlay a proposed AI contribution on the current-work map.

Use the existing Clarity Engine restrained light document direction and approved branding name. CE-012 visual rules remain Review; D112 selected typography does not approve master document standards. No font, logo, profile or brand setting changes are part of this storyboard. Before actual diagram production, resolve the Diagram Design style gate against the existing Clarity Engine style source, use the relevant swimlane/flowchart references, and inspect the rendered result. No new diagrams or Word/PDF artefacts were generated here.

## Matching structured record for checking this slice

| Sample statement | Existing permitted fixture reference | Treatment |
| --- | --- | --- |
| Coordinator records request; tracker shows status | workflow-main / task-intake / contrib-intake-human and contrib-intake-soft | Summary preserves both contributions. |
| Reviewer checks required information | contrib-intake-review; task-intake.checks | Reported current work; no new sequence inferred. |
| Unknown contribution | contrib-intake-unknown | Gap retained, not omitted for presentation. |
| Reviewer handover | handover-review | Matching recipient, received work and next action. |
| Materials | material-job; mat-use, mat-update, mat-create, version 3 | Uses/updates/creates remain in full background; do not assume a checklist content from its title. |
| Required manager approval without evidence | task-intake.approval | Requirement retained; obtained approval not claimed. |
| Recorded next task | connection-next: task-intake to task-all | No additional connections inferred. |
| Related follow-up boundary | connection-related | Related work, not sequence; second-workflow details excluded from sample. |
| Existing checklist improvement | improvement-checklist | Process proposal; unmeasured value retained. |
| AI checklist comparison and error scenario | New S189 design proposal | Not a contributor’s saved answer or tested capability. |

Completeness applies to this declared slice only. The later representative package must account for every permitted main-workflow item and full wording in its background. This sample deliberately makes no whole-record completeness claim.

## Assessment entry for the intake comparison

Candidate: AI assists a person. Maturity: Proposed. Reason: a bounded comparison may help a reviewer if an agreed checklist and permitted source exist. Alternative: improve the existing checklist alone. Information needed: required fields, authoritative source/version, permitted information and expected answer key. Current evidence: neutral fixture statements only; no performance observation. Error scenarios: omission, invented detail, wrong/stale source and unsafe disclosure. Human role: reviewer compares each finding with source before use. Fallback: existing coordinator/reviewer route. Consequence and likelihood: not yet assessed; no score. Proposed controls: not tested. Next gate: Brad reviews the method and sample scope; no trial or implementation starts from this entry.

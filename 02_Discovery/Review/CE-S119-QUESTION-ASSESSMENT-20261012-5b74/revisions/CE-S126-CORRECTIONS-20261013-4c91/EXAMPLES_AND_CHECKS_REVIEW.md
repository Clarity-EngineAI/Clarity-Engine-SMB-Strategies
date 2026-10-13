# Clarity Engine workflow examples and written checks

These worked sequences show how the questions and linked answers should behave. They describe expected design behaviour, not client observations or working software. Example entries stay separate from real answers and permission records.

## One person prepares a quote

The workflow is “Prepare a quote”. It starts when an enquiry arrives. Its purpose is to give the customer a price for the requested work. Finished means a quote is ready for the agreed next action. The normal performer answer is One person, with “Owner” recorded once.

| Task | Who and what | Inputs, tools and materials | Ready afterwards |
| --- | --- | --- | --- |
| Read the enquiry | Owner checks what is needed. | Enquiry; email and a paper notebook. | Requirements noted. |
| Prepare the quote | Respondent selects the existing Owner entry. | Requirements; spreadsheet; blank Quote template version 2. | Quote record created, linked to the blank template. |
| Check the quote | Owner compares the quote with the agreed price source. | Quote record and price list. | Checked quote, as reported. |

Connections are Read -> Prepare -> Check -> finish, only after the respondent confirms them. The same person continues, so there is no forced handover. The spreadsheet and template are recorded once and linked at the task. The template is used; the completed quote is created. A later invoice workflow can reuse the same price list without duplicating it.

If an outside accountant checks tax wording, add that checking contribution and the relevant transfer. Do not change the original answer into More than one performer merely because a separate external check exists. If the accountant actually performs part of preparation, record that and ask whether the performer-count answer needs correction. Required approval to send remains separate from a ready quote and from any reported check. This design exercise sends nothing.

## Several contributors and parallel work

The workflow is “Prepare an order”. The Sales team records requirements and the Designer confirms artwork details within the task “Confirm the order”. Each has a separate contribution, even though the task appears once.

After confirmation, two tasks happen alongside each other: “Prepare artwork” and “Check stock”. The Designer receives the artwork brief; the Store team receives the product list. Record those two handovers separately. The next task, “Release to production”, joins both paths. The respondent says artwork approval and stock confirmation are both required, so the join rule is All named tasks must finish.

The next task's people chooser offers Sales team and Designer from the previous task without silently selecting both. If only the Designer continues, that choice is recorded explicitly. A common order spreadsheet can be used in both parallel tasks, with different local uses. Shared software is not evidence that people can access each other's files.

If artwork is rejected, connect the checking task back to “Prepare artwork”, label the return “Changes requested”, then record its route back to checking. Keep the same task identity. An alternative “Customer cancels” path can finish separately with its own stated finish condition. Neither path is inferred from the order in the table.

## Manual work and an automatic task

In “Record a booking”, the Reception role writes the request on a paper form. The respondent reports that a named Booking tool sends a reminder automatically later. Record the manual task, the automatic task, the reported start condition and that tool's local use. Keep the technical connection unknown unless evidence establishes it.

The paper form is an asset. The completed booking form is a different record. No software at the manual task does not mean the whole workflow has no software. The automatic task has no invented human performer; an Office manager can separately check delivery failures. If automatic work has no known tool, keep the automatic contribution and a tool gap.

Naming the tool does not connect it, change its settings, approve sending or prove that the reminder is actually sent. A proposed change to the reminder stays in the improvements record.

## Software carries out the whole workflow

In “Copy daily totals”, software reads the recorded totals and updates a summary. The respondent chooses Software only. No human performer is invented. An Office manager can separately check the summary. If the software name is unknown, keep the automatic answer and a software gap. If a person also prepares part of the work, clarify the human performer choice and retain the automatic contributions. None of these answers grants permission to connect tools or change the process.

## A task with useful subtasks

In “Prepare a monthly update”, the task “Prepare the figures” contains “Collect totals” and “Compare totals with the source”. Record these inside the parent, with their own performers, inputs and checks where needed. Do not add another level below them.

The parent connects to “Write the update”. After adding the subtasks, ask “What must be finished before this task is complete?” unless a matching rule is already recorded. Offer All subtasks / Any one / A particular combination / I don't know yet. If the respondent chooses All subtasks, link both to that parent completion rule. For a combination, name the required subtasks or results. If unknown, keep the parent completion gap. This question still applies to a single subtask or a simple sequence with no join. The answer does not create the connection to “Write the update” or confirm that the figures were checked. A source spreadsheet is used by both subtasks through one asset entry. Version 3 and version 4 remain separate versions where the respondent says they matter. A blank report template remains distinct from the completed monthly update.

## Partial work and different accounts

“Follow up an enquiry” has a known starting event and one recorded task, “Read the message”. The respondent does not know what happens next or who handles it. Keep that open connection. Knowing that the intended finish is “Customer gets an answer” does not justify an arrow to a finish.

The report includes the workflow and its gaps. Its future diagram/text/export can show the known task and “Next task unknown”, provided that information is permitted for the reader. A second name-only workflow also remains in the all-workflow index with “Tasks not yet recorded”. Unknown does not stop local design review or make the record complete.

Two respondents call a workflow “Orders”, but describe different starts. Preserve both statements and their identities. Ask whether they mean one workflow with variations or two workflows. Do not merge on the name. Two accounts for the same email software retain separate account control and permissions. A restricted staff answer cannot be pulled into the owner's report merely because it concerns the same task.

## Written design checks

The following cases were checked against the saved wording, structure, field treatments and output requirements. “Covered” means the written design contains the required treatment. It does not mean the behaviour has run successfully.

| Case | Expected treatment | Written finding |
| --- | --- | --- |
| C01 Early discovery and later walkthrough | Select the existing workflow and open its tasks; do not collect a second sequence. | Covered by questions and matching rules. |
| C02 One person throughout | Record once; offer later; use task connections without a forced handover. | Covered; example above. |
| C03 One performer and outside checker | Keep preparation, checking and required approval distinct. | Covered; clarify count only if outside person actually performs part of the work. |
| C04 Several contributors in one task | Link each contribution; ask exactly who continues next. | Covered; no wholesale copy of contributors. |
| C05 Manual, mixed and automatic work | Several tool choices; no-software/unknown distinct; automatic contribution can have no person. | Covered by Software only for known automatic workflows; an unknown tool stays a tool gap. Mixed work keeps human performers and automatic contributions, with checking separate. |
| C06 Shared tools and separate accounts | One software identity, many local uses; account records remain separate. | Covered; no inferred access. |
| C07 Shared assets and versions | Reuse asset, track uses/creates/updates and relevant version. | Covered; blank and completed records distinct. |
| C08 Useful subtasks | One parent, one smaller level, explicit internal connections and readiness rule. | Covered by the conditional parent completion question, including one subtask or no join; reuse matching answers and keep unknown readiness open. No inherited universal checks or onward connection. |
| C09 Parallel work and join | Record start dependency, receiving task and all/any/combination/unknown rule. | Covered; no join inferred from display order. |
| C10 Conditional route | Ask the cause only when a route is added; several outgoing paths allowed. | Covered; known paths can coexist with an unknown one. |
| C11 Correction return | Link earlier task once, label cause, record what happens after correction. | Covered; cycles do not expand forever. |
| C12 Several recipients | Separate received information and next work per recipient. | Covered; no single-recipient limit. |
| C13 Existing task or workflow | Distinguish continuation, return and related work; preserve unknown entry point. | Covered; limited external reference does not claim coverage. |
| C14 Unknown, No and declined | Preserve distinct states and known facts; no inferred finish. | Covered; actual consent and review answers remain unset. |
| C15 Partial and name-only workflows | Include every record; show gaps and permitted omissions; remain eligible for later view/export. | Covered in report and export rules. |
| C16 Same names and conflicting respondents | Keep identities/statements separate until matching is confirmed. | Covered; no silent overwrite or merge. |
| C17 Older combined action and step fields | Preserve literal values; confirm a single task description; no automatic conversion. | Covered in map and preservation rules. |
| C18 Restricted, changed or withdrawn use | Check permitted inputs/readers before preparation and export; hold affected uses. | Covered; old Yes cannot silently broaden. |
| C19 Empty actual review limits | Empty answer, exact instruction, no sample observation. | Covered; blank is not a pass. |
| C20 Separate permission choices | Initially unselected notes/saved answers, recording, AI processing and sharing; show only proposed uses. | Accepted treatment retained by reference; no actual client use proposed. |
| C21 Preview correction and outdated views | Correct answers and regenerate all affected views; retain source versions on failure. | Covered as later behaviour only. |
| C22 Selected/all/report exports | SVG/PDF/PNG and matching text; partial workflows included; no hidden omissions. | Covered as later behaviour only. |
| C23 Separate states | Form completion, evidence, approval, generation, export and sharing do not promote each other. | Covered in independent state table. |
| C24 Current work and possible improvement | Keep proposal linked but separate from the reported process. | Covered; no AI route assumed. |
| C25 Large workflow and diagram skill | Preserve all tasks/conditions across linked panels; no invented sole lane owner, nested decision or default brand adoption. | Covered in diagram design requirements; no rendering performed. |

## What still needs actual testing

No functioning form, diagram generation, export, save/reopen, import/migration, participant or actual client/control test was performed. No rendered interface or generated diagram was visually checked. Later tests must cover the cases above, output consistency and the format/readability/accessibility requirements before those features are relied on.

A beginner read-through found a clear purpose, short main questions, answer space, uncertainty choices, independent completion and specific optional helper actions. This is an editorial judgement, not evidence from a participant trial. The Software only choice separates known automatic performance from unknown people. The conditional completion question makes the existing parent rule answerable without asking it twice. Fresh correction cases are recorded in the [background review](Background/REVIEW_RECORD.md).

[Questions](WORKFLOW_QUESTIONS_REVIEW.md). [Structure](LINKED_STRUCTURE_REVIEW.md). [Outputs](REPORT_AND_DIAGRAM_REQUIREMENTS_REVIEW.md). [Background checks](Background/CHECKS.json).

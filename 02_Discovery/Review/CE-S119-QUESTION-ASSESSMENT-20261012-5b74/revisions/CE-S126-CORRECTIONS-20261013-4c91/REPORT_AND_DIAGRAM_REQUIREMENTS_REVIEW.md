# Clarity Engine workflow report and diagram requirements

Use the linked answers to produce a report and one flowchart for every recorded workflow. A flowchart shows tasks and their connections. Do not ask the respondent to describe the workflow again for these outputs.

The controls below describe later implementation. There is no live preview, generation or export feature in this package.

## Workflow report

The report must list every recorded workflow, including name-only and partial records. Within permitted scope, each workflow section must contain:

- Purpose, starting point and intended finish, with unknown answers visible.
- Tasks in recorded sequence, relevant subtasks inside their parent task, and the recorded parent completion rule or its gap.
- People or teams and each contribution; manual, automatic or mixed work where reported.
- Relevant software at each task or contribution, using the shared software reference and its local use.
- Templates, files and other assets used, created or updated, with relevant versions and known locations or references.
- Inputs, outputs and changes of hands, including what each recipient receives and does next.
- Alternative paths and their conditions, work happening alongside other work, joins and their readiness rules, and returns for correction.
- Reported checking methods, required approvals, actual approval evidence only where recorded, unresolved gaps and conflicting statements.

Keep reported practice, verified evidence, proposals and permissions visibly distinct. Say “reported” when only a statement supports a claim. Do not describe a required approval as obtained. Keep proposed improvements in a separate section linked to the current task. Omit unsupported conclusions about savings, control sufficiency or readiness.

Add a shared software list and a shared asset list. For every entry, show the workflows and task/contribution references where it is used. For assets, include whether each task uses, creates or updates it. Show relevant versions separately. Include permitted shared entries with no task link as “Not yet linked” rather than inventing a use. Keep any incomplete linkage visible.

Use the [diagram design requirements](DIAGRAM_DESIGN_REQUIREMENTS_REVIEW.md) for layout, branding, connector rules and complete coverage across detail panels.

## Diagram content

Show known starts and finishes, tasks, relevant subtasks, performers, software/asset references and arrows for task connections and handovers. Label conditional branches, parallel starts, joins and returns. Put the join rule beside the join or in a clearly referenced key.

Use short task labels. Put detailed contributions, software/asset information and input/output descriptions in a linked key or accompanying report. Optional lanes group work by person or team; they must not imply ownership or authority. A task with several contributors must list them or use a shared lane/reference. An automatic task names the known software, with no invented human lane or connection mechanism.

Arrows mean the recorded relationship, not necessarily information sharing. Label handover arrows with a short permitted description of what changes hands. Use a relationship label for related-work links so they cannot be mistaken for process continuation.

Show an open marker such as “Next task unknown” for missing connections. Show “Start unknown”, “Performer unknown” or another permitted gap where relevant. A name-only workflow can show its name and a text statement that tasks are not yet recorded; it needs no invented task. Unknown is never a finish symbol. A known intended finish does not create a connection from the last recorded task.

Render returns without repeating the whole cycle. Cross-workflow links show the destination reference and whether its entry point is known. Do not pull in restricted workflows or material contents. Exporting one workflow can include a permitted reference to another, without exporting the other's whole diagram.

## Preview and correction

Show the selected workflow diagram, its text equivalent and any permitted gaps. Let the respondent identify the task, person, connection or material that is wrong, then edit that underlying answer. Regenerate the diagram, summary, lists and report from the corrected answer version. If regeneration fails, retain the last output with its source version and make its outdated state clear. Never label an earlier output as current after an answer changes.

Use keyboard-accessible controls with clear focus, readable text and contrast. Do not rely on colour alone for paths or gaps. On a small screen, allow zoom and a readable text view; preserve the same information. These are requirements to test later, not checked interface behaviour.

## Export actions

| Action | Required result |
| --- | --- |
| Export the selected workflow diagram | The selected workflow's permitted diagram, key, text equivalent and source-answer version. |
| Export all workflow diagrams | Every recorded workflow in the selected assessment, including partial/name-only workflows. Include an index and an explicit permitted omission or hold for any restricted item. Never claim “all” while silently dropping one. |
| Include diagrams in the workflow report | Each workflow section carries its diagram or a precise link/reference, with its text equivalent and the same answer version. |

Offer SVG, PDF and PNG for the diagrams. SVG is a scalable image that stays sharp when enlarged. PDF is for printing. PNG is an image for easy sharing. Provide a readable text equivalent beside every visual export, including the selected-workflow action. For SVG/PNG, supply accompanying text with matching names and version references; for PDF and the report, include the text in reading order. The exact report file format and all-diagram packaging remain a later delivery choice, with no new format or runtime selected here.

SVG must not contain active scripts, fetched files, private account links or hidden excluded information. Include only permitted content and local presentation data. PNG should have readable labels at the selected size; offer a larger output or simplified diagram with its full text when crowded. PDF should use readable page sizes, avoid cut-off arrows/text, include the key and retain text where practical. Dense diagrams may use labelled continuation pages with task identities preserved. Exact dimensions, accessibility support and browser/library compatibility need implementation checks.

## Text equivalent

Give the workflow name, purpose, start/finish or gaps, then describe each task once with its performers, tool/asset references and inputs/outputs. State every outgoing connection, branch condition, parallel dependency, join rule, return and each handover's recipients and received information. Nest subtasks under the parent and state its completion rule or gap. Keep this separate from join readiness, onward connections and actual checking. Include checks, required approvals and unresolved gaps directly or by an exact accompanying-report reference. Use task references to describe cycles without endless repetition. A list of task names alone is insufficient.

## Permitted inputs and readers

Before preparation or export, check the exact information, purpose, people/readers, method/service/account, storage/keeping period, actions and conditions. The future export must use an allowed source snapshot and safe gap wording. Apply staff restrictions before combining answers, including details that could identify someone indirectly. If permission is absent, withdrawn or mismatched, hold affected preparation/export; an independently permitted subset may be prepared with its scope clear. If even the existence of a missing item is restricted, use an authorised neutral statement or hold the section.

An export is a new copy, not automatic authority to send or publish it. Sharing has its own separate choice. Do not fetch an asset from a listed reference. No cloud rendering, external conversion or broad public link follows from selecting a format.

## Independent states

| State | What it establishes |
| --- | --- |
| Form progress | Answers entered, partial, or respondent marked complete. It establishes neither verification nor permission. |
| Workflow coverage | Name-only, partial or described, plus gaps and scope. Described does not mean verified. |
| Evidence and approval | Reported/checked/conflicting facts; scoped content review, required approval and actual permission records remain separate. |
| Diagram generation | Not requested, pending, generated, failed or outdated, tied to an answer version. Success means the view was produced. |
| Export | Not requested, held, pending, succeeded or failed, tied to format, permitted snapshot and destination. A generated diagram may still be held from export. |
| Sharing | Separate actual authority and permitted readers. A downloaded file does not establish sending, receipt, approval or safe recovery. |

Editing one answer makes affected outputs outdated; it does not undo a recorded export or erase its history. Changed permission holds future affected use and follows the agreed response for existing copies. Never silently delete them.

## Later checks before reliance

Test data-to-report and data-to-diagram consistency; every selected/all/report action in every offered format; partial workflows; joins and returns; several contributors; template/version references; safe filtering; failures and outdated views; actual downloaded file opening and text parity; printing/readability; keyboard/mobile/accessibility; save/reopen and permitted migration; staff restrictions and changed/withdrawn permission. Participant trials must establish whether intended respondents can answer and correct the flow. Authorised account/control and client-use checks remain separate. Written cases in this package do not count as any of these tests.

[Written cases](EXAMPLES_AND_CHECKS_REVIEW.md). [Background and authority](Background/REVIEW_RECORD.md).

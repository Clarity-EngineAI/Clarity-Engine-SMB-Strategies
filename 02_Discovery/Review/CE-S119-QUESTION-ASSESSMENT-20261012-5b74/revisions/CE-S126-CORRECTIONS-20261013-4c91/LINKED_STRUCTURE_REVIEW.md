# Clarity Engine linked workflow answers

Keep one set of answers and use references to connect them. A reference points to an existing entry instead of copying its text. Each entry needs a stable identity that survives a name change or a change of order.

These are design requirements for review. They do not install a database, change a saved form or convert old answers.

## The records and their links

| Record | Information to keep | Links |
| --- | --- | --- |
| Workflow | Name, purpose, starting event, intended finish, normal performer answer (One person / More than one person / Software only / I don't know yet), scope, respondent statements and coverage gaps | Tasks, people, starting points, path finishes, variations and separate proposed improvements |
| Task | Short name, extra description only if needed, inputs, outputs, current practice and display position | One workflow; zero or one parent task; contributions, tools, assets, connections, checks and required approvals |
| Person or team | Role or team name; personal name only when needed; distinctions that make selection clear | Contributions, received handovers, separate responsibility and authority records |
| Contribution | What one person, team or software does within a task; human/manual/automatic/mixed as reported | Task or subtask, performer if known, task-specific inputs/outputs, relevant tool uses and asset uses |
| Software | Name, general business use, official website/documentation if known, separate relevant support/version details | Task uses, contribution uses and distinct account records |
| Software use | What the software does at this point; reported manual/automatic behaviour and any uncertainty | Software, task, optional contribution, relevant account only where needed |
| Asset | Name, type, purpose, blank template/completed record/other material distinction; known permitted reference; responsible person if relevant | Versions, related template or derived record, uses across tasks and workflows |
| Asset version | Version label or known date/reference; no invented version when unknown | Asset and exact task use where a particular version matters |
| Asset use | Uses/creates/updates, purpose here, optional known version and relationship to an input/output | Asset, task or subtask and optional contribution |
| Connection | From/to identities, next/parallel/conditional/return/cross-workflow relationship, condition where applicable, start dependency and known/unknown status | Source task or start, destination task/workflow/end/open gap, join if relevant, any handovers |
| Join | Which incoming work combines; all/any/specified combination/unknown readiness rule | Incoming connections and receiving task; no claim of readiness from list order |
| Handover | What each recipient receives and their next work; no-transfer/transfer/unknown distinction | Connection, source output/contribution, recipient person/team and receiving task/contribution |
| Check | Reported checking method(s), result/intended use, checker, timing and limits | Task/result; separate actual evidence record if a check was observed |
| Required approval | What must wait, who must agree, scope and trigger | Relevant task/connection/action and separate actual authority decision, if any |
| Statement and gap | Respondent, date/source/version, literal answer, answered/unknown/unanswered/declined/deferred/conflicting state | Exact field, workflow/task/record, help role and permitted gap wording |
| Proposal | Possible improvement and reason, with its own decision state | Current workflow/task as context; never replaces reported practice |
| Output snapshot | Source answer version, allowed inputs/readers/purpose, output version, generation/export state and missing information | Workflow set, diagram/text/report views, handling decisions and change impacts |

Software only records known automatic performance with no human performer. Keep a checker, responsible person or approver in a separate role. An unknown software identity is a tool gap, not an unknown human performer. Mixed work keeps its human performer answer and automatic contributions. If task details disagree with the workflow answer, retain the statements and ask for clarification; do not silently change either. Historical otherInvolvement answers retain their broader meaning and cannot supply this new choice automatically.

One task may have many contributors, tool uses, asset uses, connections and checks. A handover can have many recipients, represented separately. A shared software or asset entry can support many tasks in many workflows. A task belongs to one workflow; another workflow links to it rather than creating a second authoritative copy. A displayed reference is not evidence of permission.

## Task and subtask boundaries

The workflow contains top-level tasks. A subtask is a task with one parent task in that workflow. Keep at most that one level below a task. Several subtasks may run in order or alongside each other inside the parent. Record their own connections where needed.

External connections meet the parent task unless the respondent explicitly identifies a particular subtask. When an external connection names a subtask, preserve the parent context in every view. Parent completion depends on the recorded subtask readiness rule. After subtasks are added, use the [completion question](WORKFLOW_QUESTIONS_REVIEW.md): All subtasks / Any one / A particular combination / I don't know yet. Ask only if no matching current rule exists; for a combination, record the required subtask identities or results. This applies with one subtask and without a join. Recheck the rule if subtasks change. Do not assume all subtasks must finish if unknown. Keep all recorded subtasks and internal connections even when any one is enough. A parent completion rule does not create an onward connection, prove a result was checked or override a separate required approval. Unknown subtask entry or exit remains a gap. Parent-level inputs and checks can be reused only where they actually apply; they do not automatically cover every subtask.

## A sequence needs connections

Display order helps reading, but it does not prove that one task causes another. Record the connection selected by the respondent. Support more than one start or finish when actually reported. Keep unknown starts, unknown next work and intended finish as distinct facts.

Parallel work needs its source/start condition and any later join. Alternative paths need a condition only when a path is added. A return points to the earlier task identity and records its cause and what follows correction. Intentional cycles are allowed; missing targets or accidental self-links require clarification. Render each task once and draw the return so a cycle cannot create an endless export.

For a link to another workflow, distinguish continuation from related work only. Record a known destination task or mark the destination entry point unknown. If that workflow is outside the permitted scope, use only an allowed reference and a neutral gap. Linking it cannot claim it has been described, verified or completed.

## Match entries before reusing them

Match by assessment, business, respondent statement, record identity, intended meaning and relevant version. Similar names are suggestions for review, never an automatic merge. Show context when selecting an entry. Software product and software account are different records. Two accounts can use the same product while having different owners, readers and permissions.

For another respondent's answer, show only permitted details and retain separate statements. Agreement adds supporting statements; disagreement keeps both and a conflict to resolve. Do not overwrite or average them. A new workflow with the same name remains separate unless an authorised reviewer confirms identity and preserves the original associations.

Once a relevant answer is matched, ask only the missing fields. Reuse a person's identity without copying responsibility, authority or contributions to another task. Reuse tool/asset identity without assuming the same local use, version or access rights. Keep general details in the shared entry and task-specific details on the link.

## Keep state and permission separate

Keep answer state, applicability, evidence state, approval state and output state distinct. Explicit No is an answer. Unknown is not No or a finish. No software and unknown software are different. A completed form is not verified practice; a diagram generated successfully is not an approved workflow.

Apply the accepted separate-use information agreement before any real collection or use. Notes/saved answers, recording, AI processing and sharing each require their own initially unselected choice, and only actually proposed rows are shown. Missing, disputed, changed, narrowed or withdrawn scope holds affected future use. A named performer, receiver, tool or material provides no authority. Keep staff's individual choices, readers and indirect-identification restrictions alongside business authority.

The review-limit answer and actual observations start empty. Keep the instruction “Record what you could not check and how that limits the result.” Do not fill a sample limit or success result.

## Preserve older answers

Retain source family/version, original question label, literal answer, respondent, repeat identity, old workflow/step association and permission scope under permitted retention. A historical step might become a task, but confirm what it means before linking it. A free-text sequence does not establish separate task identities, parallel paths or an approved order without review.

Name/action fields describing one task combine only after confirmation, preserving both original statements. Old single-tool answers remain one reported use, not proof that no other tools exist. Old material availability or willingness remains separate from asset identity and actual per-use permission. A completed example remains distinct from its blank template. No conversion, import or migration is performed here.

Renaming, reordering, removing and restoring must preserve identities and history without inventing links or activating old permissions. Removing a task must flag its affected links; it must not silently connect its neighbours. Any later build needs separate migration, save/reopen, recovery and permission tests.

[Affected source fields](AFFECTED_FIELD_MAP_REVIEW.md). [Authority and mapping detail](Background/REVIEW_RECORD.md).

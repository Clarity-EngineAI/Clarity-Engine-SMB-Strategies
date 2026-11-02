# Clarity Engine workflow and diagram review

The workflow, diagram and permission rules fit together. Tighten two collection questions before accepting the complete design: allow a known software-only workflow, and ask explicitly when a task containing subtasks is complete.

## Two proposed corrections

| Finding | Why it matters | Proposed correction |
| --- | --- | --- |
| F01 Software-only workflows have no matching answer | The workflow people menu offers one person, several people or unknown. Its workaround leaves the answer unresolved even when the respondent knows software does all the work. The task questions already allow automatic work. | Add **Software only** to the workflow menu. Record known automatic work without a human performer. Keep any checking, responsibility and approval roles separate. |
| F02 Subtask completion is required but not clearly asked | The linked structure requires a parent task's completion rule. The questions explain adding subtasks and joining paths, but do not directly ask when the parent is complete. Someone completing the form alone could omit this rule. | After adding subtasks, ask only if missing: **What must be finished before this task is complete?** Offer **All subtasks / Any one / A particular combination / I don't know yet**. For a combination, ask which subtasks or results are needed. |

F01 changes a menu specifically supplied in the earlier request. It needs Brad's scoped decision. F02 makes an existing structure requirement answerable; it adds no further subtask level. These are proposals. S124 remains unchanged.

The benefit is accurate answers without filling gaps by assumption. The trade-off is one extra menu choice and one conditional question. Show neither extra detail nor a repeated question where the answer is already clear.

## Rules that work together

- Keep one linked set of answers. Reports, diagrams, keys and text use the same permitted answer version.
- Keep performers, checkers, responsible people, approvers and recipients distinct. Reusing a person or tool never copies permission.
- Record connections explicitly. Display order, a known intended finish and matching names cannot supply missing connections.
- Keep all recorded work across the diagram's overview and detail panels. Page limits cannot remove tasks, branches, joins, returns or uncertainty.
- Apply information restrictions before preparation, preview and export. This includes staff answers and details that could identify someone indirectly.
- Export creates a copy. It establishes no authority to send, publish, connect tools or carry out a workflow action.

## Gates that remain separate

| Before this activity | What must be settled |
| --- | --- |
| Accepting the revised wording | Brad's exact version and scope, including the two proposed corrections. Wider question-design and blueprint acceptance stay separate. |
| Drawing the first diagram | Authority for that rendering, the current Clarity Engine style and font treatment, and the skill's profile gate. Shipped defaults cannot be silently adopted. |
| Building reports or export controls | Separate implementation scope and delivery choices. The skill exports a diagram only and its normal SVG procedure selects the first SVG. Every selected workflow still needs all detail panels, its key and matching text. PDF, batch export and report controls need separate implementation and checks. |
| Using real business information | Actual authority, matching information uses and protections. Notes, recording, AI processing and sharing retain separate choices. |
| Sharing or taking action | The specific readers, destination and action must be authorised. A performer, asset reference or successful export supplies none of that authority. |

The accepted empty-review-limit and separate-use permission treatments stay resolved. There is no reason to request those unchanged decisions again.

## Next review

Brad reviews F01 and F02 and records requested changes or scoped decisions. Apply any requested correction in a preserved revision before exact-version content acceptance. This review records no acceptance or implementation authority.

[Evidence, written cases and limits](Background/REVIEW_RECORD.md). [Saved checks](Background/CHECKS.json). [S124 design under review](../CE-S124-WORKFLOWS-20261013-8f31/REVIEW.md).

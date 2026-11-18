# Clarity Engine: workspace and documentation situation for Fable

18 November 2026. Prepared at Brad's request for Fable 5.2 to assess. This records the situation and issues, not an approved migration plan or instruction to update everything.

## What Brad needs addressed

Brad wants a clear starting point before continuing. He is concerned that the volume of older work, competing instructions and scattered records will conflict with the new research programme. He is considering a new workspace and repository containing the useful material, with older work retained separately.

Moving into a new folder would not by itself solve this. Existing documents may still name the old folder, repository, branch, entry points and dependent files. Copying everything could reproduce the same confusion; selecting too little could lose useful work, approvals or the reasons behind decisions.

Brad's latest instruction is to capture this situation for Fable to address. No new workspace, repository, migration scope or carry-over list has been agreed. Do not infer authority to move or delete files, create a repository, change access, merge branches or publish.

## What happened

After S01, Codex supplied the generic instruction "Resume Clarity Engine from 00_Governance/NEXT_SESSION.md." Brad gave it to Claude, which picked up older project work instead of the new research task.

There were competing routes:

- The main checkout's handover had a stop notice pointing into the research worktree.
- The worktree's handover still selected an older training-layout review.
- The research programme had its own queue and exact prompts, with S02 next after S01.
- The older project instructions also required the generic resume footer.

A routing correction has now been applied: named tasks take precedence; handovers must give the exact task file and folder; the worktree pointer now leads to the research queue. The previous training handover was preserved unchanged. Static route and link checks passed. A fresh Claude session has not demonstrated the correction.

This is a local routing repair, not a full reconciliation of the project.

## Current locations and state

- Main checkout: `/Users/admin/Developer/____Clarity Engine Business Setup`.
- Research working folder: `/Users/admin/Developer/____Clarity Engine Business Setup/.claude/worktrees/chatgpt-business`.
- Research working branch: `claude/form-platforms-chatgpt-20261030`.
- Existing GitHub repository: `Clarity-EngineAI/Clarity-Engine-SMB-Strategies`, confirmed private during the routing save. No replacement repository has been selected or created.
- Programme: `13_Research_Programme/PROGRAMME_PLAN.md`. Its approval is recorded as D001 in `13_Research_Programme/DECISION_LOG.md`.
- S01: Done; checkers, tests and results saved. Its Review cell is blank. Done must not be treated as PASS.
- S02: Ready in the queue; no completed S02 review is recorded. Brad now wants Fable to address this situation before continuing. This brief does not change the queue state.
- Routing changes: applied in the live files and saved separately on `codex/research-session-routing-20261118-4a7d`, at commit `9642ff905ef814e6009c7f9f6b9d55cbfca0ea0a`. They have not been merged into the research branch. Its working folder therefore contains local routing changes that must not be discarded as unrelated work.
- The main checkout also contains older modified and untracked material. A scoped GitHub save is not proof that all local material is backed up.

The earlier routing note recommended S02 before a clean-workspace review. Brad's newer request takes precedence: capture this situation so Fable can address the playing field first.

## Issues a new workspace or repository could create

1. **Incorrect paths and repository references.** Prompts, setup instructions, handovers, guides, commands and links may still point to the old absolute Mac path, `.claude/worktrees/chatgpt-business`, the old repository or the old branch. Git remotes and actual save destinations could also disagree with the documents.
1. **Broken dependencies.** Selected files may rely on omitted scripts, tests, examples, screenshots, fonts, brand files, approval evidence or records outside the research folder. Relative links and working-directory assumptions can break when files move.
1. **Conflicting starting points.** AGENTS.md, CLAUDE.md, NEXT_SESSION.md, manifests, menus and programme prompts could send different assistants to different tasks. A new root could also inherit broader folder-level instructions or assistant notes. Their actual effect has not been audited.
1. **Unclear authority.** Older files contain accepted decisions, unfinished proposals, superseded versions and historical Next lines. Age alone does not establish whether a file is authoritative. A new location must not silently promote a proposal, cancel an approval or remove an existing protection or release gate.
1. **Incorrect approval and test claims.** Copying an approved file does not approve a changed version. Tests passing at an old path do not establish that a rebuilt workspace works. S01 still needs independent review.
1. **Loss of work or evidence.** Useful material may exist only in local changes, ignored files or other branches. The separate routing-save branch and the live working copies need reconciliation before a clean baseline can be claimed.
1. **Privacy and reuse boundaries.** Reusable business assets must stay separate from private client material. Not everything in an old folder is automatically necessary, reusable or suitable for a new repository.
1. **Two competing live projects.** If old and new instructions both remain operational, later sessions could write to the wrong location or diverge. It must be clear which location is current and which is retained reference.
1. **Overbroad rewriting.** "Update everything" could alter historical evidence, quotations or records of the old repository that should remain accurate history. Current operating references and historical references need different treatment.

## What is still unknown

There is no complete inventory of useful material, dependencies, local-only files, conflicting instructions or repository references. No definitive carry-over list, new repository owner/name, new folder location, rollback arrangement or tested switch-over has been agreed. Existing backup and recovery gaps have not been resolved by the routing repair.

The required outcome is one clear working environment, consistent current documentation and repository references, recoverable history, preserved approvals and privacy boundaries, and a fresh-session check that starts the correct task. Fable needs to determine the scope and sequence with Brad. This brief does not prescribe the solution.

## Relevant starting evidence

Read these first, then follow only the source links needed to investigate the issues. This is not a request to load every historical record.

- [Research programme plan](PROGRAMME_PLAN.md).
- [Research queue](STATUS.md) and [programme decisions](DECISION_LOG.md).
- [S01 result and full check output](Handoff/Results/R-S01.md).
- [Routing correction and earlier clean-workspace proposal](SESSION_ROUTING.md).
- [Routing checkpoint, limits and save evidence](../00_Governance/Sessions/Checkpoints/2026-11-18-SESSION_ROUTING-4a7d.md).
- [Current worktree handover](../00_Governance/NEXT_SESSION.md), [AGENTS.md](../AGENTS.md) and [CLAUDE.md](../CLAUDE.md).

These links identify the present situation. They are not permission to resume the old training review or start S02 instead of addressing Brad's current request.

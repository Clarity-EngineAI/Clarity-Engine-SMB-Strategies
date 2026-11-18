# Clarity Engine: session routing and the older-work boundary

In plain words: use the research programme's queue and exact task prompts. Keep older work available without letting its handovers choose today's task.

Record: CE-SESSIONROUTE-20261118-4a7d. Date: 2026-11-18. Routing rule: authorised by Brad's request in this chat. Clean-workspace recommendation: proposed only.

## What changed

1. AGENTS.md now puts a named task before the general handover and replaces the conflicting generic-footer instruction.
1. CLAUDE.md points Claude to the same rules. Both the main checkout and the research worktree have the instruction files.
1. The worktree NEXT_SESSION.md routes generic resumes to the research queue. Its previous training-review handover is preserved unchanged in `00_Governance/Archive/2026-11-18_NEXT_SESSION_before_research_routing.md`.
1. The existing main-checkout CE-136 remains the sole opportunity register; its new routing observation is preserved in the main-checkout patch, without duplicating the register.
1. Existing main-checkout NEXT_SESSION, manifests and FIND_IT have unsaved changes from earlier work. They were left untouched. Its existing top notice already points to the worktree NEXT_SESSION, which is now corrected.

## Active and retained work

- Active programme sequence: `PROGRAMME_PLAN.md`, `STATUS.md`, the selected prompt and its result/review. D001 in `DECISION_LOG.md` records programme-plan approval.
- Next checked row: S02 Ready, with S01 Done. S01's Review cell remains empty. Check the queue again when the next chat starts.
- Older plans, code, brand assets, examples and decisions remain in place. They may supply a referenced input, but their old Next lines do not select the research task.
- This boundary does not make every older file obsolete. Existing accepted standards and privacy/release limits remain effective within their recorded scope. Conflicts must be stated and resolved against the current authorised task, not silently imported or discarded.

## Recommendation: a controlled clean workspace

A fresh working folder could help, but moving files before deciding what belongs there risks losing useful decisions or carrying the same conflicts across. This is a proposed process, not migration authority:

1. Make a carry-over list from the approved programme and its actual dependencies. Name each source, version, approval evidence, reason to keep it and intended destination.
1. Classify material as current and needed, useful but needing review, or retained history. Do not import a whole folder merely because it contains one useful item.
1. Agree the list and the new working-folder location with Brad. Keep private client material separate from reusable business assets. Preserve source copies and verify recovery before any move.
1. Build the clean workspace from only the agreed items, including current instructions, programme, checkers, evidence, selected brand sources and relevant accepted decisions. Use one current entry point and one queue.
1. Check links, permissions, tests and a fresh-session handover. The new chat must identify the correct task, completed predecessor and approval gate before it writes.
1. Switch the entry points only after Brad accepts that check. Keep the old workspace as retained history; no deletion is proposed.

Recommendation: finish S02's independent checker review first. Then ask Claude to prepare the carry-over list. The trade-off is some careful sorting now in return for fewer conflicting sources later. A new folder alone cannot enforce that boundary.

## Checks and limits

Routing checks cover the named S02 prompt, a generic resume through the current pointer and preservation of the previous handover. The saved checkpoint records exact results and remote saving.

The instruction-file mechanism was checked against [Claude Code's official instructions documentation](https://code.claude.com/docs/en/memory). These are instructions to the assistant, not a technical block on every possible mistake. No fresh Claude session has yet demonstrated the fix. No settings, hooks, agents or background processes were installed.

## Not checked

This was a focused routing check, not an audit of every historical file, link, approval or backup. Main-checkout files already changed by someone else remain untouched. The proposed clean workspace and carry-over list have not been approved or built. No prior approval was silently revoked.

[Back to the research queue](STATUS.md)

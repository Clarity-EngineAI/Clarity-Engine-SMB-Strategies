# Shared-record writing authority for Claude

- Date: 27 October 2026, Pacific/Auckland.
- Given by: Brad Friis, in chat with Claude.
- Exact words: "I approve for you to write shared records as required and when reviewed and approved by me"

## What it permits

Claude may write Clarity Engine shared records (for example `00_Governance/PROJECT_MANIFEST.md`, `00_Governance/NEXT_SESSION.md`, `00_Governance/NEXT_SESSION_MANIFEST.md`, checkpoints and prompts) when both are true:
1. The write is needed for the task.
2. Brad has reviewed and approved that specific write. Claude shows the exact text first and waits for a clear yes.

## What still applies

- One writer at a time. `00_Governance/CE-130_ROUTINE_SAVING_POLICY.md` line 16 says: "Name one active saver and shared-record writer. Claim `.git/clarity-engine-save.lock` exclusively". Claude does not write while Codex holds that lock or has unsaved changes in the same file. A clash stops the write and is reported to Brad.
- Earlier records are preserved, never deleted or rewritten.
- This does not cover GitHub saving (commit or push), repairs, approvals of findings, guides or standards, or settings changes. Each still needs its own authority.

## Conflict with existing records

The current records name Codex as "sole shared writer/saver" (`00_Governance/NEXT_SESSION.md`, top entry). This approval changes that to: Codex or Claude, one at a time, with Claude's writes approved by Brad each time. The manifest should record this change.

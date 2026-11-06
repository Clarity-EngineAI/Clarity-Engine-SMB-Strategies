# Clarity Engine Context Mode trial

Installed for Codex and Claude Code in this project only. The restricted connection and retrieval checks passed. Everyday usefulness remains unverified until a fresh interactive session uses it.

## What is enabled
- Context Mode 1.0.169 is pinned outside the repository at `/Users/admin/.local/share/clarity-engine/context-mode-trial/20261013-131728`. All installation scripts were disabled. The trial uses the existing Node runtime and its built-in SQLite support, without running native build or plugin-repair scripts.
- Only `ctx_index` and `ctx_search` are available. Indexing means making a local copy of a permitted document that can be searched for small excerpts. Original documents stay authoritative.
- Permitted inputs: `00_Governance/NEXT_SESSION.md`, the preserved S125 `REVIEW.md`, and a synthetic retrieval fixture outside the project. S125 is historical evidence; always read the current manifest directly before acting.
- Codex registration: project-only `.codex/config.toml`, already excluded from Git by existing rules. The server is optional, so its failure should not prevent Codex startup.
- Claude Code registration: the local-project `context-mode-trial` entry in `~/.claude.json`. No shared `.mcp.json`, plugin install, user-wide registration or trust/permission expansion.
- A small local guard exposes those two tools from the pinned package. The macOS process restrictions block network access, project writes and reads of other user documents, including credentials. Only the private trial folder is writable. These restrictions apply to the trial process, not the normal assistant.
- Separate Codex and Claude Code indexes live under `/Users/admin/.local/share/clarity-engine/context-mode-trial/20261013-131728/state/`. The indexes contain the synthetic fixture and the permitted S125 review. Usage counters are stored; chat transcripts are not captured. Retain locally while reviewing the trial. Removal preserves these files for recovery; delete only after a separate recorded decision.

## How to try it
1. Start a fresh Codex session in this project, or restart Claude Code in this project. Existing chats may not gain new tools automatically. Normal existing trust checks still apply.
2. Ask: "Use the Context Mode trial to index the permitted S125 REVIEW.md. Find F01 and F02 and give their wording and source. Treat them as historical proposals and check current project records before acting."
3. Check that both findings match the original, the excerpt is useful, and normal file reading still works. Stop using it if it hides needed detail, adds friction or fails.

This limited trial does not automatically shorten every conversation or process arbitrary shell output. It tests the value of selective indexing and retrieval first. More files, execution tools, automatic routing, capture or full plugin adoption need a separate review and authority.

## Checks and limits
- Three isolated MCP runs passed: probe, Codex configuration and Claude Code configuration. Each exposed exactly two tools and retrieved the expected marker, explicit lack of publication permission, and both real S125 findings.
- Eight prohibited calls per run were rejected: execution, upgrade, purge, credential indexing, directory indexing, cross-project search, inline content and URL fetching.
- Operating-system probes: credential reads, non-permitted project reads, project writes and network access denied; permitted reads and isolated writes succeeded. Starting the launcher outside this project was refused.
- Removal passed disposable-fixture checks and refused later conflicting settings. Syntax checks passed.
- Dependency audit: zero known reported vulnerabilities at the check time. This is not a full independent security audit.
- Synthetic input: 163,577 bytes. Combined index/search replies were about 99.1% smaller. This deliberately large fixture measures returned bytes, not real tokens, cost or whole-session improvement.
- Claude Code `mcp get` reports Connected. Codex `mcp get --json` recognises the exact restricted project entry. The SDK connection tests exercised both launch configurations. No interactive model turn or Codex desktop restart was performed, so desktop tool availability and everyday benefit remain unverified.
- The first guarded Codex write stopped because another session changed the global reasoning setting. That setting was preserved. Claude's CLI registration had succeeded independently; its empty permission lists and false trust flags were checked. The Codex project entry was then created separately. A first sandbox MCP check rejected the process working directory; the launcher was corrected to run inside its isolated folder and all final connection checks passed.

## GitHub status, checked 13 October 2026
GitHub has not received regular session saves. Live branch tips match local known history:
- `main`: five commits; latest `a1b8bd4` on 10 October 2026 at 04:33 NZ time.
- `codex/the-machine-diagram-20261010`: two further commits; latest `9260dbf` on 10 October at 18:49 NZ time. This separate branch does not include the later workspace backlog.
- At the initial inspection: 103 tracked files, 27 modified tracked files, 4,999 untracked files and 19 ignored files. Counts increased while other work continued. The later timestamped snapshot in CHECKS.json records 5,035 untracked files. Counts are snapshots, not a fixed inventory.
- No commits dated 11 to 13 October were found in the live branches' matching local histories. Uncommitted, untracked and ignored work is not a complete GitHub backup.
- This task did not stage, commit, push, fetch/merge, change remotes or create a saving automation. The existing separate GitHub saving plan was discovered and preserved, rather than duplicated: `00_Governance/CE-126_GITHUB_WORKFLOW_PLAN_REVIEW.md`. Standing upload permission and catch-up inclusion remain pending under that plan.

## Removal
Run the saved private script `/Users/admin/.local/share/clarity-engine/context-mode-trial/20261013-131728/rollback.py` with Python. It removes only this trial's two registrations, moves the original trial Codex file into the private backups folder and preserves unrelated Claude settings. It stops if either trial entry has been changed later. Restart both clients afterwards. Package, indexes and backups are retained. The script was tested on disposable copies; it has not removed the active trial.

## Background
ID: CE-CTX-127. Version: 1.0. Status: REVIEW. Authority: Brad Friis's direct trial request, recorded in REQUEST.md. Dependencies: installed Codex CLI 0.161.0, Claude Code 2.1.292, existing Node 25.9.0 and macOS sandbox-exec. No Clarity Engine standard or source content approved by this installation. Supporting evidence: CHECKS.json and PACKAGE_RECORD.json; full private installation/check records under `/Users/admin/.local/share/clarity-engine/context-mode-trial/20261013-131728/evidence/`. Private settings backups remain outside the project and must never be committed.

The guard relies on the pinned package's exported embedded-tool interface and this Mac's runtime path. An upgrade or runtime relocation needs rechecking; automatic updates are not enabled. This is the maintenance cost of the additional restriction.

Sources checked: [Context Mode repository](https://github.com/mksglu/context-mode), [published package](https://www.npmjs.com/package/context-mode/v/1.0.169), [official Codex MCP configuration](https://developers.openai.com/codex/mcp), [official Claude Code MCP scopes](https://code.claude.com/docs/en/mcp), installed source, local Git history and live `git ls-remote --heads origin`. Early broad reads were truncated; targeted sections and installed source were checked afterwards.

One next task: Brad reviews the existing GitHub saving plan and proposed standing permission. This trial is ready for a fresh-session check within its existing restricted scope. Broader adoption and permissions remain separate.
Recommended next-session model: gpt-6.1-sol.
Reasoning level: high.
Reason: Review saving authority and mixed-file coverage before any catch-up upload.

## Final preservation check
At 2026-10-13T13:27:19.573706+13:00, all 5,117 existing non-governance files matched their starting fingerprints. Only the four shared governance records changed among the original project files; concurrent changes were preserved before adding this close-out. Git index and HEAD were unchanged, global Claude settings matched their original fingerprint, and no Claude trust or allowed-tool expansion was recorded. Latest snapshot: 27 modified tracked files and 5,059 untracked files, including concurrent work and this task's records. See FINAL_CHECKS.json.

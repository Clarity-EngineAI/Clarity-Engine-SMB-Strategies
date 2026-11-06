# Clarity Engine GitHub saving workflow

## Purpose
Keep each session’s reusable project work safely saved on GitHub, with clear evidence of what was included and what was excluded.

## What the check found on 13 October 2026
- Repository: https://github.com/Clarity-EngineAI/Clarity-Engine-SMB-Strategies. Visibility confirmed PRIVATE; default branch main.
- Local main and GitHub main both point to a1b8bd4ff2538917c81be8ed92fa6048b312a909. Last commit: 10 October 2026 at 04:33 NZ time.
- 103 tracked files, 27 modified tracked files, 5,021 untracked files totalling 759,909,599 bytes (about 760 MB). Untracked means Git has no saved version of that file.
- 19 ignored files. Exclusions include archives, legacy source areas and local tool state. Those files are not covered by a normal GitHub save. No untracked file exceeds 50 MiB; this is not a complete large-file or content audit.
- The Machine has a separate historical branch/PR save record. That is scoped evidence, not proof that the workspace is backed up.
- Many close-outs explicitly excluded Git saving. Local completion therefore accumulated without remote coverage. A matching local/GitHub commit does not prove all working files were saved.

## Recommended approach
Use an explicit session-close saving rule, with standing permission for reviewed reusable material. Keep content approval separate: saving a Review asset records its history and does not make it an approved standard.

Benefit: saving becomes part of finishing work, without asking for the same routine permission every session. Cost: each session needs a short file review and verification. Avoid unattended uploads initially because this mixed backlog includes client/pilot material, licensed assets and preserved copies.

## First catch-up
1. Brad reviews the standing permission below. Confirm the private repository is the intended destination and check whether any website/deployment connection reacts to pushes. Private repository visibility does not establish absence of deployment.
2. Inventory every changed, new and ignored file. Classify reusable source, governance, required assets, client/private material, licensed files, generated evidence and duplicate transfer copies. Preserve originals; excluding a file does not mean deleting it.
3. Check staged contents for credentials, personal/client information and redistribution restrictions. Automated detection helps but needs human review. Existing tracked files need checking too. Exclusion rules do not remove files already in history.
4. Agree inclusion/exclusion coverage. Give every retained exclusion a location, reason, owner and separate recovery arrangement. Required evidence should not be discarded merely because it was generated.
5. Save approved groups in manageable commits on a codex/ branch. A commit is a named local snapshot; a push copies it to GitHub. Include the relevant governance, prompts and checkpoints. Never bulk-add the whole backlog without review.
6. Push the branch and verify its exact commit on GitHub. Use a pull request, a proposed change for review, for this first catch-up. Review existing branches/PRs for overlap; do not silently merge them or include unrelated changes.
7. Record included/excluded file counts, branch, commit, remote verification and remaining local changes. Test recovery in a separate temporary checkout without replacing this workspace. Merge only with the applicable authority.

## Every work session, once authorised
| When | Action | Expected result |
| --- | --- | --- |
| Start | Check branch, remote, pending local changes and GitHub state. Compare remote history before integrating changes. | Know what is already saved and what belongs to earlier work. |
| During | At meaningful milestones, review and commit eligible files. For long sessions, also push at a safe break. | Work is not left entirely to the final minute. |
| Close | Finish outputs, checks and mandatory handover first. Review and stage only eligible paths, including new files. Inspect staged changes; commit and push under the agreed branch policy. | The work and its handover are saved together. |
| Verify | Confirm the remote branch has the exact local commit. List all remaining modified, untracked and ignored material with reasons. | A precise saving report, rather than an unsupported backup claim. |
| Failure | Keep local files and commits. Record the error, affected paths and next recovery step. Retry only after resolving the cause. | Clearly labelled local-only work; no false success. |

Use main for routine internal records only after approval and deployment checks. Use a separate codex/ branch and pull request for substantial code, website, settings or standards changes. A remotely saved branch provides saving coverage while review waits. No force push, automatic merge, history rewrite, deletion or conflict resolution that discards work.

Close-out wording: “GitHub save verified: [branch], [commit], [time]. Included: [scope]. Still local: [paths/reasons].” If upload fails: “Saved locally only. GitHub save incomplete: [reason].” The commit identifier can be reported in chat without modifying a committed file to insert its own identifier.

## Weekly and monthly checks
- Weekly, during an active session: check pending branches, unsaved changes, ignored-file coverage and unresolved upload failures. Brad owns decisions; the active assistant performs the check. Scheduling is a separate approval.
- Monthly: recover selected documents and source from a separate checkout and check they open. Check the separate backup for excluded material. Record date, result and gaps.
- GitHub holds committed history, not every local file or all repository metadata. Maintain a separate recoverable backup for excluded files and repository recovery. Choose and verify the destination before claiming complete protection.

## Proposed standing permission for Brad to review
“Clarity Engine assistants may review, commit and push eligible reusable project files and session records to the existing private repository at safe milestones and each session close. Preserve asset approval states. Exclude secrets, confidential client data without separate explicit approval, and files without confirmed redistribution rights. Report exact remote verification and remaining local material. Use separate branches for substantial changes. Stop for conflicts, unexpected repository visibility/deployment behaviour, or unclear inclusion. This does not permit publication, merges without authority, settings changes, unattended schedules, deletion, history rewrites or expanded access.”

After acceptance, add the agreed rule and plan route to AGENTS.md and the close-out instructions. Test it with a small eligible save, then complete the reviewed backlog. No installation or new framework is needed.

## Background record
ID: CE-GIT-126. Version: 1.0. Status: REVIEW. Authority: Brad Friis. Current user request authorises inspection and planning; ongoing push authority is NOT CONFIRMED. No commit, push, configuration change or automation performed in this task.

Sources: local Git status/log/file inventory and .gitignore; live git ls-remote; live GitHub repository visibility; AGENTS.md; manifest v2.26; NEXT_SESSION.md S125; PROJECT_CONTEXT.md startup routes; The Machine GITHUB_SAVE_RECORD.json. Initial combined reads were truncated; relevant startup/current state and Git evidence were recovered with narrower reads. No full backlog privacy/licensing audit, deployment inspection, authentication write test or recovery trial completed.

Official references checked 13 October 2026:
- https://docs.github.com/en/get-started/getting-started-with-git/ignoring-files
- https://docs.github.com/en/repositories/archiving-a-github-repository/backing-up-a-repository
- https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository

One next task: Brad reviews the saving workflow and proposed standing permission. Preserve S125 discovery findings and all independent approval gates.
Recommended next-session model: gpt-6.1-sol.
Reasoning level: high.
Reason: Review mixed-file coverage and saving authority before the first catch-up upload.

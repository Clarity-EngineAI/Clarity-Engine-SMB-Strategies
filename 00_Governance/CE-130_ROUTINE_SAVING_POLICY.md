# Clarity Engine routine saving policy

Routine saving is authorised for reviewed reusable project files and session records in the existing private GitHub repository. Saving records work; it does not approve the content or release it for use.

## Authority and limits

Brad Friis instructed: “Save routinely within agreed limits” and “Resume Clarity Engine from 00_Governance/NEXT_SESSION.md” on 13 October 2026. This accepts CE-126's proposed bounded standing permission, as constrained by CE-129's findings. Decision D-SAVE-130-3f82. Policy CE-GIT-130 v1.0, APPROVED for this saving scope only. Earlier CE-126 and CE-129 remain preserved Review evidence.

Amended 27 October 2026 to v1.1 by D-ROLES-298-dfe8 (`00_Governance/Reviews/CE-S298-CLEAN-HANDOVER-20261027-dfe8/ROLE_DECISION.md`): Claude is the default saver and shared-record writer; Codex saves only when Brad hands it a step. Save branches use `claude/` or `codex/` to match the active saver. All other limits are unchanged.

Clarity Engine assistants may review, commit and push eligible reusable project files and session records to `Clarity-EngineAI/Clarity-Engine-SMB-Strategies` at safe milestones and each session close. Preserve asset approval states. Exclude secrets, confidential client data without separate explicit approval, and files without confirmed redistribution rights. Report exact remote verification and remaining local material. Use separate branches for substantial changes. Stop for conflicts, unexpected repository visibility/deployment behaviour, or unclear inclusion. This does not permit publication, merges without authority, settings changes, unattended schedules, deletion, history rewrites or expanded access.

Do not ask for routine saving permission again within this scope. Review eligibility for each named group; the standing rule does not clear the mixed backlog. No private backup destination has been chosen or authorised. Preserve excluded files locally and report that their off-device recovery is unverified; that gap does not prevent a separate eligible group from being saved.

## Each save

1. Read the current local handover and this rule. Confirm the account, private destination, branches, live tips, hooks, workflows, connections and pending work. Use a named branch for the active saver (`claude/` or `codex/`) while direct-main saving remains unreleased. Keep the authoritative root on its existing branch.
2. Name one active saver and shared-record writer (Claude by default, or Codex when Brad hands it the step). Claim `.git/clarity-engine-save.lock` exclusively with a session owner and timestamp. An existing other-owner lock is a conflict, not permission to remove it. Use an isolated worktree with its own Git index, the list of staged files. Copy only reviewed paths, preserving the dirty authoritative root and other worktrees. Re-read shared files and compare fingerprints immediately before editing or copying. These guards do not prevent every concurrent change.
3. Record explicit paths, dependencies, rights, privacy review and exclusions in an inclusion register. Review the full contents of new and changed files, including required binary assets. A credential scan is supporting evidence, not a privacy or licence clearance. Do not use broad staging or mirror pushes.
4. Finish local outputs and the mandatory checkpoint, prompt and navigation updates. Stage only the named group in the isolated worktree. Inspect the staged paths and content, then make a commit, a local snapshot, and push that explicit branch to GitHub. Substantial work and the first catch-up use a draft pull request. Do not merge or silently duplicate existing PR #1's diagram scope.
5. Verify the exact remote commit and each included file. Restore the first group from GitHub into a separate folder, compare file fingerprints and read the documents. This proves only the tested group. Do not overwrite the authoritative workspace.
6. Save a receipt naming the content commit, verified time, included scope, exclusions and restore result. Save that receipt and verification evidence in one final record commit. Report that record commit in chat without inserting its own identifier into itself. Stop this sequence after two commits; later status belongs in the next session's save.
7. Keep files and commits if any upload fails. Mark affected work local-only, record the failure and the next recovery action. Release only this session's lock. No unattended retries or schedule.

## Outstanding work and recovery

`00_Governance/SAVING_STATUS.md` owns the dated remainder, failed-save and restore register. The active assistant checks it weekly during an active session and tests representative recovery monthly during an active session. There is no unattended automation. Brad decides exceptions and the separate private-backup destination, access, retention and excluded-file recovery scope before that backup is set up.

The first save is limited to the explicit S130 inclusion register. The large historical manifest, pointer/index/source map, original evidence copies, client/pilot material, licensed binaries, website changes, trial installation/configuration and other backlog are outside that save. Do not infer whole-workspace backup, full historical clearance or an excluded-file restore from this small test.

## Source routes

- Preserved proposal: `00_Governance/CE-126_GITHUB_WORKFLOW_PLAN_REVIEW.md`.
- Preserved findings: `00_Governance/CE-129_GITHUB_SAVING_STRATEGY_REVIEW.md`.
- Scope and live checks: `00_Governance/Sessions/Checkpoints/2026-10-13-130-3f82_SAVING_CHECKS/INCLUSION.json` and `PREFLIGHT.json`.
- First save receipt: `00_Governance/CE-130_GITHUB_SAVE_RECEIPT.md` after successful verification.

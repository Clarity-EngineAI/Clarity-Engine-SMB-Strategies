# Clarity Engine GitHub saving strategy review

The strategy is not ready for a catch-up upload or a claim of complete backup. CE-126 is a sound starting proposal, but the file review, connection checks, authority and recovery arrangements are incomplete. This review does not accept that proposal or implement its recommendations. A later explicit instruction separately authorised removing SonarCloud access from this repository; that access reduction is complete.

## Verified position

Checked 13 October 2026, Pacific/Auckland. File inventory at 13:42, before this review's outputs. Counts are expanded files, not collapsed folders.

| Check | Result |
| --- | --- |
| Intended destination | `Clarity-EngineAI/Clarity-Engine-SMB-Strategies`, supported by existing saving decisions D67 and D98. GitHub owner is a personal User account, not an organisation. |
| Account and access | GitHub connector and CLI both identify `Clarity-EngineAI`. API reports admin/push ability; this is not permission to perform a task. |
| Visibility/default branch | Private; `main`. Both fetch and push remote: `https://github.com/Clarity-EngineAI/Clarity-Engine-SMB-Strategies.git`. |
| Local branch and tracking | `main` tracks `origin/main`; both live tips `a1b8bd4ff2538917c81be8ed92fa6048b312a909`. |
| Other branch and tracking | `codex/the-machine-diagram-20261010` tracks its matching origin branch; both live tips `9260dbf87e311b4e7dd895938e2340eec7d055f1`. Separate local worktree is clean. |
| Files | 103 tracked; 27 modified; zero staged; 5,073 untracked, 763,344,824 bytes; 20 ignored, 2,050,416 bytes. |
| Exact current-path coverage | 76 local files match main; 14 further files match only the diagram branch. 5,106 local files are absent or different at both branch tips, including ignored files. This is a current-path comparison, not a claim that every byte is absent from historical objects. |
| Existing pull request | Only PR #1: open, draft, two commits, 14 added files, no deletions. GitHub reports mergeable, state `unstable`; that is not approval or a successful test. |

Evidence is in [the check folder](Sessions/Checkpoints/2026-10-13-129-9d71_GITHUB_STRATEGY_CHECKS/). `LOCAL_BASELINE.json` records paths, sizes and fingerprints; `COVERAGE.json` compares every baseline file with both live GitHub trees. Trees were not truncated. Some copied bytes already occur elsewhere in saved branch history; `HISTORICAL_BLOB_CHECKS.json` distinguishes that from recoverable current paths.

## What saving would trigger

| Action | Verified behaviour and limit |
| --- | --- |
| Local commit | No active Git hooks found; only `.sample` hooks. No custom hook directory or file monitor configured. A commit itself does not send work to GitHub. LFS filter configuration exists, but its executable is unavailable; no standard LFS pointers were found in small reachable-history blobs. |
| Push | Updates the named remote branch. GitHub Actions is enabled, allowing all actions, but there are zero workflows and zero recorded runs. Repository webhooks list is empty. External GitHub Apps are a separate connection. |
| Pull request | Existing PR #1 has a historical cancelled SonarCloud check. Initially three repository apps were connected. After the authorised removal, repository Apps lists only ChatGPT Codex Connector and Claude. SonarCloud has no installation access to this private repository. Other apps' full permissions and account authorisations remain unverified. |
| Merge | Would change main and could activate main-branch consumers. Both branches report `protected: false`. Detailed protection/ruleset API reads return plan-related 403 responses. No merge was performed. |
| Publication/deployment | API reports `has_pages: false`; Pages endpoint returns 404. No deployments or environments are recorded. No deployment configuration was found among the inventoried filenames or either remote tree. External deployment dashboards and OAuth connections remain unverified. |

No deployment was demonstrated. Absence of Actions, webhooks or recorded deployments does not prove that an external service cannot read this private repository. GitHub documents [workflow triggers](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows), [Pages sources](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site) and [app access](https://docs.github.com/en/apps/using-github-apps/reviewing-and-modifying-installed-github-apps) separately.

## Findings

P1 means resolve before relying on the saving process. P2 means repair the workflow or record during the first bounded improvement. “Confirmed” describes the observed gap, not an assumption that loss or disclosure has occurred.

### F01 | P1 | Confirmed: most current work has no current-path remote save

- Evidence: `LOCAL_BASELINE.json` and `COVERAGE.json`. `AGENTS.md`, the next-session pointer/index and project context are untracked. All 138 prompts and 1,399 non-ignored checkpoint files are untracked on main; only the Machine pair is present on the other branch. Discovery has 1,498 untracked files and only a tracked empty-folder marker. Website v8 has 71 untracked files. The tracked manifest and older website have unsaved changes.
- Consequence: a fresh main checkout cannot resume the current project or reproduce current assets. A matching main tip proves only that the existing commits match.
- Smallest correction: review eligible files in named groups, including source, required assets, decisions, evidence and handovers; save and verify each group. Keep a dated remainder list. Brad must authorise saving and inclusion; no bulk staging.

### F02 | P1 | Confirmed gap: external effects are not fully mapped

- Evidence: `GITHUB_READS.json`, `CONNECTION_AND_BACKUP_LIMITS.json`; initial live repository Apps page listed three apps; after the authorised SonarCloud removal, it lists two. Actions has no workflows. Historical cancelled SonarCloud check runs exist on both tips. Other app/OAuth permissions and external hosting settings remain unverified. No accidental deployment is confirmed.
- Consequence: a push, PR or merge could share source with an app or activate an unknown consumer. A private repository is an access setting, not a deployment barrier.
- Smallest correction: record each app's repository access, events, purpose and owner; check any linked hosting account and branch rules. Treat unknown consumers as unresolved before uploading sensitive material. Brad owns settings decisions. Do not expand access to complete inspection.

### F03 | P2 | Confirmed, resolved access scope: SonarCloud showed no demonstrated checking value

- Evidence: both live tips have `SonarCloud Code Analysis`, app `sonarqubecloud`, conclusion `cancelled`. `PR1_READ.json` reports `unstable`. This does not establish why analysis was cancelled. It is not a backup, licence check or full privacy review.
- Benefit/cost: SonarQube Cloud can check software without a local workflow. Its [automatic analysis documentation](https://docs.sonarsource.com/sonarqube-cloud/analyzing-source-code/automatic-analysis) says it can run after default-branch or PR-branch pushes. Initial setup can be simple, but choosing useful scope, checking findings and maintaining access costs attention. Before removal, its access covered only the saved subset here, not the newer local tools.
- Consequence: cancelled analysis offered no successful checking evidence while the integration retained source access. It should not have been counted as a successful check or a required part of saving.
- Smallest correction and authority: Brad's latest explicit scope answer was “Remove access only to Clarity-Engine-SMB-Strategies”. This supersedes the earlier ignore wording. Completed: changed GitHub from All repositories to Only select repositories, preserving the other 31 current repositories and excluding this target. The saved set was re-read and matched; repository Apps now lists only the two other apps. Future repositories need explicit selection.
- Evidence/limits: `SONAR_ACTION.json` and `SONAR_REMOVED.jpg`. No account-wide uninstall, service-data deletion or new push. Existing historical check results remain. Any data Sonar already holds was not inspected or removed. No further Sonar setup is recommended for this project.

### F04 | P1 | Confirmed: exclusions do not define a safe upload set

- Evidence: `.gitignore:33-47` excludes ZIPs, selected legacy paths and tool state. The two `Clarity_Engine_Transfer` folders contain 16 untracked expanded files, including pilot/reference material; excluding their ZIPs does not exclude those copies. Six retained ZIP evidence files under checkpoints are ignored. `LOCAL_REF_CHECKS.json` also identifies 134 local internal Codex tree references at inspection, outside normal branches.
- Consequence: broad staging could disclose unreviewed source copies, embedded licensed material or private information. A broad mirror push from this local repository could bypass file review by sending internal references. No disclosure is established.
- Smallest correction: use a path inclusion register and explicit named-branch pushes. Review copied folders and embedded PDF/DOCX/image content as well as text and existing tracked files. Preserve excluded files. Do not mirror-push local internal references. Brad must approve inclusion/client handling; history rewriting or deletion needs separate authority.

The limited credential scan found no matches in 3,364 current text files. It skipped 1,832 ignored/binary/large files and did not audit historical contents. It cannot clear the backlog for upload. Open font licence files exist, including the tracked v3 assets; that does not establish rights for every font, image or embedded document. [GitHub's ignore guidance](https://docs.github.com/en/get-started/git-basics/ignoring-files) confirms that ignore rules do not remove already tracked files. [Sensitive-data removal](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository) requires a separate response if exposure is discovered.

### F05 | P1 | Confirmed gap: excluded and external material has no verified recovery arrangement

- Evidence: `00_Governance/CE-126_GITHUB_WORKFLOW_PLAN_REVIEW.md`:23,43-44 requires a separate arrangement but does not name one. `00_Governance/Source_Review/CE-002_SOURCE_RECONCILIATION.md:110` and README:54 retain that unresolved requirement. Time Machine reports no destinations and no latest backup path. Ignored archives, original sources and `.codex/config.toml` are outside normal saves. S127's installation, configuration backups, indexes and rollback script live outside this repository.
- Consequence: loss of this computer could lose important evidence or the ability to restore the setup. Other backup software may exist; none was verified here. Local copies and fingerprints alone do not provide off-device recovery.
- Smallest correction: Brad chooses an approved private backup destination. Record scope, access, retention, owner, last successful copy and a restore result, including required external assets and configuration. Protect secrets separately; do not upload private configuration to Git. Test selected Git and excluded files in a separate location. Backup setup/spending needs authority.

GitHub's [backup guidance](https://docs.github.com/en/repositories/archiving-a-github-repository/backing-up-a-repository) distinguishes Git history from other recovery data. A mirror clone of the remote cannot capture files never uploaded from this workspace.

### F06 | P1 | Confirmed: session completion and saving authority remain disconnected

- Evidence: `AGENTS.md:108-122` mandates local handover but has no accepted Git-saving step. `00_Governance/CE-126_GITHUB_WORKFLOW_PLAN_REVIEW.md`:46-52 proposes standing permission; `00_Governance/CE-128_SESSION_RECORD_RECONCILIATION_REVIEW.md:52-54` says it was not accepted. D67 and D98 authorised particular website/diagram saves, not all future sessions. `00_Governance/Sessions/Checkpoints/2026-10-10-61_WEBSITE_IMPLEMENTATION_AND_GITHUB.md:40` explicitly leaves final handovers outside its website commits.
- Consequence: a task can be completed locally while its results remain unsaved remotely. Requiring asset approval before every save would also create an unnecessary wait; saving a Review asset need not approve its content.
- Smallest correction: Brad records one exact saving policy, either bounded standing authority or one-off authority. Define eligible material, branch destination, limits and stop conditions; link the accepted rule into close-out instructions. Once granted, do not request routine permission again inside that scope. Content adoption, client handling, publication, deployment and merge authority stay separate. The active assistant performs the save; Brad resolves exceptions.

### F07 | P1 | Confirmed: branch review does not protect shared concurrent work

- Evidence: `00_Governance/CE-126_GITHUB_WORKFLOW_PLAN_REVIEW.md`:31,37 mentions branch checks but does not name a shared-record writer or an index guard. Multiple historical sessions record concurrent governance conflicts. Both branches are unprotected. PR #1's 14 files are also local untracked files on main and match exactly; catch-up could duplicate them in a second PR. Existing worktree is clean, two commits ahead of main.
- Consequence: two sessions can overwrite governance or accidentally include another session's staged work. Blindly recreating the Machine save confuses review and merge ownership. Separate worktrees isolate files, but do not automatically carry uncommitted authoritative-root work.
- Smallest correction: agree one active saver/shared-governance writer; record starting branch/index and intended paths; re-read shared files immediately before guarded writes. Use one named branch per substantial task. Inspect staged paths, halt on unexplained changes, and preserve conflicts. Reuse PR #1's saved scope or explicitly decide its relationship to catch-up. No automatic merge, reset, force push or automatic stash. Branch protection is a later paid/settings decision, not a reason to make the repository public.

### F08 | P2 | Confirmed design gap: post-upload records lack a durable owner and sequence

- Evidence: `00_Governance/CE-126_GITHUB_WORKFLOW_PLAN_REVIEW.md`:26,33-39 finishes handovers before upload, then requires recording the result. It sensibly avoids inserting a commit's own identifier into itself, but does not say how later result/failure records receive remote coverage. Weekly/monthly checks are proposed, with no due register or first restore result.
- Consequence: verification notes can remain local or cause repeated “one more save” loops. Failed saves may be left unresolved between sessions.
- Smallest correction: the pre-save checkpoint lists paths and pending verification. After upload, write a receipt naming the already-created content commit, time, coverage and remainder. A small follow-up record commit can save that receipt; report its own identifier in chat. If either upload fails, label the corresponding files/commit local-only and give Brad a recovery action. Maintain one dated outstanding-save/restore row; no unattended retry or schedule without authority.

### F09 | P2 | Confirmed: startup records are available but too repetitive, with a wrong path

- Evidence: baseline manifest is 2,283 lines/424,546 bytes; pointer 669 lines/86,254 bytes. Manifest:29 tells readers to use older D137 for the current single task despite newer D138/S128 routes. The scoped literal-path check found one missing route among 1,264 references: manifest:1770 points to `00_Governance/Sessions/Checkpoints/2026-10-12-096_BOOST_AI_ORIGINALS/` inside this workspace. `00_Governance/Sessions/Checkpoints/2026-10-12-096_BOOST_AI_CORRECTIONS.md:21` correctly places it under the separate `__BOOST/Discovery_Preparation_2026-10-09/` workspace; that external folder exists.
- Consequence: broad startup reads truncate, older instructions appear current, and a wrong path can be mistaken for lost evidence. The 18-pair S128 reconciliation was useful, but was not an all-history link audit.
- Smallest correction: correct the source pointer without moving client files; keep one short current summary and links to preserved historical records. Archive/restructure only under an agreed preservation decision. Add a small current-link check later. No evidence deletion or approval change. This review updates only its own current routes and handover, preserving older text.

### F10 | P2 | Confirmed: backup wording and portable recovery exceed the evidence

- Evidence: README:3 says the repository backs up the master library; its startup links lead to untracked local files absent from remote main. CE-126's 5,021 and S128's 5,065 untracked counts are dated snapshots, not current counts. `01_Brand_System/Review/CE-S101-TYPE/REVIEW.md:49-51` depends on fonts in Downloads; line 107 records embedded fonts in its PDFs. `01_Brand_System/Review/CE-S106-DOCSYSTEM-20261012-a91c/background/LICENCE_AND_SOURCES.md:7-13` holds purchase-specific rights and uses fallback exports. This is an unresolved distribution check, not a finding of infringement.
- Consequence: a reader of GitHub may overestimate coverage; a recovered HTML/source file may lack its dependencies or have unresolved redistribution rights. An opening/render check is different from restoring editable source and its assets.
- Smallest correction: state verified branch/commit/scope and local remainder in README and receipts. Keep old counts labelled by date. Record each required external input, permitted fallback and private recovery route; verify an actual moved/recovered package after authority is granted. Keep font-entitlement and content approval gates separate from saving eligibility.

## Recommended workflow, after authority and preflight

1. Check account, private destination, branch tracking, live tips, apps and pending local/staged work. Name the active saver. Do not integrate remote changes into dirty work automatically.
2. Finish the asset and local handover. Review its explicit file set, dependencies, evidence and rights. Keep uncertain files outside the upload and give them a private recovery route.
3. On an authorised `codex/` branch, review staged contents and paths, commit a local snapshot, then push the explicit branch. Use a draft PR for the first catch-up and substantial work. A remote branch can preserve work while content review waits.
4. Verify the exact remote commit and the expected file tree. Record included/excluded scope, remaining local work and failure state. Save the receipt using F08's finite sequence.
5. Restore representative source, assets and handovers into a separate location; open/rebuild what matters. Test the excluded-file backup separately. A merge or publication requires its own authority.

Immediate repairs: settle F02/F04/F05/F06, preserve the existing branch scope, repair misleading routes/claims and run one small authorised save/restore before catching up the rest. No new framework is needed.

Later improvements: a small read-only coverage/link checker would reduce missed files, with a modest script/test maintenance cost. A secret scanner could assist human review, with installation, updates and false-positive handling costs; it would not prove privacy or licensing. Consider branch protection only if its benefit justifies a private-plan change. Do not install LFS or a deployment pipeline for this backlog: no inventoried file exceeds 50 MiB. Add scheduling only after a manually proven process and separate authority.

## Checks and limits

- Completed: local branch/tracking/worktree/index/config/hook inspection; full baseline inventory and exact-file comparison with both live trees; PR and connection metadata; five reported saving commits verified directly on GitHub and locally; 1,264 literal source-path references checked; scoped credential patterns; local Git integrity check. `git fsck` reports no corruption, with dangling objects retained. These are integrity/identity checks, not a recovery trial.
- Recent checkpoint/prompt routes checked against their existing S128 register. No other chat was messaged or woken. No original product/security/participant tests rerun. All original approval rows and protected work must remain unchanged through close-out.
- Unverified: every-file privacy/licence review, history-wide secret audit, full app/OAuth permissions and external hosting, push/authentication write test, full repository-metadata backup, external-client recovery, actual restore/open/rebuild. No current-data loss or disclosure is established.
- Initial broad terminal reads were truncated. Required current headers, startup routing, approvals and named reports were recovered through narrower reads and structured checks. Historical prose/HTML/JSON links were not exhaustively validated. Memory lookup found no relevant entry; no memory-derived facts used.

## Background and next action

Asset CE-GIT-129-9d71, v1.0, internal status REVIEW. Task CE-GITHUB-STRATEGY-129. Authority: Brad Friis's current strategy-review request and later SonarCloud steering. The final explicit SonarCloud instruction authorised scoped access removal, completed and verified for this repository only while retaining the other 31 current repositories. Future automatic repository access is off. No staging, commits, pushes, merges, publication, deletion, installation or access expansion occurred. No other settings changed.

One next task: Brad reviews this report and records the bounded saving, inclusion and recovery decisions before catch-up work. SonarCloud removal is no longer a pending task.

Recommended next-session model: gpt-6.1-sol.
Reasoning level: high.
Reason: Resolve mixed-file coverage, connection risks and saving authority before a first recoverable save.

Resume Clarity Engine from 00_Governance/NEXT_SESSION.md.

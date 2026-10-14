# Clarity Engine | Backup and delivery review background

Asset CE-BACKUP-165 v1.0 Review. Task CE-S165-BACKUP-20261015-b7c4. 15 October 2026, Pacific/Auckland. Review complete; backup implementation pending. No master-standard approval inferred.

## Authority and current statements

D-DELIVERY-165-b7c4: Brad instructed future delivery of the finished tool into Documents with private client files in a separate protected folder. Before handover: prove opening from the new location, actual iCloud readers and complete record recovery. Closed recovery copies fit; active records in iCloud require a separate technical check. This is an accepted future requirement, not permission to migrate now or release real-client use.

D-BACKUPREVIEW-165-b7c4: Brad requested examination and resolution of backups and asked whether an external drive and Time Machine are the smartest approach and whether folders can be selected. Research, read-only examination and written scope are authorised. Time Machine configuration, new volumes, formatting, transfers, deletion and app changes have not been approved by this request.

Brad's clarification: avoiding all lost work is the aim, but he needs a realistic approach and cannot pay for SharePoint or managed IT. He owns an external drive containing files. These are operator statements. No numeric maximum loss or recovery time is agreed; do not turn the assistant's proposed hourly setting into acceptance. No drive erase authority. D-SAVE-130-3f82 continues for eligible neutral project/session files only.

## Checked evidence

Read current S164 handover/manifest/context, operative startup routes, S164 next decision/result/background, CE-130 and relevant CE-136 opportunities. The startup subsection still referred to S163's now-completed Save as blocker; corrected the current route in context without rewriting historical evidence. Existing private location record retains older untested wording; S164 evidence supersedes it for the two practice records. Exact private record unchanged.

Read-only checks on 15 October: macOS 26.6.2; Time Machine reports no destinations and no backup running; FileVault On. Project and private-client parent report Included in the Time Machine exclusion query. That only checks those two paths, not every descendant, payload, cloud item or a completed backup. Working, Copy Preparation and Restore remain owner-only mode 0700. No external physical drive was listed at the check; the existing drive's format, free space, health and contents are unverified. Raw paths/results are protected in local-evidence/PRIVATE_DEVICE_CHECKS.json, excluded from GitHub. No account pages inspected or permissions changed.

S164 proves downloaded bytes/internal entries and two complete practice records restored using the app already installed on this Mac, under a specifically approved protected-copy correction. It does not prove a replacement Mac, app rebuild, account loss, the proposed Documents location or real-client release. Reuse that pass; do not repeat it unnecessarily. [S164 result](../../../02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/revisions/CE-S164-RECOVERY-RETRY-20261014-a9b3/RESULT.md).

Current source inspected: server.py uses SQLite and accepts an explicit --data path, with an app-relative default. launch.py record_path places databases beneath ROOT/.local; launch files, keys and logs are also app-relative. START_LOCAL.command prefers a Python runtime in a cache, then an available python3. Moving the folder alone therefore fails the separate-client-storage requirement and does not establish a self-contained replacement-Mac installation. No launch, source edit, runtime access or client change performed.

## Recommendation and gaps

Start with encrypted broad Time Machine coverage on a checked existing drive, plus the existing private off-device closed-copy route. Benefits: built-in tool, no new subscription and coverage of files outside GitHub. Costs: drive capacity, connection discipline, first-backup duration, occasional restore checks and password custody. A new provider or backup framework is unnecessary at this stage.

Time Machine configuration cannot promise zero loss. For each failure, measure from the newest proven recoverable copy that survives that failure. A current attached drive helps with laptop failure; a separate off-device copy is necessary if both are lost. App-specific consistency must be tested before counting a live database backup towards a loss target. Closed complete copies avoid depending on untested live-file copying; they can still be older than the newest answer. Zero-loss acknowledgement would require each save to reach another surviving store before it is treated as protected, with connectivity and complexity trade-offs. No such design is approved or claimed here.

A separate volume on the existing drive may be feasible. Do not promise non-destructive setup before inspecting its layout and preservation options. If it needs erasing, stop for a specific preservation/erase decision. FileVault protects the Mac, not an unencrypted external backup. Keep backup-unlock material usable without the failed Mac and outside GitHub/chat.

Retention conflict remains open: the agreed active-record keeping period is 30 calendar days after both completion and sign-off, with an inactivity review after 30 days and no automatic deletion approval. Time Machine ages backups by schedule/capacity and has no demonstrated per-client deadline here. Agree backup-version retention, confidentiality/consent, loss scenarios and deletion handling before backing up real records. Do not represent deleting an active file as deletion from backup.

## Sources checked on 15 October 2026

- [Apple Time Machine setup/frequency/encryption](https://support.apple.com/en-nz/104984): setup path, encrypted backup password, hourly option, resume after reconnect, completed-backup time and capacity guidance.
- [Apple exclusions](https://support.apple.com/en-nz/guide/mac-help/mh15622/mac): exclusion list; macOS-installed system files/apps are not covered like ordinary user files.
- [Apple disk formats](https://support.apple.com/en-nz/guide/mac-help/mh15139/26/mac/26): APFS preference and separate volumes. Device layout remains uninspected.
- [Apple local snapshots](https://support.apple.com/en-ie/102154): local copies stay on the Mac, so they do not solve loss of that Mac.
- [Apple iCloud files](https://support.apple.com/en-nz/guide/mac-help/mchl1a02d711/mac): Documents sync is conditional; local availability must be checked.
- [Apple iCloud sharing](https://support.apple.com/en-gb/guide/icloud/mm59dd13d0be/icloud): participant/access controls and shared-parent inheritance. No actual iCloud readers verified.
- [SQLite copying guidance](https://www.sqlite.org/howtocorrupt.html): copying during a transaction can be inconsistent; closed copies or a database-supported backup method need complete companion handling. This is not evidence that Time Machine necessarily corrupts SQLite.
- [Apple restore behaviour](https://support.apple.com/en-nz/guide/mac-help/mh11422/26/mac/26): ordinary Restore returns files to original locations. A future test must plan a separate recovery route and preserve the originals before execution.

Some initial aggregated reads/searches were truncated; operative policy/current header/startup/source sections were reread in bounded form. One incorrect source glob and one guessed fingerprint filename were unavailable; actual server/launcher source was then located and read. No full historical/account/device audit. Beginner read-through only, no participant trial or new restore.

## Sole next task and gate

Brad reviews [the plan](BACKUP_PLAN_REVIEW.md) and supplies/connects the existing drive for a bounded read-only suitability check. Record layout/free space, files to preserve, proposed coverage, maximum acceptable loss/time, permitted readers, retention and password-recovery plan. Only then approve a concrete setup scope. No formatting, settings, copies, new volumes, installation, app relocation/code change or recovery execution before the relevant authority. Existing local-folder and Google Drive approvals persist; no repeat request for them.

Recommended next-session model: gpt-6.1-sol.
Reasoning level: high.
Reason: Assess a drive containing files and define recovery coverage without risking existing data or widening permissions.

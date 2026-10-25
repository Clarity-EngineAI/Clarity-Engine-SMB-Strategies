# Clarity Engine | Protection and recovery checks

For Brad Friis. 14 October 2026.

The local folders and Google sign-in protection have supporting evidence. You confirmed the Drive folder is Restricted with only you listed, recovery contact methods work on another device, and no sync app was set to copy the client folder. A recovery copy has not yet been made or restored.

## What was checked

| Check | Result and evidence |
| --- | --- |
| Private locations | Existing LOCATION_RECORD.md found using the parent you supplied. Exact folders and Drive destination reused. No folders recreated. |
| Local access | Direct check: three folders remain 0700, private record 0600, owned by your Mac user, with no displayed extra access rules. Parent remains 0755. No symlinks in the resolved target route. These permissions do not block administrators or programmes running as your user. |
| Disk protection | Direct check: FileVault is on. Its password-reset/recovery route was not tested. |
| Sync | Direct check: folder is beneath the Mac user folder, outside standard iCloud and provider storage paths; OneDrive and iCloud processes are running. You reported no sync or backup app was configured to copy this folder. Custom settings were not independently audited. |
| Google sign-in | Direct view of the expected account: two-step verification is on; recovery phone and email are configured. No passwords or codes were requested. |
| Recovery access | You confirmed the recovery phone or email can be used on another device. No sign-out, account-recovery attempt or lost-device test was performed. |
| Drive access | Direct view opened the exact folder under the expected account, directly under My Drive. Reopened sharing returned “sharing is unavailable”. You then reopened it and reported Restricted with only Brad listed. This is your current check, supported by S160's prior direct successful restriction. Recheck the uploaded item's access during any authorised rehearsal. |
| Independent copies | Time Machine reports no configured destination. No verified client recovery package or independent restore exists. This does not prove there are no other backups. |

## Recommended first check

Review the [specific practice scope](PRACTICE_SCOPE_REVIEW.md). Restore two made-up records using the existing app on this Mac, with complete database contents, meeting notes, permission records and an output list. Keep the originals and downloaded package unchanged.

This is a narrower first stage than S158's proposed complete app-and-record package. It avoids uploading an app folder containing old records, access keys, artwork or bundled dependencies. The trade-off is that it proves record recovery only in the existing environment. It does not prove that the app can be rebuilt after loss of this Mac.

## What remains for wider recovery and real use

- Check the FileVault recovery route without disclosing its key, and the remaining S146 computer, screen-lock and sharing controls.
- Check which connected apps can read Drive before treating folder ownership as proof of all effective access. The account page shows linked apps; their permission scopes were not reviewed. No unauthorised access was demonstrated.
- Agree acceptable lost work and time to recover for real-client operation. A 60-minute rehearsal limit is a stop rule, not an agreed recovery target.
- Plan an independent rebuild with the exact app files, runtime and dependencies. S138 still records unresolved logo upload/redistribution evidence; optional PDF/PNG exports rely on installed ReportLab, Pillow and fonts. No binary, font, runtime or artwork is cleared for upload by this review.
- Complete the separate privacy wording, participant authority, notices, retention, return and incident checks in S146 before real-client use.

[Background evidence](BACKGROUND_REVIEW.md) | [Earlier full-package proposal](../CE-S158-RECOVERY-SCOPE-20261014-8d41/RECOVERY_SCOPE_REVIEW.md).

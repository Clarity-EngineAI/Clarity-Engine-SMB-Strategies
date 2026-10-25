# Clarity Engine | Client storage and recovery assessment

15 October 2026. Prepared for Brad Friis.

Google Drive is a reasonable starting place for checked recovery copies away from the Mac. Keep working client records in protected local storage. Use the proposed 64 GB SanDisk card as an additional encrypted copy, once its exact type, format and recovery method are checked. This arrangement can protect selected client files; it does not yet prove recovery after losing the Mac or account.

The supplied link opens the existing recovery ZIP, so this report assesses Google Drive. It does not identify a separate backup-software product.

## What was checked

| Area | Finding | What it establishes |
| --- | --- | --- |
| Named local client folder | 44 files; 774,083 bytes of file content and 991,232 bytes of allocated storage, about 1 MB. Includes databases, access-key files and four ZIPs. | Current storage need is small. Future attachments and older copies will add to it. |
| Linked Drive item | Recovery ZIP visible with 12 entries. Sharing shows Restricted and one listed owner, Brad. | This item is currently private through Drive's sharing controls. Other folders, connected apps and signed-in devices were not audited. |
| Retained local recovery copies | Three corrected ZIPs match each other and the S164 downloaded fingerprint. All four local ZIPs pass their internal error check. None has encrypted entries. | Existing local packages remain readable. This was not a fresh download or restore of the current cloud bytes. |
| Prior recovery result | S164 opened both complete practice records on this Mac and compared their saved information. | Recovery using the already-installed app was demonstrated. Replacement-Mac and account-loss recovery were not. |
| Mac protection | FileVault is on. No Time Machine destination is configured or backup running. | The Mac's disk is encrypted. No configured Time Machine backup is established. |
| Proposed card | Brad reports a new 64 GB SanDisk Extreme PRO card. No external physical storage was detected. | Actual card type, usable space, format, encryption, condition and compatibility remain unchecked. |

Every entry in the corrected ZIP has at least one identical local counterpart. Some same-named working/preparation files differ from the packaged versions. The ZIP is a selected recovery package, not a complete copy of the current folder. Those differences alone do not establish missing answers or corruption.

## Google Drive: strengths and limits

| Strength | Limit or maintenance cost |
| --- | --- |
| Holds a copy away from the laptop and is already in use. | Recovery still depends on account access, a usable package and software that can reopen it. Current quota and subscription were not checked. |
| Can restrict a file to its owner. The linked item passed that check. | A wrong sharing choice, compromised account or authorised app can still expose information. Check the actual item and account protections. |
| Encrypts uploaded files during transfer and storage. | Standard Drive encryption is different from encryption where only you hold the unlocking secret. Google's extra client-side encryption requires Workspace and administrator enablement; it was not established here. [Google encryption guidance](https://support.google.com/drive/answer/10519333?co=GENIE.Platform%3DDesktop&hl=en). |
| Offers previous file versions and a bin for deleted files. | A previous version may be removed after 30 days or 100 newer versions unless retained; bin items are permanently deleted after 30 days. Neither is an agreed client-backup retention policy. [Versions](https://support.google.com/drive/answer/2409045?hl=en), [deletion](https://support.google.com/drive/answer/2375102?hl=en). |
| Desktop sync can keep local and cloud files aligned. | Changes and deletions can spread between synced locations. Keep separately dated recovery packages rather than treating sync as an independent backup. [Sync behaviour](https://support.google.com/drive/answer/13401938?hl=en), [synced deletion](https://support.google.com/drive/answer/2375102?hl=en). |

For private client information, approve what may be copied, who may read it and how long each copy may remain. Check account recovery without relying on this Mac. Earlier records say two-step verification was enabled; it was not rechecked today. Google provides separate backup sign-in methods, but their existence for this account is unverified. [Google account recovery guidance](https://support.google.com/accounts/answer/185834?hl=en).

Using cloud storage does not transfer responsibility for client information to the provider. Check the relevant service terms and privacy statement before real-client use; this assessment does not establish NZ-only storage or legal compliance. [NZ Privacy Commissioner's cloud guidance](https://www.privacy.org.nz/resources-and-learning/knowledge-base/view/139/).

## The 64 GB card

**Capacity: ample for the folder as it exists today.** Even allowing for formatting, encryption and multiple dated copies, about 1 MB is a small fraction of 64 GB. Recheck space as actual client files, scans, photos or recordings accumulate. Do not treat today's practice-file size as a forecast for all clients.

**Recommended role: an additional disconnected recovery copy.** It is small, portable and already owned. The trade-offs are easy loss, possible device failure, manual copying and checking, and keeping its unlocking password available without the Mac. Its speed rating is less relevant here than complete copies and proven recovery.

If this is an SD or microSD card, it is a memory card rather than a portable SSD. Extreme PRO is used across products; the exact model remains unknown. SanDisk's [SD-card product range](https://www.sandisk.com/products/memory-cards/sd-cards/sandisk-extreme-pro-sd-uhs-i) is a reference, not identification of Brad's card.

Backing up only the client folder is possible with a scoped file-copy method. It does not require backing up the whole Mac. Time Machine instead starts broadly and uses exclusions; a small card should not be presented as broad Mac recovery. Apple's general recommendation is a dedicated device with twice the Mac's storage capacity. [Apple guidance](https://support.apple.com/en-nz/104984).

## Gaps to settle before setup

1. **Protect loose copies.** The client parent allows other local users to traverse it, and the loose corrected ZIP is readable by them. Seven inner folders are owner-only. FileVault does not replace local-user permissions once the Mac is unlocked. Preserve the files; separately approve any permission or location correction.
2. **Choose the contents.** The folder includes access keys and the earlier package as well as the corrected one. Do not automatically upload the whole tree. Define which keys are necessary for recovery, which must be stored separately, and which old copies must remain preserved pending a decision.
3. **Make consistent copies.** Save work and stop the tool before the agreed copying process, or use a tested database-aware backup method. Copying a live SQLite database during a transaction can produce an unusable copy. [SQLite guidance](https://www.sqlite.org/howtocorrupt.html).
4. **Protect copied files.** The current ZIP is not password-encrypted. Choose a tested encrypted package or card arrangement before putting private client material on removable storage. Keep unlocking details separately and test that they work.
5. **Include the recovery dependencies.** Client files alone do not supply the app, required software, setup instructions or every necessary access route. An inventory is not an installed replacement. Establish a separate reviewed app/rebuild route.
6. **Agree timing and keeping periods.** Copies after each session are a starting recommendation, not an accepted loss limit. Agree what recent work can be lost, how quickly it must reopen and how older backup versions will be handled.

## Recommended next decision

Review a small client-folder recovery plan: protected local working records, checked dated copies in Restricted Google Drive, and an additional encrypted card copy stored separately from the Mac. The benefit is low initial cost and two different recovery routes. The cost is copying discipline, password custody and occasional restore checks.

Keep whole-workspace and app recovery as explicit remaining gaps. Existing GitHub saves cover selected reusable project files and exclude private client records.

The next task is to review that exact scope and inspect the card before setup. No files were moved, uploaded, replaced or deleted, and no permissions, sync or backup settings were changed. [Evidence and authority](BACKGROUND_REVIEW.md).

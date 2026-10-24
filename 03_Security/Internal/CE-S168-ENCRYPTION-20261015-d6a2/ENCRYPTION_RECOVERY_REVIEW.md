# Clarity Engine | Encryption and recovery check

15 October 2026. Prepared for Brad Friis.

FileVault is on, but recovery after losing this Mac or your Google account is still untested. The card has not been established as encrypted. Keep private files off the card until the agreed protection and recovery checks pass.

| Area | Evidence and limit |
| --- | --- |
| Mac encryption | FileVault is on, checked today. This protects the startup disk; it does not encrypt a separate card or stop another signed-in account reading a file it has permission to open. |
| Unlocking the Mac | The recovery-key presence check requires administrator access and was stopped. The chosen recovery method, ability to retrieve it and successful use remain unverified. No key was displayed. |
| Whole-Mac backup | Time Machine has no destination configured and no backup running, checked today. This says nothing about other possible copies. |
| Card | Read-only metadata still reports a removable SD card, about 63.9 GB, ExFAT and about 63.8 GB free. No card encryption established. No contents were opened or card write performed in this check. |
| Archive tools | Keka in /Applications and 7zz/7z/7za on the command path were not found today. This is a bounded check, not a full software inventory. |
| Existing private copies | S166 found four unencrypted ZIPs and a loose ZIP readable by other local accounts. Those files were not opened, copied or changed today. That finding needs a separate agreed correction. |
| Google Drive | S166 recorded Restricted access with Brad as sole listed owner for the checked item. Access, bytes and account recovery were not rechecked today. Restricted sharing is not proof of password-protected archive encryption. |
| Record recovery | S164 recovered both complete practice records on this Mac and matched their included files. This is saved evidence, not a new trial. Replacement-Mac, account-loss and Windows app recovery remain untested. |

## Recommended next step

Keep the existing card format. Review the [five-step Keka and harmless card trial](../CE-S167-CARD-20261015-e4b7/CARD_REVIEW.md#first-step-to-agree). It installs Keka from its official site, checks the download and app signature, then uses only made-up text and a disposable password. It tests hidden filenames, failure with missing or wrong passwords, copied bytes and separately recovered text. Preserve the original and trial files. Re-identify the card before any later write. Stop for unexpected warnings or wider access requests.

Use 7z with a password and Encrypt filenames. [Keka documents AES-256 and filename encryption](https://github.com/aonez/Keka/wiki/Compressing-with-Keka#password-protected-and-encrypted-files); [7-Zip documents AES-256 in 7z](https://www.7-zip.org/7z.html). The benefit is one format for Mac and Windows without erasing this card. The cost is keeping compatible apps updated, protecting the password and checking recovered copies. Actual Windows opening needs its own test and authority. Opening an archive does not prove the discovery app works on Windows.

Only the archive contents are protected. Use a neutral outer filename. Keep private extracted copies in protected storage. The disposable trial password must never become the private-copy password.

## Check password recovery privately

Before relying on encryption, check that you can obtain the unlocking information without this Mac or card. Keep it separately and securely. [Apple explains FileVault recovery choices and safe key storage](https://support.apple.com/en-nz/guide/mac-help/mh11785/mac).

Record only the result: method known, safely held elsewhere, and accessible without the device, each Yes, No or I don't know yet. Do not put passwords, recovery keys, account codes or their exact storage locations in chat, this library or GitHub. Do not reset passwords or sign out to test recovery during this review.

Before any private copy, separately agree the exact files, necessary access keys, protected extraction location, acceptable lost work, time to recover and treatment of backup versions. Preserve the existing 30-calendar-day handling decision after both completion and sign-off. No automatic deletion is approved.

## Decision needed

Approve, correct or defer the existing Keka installation and made-up-text Mac/card trial. This check authorises no installation, card write, private transfer, permission change, formatting, deletion or new restore. Windows installation, private copying, the loose-copy correction and independent app/account recovery remain separate decisions.

[Evidence, authority and limits](BACKGROUND_REVIEW.md).

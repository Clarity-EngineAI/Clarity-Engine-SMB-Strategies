# Clarity Engine | Private-copy contents and access

Prepared for Brad Friis, 15 October 2026.

The contents check passed for the two records used in the earlier recovery check. Transfer is held while the local protection correction, selected package and destination are agreed. Other client records were not inspected.

## What was checked

| Check | Result |
| --- | --- |
| Local files | 44 files, about 0.77 MB, including six database files and four ZIPs. The six databases are three copies of two records. |
| Saved records | All six databases pass integrity checks. Each has 13 tables. Working, prepared and restored copies contain the same saved data in every table. Their whole-file fingerprints can differ despite equal table contents. |
| Existing packages | All four ZIPs pass file checks. Three corrected ZIPs match the retained recovery fingerprint. The corrected package has 12 files, including both databases and the private assignment access register. |
| Necessary access keys | Both original assignment keys match their intended records. The app creates fresh managed-opening keys at startup. The four old managed-key sidecars are unnecessary for this recovery package. |
| Protected folders | The seven inner folders allow only your Mac account. The parent folder still allows other ordinary local accounts to enter. Its loose corrected ZIP is readable by those accounts. No actual disclosure was established. |
| Google Drive | The existing corrected ZIP and its Copy Preparation folder both show Restricted access with only you listed as owner. Its visible contents list has 12 entries. Current cloud bytes were not downloaded or compared. |
| Card | Not detected in the current disk listing. Earlier Mac and Windows checks remain valid evidence for the harmless archive, but today's destination and free space cannot be confirmed. |

No private file was changed, copied to a destination or extracted. No permission, account or app setting changed. Existing custody reports and completed recovery tests were preserved.

## Local protection correction to review first

Restrict the existing private parent folder to your Mac account, and restrict the loose corrected ZIP to your account too. Keep every original file in place. This closes the ordinary-local-account access gap and protects the parent folder's visible file information.

The helper should check the exact paths, owner and access rules again, change only these two items, then confirm your access and unchanged file contents. No changes to inner files, ownership or cloud sharing are proposed. Computer administrators and a compromised signed-in account remain outside this ordinary-account protection.

## Proposed first package

Use the two checked Working databases and the existing business summary, meeting notes and participant/permission notes. Add a new minimal assignment access list, contents list and opening instructions. That makes eight files inside one encrypted package.

The access list needs the two original assignment keys. Leave out old managed-opening links and managed-key files: the app makes new managed keys when it opens. Leave out duplicate expected-answer snapshots, old inventories, old ZIPs, app files and unrelated records. Preserve those originals locally.

This smaller package keeps the complete database contents and separate meeting records, while reducing duplicate answers and obsolete access links. Its trade-off is that the new contents list and opening instructions need checking before transfer. The exact proposed file routes and fingerprints are retained privately for the helper; they are not in GitHub.

After approval, save and close the selected records, confirm no process holds them open, and build a new dated 7z package with a fresh password and encrypted inner filenames. Keep preparation and extraction inside new account-only folders. The password stays outside the package and card; you enter and store it privately in Bitwarden. Its actual creation and retrieval have not been checked. Keka documents [7z encryption and filename protection](https://github.com/aonez/Keka/wiki/Compressing-with-Keka).

Copy only the encrypted package to the checked card directory and existing Restricted Drive folder after the exact transfer is authorised. Recheck the resulting item access and compare the transferred bytes. A file can inherit access from its folder, so both checks matter. [Google's access guidance](https://support.google.com/drive/answer/7166529?hl=en).

## Decision and remaining checks

The next decision is the two-item local protection correction. Package creation and transfer stay held until you accept the eight-file scope, the card is reconnected and identified, the exact destinations are recorded, and the separate archive password is ready. Approving the protection correction alone does not authorise copying or uploading.

Your agreed maximum loss of one working session, latest two checked copies and one-day replacement-Mac target stay unchanged. Keep older files until disposal is separately agreed. App rebuild, account/device-loss recovery and real-client release remain unproven or held under their existing gates.

**Do this -> Check this -> Expected result:** Review the protection correction -> confirm only the named folder and ZIP would change -> decide that correction before preparing any transfer.

[Background, authority and evidence](BACKGROUND.md). [Back to main menu](../../../USER_GUIDE.md).

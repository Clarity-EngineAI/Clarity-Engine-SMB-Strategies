# Clarity Engine | Private-package contents and next decision

Prepared for Brad Friis, 15 October 2026.

**Recommendation: use the eight-file scope below.** It preserves both complete records and their separate notes, with only the access information needed to recover them. The trade-off is that three new supporting files need checking before the package can be relied on.

## Eight files inside one protected package

| Files | What they preserve |
| --- | --- |
| 1–2. Two complete saved records | Answers, agreements, history, assignments and returns from the two records checked previously. |
| 3. Existing business summary | The separate business background. |
| 4. Existing meeting notes | Decisions and notes kept outside the saved records. |
| 5. Existing participant and permission notes | Who took part and the recorded handling choices. |
| 6. New minimal assignment access list | Record label, assignment reference and original assignment key, so the correct record and access information stay together. |
| 7. New contents list | Names, sizes and file fingerprints for the other seven files. A fingerprint is a value used to check whether a file has changed. |
| 8. New opening instructions | Protected extraction, the required app and how the helper reconstructs the correct local opening address. |

The first five files already exist. Their fingerprints still match the earlier contents check. The last three files will be written only after preparation is authorised. Exact source locations are held in the existing protected local record.

Leave out old ZIPs, duplicate answer snapshots, obsolete opening links and old managed-opening key files. The app makes fresh managed-opening keys when it starts. Preserve all originals locally. The archive password, Bitwarden master password, recovery code and Google/Apple recovery details stay outside the package and card.

## Proposed local preparation

Authorise this as a separate bounded step: prepare these eight files and one new dated 7z package inside new account-only preparation and extraction folders. Keep the working records unchanged. Brad enters a fresh archive password privately and stores it in Bitwarden. Confirm it can be retrieved on the trusted second device before relying on the package. Never reuse the harmless-trial password or send a password in chat.

Before copying, save and close the selected records. The helper checks that no process holds them open, no pending database journal is being omitted, and source fingerprints are stable. If those checks fail, stop; do not repair, restart the app or silently change the copying method.

Use a neutral outer filename and encrypted inner filenames. Keka supports this for 7z archives. [Keka guidance](https://github.com/aonez/Keka/wiki/Compressing-with-Keka).

Check all eight actual files for correct contents and unnecessary access information. Check that blank and wrong passwords hide the inner names, the correct password passes the archive test, and extraction into the new protected folder reproduces all eight files exactly. Confirm the new folders and extracted files allow only Brad's Mac account. This checks the package, not app recovery on a replacement Mac.

Keka's earlier file access covers the harmless trial folders only. Any new access grant must be limited to the exact preparation and extraction folders under the agreed authority. No blanket folder access or settings change is implied.

## Transfers wait for a separate decision

After successful local checks, identify the card again and confirm its exact destination and free space. Recheck the existing Drive folder and new item for Restricted access with Brad as sole reader/owner. Restricted alone does not establish sole access; named and inherited access matter. [Google guidance](https://support.google.com/drive/answer/7166529?hl=en).

Obtain explicit transfer authority for those exact destinations, then copy only the encrypted package. Compare the card copy and a downloaded Drive copy with the local package. Keep the password off both destinations. Preserve older copies; no deletion, automatic copying or release for client use is included.

## Decision

Brad can accept or amend the eight-file scope, and separately authorise the local preparation described above. Accepting the file list alone does not authorise creation or transfer. If a password or required folder access is not ready, pause preparation at that gate.

**Do this -> Check this -> Expected result:** Review the eight files and local preparation -> decide the exact scope -> the helper has a clear boundary before touching private copies.

The basic Bitwarden custody check and two local permission corrections are complete. A new archive password has not been created or retrieved, current destinations have not been rechecked, and no package has been built. The one-session loss limit, latest two checked copies, one-day replacement-Mac goal and existing handling period remain unchanged. Full app/account/device-loss recovery is still unproven.

[Background, authority and checks](BACKGROUND.md). [Back to main menu](../../../USER_GUIDE.md).

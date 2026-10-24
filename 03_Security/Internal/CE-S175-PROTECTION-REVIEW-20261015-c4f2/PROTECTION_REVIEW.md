# Clarity Engine | Private-folder protection

Prepared for Brad Friis, 15 October 2026.

I recommend the two-item correction. Both items still belong to your Mac account, and the ZIP matches the earlier checked file. Your account would keep its existing access.

| Existing item | Current access | Proposed access |
| --- | --- | --- |
| Private parent folder | Other ordinary Mac accounts can list and enter it: 0755. | Your account alone can list, enter and change it: 0700. |
| Loose corrected recovery ZIP inside that folder | Other ordinary Mac accounts can read it: 0644. | Your account alone can read and change it: 0600. |

These numbers are Mac permission settings. The folder change protects the contents through this folder. The ZIP change also restricts that existing file itself. Neither adds encryption.

## What the helper would do after agreement

1. Recheck the two exact items, their owner and access rules. Stop if anything differs from this review.
2. Record current file fingerprints and permissions so the result can be compared.
3. Restrict the loose ZIP, then the parent folder. Change only those two permission settings.
4. Confirm your account can still use both items, the two settings are correct and original file contents, ownership and other access rules are unchanged.

Files stay in place. Inner file permissions, ownership, cloud sharing and app settings are outside this correction. There is no copying, uploading or deletion in this decision.

## Benefit and limit

This closes the checked access gap for ordinary other Mac accounts. Software running as your account can still use the files, subject to any separate app restrictions. Administrators can obtain wider access. These limits follow [Apple's permission model](https://developer.apple.com/library/archive/documentation/MacOSX/Conceptual/BPFileSystem/Articles/BSDInfluences.html); current [Apple permission guidance](https://support.apple.com/en-au/guide/mac-help/mchlp1203/mac) also distinguishes changing one item from applying changes to everything inside it.

The ZIP stays unencrypted. Copies already elsewhere are unaffected. No actual disclosure was established. A separate encrypted package and transfer still need their own agreement and checks.

**Do this -> Check this -> Expected result:** Review these two changes -> confirm you want other ordinary Mac accounts blocked -> decide whether the helper may apply this correction.

[Background and checks](BACKGROUND.md). [Back to main menu](../../../USER_GUIDE.md).

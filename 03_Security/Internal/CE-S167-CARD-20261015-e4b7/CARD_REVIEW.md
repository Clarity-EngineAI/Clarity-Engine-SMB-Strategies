# Clarity Engine | Card check and next step

15 October 2026. Prepared for Brad Friis.

The connected SD card has enough space for the selected client files. Keep its current format. For your Mac and Windows requirement, use a password-protected `.7z` file, subject to a small trial before private copying.

## What the Mac found

| Check | Result |
| --- | --- |
| Card | SDXC, about 63.9 GB, through the built-in SD reader. The reported product code is consistent with a 64 GB card; it does not certify the exact retail model or authenticity. |
| Format and space | ExFAT, about 63.8 GB free, mounted and reported writable. No write test performed. |
| Visible contents | Two macOS housekeeping folders; no ordinary files found in a two-level listing. One protected housekeeping folder could not be inspected. |
| Protection | No card-level encryption established. Do not place unprotected private files on it. |
| Condition | Not proven. No capacity, endurance, filesystem repair or write/read test performed. |

The built-in reader is labelled internal by macOS. The previous external-only check therefore did not establish whether an SD card was present. The partition label says Windows_NTFS, but both filesystem reports identify ExFAT. Neither label proves Windows opening has been tested.

## Recommended method

Use [Keka on the Mac](https://www.keka.io/en/) and [7-Zip on Windows](https://www.7-zip.org/download.html). Use **7z**, password protection and **Encrypt filenames**. Keka documents AES-256 protection for 7z and filename encryption. [Keka instructions](https://github.com/aonez/Keka/wiki/Compressing-with-Keka). 7-Zip also supports [AES-256 in 7z](https://www.7-zip.org/7z.html).

The benefit is a file format both tools can open without erasing this card. The cost is installing and maintaining a compatible app on each computer, remembering the password and checking copies. Keka offers a direct website download; the App Store option supports its development. No purchase is proposed. Keka and common 7-Zip commands were not found in the Mac locations checked. No Windows computer or installed software was inspected.

Apple documents password-protected [disk images](https://support.apple.com/en-nz/guide/disk-utility/dskutl11888/mac), but they are a poor fit for the requested everyday Windows opening. Apple's [whole-device encryption procedure](https://support.apple.com/en-nz/guide/disk-utility/dskutl35612/mac) requires erasing first. Neither route is recommended here.

Only files inside the encrypted archive would be protected. The outer filename remains visible, so use a neutral name. Opened or extracted copies need protected storage too. Keep the unlocking password separately from the card and somewhere available without this Mac. Never put it in chat or project records.

## First step to agree

Approve installing Keka from its official website on this Mac and a card trial containing only made-up text:

1. Check the download and macOS app signature. Stop if a warning or wider permission is needed.
2. Create a uniquely named local trial folder and a 7z archive with a disposable test password and hidden filenames. Keep the original text.
3. Copy only the encrypted archive into a new, uniquely named test folder on the identified card. Compare the copied bytes.
4. Check that a missing or wrong password cannot reveal the contents or filenames. Reopen and extract from the card into a separate local trial folder; compare the recovered text.
5. Preserve the test files and record the result. Arrange a later opening of the same harmless archive on an actual Windows computer using 7-Zip before calling cross-platform opening proven.

This first step does not copy any client records, change the card format, change default apps, install Finder helpers, widen access, upload to Drive or delete anything. It does not approve Windows installation or private backup setup.

After the trial, agree the exact current client payload and access-key treatment before private copying. The existing corrected twelve-entry recovery ZIP is a possible first preserved package, not complete current-folder coverage. Keep the existing 30-calendar-day handling rule after both completion and sign-off; agree how that applies to backup versions. Maximum lost work, recovery time, loose-copy protection and independent account/app recovery remain unresolved. Opening an archive on Windows does not prove the discovery app can run there.

[Evidence, authority and limits](BACKGROUND_REVIEW.md).

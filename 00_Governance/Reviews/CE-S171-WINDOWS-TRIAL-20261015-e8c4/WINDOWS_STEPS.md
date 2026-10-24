# Clarity Engine | Check the card copy on Windows

Use only **trial-copy.7z**, the password-protected copy containing made-up text. Keep the private recovery ZIP closed. Enter the disposable password only into 7-Zip on your Windows computer. Keep it out of chat and off the card.

## Find the same copy

1. Safely eject the card from the Mac, then insert it into Windows. Open **7-Zip File Manager** and locate trial-copy.7z without opening it. Ignore the Mac metadata file beginning with `._`.
2. Check the size is **369 bytes**. Stop if Windows asks to format or repair the card, the file is missing or the size differs.
3. Select trial-copy.7z once. Choose **File > CRC > SHA-256**. This makes a fingerprint, a code that identifies the file’s exact bytes. Compare the complete value below. Uppercase and lowercase letters mean the same thing.

```text
05ba526ea99573b84c63242b23545599abcc012010580ed3d172337b989ef084
```

**Expected result:** The size and complete fingerprint match. If they differ, keep the files and ask for help before opening.

## Check the password

1. Open trial-copy.7z. When asked for a password, leave it blank and try OK. If OK is unavailable, cancel and report that the blank-password attempt could not be submitted. Record cancellation separately from a rejected blank password.
2. Open it again and enter a deliberately wrong disposable password. Do not use another real password. The inner filename and text must stay hidden. Keep the error wording, excluding passwords and private paths.
3. Close and reopen 7-Zip File Manager between these attempts and before entering the correct password, so an earlier correct password cannot affect a later check.
4. Enter the correct trial password privately. The expected text filename should appear. Go back to the folder containing trial-copy.7z, select it, click **Test** and enter the password privately if asked.

**Expected result:** The wrong password is rejected without showing the inner filename or text, and Test finishes without errors with the correct password. Report the actual message. If a check fails, stop and keep the originals.

## Recover into a separate folder

1. Before clicking Extract, tell the helper which new empty local folder you will use. A suggested neutral name is **Clarity Engine Windows Trial 171**. Use a folder on the Windows computer, outside the card and any existing recovery or client folder. If it already exists or contains files, choose another new name. Do not replace anything.
2. Select trial-copy.7z, click **Extract**, check the destination is that exact empty folder, then enter the trial password privately if asked. Keep the card archive unchanged.
3. In 7-Zip, select the recovered text file and choose **File > CRC > SHA-256**. Compare the complete fingerprint below before opening or editing the text.

```text
d1c18558c55e2fb84ed69746bea5526d6eaa90e0823f617e0611889c64fbb66c
```

4. Open the recovered text to check it contains the expected made-up wording. Do not save edits. Close the text and 7-Zip, then safely eject the card. Preserve all trial files.

**Expected result:** The recovered file matches the original bytes and contains the expected text. Reading the text alone does not prove an exact match.

## Report the result

Report each check as passed, failed or not tried: archive size/fingerprint; blank and wrong passwords; correct-password opening; Test; recovered-file fingerprint/text; safe removal. Include Windows version and 7-Zip version, with no account names, passwords or private paths. If a message differs, report its words without guessing the cause.

This checks the harmless archive only. Seeing the password on the Mac does not prove you could retrieve it after losing the Mac. Private backup and opening the discovery app on Windows remain separate work.

[Background and authority](AUTHORITY.md). [Back to the practical guide](../../../11_Training_and_Adoption/User_Guide/service-and-onboarding.md#use-the-card-on-mac-and-windows).

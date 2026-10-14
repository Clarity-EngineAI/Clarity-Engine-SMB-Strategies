# Clarity Engine | Check the card copy on Windows

Prepared for Brad Friis, 15 October 2026.

You have reported a Windows computer, card reader and installed **7-Zip 26.04**. You will operate the computer. You clarified that the paid trial was WinZip and intend to remove that app yourself. No WinZip removal is needed for this check, and none has been performed by the helper. This check uses the same made-up text that passed on the Mac. The Windows result is not yet known.

## First, identify the app and the copy

Use **7-Zip File Manager**. The [official 7-Zip](https://7-zip.org/) is free, including for business use, and supports this password-protected 7z copy. It has no paid trial. The reported installed version matches the official site's current version; its installation source and Windows interface have not been independently inspected.

The intended file is **trial-copy.7z**. Leave the private recovery ZIP closed. Before moving the card, confirm privately that you can retrieve the disposable trial password from the Mac. Keep the password out of chat and off the card. If you cannot find it, stop and ask for help.

## Five-step check to agree

1. **Identify the same copy.** Safely eject the card from the Mac, then insert it into Windows. In 7-Zip, locate only the agreed trial folder and trial-copy.7z. Check the file is 369 bytes and compare its SHA-256 fingerprint, a code that identifies its exact bytes, with the saved Mac result. A helper can guide this check. Stop if it differs or Windows offers to format or repair the card.
2. **Check a missing or wrong password.** Before entering the correct password, try opening the archive without one and with an intentionally wrong one. The text and its inner filename must stay hidden. Stop if either is visible. Keep originals and any error message.
3. **Check the correct password.** Enter the disposable password privately. The expected text filename should appear. Use 7-Zip's Test action to check that the archive can be read without errors. Report the result without sharing the password.
4. **Recover into a new folder.** Agree a new, empty local trial folder with the helper first. Extract there, keeping the card archive and all earlier files. Compare the recovered text's SHA-256 fingerprint with the saved original-text fingerprint. Open the recovered text and confirm it is the expected made-up text. A visual reading alone does not prove an exact byte match.
5. **Record and finish.** Record the Windows/7-Zip versions, archive identity, password results, integrity result and recovered-text comparison. Mark each result as observed directly or reported by Brad. Close the text and 7-Zip, then safely eject the card. Preserve all trial files.

**Expected result:** The same archive hides its contents before the correct password and recovers exactly matching text on Windows.

This proves only that harmless archive check. Private backup, password recovery after losing the Mac, full card health and opening the discovery app on Windows remain untested. Installing, updating or changing access needs a separate decision if the existing setup cannot complete the check.

[Background and approval record](BACKGROUND.md). [Saved Mac/card result](../CE-S169-PROMPTTITLE-20261015-c7e1/RESULT.md). [Back to the practical guide](../../../11_Training_and_Adoption/User_Guide/service-and-onboarding.md#use-the-card-on-mac-and-windows).

# Clarity Engine | Work from two computers

This helps Brad choose and check access from two computers. The corrected run saved changes from both roles, and both changes appeared on the first Mac. Brad reported that Chrome on the second Mac trusted the connection. The run and temporary trust are closed on both Macs. The updated form shows save feedback below the answer being changed. Existing open tabs may still show the older interface. Brad’s private-window screenshot was traced to a different practice meeting from the two-Mac test. Check the same response reference on both computers.

## What works today

1. For an in-person session, use the form on Brad's computer and take turns entering answers.
2. For a call, share only the form window. The other person can discuss answers while Brad enters them. Check permission and keep other records and access links off screen.
3. To practise separate editing roles, follow [Work on a response together](shared-response.md) on one computer.

**Check and expected result:** The form stays on the computer running it. A second person can discuss it through screen sharing, but cannot edit through the current local link on their own computer. Sending that link to them will not make it work.

**If it does not work:** Use the single-computer guided route. Ask the meeting host or IT helper about screen sharing. Recording, transcription and AI meeting notes require separate agreement.

[Back to main menu](../../USER_GUIDE.md)

## Choose an access route

1. Choose **same trusted network** or **different locations**. A shared office network may allow the first route; guest Wi-Fi may block it.
2. Name the two computers, participants, person running the service and duration. Use made-up information for the first rehearsal.
3. Ask the authorised IT helper to propose one secure address and how each person signs in. **HTTPS** means the browser connection is encrypted. Both browsers must trust that connection.
4. For different locations, compare a private access service with hosting. **Cloudflare** is one possible service for controlling access. It has not been selected or configured here. Agree who runs it, information handling, cost and recovery before choosing it.
5. Agree who may connect, how links are delivered and withdrawn, who may change network settings, and how to return to the current local setup. Give the helper permission for the exact work before setup begins.
6. After authorised setup, have the helper check correct sign-ins and records, edits both ways, saved answers, loss of connection and removal of access. Ask for a short result before relying on it.

**Check and expected result:** At this stage, you have a clear access choice and setup brief. Working two-computer access requires implementation and a successful physical-device check. Remote access and real-client use each still need their own clearance.

**If it does not work:** Keep the local route. Do not turn off access checks, expose the form publicly or switch to an unencrypted address to make it connect. Ask the authorised helper to investigate.

**Help and checks:** Start with the network owner or authorised IT helper; form help is support@clarityengine.co.nz. Two browser sessions on one computer pass the local checks. The earlier secure connection failed Chrome’s certificate check and was stopped. The revised method passed Chrome on both Macs. The corrected run saved both role edits. Temporary trust removal was checked on the first Mac and reported by Brad on the second. Cloudflare and remote hosting have not passed setup checks. A connection back to Brad's computer would still depend on it staying on and connected.

[Back to main menu](../../USER_GUIDE.md)

## Plan your MacBook rehearsal

Brad has chosen two MacBooks on the home/office Wi-Fi, Chrome on both and made-up information. Brad will operate both. The current MacBook holds the practice record; the second uses the client view.

1. Review the [agreed access plan](../../02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/revisions/CE-S150-ACCESS-20261014-9e4b/ACCESS_DECISION_REVIEW.md).
2. Brad authorised the revised temporary certificate setting and a fresh run. The corrected run saved changes from both roles. It is stopped. Trust cleanup is complete. The local save-feedback correction has been made and checked. Brad’s private-window screenshot showed a different practice session. Use one matching shared response per role in any later authorised run.
3. During setup, have the helper check the exact address and temporary certificate trust. Save an actual edit on the first Mac before handing over the second-Mac setup folder. Then check both roles. The rehearsal stops automatically after at most 60 minutes.
4. At the end, withdraw client access, stop the practice service and remove its temporary certificate trust from both Macs. Check the existing form still works.

**Check and expected result:** Two computers use one practice response over an encrypted connection. Compare the same question on both. If you change the business name, check the name field on the other Mac; a different answer should stay the same. In the updated form, look for **Answers saved** below the answer you changed. Check the same question in the same shared response on the other Mac. The separate managed record will not change automatically. If the expected answer does not appear, report that result; do not count it as passed. Brad's two-role check does not verify a real client's identity or permission. Physical-device and certificate checks must pass before relying on the connection.

**If it does not work:** Stop and use the current single-computer route. Ask the helper to review the failed check before changing the agreed method.

[Back to main menu](../../USER_GUIDE.md)

## Check the temporary connection

This checks that Chrome trusts the encrypted connection on the second Mac. Brad must first confirm a fresh run is active and its stopping time.

1. Use the new setup folder Brad sends after checking Chrome on the first Mac. Keep its four files together. An AirDrop transfer normally appears in **Downloads**. Use the current folder, as earlier folders refer to stopped runs.
2. Open **Trust this certificate.command** on the second Mac. Compare the displayed fingerprint, the certificate’s identifying number, with Brad’s separate message. Type **MATCH** only if every character is identical. Enter your own Mac password yourself if asked.
3. Open the health address supplied for this run in **Chrome**. Click the controls beside the address. Look for **Connection is secure** and **Certificate is valid**. Tell Brad the result before using a form link.
4. If both checks pass, replace the health address in Chrome’s address bar with the private client link Brad supplies for that Mac. The health page does not turn into the form by itself. Keep it out of the setup folder and help messages. A role link gives permission to use a response; it does not verify who is using it.
5. When finished, tell Brad to stop the run. Open **Remove certificate trust.command** on the second Mac. Read the message in the **Terminal window** it opens and report whether it says **Temporary SSL trust removed and checked**. The icon beside a previously loaded Chrome page is not the removal check. Brad checks the first Mac and withdraws the practice access.

**Check and expected result:** The health page loads without a warning, and Chrome reports both checks above. A successful first-Mac check does not prove the second Mac is ready. The run stops automatically within 60 minutes.

**If it does not work:** Stop and tell Brad the exact message. Do not click through a browser warning or change broad certificate settings. If the run has ended, ask for a fresh run. The setup folder may use existing iCloud synchronisation; it contains only the public certificate and instructions, with no private key, business answers or sign-in links.

[Back to main menu](../../USER_GUIDE.md)

## If macOS blocks a helper

Apple has not checked this helper through its process called notarisation. macOS may say it could not verify that the file is free of malware. Only use the helper received directly from Brad for the current run.

1. Check the blocked filename is **Trust this certificate.command** or **Remove certificate trust.command** in the current setup folder.
2. Dismiss the warning with **Done**. Open **System Settings > Privacy & Security** on that Mac.
3. Scroll down to the message naming that exact file. Choose **Open Anyway**, then **Open**. Enter your own Mac password if asked. This adds an exception for that file, which remains separate from the temporary certificate trust. Leave the general app-security settings unchanged.
4. For the trust helper, compare the certificate fingerprint with Brad’s separate message before typing **MATCH**. Then complete the Chrome connection check.

**Check and expected result:** The named helper opens. Opening it does not prove Chrome trusts the connection; complete the separate Chrome check.

**If it does not work:** If **Open Anyway** is missing, tell Brad the exact message. Leave Chrome’s other permissions, including local network access and third-party sign-in, on their existing settings unless a separate checked need is agreed. If macOS says the file **will damage your computer**, **contains malware** or **is damaged**, stop and ask for help. Do not disable Gatekeeper, the Mac’s app-security check, or remove security protections across a folder.

[Back to main menu](../../USER_GUIDE.md)

## Check the stopped certificate setup

This section applies to the earlier stopped run. Its first-Mac trust was removed, and its Desktop trust helper stays disabled. Use a new folder only when Brad starts another checked run.

1. On this Mac's Desktop, find **Clarity Engine Second Mac Setup-20261014-2d7a**. This is the earlier folder.
2. Leave **Trust this certificate.command** alone. It is disabled because the connection check failed.
3. If you already ran an earlier copy on the second Mac, open **Remove certificate trust.command** there. Tell the helper whether it reports that trust was removed. If you never ran it, there is nothing to remove on that Mac.
4. Use the new setup folder only after Brad confirms its fresh connection check and stopping time.

**Check and expected result:** No rehearsal service is running. No certificate warning has been bypassed. The helper has checked removal on the first Mac; the second Mac needs your report only if trust was applied there.

**If you need help:** Leave the files in place and ask the helper to walk through the next step with you. Do not change broad certificate settings. The folder contains the public certificate and instructions only; the private key and sign-in links stay with the helper.

[Back to main menu](../../USER_GUIDE.md)

## Background and technical details

- [Apple: open a specific blocked app or helper](https://support.apple.com/en-nz/102445), checked 14 October 2026

- [Revised trust approval and current Chrome check](../../02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/revisions/CE-S152-TRUST-20261014-41b9/REVIEW.md)

- [Earlier failed connection and its review](../../02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/revisions/CE-S151-IMPLEMENT-20261014-2d7a/BACKGROUND_REVIEW.md)
- [Earlier certificate trust proposal, now accepted within S152’s scope](../../02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/revisions/CE-S151-IMPLEMENT-20261014-2d7a/ACCESS_ADJUSTMENT_REVIEW.md)
- [Two-computer access, identity and bounded rehearsal proposal](../../02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/revisions/CE-S148-LABELS-20261014-6c2d/ACCESS_REVIEW.md)
- [Real-client handling and recovery requirements](../../02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/revisions/CE-S146-READINESS-20261014-c4a8/READINESS_REVIEW.md)

[Back to main menu](../../USER_GUIDE.md)

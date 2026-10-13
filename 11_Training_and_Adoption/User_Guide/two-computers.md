# Clarity Engine | Work from two computers

This helps Brad choose and check access from two computers. The connection check stopped because Chrome did not trust the certificate. Use the existing single-computer route until the connection method is reviewed.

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

**Help and checks:** Start with the network owner or authorised IT helper; form help is support@clarityengine.co.nz. Two browser sessions on one computer pass the local checks. The attempted secure connection failed Chrome’s certificate check and was stopped. Two physical devices, Cloudflare and remote hosting have not passed setup checks. A connection back to Brad's computer would still depend on it staying on and connected.

[Back to main menu](../../USER_GUIDE.md)

## Plan your MacBook rehearsal

Brad has chosen two MacBooks on the home/office Wi-Fi, Chrome on both and made-up information. Brad will operate both. The current MacBook holds the practice record; the second uses the client view.

1. Review the [agreed access plan](../../02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/revisions/CE-S150-ACCESS-20261014-9e4b/ACCESS_DECISION_REVIEW.md).
2. The setup work was authorised. It is now stopped because Chrome rejected the certificate. Review the changed connection method before another run.
3. During setup, have the helper check the exact address, temporary certificate trust and both roles. The rehearsal stops automatically after at most 60 minutes.
4. At the end, withdraw client access, stop the practice service and remove its temporary certificate trust from both Macs. Check the existing form still works.

**Check and expected result:** Two computers use one practice response over an encrypted connection. Brad's two-role check does not verify a real client's identity or permission. Physical-device and certificate checks must pass before relying on the connection.

**If it does not work:** Stop and use the current single-computer route. Ask the helper to review the failed check before changing the agreed method.

[Back to main menu](../../USER_GUIDE.md)

## Check the stopped certificate setup

The temporary service is stopped. This Mac's temporary certificate trust has been removed. Nothing needs installing while the second Mac updates.

1. On this Mac's Desktop, find **Clarity Engine Second Mac Setup-20261014-2d7a**. The folder is open in Finder.
2. Leave **Trust this certificate.command** alone. It is disabled because the connection check failed.
3. If you already ran an earlier copy on the second Mac, open **Remove certificate trust.command** there. Tell the helper whether it reports that trust was removed. If you never ran it, there is nothing to remove on that Mac.
4. After lunch, review the helper's proposed connection change before starting a fresh rehearsal.

**Check and expected result:** No rehearsal service is running. No certificate warning has been bypassed. The helper has checked removal on the first Mac; the second Mac needs your report only if trust was applied there.

**If you need help:** Leave the files in place and ask the helper to walk through the next step with you. Do not change broad certificate settings. The folder contains the public certificate and instructions only; the private key and sign-in links stay with the helper.

[Back to main menu](../../USER_GUIDE.md)

## Background and technical details

- [Current connection result and next review](../../02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/revisions/CE-S151-IMPLEMENT-20261014-2d7a/BACKGROUND_REVIEW.md)
- [Exact proposed certificate trust change](../../02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/revisions/CE-S151-IMPLEMENT-20261014-2d7a/ACCESS_ADJUSTMENT_REVIEW.md)
- [Two-computer access, identity and bounded rehearsal proposal](../../02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/revisions/CE-S148-LABELS-20261014-6c2d/ACCESS_REVIEW.md)
- [Real-client handling and recovery requirements](../../02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/revisions/CE-S146-READINESS-20261014-c4a8/READINESS_REVIEW.md)

[Back to main menu](../../USER_GUIDE.md)

# Clarity Engine two MacBook access plan

For Brad Friis. 14 October 2026.

Use your two MacBooks on your home/office Wi-Fi for a supervised rehearsal with made-up information. You will use Chrome on both and operate both yourself. No Microsoft 365 or Google Workspace account is needed for this rehearsal.

## Recommended setup

| Choice | Plan |
| --- | --- |
| Where the form runs | The MacBook you are using now holds one separate practice database. The second MacBook opens the client view. |
| Connection | One HTTPS address on the home/office network. HTTPS encrypts the connection. Only the two agreed local computer addresses may connect. |
| Browser trust | Create one temporary certificate for that exact address. A certificate lets Chrome check which service it has reached. Trust only that certificate for secure web connections in the participating Mac user accounts. Remove its trust after the rehearsal. |
| Sign-in | A fresh private Brad link on the first MacBook and a fresh private client link on the second. You play both roles. These links grant access; they do not verify a client's identity. |
| Permissions | Brad keeps his existing role within the separate practice database. The client link opens only its assigned response. Only the client role can make its consent choices. |
| Duration and owner | Brad owns the rehearsal. Proposed maximum: 60 minutes from service start, then automatic shutdown. The certificate lasts at most one day; its expiry is not the shutdown control. |
| Ending access | Withdraw the client assignment, stop the practice service, remove the temporary certificate trust on both Macs and check that the links no longer open it. Keep existing records and services intact. |

The benefit is a small two-computer check without introducing a cloud service or a new account system. The trade-off is a temporary trust setting on each Mac and dependence on the first MacBook staying awake and connected. Computer addresses can change; a change means stopping and checking the setup again.

## Before setup begins

Confirm that you may change the participating Mac accounts and use this network for the rehearsal. The setup helper must record the two local computer addresses, free port, exact HTTPS address, certificate fingerprint and start/end time before opening access. A fingerprint is a short identifier used to check that both Macs have the same certificate. Keep access links, keys and computer details out of GitHub and help messages.

The proposed work includes a separate rehearsal launcher, encrypted connections, two-address connection checks, exact website-address checks, secure sign-in cookies and the 60-minute shutdown. It excludes cloud services, new account providers, router changes, public access, real-client information and changes to the existing running form. If a firewall change or software installation proves necessary, stop and describe the exact change first.

The temporary certificate method still needs a successful Chrome check on both Macs. If Chrome does not trust the exact certificate with these narrow settings, stop. Do not bypass its warning or add a broad certificate authority as a workaround.

## What must pass

Check the correct role and response on each Mac, edits in both directions, simultaneous edits, saving and history, client-only consent, exports, disconnection and reopening. Also check denied access, withdrawal, session expiry, automatic shutdown and return to the existing local-only form. A copied client link can still be used by its holder on an allowed computer during this supervised rehearsal; do not treat it as verified identity.

This plan does not release real-client use. Independent access needs a named person tied to the permitted response, stronger Brad sign-in, and the existing handling and recovery checks.

[Decision record, technical boundaries and sources](BACKGROUND_REVIEW.md).

# Clarity Engine assisted collaborative editing

CE-COLLAB-147 v1.1, Review. 14 October 2026. Brad Friis is the approval authority. Local implementation and invented-record testing authorised by D-COLLAB-147-e5a1 in DECISION.md. This implementation does not approve real-client use.

History and conflict recovery now show readable question/entry labels and answer values. The original client wording is preserved. This final copy correction follows the tested v1.0 implementation; save evidence is in copy-polish/SAVE_RECEIPT.md after verification.

## What changed

An existing assigned response can be explicitly enabled for shared editing from **Assigned sections > Open shared response** in the managed form. The client uses their existing assigned link. Both editors see that response's saved answers. The managed business record remains separate.

- Select **Edit** beside an answer before changing it. The server reserves that field for this browser. Other editors see who has it open. Select **Done**, or leave the section, to release it.
- Locks renew every 10 seconds and expire after 30 seconds without renewal. Saved answers and presence refresh every 2 seconds.
- Changes save after a 650 ms pause. **Save answers** remains available. **Saved** requires a server confirmation; **Offline** and **Save failed** keep the draft.
- Changed fields carry their own saved version. A stale change is rejected even if the editor holds a lock. The recovery panel shows the draft and current saved answer, with an explicit choice of which to keep.
- Repeatable fields use their existing entry IDs, including accounts and nested task fields. Adding an entry is a separate operation that preserves other people's edits. Assigned responses cannot create unassigned workflows.
- The client alone changes consent. Brad's shared view is read-only for those choices, and the server also refuses admin consent writes. Current sharing permission is required for Brad's shared response access.
- **Change history** shows earlier values, credential attribution and server time. Brad can restore an earlier answer as a new change. Source-dependent workflow history follows the current source-sharing gate.

## Try it locally

Use the separate synthetic meeting first. Paste these two lines into a terminal. This uses the already installed Python environment that passed the PDF and image export checks:

```sh
cd "/Users/admin/Developer/____Clarity Engine Business Setup/02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1"
"/Users/admin/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/bin/python3" collaboration_demo.py --open
```

The terminal prints Brad's access link, the exact shared-response address and the client's assigned link. Open Brad's link, then the shared-response address. Open the client link in a different browser profile or another browser on the same computer. Select **Your business**, then **Edit** on different answers. Wait for **Saved** and watch the other view update. Try the same answer, disconnect one browser, and inspect **Change history**. Stop the synthetic service with Ctrl+C. Its database is separate in the temporary folder printed by the launcher. Existing application databases and services are untouched.

For an actual existing assigned response, restart through the normal agreed local opening process only after review, open **Assigned sections**, and select **Open shared response** for the intended recipient. This is explicit opt-in for that response, not a migration. Brad cannot open it until the client has agreed to current notes/sharing terms and any recorded restrictions are resolved. Client browser refresh is needed if it was open before collaboration was enabled. Old whole-form save attempts are rejected for enabled responses, with the browser's incoming draft retained; other forms retain manual saves.

## Limits and prerequisites

**Two physical computers are not connected by this build.** The service remains bound to 127.0.0.1 and rejects other Host/Origin values. A separately authorised LAN or tunnel access route, trusted HTTPS address, appropriate Host/Origin checks and operating checks are still required. No Cloudflare installation/configuration, public deployment, account configuration or production-record changes were performed.

**Identity is credential attribution, not verified human identity.** Brad's local admin credential and the assigned client's bearer link authenticate separate principals. Each browser receives its own server-bound editor reference. History identifies the access used. Anyone given the client's link can act as that assignment; anyone given the admin credential can act as Brad. Do not share those credentials. Minimum future identity integration: bind each invitation to one verified client identity and a revocable response-scoped session, while keeping individual admin authentication separate. Planned email codes and stronger admin authentication are not implemented here.

Browser recovery stores unsaved answers on that device, scoped by business, response, credential and browser tab. Another tab's unfinished draft can be recovered deliberately. This needs the same protected-device and retention decisions as other private copies. Private browsing, cleared storage or a storage failure can prevent recovery; the UI warns if writing recovery fails. Successful confirmed saves remove the relevant browser recovery copy. It is not off-device backup.

Polling adds up to roughly two seconds of delay. This local Python service has no production capacity or high-availability claim. SQLite remains the primary store. Additive tables require no rewriting of existing managed or respondent records. Opening an old database with the new code creates the new tables and a persistent business reference; only explicit opt-in adds a shared-response mapping. Do not run old and new applications concurrently against one database: the old code cannot enforce the new collaboration rules.

## How responses feed the managed record

They do not replace it automatically. Brad uses the existing permitted returned-answer review alongside the managed record and deliberately applies selected corrections there. The raw response and its history retain client wording. Managed refinements, source sharing, outputs and respondent consent remain separate. Exporting the managed record continues to export that managed record; this feature does not silently include respondent data.

## Return point

Before changes, all application entry files and web assets were copied to `local-evidence/before/02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/`. SHA-256 fingerprints are in `local-evidence/PRESERVATION.json`. Existing private runtime files were fingerprinted without being opened or copied for development.

To return: stop the new synthetic service, retain its database separately if useful, and copy the preserved application files back. The earlier application can read the original six tables and ignores the six additive collaboration tables. Do not delete or overwrite databases. Stop all access and preserve a complete SQLite copy before any later real-data rollback. Existing records are not automatically merged, replaced or migrated.

## Checks

Final evidence is in CHECKS.json and BACKGROUND_REVIEW.md. The implementation remains Review pending Brad's local walkthrough. A browser check is not a participant trial, two-device test, accessibility certification or real-client release.

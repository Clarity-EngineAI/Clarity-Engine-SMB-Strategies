# Clarity Engine getting-started review

CE-FORM-137 v1.3 REVIEW. Date 13 October 2026, Pacific/Auckland. Authority Brad Friis, D-OPENING-140-b9d4. Inputs: both supplied screenshots, direct correction/support-address/button requests, preserved S139 source, existing role/session controls and S138 opening tests. All sources accessible. No new policy adoption or client release inferred.

Completed CE-S140-GETTINGSTARTED-20261013-b9d4: CE-FORM-137 v1.3 REVIEW. D-OPENING-140-b9d4 records the current screenshots/corrections, supplied support address and Open form question. The opening-help state now reads as a Getting started guide with separate full-form and selected-section routes. It has one document title, one support address, clear numbered actions and specific troubleshooting questions. Unavailable form controls/sidebar are hidden in that state. Normal navigation uses Sections and Question detail with differentiated heading/label/control/hint typography. Main support email has no underline. Footer/repeated document labels and staff identity removed. support@clarityengine.co.nz is the ordinary support address. Separate privacy-rights contact in the privacy policy is unchanged.

Open form retries the existing authenticated local connection. It does not execute a macOS command, start a stopped service or grant new access. Failure retains the guide with an actionable message. OPEN_FORM.command remains the fallback for a stopped service or fresh full-form link. Assigned recipients use their latest assigned link; explanatory context now identifies owner/staff selected sections and the private remainder.

Checks: six opening/security regressions PASS; JavaScript syntax checks PASS. Actual desktop 1440 × 1000 and mobile 390 × 844 guide views, title/support visible counts of one, no overflow, no main-email underline, invalid/valid connection button behaviour and normal sidebar font hierarchy checked. No client/full accessibility/physical-device/other-browser trial. Source checks preserve role/permission boundaries. Screenshots in visual/ remain local. Preview used a separate neutral record/service on 8775 and was stopped after testing; its tabs closed. The main 8772 service and browser edits were not restarted or force-refreshed. Updated static interface files load on next normal reopening; the updated server-only invalid-link fallback loads on a normal future service restart. No claim that existing loaded tabs updated themselves.

Current/next: Brad saves any current edits, reopens the form and reviews the guide, sidebar and privacy/acceptance wording, then gives corrections or scoped acceptance. Reopen `02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/OPEN_FORM.command`. Original records remain preserved. New wording remains Review; the observed local acceptance at revision 4 is not master/client wording approval. Confidential-client device/storage/recovery/deletion and wider master/client/publication/merge gates remain separate.

Review `02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/revisions/CE-S140-GETTINGSTARTED-20261013-b9d4/REVIEW.md`. Checkpoint `00_Governance/Sessions/Checkpoints/2026-10-13-140-b9d4_GETTING_STARTED_REVIEW.md`. Full prompt `00_Governance/Sessions/Prompts/2026-10-13-140-b9d4_CE-R140-GETTINGSTARTED.md`. Routine eligible source-only saving uses codex/getting-started-20261013-b9d4 under D-SAVE-130-3f82; exact result in `02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/revisions/CE-S140-GETTINGSTARTED-20261013-b9d4/SAVE_RECEIPT.md`. Logo/images/originals/runtime/keys/three navigation histories/mixed backlog stay local. No whole-workspace backup, native helper, settings, installation or agents.

Recommended next-session model: gpt-6.1-sol.
Reasoning level: high.
Reason: Review the opening routes, privacy wording and acceptance behaviour together before client use.

Resume Clarity Engine from 00_Governance/NEXT_SESSION.md.


## Implementation and limits

The client-side help builds a structured guide and reconnects by retrying the existing session endpoint. The standalone/offline guide is also the server's invalid-link template, with untrusted errors escaped. A small allowlisted reopen script checks the normal authenticated session; it exposes no key and creates no session. Offline Open form opens the existing local address in a new tab, preserving the instructions if the service is unavailable. No executable link, OS helper, browser extension or operating-system permission was added.

The previous service restart invalidated earlier browser sessions; the fresh access tab opened in S139 did not update the old tab. This explains a concrete route to the opening-help state in the supplied screenshot; it is not proof of every prior opening failure. This revision preserves active sessions and does not restart the main service. Save/reopen safely to load the revised interface. The old server-only error helper remains in memory until a normal service restart; its new source/template was checked on the separate preview. No existing record, consent receipt or privacy-policy fingerprint changed here.

The two guide copies in app.js and START_HERE.html are checked together. The server reuses START_HERE.html instead of maintaining a third prose copy. Six focused opening tests are appropriate because no workflow/export/consent logic changed. Wider 38-test S139 evidence remains scoped to S139. No full fresh regression or independent usability claim.

# Clarity Engine secure rehearsal result

Internal review. CE-REHEARSAL-151 v1.0 Review. Task CE-S151-IMPLEMENT-20261014-2d7a. 14 October 2026, Pacific/Auckland. Authority: Brad Friis. Implementation authorised under D-IMPLEMENT-151-2d7a by the direct instruction: “I authorise implementation of this setup, including the application changes, temporary certificate trust and limited network access.” This applies to S150's bounded two-owned-Mac design, not later scope changes. Brad later requested a lunch pause; finish safe records and saving, then wait. No subagents.

## Result

The opt-in application implementation is saved locally and tested. The required Chrome trust check FAILED. The actual rehearsal was stopped, its assignment withdrawn, listener closed and host trust removed. Two-computer access is not delivered or cleared. No second-Mac certificate installation or connection was confirmed. Brad reported that account was updating and asked where the certificate was. The public-only Desktop package's trust helper is now disabled. Resume with the [specific revised proposal](ACCESS_ADJUSTMENT_REVIEW.md); do not repeat the old trust method or reopen the stopped database.

## What changed and how it works

- `server.py` now uses one app origin for link creation and exact Host/Origin checks; rejects duplicate framing/address headers and forwarded requests; secure rehearsal sessions receive a unique Secure/HttpOnly/SameSite=Strict host-only cookie. Default make_server still binds loopback and uses HTTP.
- `rehearsal.py` is a separate opt-in launcher. It prepares a one-day CA:FALSE certificate, records private setup details, checks host OS trust before listening, creates only a new invented database, binds the selected IPv4 address and checks the actual socket peer before TLS. TLS 1.2 minimum; handshake and request timeouts are finite. Network changes trigger stop. A server-owned timer closes the listener and active connections no later than 60 minutes, waits for request threads, withdraws all rehearsal assignments and clears sessions. Normal closure removes only the exact host certificate trust and records the result. Second-Mac removal requires operator verification.
- `web/app.js` shows the truthful two-computer limit for secure rehearsals and retains the existing local-only wording for the default route.
- `test_rehearsal.py` checks TLS, source restriction, headers, framing, session expiry/re-login, cookies, revocation, slow/idle connections, shortened hard stop, network change, invalid configuration and original local defaults. `test_collaboration_browser.cjs` checks secure-context identifiers when requested and preserves the initial error if navigation fails. Its default output now follows each fresh run folder, preventing reuse of historical evidence paths.

## Validation and limits

94 cases PASS with the existing bundled Python. The first system-Python run had three missing optional rendering dependencies (ReportLab, Pillow, pypdf); no installation was made. Final focused TLS tests PASS after deadline/network-timeout refinements. Existing two-context local Chrome collaboration flow PASS. Secure browser navigation failed; the older catch handler then timed out trying to inspect an unavailable form, so its log obscures the original error. The independent visible-Chrome navigation returned ERR_CERT_AUTHORITY_INVALID, sufficient to trigger the stop. No certificate bypass or browser trust expansion was used.

Synthetic source-denial tests use injected socket accept addresses for the second/third peers because macOS cannot bind arbitrary loopback aliases without interface changes. They also reject a real loopback connection when its peer is removed from the allowlist. This is no physical second/third-device trial. Ten new TLS cases plus 84 existing cases make 94. The test timer uses a shortened run; the real run used a configured 60-minute maximum and was stopped early. No full 60-minute endurance, participant, full accessibility, second-device, real-client or off-device recovery test.

All 14 privately inventoried original runtime fingerprints remain unchanged. Four known original local app health routes returned 200; none was restarted. Preserved source copies are in local-evidence/before. The original services continue to run their previously loaded code; new files do not update those processes automatically.

A preservation error occurred in the first local browser regression: the old runner's default reused S147's browser evidence directory, replacing five screenshots and RESULTS.json. Earlier bytes were not captured, so original image recovery is unverified. Current output has been copied into S151 local-evidence/browser-local, and the runner now defaults to its fresh temporary run folder. S148's separate images and historical written results remain. These screenshots/records are excluded from Git. This error does not alter client answers or runtime files.

## Trust operation and closure

The authorised trust entry was user-domain SSL plus exact-address policy string. Local security help, [Apple guidance](https://support.apple.com/en-nz/guide/keychain-access/kyca11871/mac), [Python SSL](https://docs.python.org/3.14/library/ssl.html) and [OpenSSL extensions](https://docs.openssl.org/3.6/man5/x509v3_config/) were checked. Certificate constraints and expiry were generated with existing OpenSSL. Host OS verification passed and the exact trust entry was read back. Chrome then rejected it. Chromium's source explanation is in the proposed adjustment. Do not infer Safari or another browser would work.

Controlled stop sent only to the exact rehearsal process. Its listener no longer accepts connections; stored assignments are inactive; the process exited. Host user trust dump reports no trust settings and SSL verification is no longer trusted. The certificate item, protected keys, databases and logs remain preserved, with no disposal claim. Second-Mac state is unverified; no execution there was reported. No firewall/router/provider/install/settings expansion, original-service restart or real-client data change occurred.

Public-only transfer helpers were placed on Desktop for Brad, then the trust helper was disabled. Finder showed existing iCloud Desktop synchronisation. The bundle contains the public certificate/address and helper instructions only, no private key, database or role link. It must not be described as guaranteed local-only. Operational details remain in private local evidence, outside the reusable save.

## Saved scope and next gate

Routine private source/document saving is authorised by D-SAVE-130-3f82. The inclusion register names exact eligible paths. Three historical navigation files, private operational evidence, all runtime/keys/links/certificates, screenshots, the Desktop bundle, uncertain binaries, nine previously recorded guide-reference gaps and mixed backlog remain outside this Git save. A scoped save is not complete backup. Exact remote result belongs in SAVE_RECEIPT.md after verification.

One next task: Brad reviews ACCESS_ADJUSTMENT_REVIEW.md after lunch. A new trust setting and fresh rehearsal require the recorded revised decision. Existing implementation authority is retained for the unchanged approved boundaries. No new changes during lunch.

Checkpoint: `00_Governance/Sessions/Checkpoints/2026-10-14-151-2d7a_SECURE_REHEARSAL.md`. Full prompt: `00_Governance/Sessions/Prompts/2026-10-14-151-2d7a_CE-R151-SECURE-REHEARSAL.md`.

Recommended next-session model: gpt-6.1-sol.
Reasoning level: high.
Reason: Review the certificate trust revision and verify the next two-Mac rehearsal without widening access.

Resume Clarity Engine from 00_Governance/NEXT_SESSION.md.

# Clarity Engine trust revision and rehearsal review

Internal review. CE-TRUST-152 v1.0 Review. 14 October 2026, Pacific/Auckland. Task CE-S152-TRUST-20261014-41b9. Authority and exact scope: [decision record](AUTHORITY.md).

## Outcome

The revised trust setting passed host Chrome before any new setup folder was prepared or offered for transfer. Native Chrome loaded the exact HTTPS health page, reported “Connection is secure” and “Certificate is valid”, and showed the generated certificate’s matching SHA-256 fingerprint. Chrome 155.0.8059.41 (Official Build, arm64) and revision 96e02f81f8f3430db10a322d20b2b13e8a3288e9 were read from chrome://version. No warning was bypassed.

Brad confirmed the second Mac’s readiness, trusted Wi-Fi and current exact address. He explicitly authorised AirDrop to his named second Mac; native Finder confirmed Sent. Brad reported opening the helper after Apple’s per-file Open Anyway procedure and entering MATCH after fingerprint comparison. He then supplied the expected health response and confirmed Chrome showed both secure-connection and valid-certificate messages. These second-Mac results are operator reports, not independent remote UI inspection.

The first actual host-side form edit failed with “Keep the explicitly assigned workflows.” Brad had not opened the form on the second Mac, so no second-device editing success is claimed. The practice seed saved a blank workflow list while the assignment required its permitted workflow. Validation correctly refused the inconsistent record. The run was stopped and its failed record retained.

## Correction and validation

Under retained D-IMPLEMENT-151-2d7a authority for the bounded application setup, rehearsal.py now starts its first response save from the existing collaboration.clean(assignment) snapshot. This retains only the permitted assigned workflow graph and required record fields. No validation or access control was relaxed. The original managed record and existing service processes remain separate. The source correction is Review; no master/client release follows.

A new test first reproduced the exact HTTP 403 through the actual seeded TLS launcher. After the one-line correction, 29 relevant TLS/collaboration cases pass. The new case signs in separately as client and admin, saves different fields through HTTPS, checks both persisted values and assigned workflow retention, and confirms the managed record stayed unchanged. These are local automated integration tests, not a physical retry. S151’s 94-case and two-context browser results remain historical. No further browser suite was run.

## Trust review

Use this method only within the approved invented-information rehearsal. One exact end-entity certificate receives SSL-only user login-keychain trust, without the address-specific trust string. Critical CA:FALSE, sole exact IP alternative name, serverAuth, no certificate-signing usage, one-day validity and protected host-only key remain. Direct checks accepted the correct address and rejected a different address and code-signing use. The trade-off is removal of the extra address restriction in the Mac trust entry; Chrome still checks the certificate address. Brad explicitly authorised that precise change in this session.

[Current Chromium source](https://chromium.googlesource.com/chromium/src/+/main/net/cert/internal/trust_store_mac.cc), blob 5bb8181f318983f7108bcfca5b911a1fed1ce582, skips address-specific policy strings. [Chromium’s trust FAQ](https://chromium.googlesource.com/chromium/src/+/main/net/data/ssl/chrome_root_store/faq.md) describes locally managed trust. Checked 14 October 2026. The current main source explains the earlier failure; it was not compared with the running branch revision. Direct browser observations establish the current result. Installed security help confirms the user-domain default and SSL/keychain options.

## Transfer and beginner guidance

The four-file package contains the public certificate and instructions, with no private key, database, answers or role link. Both helpers passed shell syntax checks; the trust helper requires a matching fingerprint and refuses execution after the run deadline. The old Desktop trust helper stays disabled. Finder shows existing iCloud Documents synchronisation; no guaranteed local-only claim. Operational files stay outside reusable Git saving.

Brad reported macOS could not verify the helper as free of malware. Apple’s [current per-file exception procedure](https://support.apple.com/en-nz/102445), checked 14 October 2026, was explained for Brad to perform himself. No broad Gatekeeper change or browser-warning bypass was suggested. A per-file opening exception remains separate from temporary SSL trust. Existing Ask permissions were left unchanged. The practical guide now names the exact window and expected result for helper removal, and explains that the health page must be replaced with the private form address. The fixture’s placeholder handling text does not establish real-client policy or consent.

## Closure and limits

The exact rehearsal process exited. Listener closure, assignment withdrawal and exact host trust removal were independently verified. All 14 original runtime fingerprints match and four original app health checks return 200. No original process was restarted. Keys, certificates, databases, unsaved browser draft and logs remain preserved. Brad confirmed that the second Mac’s removal helper printed “Temporary SSL trust removed and checked”. This is an operator report, not independent keychain inspection. The host transfer helper was disabled after stopping, its original bytes preserved privately and its opening note changed to the stopped state. The already-transferred second-Mac copy was not remotely altered; Brad was told not to reuse it, and the original helper also has a run-deadline guard.

No completed physical two-Mac editing, participant, full accessibility, full 60-minute endurance or private recovery trial. Role links are transferable permissions, not identity verification. S146 handling/recovery and S148 content gates remain. No installation, firewall/router change, provider or subagent.

## One next task

Brad reviews this result and the bounded seed correction before deciding the next fresh two-Mac editing check. Do not reopen the stopped database or reuse its access links. Refresh operational details and check host Chrome before any future transfer. No real-client or wider release authority is inferred.

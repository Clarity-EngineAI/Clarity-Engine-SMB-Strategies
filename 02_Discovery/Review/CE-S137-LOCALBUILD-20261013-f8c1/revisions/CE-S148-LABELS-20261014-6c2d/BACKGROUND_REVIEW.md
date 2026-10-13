# Clarity Engine role and opening evidence

Asset CE-COLLAB-LABELS-148 v1.0. Status REVIEW. Task CE-S148-LABELS-20261014-6c2d. Date 14 October 2026, Pacific/Auckland. Approval authority Brad Friis. Location: this revision folder. Inputs: current S147 v1.1 implementation, S146 handling review, local source, direct owner test feedback and current documentation. No master standard approval inferred.

## Authority and scope

D-LABELS-148-6c2d: the current direct user request authorises local role/business/response labels, concise shared/managed explanation, one-link admin opening, two clearly labelled access links, isolated-window instructions and the local-only statement, using synthetic records with both-role/bidirectional tests. It separately authorises reviewing remaining identity/access prerequisites and proposing a bounded next step. No Cloudflare installation/configuration, network settings, public deployment or real-client record changes. No subagents or new dependencies used.

Brad reports that their local test confirmed edits in both directions, but role ownership and the terminal's second address were confusing. This is owner feedback, not a complete client participant trial. The present tests independently verify the local feature.

D-COLLAB-147-e5a1 and earlier narrower approvals remain unchanged. CE-COLLAB-147 v1.1 and its originals remain preserved. D-SAVE-130-3f82 authorises routine eligible private saving, with no merge. Implementation permission is distinct from wording acceptance, two-device access, real-client handling and release.

## Source inspection and implementation

Read the current NEXT_SESSION briefing, manifest header/current routes, PROJECT_CONTEXT startup routing, relevant CE-136 opportunities, CE-130 saving policy, S147 implementation evidence/return point and S146 handling gaps. Checked the relevant security baseline and local application/session/collaboration code. Initial broad combined source output was truncated; relevant current sections and implementation sources were subsequently read in bounded extracts. No inaccessible source was used as evidence. GitHub's exact App installation inventory remained inaccessible (401); hooks/workflows/deployments were queried directly, with zero returned, and Pages returned 404. This is not proof that no integration exists.

Source changes are limited to six files in the application folder:

- server.py: /access accepts an optional response selector after normal credential authentication. Only an active, already enabled assignment may be selected. An assigned credential cannot select another assignment. The redirect is constructed locally with URL encoding; arbitrary destinations are not accepted. No enable/sharing operation runs during sign-in. Existing collaboration checks remain decisive on join and every API call, including withdrawn sharing. Ordinary admin links still return to the managed record; ordinary client links still select their existing assigned response.
- collaboration_demo.py: the generated admin link includes the selected response. --open opens that link once. opening_instructions prints two named links, shared/managed scope, separate sign-ins and local-only access. A fresh temporary database is still created; existing databases are never opened.
- web/app.js and web/style.css: prominent role text uses the authenticated session role, not a caller-supplied label. Business text uses the already permission-filtered shared metadata. Response name/reference remain consistent across both views. Ordinary managed rendering adds a separate record label. Text is assigned through textContent. No field logic, consent rules, export route, saving/version/history or draft-recovery code changed.
- test_collaboration.py and test_collaboration_browser.cjs: route/security checks and opening/role/context/managed-return assertions added. The browser test now proves one-link opening instead of pasting the second address itself.

## Current identity and network facts

server.py creates a fresh admin credential on service start and writes it to a local .admin-key file with mode 0600. Assigned credential hashes select active assignments. Sign-in creates an eight-hour in-memory session; cookies are HttpOnly and SameSite=Strict. This local HTTP implementation does not set Secure, supply TLS, implement email verification, account-based MFA, login throttling or an explicit logout route. Assignment withdrawal is checked on subsequent requests. These facts describe the inspected code, not independent operational security assurance.

make_server binds 127.0.0.1. Handler.dispatch allows only Host 127.0.0.1:<port> and absent or matching local Origin. Links use the same fixed local base. The frontend uses crypto.randomUUID for editing/operation identifiers. A plain LAN address would therefore need more than a changed link or listen address. Neither checks nor network configuration were loosened here.

A network implementation must use an exact approved origin/base address and trusted HTTPS, preserve CSRF/session and assignment checks, and apply encrypted-cookie settings. If a proxy is later chosen, define which proxy is trusted; do not accept arbitrary forwarded headers. Identity checks and data handling remain separate from network reachability. The local feature does not depend on installing Cloudflare or buying an identity service.

Checked 14 October 2026: Python http.server production warning; MDN randomUUID secure-context requirement and localhost exception; Chrome private-window behaviour; OWASP authentication and session-management guidance. Links are in ACCESS_REVIEW.md. These support design advice, not claims of observed two-device operation.

## Preservation and checks

Before edits, 36 application/governance files were copied and fingerprinted under local-evidence/before; 19 original runtime files were fingerprinted without opening/copying their databases. PRESERVATION.json records the set. Existing S147 original return point was not modified. Only the six named application source files differ in the preserved application set. All original runtime fingerprints match at close-out. A new fresh meeting database was used for browser checks. Test services stopped; no existing service restarted. Temporary synthetic files remain local and are not a client recovery copy.

84 Python regression cases PASS, including opening, privacy, application, outputs and collaboration. Two added cases cover selector routing/invalid credentials/arbitrary targets/wrong assignment/sharing withdrawal/revocation and two-link instructions. Existing test-client socket ResourceWarnings appeared; no assertion failed. They were not repaired as part of this label change. JavaScript syntax checks PASS.

The full existing two-context Chrome test PASS covers both directions, parallel fields, lock contention/presence, active draft/caret, offline retry/reload recovery, stale conflict review, lost-reply idempotency, real lock expiry, admin consent denied, conditional retention, repeated fields, readable history and restore. New checks cover role labels, business/response/reference, local-only/shared/managed wording, direct admin redirect without key in the final URL, and return to the unchanged managed business. Original export/security tests pass. Desktop and mobile screenshots inspected; no horizontal overflow and save state visible. Screenshots/raw logs remain local. No full accessibility, participant, physical-device or real-client test.

## Return and next gate

Stop the new temporary meeting first. The immediate pre-S148 application is preserved under local-evidence/before/02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/. Restoring only the six changed application files returns this correction to S147 v1.1; do not overwrite/delete databases. The deeper pre-collaboration S147 return point remains unchanged. Both are local evidence, not complete off-device recovery.

Next single task: Brad reviews the corrected local opening and this concrete same-network rehearsal proposal; records corrections/acceptance and, if desired, exact rehearsal choices and authority. Two-computer implementation waits for that decision. No actual secure address, certificate method, network owner/device rules or participant method has been chosen. No blocker to review; missing choices and permission block network implementation. Remote route and real-client release remain separate. Status REVIEW, not self-approved.

Routine saving inclusion/exclusions and verified results are recorded separately in INCLUSION.json and SAVE_RECEIPT.md. The three historical navigation files remain local-only; source-only private saving is not complete backup.

Recommended next-session model: gpt-6.1-sol.
Reasoning level: high.
Reason: Review the local correction and settle a tightly scoped two-device access and identity decision.

Resume Clarity Engine from 00_Governance/NEXT_SESSION.md.

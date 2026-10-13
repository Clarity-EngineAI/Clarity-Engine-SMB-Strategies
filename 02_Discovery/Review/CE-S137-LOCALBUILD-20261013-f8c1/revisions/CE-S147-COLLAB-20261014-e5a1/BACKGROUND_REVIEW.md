# Clarity Engine collaboration implementation evidence

CE-COLLAB-147 v1.1 Review. CE-S147-COLLAB-20261014-e5a1. 14 October 2026. Authority D-COLLAB-147-e5a1: current direct request for local implementation, preservation and synthetic validation. No new identity-provider, hosting, settings, production-data or release authority.

## Inspected baseline and choices

Checked AGENTS.md, current S146 pointer and manifest header, PROJECT_CONTEXT startup routes, CE-136 relevant entries, CE-130 saving policy, S145/S146 evidence, actual server.py/model.py/web/app.js/style.css/index.html and existing tests. The Python standard-library server uses one SQLite file per managed business. Assignment IDs and hashed bearer credentials select separate respondent returns. Existing optimistic whole-record version checks retain conflicts. The prior inspection leads were confirmed. No autosave, editor identity, field locking or live update mechanism existed.

Preserved all 26 current application entry files/web assets plus six governance originals before edits. Recorded 19 original private runtime fingerprints; no runtime database was opened or copied for development. Originals in local-evidence/before; fingerprint/readback evidence in local-evidence/PRESERVATION.json. The old code is also reachable through the existing saved branch ancestry, but that is not a complete branded-application or client-data recovery claim.

The current request changes the main task from S146 manual handling review to this bounded local build. S146's operating gaps and client-release gate remain. The design was stated in chat before edits: opt-in shared response, existing admin/assigned principals, client-only consent, existing sharing gate, field locks plus version checks, SQLite transactions, polling, browser draft recovery, retained response/managed separation. Routine technical choices were resolved without adding a dependency or configuring remote access.

## Implementation

- server.py adds collaboration dispatch behind existing authenticated sessions, Host/Origin checks and CSRF checks. Existing managed APIs retain their role gates. Explicit opt-in is admin-only. Enabled responses refuse legacy whole-form writes and retain the rejected incoming record in the existing conflicts store. Non-enabled forms retain their manual saves.
- collaboration.py adds six tables: persistent business identity, enabled responses, field versions, expiring field locks, answer history and operation receipts. Existing six tables/rows are preserved. Response history still uses returns, keeping raw client wording separate from revisions, the managed record. A complete database copy retains business identity and response scope.
- Every new read/write resolves an active assignment and matching response/business scope. The admin must pass the existing respondent sharing check. Client sessions cannot select another response or admin action. Server-bound editor references are distinct per browser; labels come from authenticated role/assignment records, not editable request labels.
- Lock acquisition and compare-and-save use BEGIN IMMEDIATE. Server writes use parameterised SQLite statements. Per-field versions protect against stale writes independently of a lock. Idempotent operation IDs and payload fingerprints allow retry after a lost acknowledgement without duplicate changes. A failed batch rolls back. Conflicting incoming field patches are retained separately.
- Stable paths use question IDs or repeated entry IDs, for example `answers/business.work` and `workflows/@workflow-main/tasks/@task-intake/name`. Collection additions carry only the new entry; they never replace a stale list. Related connection changes reserve their dependent fields together. Unknown fields/entries and unassigned workflow creation are refused.
- Raw responses retain hidden answers. The existing conditional rendering rules are reused. Source-withdrawal checks cover the new history route, and permission changes do not erase private returned graph corrections. Client metadata cannot leak an unshared managed business name.
- web/app.js adds an opt-in shared editor around the existing form. Each changed field retains its base version and local draft. Saved updates reconcile in place and reapply pending drafts. Focus and caret are preserved during rerendering. Offline/retry, explicit conflict review, local recovery, client-only consent controls and field history use plain controls and text content. No untrusted HTML is rendered.
- Debounce 650 ms, polling 2 seconds, heartbeat 10 seconds, expiry 30 seconds. A timeout is an unconfirmed save failure, not a false claim that the answer is saved. Mobile save status stays visible. Done/navigation release completed locks. A disconnected or restarted browser cannot retain a lock indefinitely.
- collaboration_demo.py creates a fresh synthetic database in a temporary folder. It never accepts an existing database argument. Its browser-check mode creates and stops an isolated service for test_collaboration_browser.cjs. No package, browser or renderer was installed. Existing Chrome and bundled Playwright/Python were used.

## Validation

Final machine-readable result: CHECKS.json. Tests use synthetic records only. The full existing 66-case suite passes in the bundled Python environment; the system environment lacks three output-rendering libraries and its full run reported three export errors. This was an environment limitation, resolved by using the already installed bundled runtime. New coverage checks field concurrency/version safety, scoped identity/roles, sharing/consent/revocation, repeatable fields, additive migration, full synthetic SQLite copying and restart/idempotent recovery. Existing tests still cover managed manual saves, resume, source withdrawal, workflow assignment, imports, outputs and export converters.

The two-browser test uses separate Chrome contexts and checks different-field saves, same-field contention/presence, active draft/caret preservation, network loss/retry, reload recovery, real 30-second expiry, stale-save review, lost-response idempotency, client-only consent, conditional hide/show retention, repeated task fields, history restoration and desktop/mobile rendering. Final screenshot paths are in local-evidence/browser. Every tested UI opens synthetic records. No real client record or original runtime API was used.

Desktop/mobile screenshots are visually inspected for hierarchy, legibility, wrapping and control placement. Save states remain visible on mobile. Automated checks include no page exceptions and no horizontal overflow at 390 px. This is not full accessibility, keyboard/screen-reader, Safari/Firefox, participant or two-physical-device validation. The existing branded assets and export implementation are unchanged.

## Remaining prerequisites and trade-offs

The loopback bind and exact local Host/Origin checks are intentionally preserved. Two computers still need a separately authorised access route, HTTPS origin validation and device/operating checks. No Cloudflare installation, configuration or public deployment. Python's local HTTP server is not claimed as production hosting. Polling is simple and fits this backend, with short delays and repeated small requests.

Possession of an assigned link authenticates that assignment, not the human. Possession of the current admin key authenticates admin access. The minimum future integration binds each invitation to a verified client identity and revocable response-scoped session, with separate individual admin authentication. Email codes and stronger admin login remain separate planned work. Neither names nor email ownership are verified by this implementation.

Browser drafts are private local copies, not SQLite's primary data or an off-device backup. Cleared/unavailable browser storage can prevent recovery; warnings are shown. Stored drafts/history need the existing retention/device decisions. Already loaded pages and earlier copies cannot be recalled by revocation.

No automatic response-to-managed merge was added. Brad reviews the returned statement and applies selected corrections deliberately. Raw wording/history remain. Existing managed refinements and exports are preserved. Do not run the old and new server against the same database concurrently: old code cannot enforce collaborative locks and versions.

## Next task

Brad reviews the synthetic local meeting and records corrections or acceptance of CE-COLLAB-147. Keep real-client use, identity integration and network/hosting changes held. Recommended next-session model: gpt-6.1-sol. Reasoning level: high. Reason: Review concurrency and permission evidence alongside the remaining identity and access prerequisites.

## Final copy review | CE-S147-COPY-20261014-f2c7

Final read-through found technical field paths and JSON answer wrappers in the new history/recovery panels. These made the controls harder for a beginner to understand. The correction uses existing question labels, named repeated entries, readable answer statuses and original answer values. Repeated-entry history shows counts rather than internal IDs. This changes presentation only: SQLite values, original wording, identities, versions, locks and permissions stay unchanged. The browser regression adds explicit checks for readable history, alongside the complete collaboration flow. This is a new bounded corrective source-save sequence after the first two-commit sequence completed; no third receipt or history rewrite is added to the first sequence. Details and actual new receipt are in copy-polish/.

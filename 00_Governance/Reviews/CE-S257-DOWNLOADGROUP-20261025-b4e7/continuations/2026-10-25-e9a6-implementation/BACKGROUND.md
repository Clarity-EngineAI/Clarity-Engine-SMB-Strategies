# Clarity Engine | Download-control implementation background

Internal record. 25 October 2026, Pacific/Auckland. S257-e9a6, v0.1 Review. Bounded implementation authorised by the current instruction, result acceptance pending. Original S257 proposal and evidence are preserved. AUTHORITY.md records the current instruction and isolation exception.

## How the parts work together

The browser retains a Map keyed by stable assignment ID. Each entry separates confirmed server settings, selected workflows, an in-flight flag, review state and an uncertain submitted request. The existing setup/unload warning includes these drafts. The general answer status and Save answers remain separate. No unfinished permission choice is written to a database, browser storage or a background queue.

Existing assignment-list and download-control responses now include a compact saved snapshot, saved workflow names and a comparison stamp. The stamp includes active state, enabled state, exact workflow IDs, the saved source-answer revision and a per-assignment download version. The version is an extra value in the existing assignment JSON, defaulting to zero on older rows, not a new database table or schema migration. It advances on every explicit Enable or Disable, including an already-Off Disable. This prevents an earlier grant from matching again after an On/Off cycle. Saved names come from the saved source, so an unsaved local rename cannot mislabel a confirmed setting.

Under the existing server dispatch lock, Enable requires the current comparison stamp, an active owner view, explicitly named existing workflows and the existing sharing/output permission checks. No stamp or a changed stamp returns 409 before mutation. Current recipient agreement, source eligibility, restrictions and role gates still hold actual downloads. Configuration On does not promise every output is available.

Disable is deliberately restrictive: it does not require a matching old stamp, clears all workflow download settings and never restores revoked access. Unknown/removed workflow IDs cannot prevent Disable from restricting access. It increments the download version even if already Off. Thus a delayed older Enable cannot reverse the Disable. An older delayed Disable may still turn downloads Off after a separate session enables them; this is the chosen restrictive stale-disable behaviour, not restoration of access or a new role mechanism.

The browser freezes each submitted selection and holds both permission actions for that response, including after rerender. Another response can finish independently. Later checkbox changes remain unfinished after confirmation. Confirmed Disable synchronises the displayed checkboxes with the retained state, while preserving choices changed during the request. A list epoch rejects out-of-date list replies; detached list requests do not replace the current editor. Stable focus keys survive cached and asynchronous row rebuilds.

Known rejected writes retain the draft. Network, timeout, unreadable and server failures are treated as unconfirmed because a write may have completed. Review reads the saved settings without changing access, then requires explicit acknowledgement before a new Enable. If the stamp is still the pre-request stamp, the browser cannot prove the older request has settled: it keeps Enable held and offers the explicit restrictive Disable. That advances the version and fences any delayed old grant. It never retries Enable automatically. If the snapshot changed, the person sees that saved setting and may explicitly accept it for further review; this is not a claim that the old operation was the one which wrote it.

Missing workflow references remain listed for review, and Enable is held until they are resolved. Revoked rows remain readable with Enable held and explicit Disable available. A temporarily missing response retains its unfinished choices rather than silently dropping them. These are configuration checks, not deletion or retirement features.

## Changes and checks

DOWNLOAD_CONTROLS.patch contains changes to server.py, web/app.js, test_app.py and test_download_permissions.py, plus the new neutral test_download_editor.py. The two existing test files gain the required current-state precondition without weakening their role or download assertions. No CSS, question, model, collaboration, exporter, snapshot, history, template or map change was made against the accepted baseline. Git's older runnable application differs from this accepted local baseline; copied application files therefore remain local-only. The patch is against the exact S257 fingerprints, not against an assumption that the S257 Git record contains the full accepted application.

Checks are summarised in CHECKS.json and BROWSER_CHECKS.json. SOURCE_COMPARISON.json holds final source hashes. All 25 shared source files still match the original S257 baseline. A clean five-file patch rehearsal, containing only the four named baseline files and new test, dry-ran and applied successfully; every resulting byte matches the isolated implementation. Neither shared source nor live form was used as the patch target.

The first browser attempts exposed two test/implementation issues: source-answer saving correctly held Enable for explicit review, which the first test sequence had omitted; a confirmed Disable cleared retained choices but initially left old ticks visible. The sequence was corrected to exercise the required review, and the implementation now synchronises those ticks. The final browser run passed. The old 14-case save harness needed a no-op validation-display stub because newer accepted answer code calls that display helper; the saved adapted harness tests production save logic unchanged. The original harness is preserved.

## Preservation and limits

Fresh made-up records, separate temporary databases, unused loopback port and new browser contexts only. The browser test intentionally saves one made-up discovery answer to prove Save answers is independent; all subsequent permission work preserves that exact synthetic answer record and revision. No original answers, history, live service, actual permissions, browser profile or private recovery were read or changed. Preservation of actual answers is by no access, not a private-data byte audit. All owned browsers closed. The owned neutral service is stopped before close-out.

No participant, native screen-reader, physical phone, installed-form, live-account or real private-record recovery trial. Five viewport widths, keyboard checks and representative visual inspection are scoped evidence, not full accessibility certification. Browser native leave and reload warning cancellation were tested. A person who deliberately accepts leaving still loses in-tab unfinished permission choices as described.

Initial broad startup output was truncated. The operative startup headers, complete named S257 sources, relevant application handlers and app privacy/security policies were read in bounded follow-ups. The global pointer concerns independent client-guide work and was treated as read-only context, never as authority to change this stream's task.

## Deferred shared changes and useful method

No shared updates were applied. If the local result is accepted and application is separately coordinated, propose adding the new download steps to the existing practical form guide and updating the shared issue state for F06b, relevant manifest/source routes and handovers. F09, F13, F14 and all client-guide/brand/editorial work remain outside scope.

The existing CE-136-03 checklist is sufficient. Proposed small addition for later coordination: test whether UI ticks match retained state immediately after Disable, then test a lost reply where readback still shows the pre-request stamp. Benefit: catches misleading saved-state display and delayed grants. Maintenance cost: two focused cases kept aligned with the permission endpoint. No new register entry, skill, monitoring or build was made.

One next task: Brad reviews RESULT.md and accepts or corrects the isolated result. Acceptance does not permit live application. The other session’s lock was respected and later released naturally. This stream then acquired its own exclusive lock. SAVE_RECEIPT.md and REMOTE_VERIFICATION.json record the finite private-save outcome. Full runtime and raw evidence remain excluded.

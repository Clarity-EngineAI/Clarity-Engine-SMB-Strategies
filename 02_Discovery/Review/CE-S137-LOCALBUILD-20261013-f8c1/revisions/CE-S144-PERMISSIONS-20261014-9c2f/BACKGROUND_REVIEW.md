# Clarity Engine permission route scope and evidence

Internal background record. Asset CE-PERMISSIONS-144 v1.0 Review. Session CE-S144-PERMISSIONS-20261014-9c2f, 14 October 2026 Pacific/Auckland. Authority: Brad Friis. Location: this revision folder. Purpose: make the S143 R04/R05 correction scope concrete before its implementation decision.

## Authority

Current user statement: “The fixes affect permission checks across several information-sharing routes. Resume Clarity Engine from 00_Governance/NEXT_SESSION.md”. This continues the saved review and highlights route coverage. It is not recorded as implementation approval. D-REVIEW-143-7b2e and the S143 full prompt expressly hold code changes for specific agreement. Existing D-GUIDED-142-4e71 delivery authority and narrower approvals remain unchanged. D-SAVE-130-3f82 authorises eligible routine saving only. R04/R05 implementation approval: STATUS: NOT CONFIRMED.

## Checked source map

Line numbers refer to the unchanged server.py in the app root; CHECKS.json and the protected fingerprints identify this inspected state.

| Route or function | Current behaviour | Proposed treatment |
| --- | --- | --- |
| App.accepted, lines 71-72 | Compares explicit agreement and fingerprint of current policies plus the applicable handling terms | Reuse for the correct record and terms. Source terms and assignment terms are separate. |
| App.visible, lines 97-110 | Checks source notes, sharing and restrictions, but omits current source agreement; duplicates the sharing condition | Use one source-sharing decision for context, copied workflow collections and source_revision. Include current source agreement without removing the existing checks. |
| GET /api/session, lines 171-172 | Calls App.visible for record, context labels, workflow editability and acceptance | Inherit the shared decision. No held source data, labels, workflow collections or source revision. Continue serving the respondent's own record and current terms where permitted. |
| GET /api/record, line 173 | Uses App.visible | Inherit the identical source decision. |
| POST /api/save, lines 175-197 | Responds with App.visible; assigned owner workflow writes also use App.permitted on source | Response must hold source content exactly as the read routes do. Preserve current validation, version conflict handling, collection acceptance and existing workflow-write gate. |
| GET /api/returns, lines 240-245 | Checks respondent notes, sharing and answer restrictions, but omits current respondent agreement and assignment-term restrictions | Before serialising the return, check accepted(own, assignment), applicable terms, notes/sharing and both restriction sources. Deny with a plain hold message and no answer object. Keep private returns and owner answers separate. |
| GET /api/report and /api/findings, lines 257-262 | Use App.permitted for current source agreement and restrictions | Existing managed routes passed the changed-source-terms denial check. Regression checks, no planned behaviour expansion. Include supported export formats after implementation. |
| GET /api/diagram and App.filtered_diagram, lines 111-120 and 198-203 | Managed diagrams use App.permitted; assigned owner diagrams add respondent acceptance and download scope | Managed changed-source-terms denial passed. Regression-test assigned owner current/stale source and respondent terms, explicit download enablement, selected workflows and staff denial. |
| Handler.session, lines 135-142 | Rechecks assignment activity on an existing session | Preserve and regression-test revocation. Revoking a link and withdrawing respondent sharing are different actions; do not silently change managed archival-return rules. |
| Managed private access, history, import, restore and backup, lines 204-221 | Separate managed operations; current-answer JSON is partial recovery | Preserve existing scope. Do not impose a blanket sharing gate on private recovery. No new backup or deletion feature. |

Source dependencies: model.py validation and model.permitted; policies.py fingerprint; test_app.py neutral fixture and HTTP client. Source lines are evidence routes, not a requirement to keep the current compressed code style.

## Proposed acceptance checks after authority

A regression check repeats a known situation to ensure a change has not broken it. Use temporary invented records and ephemeral local services. Check the returned body as well as the status code.

1. Start with current source and respondent agreements. Confirm only selected context and workflows appear, private owner canaries stay absent, staff answers stay separate, and permitted returns and diagrams work.
2. Change source handling terms. /api/session, /api/record and applicable /api/save responses must hide source context, related labels, copied workflow collections and source_revision. Test staff selected context and owner copied workflows, before and after the owner has saved a workflow correction. Preserve private respondent answers. Managed reports/findings/diagrams and assigned diagrams must hold as applicable.
3. Re-agree to the changed source terms without widening the original assignment. Only originally selected context/workflows may reappear. Confirm no new fields or workflows were automatically shared. Test explicit source refusal, notes/sharing withdrawal and source answer/term restrictions separately.
4. Change policy version in the isolated harness and separately change assignment handling terms. Confirm respondent acceptance becomes stale and /api/returns denies without the answer object or a statement canary. Confirm current respondent re-agreement restores an otherwise permitted return. Reset in-memory policy changes in a finally block.
5. Test respondent notes/sharing No, unanswered choices and recorded restrictions. Separately accept assignment terms that contain restrictions: the return must still hold for specific review. Removing a restriction is a material terms change; require agreement to the resulting current terms before success.
6. Test existing-session revocation, staff diagram denial, unenabled owner downloads and out-of-scope workflows. Confirm managed history, private recovery, conflict preservation and respondent/owner separation still work.
7. Inspect the complete changed source, run relevant existing tests and check hold/success wording in the interface where possible. A backend check does not prove browser behaviour. No live service restart or loaded-tab refresh until current edits and the intended route are checked.

These are proposed success criteria, not passed fix tests. Hold source content without erasing stored records. Do not add a framework, dependency, migration, client chooser, consent identity fields, settings change, backup automation, hosted build or release.

## Current evidence and limits

CHECKS.json records 34 assertions, nine labelled gap reproduced. They reconfirm source leakage through both reads and a staff save response, owner workflow leakage, stale respondent return and a new direct reproduction of assignment-term restriction bypass after current respondent agreement. Existing managed derived-output holds, source re-agreement, withdrawal and session revocation work in the tested cases. All 103 protected source/evidence/runtime hashes match S143 and this session's starting fingerprints. Original runtime API and client records were not accessed. Temporary service stopped and its database was removed by the test harness.

No application code changed. No browser, participant, accessibility, screen-share or actual device/storage/off-device recovery/control check. This review adds no legal conclusion; S143 unresolved handling evidence remains separate. Raw harness, before snapshots and detailed save/remainder evidence stay local. This file, the concise review, neutral summary and handovers are eligible own-authored reusable records under the saving policy.

## Next action

Brad reviews this bounded scope and records corrections or explicit R04/R05 neutral local implementation authority. Do not begin dependent code work from this recommendation alone.

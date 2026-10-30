# Clarity Engine | Findings and proposed fixes

CE-S296-WIRINGAUDIT-20261027-f9a2. 27 October 2026. Testing complete within available scope. No guide, runtime, form, account or skill repair implemented. All changes below are proposals. Preserve first failures.

Fix order: save integrity F06 and permission-state F01 first; then receipt F02 and final merged-text guard F05; keep target separation F04 in the isolated bridge F03. Exact guide acceptance remains a real gate. F07/F08 are small documentation corrections. F09 is an environment limit, and F10 requires evidence/authority rather than invented repairs.

## F01: Explicit no-extra-limits is indistinguishable from any non-empty restriction

Priority/type: High. Known, freshly reproduced.

Evidence: model.py:315-319 check_restrictions; server.py:86-91 App.permitted.

Reproduce: Call check_restrictions on an isolated copy with answered “None” or the explicit no-extra-limits sentence. Both raise PermissionError. Unknown/declined/deferred/conflict also hold; unanswered empty passes this lower helper.

Expected versus actual and effect: An explicit reviewed none state should differ from missing/unknown/specific limits. Actual guard holds every non-empty value, while blank unanswered passes. The latter is a lower-helper observation, not proof of a complete permission bypass.

Smallest required fix: Add a separately selected limits state. Keep free-text limits, unknowns and current terms gates. Migrate no old answer silently and never infer consent from arbitrary prose.

Owner/authority: Brad agrees operational scope; assistant implements only after that approval. No repair authorised here.

Verify before/after: Normal explicit none permits only already-authorised local preparation; missing/unknown/specific/withdrawn/changed terms hold. Verify all callers and retain private saved answers. Current two no-limits cases fail before change; same cases pass afterwards without blanking the answer.

Affected outputs/dependencies: Local preparation and all consumers of permitted/limits.

## F02: References do not become received files or per-use permission

Priority/type: High. Known missing route, freshly confirmed.

Evidence: model.py:244 materials whitelist; web/app.js materials editor; server.dispatch.

Reproduce: Try received, sha256 or uses fields on a copied material. Each is rejected as unsupported. Independently rehash source assets: all 27 exist locally.

Expected versus actual and effect: Need actual received bytes/version/type/size/hash and each permitted use tied to current response/terms. Actual model stores only five reference fields.

Smallest required fix: Small existing-stack receipt record with controlled copied-input root, stable item ID, hashes/version/current terms, separate receive/store/analyse/provider/reproduce/share decisions. No new cloud upload service.

Owner/authority: Brad scopes operational change. S279 minimal isolated adapter remains conditional on genuine guide review/current prerequisites. Assistant makes authorised changes later.

Verify before/after: Normal permitted exact bytes enter intended receipt route. Missing/changed/withdrawn/unsupported/oversized assets hold. Traversal, symlink escape and private/remote URLs cannot be resolved outside the root. Before: schema rejects receipt fields/no route; after: supported route records actual checks without bypass.

Affected outputs/dependencies: All downstream material-dependent preparation and output.

## F03: No actual form-to-full-guide, voice or visual bridge

Priority/type: High. Known missing route, freshly confirmed.

Evidence: server.py:269-301 instruction preview/review; outputs.py:576 discovery builder; ACTUAL_ROUTE_INDEX.json.

Reproduce: Enumerate actual routed endpoints and inspect destination builders. Existing instruction previews/reports work; no named guide/voice/visual transformation is routed.

Expected versus actual and effect: Need current permitted answers/received sources transformed into exact prepared content and both guides. Actual S294 files are manually assembled.

Smallest required fix: After genuine guide acceptance, use S279 bounded isolated existing-stack adapter, binding each populated value to revision, terms, target and received source. Preserve real transformations; never hardcode expected output. Live/operational bridge requires separate scope.

Owner/authority: Brad reviews exact pair and scopes any operational extension; assistant can execute existing bounded isolated authority only once prerequisites hold.

Verify before/after: Normal two distinct targets/response revisions produce traceable matching guide/companions. Failure changed/withdrawn source invalidates only affected output; duplicate generation preserves versions. Before: destination route absent; after: normal source-to-output and failure paths have actual transcripts/receipts.

Affected outputs/dependencies: I01-I09; all guide/companion population. Depends on F01/F02/F04/F05 and genuine guide-review gate.

## F04: Person and Project are free text in one setup

Priority/type: High. Known design limit, freshly confirmed.

Evidence: instruction_templates.py:37-39,72-81,146-170; web/app.js instruction target editor.

Reproduce: Change copied user/project text: schema accepts labels. Neutral HTTP unconfirmed target change rejects with 400; foreign account checks pass.

Expected versus actual and effect: Need stable linked selected person and Project and separately preserved runs. Actual code validates tool/account membership but not a person/Project relation. No observed cross-Project data leak is claimed.

Smallest required fix: For isolated trial keep explicitly named target snapshots/runs and validate intended relationships in adapter; retain both outputs. Add operational stable IDs only in separately approved scope.

Owner/authority: Assistant later within conditional S279 isolated scope; Brad scopes operational schema change.

Verify before/after: Normal select Leon second, preserve separate Mere run. Failure wrong person/account/Project must hold/re-review; no first-item default. Existing replacement guard must continue passing.

Affected outputs/dependencies: Every target-specific instruction, source list and result record.

## F05: Whole output over the ceiling can be marked complete

Priority/type: High. Known protection gap, now reproduced through actual neutral preview route.

Evidence: instruction_templates.py:42-45,188-204 assemble; ROUTE_CASES.json.

Reproduce: Through temporary neutral API fixture, prepare/review bindings so whole outputs are 8,000/8,001 account or 5,000/5,001 Project. Repeat with whitespace and UTF-16 symbol. Over-limit cases return complete true.

Expected versus actual and effect: Need whole final merged text including retained existing text, whitespace and conservative Unicode count. Current per-binding 12,000 check does not enforce Brad ceilings; no full existing-text merge gate. Client-use label still held.

Smallest required fix: One final whole-merge gate used by each destination and downloadable companion. Keep preserved existing text/conflict review. Recount after every edit/source/target change. Unknown provider cap holds real application; lower verified cap wins.

Owner/authority: Brad scopes operational fix; assistant later implements authorised path. Count fixtures here are tests only.

Verify before/after: 8,000 and 5,000 pass local ceiling only; 8,001/5,001 fail including symbols/whitespace. Lower cap fails; unknown provider cap holds application. Exact HTML/TXT endings match. Before: four over-limit route cases fail; after: each refuses completion with precise reason and no truncation.

Affected outputs/dependencies: Account and each Project, companion exports and later application.

## F06: Failed commit leaves an unconfirmed revision visible on the same connection

Priority/type: High. Newly reproduced injected failure.

Evidence: server.py:39-49 Store.save; FAILURE_CASES.json save.commit-failure.

Reproduce: Use a temporary neutral Store. Wrap its database commit to raise sqlite3.OperationalError after the insert. Save raises, same connection record() reads revision 1/unconfirmed content, separate connection reads durable revision 0. Closing without commit preserves original durable record.

Expected versus actual and effect: Failed save should leave current reads at last confirmed durable revision. Current method has no rollback handling and mutates incoming revision before commit. This is injected failure evidence, not a real disk incident.

Smallest required fix: Use one transaction with rollback on failure and return success only after commit. Build the next revision in a copy so a failed attempt does not advance caller state. Keep existing lock/conflict retention. No database migration needed.

Owner/authority: Brad authorises a bounded operational save-integrity fix; assistant implements and tests afterwards. Not repaired in this audit.

Verify before/after: Normal save/reopen remains exact. Inject insert failure and commit failure: same connection and reopened durable record both stay at previous revision; no success claim. Then finite retry yields one new confirmed revision, no leaked pending row. Before: same/new connection disagreement reproduces; after: they agree.

Affected outputs/dependencies: All form saves and any later receipt/generation records using Store.save.

## F07: Two supplementary source sections are absent from retention map

Priority/type: Medium. New evidence-map omission.

Evidence: S294 RETENTION_MAP.md; v0.8 sections screen-reference and helper-checks.

Reproduce: Parse actual old guide sections: 24 total. Old retention map has 22 core rows and no row for the two supplementary sections. This audit reads both extra purposes and reconciles their current destinations.

Expected versus actual and effect: Need explicit keep/adapt/non-use disposition for every actual source section. Existing source statement covers core22 only; not proof two purposes were lost from reader guides.

Smallest required fix: Add two documented disposition rows, mapping official-route/reference cautions and preparation checks to current Brad sections. Do not copy old images or claim new screen tests.

Owner/authority: Assistant after Brad agrees documentation-only corrections. Existing source files remain unchanged now.

Verify before/after: Derive section set from the exact source edition, including supplemental sections; all24 have justified dispositions. A newly added unlisted section must make coverage fail.

Affected outputs/dependencies: Retention/checking evidence only; no new guide feature required.

## F08: Prepared candidate is described as current form contents

Priority/type: Medium. New source-status wording mismatch.

Evidence: Brad_Claude_setup_v0.1_Review.html#permission and #start.

Reproduce: Read “The form currently holds” alongside the guide statement that candidate revision0 was not entered/reopened through the normal form.

Expected versus actual and effect: Need prepared versus persisted state distinguished. Actual sentence implies current form contents without that evidence.

Smallest required fix: In a separately versioned correction say “The prepared form answer says…” and retain the restriction hold. Recheck both reader roles and outcome record.

Owner/authority: Assistant after documentation correction approval; Brad reviews exact new version.

Verify before/after: Before: audit finds persisted-state claim without saved evidence. After: wording names the prepared candidate and continues to say normal entry/save/reopen not run.

Affected outputs/dependencies: Brad guide permission paragraph and source-state accuracy.

## F09: One existing download test cannot produce PNG in this interpreter

Priority/type: Medium. Fresh environment/test failure.

Evidence: test_download_permissions.py:52-58; PNG export converter error in EXISTING_TESTS.log.

Reproduce: Run the three named existing test modules using current python3. 37 tests:36 pass,1 fails HTTP400 because local Pillow converter is missing. Two separate retry tests pass.

Expected versus actual and effect: Permission test also requires export conversion. Actual environment prevents expected PNG response, so it is not clean evidence of a permission regression. No missing dependency was installed.

Smallest required fix: First identify the project-supported existing Python/runtime with the converter and rerun the same test there. If no supported converter exists, Brad/IT must scope dependency setup; keep permission assertions distinguishable from converter availability.

Owner/authority: Brad/IT chooses permitted runtime/setup; assistant reruns after authority/availability.

Verify before/after: Same test returns200 with actual PNG when converter is available; denied-permission branches still hold before conversion. Preserve first failure. Do not count a skipped converter as a passed export.

Affected outputs/dependencies: PNG export/test environment; independent of guide print support.

## F10: Prompt behaviour, full route and selected-account usability remain unproved

Priority/type: High gate. Unavailable tests and real authority prerequisites.

Evidence: PROMPT_INVENTORY.json; OPENING.json; current acceptance/receipt records.

Reproduce: 39 purposes have source/contract normal/failure fixtures; no permitted isolated text-model tool exists. Normal guide open queued, direct Codex UI denied. Exact guide acceptance pending; no actual receipt/bridge.

Expected versus actual and effect: Need actual responses/rendered interactions/normal full-flow/native results at their respective levels. Source equality, same-assistant prose or assistant oracle cannot stand in for them.

Smallest required fix: No software repair inferred. Brad reviews exact content; provide only already-permitted supported viewing/model-test route when available. Then execute dependent tests with genuine sources/permissions, without bypass or a new unapproved service.

Owner/authority: Brad for content/authority; assistant for permitted tests; intended reader for participant trial; account owner/IT for live scope if later requested.

Verify before/after: Normal/failure transcripts for each purpose with checking record separate; clicked guide navigation/keyboard/zoom/narrow; every normally exported page; reader trial; separately authorised native account save/reopen. Until then keep cases BLOCKED/NOT RUN.

Affected outputs/dependencies: Release confidence, provider fit and complete-flow claims, not evidence of an observed prompt defect.

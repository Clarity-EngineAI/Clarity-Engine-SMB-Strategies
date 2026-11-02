# Clarity Engine | First correction evidence

CE-FIRSTFIX-242 v0.1 Review. CE-S242-FIRSTFIX-20261024-b4d7. 24 October 2026, Pacific/Auckland. Local correction authority confirmed by Brad in D-FORMFIX-242-b4d7; result acceptance is not inferred. Existing approvals remain valid within their scope.

## Source and preservation

Starting source matched every S241 fingerprint. Only `web/app.js`, `model.py` and `server.py` changed; two new test files were added beside the existing tests. No questionnaire, output renderer, instruction template, original recovery, installed copy or active user record was changed. Unrelated fingerprinted files remain byte-identical. The additive source-only patch, exact three-file before/after hashes and new test sources are in `02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/revisions/CE-S242-FIRSTFIX-20261024-b4d7/`. A separate clean copy accepted the patch and matched final bytes. This requires the exact baseline and does not recover the complete application or private records.

## How the three parts work

**F01:** Ordinary managed and assigned editing now increments a local edit counter. Save sends an immutable snapshot and remembers that counter. If a reply arrives after further edits, it advances the confirmed revision without replacing the newer draft. The draft stays dirty; the person saves it separately. A successful unchanged save accepts the server's normalised record. Replacement intent is retained when a first target is still being typed during save; instruction previews/source checks are invalidated as before. No autosave or automatic merge was introduced. Offline/rejected/conflicting requests preserve the latest draft and original revision.

**F02:** One `model.check_restrictions` check now rejects unknown, declined, deferred and conflicting information-limit states, or any retained limit text, before general permitted output/use. Sharing, recipient downloads and instruction preparation use the same check through their existing gates. The existing absent or blank answered/unanswered no-extra-limits case still works. Current terms, separate notes/sharing choices, current preparation authority, authentication and CSRF checks remain in force. Private record/history/recovery routes remain available. No new access is granted.

**F03:** Assignment creation uses the permitted answer projection, not raw historical answers. Inactive/unavailable selected background fields reject the creation with labels and an explanation; no partial assignment is created. An existing view intersects its stored snapshot with current eligible field IDs. It neither rewrites the snapshot nor adds newer text/fields. If the parent becomes active again, the originally shared text and original source revision return, not newer unapproved text. A separate reshare would be a deliberate action. Old downloaded copies cannot be recalled. This is a read filter, not migration or deletion.

## Executed evidence

- Complete affected/current Python suite: 110 executions PASS using the existing bundled Python, including four new tests in `test_first_corrections.py`. Existing current/legacy import, recovery, history, scope, revocation, collaboration, download and exact instruction wording tests pass.
- New production save/dirty-handler harness: 14 checks PASS in `test_save_concurrency.cjs`. Includes same/other text field, clearing, status, added/repeated rows, two saves, repeated submission, changed-back values, four failure classes and first-target edits. Running the same acceptance harness against the preserved S241 handler fails on retained later words, as expected.
- Existing production question-retention harness: eight checks PASS. JavaScript syntax PASS.
- New permission tests exercise four ambiguous states with blank and retained limit text across report/findings/export/diagram/instruction/shared context and assignment paths, before payload builders. Recipient returns are held without losing private answers. Blank answered/unanswered/absent limits still permit the existing use. Earlier saved revisions remain exact.
- All eleven ordinary question predicates: 77 active/nonmatching/special-state combinations, plus whole-business expansion. Stored hidden answers retained; new assigned context never reads them while inactive. Existing snapshot text/version and scopes remain exact.
- Neutral CUA browser: a four-second server-side test delay on one save, with typing after the request began; latest text remains Unsaved changes, second save/reopen exact. Owner and staff save/reopen pass. Unknown limits hold report preparation with zero SVG panels; inactive-source creation is rejected and the assignment count remains two. Source seed, first sent snapshot and later words each remain separate revisions.
- 390×844 responsive check: no page overflow; F07 hidden main status remains unchanged and open. No claim of a whole new accessibility pass.

Protected local-evidence contains raw service routes/database, request-delay marker, logs, exact browser observations, screenshot and history checks. None is included in routine saving. The neutral handler's four-second wait is a test-only subclass; no production delay route, network setting or security-control change was added. Audit-owned service stopped and three tabs closed. User services/tabs untouched.

Harness corrections: initial focused invocation used the project root instead of source folder and failed to import; rerun passed. The browser binding was reinitialised after its tool reset. A UI wait expired before the deliberate save delay finished; a fresh DOM observation then showed the correct unsaved state, followed by exact second-save/reopen. These are recorded as harness issues, not product faults.

## Remaining work and limits

F04–F14 remain open, with fault/proposal evidence levels preserved. The S241 investigation is not rewritten or promoted to acceptance. No full new whole-form review, screen-reader/participant/physical-phone/true-zoom/live-account/private recovery check occurred. Current browser/source snapshots do not establish the version loaded in Brad's pre-existing tab or running service; those were intentionally untouched.

The full next prompt maps every finding, rechecks the corrected three where relevant, and progresses remaining work by exact bounded groups. Brad's current “just those three” instruction is not blanket authority for the remaining changes. The next proposed group is correctness of linked people, blank statuses and located validation, with concrete preservation/acceptance checks before a decision. Broader restructuring/export design/archive work stays later.

A small existing-architecture correction was sufficient. No dependency, framework, installation, agent, new skill, monitoring or schedule. Security-review skill used for input/use gates; no irrelevant checklist-driven system changes.

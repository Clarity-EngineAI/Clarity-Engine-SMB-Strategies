# Clarity Engine local permission correction evidence

Internal record. CE-PERMISSIONFIX-145 v1.0 Review. Session CE-S145-PERMISSIONFIX-20261014-b6e3. 14 October 2026, Pacific/Auckland. Authority: Brad Friis. Location: this revision folder. Purpose: implement and verify the bounded S144 R04/R05 scope while preserving private records and recovery.

## Authority and implementation

[Decision D-FIX-145-b6e3](DECISION.md) records the current direct approval. The S144 [route map and acceptance criteria](../CE-S144-PERMISSIONS-20261014-9c2f/BACKGROUND_REVIEW.md) are the scope. Implementation is authorised locally with invented records. Revised application/result remain Review; this approval does not approve real-client use, exact wording, manual handling, master standards, settings, installation or hosted work.

Changed application files: [server.py](../../server.py), [test_app.py](../../test_app.py). No dependency, schema, migration or new feature.

App.check_sharing validates the applicable terms, checks explicit agreement against the current policy/terms fingerprint, requires notes and sharing Yes, and holds both recorded answer limits and handling-term limits. App.visible calls it once for the source and applies the same decision to context, source_revision and copied workflow collections, including previously saved workflow corrections. All session/record/save responses use this visibility function. Invalid source terms also hold visibility. This does not erase stored content.

/api/returns uses the same check for the respondent and their assignment terms before serialising answers. Denial has only an error, never a record. Invalid applicable terms produce a validation error with no answers. Respondent agreement is separate from source agreement. Revoking an access link continues to deny existing respondent sessions; the earlier managed archival-return rule is preserved when respondent sharing remains current. This is distinct from withdrawing sharing.

Managed private /api/record, /api/history, /api/conflict, /api/import, /api/restore and /api/backup retain existing access rules. Source-dependent owner workflow writes retain their existing hold. There is no blanket sharing gate on managed recovery. Current-answer JSON remains partial recovery; the full SQLite test is separate and is not a new product backup feature.

## Verification

[CHECKS.json](CHECKS.json) summarises the final evidence. The preserved original server fails three new test cases, with nine failure assertions including subtests. The same cases pass with the correction. Seven new test methods are retained in test_app.py; all 25 application cases and the complete 66-case application/privacy/opening/output regression suite pass. Tests use temporary invented databases and ephemeral loopback services. Policy mutation is restored in finally; assignment-term changes exist only in temporary fixtures.

Checked source holds across session/record/save, context labels/editability/source revision, unsaved copied workflows and saved corrections. Withdrawal, missing choices, explicit refusal, answer limits and current accepted term limits hold; removing term limits requires agreement to the resulting current terms. Re-agreement restores only frozen selected context/workflow scope, preserving private corrections and excluding new/unselected source work and private canaries.

Respondent policy and assignment-term changes hold returns until current agreement. Current agreement cannot override assignment restrictions. Notes/sharing No or unanswered and recorded restrictions hold without answer canaries. Respondent and owner records stay separate. Revocation, staff diagram denial, owner download enablement and workflow scope regressions pass.

Managed reports/findings (HTML/JSON/PDF) and diagrams (text/SVG/PNG/PDF/ZIP) were exercised on current and stale source agreement. PDF/PNG successes were additionally confirmed with actual output bytes in the existing bundled runtime. System Python lacks ReportLab/Pillow and returns existing unavailable-output errors; nothing was installed. Permission checks deny stale-source requests before export conversion. Existing test HTTP response/socket ResourceWarnings remain in local logs; no assertion failed. This is test-harness cleanup debt, not a demonstrated record-loss result.

Private history and owner conflicts remain available under stale source agreement; staff conflicts cannot overwrite owner answers. Partial current-answer export excludes respondent data. A complete temporary SQLite backup was compared across populated revisions, acceptances, settings, assignments, returns and conflicts, then reopened and checked. Import/restore preserve answers and reset permission choices; private respondent answers remain intact. No real database was opened through the API, copied for testing or migrated.

A focused in-app browser check opened the temporary staff assignment while source terms were stale. The terms/agreement controls remained available, the private saved staff statement was visible on its question page and shared source context was absent; refresh retained the accessible opening. The rendered question page was inspected. This is one desktop state, not a participant or full accessibility/mobile/browser-matrix trial. No policy wording change or approval is claimed.

The previous 103-file protected set and this session's 104-file set differ only in server.py/test_app.py. Original runtime databases/access keys, static interface, policy/model/output code and earlier evidence remain unchanged. Before copies and raw logs stay local. Temporary services stopped and temporary records were removed by their harnesses. Existing running review services were not restarted or their tabs refreshed. Corrected code is on disk and in newly started test processes; a normal existing-service restart is still needed to load it there. Responses cannot recall already loaded information, screenshots or downloaded copies.

## Limits and next task

Brad reviews the tested local R04/R05 result and the unresolved S143 client-handling evidence before any separate real-client decision. Read the S143 readiness/background records for actual device encryption, storage access, per-client paths, attribution, return, retention, rights, incident handling and off-device recovery gaps. Do not infer those controls from invented tests. Separate real-client release remains NOT CONFIRMED. No new client chooser, identity fields, automation, deletion, sending, spending, access expansion, recording or AI processing.

Routine saving covers only the named reusable code/docs. Private originals/runtime, raw evidence, three navigation histories, binaries and unrelated mixed backlog remain local. GitHub App installation inventory was inaccessible; this limitation is recorded without assuming it is empty. The checked private repository has no active local hooks, repository hooks, workflows or deployments. Exact save and fresh restore coverage belongs in SAVE_RECEIPT.md.

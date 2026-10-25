# Clarity Engine | Three local source corrections

CE-FIRSTFIX-242 v0.1 Review. D-FORMFIX-242-b4d7 authorises F01/F02/F03 only. Source-only package for the exact recorded S241 baseline. No database, access key, recovery archive, artwork, font or complete application is included.

source.patch changes web/app.js, model.py and server.py. Verify BEFORE.json against the intended local source before applying anything. AFTER.json identifies the corrected three files. The two new test sources are copied separately. PACKAGE_IDENTITY.json fingerprints this package. A clean preserved copy passed git apply --check/apply and matched all result bytes. No installed-copy change or automatic migration is authorised by this package.

New acceptance checks: test_first_corrections.py (four neutral HTTP tests, including 77 condition combinations), test_save_concurrency.cjs (14 production-handler cases). Run only against a complete permitted local source with its existing tests/templates. Current full Python regression: 110 executions PASS; existing question-retention harness: eight checks PASS. Real delayed neutral browser save/reopen, owner/staff paths and permission/context holds checked. See the linked review for evidence and residual limits.

Review records: 00_Governance/Reviews/CE-S242-FIRSTFIX-20261024-b4d7/. Original S241 findings remain preserved. Remaining eleven findings and wider changes are not implemented by this package. A scoped private source save is not full app/private recovery.

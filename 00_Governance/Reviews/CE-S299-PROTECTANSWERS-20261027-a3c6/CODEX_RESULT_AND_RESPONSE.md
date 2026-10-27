# Step 2 Codex check: result and Claude's response

27 October 2026 Pacific/Auckland. CE-S299-PROTECTANSWERS-20261027-a3c6. Status: APPROVED. Brad approved step 2 in chat on 27 October 2026: "I approve step 2". D-STEP2-APPROVED-299-a3c6 covers the F06 and F01 local repairs only.

In plain words: Codex passed both repairs. Its two fails are gaps in the paperwork, not faults in the form. One is now explained. The other cannot be rebuilt, so the record has been corrected to say only what was proved.

## Codex result (passed on by Brad in chat, 27 October 2026)

- PASS: current tests, 139 run, 134 pass. The 5 failures are the missing PDF and picture tools (Pillow, ReportLab, pypdf), as in `AFTER_FIX_TESTS.txt`.
- PASS: F06 failed saves roll back; callers are safe.
- PASS: F01 only the answered "No extra limits" tick lets work go ahead; 23 extra cases held, saved answers unchanged.
- PASS: permission routes; no bypass found.
- PASS: sample-data safety.
- FAIL 1: `BEFORE_FIX_TESTS.txt` holds only the 12 new tests, so it does not prove the earlier claim that the full set had "the same 5 failures before and after".
- FAIL 2: pre-repair test files were not kept, and `test_app.py` line 148 has an `instruction_setup` helper change whose date Codex could not establish.
- Not checked by Codex: browser tests, and clicking the new tick.

## Response to FAIL 1: claim withdrawn

Codex is right. No full-suite run was captured before the repair.

A rebuild was tried on 27 October 2026 in a scratch copy: today's test files run against the three preserved original code files (hashes match the originals). It is not usable as "before" evidence. The original code rejects the new tick field that today's test samples carry, so almost every test stops at setup ("This question is outside the assigned form"). Output kept in `BEFORE_FULL_SUITE_ATTEMPT.txt`.

A true before run needs the pre-repair test files, which were not kept. So the claim is withdrawn. What stands:

- New tests: 6 of 12 failed before the repair, 12 of 12 pass after (`BEFORE_FIX_TESTS.txt`, `AFTER_FIX_TESTS.txt`).
- Full set after the repair: 139 run, 134 pass, 5 fail from missing PDF and picture tools (F09). Codex reproduced this.
- Full set before the repair: not recorded.

Lesson for later steps: save the full-suite output before changing any code, and keep a copy of every test file that will be edited.

## Response to FAIL 2: the helper change is older than step 2

The `instruction_setup` line in `test_app.py` (line 148, the `save` helper) was added by S236 on 23 October 2026, four days before step 2.

Evidence: the S236 change file `00_Governance/Reviews/CE-S236-LOCALBUILD-20261023-d8f1/local-evidence/restore-final/02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/revisions/CE-S236-INSTRUCTIONS-20261023-d8f1/SOURCE_CHANGES.patch` adds the same line inside its `test_app.py` section (from line 369 of that file). The S236 copy at `.../local-evidence/patch-application/02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/test_app.py` line 148 already has it.

So step 2 did not make that change. It is one of the earlier local changes that already make the saved branch copy older than this computer's copy, which is why form code stays local-only.

Still not proved: that step 2 changed nothing else in the test files apart from adding ticks. Codex's read found nothing else.

## Recommendation for Brad

Approve step 2 on what is proved: both repairs pass Codex's check, and the after-repair test results are reproduced. The missing before-run is a record gap, now stated plainly.

Approval covers the F06 and F01 local repairs only. Browser tests and seeing the tick in a browser carry into step 3. Guide acceptance, other form changes, client release and publication still wait.

Step 3 wording fix and blank-form terms: resume Clarity Engine from 00_Governance/NEXT_SESSION.md.

In plain words: Codex checked step 3. One sentence promises something the form does not do. Fix it, then settle the blank-form terms.

Model: Sonnet on the Mac (Claude Sonnet 5.5, medium reasoning).
Folder: /Users/admin/Developer/____Clarity Engine Business Setup
Manifest v4.20 REVIEW. Task: CE-S300-SOLOOWNER-20261027-b7e2 (step 3 of 6), continuing.

Read first, in order:
1. `00_Governance/Reviews/CE-S300-SOLOOWNER-20261027-b7e2/CODEX_RESULT.md`
2. `00_Governance/Reviews/CE-S300-SOLOOWNER-20261027-b7e2/REVIEW.md` (Finding 1)
3. `00_Governance/NEXT_SESSION.md` (top entry only)

Jobs, in order:
1. Fix CE-Q05-08 (`full-questions.json` line 343 in `02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/`). Change "You will be asked about each step one at a time." to "Describe the steps in order. Add one step at a time." Add a test to `test_solo_owner.py` that the old promise is gone. Run the full Python set (expect 144) and save the result in the review folder. Keep the originals copy as it is.
2. Say whether you agree with Codex that step 3 then passes. Recommend approve or not. Brad approves.
3. Finding 1: give Brad ONE recommendation. Copy the sample record's CE-S139 handling terms into a new blank record, then switch `OPEN_FORM.command` (to `--mode blank`) and `web/reopen.js` (port 8772 to 8773) together. Wording of the terms is privacy wording: Brad must confirm it before you write it. Until he does, leave both files on the sample.
4. Use the saved-record procedure in `00_Governance/CE-130_ROUTINE_SAVING_POLICY.md` on a `claude/` branch with explicit paths. The review records from this session are written but not committed. Form code stays local-only.
5. Close out. Write the step 4 prompt (guides) only after Brad approves step 3. Then stop.

Rules: do not touch the guides or form-to-guide wiring. Claude writes shared records directly (D-ROLES-298-dfe8). Check `.git/clarity-engine-save.lock` before writing. Make commands short, one job each; long chained commands were turned down earlier. Plain NZ English, no em dashes or emojis. Start updates with Done / Next / Decision needed.

Not tested so far: four browser tests that need access-link config; no real owner has used the reworded form.

Approval gate: step 3 stays Review until Brad approves. That does not cover privacy terms wording, guides, client release or publication.

Recommended next-session model: Claude Sonnet 5.5.
Reasoning level: medium.
Reason: one small wording fix, a test and a recommendation.

# CLARITY ENGINE - MASTER BUILD MANIFEST

## Second repeat owner trial done; view confusion fixes F18 to F20 next

28 October 2026 Pacific/Auckland. CE-S303-RELEASE-20261027-f1a3. Manifest v4.36. Status REVIEW. Changed: RELEASE_CHECK.md section "Second repeat owner trial". No code changed. Brad ran steps 2 to 5 on his Mac: step 2 (F3, F6, F15 to F17), step 4 (F2) and step 5 worked; step 5 first failed because the owner link was opened in the same browser (F20). Step 3 (F1) not run. New: F18 owner boxes do not take Brad's answers (unexplained), F19 Brad's and client views look alike, F20 silent sign-out. Not approved: F1 to F20, release, client-run delivery, account instruction text, publication. B1, B2, T7 wait for Brad. Next: Brad confirms the recommended path, then fix F19, F20, explain F18, test F1. Checkpoint: `00_Governance/Sessions/Checkpoints/2026-10-28-303-f1a3_SECOND_REPEAT_TRIAL_DONE.md`. Prompt: `00_Governance/Sessions/Prompts/2026-10-28-303-f1a3_FIX_VIEW_CONFUSION.md`.

## Small owner trial fixes F4 to F17 made; Brad repeats the owner part next

28 October 2026 Pacific/Auckland. CE-S303-RELEASE-20261027-f1a3. Manifest v4.35. Status REVIEW. Changed: discovery form `web/app.js`, `web/index.html`, `web/style.css`, `server.py` (one message), `START_HERE.html`, `test_save_feedback.cjs` (one expected text); RELEASE_CHECK.md section "Small fixes made". F4 to F17 fixed or checked (F14 needed no change). Checks: 151 Python OK, 16 save, 8 retention, browser on a throwaway copy. Not tested: phone width, screen reader, save feedback browser test, the owner part on Brad's Mac. Not approved: F1 to F17, release, client-run delivery, account instruction text, publication. B1, B2, T7 wait for Brad. Next: Brad repeats the owner part from step 2. Checkpoint: `00_Governance/Sessions/Checkpoints/2026-10-28-303-f1a3_SMALL_FIXES_MADE.md`. Prompt: `00_Governance/Sessions/Prompts/2026-10-28-303-f1a3_REPEAT_OWNER_FROM_STEP2.md`.

## Repeat owner trial stopped at step 2; small fixes F4 to F17 next

28 October 2026 Pacific/Auckland. CE-S303-RELEASE-20261027-f1a3. Manifest v4.34. Status REVIEW. Changed: RELEASE_CHECK.md only (section "Repeat owner trial"). Found: setup survives a save in the same tab; "Create assigned view" fails on blank terms (F6); new F15 to F17. Not tested: F3 server check, F1, F2, reading returned answers. Decision: Brad confirmed stop, fix F4 to F17 (F6 first) in a new session, then repeat from step 2. Not approved: F1 to F3, release, client-run delivery, account instruction text, publication. Next: Claude fixes F4 to F17. Checkpoint: `00_Governance/Sessions/Checkpoints/2026-10-28-303-f1a3_REPEAT_TRIAL_STOPPED.md`.

## Owner trial fixes F1 to F3 made; Brad repeats the owner part next

27 October 2026 Pacific/Auckland. CE-S303-RELEASE-20261027-f1a3. Manifest v4.33. Status REVIEW. Changed: `02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/web/app.js` (F1 limits warning and errors beside buttons, F2 finished message, F3 setup version), `test_save_concurrency.cjs` (set-up plus 2 checks), RELEASE_CHECK.md (section "Fixes after the real owner trial"). Checks: 151 Python OK, 16 save checks, 8 retention checks. Not tested: the fixes in a browser. Not approved: the fixes, release, client-run delivery, account instruction text, publication. Next: Brad repeats the owner part. Checkpoint: `00_Governance/Sessions/Checkpoints/2026-10-27-303-f1a3_OWNER_FIXES_MADE.md`.

## Real owner trial part 1 done; fixes needed before release

27 October 2026 Pacific/Auckland. CE-S303-RELEASE-20261027-f1a3. Manifest v4.32. Status REVIEW. Changed: RELEASE_CHECK.md only (new section). Brad ran a real owner trial: 3 blocking findings (F1 limits box blocks sharing silently, F2 owner dead end, F3 setup breaks after a save), 11 small fixes, 3 bigger decisions. Not tested: Brad reading the owner's answers. Not approved: release, client-run delivery, account instruction text, publication. Next: Claude fixes F1 to F3. Record: `00_Governance/Reviews/CE-S303-RELEASE-20261027-f1a3/RELEASE_CHECK.md`. Checkpoint: `00_Governance/Sessions/Checkpoints/2026-10-27-303-f1a3_OWNER_TRIAL_PART1.md`.

## Remaining release checks run; owner trial recommended

27 October 2026 Pacific/Auckland. CE-S303-RELEASE-20261027-f1a3. Manifest v4.31. Status REVIEW. Start page checked in a browser and at 375 px; labels match `web/app.js`. Not run: screen reader, beginner read, real owner, client link repeat. No file other than RELEASE_CHECK.md changed in the form. Not approved: release, client-run delivery, publication. Next: Brad confirms the owner trial. Record: `00_Governance/Reviews/CE-S303-RELEASE-20261027-f1a3/RELEASE_CHECK.md`. Checkpoint: `00_Governance/Sessions/Checkpoints/2026-10-27-303-f1a3_RELEASE_CHECKS_DONE.md`.

## B1 and B2 closed for Mac-only use; remaining release checks next

27 October 2026 Pacific/Auckland. CE-S303-RELEASE-20261027-f1a3. Manifest v4.30. Status REVIEW. Changed: START_HERE.html wording, RELEASE_CHECK.md. Record: `00_Governance/Reviews/CE-S303-RELEASE-20261027-f1a3/RELEASE_CHECK.md`.

- Done: Brad approved the start page fix (D-BLOCKERFIX-APPROVED-303-f1a3). B1, B2 and B3 are closed. Codex: 3 PASS, 1 FAIL, fixed. 151 tests OK.
- Not run: start page in a browser and at phone width, screen reader, beginner read, real owner, client link route.
- Not approved: release check result, account instruction text, client release, publication, client-run delivery. IP plan in review on branch `claude/magical-wu-ae9b18`.

One next action: Claude runs the remaining checks and gives Brad one release recommendation. Prompt: `00_Governance/Sessions/Prompts/2026-10-27-303-f1a3_REMAINING_RELEASE_CHECKS.md`. Checkpoint: `00_Governance/Sessions/Checkpoints/2026-10-27-303-f1a3_BLOCKERS_CLOSED.md`.

Recommended next-session model: Claude Sonnet 5.5.
Reasoning level: medium.
Reason: run small checks and write a recommendation.

Remaining release checks: resume Clarity Engine from 00_Governance/NEXT_SESSION.md.

## Preserved earlier records
## Release blockers B1 and B2 fixed for Mac-only use (REVIEW)

27 October 2026 Pacific/Auckland. Manifest v4.29. CE-S303-RELEASE-20261027-f1a3, status REVIEW. Decision D-DELIVERY-303-f1a3 (Brad: "get it working on my mac to start with, iron out all the bugs"; fix plan: "Yes, go."). Changed: form folder `SET_UP_PYTHON.command` (new), three launchers, `outputs.py` `_fonts()`, `.gitignore`, `START_HERE.html`; `11_Training_and_Adoption/User_Guide/discovery-form.md`; `WHERE-WE-ARE.md`; `DELIVERY_DECISION.md` and `RELEASE_CHECK.md` in the S303 review folder. Checks: 151 Python tests OK with `.venv`; Node 8 and 14 passed; owner view on throwaway copy shows no admin heading or handling-terms link. Not run: start page phone width, screen reader, beginner read, real owner. IP plan on branch `claude/magical-wu-ae9b18`, Review. Next: Codex checks the fix, Brad approves. Record: `00_Governance/Reviews/CE-S303-RELEASE-20261027-f1a3/RELEASE_CHECK.md`.

Recommended next-session model: Claude Sonnet 5.5. Reasoning level: medium. Reason: assess a check and record an approval.

## Preserved earlier records

## Step 6 release check run: not ready, three blockers (REVIEW)

27 October 2026 Pacific/Auckland. Manifest v4.28. CE-S303-RELEASE-20261027-f1a3, status REVIEW. Brad agreed the check list in chat ("Agreed, run the release check list."). Passed: 151 Python tests (launcher Python), Node retention 8 and concurrency 14, blank start, 0 facilitator, guide searches and 217 links, reply style save and reload, 375 px width, secrets scan. Blockers: B1 owner sees Brad admin view and handling-terms edit link; B2 form depends on S232 files three folders up and Codex Python; B3 form code untracked (0 files in git); then saved on Brad's yes, commit `30dde143`, 68 files, `.local/`, revisions and Tests left out. Changed: `test_save_concurrency.cjs` (harness fix, original in `revisions/CE-S303-RELEASE-20261027-f1a3/originals/`), `WHERE-WE-ARE.md`, this record set. Next: Brad's delivery decision. Record: `00_Governance/Reviews/CE-S303-RELEASE-20261027-f1a3/RELEASE_CHECK.md`.

Recommended next-session model: Claude Opus 5.5. Reasoning level: high. Reason: a delivery design choice with privacy effects across several files.

## Preserved earlier records

## Step 5 APPROVED; step 6 release check next

27 October 2026 Pacific/Auckland. Manifest v4.27. CE-S302-CONNECT-20261027-e5a9: step 5 APPROVED. Brad in chat: "I approve step 5" (D-STEP5-APPROVED-302-e5a9), after Codex five PASS (151 tests OK). Covers the form's reply.style and reply.tried questions, the Instruction setup line and two guide lines. Open: save concurrency Node test fails on the original too, cause unknown. Not run: screen reader, beginner read, real owner. Not approved: account instruction text, release, publication. Record: `00_Governance/Reviews/CE-S302-CONNECT-20261027-e5a9/CODEX_RESULT_AND_APPROVAL.md`. Next: step 6, release check. Checkpoint: `00_Governance/Sessions/Checkpoints/2026-10-27-302-e5a9_STEP5_APPROVED.md`. Prompt: `00_Governance/Sessions/Prompts/2026-10-27-302-e5a9_STEP6_RELEASE_CHECK.md`.

Recommended next-session model: Claude Opus 5.5. Reasoning level: high. Reason: a release check weighs several risks across the whole build.

## Preserved earlier records

## Step 5 built: form saves the reply style (REVIEW)

27 October 2026 Pacific/Auckland. Manifest v4.26. CE-S302-CONNECT-20261027-e5a9, status REVIEW. Brad agreed the plan in chat ("Yes, build step 5 as planned."). Form (local-only): new reply.style and reply.tried questions in Experience with AI; Instruction setup shows the saved style. Guide pair 0.2: two lines changed with reason recorded. Tests 145 before, 151 after, OK; browser save and reopen seen on a throwaway copy. Save concurrency Node test fails on the original too (not fixed). Not run: screen reader, beginner, real owner. Not approved: step 5, account text, release, publication. Review: `00_Governance/Reviews/CE-S302-CONNECT-20261027-e5a9/REVIEW.md`. Next: Codex checks, then Brad approves. Checkpoint: `00_Governance/Sessions/Checkpoints/2026-10-27-302-e5a9_STEP5_BUILT.md`. Prompt: `00_Governance/Sessions/Prompts/2026-10-27-302-e5a9_STEP5_CHECK.md`.

Recommended next-session model: Claude Sonnet 5.5. Reasoning level: medium. Reason: assess a check and record an approval.

## Step 4 accepted; step 5 next

27 October 2026 Pacific/Auckland. Manifest v4.25. CE-S301-GUIDES-20261027-c4f1: step 4 APPROVED. Brad in chat: "I accept guide pair 0.2." (D-STEP4-ACCEPTED-301-c4f1), covering pair 0.2 guide content at commit `3708c5b7`. Codex checks: first five PASS; recheck seven PASS, two FAIL, fixed. Not run: screen reader, beginner, real owner, account route. Not approved: step 5, account text changes, release, publication. Next: step 5 connect form to guides, `00_Governance/Sessions/Prompts/2026-10-27-301-c4f1_STEP5_CONNECT.md`; checkpoint `00_Governance/Sessions/Checkpoints/2026-10-27-301-c4f1_STEP4_ACCEPTED.md`.

Recommended next-session model: Claude Opus 5.5. Reasoning level: high. Reason: form and guide wiring across several files.

## Step 4 guides: Codex recheck fixed (REVIEW)

27 October 2026 Pacific/Auckland. Manifest v4.24. CE-S301-GUIDES-20261027-c4f1, status REVIEW. Codex recheck (`00_Governance/Reviews/CE-S301-GUIDES-20261027-c4f1/CODEX_RECHECK.md`): seven PASS, two FAIL. Three slips fixed with source wording in client section 4 (two samples) and Brad section 12 (link label); response `00_Governance/Reviews/CE-S301-GUIDES-20261027-c4f1/CLAUDE_RECHECK_RESPONSE.md`. After fixes: 214 links, 0 broken; 0 em dashes. Not run: screen reader, beginner, real owner, account route. Approval needed: Brad accepts pair 0.2. Next: `00_Governance/Sessions/Prompts/2026-10-27-301-c4f1_BRAD_ACCEPT.md`; checkpoint `00_Governance/Sessions/Checkpoints/2026-10-27-301-c4f1_RECHECK_FIXED.md`. Acceptance does not approve step 5, account text changes, release or publication.

Recommended next-session model: Claude Sonnet 5.5. Reasoning level: medium. Reason: record an approval and close a step.

## Step 4 guides: reply-style additions (REVIEW)

27 October 2026 Pacific/Auckland. Manifest v4.23. CE-S301-GUIDES-20261027-c4f1, status REVIEW. Codex first check (`00_Governance/Reviews/CE-S301-GUIDES-20261027-c4f1/CODEX_RESULT.md`): five PASS, before Brad's additions. Additions built in pair 0.2: client section 4 samples, new client section 5 "Change your reply style" (old 5 to 18 now 6 to 19), Brad sections 6 and 8, setup record style line, RETENTION_MAP section numbers. Checks in pair `REVIEW.md`. Not run: screen reader, beginner, real owner, account route, Codex recheck. Next: Brad review and Codex recheck, `00_Governance/Sessions/Prompts/2026-10-27-301-c4f1_STEP4_RECHECK.md`; checkpoint `00_Governance/Sessions/Checkpoints/2026-10-27-301-c4f1_STYLE_ADDITIONS.md`. Acceptance does not approve step 5, account text changes, release or publication.

Recommended next-session model: Claude Sonnet 5.5. Reasoning level: medium. Reason: assess a check and record an approval.

## Step 4 guides built (REVIEW)

27 October 2026 Pacific/Auckland. Manifest v4.22. CE-S301-GUIDES-20261027-c4f1, status REVIEW. Guide pair 0.2 at `09_Document_Templates/Review/CE-S258-CHECKLIST-PREP-20261025-d3f8/continuations/2026-10-26-c7d2-full-guide-content/full-pair-v0.2/`: four reply styles (D-STYLEMENU-263-e6c4) and six commands (D-COMMANDMENU-264-f8b2) replace the eight shortcuts; F07 and F08 fixed; pair 0.1 unchanged. Not run: browser look, beginner read, Codex check. Approval needed: Brad accepts pair 0.2 (does not cover step 5, account text changes, release or publication). Next: `00_Governance/Sessions/Prompts/2026-10-27-301-c4f1_STEP4_ACCEPT.md`; checkpoint `00_Governance/Sessions/Checkpoints/2026-10-27-301-c4f1_STEP4_GUIDES.md`. Saved on `claude/step4-guides-301`.

Recommended next-session model: Claude Sonnet 5.5. Reasoning level: medium. Reason: assess a check and record an approval.

## Step 3 closed; step 4 guides next

27 October 2026 Pacific/Auckland. Manifest v4.21. CE-S300-SOLOOWNER-20261027-b7e2: step 3 APPROVED (D-STEP3-APPROVED-300-b7e2) and Codex-checked (five PASS; record wording on `CODEX_FAIL_FIX.md` line 24 corrected). Not run: browser look at blank form, access-link browser tests, owner trial. Form code local-only. Next: step 4 guides, `00_Governance/Sessions/Prompts/2026-10-27-300-b7e2_STEP4_GUIDES.md`; checkpoint `00_Governance/Sessions/Checkpoints/2026-10-27-300-b7e2_STEP3_CLOSE.md`.

Recommended next-session model: Claude Sonnet 5.5. Reasoning level: medium. Reason: guide writing from approved styles.

## Form fit for a solo owner (step 3 of 6)

27 October 2026 Pacific/Auckland. Manifest v4.20 REVIEW. CE-S300-SOLOOWNER-20261027-b7e2, status REVIEW. Step 2 approved earlier (D-STEP2-APPROVED-299-a3c6). Step 3: 30 facilitator lines reworded in `full-questions.json` (local form code), new `test_solo_owner.py`, full set 143 OK, tick box seen in a browser. Held: launcher and Open form button still use the sample record because the blank record has no handling terms (Finding 1, needs Brad). Not run: four browser tests needing access-link config. Next: Codex check, then Brad's approval. Review: `00_Governance/Reviews/CE-S300-SOLOOWNER-20261027-b7e2/REVIEW.md`.

## Protect saved answers (step 2 of 6)

27 October 2026 Pacific/Auckland. Manifest v4.19 REVIEW; context v3.15; scope v0.36. CE-S299-PROTECTANSWERS-20261027-a3c6. Step 2 of 6 APPROVED: Codex check done (repairs PASS, two record gaps answered). Brad approved step 2 in chat on 27 October 2026: "I approve step 2". D-STEP2-APPROVED-299-a3c6 covers the F06 and F01 local repairs only. Response: `00_Governance/Reviews/CE-S299-PROTECTANSWERS-20261027-a3c6/CODEX_RESULT_AND_RESPONSE.md`.

Brad's go in chat on 27 October 2026 authorised the S296 F06 and F01 local repairs, including one new "No extra limits" tick box. Review folder: `00_Governance/Reviews/CE-S299-PROTECTANSWERS-20261027-a3c6/`.

- F06 fixed: a failed save now rolls back, so the form shows the last confirmed version and the caller's copy is not advanced.
- F01 fixed: only the separate "No extra limits" tick, with no written limit, lets outputs and sharing go ahead. Typed "None" and a blank answer now wait.
- Tests: new `test_protect_answers.py` 6 of 12 failed before the fix, 12 of 12 pass after. Full set after the fix: 139 run, 134 pass, 5 fail from missing PDF and picture tools (F09). No full-set run was saved before the fix; the earlier "same 5 before and after" claim is withdrawn (Codex FAIL 1).
- Not tested: browser tests; the tick box has not been seen in a browser. Existing records with a blank limits answer now wait until the owner ticks; nothing migrates them.
- Form code stays local-only: the saved branch copy is older than this computer's copy, so saving it would mix in earlier unchecked changes (unclear inclusion under CE-130). Brad or Codex decides that separately. Originals with SHA-256 are in its `revisions/CE-S299-PROTECTANSWERS-20261027-a3c6/originals/`.

One next action: step 3, form fit for a solo owner, from `00_Governance/Sessions/Prompts/2026-10-27-299-a3c6_STEP3_SOLO_OWNER_FORM.md`. Step 2 approval does not cover guide acceptance, other form changes, client release or publication.

Checkpoint `00_Governance/Sessions/Checkpoints/2026-10-27-299-a3c6_PROTECT_ANSWERS.md`; full prompt `00_Governance/Sessions/Prompts/2026-10-27-299-a3c6_STEP3_SOLO_OWNER_FORM.md`.

Recommended next-session model: Claude Sonnet 5.5.
Reasoning level: medium.
Reason: form wording and flow fixes for a solo owner are standard build work once step 2 is checked.

Form fit for a solo owner (step 3 of 6): resume Clarity Engine from 00_Governance/NEXT_SESSION.md.

## Preserved earlier records

# CLARITY ENGINE - MASTER BUILD MANIFEST

## Clean handover and roles (step 1 of 6)

27 October 2026 Pacific/Auckland. Manifest v4.18 REVIEW; context v3.15; scope v0.36. CE-S298-CLEAN-HANDOVER-20261027-dfe8. Step 1 of 6 COMPLETE.

D-ROLES-298-dfe8 (`00_Governance/Reviews/CE-S298-CLEAN-HANDOVER-20261027-dfe8/ROLE_DECISION.md`): Claude is lead architect, main builder and default saver/shared-record writer, without per-write review; Codex does simple jobs and checks finished steps; Brad approves each finished step. This replaces "Codex sole shared writer/saver" and the per-write review in SHARED_RECORD_AUTHORITY.md, both preserved. AGENTS.md ROLES section added; CE-130 v1.1 allows `claude/` branches.

D-ARCHIVE-298-dfe8: the four start files kept their top entry; older entries moved unchanged to `00_Governance/Archive/2026-10-27_S298/` with hash proof (PASS, all four). One-page map: `WHERE-WE-ARE.md`.

One next action: step 2, protect saved answers (S296 F06 and F01), from `00_Governance/Reviews/CE-S298-CLEAN-HANDOVER-20261027-dfe8/NEXT_PROMPT_STEP2_PROTECT_ANSWERS.md`. Brad's go at the start of that session authorises those two local repairs only. Guide acceptance, form changes, client release and publication still wait.

Checkpoint `00_Governance/Sessions/Checkpoints/2026-10-27-298-dfe8_CLEAN_HANDOVER.md`; full prompt `00_Governance/Sessions/Prompts/2026-10-27-298-dfe8_STEP2_PROTECT_ANSWERS.md`.

Recommended next-session model: Claude Opus 5.5.
Reasoning level: high.
Reason: save-integrity code must be changed without losing any answer.

Protect saved answers (step 2 of 6): resume Clarity Engine from 00_Governance/NEXT_SESSION.md.

## Preserved earlier records

The S297 entry was moved unchanged on 27 October 2026 to `00_Governance/Archive/2026-10-27_S299/PROJECT_MANIFEST_S297_entry.md`. SHA-256: b2c62482ac41a36d5619ac9af05e7b689353439952ce218be28a507c5ec1b9bb. Proof: `00_Governance/Archive/2026-10-27_S299/HASH_PROOF.json`.

Earlier entries were moved unchanged on 27 October 2026 to `00_Governance/Archive/2026-10-27_S298/PROJECT_MANIFEST_before_S297.md` (D-ARCHIVE-298-dfe8). SHA-256 of the moved text: 24454e26ee57ce71d261c7bf77ee4a394ed33dc7e2926b84ea9ffcb26190c8fb. Proof: `00_Governance/Archive/2026-10-27_S298/HASH_PROOF.json`.

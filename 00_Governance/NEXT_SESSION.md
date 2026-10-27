# Next session

In plain words: the owner trial mostly worked, but Brad cannot easily tell his view from the client's, so that gets fixed next.

**Latest (28 October 2026, S303, second repeat owner trial):** Steps 2, 4 and 5 worked (F2, F3, F6, F15 to F17). Step 3 (F1 limit warning) not run. New: F18 owner boxes do not take Brad's answers, F19 views look alike, F20 opening an owner link in the same browser silently signs Brad out. No code changed. Record: `00_Governance/Reviews/CE-S303-RELEASE-20261027-f1a3/RELEASE_CHECK.md` (section "Second repeat owner trial"). Checkpoint: `00_Governance/Sessions/Checkpoints/2026-10-28-303-f1a3_SECOND_REPEAT_TRIAL_DONE.md`. Prompt: `00_Governance/Sessions/Prompts/2026-10-28-303-f1a3_FIX_VIEW_CONFUSION.md`.
Not approved: F1 to F20, release, client-run delivery, account instruction text, publication. B1, B2, T7 wait for Brad. Starts once Brad confirms the recommended path.

Recommended next-session model: Claude Sonnet 5.5.
Reasoning level: medium.
Reason: two small screen changes, one line of wording and a browser check.

Fix view confusion F18 to F20: resume Clarity Engine from 00_Governance/NEXT_SESSION.md.

## Preserved earlier records

In plain words: the small owner trial problems F4 to F17 are fixed and tested on a throwaway copy, so Brad can repeat the owner part from step 2.

**Latest (28 October 2026, S303, small fixes):** Claude fixed F4 to F17 (F14 needed no change). The new view terms now start filled from Brad's own, errors show beside the button and name the empty boxes. Tests: 151 Python OK, 16 save checks, 8 retention checks; seen in a browser on a throwaway copy. Not tested: phone width, screen reader, the owner part on Brad's Mac. Record: `00_Governance/Reviews/CE-S303-RELEASE-20261027-f1a3/RELEASE_CHECK.md` (section "Small fixes made"). Checkpoint: `00_Governance/Sessions/Checkpoints/2026-10-28-303-f1a3_SMALL_FIXES_MADE.md`. Prompt: `00_Governance/Sessions/Prompts/2026-10-28-303-f1a3_REPEAT_OWNER_FROM_STEP2.md`.
Not approved: F1 to F17, release, client-run delivery, account instruction text, publication. B1, B2, T7 wait for Brad.

Recommended next-session model: Claude Sonnet 5.5.
Reasoning level: medium.
Reason: guide a short owner trial and note results.

Repeat owner part from step 2: resume Clarity Engine from 00_Governance/NEXT_SESSION.md.

## Preserved earlier records

In plain words: the repeat owner trial stopped at step 2 because known small problems got in the way, so they get fixed first.

**Latest (28 October 2026, S303, repeat owner trial):** Brad's save no longer wipes a half-done owner view (in the same tab), but "Create assigned view" fails because the terms boxes start blank (F6). New findings F15 to F17. F1, F2 and F3's server check not tested. Brad confirmed: fix F4 to F17 (F6 first) in a new session, then repeat the owner part from step 2. Record: `00_Governance/Reviews/CE-S303-RELEASE-20261027-f1a3/RELEASE_CHECK.md` (section "Repeat owner trial"). Checkpoint: `00_Governance/Sessions/Checkpoints/2026-10-28-303-f1a3_REPEAT_TRIAL_STOPPED.md`. Prompt: `00_Governance/Sessions/Prompts/2026-10-28-303-f1a3_FIX_SMALL_FINDINGS.md`.
Not approved: F1 to F3, release, client-run delivery, account instruction text, publication. B1, B2, T7 wait for Brad.

Recommended next-session model: Claude Sonnet 5.5.
Reasoning level: medium.
Reason: many small, well-described code and wording fixes with tests.

Fix small owner trial findings F4 to F17: resume Clarity Engine from 00_Governance/NEXT_SESSION.md.

## Preserved earlier records

**Earlier (27 October 2026, S303, owner trial fixes):** Claude fixed F1 (warning at the limits box; errors shown beside Brad's buttons), F2 ("I have finished" message for owners) and F3 (setup no longer breaks after Brad saves). Tests: 151 Python OK, 16 save checks, 8 retention checks. Not seen in a browser yet. Record: `00_Governance/Reviews/CE-S303-RELEASE-20261027-f1a3/RELEASE_CHECK.md` (section "Fixes after the real owner trial"). Checkpoint: `00_Governance/Sessions/Checkpoints/2026-10-27-303-f1a3_OWNER_FIXES_MADE.md`. Prompt: `00_Governance/Sessions/Prompts/2026-10-27-303-f1a3_REPEAT_OWNER_PART.md`.
Not approved: the fixes, release, client-run delivery, account instruction text, publication. F4 to F14, B1, B2, T7 wait for Brad.

Recommended next-session model: Claude Sonnet 5.5.
Reasoning level: medium.
Reason: guide a short owner trial and note results.

Repeat owner part after fixes: resume Clarity Engine from 00_Governance/NEXT_SESSION.md.

## Preserved earlier records

# Next session

**Earlier (27 October 2026, S303, owner trial part 1):** Brad ran a real owner trial. It found 3 problems to fix before release (F1 a written limit silently blocks sharing, F2 the owner has no "finished" message, F3 setup breaks after a save), 11 small fixes and 3 bigger choices. Record: `00_Governance/Reviews/CE-S303-RELEASE-20261027-f1a3/RELEASE_CHECK.md` (section "Real owner trial"). Checkpoint: `00_Governance/Sessions/Checkpoints/2026-10-27-303-f1a3_OWNER_TRIAL_PART1.md`. Prompt: `00_Governance/Sessions/Prompts/2026-10-27-303-f1a3_FIX_OWNER_TRIAL_FINDINGS.md`.
Not done: Brad reading the owner's answers. No form code changed. Not approved: release, client-run delivery, account instruction text, publication.

Recommended next-session model: Claude Sonnet 5.5.
Reasoning level: medium.
Reason: fix three described problems and run the tests.

Fix owner trial findings: resume Clarity Engine from 00_Governance/NEXT_SESSION.md.

## Preserved earlier records

# Next session

**Latest (27 October 2026, S303):** Brad asked for a helper agent to play a pretend client. Its final report logged 20 unchecked findings (T1 to T20; an earlier note said 23, which was wrong). Read `00_Governance/Sessions/Prompts/2026-10-27-303-f1a3_SIMULATED_CLIENT_TRIAL.md` first. The real owner trial below still has not happened.

**Update (27 October 2026, later in S303):** Claude checked the helper's findings against the source and recorded them in `00_Governance/Reviews/CE-S303-RELEASE-20261027-f1a3/RELEASE_CHECK.md` (section "Simulated client trial"). Recommendation: do not release. Next: Brad decides whether Claude fixes START_HERE (T2) and the sharing question (T6) before the real owner trial. T7 (owner answers never reach Brad's record) is a bigger change and waits for Brad. Nothing was fixed or saved to git in this pass. Recommended next-session model: Claude Sonnet 5.5, medium.

## Remaining release checks run; owner trial recommended before release

27 October 2026 Pacific/Auckland. CE-S303-RELEASE-20261027-f1a3. Manifest v4.31. Status REVIEW. Record: `00_Governance/Reviews/CE-S303-RELEASE-20261027-f1a3/RELEASE_CHECK.md`.

- Done: start page opened in a browser and checked at 375 px (no sideways scroll). Every label in Brad's steps exists in the form code.
- Not run: screen reader, beginner read, real owner trial, client link route repeat (earlier throwaway run only), sample business fiction check.
- Not approved: release, client-run delivery, account instruction text, publication.

Decision: Brad confirmed one real owner trial on his Mac as the next step, in chat on 27 October 2026 ("Confirm the recommended path: run one real owner trial on my Mac next."). This does not approve release, client-run delivery, account instruction text or publication.

Prompt: `00_Governance/Sessions/Prompts/2026-10-27-303-f1a3_OWNER_TRIAL.md`. Checkpoint: `00_Governance/Sessions/Checkpoints/2026-10-27-303-f1a3_RELEASE_CHECKS_DONE.md`.

Recommended next-session model: Claude Sonnet 5.5.
Reasoning level: medium.
Reason: note owner trial findings and make small fixes.

Owner trial on Brad's Mac: resume Clarity Engine from 00_Governance/NEXT_SESSION.md.

## Preserved earlier records

## B1 and B2 closed for Mac-only use; remaining release checks next

27 October 2026 Pacific/Auckland. CE-S303-RELEASE-20261027-f1a3. Manifest v4.30. Status REVIEW. Record: `00_Governance/Reviews/CE-S303-RELEASE-20261027-f1a3/RELEASE_CHECK.md`.

- Done: Brad approved the start page fix (D-BLOCKERFIX-APPROVED-303-f1a3). B1, B2 and B3 are closed. Codex: 3 PASS, 1 FAIL, fixed. 151 tests OK.
- Not run: start page in a browser and at phone width, screen reader, beginner read, real owner, client link route.
- Not approved: release check result, account instruction text, client release, publication, client-run delivery. IP plan in review on branch `claude/magical-wu-ae9b18`.

One next action: Claude runs the remaining checks and gives Brad one release recommendation. Prompt: `00_Governance/Sessions/Prompts/2026-10-27-303-f1a3_REMAINING_RELEASE_CHECKS.md`. Checkpoint: `00_Governance/Sessions/Checkpoints/2026-10-27-303-f1a3_BLOCKERS_CLOSED.md`.

Recommended next-session model: Claude Sonnet 5.5.
Reasoning level: medium.
Reason: run small checks and write a recommendation.

Remaining release checks: resume Clarity Engine from 00_Governance/NEXT_SESSION.md.

## Preserved earlier records

## Release blockers B1 and B2 fixed; waiting for Codex check and Brad

27 October 2026 Pacific/Auckland. CE-S303-RELEASE-20261027-f1a3. Manifest v4.29. Status REVIEW. Record: `00_Governance/Reviews/CE-S303-RELEASE-20261027-f1a3/RELEASE_CHECK.md`.

- Done: Brad chose Mac-only for now (D-DELIVERY-303-f1a3). Owners get their own owner view. The form has its own private Python.
- Checked: 151 Python tests OK; Node 8 and 14 passed; owner view on a throwaway copy shows no admin parts.
- Not run: start page phone width, screen reader, beginner read, real owner.
- Not approved: the fix, release check result, account instruction text, client release, publication, client-run delivery. IP plan in review on branch `claude/magical-wu-ae9b18`.

One next action: Brad pastes the Codex block from `RELEASE_CHECK.md` (Paste into Codex), then Claude assesses it and records Brad's decision. Prompt: `00_Governance/Sessions/Prompts/2026-10-27-303-f1a3_FIX_CHECK.md`. Checkpoint: `00_Governance/Sessions/Checkpoints/2026-10-27-303-f1a3_BLOCKERS_FIXED.md`.

Recommended next-session model: Claude Sonnet 5.5.
Reasoning level: medium.
Reason: assess a check and record an approval.

Blocker fix check and approval: resume Clarity Engine from 00_Governance/NEXT_SESSION.md.

## Preserved earlier records

## Step 6 release check run: not ready yet, three blockers

27 October 2026 Pacific/Auckland. CE-S303-RELEASE-20261027-f1a3. Manifest v4.28. Status REVIEW. Record: `00_Governance/Reviews/CE-S303-RELEASE-20261027-f1a3/RELEASE_CHECK.md`.

- Done: eight-point check run. Tests, blank start, guides, reply style save, phone width and secrets scan pass. Save concurrency test fixed (14 pass).
- Blockers: owner gets Brad's admin view; form only runs inside this project folder with Codex's Python; form code had no backup (now saved, commit `30dde143`).
- Not run: screen reader, beginner read, real owner, client link route.
- Not approved: release check result, account instruction text, client release, publication.

One next action: Brad says where the form runs and how an owner reaches it, then Claude fixes B1 and B2. Prompt: `00_Governance/Sessions/Prompts/2026-10-27-303-f1a3_FORM_DELIVERY_DECISION.md`. Checkpoint: `00_Governance/Sessions/Checkpoints/2026-10-27-303-f1a3_RELEASE_CHECKED.md`.

Recommended next-session model: Claude Opus 5.5.
Reasoning level: high.
Reason: a delivery design choice with privacy effects across several files.

Form delivery decision, release blockers: resume Clarity Engine from 00_Governance/NEXT_SESSION.md.

## Preserved earlier records

## Step 5 APPROVED; next: step 6, release check

27 October 2026 Pacific/Auckland. CE-S302-CONNECT-20261027-e5a9. Manifest v4.27. Record: `00_Governance/Reviews/CE-S302-CONNECT-20261027-e5a9/CODEX_RESULT_AND_APPROVAL.md`.

- Done: Brad approved step 5 (D-STEP5-APPROVED-302-e5a9). Codex passed all five checks; 151 tests OK.
- Open: save concurrency Node test fails on the original too; cause unknown.
- Not run: screen reader, beginner read, real owner.
- Not approved: account instruction text, client release, publication.

One next action: Claude lists what the release check must cover and Brad agrees it, then Claude runs it. Prompt: `00_Governance/Sessions/Prompts/2026-10-27-302-e5a9_STEP6_RELEASE_CHECK.md`. Checkpoint: `00_Governance/Sessions/Checkpoints/2026-10-27-302-e5a9_STEP5_APPROVED.md`.

Recommended next-session model: Claude Opus 5.5.
Reasoning level: high.
Reason: a release check weighs several risks across the whole build.

Release check, step 6 of 6: resume Clarity Engine from 00_Governance/NEXT_SESSION.md.

## Preserved earlier records

## Step 5 built; waiting for Codex check and Brad

27 October 2026 Pacific/Auckland. CE-S302-CONNECT-20261027-e5a9. Manifest v4.26. Status REVIEW. Record: `00_Governance/Reviews/CE-S302-CONNECT-20261027-e5a9/REVIEW.md`.

- Done: the form saves the chosen reply style and Instruction setup shows it. Brad guide section 6 updated to match.
- Checked: 151 tests OK; browser save, reload and Instruction setup on a throwaway copy.
- Not fixed: save concurrency Node test fails on the original app.js too.
- Not run: screen reader, beginner read, real owner.
- Not approved: step 5, account instruction text, release, publication.

One next action: Brad pastes the Codex block from the review (Paste into Codex), then Claude assesses it and records Brad's decision. Prompt: `00_Governance/Sessions/Prompts/2026-10-27-302-e5a9_STEP5_CHECK.md`. Checkpoint: `00_Governance/Sessions/Checkpoints/2026-10-27-302-e5a9_STEP5_BUILT.md`.

Recommended next-session model: Claude Sonnet 5.5.
Reasoning level: medium.
Reason: assess a check and record an approval.

Step 5 check and approval: resume Clarity Engine from 00_Governance/NEXT_SESSION.md.

## Preserved earlier records

## Step 4 ACCEPTED; next: step 5, connect the form to the guides

27 October 2026 Pacific/Auckland. CE-S301-GUIDES-20261027-c4f1. Manifest v4.25. Record: `00_Governance/Sessions/Checkpoints/2026-10-27-301-c4f1_STEP4_ACCEPTED.md`.

- Done: Brad accepted guide pair 0.2 (D-STEP4-ACCEPTED-301-c4f1). Codex checks passed after three fixes.
- Not run: screen reader, beginner read, real owner, swap route on a real account.
- Not approved: step 5, account instruction text changes, client release, publication.

One next action: Claude proposes the step 5 plan (form saves the chosen reply style and other guide links), Brad agrees, then Claude builds. Prompt: `00_Governance/Sessions/Prompts/2026-10-27-301-c4f1_STEP5_CONNECT.md`.

Recommended next-session model: Claude Opus 5.5.
Reasoning level: high.
Reason: form and guide wiring across several files.

Connect form to guides, step 5 of 6: resume Clarity Engine from 00_Governance/NEXT_SESSION.md.

## Preserved earlier records

## Step 4 guides: Codex recheck fixed; waiting for Brad

27 October 2026 Pacific/Auckland. CE-S301-GUIDES-20261027-c4f1. Manifest v4.24. Status REVIEW. Record: `00_Governance/Reviews/CE-S301-GUIDES-20261027-c4f1/CLAUDE_RECHECK_RESPONSE.md`.

- Done: Codex rechecked the additions (seven PASS, two FAIL). Its three findings are fixed with the source wording.
- Checked after fixes: 214 links, 0 broken; 0 em dashes; old wordings gone.
- Not run: screen reader, beginner read, real owner, swap route on a real account.

One next action: Brad accepts pair 0.2 or names changes, then Claude records it and closes step 4. Prompt: `00_Governance/Sessions/Prompts/2026-10-27-301-c4f1_BRAD_ACCEPT.md`. Checkpoint: `00_Governance/Sessions/Checkpoints/2026-10-27-301-c4f1_RECHECK_FIXED.md`.

Recommended next-session model: Claude Sonnet 5.5.
Reasoning level: medium.
Reason: record an approval and close a step.

Guide acceptance, step 4 of 6: resume Clarity Engine from 00_Governance/NEXT_SESSION.md.

## Preserved earlier records

## Step 4 guides: reply-style additions built; Brad review and Codex recheck

27 October 2026 Pacific/Auckland. CE-S301-GUIDES-20261027-c4f1. Manifest v4.23. Status REVIEW. Record: `09_Document_Templates/Review/CE-S258-CHECKLIST-PREP-20261025-d3f8/continuations/2026-10-26-c7d2-full-guide-content/full-pair-v0.2/REVIEW.md`.

- Done: Codex's first check passed five of five, before the additions. The additions are now built: four style samples, a "Change your reply style" section, try-it-live and one-swap steps for Brad, and a setup record line.
- Checked: copy blocks match the source, 0 broken links, 0 em dashes, numbering 1 to 19, browser and print look.
- Not run: screen reader, beginner read, real owner, swap route on a real account, Codex recheck.

One next action: Brad reviews pair 0.2 while Codex rechecks the additions (Paste into Codex), then Claude records both. Prompt: `00_Governance/Sessions/Prompts/2026-10-27-301-c4f1_STEP4_RECHECK.md`. Checkpoint: `00_Governance/Sessions/Checkpoints/2026-10-27-301-c4f1_STYLE_ADDITIONS.md`.

Recommended next-session model: Claude Sonnet 5.5.
Reasoning level: medium.
Reason: assess a check and record an approval.

Guide review and recheck, step 4 of 6: resume Clarity Engine from 00_Governance/NEXT_SESSION.md.

## Preserved earlier records

## Step 4 guides built; waiting for Brad and Codex

27 October 2026 Pacific/Auckland. CE-S301-GUIDES-20261027-c4f1. Manifest v4.22. Status REVIEW. Record: `09_Document_Templates/Review/CE-S258-CHECKLIST-PREP-20261025-d3f8/continuations/2026-10-26-c7d2-full-guide-content/full-pair-v0.2/REVIEW.md`.

- Done: guide pair 0.2 teaches the four reply styles and six commands; old shortcuts gone. F07 and F08 fixed. Search and link checks pass.
- Not run: browser look, beginner read, Codex check.
- Account instructions text not changed; the guides say Brad adds the chosen style later.

One next action: Claude adds the reply-style samples and "Change your reply style" section (prompt's last section), then Brad reviews pair 0.2 and Codex checks it (Paste into Codex), then Claude records both. Prompt: `00_Governance/Sessions/Prompts/2026-10-27-301-c4f1_STEP4_ACCEPT.md`. Checkpoint: `00_Governance/Sessions/Checkpoints/2026-10-27-301-c4f1_STEP4_GUIDES.md`.

Recommended next-session model: Claude Sonnet 5.5.
Reasoning level: medium.
Reason: assess a check and record an approval.

Guide acceptance, step 4 of 6: resume Clarity Engine from 00_Governance/NEXT_SESSION.md.

## Preserved earlier records

## Step 3 CLOSED; Codex checked, wording fixed (next: step 4 guides)

27 October 2026 Pacific/Auckland. CE-S300-SOLOOWNER-20261027-b7e2. Manifest v4.21. Record: `00_Governance/Reviews/CE-S300-SOLOOWNER-20261027-b7e2/CODEX_FAIL_FIX.md`.

- Done: Codex passed five checks (6 focused and 145 full tests OK). Its one record-wording failure is fixed: the blank form's terms match the original launch.py seed wording; the saved sample differs.
- Not run: browser look at the blank form; no real owner trial. Codex has not re-read the fixed line.
- Form code stays local-only. Step 3 approval does not cover guides, client release or publication.

One next action: Claude builds the guides (step 4), then Brad accepts them. Prompt: `00_Governance/Sessions/Prompts/2026-10-27-300-b7e2_STEP4_GUIDES.md`. Checkpoint: `00_Governance/Sessions/Checkpoints/2026-10-27-300-b7e2_STEP3_CLOSE.md`.

Recommended next-session model: Claude Sonnet 5.5.
Reasoning level: medium.
Reason: guide writing from approved styles.

Guides, step 4 of 6: resume Clarity Engine from 00_Governance/NEXT_SESSION.md.

## Preserved earlier records

## Step 3 APPROVED; blank form now opens with the sample terms (needs Codex check)

27 October 2026 Pacific/Auckland. CE-S300-SOLOOWNER-20261027-b7e2. Brad approved step 3 in chat (D-STEP3-APPROVED-300-b7e2). Record: `00_Governance/Reviews/CE-S300-SOLOOWNER-20261027-b7e2/CODEX_FAIL_FIX.md`.

- Done: CE-Q05-08 wording fixed. OPEN_FORM.command and the Open form button now open the blank record, which starts with the sample's handling terms. 6 tests pass.
- Not run: browser look at the blank form after the switch; Codex re-check. Full set on this computer's Python: 145 run, the same 5 missing-tool failures.
- Approval covers step 3 only, not guides (step 4), client release or publication.
- Form code stays local-only.

One next action: Codex checks the terms change and the full set on its Python (Paste into Codex), then step 4.

Recommended next-session model: Claude Sonnet 5.5.
Reasoning level: medium.
Reason: assess Codex's check, then start step 4.

Codex check and step 4: resume Clarity Engine from 00_Governance/NEXT_SESSION.md.

## Preserved earlier records

## Form fit for a solo owner: wording fix after Codex check (step 3 of 6)

27 October 2026 Pacific/Auckland. Manifest v4.20 REVIEW. CE-S300-SOLOOWNER-20261027-b7e2. Step 3 built, status REVIEW. Review: `00_Governance/Reviews/CE-S300-SOLOOWNER-20261027-b7e2/REVIEW.md`.

- Done: 30 lines that relied on a facilitator are reworded; no question or saved answer changed. Full set 143 run, OK. The "No extra limits" tick box was seen working in a browser.
- Not fixed: Getting started and OPEN_FORM.command still open the sample business. The blank record has no handling terms, so switching alone leaves the owner on an empty setup screen. Needs Brad to confirm the terms wording (Finding 1).
- Not run: four browser tests that need access-link config. No real owner has tried it.
- Form code stays local-only.

Codex checked step 3 (`00_Governance/Reviews/CE-S300-SOLOOWNER-20261027-b7e2/CODEX_RESULT.md`): FAIL on one sentence only. CE-Q05-08 promises "You will be asked about each step one at a time", which the form does not do. Four other checks PASS, Finding 1 confirmed.

One next action: Claude fixes that sentence, adds a test and asks Brad to approve step 3. Step 3 approval does not cover privacy wording, guides (step 4), client release or publication.

Checkpoint `00_Governance/Sessions/Checkpoints/2026-10-27-300-b7e2_SOLO_OWNER_FORM.md`; full prompt `00_Governance/Sessions/Prompts/2026-10-27-300-b7e2_ASSESS_CODEX_STEP3.md`.

Recommended next-session model: Claude Sonnet 5.5.
Reasoning level: medium.
Reason: one small wording fix, a test and a recommendation.

Step 3 wording fix and blank-form terms: resume Clarity Engine from 00_Governance/NEXT_SESSION.md.

## Preserved earlier records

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

# Next session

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

The S297 entry was moved unchanged on 27 October 2026 to `00_Governance/Archive/2026-10-27_S299/NEXT_SESSION_S297_entry.md`. SHA-256: 23ba551bc014d631ba21007bc0019be95a4b9d404029ba45e8a21355983c10a0. Proof: `00_Governance/Archive/2026-10-27_S299/HASH_PROOF.json`.

Earlier entries were moved unchanged on 27 October 2026 to `00_Governance/Archive/2026-10-27_S298/NEXT_SESSION_before_S297.md` (D-ARCHIVE-298-dfe8). SHA-256 of the moved text: c43b928597cca0e6781d70069043c23734f9c6a4b95db64d9c818a4b2f0914a8. Proof: `00_Governance/Archive/2026-10-27_S298/HASH_PROOF.json`.

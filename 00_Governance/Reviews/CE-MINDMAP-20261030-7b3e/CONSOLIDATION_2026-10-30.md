# Session reports added to the mind map, 30 October 2026

In plain words: five Codex reports were read and their new items added to the mind map. This note lists the open questions and every file not yet on GitHub, for the Save and Join Up step.

Status: Review. Made by Claude. Approves nothing, saves nothing.

Reports read (all in `Session_Reports/`):
- R1 `2026-10-30_brand-guide-history-backup-and-claude-handover.md`
- R2 `2026-10-30_form-platforms-review-and-claude-prompt.md`
- R3 `2026-10-30_manual-work-photo-series-v2-b2a9.md`
- R4 `2026-10-30_photo-style-and-manual-work-b2a9.md`
- R5 `2026-10-30_photo-treatments.md`

Mind map before this change is kept at `index_v1_before-session-reports.html`.

## What changed on the mind map

- 16 items added, each marked "Added from session report". New state: Historical.
- Two existing items changed state, old words kept with "Was: Not started": picture prompts rework (now Done), make the website pictures (now Waiting for Brad). Codex did both.
- Roadmap: one new step for Brad (look at the 12 photos and the treatments); notes on the two picture steps saying Codex already did them.

## Questions for Brad (never answered in the reports)

1. Save lock: two reports (R3, R4) quote the lock as owned by `codex/session-sweep-brand-history-20261030`, made 2026-10-29 22:56 UTC (11.56 am 30 October NZ). R1 says its save failed and it left the lock on purpose. Brad runs `cat .git/clarity-engine-save.lock` to confirm, then decides whether to clear it. Recommended: clear it, because its owner session is finished and its save failed.
2. The 12 photos (R3): keep all, or which numbers to change? Open points: darker sky in 03, grey board in 10.
3. Photos on the site (R3, R5): natural colour, a treatment (which style and colour pair), or the palette step 3 recolour? Full gold ramp, or ink and Tide only?
4. Form pack scope (R2): Codex suggested a four-part pack (Brad's guide, client setup plan, short client sheet, setup record). Claude's outputs plan has four different outputs (setup plan, training plan, workflow steps, personal focus). Which is the scope? Recommended: keep Claude's outputs plan as the base and fold in "Brad's own delivery guide" if Brad wants it.
5. Not known (R1): was the single brand specification and logo list ever finished and checked by Codex? Recorded as not known.
6. Not known (R2): did Brad give Codex's form prompt to Claude?

## Things that contradict each other

- The mind map said the picture prompts rework was not started. Codex reworked the prompts (12, not 13) and made the pictures (R3, R4). The old rework prompt `00_Governance/Sessions/Prompts/2026-10-30-IMAGE-PROMPTS_REWORK.md` still asks for charcoal clothes and a mustard notebook, which Brad has since stopped. Do not run it as it is.
- The photo treatments use gold and extra colours (R5). The current brand keeps gold for buttons. Treated as a test only, not a brand change.
- "Connect the form to the guides" sounded broader than what was built: only the reply style reaches the guides (R2).
- The 28 October PDF and handover call v1.0 current (R1). It was retired on 29 October. Kept as history.
- On 28 October the old kit code could still recreate rejected logo names (R1). Not known whether that was later fixed.
- Some older receipts say the v1.0 PDF is local only. It was backed up to Drive later on 28 October (R1).
- R2's "151 tests passed" belongs to its own earlier run. The mind map's "166 tests pass" is a later run on the Mac and Windows branch. Both can be true.

## Files not on GitHub, and files held back

For the Save and Join Up step. "Unsaved" means it should be saved once the lock is settled. "Held" means the report kept it out on purpose.

From R1 (brand guide, history, backup). Its save failed before commit.
- Unsaved: the R1 report, in `Session_Reports/`.
- Unsaved: `Approved_Library/Web_and_Print_Style_Guide_v1.0/Clarity_Engine_Web_and_Print_Style_Guide_v1.0.pdf`. Historical PDF. The save failed only because a text check was run on it; check it by fingerprint instead.
- Its isolated worktree with both files staged: `/private/var/folders/f7/hd173fmx59x8xtmsc_pjnxqw0000gp/T/ce-session-sweep-brand-oh_ka1tu/worktree`.
- Held: newer edits to `01_Brand_System/CURRENT_DESIGN_GUIDE.md`, `01_Brand_System/DESIGN_GUIDE_HISTORY.md`, `11_Training_and_Adoption/User_Guide/design-guide.md`. Not R1's work.
- Held: two duplicate copies of the PDF, in `01_Brand_System/Review/CE-WEBPRINT-PDF-20261028-7c41/output/pdf/` and `01_Brand_System/Brand_Kit_v3/`. Save one copy only.
- Held: `00_Governance/Reviews/CE-BRAND-RECOVERY-20261028-c62a/Clarity_Engine_Brand_Recovery_2026-10-28_c62a.zip`. Already in Drive; mixed third-party files.
- Held: `00_Governance/Reviews/CE-BRAND-RECOVERY-20261028-c62a/local-evidence/` and `01_Brand_System/Review/CE-WEBPRINT-PDF-20261028-7c41/tmp/pdfs/`. Proof and preview duplicates.

From R2 (form, platform guides, Claude prompt).
- Saved: the R2 report, on branch `codex/session-sweep-form-platforms-20261030-e2c7`, content commit `a784c2e4`. Its final receipt commit is recorded only in that chat, not in the report. Whether its lock was released is not written down; the later reports suggest it was.

From R3 (manual-work photo series v2). Stopped by the other session's lock.
- Unsaved: the R3 report, in `Session_Reports/`.
- Already saved earlier: the 12 photos and records, draft pull request 182.
- Held (rights not checked): `01_Brand_System/Review/CE-IMAGE-PROMPTS-DAYLIGHT-20261030-a3f7/made/v2/CONTACT_SHEET_WITH_OLD.png`; `made/v2/_references/business-work-old.webp`; `made/v2/_references/team-learning-old.webp`; `made/v2/_treatment_test/business-work-old.png`; `made/v2/_treatment_test/comparison.jpg`; `made/v2/_treatment_test/team-learning-old.png`.
- Held: original generated images in `/Users/admin/.codex/generated_images/01a18988-714d-7c93-b8f6-b97b539e1066/`. Outside the project.
- Held: temporary helper scripts and save/restore copies. Not deliverables.
- Waiting: shared-record additions in `01_Brand_System/Review/CE-IMAGE-PROMPTS-DAYLIGHT-20261030-a3f7/made/_records/SHARED_UPDATES_PENDING.md`.

From R4 (photo style and manual work). Stopped by the other session's lock.
- Unsaved: the R4 report, in `Session_Reports/`.
- Already saved earlier: photo test (commit `8bb73714`) and daylight handover (commit `6688270c`, draft pull request 181).
- Held: reference images, temporary extracts and original generated images. Rights and backup not established.
- Held: later changes by other sessions in the daylight pack. Not R4's work.
- Waiting: shared-record additions in `01_Brand_System/Review/CE-PHOTOSTYLE-20261030-f6c1/SHARED_UPDATES_PENDING.md`.

From R5 (photo treatments). Stopped by the form sweep's lock.
- Unsaved: the R5 report, in `Session_Reports/`.
- Unsaved, mixed with other sessions' work: `00_Governance/PROJECT_MANIFEST.md`, `00_Governance/NEXT_SESSION.md`, `00_Governance/NEXT_SESSION_MANIFEST.md`, `FIND_IT.md`. Its own additions are already saved in `01_Brand_System/Review/CE-PHOTO-TREATMENTS-20261030-f7d2/SHARED_ADDITIONS.json`.
- Unsaved working evidence in `01_Brand_System/Review/CE-PHOTO-TREATMENTS-20261030-f7d2/`: `COPY_LIST.json`, `SHARED_BASELINES.json`, `LOCAL_SAVE_STATE.json`, `PR_BODY.txt`, `FINAL_LOCAL_VERIFICATION.json`.
- Already saved earlier: nine treatment images and records, draft pull request 183.
- Outside the project: save copy `/Users/admin/Developer/clarity-photo-treatments-save-20261030-f7d2` and restore check `/Users/admin/Developer/clarity-photo-treatments-restore-20261030-f7d2`.

## Limits

- Read the reports' items, decisions, questions, contradictions, not-sure and save parts in full. Did not open the photos or rerun any test.
- Did not read `.git` (permission rule), so the lock owner comes from the reports, not a direct check.
- Did not check GitHub for the pull requests or branches.

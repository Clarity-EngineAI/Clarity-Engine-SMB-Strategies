# CLARITY ENGINE - MASTER BUILD MANIFEST

## Session routing corrected | 2026-11-18 | CE-SESSIONROUTE-20261118-4a7d

- Completed: named-task routing in AGENTS/CLAUDE; research handover corrected; previous training handover preserved unchanged. No queue state or checker changed.
- Current/next: S02 independent checker review, if still eligible. S01 Done is not PASS.
- Approval needed: none for the requested rule. Clean workspace/carry-over is a proposal only; no migration or deletion authority inferred.
- Files/checks/limits: [00_Governance/Sessions/Checkpoints/2026-11-18-SESSION_ROUTING-4a7d.md](Sessions/Checkpoints/2026-11-18-SESSION_ROUTING-4a7d.md), [routing note](../13_Research_Programme/SESSION_ROUTING.md), [exact handover](Sessions/Prompts/2026-11-18-S02_RESEARCH_REVIEW-4a7d.md). Existing main-checkout edits remain untouched. Fresh Claude-session demonstration still pending.

## Second adversarial audit, part 2 | Saturday 14 November 2026, late night

- CE-AUDIT2-20261114 part 2 Review, verdict DEFECTIVE: part 2 section of `02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/revisions/CE-AUDIT2-20261114/REVIEW.md`. 20 findings (P2-01 to P2-20); no foundation check failed.
- Fixed: eight lesson lines that could not work as written (starter steps 1 and 2, privacy shorter check, repeat steps 3 and 4 fix, asking line C, voice line A, ongoing step 1 fix, Claude help-page full stop). Two new tests; suite 253. Samples rebuilt.
- Records: 52 prompt files marked done or replaced (two live before this session, now none besides the next prompt); 18 task-history entries added to `NEXT_SESSION_MANIFEST.md` (R-07 Done). Fresh-machine run proven on a clean worktree.
- Roadmap `00_Governance/ROADMAP_TRAINING_PLAN.md` now R-01 to R-22. Brad's calls waiting: R-03, R-04, R-05, R-17, R-18, R-20.
- Next: `Sessions/Prompts/2026-11-15-CARD_FIXES_R01_R02.md`. Checkpoint `Sessions/Checkpoints/2026-11-14-AUDIT2_PART2_DONE.md`.

## Second adversarial audit, part 1 | Saturday 14 November 2026, night

- CE-AUDIT2-20261114 part 1 Review, verdict DEFECTIVE: `02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/revisions/CE-AUDIT2-20261114/REVIEW.md`. 20 findings; no foundation check failed.
- Fixed: page save across two tabs and a no-save warning, repeat lesson steps 3 and 4, empty memory list, builder refuses badly shaped inputs, eight new tests (mutation run 34 of 34 caught). Suite: 251 pass. Samples rebuilt (ChatGPT 1.9, Claude 0.8).
- Roadmap created: `00_Governance/ROADMAP_TRAINING_PLAN.md` (R-01 to R-15): card fixes, fonts, one place to keep things, checks 7 and 12, F9, F11.
- Corrects the entry below: the Claude card is v0.8, not v0.7, and the suite is 251 tests (243 before this session), not 258.
- Next: `Sessions/Prompts/2026-11-14-ADVERSARIAL_AUDIT_2_PART2.md`. Checkpoint `Sessions/Checkpoints/2026-11-14-AUDIT2_PART1_DONE.md`.

## Forensic audit of handoff, prompts and training plan | Saturday 14 November 2026, late evening

- CE-FORENSIC-AUDIT-20261114 Review, verdict DEFECTIVE: `02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/revisions/CE-FORENSIC-AUDIT-20261114/REVIEW.md`. 22 findings; none stops the builder. Samples match a fresh rebuild. 258 test runs pass, 238 different tests (20 run twice).
- Fixed in records only: beginner-read prompt (starter named wrongly, card status), handoff top block, this file's typo, seven old prompts marked done, done prompts repointed to the handoff. No lesson, card, code or test changed.
- Not recorded here before: teaching requirements Approved (D-TEACHREQ-20261114, 21 checks), setup steps plan (Review, not confirmed), training plan built and confirmed (D-TRAININGPLAN-V1-20261114), ChatGPT cards v1.8 and v1.9 (Review, no approval). Backfill is fix F12.
- Next: Brad confirms the fix list. Prompt `Sessions/Prompts/2026-11-14-FORENSIC_AUDIT_FIXES.md`. Checkpoint `Sessions/Checkpoints/2026-11-14-FORENSIC_AUDIT_DONE.md`.

## Handoff and prompts reconciled | Saturday 14 November 2026, late evening

- Current state: owner training plan v1 built and confirmed (D-TRAININGPLAN-V1-20261114). ChatGPT card v1.9, Claude card v0.7. Training samples rebuilt on those cards. Suite passes, 258 of 258.
- The "Next:" lines in the 14 November entries below are history. Their prompts are marked done. The live prompt is `Sessions/Prompts/2026-11-14-FORENSIC_AUDIT_HANDOFF_AND_TRAINING.md` (audit first); `Sessions/Prompts/2026-11-14-BEGINNER_READ_LESSONS.md` waits for it. The live handoff is `NEXT_SESSION.md`. Older handoff blocks are in `Archive/2026-11-14_NEXT_SESSION_history.md`.
- Next: forensic audit, then the beginner read of the starter page, the nine lessons and the "Not in your plan yet" section.
- Not safe to build on: no real beginner has tried any lesson; policy wording is template v0.1; nothing tried in a real account or on a real computer; client use, staff check, group lists, focus pages and setup builder changes still wait.

## Forensic audit fixes applied | Saturday 14 November 2026

- CE-FORENSIC-FIXES-20261114: fixed F2 to F7, F12, F14 to F19, F21 and F22 from the forensic audit. Skipped F9 (main folder), F11 (not confirmed) and F20 (client use). Rows marked in `02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/revisions/CE-FORENSIC-AUDIT-20261114/REVIEW.md`.
- Tests: 243 pass (238 different tests plus 5 new). Claude card is now v0.8 with Memory and Files steps; still Review.
- Backfill for entries missing before: D-TEACHREQ-20261114 approved the 21 teaching checks; the setup steps plan (`CE-SETUPSTEPS-TRAINSCOPE-20261114`) is still in Review; the training plan was built and confirmed (CE-TRAININGPLAN-BUILD and CONFIRM-20261114); ChatGPT cards v1.8 (note `CE-CARDRECHECK-CHATGPT3-20261114`) and v1.9 (`CE-CARDRECHECK-CHATGPT4-20261114`) are Review, not approved.
- Not safe to build on: no beginner has tried a lesson; nothing tried in a real account; pages not opened in a browser.

## Training scope confirmed | Saturday 14 November 2026

- D-TRAINSCOPE-20261114: Brad confirmed the training scope plan in chat. Training teaches best-practice use of AI; Clarity Engine setup does settings, voice, projects, memory, app connection and Admin handoff.
- CE-TRAINSCOPE-REPLAN-20261114 Approved: `02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/revisions/CE-TRAINSCOPE-REPLAN-20261114/TRAINING_SCOPE_REPLAN.md`.
- Replaces the nine-topic list in the training system strategy (D-TRAININGSYSTEM-20261114, lines 46 to 54). Nothing else in that strategy changes. No document edited yet.
- Next: rewrite the four documents. Prompt `Sessions/Prompts/2026-11-14-TRAINING_SCOPE_DOCUMENTS_REWRITE.md`. Then plan four new setup steps: `Sessions/Prompts/2026-11-14-SETUP_STEPS_PLAN_TRAINSCOPE.md`. Checkpoint `Sessions/Checkpoints/2026-11-14-TRAINING_SCOPE_CONFIRMED.md`.

## Teaching requirements rewritten | Saturday 14 November 2026

- CE-TEACHREQ-20261114 Review (rewrite, under D-TRAININGSYSTEM-20261114): `02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/revisions/CE-TEACHREQ-20261114/TEACHING_REQUIREMENTS.md`. 20 yes or no checks; breadcrumb ladder; ready lines before free writing; starting step by level; fixed stuck path; card lines for every screen name; one worked lesson. Old check 12 removed; pre-rewrite draft (aa91594a) superseded.
- Not approved. Approval permits a separate confirm to build owner training plan version 1, not the build.
- Next: Brad's review. Prompt `Sessions/Prompts/2026-11-14-TEACHING_REQUIREMENTS_REWRITE_REVIEW.md`. Checkpoint `Sessions/Checkpoints/2026-11-14-TEACHING_REQUIREMENTS_REWRITTEN.md`.

## Training system strategy confirmed | Saturday 14 November 2026, 1:00 PM NZDT

- D-TRAININGSYSTEM-20261114: Brad confirmed the training-system strategy in chat ("I Confirm the training-system strategy").
- CE-TRAININGSYSTEM-20261114 Approved: `02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/revisions/CE-TRAININGSYSTEM-20261114/TRAINING_SYSTEM_STRATEGY.md`.
- Specimen accepted as the matched example (`CE-LEARNAPPROACH-20261114/SPECIMEN.md`). Learning approach plan updated.
- CE-TEACHREQ-20261114 hold lifted for rewrite only; old draft marked superseded for rewrite (not approved).
- Permits: locked model; teaching requirements rewrite; planning staff-check / outputs wording in their own sessions. Does not permit building, hosting, sending, account changes or client use.
- Next: teaching requirements rewrite. Prompt `Sessions/Prompts/2026-11-14-TEACHING_REQUIREMENTS_REWRITE.md`. Checkpoint `Sessions/Checkpoints/2026-11-14-TRAINING_SYSTEM_STRATEGY_CONFIRMED.md`.

## Training system strategy written | Saturday 14 November 2026, 12:51 PM NZDT

- CE-TRAININGSYSTEM-20261114 Review: `02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/revisions/CE-TRAININGSYSTEM-20261114/TRAINING_SYSTEM_STRATEGY.md`.
- Brad locked per-topic packs assembled from the staff check (not three whole courses). Strategy covers card currency (recheck + impact list + refuse overdue new training docs), progress states, stuck scaffolds, Brad vs auto jobs, phased build order.
- Specimen updated: Sam focus-page assembly + currency sketch (`CE-LEARNAPPROACH-20261114/SPECIMEN.md`).
- CE-TEACHREQ-20261114 stays ON HOLD until the strategy is confirmed.
- Approval needed: Brad confirms the training-system strategy. Permits locked model and teaching requirements rewrite. Does not permit building.
- Next: review. Prompt `Sessions/Prompts/2026-11-14-TRAINING_SYSTEM_STRATEGY_REVIEW.md`. Checkpoint `Sessions/Checkpoints/2026-11-14-TRAINING_SYSTEM_STRATEGY_WRITTEN.md`.

## Learning path confirmed; specimen ready | Saturday 14 November 2026, 11:46 AM NZDT

- D-LEARNAPPROACH-PATH-20261114: Brad confirmed the recommended learning path in chat, pending actually seeing it.
- Specimen: `02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/revisions/CE-LEARNAPPROACH-20261114/SPECIMEN.md` (five-line path + breadcrumb rewrite of the held example lesson).
- CE-TEACHREQ-20261114 stays ON HOLD until the specimen matches.
- Approval needed: Brad says the specimen matches. That clears "pending seeing it", then teaching requirements rewrite. Still does not permit building.
- Next: specimen review. Prompt `Sessions/Prompts/2026-11-14-LEARNING_APPROACH_SPECIMEN_REVIEW.md`. Checkpoint `Sessions/Checkpoints/2026-11-14-LEARNING_APPROACH_PATH_CONFIRMED.md`.

## Learning approach planned | Saturday 14 November 2026, 10:49 AM NZDT

- CE-LEARNAPPROACH-20261114 PROPOSED: `02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/revisions/CE-LEARNAPPROACH-20261114/LEARNING_APPROACH_PLAN.md`.
- Recommended path: keep the staff check as a form (not an AI agent quiz); one private learning project per person plus one shared workflows project; breadcrumb ladder; study/learning modes as optional practice only; Brad's progress from Clarity Engine records plus product usage screens on team plans (not chat contents).
- Product claims checked the same day against OpenAI and Anthropic help pages. Not checked in a live business account.
- CE-TEACHREQ-20261114 stays ON HOLD until the path is confirmed.
- Approval needed: Brad confirms the recommended path. Permits rewriting teaching requirements and planning staff-check / outputs wording changes. Does not permit building.
- Next: review. Prompt `Sessions/Prompts/2026-11-14-LEARNING_APPROACH_REVIEW.md`. Checkpoint `Sessions/Checkpoints/2026-11-14-LEARNING_APPROACH_PLANNED.md`.

## Learning approach plan first | 14 November 2026

- Brad found the example lesson asked the owner to write from scratch. His rule: offer options, show what they are, copy and paste, harder only as they show they know. Lessons must come from each person's own answers.
- D-LEARNAPPROACH-PLAN-20261114: plan the whole learning cycle before building (questionnaire, staff check possibly run by an AI agent, personal plans, breadcrumb lessons, shared workflow library, reporting to Brad).
- CE-TEACHREQ-20261114 ON HOLD: do not approve or build from it.
- Next: learning approach plan. Prompt `Sessions/Prompts/2026-11-14-LEARNING_APPROACH_PLAN.md`. Checkpoint `Sessions/Checkpoints/2026-11-14-LEARNING_APPROACH_PLAN_SET.md`.

## Teaching requirements written | 14 November 2026

- Brad confirmed the training plan path (D-TRAININGPLAN-PATH-20261114): teaching requirements next, then training plan version 1, training plan ahead of workflow sequences. Outputs plan build order swapped and `staff.support` removed from its "Fed by" line.
- CE-TEACHREQ-20261114 Review: `02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/revisions/CE-TEACHREQ-20261114/TEACHING_REQUIREMENTS.md`. 15 yes or no checks, "can do it alone", one example lesson, 8 sources.
- Not tested: no beginner trial; sources checked against abstracts and summaries only.
- Approval needed: Brad reviews the teaching requirements. Building the training plan needs its own confirm after that.
- Next: review. Prompt `Sessions/Prompts/2026-11-14-TEACHING_REQUIREMENTS_REVIEW.md`. Checkpoint `Sessions/Checkpoints/2026-11-14-TEACHING_REQUIREMENTS_WRITTEN.md`.

## Training plan planned | 14 November 2026

- CE-TRAININGPLAN-PLAN-20261114 path APPROVED 14 November 2026 (D-TRAININGPLAN-PATH-20261114): plan at `02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/revisions/CE-TRAININGPLAN-PLAN-20261114/TRAINING_PLAN_PLAN.md`. Owner-only version 1, 9 topics in safe order.
- Found: teaching requirements never written; outputs plan names a field `staff.support` that does not exist.
- Approval needed: Brad confirms the recommended path (teaching requirements next, then training plan version 1, training plan ahead of workflow sequences in the build order).
- Next: teaching requirements. Prompt `Sessions/Prompts/2026-11-14-TEACHING_REQUIREMENTS.md`. Checkpoint `Sessions/Checkpoints/2026-11-14-TRAINING_PLAN_PLANNED.md`.

## "What we found" tidy approved | 14 November 2026

- Brad approved the tidy (D-WHATWEFOUND-TIDY-20261114, review samples only). Client use, Enterprise, Ultra, Free and Go folders, training plan, workflow sequences, focus pages and the button still wait.
- Next: short planning session on the training plan. Prompt `Sessions/Prompts/2026-11-14-TRAINING_PLAN_PLANNING.md`. Checkpoint `Sessions/Checkpoints/2026-11-14-WHATWEFOUND_TIDY_APPROVED.md`.

## "What we found" tidy built | 14 November 2026

- Done: the "What we found" page lists only typed answers and ends with a count of empty boxes. Three samples rebuilt; browser-checked in Chrome. Suite 228 run, the same 7 add-on failures. Status Review.
- Next: Brad reviews (`Sessions/Prompts/2026-11-14-WHATWEFOUND_TIDY_REVIEW.md`). Approval permits review samples only.
- Changed: `pack.py`, `test_setup_plan.py`, `revisions/CE-WHATWEFOUND-TIDY-20261114/`.

## Backup and export samples approved | 14 November 2026

- Brad approved the three rebuilt samples (D-BACKUPEXPORT-SAMPLES-20261114, review samples only). Client use, Enterprise, Ultra, Free and Go folders still wait.
- Next: the "What we found" tidy, once Brad opens it as a task.

## Backup and export steps built into the cards | 14 November 2026

- Brad approved the backup and export draft (D-BACKUPEXPORT-20261114, review samples only). Claude card 0.7 and ChatGPT card 1.7 now carry the steps for Pro, Max, Team, Plus, Pro and Business. Three samples rebuilt. Tests: 228 run, the same 7 add-on failures.
- Next: Brad reads the samples. Prompt `00_Governance/Sessions/Prompts/2026-11-14-BACKUP_EXPORT_SAMPLES_REVIEW.md`. Checkpoint `00_Governance/Sessions/Checkpoints/2026-11-14-BACKUP_EXPORT_BUILT.md`.

## Backup and export steps researched | 14 November 2026

- Backup and export steps drafted for Claude (Pro, Max, Team) and ChatGPT (Plus, Pro, Business) from current help pages (CE-BACKUPEXPORT-20261114). Status Review. Cards and samples unchanged; they still print "Check before setting up". Seven unknowns are listed in the note.
- Next: Brad reads the note and gives a verdict. Prompt `00_Governance/Sessions/Prompts/2026-11-14-BACKUP_EXPORT_VERDICT.md`. Checkpoint `00_Governance/Sessions/Checkpoints/2026-11-14-BACKUP_EXPORT_RESEARCH_DONE.md`.

## Card v1.6 approved; backup and export research next | 14 November 2026

- Brad approved ChatGPT card v1.6 for review samples only (D-CARDVERDICT2-20261114). Client use, Enterprise, Free and Go folders, backup and export steps still wait.
- Next: research backup and export steps per provider. Prompt `00_Governance/Sessions/Prompts/2026-11-14-BACKUP_EXPORT_STEPS_RESEARCH.md`. Checkpoint `00_Governance/Sessions/Checkpoints/2026-11-14-CARD_V16_VERDICT_RECORDED.md`.

## Card verdicts recorded; ChatGPT other topics recheck next | 14 November 2026

- Brad approved Claude card v0.6 and ChatGPT card v1.5 for review samples only (D-CARDVERDICT-20261114). Client use, Ultra, Enterprise, backup and export steps still wait.
- ChatGPT card v1.6: other topics rechecked, one Memory line reworded, two samples rebuilt (CE-CARDRECHECK-CHATGPT2-20261114). Status Review.
- Next: Brad reads the review note and gives a verdict. Prompt `00_Governance/Sessions/Prompts/2026-11-14-CARD_OTHER_TOPICS_VERDICT.md`. Checkpoint `00_Governance/Sessions/Checkpoints/2026-11-14-CHATGPT_OTHER_TOPICS_RECHECK_DONE.md`.

## Home first screen on a copy | 29 October 2026

Manifest v4.60. CE-S307-LOGOKIT-20261028-9d2c, S336 and S337 (Claude).
- S336: Brad approved the home first-screen words (D-FIRSTWORDS-336-9d2c): no button in the first screen, the five AI logos are the one choice ("Which AI does your team use?"), cheat sheets move to a screen near the end, one intro ask last. File: `00_Governance/Reviews/CE-S307-LOGOKIT-20261028-9d2c/F4_HOME_FIRST_SCREEN_WORDS.md`. Checkpoint: `Sessions/Checkpoints/2026-10-29-336-9d2c_FIRST_SCREEN_WORDS_APPROVED.md`.
- S337: words built on a copy, `01_Brand_System/Website_v8_2_First_Screen_Copy/` (Review). Only `index.html`, `README.md` and new `first-screen.css` differ from v8.1. Working copy, other pages and kit unchanged. Note for Brad: `00_Governance/Reviews/CE-S307-LOGOKIT-20261028-9d2c/F4_HOME_FIRST_SCREEN_COPY_NOTE.md`.
- Checks: browser 1440 × 900 and 375 × 812; links resolve; no in-page jump links; impeccable audit one inherited warning. Picture is a stand-in; chapter pale tints unchanged (palette step separate); no visitor testing.
- Approval needed: Brad reviews the copy. Approval allows moving it into the working copy only.
- One next action: Brad reviews the copy. Checkpoint: `00_Governance/Sessions/Checkpoints/2026-10-29-337-9d2c_FIRST_SCREEN_COPY_BUILT.md`. Prompt: `00_Governance/Sessions/Prompts/2026-10-29-337-9d2c_FIRST_SCREEN_REVIEW.md`.
- Codex image review (CE-IMAGES-20261029-b7e2 and -f4c8) stays open in parallel; the picture choice feeds the copy.

Recommended next-session model: Claude Sonnet 5.5.
Reasoning level: medium.
Reason: small, bounded edits on one page once Brad gives his verdict.

## Hero and manual-work images complete | 29 October 2026

Manifest v4.59. CE-IMAGES-20261029-b7e2. Four exports COMPLETE, assets Review. Brad requested the same hero enlarged plus two construction-window handwriting scenes and a van handwriting/phone-call scene. Follow-up: laptop on woman's desk, mobile on man's desk, both still writing on pads. All four final PNGs are exactly 2048 × 1152, verified from headers, clearing the 1920-pixel minimum and exact 16:9 request. Hero directly enlarged from previous image, no scene regeneration; new scenes/corrections used built-in image_gen, all sized using macOS sips. Native 1672 × 941 sources are retained; enlargement adds no genuine fine detail. Saved: `01_Brand_System/Review/CE-IMAGES-20261029-b7e2/` (images, prompts/export method, preview, checks, registers). Website unchanged. No current image-size blocker. Approval pending: image selection only; website/publication separate. One next action: Brad reviews the four images and names keepers/corrections. Prior wider Claude website gates retained. Checkpoint: `00_Governance/Sessions/Checkpoints/2026-10-29-IMAGES-b7e2_HERO_AND_MANUAL_COMPLETE.md`. Prompt: `00_Governance/Sessions/Prompts/2026-10-29-IMAGES-b7e2_HERO_AND_MANUAL_REVIEW.md`. Routine save scope/exclusions: `01_Brand_System/Review/CE-IMAGES-20261029-b7e2/SAVE_RECEIPT.md` after verification.

Recommended next-session model: gpt-6.1-sol.
Reasoning level: medium.
Reason: review the final scenes against Brad's brief and make only focused image corrections.


## Image series ready for Brad's review | 29 October 2026

Manifest v4.58, task CE-IMAGES-20261029-f4c8. Generation COMPLETE; five assets Review, not approved. Brad directly handed Codex the image step: trades-office scene matching supplied heatmap references, plus other workers/tasks. Saved: `01_Brand_System/Review/CE-IMAGES-20261029-f4c8/` (five original PNGs, README preview, full prompts, asset register and checks). Native 1672 × 941, approximately 16:9; below the recorded 1920-pixel full-width hero minimum. Visually checked all five; copied files match generated source bytes. Website and source pictures unchanged. Blocked for hero use: larger file required. Acceptance pending. One next task: Brad reviews the five pictures and selects keepers/corrections. Prior Claude website flow/first-screen gates remain independent. Checkpoint: `00_Governance/Sessions/Checkpoints/2026-10-29-IMAGES-f4c8_IMAGES_COMPLETE.md`. Prompt: `00_Governance/Sessions/Prompts/2026-10-29-IMAGES-f4c8_IMAGE_REVIEW.md`. Save scope/exclusions: `01_Brand_System/Review/CE-IMAGES-20261029-f4c8/SAVE_RECEIPT.md` when complete.

Recommended next-session model: gpt-6.1-sol.
Reasoning level: medium.
Reason: compare finished images with Brad's visual brief and record focused corrections.



## Brand kit review fixes done; Impeccable full audit next

29 October 2026 Pacific/Auckland. CE-S307-LOGOKIT-20261028-9d2c, Stage 5 (S317). Manifest v4.57. Status: REVIEW, not approved. Done: fixes from `DESIGN_CRITIQUE.md` and `IMPECCABLE_SECOND_OPINION.md` applied to the kit (pages 01, 04, 07, 08, 09, 10, cover, `kit.css`, `examples/ex.css`, setup plan, flyer, social, signature, colour in use, newsletter); record and held items in `00_Governance/Reviews/CE-S307-LOGOKIT-20261028-9d2c/FIXES_RECORD.md`. Held for Brad: logo chapter changes, image slots, signature real details, animated mark choice. Checks: kit check and wrap check clean; not looked at by eye after edits: pages 04, signature, colour in use, newsletter. Next: Impeccable full audit, 7 sessions, read-only, with a coverage ledger: `00_Governance/Sessions/Prompts/2026-10-29-317-9d2c_IMPECCABLE_FULL_AUDIT.md`. Approval needed: none for the audit; Brad approves the kit as a whole later. Not committed.

## Brand kit design critique done; Brad reviews next

29 October 2026 Pacific/Auckland. CE-S307-LOGOKIT-20261028-9d2c, Stage 5 close (S316). Manifest v4.56. Status: REVIEW, not approved. Done: one impeccable design critique over the whole kit, findings only, `00_Governance/Reviews/CE-S307-LOGOKIT-20261028-9d2c/DESIGN_CRITIQUE.md` (12 ranked findings; top: examples index has no previews, picture slots empty, signature preview shows real contact details, cover contents squeeze at 375 px). No kit file changed. Next: Brad reviews the kit and the critique, picks fixes, approves the image plan, picks the animated mark (recommended Sweep), confirms signature details. Then a fixes session (Claude Sonnet 5.5). Not checked: most pages by eye at 375 px, Safari, Firefox, real phone, print, email apps, screen reader. Checkpoint: `00_Governance/Sessions/Checkpoints/2026-10-29-316-9d2c_DESIGN_CRITIQUE_DONE.md`. Prompt: `00_Governance/Sessions/Prompts/2026-10-29-316-9d2c_BRAND_KIT_REVIEW_FIXES.md`.

## Part B2 image plan written; one design critique next

29 October 2026 Pacific/Auckland. CE-S307-LOGOKIT-20261028-9d2c, Stage 5 Part B2. Manifest v4.55. Status: REVIEW, not approved. Built: `01_Brand_System/Current/LOGO_BRAND_KIT/IMAGES/` (`IMAGE_STYLE_GUIDE.md`, `CHATGPT_IMAGE_PROMPTS.md` with four "Paste into ChatGPT" prompts: website hero, article header, social post background, slide image; `IMAGE_REGISTER.md` with naming and a 10-point brand check; `OPENAI_TERMS_CHECK.md`; `INBOX/README.md`). OpenAI terms read 29 October 2026: Terms of Use effective 1 January 2026 and Services Agreement section 4 both say we own Output and OpenAI assigns its rights "if any"; Output "may not be unique". Changed: split layout note in `KIT/10-movement.html` and `MOVEMENT_RULES.md` item 6. Checks: kit check fails 0 on every chapter and example at 375 and 1200 (logo chapter's deliberate bad examples only, as before); wrap check TOTAL fails 0, negative control PASS; motion check 8 of 8 PASS with forced less motion (normal mode not re-run, only text changed). Not checked: no prompt run in ChatGPT, NZ copyright law on AI pictures, usage-policy likeness text, which ChatGPT plan Brad uses. Next: one impeccable design critique over the kit (own Sonnet session, findings only), then Brad reviews all of Part A and B. Approval needed: Brad approves the image plan at review. Checkpoint: `00_Governance/Sessions/Checkpoints/2026-10-29-315-9d2c_IMAGE_PLAN_WRITTEN.md`. Prompt: `00_Governance/Sessions/Prompts/2026-10-29-315-9d2c_DESIGN_CRITIQUE.md`.

## Part B4 animated mark options built; B2 image plan next

29 October 2026 Pacific/Auckland. CE-S307-LOGOKIT-20261028-9d2c, Stage 5 Part B4. Manifest v4.54. Status: REVIEW, not approved. Built: `01_Brand_System/Current/LOGO_BRAND_KIT/MOTION/` (`make_animated_mark.html`, `build_animated_mark.sh`, `check_results.txt`, `README.md` with Gmail hosting steps; `signature/` 3 GIFs at 96 px, `preview/` 3 GIFs at 240 px, `social/` 6 MP4s at 1080 px), "Animated mark" section in `KIT/10-movement.html`. Fixed: `KIT/motion.js` waiting state dimmed the centre ring; `TESTS/motion_check.html` now checks 27 rays and 4 fixed shapes; `MOVEMENT_RULES.md` corrected. Checks: GIF first and last frames equal the master (maxdiff 0); signature GIFs 47.1, 95.7, 66.8 KB; kit check fails 0 on 10-movement; wrap check TOTAL fails 0; motion check 8 of 8 PASS in both modes. Not checked: Gmail, Outlook, Apple Mail, phones, Safari, Firefox, real social posting. Next: Part B2 image plan (Claude). Approval needed: Brad picks the option at review (recommended Sweep); hosting waits for his go. Checkpoint: `00_Governance/Sessions/Checkpoints/2026-10-29-314-9d2c_ANIMATED_MARK_BUILT.md`. Prompt: `00_Governance/Sessions/Prompts/2026-10-29-314-9d2c_PART_B2_IMAGE_PLAN.md`.

## Part B3 movement built; B4 animated mark next

28 October 2026 Pacific/Auckland. CE-S307-LOGOKIT-20261028-9d2c, Stage 5 Part B3. Manifest v4.53. Status: REVIEW, not approved. Built: `01_Brand_System/Current/LOGO_BRAND_KIT/KIT/10-movement.html` (background mark, numbered steps, large figures, pull quote, section bands, split layout, fade and rise, waiting state, timing, less motion), `MOVEMENT_RULES.md`, `KIT/motion.js`, "Movement and interest" in `KIT/kit.css`, `TESTS/motion_check.html`; Movement in the kit navigation and `KIT_PAGES`. Checks: kit check fails 0 on 10-movement at 375 and 1200 px; wrap check TOTAL fails 0; motion check 7 of 7 PASS in normal and less-motion modes; one fault found and fixed (skipped blocks stayed hidden). Not checked: real phone, Safari, Firefox, print, screen reader, real Reduce motion settings, a person reading it. Next: Part B4 animated mark (Claude). Approval needed: none until Part B is finished and critiqued. Checkpoint: `00_Governance/Sessions/Checkpoints/2026-10-28-313-9d2c_MOVEMENT_BUILT.md`. Prompt: `00_Governance/Sessions/Prompts/2026-10-28-313-9d2c_PART_B4_ANIMATED_MARK.md`.

## Part B1 icons built; B3 movement next

28 October 2026 Pacific/Auckland. CE-S307-LOGOKIT-20261028-9d2c, Stage 5 Part B1. Manifest v4.52. Status: REVIEW, not approved. Built: `01_Brand_System/Current/LOGO_BRAND_KIT/ICONS/` (24 Lucide 1.56.0 icons under ISC, originals and LICENSE in `lucide/`, our 1.75 line copies in `svg/`, sprite `ce-icons.svg`, `build_icons.py`, `ICON_REGISTER.md`), new chapter `KIT/09-icons.html`, `.ico` styles in `KIT/kit.css`, Icons in the kit navigation, `09-icons.html` in `TESTS/kit_check.js`. Brad said yes in chat to the download. Checks: see `KIT/README.md` section "Icons, Part B1" and the S312 checkpoint. Not checked: real phone, Safari, Firefox, print, Office apps with the SVGs, email apps (need PNG copies, not built), screen reader, a person reading it. S312 close-out was cut short by a usage limit and finished the same day. Next: Part B3 movement (Claude). Approval needed: none until Part B is finished and critiqued. Checkpoint: `00_Governance/Sessions/Checkpoints/2026-10-28-312-9d2c_ICONS_BUILT.md`. Prompt: `00_Governance/Sessions/Prompts/2026-10-28-312-9d2c_PART_B3_MOVEMENT.md`.

## Word templates built; Part B icons next

28 October 2026 Pacific/Auckland. CE-S307-LOGOKIT-20261028-9d2c, Stage 5, Word templates. Manifest v4.51. Status: REVIEW, not approved. Built: `01_Brand_System/Current/LOGO_BRAND_KIT/TEMPLATES/clarity-engine-letter.docx`, `clarity-engine-setup-plan.docx`, `clarity-engine-cheat-sheet.docx` and `TEMPLATES/build_word.js`; each linked from its example page. Checks: docx validator passed on all three; Word for Mac PDFs looked at page by page; no bold, italic, off-brand colours or PP fonts; kit check fails 0 on the three pages; wrap check TOTAL fails 0. Not done: Part B (moved to the next session at about 200,000 tokens). Not checked: Word on Windows, Google Docs, print, screen reader, a person using them. Next: Part B icons (Claude). Approval needed: none until Part B is finished and critiqued. Checkpoint: `00_Governance/Sessions/Checkpoints/2026-10-28-311-9d2c_WORD_TEMPLATES_BUILT.md`. Prompt: `00_Governance/Sessions/Prompts/2026-10-28-311-9d2c_PART_B_ICONS.md`.

## Brand kit version 2, Part A finished; Part B design next

28 October 2026 Pacific/Auckland. CE-S307-LOGOKIT-20261028-9d2c, Stage 5 Part A finish. Manifest v4.50. Status: REVIEW, not approved. Built: PowerPoint template `LOGO_BRAND_KIT/TEMPLATES/clarity-engine-slides.pptx` (nine layouts, validated, checked slide by slide in PowerPoint for Mac; script `TEMPLATES/build_slides.js`; pptxgenjs installed in the scratchpad only with Brad's yes). Ten remaining pages looked at at 375 and 1200 px; six faults fixed (list numbers, signature preview, pager margins, wrong pager links, Slate on kōwhai 4.12 to 1, index footer). Checks: wrap "TOTAL fails 0"; kit check 44 runs clean apart from the logo chapter's deliberate examples. Brad's order: Part B design next, then one impeccable critique over everything, then his review. Brand kit files saved to git; the shared records are held because they carry other sessions' unsaved entries. Next: Word templates for letter, setup plan and cheat sheet (Brad said yes), then Part B design (Claude). Decision needed: confirm signature contact details. Checkpoint `00_Governance/Sessions/Checkpoints/2026-10-28-310-9d2c_PART_A_FINISHED.md`; prompt `00_Governance/Sessions/Prompts/2026-10-28-310-9d2c_PART_B_DESIGN.md`.

## Brand kit version 2, Part A built; PowerPoint waits on an install yes

28 October 2026 Pacific/Auckland. CE-S307-LOGOKIT-20261028-9d2c, Stage 5 Part A. Manifest v4.49. Status: REVIEW, not approved. Built: sentence wrap rule (`LOGO_BRAND_KIT/SENTENCE_WRAP_RULE.md`, `TESTS/wrap_sentences.py`, `TESTS/wrap_check.html`, 0 fails over 66 runs), do and do not grouped, background mark proposal (`LOGO_RULES.md` section 11), Examples chapter (`KIT/08-examples.html`) and 14 example pages in `KIT/examples/`. Kit check clean on 21 pages at 375 and 1200 px. Not built: the .pptx (pptxgenjs not installed; install needs Brad's yes). Not looked at by eye: 10 pages, listed in the checkpoint. Not saved to git (folder untracked, holds fonts). Next: Part A finish, PowerPoint file (Claude). Decision needed: Brad's yes to install pptxgenjs locally; confirm the contact details in the signature draft. Checkpoint `00_Governance/Sessions/Checkpoints/2026-10-28-309-9d2c_PART_A_BUILT.md`; prompt `00_Governance/Sessions/Prompts/2026-10-28-309-9d2c_PART_A_FINISH_PPTX.md`.

## Brand kit version 2 asked for; real examples next

28 October 2026 Pacific/Auckland. CE-S307-LOGOKIT-20261028-9d2c, Stage 4 review. Manifest v4.48. Status: kit REVIEW, not approved. Brad approved and Claude made the `LOGO_CHAPTER.html` whole-pixel fix and back links (recheck: only deliberate "do not" examples fail). Brad asked for version 2 with real examples of every common media type, a sentence wrap rule, grouped do and do not, PowerPoint, email signature, icons, images, movement, a background mark device and an animated mark. Next: Stage 5 Part A (Claude, Opus 5.5 high). Prompt: `00_Governance/Sessions/Prompts/2026-10-28-308-9d2c_BRAND_KIT_V2.md`. Checkpoint: `00_Governance/Sessions/Checkpoints/2026-10-28-308-9d2c_BRAND_KIT_FEEDBACK.md`. Not saved to git (untracked folder holds fonts).

## Brand kit built; Brad reviews

28 October 2026 Pacific/Auckland. CE-S307-LOGOKIT-20261028-9d2c, Stage 4. Manifest v4.47. Status REVIEW. Created `01_Brand_System/Current/LOGO_BRAND_KIT/KIT/` (index, 01-idea, 03-colour, 04-type, 05-layout, 06-buttons, 07-applications, kit.css, README.md) and `LOGO_BRAND_KIT/TESTS/kit_check.js`, `kit_check.html`. Logo chapter is the approved `LOGO_CHAPTER.html`, linked. Checks: headless Chrome at 375 and 1200 px, cover and six chapters 0 broken images, 0 heavy text, 0 sideways scroll, 0 logo faults. Found: approved `LOGO_CHAPTER.html` renders part-pixel logos; fix needs Brad's yes. Licence warning kept off visual pages at Brad's request; lockup still not for public use. Not checked: phone, Safari, print, email apps, screen reader, a person reading it. Not saved to git (untracked folder holds fonts). Next: Brad reviews the kit. Record: `00_Governance/Reviews/CE-S307-LOGOKIT-20261028-9d2c/REVIEW.md`. Prompt: `00_Governance/Sessions/Prompts/2026-10-28-308-9d2c_BRAND_KIT_REVIEW.md`. Checkpoint: `00_Governance/Sessions/Checkpoints/2026-10-28-308-9d2c_BRAND_KIT_BUILT.md`.

## Logo rules approved; Stage 4 brand kit next

28 October 2026 Pacific/Auckland. CE-S307-LOGOKIT-20261028-9d2c, Stage 3 complete. Manifest v4.46. Status APPROVED by Brad in chat (D-LOGORULES-307-9d2c): lockup measurements, rules, logo chapter, web and email standard, master files. Public use of the lockup still waits on a licence. Created in `01_Brand_System/Current/LOGO_BRAND_KIT/`: `MASTER_FILES/LOCKUP_REVIEW.html`, `LOGO_RULES.md`, `LOGO_CHAPTER.html`, `HTML_EMAIL_STANDARD.md`; updated `MASTER_FILES/README.md`. Licence: Brad confirmed no PP Neue Gstaad Logo Licence exists and said to move on; lockup not for public use. Checks: measurements recomputed from BUILD_REPORT, pages loaded with 0 broken images, no sideways scroll at 375 px. Not checked: phone, Safari, print, email apps, a reader. Not saved to git (`01_Brand_System/Current/` untracked, holds fonts). Next: Stage 4 (`00_Governance/Sessions/Prompts/2026-10-28-307-9d2c_STAGE4_BRAND_KIT.md`). Record `00_Governance/Reviews/CE-S307-LOGOKIT-20261028-9d2c/REVIEW.md`.

## Master logo files built; lockup measurements wait on Brad

28 October 2026 Pacific/Auckland. CE-S307-LOGOKIT-20261028-9d2c, Stage 3 first half. Manifest v4.45. Status REVIEW, NOT SAFE TO USE (licence). Brad approved Title case (D-CASE-307-9d2c) and the SOURCE_VECTOR mark as master (D-MARKMASTER-307-9d2c). Created `01_Brand_System/Current/LOGO_BRAND_KIT/MASTER_FILES/` (4 SVGs, 48 PNGs, favicon set, scripts, README); script check 54 checked, 0 failed. Licence: Pangram EULA 2.8 needs a Logo Licence; the Starter Pack (PPF-#125085) does not appear to include one; not confirmed with Pangram. Open: lockup review and Brad's approval of the measurements, LOGO_RULES.md, the logo chapter, the HTML and email standard. Not checked: phone, Safari, print, email, a person reading it. Record: `00_Governance/Reviews/CE-S307-LOGOKIT-20261028-9d2c/REVIEW.md`. Checkpoint: `00_Governance/Sessions/Checkpoints/2026-10-28-307-9d2c_MASTER_FILES_BUILT.md`. Prompt: `00_Governance/Sessions/Prompts/2026-10-28-307-9d2c_STAGE3B_LOCKUP_AND_RULES.md`.

## Wordmark locked: PP Neue Gstaad Regular

28 October 2026 Pacific/Auckland. CE-S307-LOGOKIT-20261028-9d2c, Stage 2b closed. Status: wordmark font ACCEPTED by Brad in chat (D-WORDMARK-307-9d2c); no dot treatment. Created in `01_Brand_System/Current/LOGO_BRAND_KIT/WORDMARK_OPTIONS/`: `ROUND2B_FONTS.html`, `ALL_FONTS.html`. Not approved: master files, logo rules, licence (unknown). Next: Stage 3, `00_Governance/Sessions/Prompts/2026-10-28-307-9d2c_STAGE3_MASTER_FILES.md`.

## Wordmark options ready; Brad picks one

28 October 2026 Pacific/Auckland. CE-S307-LOGOKIT-20261028-9d2c, Stage 2. Manifest v4.45. Status REVIEW, approval pending. Created in `01_Brand_System/Current/LOGO_BRAND_KIT/WORDMARK_OPTIONS/`: `OPTIONS.html`, `RECOMMENDATION.md`, `options.js`, `checks.html`, `run_checks.sh`, `results/checks.json`, `results/checks.js`, `pictures/options_1x.png`, `pictures/options_2x.png`. Four options beside the real mark: A Heading voice (PP Frama Regular), B Quiet lowercase (PP Neue Montreal Medium), C Editorial (PP Editorial New, not in the locked set), D Echo dot (PP Neue Montreal Medium with the i dots matching the mark's small dot). Recommendation: D; runner-up A. Checks by script: strokes inside the ray width for all four; ink against the mark A 56%, B 64%, C 51%, D 65%; C's thinnest stroke 0.8 px at a 16 px name. Minimum lockup: mark 32 px in code. Not checked: phone, Safari, print, email, a reader, font licences. Not changed: mark, website, form, pointer files. Not saved to git: `01_Brand_System/Current/` is untracked and the task said commit nothing. Next: Brad picks; then Stage 3, prompt `00_Governance/Sessions/Prompts/2026-10-28-307-9d2c_STAGE3_MASTER_FILES.md`; checkpoint `00_Governance/Sessions/Checkpoints/2026-10-28-307-9d2c_WORDMARK_OPTIONS_DONE.md`.

## Logo audit done; Brad reviews Stage 1

28 October 2026 Pacific/Auckland. CE-S307-LOGOKIT-20261028-9d2c. Manifest v4.44. Status: Stage 1 ACCEPTED by Brad in chat 28 October 2026 (D-LOGOAUDIT-307-9d2c); this accepts the audit only, not any logo file. Stage 2 next. Created in `01_Brand_System/Current/LOGO_BRAND_KIT/`: `AUDIT/DEFECTS.md`, `AUDIT/AUDIT_SHEET.html`, `AUDIT/pictures/` (sharpness sheet and 8 before and after pictures), `TESTS/` (render, analyse, run script, fixture, results). Record `00_Governance/Reviews/CE-S307-LOGOKIT-20261028-9d2c/REVIEW.md`. Finding: the black SVG renders sharp at every size; blur comes from pages shrinking the 1987 px PNG, showing the mark below about 64 screen pixels, and typing the name in six fonts (fake bold in the colour pages, `build_kits.py` line 208). Next: Stage 2 wordmark options after Brad accepts Stage 1. Update: Brad supplied the original vector and owns the mark (rotated copies in `LOGO_BRAND_KIT/SOURCE_VECTOR/`, Review), so no redraw is needed. Not changed: website, form, pointer files, mark. Not saved to git: `01_Brand_System/Current/` is untracked.

## Colour identity built; Brad picks a direction

28 October 2026 Pacific/Auckland. CE-S306-COLOURIDENTITY-20261028-9d2c. Manifest v4.43. Status DRAFT, approval pending. Created in `01_Brand_System/Current/COLOUR_IDENTITY/`: `STRATEGY.md`, `RECOMMENDATION.md`, `COMPARE.html`, `DIRECTION_A/`, `DIRECTION_B/`, `DIRECTION_C/` (each `kit.html`, `values.md`), `TESTS/` (scripts, `results.txt`, `results.json`). Review record: `00_Governance/Reviews/CE-S306-COLOURIDENTITY-20261028-9d2c/REVIEW.md`. Checks: 0 approved text pairs under 4.5 in all three; 0 mud flags; pages no overflow at 375 px. Not checked: print, email dark mode, a reader, screen reader. Recommendation: A Kōwhai; runner-up C Bush. Replaces the second background pass of S304. Next: Brad picks. Nothing committed; fonts folder is not git-ignored, never add it.

## Colour review done; Brad decides next

28 October 2026 Pacific/Auckland. CE-S304-COLOUR-20261028-9d2c. Manifest v4.42. Status DRAFT, approval pending. Created in `01_Brand_System/Current/COLOUR_REVIEW/`: `ANALYSIS.md`, `PALETTE_RECOMMENDED.md`, `PROPOSED_BS1_DRAFT_3_COLOUR_CHANGES.md`, `COMPARISON_SHEET.html`, `results.txt`, `scripts/palette_tests.py`. Record `00_Governance/Reviews/CE-S304-BRANDBASICS-20261028-9d2c/COLOUR_REVIEW.md`. Recommendation: keep main colours, merge two greys and two rules (12 values). Checks: script run, sheet seen in the browser pane (greyscale view); not tested: real print, email dark mode, human readers. BS1-draft-2, logo, fonts, website, form and pointers unchanged. Not saved to git. Next: Brad confirms the palette or names changes. Prompt `00_Governance/Sessions/Prompts/2026-10-28-304-9d2c_COLOUR_DECISION_APPLY.md`.

## Fonts locked; colour review next

28 October 2026 Pacific/Auckland. CE-S304-BRANDBASICS-20261028-9d2c. Manifest v4.41. Status REVIEW. Brad confirmed in chat: PP Frama Regular headings, PP Neue Montreal Regular reading text (Medium emphasis, Italic) are locked (D-FONTS-LOCKED-304-9d2c; `01_Brand_System/Current/FONT_DECISION.md`). Selection only: production use of the PP files stays unpermitted until Brad supplies the Pangram order number, plan and licence terms; nothing copied or installed. The specification as a whole is not accepted: Brad wants the colour palette examined as a high-end graphic designer would, in a new session, before sign-off (CE-S304-COLOUR-20261028-9d2c). Draft 2 `01_Brand_System/Current/BS1-draft-2/BRAND_SYSTEM.md` carries the lock; pointer changes wait. Not saved to git. Prompt `00_Governance/Sessions/Prompts/2026-10-28-304-9d2c_COLOUR_REVIEW.md`.

## Brand basics drafted; Brad reviews next

28 October 2026 Pacific/Auckland. CE-S304-BRANDBASICS-20261028-9d2c. Manifest v4.40. Status REVIEW (draft, not accepted). Created in `01_Brand_System/Current/`: `BS1-draft-1/BRAND_SYSTEM.md`, `ASSET_REGISTER.md`, `CONFLICTS.md`, `CONSUMERS.md`, `REVIEW_SHEET.html`, and four copied logo files in `assets/` (SHA-256 match to originals). Seven conflicts have recommendations. Checks: 28 contrast pairs by script; sheet seen in a browser at 1280 px and 375 px, brand fonts loaded, no sideways scroll; no source file changed. Not tested: screen reader, print proof, Word, Google Docs, email. Checker script not built. Not approved: the specification, pointer changes, logo change, website, templates, form restyle, release, publication. Not saved to git; save lock unreadable, held. Record `00_Governance/Reviews/CE-S304-BRANDBASICS-20261028-9d2c/REVIEW.md`; checkpoint `00_Governance/Sessions/Checkpoints/2026-10-28-304-9d2c_BRAND_BASICS_DRAFTED.md`; next `00_Governance/Sessions/Prompts/2026-10-28-304-9d2c_BRAND_ACCEPT.md`.

## Brand basics planned before the form pass

28 October 2026 Pacific/Auckland. CE-S304-BRANDBASICS-20261028-9d2c. Manifest v4.39. Status REVIEW. Changed: prompts and checkpoint only; no brand or form files changed. Brad confirmed (chat): settle the brand basics first in a new session, then the form pass (now CE-S305-FORMSTYLE-20261028-4e7a). Aim: one locked source of truth for inbound and outbound visual media. Draft authority covers creating `01_Brand_System/Current/` as Review; logo change, website work, templates, deletion, publication and pointer changes wait for Brad's acceptance of the exact versioned specification. Not tested: nothing built yet. Not saved to git. Next: `00_Governance/Sessions/Prompts/2026-10-28-304-9d2c_BRAND_BASICS.md`; checkpoint `00_Governance/Sessions/Checkpoints/2026-10-28-304-9d2c_BRAND_BASICS_PLANNED.md`.

## F1 to F20 decided; style guide application to the form next

28 October 2026 Pacific/Auckland. CE-S303-RELEASE-20261027-f1a3. Manifest v4.38. Status REVIEW. Changed: RELEASE_CHECK.md (sections "Approval walk-through" and "Decision"); no form code changed. Brad passed three Mac checks. Decision D-F1-F20-DECIDED-303-f1a3: F1 to F9 and F11 to F20 approved, F10 rejected. New findings F21 to F24 (wording, quick up and down, Assigned sections layout, owner heading) and no visual hierarchy. Brad directed (chat) that the current design guide be applied to the discovery form's look and wording in one pass; this covers the form only, not the website, logo choice, release, client-run delivery, account instruction text or publication. Not tested: phone width, screen reader, a real owner who is not Brad. Not approved: release, client-run delivery, account instruction text, publication, B1, B2, T7. Not saved to git. Next: Claude applies the style guide; prompt `00_Governance/Sessions/Prompts/2026-10-28-303-f1a3_APPLY_STYLE_GUIDE_TO_FORM.md`; checkpoint `00_Governance/Sessions/Checkpoints/2026-10-28-303-f1a3_F1_F20_DECIDED.md`.

## View confusion F18 to F20 fixed; Brad checks on his Mac next

28 October 2026 Pacific/Auckland. CE-S303-RELEASE-20261027-f1a3. Manifest v4.37. Status REVIEW. Changed: discovery form `02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/web/app.js` and `web/style.css` (originals with hashes in `revisions/CE-S303-RELEASE-20261027-f1a3/originals_f18_f20/`); RELEASE_CHECK.md section "View confusion fixes". Brad confirmed the recommended path. F19 band on Brad's view, F20 sign-in change notice, F18 explaining line; F1 and Back to top tested. 151 Python tests OK, 16 save and 8 retention checks; seen in a browser on a throwaway copy. Not tested: phone width of the band, screen reader, real focus event on Brad's Mac. Not approved: F1 to F20, release, client-run delivery, account instruction text, publication. B1, B2, T7 wait for Brad. Next: Brad checks the form on his Mac and approves or rejects F1 to F20. Checkpoint: `00_Governance/Sessions/Checkpoints/2026-10-28-303-f1a3_VIEW_CONFUSION_FIXED.md`. Prompt: `00_Governance/Sessions/Prompts/2026-10-28-303-f1a3_APPROVE_F1_TO_F20.md`.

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

29 October 2026, S318: audit session 1 (kit web pages) done, findings `00_Governance/Reviews/CE-S307-LOGOKIT-20261028-9d2c/AUDIT_S1_KIT_PAGES.md`, ledger `00_Governance/Reviews/CE-S307-LOGOKIT-20261028-9d2c/AUDIT_LEDGER.md`. Next: audit session 2 (public website), prompt `00_Governance/Sessions/Prompts/2026-10-29-318-9d2c_AUDIT_S2_WEBSITE.md`. Nothing approved, nothing in the kit changed.

29 October 2026, S319: audit session 2 (public website, `01_Brand_System/Website_v8_1_TypeUI_Working_Copy/`) done, 21 findings `00_Governance/Reviews/CE-S307-LOGOKIT-20261028-9d2c/AUDIT_S2_WEBSITE.md`; ledger rows 43 to 109 (67 listed, 58 looked at, 46 with findings, 9 not checked). Top: brand not applied to the site; `01_Brand_System/Current/CONSUMERS.md` line 10 understates this; build labels on reader pages; contact form sends nothing; privacy page not a real policy. The website folder is untracked in git and was not named in this manifest until now. Next: audit session 3 (discovery form and web apps), prompt `00_Governance/Sessions/Prompts/2026-10-29-319-9d2c_AUDIT_S3_FORM.md`, checkpoint `00_Governance/Sessions/Checkpoints/2026-10-29-319-9d2c_AUDIT_S2_DONE.md`. Nothing approved, nothing in the website changed.

29 October 2026, S320: audit session 3 (discovery form, `02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/`) done, 16 findings `00_Governance/Reviews/CE-S307-LOGOKIT-20261028-9d2c/AUDIT_S3_FORM.md`; ledger rows 110 to 147 (38 listed, 29 looked at, 19 with findings, 9 not checked). Top: brand not applied (scheduled CE-S305 form style pass never run); reports show internal codes and use Helvetica and Liberation Sans; wrong-link page shows Brad's steps to owners; "Which other part?" condition fault. The form's S303 F18 to F20 edits in `web/app.js` and `web/style.css` are still uncommitted. Older Client-facing forms and the pack tool were listed, not checked: not named as current. Next: audit session 4 (print and office documents), prompt `00_Governance/Sessions/Prompts/2026-10-29-320-9d2c_AUDIT_S4_PRINT.md`, checkpoint `00_Governance/Sessions/Checkpoints/2026-10-29-320-9d2c_AUDIT_S3_DONE.md`. Nothing approved, nothing in the form changed.

29 October 2026, S321: audit session 4 (print and office documents) done, 14 findings `00_Governance/Reviews/CE-S307-LOGOKIT-20261028-9d2c/AUDIT_S4_PRINT.md`; ledger rows 148 to 166 (19 listed, 18 looked at, 17 with findings, 1 not checked: paper print needs Brad's yes). Top: kit A4 pages print onto extra sheets (phone hint in `ex.css` prints); the five website cheat sheet PDFs are in the old brand with internal codes and staff notes; the setup plan has no section 2 (Word and HTML); brand fonts are not inside the Office files, so other computers swap fonts, and embedding waits on the font licence. Next: audit session 5 (email, social and screen backgrounds), prompt `00_Governance/Sessions/Prompts/2026-10-29-321-9d2c_AUDIT_S5_EMAIL_SOCIAL.md`, checkpoint `00_Governance/Sessions/Checkpoints/2026-10-29-321-9d2c_AUDIT_S4_DONE.md`. Nothing approved, no kit, template, website or form file changed.

29 October 2026, S322: audit session 5 (email, social and screen backgrounds) done, 12 findings `00_Governance/Reviews/CE-S307-LOGOKIT-20261028-9d2c/AUDIT_S5_EMAIL_SOCIAL.md`; ledger rows 167 to 186 (20 listed, 20 looked at, 15 with findings, 4 clean). Top: the email signature uses the old looping draft GIF that `MOTION/README.md` says not to use; almost every reader sees Arial, not the brand fonts; the master signature carries contact details Brad has not confirmed; the email standard covers only the logo; no usable social, banner, video or card files exist. Not checked: Gmail, Outlook, phone mail, real posting, a real call (each needs Brad's yes). Next: audit session 6, movement and pictures (Claude). Prompt `00_Governance/Sessions/Prompts/2026-10-29-322-9d2c_AUDIT_S6_MOVEMENT_PICTURES.md`. Nothing changed outside the audit and handoff files.

29 October 2026, S323: audit session 6 (movement and pictures) done, 14 findings `00_Governance/Reviews/CE-S307-LOGOKIT-20261028-9d2c/AUDIT_S6_MOVEMENT_PICTURES.md`; ledger rows 187 to 224 (38 listed, 38 looked at, 29 with findings, 9 clean). Top: every Burst moving-mark file has an unplanned second flicker (the build script reuses old Pulse frames); the lockup, not yet cleared for public use (no Logo Licence), sits in the signature, newsletter, Word and slide templates; ChatGPT pictures (1672 px) are smaller than the 1920 px hero and slide sizes; the slide prompt asks for the banned "pointing at the screen"; the 16 px favicon is a grey blob. Icons and logo PNGs clean. Not checked: Safari, Firefox, real phones, a real dark tab bar, real social posting, Reduce motion in a full browser (headless Chrome only). Next: audit session 7, across all media (Claude, Opus 5.5). Prompt `00_Governance/Sessions/Prompts/2026-10-29-323-9d2c_AUDIT_S7_ACROSS_MEDIA.md`. Nothing changed outside the audit and handoff files.

29 October 2026, S324: audit session 7 (across all media) done, the last; 12 findings `00_Governance/Reviews/CE-S307-LOGOKIT-20261028-9d2c/AUDIT_S7_ACROSS_MEDIA.md`; ranked fix list for all 105 findings `AUDIT_SUMMARY.md`; ledger rows 225 to 249 (25 listed, 25 looked at, 17 with findings, 5 clean, 3 confirming). Top: two brands both called current (AGENTS.md design pointer leads to the v1.0 guide with Satoshi, Instrument Sans and #ffd64e, while the kit uses PP fonts and Kowhai; `values.md` still "Proposal only", `CONFLICTS.md` still recommends #ffd64e); `LOGO_RULES.md` forbids the lockup in public (line 15) and prescribes it for website, email and documents (lines 29, 30, 135); movement, fonts, contact details and the business description each differ by medium. Next: Brad answers decisions D1 to D5, then Claude runs F1. Brad confirmed the recommended path in chat on 29 October 2026 (D-AUDITORDER-324-9d2c): decisions D1 to D5 first, then fix sessions F1 to F6 in order. This permits F1 only after D1 to D5 are answered; each later fix session still needs his review of the one before. Nothing fixed, nothing approved. Not checked this session: no new screen, print or app checks (text and rule comparison only).

29 October 2026, S325: Brad answered D1 to D5 in chat. D-ONEBRAND-325-9d2c (D1): the kit in `01_Brand_System/Current/` is the one current brand; the v1.0 style guide is retired. Permits F2 to update AGENTS.md, `CURRENT_DESIGN_GUIDE.md` and `DESIGN_GUIDE_HISTORY.md` to match, after Brad reviews F1. D-LOGOLICENCE-325-9d2c (D2): Brad holds and settles the logo licence himself; the logo with the name stays in the templates as designed, and licence matters are not raised again. D-ANIMMARK-325-9d2c (D3): Sweep is the animated mark; Pulse and Burst kept as history. D-FONTLICENCE-325-9d2c (D4): Brad bought the fonts and settles any terms himself; giving clients PDFs is fine; no licence notes go on pages or assets. D-CONTACT-325-9d2c (D5): one public contact, m +64 22 854 9696, e brad@clarityengine.co.nz. F1 (safety) done: email signature Version 2 now uses the new Sweep logo with the name (`EMAIL_SIGNATURE/ce-lockup-anim-sweep-96.gif`, 61.7 KB, 205 frames, shown at 198 x 48) in place of the old looping draft (finding 5.1), in `signature.html` and `KIT/examples/signature-preview.html`; Burst build fault fixed (6.1): `MOTION/build_animated_mark.sh` empties its frame folder and stops on a wrong frame count, Burst now 191 frames (GIF) and 151 (video) with one fade; `make_animated_mark.html` gained `logo=lockup`; `MOTION/README.md` updated. Findings 4.4, 6.2 and 7.2 closed by D2 and D4, no change. Finding 6.7 was already fixed in commit c4331247. Findings 2.20 and 3.15: current website `01_Brand_System/Website_v8_1_TypeUI_Working_Copy` (working copy, not approved or published) and the discovery form's S303 fixes, `Tests/` and `originals_accept_fix/` saved to git with Brad's yes; the form's `revisions/` (352 MB, nested repository copies) left out and stays on this Mac. Checks: build check passed every file; name area identical in all 205 frames; signature opened in the browser pane, both images load. Later in S325, at Brad's request: signature details now come first, then the logo, then a confidentiality line and a print line with a leaf icon (`EMAIL_SIGNATURE/ce-icon-leaf-16px@2x.png`, from Lucide 'leaf', ISC); phone, email and website share one size (14 px) and colour (#005860). Checked in the browser pane at desktop and 375 px: all images load, no sideways scroll. Not checked: Gmail, Outlook, phone mail, a real sent email. Next: Brad reviews the signature, then Claude runs F2 brand records. Prompt `00_Governance/Sessions/Prompts/2026-10-29-325-9d2c_F2_BRAND_RECORDS.md`. Checkpoint `00_Governance/Sessions/Checkpoints/2026-10-29-325-9d2c_F1_SAFETY_DONE.md`.

29 October 2026, S326: F2 brand records done after Brad confirmed F1 in chat. The pointer chain now leads every session to the kit in `01_Brand_System/Current/` (D-ONEBRAND-325-9d2c); v1.0 retired, kept unchanged. Colour decision: Direction A, Kōwhai, Approved. Licence-hold wording removed from logo and font rules and file comments (D-LOGOLICENCE-325-9d2c, D-FONTLICENCE-325-9d2c). Changed: `AGENTS.md` (design section line 205); `01_Brand_System/CURRENT_DESIGN_GUIDE.md` (rewritten: kit is current, v1.0 retired); `01_Brand_System/DESIGN_GUIDE_HISTORY.md` (new 29 October row; v1.0 and v8.1 rows marked retired); `01_Brand_System/Current/COLOUR_IDENTITY/DIRECTION_A/values.md` (Approved, colour decision written); `CONFLICTS.md` (superseded); `CONSUMERS.md` (2.2 line fixed, pointer row done); `FONT_DECISION.md` (7.4 fallback line fixed, hold wording removed); `BS1-draft-2/BRAND_SYSTEM.md` (note: kit wins); `LOGO_BRAND_KIT/LOGO_RULES.md` (section 0 removed), `HTML_EMAIL_STANDARD.md`, `KIT/README.md`, `MASTER_FILES/README.md`, `MASTER_FILES/LOCKUP_REVIEW.html`, `MASTER_FILES/svg/ce-*.svg` (4 file comments), `MASTER_FILES/scripts/build_svg.py` (notice text); `04_Memory_and_Knowledge/PROJECT_CONTEXT.md`, `11_Training_and_Adoption/User_Guide/design-guide.md`, `USER_GUIDE.md` (pointers). Checks: old-brand grep over AGENTS.md and pointer files, only retired lines left; 59 links in changed files resolve, 0 missing; 4 SVGs parse; build_svg.py compiles. Not done: website, form and PDFs still in the old brand (F4); `WORDMARK_OPTIONS/RECOMMENDATION.md` and `BS1-draft-1` left as history; user guide section "Give Claude the approved preparation task" is stale. Next: Brad reviews F2, then Claude runs F3. Checkpoint `Sessions/Checkpoints/2026-10-29-326-9d2c_F2_RECORDS_DONE.md`; prompt `Sessions/Prompts/2026-10-29-326-9d2c_F3_KIT_TEMPLATES.md`.

29 October 2026, S327: F3a done (Claude Sonnet 5.5, no helpers; Brad confirmed the F3a/F3b split). Fixed: 4.1 print (1, 1, 1, 5 pages), 4.3 setup plan section 2 and a Word contents field, 4.8 field guide, 1.1 to 1.6 kit pages, movement words for Sweep (7.3, 6.9, 6.10, 6.6); 6.3, 6.4, 6.8 were already fixed. Checks: kit_check and wrap_check pass; Word for Mac 5 pages. Left for F3b: 4.5 to 4.7, 4.9 to 4.13, 5.4 to 5.9. Checkpoint `Sessions/Checkpoints/2026-10-29-327-9d2c_F3A_KIT_DONE.md`, prompt `Sessions/Prompts/2026-10-29-327-9d2c_F3B_TEMPLATES.md`. Review state unchanged: nothing approved.

29 October 2026, S328: F3b done (Claude Sonnet 5.5, no helpers; Brad approved the size estimate). Fixed and re-checked: 4.5, 4.6, 4.7, 4.12, 4.13 (slides, PowerPoint for Mac PDF, 9 slides, brand fonts only), 4.9, 4.10, 4.11 (Word for Mac PDF: letter 1, cheat sheet 1, setup plan 5 pages), 5.4 (email rules section, status Review), 5.8 (newsletter), 5.5, 5.6, 5.9 (social, measured at real size), and the signature page's Still logo and Moving rows. Kit check 0 faults, wrap check 0 fails. Not done: 5.2 wording, 1.7 sender line, 5.10 (F6); no test email sent. Checkpoint `00_Governance/Sessions/Checkpoints/2026-10-29-328-9d2c_F3B_DONE.md`. Next: Brad reviews F3b, then F5 discovery form (prompt `00_Governance/Sessions/Prompts/2026-10-29-328-9d2c_F5_FORM.md`); F4 website restyle waits for Brad's website scope.

29 October 2026, S329: F5 done (Claude Sonnet 5.5, no helpers; Brad approved the size estimate). Fixed and re-checked in the browser: 3.1 to 3.7, 3.9 to 3.14, 7.7 on the form; 151 tests pass. Not done: 3.12 AI wording shown twice; JavaScript-off page and PDF pages by eye not checked. Next: F4 (Opus, needs website scope) or F6. Checkpoint: `Sessions/Checkpoints/2026-10-29-329-9d2c_F5_DONE.md`.

29 October 2026, S330: F6 done (Claude Sonnet 5.5, no helpers; Brad said go in chat). Fixed: 1.8, 1.10 to 1.16, 2.14, 3.8 and 7.10 on the form, 4.10 (already met), 5.7, 5.10 to 5.12, 6.5, 6.11 to 6.14, 7.8, 7.10 to 7.12. Checks: wrap_check 0 fails, kit_check clean, 151 form tests, tap sizes measured at 375 px, videos and favicon read back. Not done: 3.12; website bars and blanks (F4); real tab, phone, email apps. Next: F4 (Opus 5.5, needs website scope). Checkpoint: `Sessions/Checkpoints/2026-10-29-330-9d2c_F6_DONE.md`.
29 October 2026, S331: F4a website frame restyle done (Claude Opus 5.5, no helpers; Brad gave scope and said go in chat). Kit colours, fonts, logo and 4 px corners on 5 stylesheets and 21 pages; one menu with Blog; one gold moment per view; blog list rebuilt and article template added; side bars removed. Review and copy suggestions: `Reviews/CE-S307-LOGOKIT-20261028-9d2c/F4_WEBSITE_REVIEW.md` (Review). Checks: browser at desktop and 375 px on 4 pages, 0 broken local references. Not done: copy picks, PDFs (F4b), privacy, contact form, other pages by eye. Next: Brad reviews the site; then F4b (Sonnet 5.5). Checkpoint: `Sessions/Checkpoints/2026-10-29-331-9d2c_F4A_FRAME_DONE.md`.
29 October 2026, S332: TypeUI package moved to the current kit (Claude Opus 5.5, no helpers; Brad asked in chat). 13 files in `01_Brand_System/Website_v8_1_TypeUI_Working_Copy/.agents/skills/typeui-design-system/` now describe Kōwhai colours, PP Frama and PP Neue Montreal, kit logo, 4 px corners, one menu and the one-gold-moment rule (Review). v8.1 package kept in `01_Brand_System/TypeUI_v8_1_Design_Package_Review/`. Online TypeUI copy unchanged; upload waits for Brad. TypeUI MCP pending project approval. F4b shelved until website work is done (Brad). Brad rule: design reviews use impeccable audit, distill, polish, harden. Next: website audit with impeccable (Opus 5.5). Checkpoint: `Sessions/Checkpoints/2026-10-29-332-9d2c_TYPEUI_PACKAGE_DONE.md`.
29 October 2026, S333: website audit with impeccable done (Claude Opus 5.5, no helpers; Brad asked in chat). TypeUI MCP now connected and signed in; nothing uploaded. Score 15/20 (Good); 14 fix items (2 P1, 6 P2, 6 P3) in `Reviews/CE-S307-LOGOKIT-20261028-9d2c/F4_WEBSITE_AUDIT.md` (Review). Site unchanged. Checks: in-browser measure on 22 pages at 1280 and 375 px, 7 screenshots. Not checked: 200% text, keyboard, screen reader, real phone; impeccable scanner add-ons installed in the skill folder (Brad approved) and full scan run. Next: Brad approves fix list, then fixes (Sonnet 5.5). Checkpoint: `Sessions/Checkpoints/2026-10-29-333-9d2c_WEBSITE_AUDIT_DONE.md`.
29 October 2026, S333 decision D-AUDITFIX-333-9d2c: Brad approved in chat all P1 and P2 website audit items (1 to 8) and keeping the curved header notch as a written exception to 4 px corners. P3 items not approved. Next: fixes in a new session (Sonnet 5.5).

29 October 2026, S334: website audit fixes done (Claude Sonnet 5.5, no helpers). Items 1 to 8 of `Reviews/CE-S307-LOGOKIT-20261028-9d2c/F4_WEBSITE_AUDIT.md` applied to the website working copy; notch exception written into the kit README and the TypeUI package. Measured on 22 pages at 1280 and 375 px: taps 44 px or more, text 12 px or more, one gold block at 800 and 1080 px tall. Score 17/20. Record: `Reviews/CE-S307-LOGOKIT-20261028-9d2c/F4_WEBSITE_FIX_RECORD.md`. P3 items 9 to 14, copy picks, F4b PDFs and TypeUI upload still wait for Brad. Next: Brad reviews the fixed site (Sonnet 5.5).29 October 2026, S335: website proof v1 and visitor journey written (Claude Opus 5.5, no helpers; Brad said "make the proof" in chat). Journey: `Reviews/CE-S307-LOGOKIT-20261028-9d2c/F4_JOURNEY_STRATEGY.md` (Review). Proof: `01_Brand_System/Website_Proof_v1/` (Review): ink hero with the mark's rays sweeping gold, the four steps in the first screen, a Kōwhai task section, the 15-minute ask moved to the end. Working copy unchanged. Checked: 1280x800 first screen holds promise, action and four steps; 375 px has no sideways scroll; reduced motion shows everything; taps 44 px or more; text 12 px or more. Breaks the 78 percent pale rule, the one-gold rule and the no-loop movement rule; Brad decides. Not checked: Safari, Firefox, real phone, no-script view by eye. Next: Brad compares older, current and proof and confirms the direction (Opus 5.5).
29 October 2026, S335 (update): Brad rejected the proof (giant mark, too much orange, his picture removed, numbered steps). Proof kept as history only. Next: flow and calls-to-action fix on the current site, keeping his pictures; palette is a separate later choice. Feedback saved to Claude memory.
29 October 2026, S335 (later): home page plan, palette check and what-still-holds answer written (`Reviews/CE-S307-LOGOKIT-20261028-9d2c/F4_HOME_PLAN_AND_PALETTE.md`). Checked: website colours sit in one settings line (style.css line 7) plus 9 values in two files; logo black and white only; icons take any colour; fonts locked. Nothing built. Next: Brad confirms the page plan and palette path.
29 October 2026, S335 decision D-HOMEPLAN-335-9d2c: Brad confirmed in chat the home page plan and palette fix (white page, no pale tints, Tide as whole sections, gold for buttons only), from `Reviews/CE-S307-LOGOKIT-20261028-9d2c/F4_HOME_PLAN_AND_PALETTE.md`. Kit colour rules not yet rewritten. One-screen picture: `01_Brand_System/Website_Picture_v1/`. Next: Brad picks white or ink first screen.
29 October 2026, S335 (final): Brad rejected the one-screen pictures (button repeated the next heading). Keep the full-width people picture, redrawn as an NZ trades office; prompt in `01_Brand_System/Current/LOGO_BRAND_KIT/IMAGES/CHATGPT_IMAGE_PROMPTS.md` section 5. Next: first-screen copy architecture as words, then Brad's new image.
29 October 2026, S335: Brad's requirement: Claude, Gemini, ChatGPT, Grok and Copilot logos in the home first screen for credibility. Logo files exist in the working copy assets. Planned, not built.

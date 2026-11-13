# CLARITY ENGINE - MASTER BUILD MANIFEST

## Form renamed and setup plan part 2 built; Brad reviews | 14 November 2026 | CE-FORMNAME-PART2-20261113

- Done: form named "Business assessment" to match T01 (Brad confirmed 14 Nov). Part 2 built: refuse unfinished or unpermitted form, open-question lines removed, plan-name check, protection page from the new ticks. Three samples rebuilt. Branch `claude/form-platforms-chatgpt-20261030` pushed at 903bc42f.
- Changed: `pack.py`, `web/index.html`, `web/app.js`, `START_HERE.html`, `model.py` (towns hint), four test files, `02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/revisions/CE-SETUPPLAN-PART2-20261114/REVIEW.md` with samples and screenshots; checkpoint `Sessions/Checkpoints/2026-11-14-FORM_NAME_AND_PART2_BUILT.md`; prompt `Sessions/Prompts/2026-11-14-SETUP_PLAN_PART2_REVIEW.md`.
- Checks: 226 tests, the same 7 local add-on failures as before. Samples at 375 px and 1000 px, no sideways scrolling.
- Status: part 2 Review. Open for Brad: privacy terms still say "this discovery".
- Next: setup plan part 2 review, Brad with Claude (Sonnet 5.5, medium).

## Form questions accepted; name match and part 2 next session | 13 November 2026, 11:58 PM | CE-FORMQUESTIONS-20261113, D-FORMQUESTIONS-BUILD-20261113, CE-FORMNAME-PART2-20261113

- Done: Brad accepted the four question shapes (D-FORMQUESTIONS-BUILD-20261113). Open: form title "Business Discovery" vs website "Business assessment" (T01). Brad: fix the match and do setup plan part 2 in a new session.
- Changed: REVIEW.md approval note; checkpoint `Sessions/Checkpoints/2026-11-13-FORM_QUESTIONS_ACCEPTED_PART2_QUEUED.md`; prompt `Sessions/Prompts/2026-11-13-FORM_NAME_AND_SETUP_PLAN_PART2.md`.
- Status: question-change build Accepted (name fix open). Part 2 not started.
- Approval needed: which shared name (recommend Business assessment), then Brad reviews part 2 samples after build.
- Next: form name match and setup plan part 2, Claude (Opus 5.5, high).

## Four form question changes built; waiting on Brad | 13 November 2026, 11:54 PM | CE-FORMQUESTIONS-20261113, D-FORMQUESTIONS-20261113

- Done: plan approved (D-FORMQUESTIONS-20261113). Ranking, marketing split, privacy ticks and frustrations ticks built; old answers kept for Brad; mock updated; screenshots 01 to 04 taken.
- Changed (form branch `claude/form-platforms-chatgpt-20261030`, not committed this step): `model.py`, `web/app.js`, `test_completeness.py`, `test_first_corrections.py`, `test_app.py`, `test_privacy.py`, `test_four_corrections.py`; `revisions/CE-FORMQUESTIONS-20261113/` (CHANGE_PLAN, REVIEW, screenshots); mock and READ_THROUGH under CE-FORMCONTEXT. Checkpoint `Sessions/Checkpoints/2026-11-13-FORM_QUESTION_CHANGES_BUILT.md`.
- Status: build Review. Checks: 79 related tests pass. Not in this session: setup plan part 2, release, publication.
- Approval needed: Brad reviews the four screenshots.
- Next: build review with Brad, Claude (Sonnet 5.5, medium). Prompt `Sessions/Prompts/2026-11-13-FORM_QUESTION_CHANGES_BUILT_REVIEW.md`.

## Form wording approved; question-change plan ready | 13 November 2026, 11:40 PM | CE-FORMWORDING-20261113, CE-FORMQUESTIONS-20261113, D-FORMWORDING-20261113

- Done: Brad approved wording and screenshots 05 to 10 (D-FORMWORDING-20261113). Short plan written for ranking, three-way split and two tick lists.
- Changed: `revisions/CE-FORMCONTEXT-20261113/READ_THROUGH.md` (Approved); new `revisions/CE-FORMQUESTIONS-20261113/CHANGE_PLAN.md` on form branch `claude/form-platforms-chatgpt-20261030`. Checkpoint `Sessions/Checkpoints/2026-11-13-FORM_WORDING_APPROVED_AND_QUESTION_PLAN.md`.
- Status: wording Approved; question-change plan Review. No code built for the four changes.
- Approval needed: Brad approves the change plan before build.
- Next: plan review with Brad, then build if approved, Claude (Opus 5.5, high). Prompt `Sessions/Prompts/2026-11-13-FORM_QUESTION_CHANGES_PLAN_REVIEW.md`.

## Form wording applied; waiting on Brad's review | 13 November 2026, 11:10 PM | CE-FORMWORDING-20261113

- Done: wording and hints from Brad's walkthrough choices are in the form; facilitator notes on every main section for Brad only; workflow builder field hints; screenshots 05 to 10 retaken with the mock framing shop.
- Changed (form branch `claude/form-platforms-chatgpt-20261030`, not committed this step): `model.py`, `outputs.py`, `web/app.js`, `browser_check.mjs`, `test_collaboration_browser.cjs`; `revisions/CE-FORMCONTEXT-20261113/` (READ_THROUGH, mock, screenshots). Checkpoint `Sessions/Checkpoints/2026-11-13-FORM_WORDING_FIXES_APPLIED.md`.
- Status: wording Review. Checks: 83 related tests pass; two known local-file failures elsewhere. Not in this session: ranking, three-way split, two tick lists.
- Approval needed: Brad reviews the wording screenshots.
- Next: wording review with Brad, Claude (Sonnet 5.5, medium). Prompt `Sessions/Prompts/2026-11-13-FORM_WORDING_REVIEW.md`.

## Form wording chosen, two build sessions prepared | 13 November 2026, 10:55 PM | CE-FORMWORDING-20261113, CE-FORMQUESTIONS-20261113

- Done: Brad chose wording for 14 unclear questions in chat (table in `READ_THROUGH.md`). Not applied to the form yet.
- Next: session 1 applies the wording fixes (`Sessions/Prompts/2026-11-13-FORM_WORDING_FIXES_APPLY.md`, Sonnet 5.5, medium). Session 2 plans and builds the ranking, the three-way split and two tick lists (`Sessions/Prompts/2026-11-13-FORM_QUESTION_CHANGES.md`, Opus 5.5, high).
- Approval needed: Brad approves the plan for session 2 before it is built.

## Form context edits done, mock answers ready | 13 November 2026, 10:55 PM | CE-FORMCONTEXT-20261113, D-FORMCONTEXT-20261113

- Done: heading is "Your response" for clients and "Brad's view" for Brad (with a small explanation); Summary section has a lead-in, plain questions with examples, and a Brad-only Ask / Check / Write down note; full mock answers for an invented framing shop; read-through list written.
- Changed (form branch `claude/form-platforms-chatgpt-20261030`, not committed): `model.py`, `outputs.py`, `web/app.js`, `browser_check.mjs`, `test_collaboration_browser.cjs`; new `revisions/CE-FORMCONTEXT-20261113/` (READ_THROUGH.md, mock/, screenshots/). Checkpoint `Sessions/Checkpoints/2026-11-13-FORM_CONTEXT_EDITS_DONE.md`.
- Status: edits Review; read-through list Review (nothing fixed yet). Checks: 84 related tests pass; 7 other tests fail only because PNG/PDF libraries and local files are missing here. Not run: two-person browser test, phone width.
- Approval needed: Brad reviews the form with full answers and approves which read-through items to fix.
- Next: review with Brad, Claude (Sonnet 5.5, medium). Prompt `Sessions/Prompts/2026-11-13-FORM_FULL_ANSWERS_REVIEW.md`.

## Form moved to the document style, no teal | 10 November 2026, 7:20 PM | CE-FORMSTYLE-NOTEAL-20261110, D-NOTEAL-DOCS-20261110

- Done: form fonts restored in the worktree (font files were missing); 6 November colour change merged into the form branch; part 1 boxes made quiet; form restyled to the guide and document style (lilac record band, mint current section and chosen answers, pale grey still open, yellow must-know, one gold main button); teal removed from links in the form, setup plan builder and style guide; three setup plan samples rebuilt (link colour only).
- Decision: D-NOTEAL-DOCS-20261110, Brad in chat ("I hate the teal tbh", then "approved"). Website unchanged.
- Changed (form branch `claude/form-platforms-chatgpt-20261030`): `web/style.css`, `web/app.js`, `pack.py`, three sample plans, part 1 `REVIEW.md`. Main copy: `01_Brand_System/Current/GUIDE_AND_DOCUMENT_STYLE.md`; checkpoint `00_Governance/Sessions/Checkpoints/2026-11-10-FORM_RESTYLE_NO_TEAL.md`; prompt `00_Governance/Sessions/Prompts/2026-11-10-FORM_PART1_REVIEW_RESTYLED.md`.
- Status: form look Approved; part 1 wording and logic still Review; part 1 screenshots out of date. Checks: 55 of 55 setup plan and form tests; browser check at laptop width. Not checked: phone width, Node browser test, contrast on each fill.
- Approval needed: Brad reviews part 1 once the screenshots are retaken.
- Next: retake part 1 screenshots, then part 1 review with Brad, Claude (Sonnet 5.5, medium).

## Finish the form first: part 1 built; waiting on Brad | 10 November 2026, 5:55 PM | CE-FORMFIRST-PART1-20261110, D-SETUPPLAN-FORMFIRST-20261110

- Done: one completeness rule in the form (`model.py`), sent by the server with the session, each save and shared-response updates; section open counts with links, a last page listing every open question ("Leaving a question blank is fine" removed; "I have finished" only when nothing is open); Brad's three states on the managed record; four questions rewritten (two retired, three replaced by new questions; old answers kept and shown to Brad beside the new question, nothing guessed; older links gain the new questions).
- Changed (form branch `claude/form-platforms-chatgpt-20261030`): `model.py`, `server.py`, `collaboration.py`, `web/app.js`, `web/style.css`, `test_completeness.py` (new, 23 tests), `test_first_corrections.py` (one count, 147 to 154). New: `revisions/CE-FORMFIRST-20261110/REVIEW.md` and 16 screenshots with browser notes. `pack.py` unchanged. Main copy: checkpoint `00_Governance/Sessions/Checkpoints/2026-11-10-FORM_FIRST_PART1_BUILT.md`; prompt `00_Governance/Sessions/Prompts/2026-11-10-FORM_FIRST_PART1_REVIEW.md`; `FIND_IT.md` (one line); CE-136 (one evidence line for CE-OPP-136-03). Scope summary unchanged (build within the approved plan).
- Status: part 1 Review. Setup plan step 1 stays Review. Checks: 198 tests before, 221 after, same 9 local-file failures; Playwright Chromium screenshots at 375 px and 1000 px (no sideways scroll; open-question links focus the question); owner read-through of the last page (one wording change), not a trial. Not checked: shared response in a browser, Node browser scripts, real phone, screen reader, real owner.
- Found, not changed: the "Which towns, regions or countries" hint mentions an "I don't know yet" choice owners do not have.
- Approval needed: Brad reviews part 1; approval permits part 2 (setup plan refuses an unfinished form, shared permission check, "Still to find out" removed, samples rebuilt).
- Next: finish the form first, part 1 review, Brad with Claude (Sonnet 5.5, medium).
- Saves (CE-130): b9612955, fa3b5d87, e6be6efc, dd521ae6 on `claude/form-platforms-chatgpt-20261030`, pushed and matched to the remote. b4ea6119 on `claude/website-rethink-20261104` (7 shared records), pushed and matched to the remote. Then this receipt commit. Not a complete backup; other untracked files in the main copy are untouched.

## Finish the form first: plan approved | 10 November 2026, 4:55 PM | CE-SETUPPLAN-PURPOSE-20261110, D-SETUPPLAN-FORMFIRST-20261110

- Done: Brad set the rule that the main form must be complete before any document is made, and the form must list open questions; the fix belongs in the form, not the setup plan. Assessment and change plan written; Brad answered three definitions ("I don't know yet" stays open; Summary is his separate review; at least one workflow required) and approved the plan. "What we found" tidy left for later.
- Findings: form finish screen says "Leaving a question blank is fine"; `pack.py` builds from any record (CE-DEMO-03: 12 of 33 required answered); approved outputs plan never defined "finished"; four questions an owner cannot answer; setup plan builder skips the permission check the report uses.
- New: `02_Discovery/Review/CE-SETUPPLAN-PURPOSE-20261110/ASSESSMENT.md`, `CHANGE_PLAN.md` (Approved as a plan); checkpoint `00_Governance/Sessions/Checkpoints/2026-11-10-FORM_FIRST_PLAN_APPROVED.md`; prompt `00_Governance/Sessions/Prompts/2026-11-10-FORM_FIRST_PART1_BUILD.md`. Changed: `OUTPUTS_PLAN.md` on `claude/form-platforms-chatgpt-20261030` (two dated lines); `FIND_IT.md` (one line); scope summary v0.40.
- Status: change plan Approved; setup plan step 1 contents stay Review. No code changed. Checks: read-only counts against the three samples; no tests run (nothing built).
- Approval needed: none now. Brad reviews part 1 after it is built.
- Next: finish the form first, part 1 build (completeness check, form screens, four question rewrites), Claude (Opus 5.5, high).
- Saves (CE-130): 9799174b on `claude/website-rethink-20261104` (11 shared records, including the 3:55 PM purpose handover that was local only) and 0b82bab0 on `claude/form-platforms-chatgpt-20261030` (outputs plan), both pushed and matched to the remote. Then this receipt commit. Not a complete backup; other untracked files in the main copy are untouched.

## Setup plan purpose questioned by Brad | 10 November 2026, 3:55 PM | CE-SETUPPLAN-PURPOSE-20261110

- Done: Brad's feedback on the CE-DEMO-03 sample recorded; cause traced in the code (`model.py` lines 67 to 69 are main form questions that `pack.py` replays in the plan, with blanks listed as "Still to find out"); prompt and checkpoint written. No code, card or sample changed.
- Status: step 1 stays Review; Brad's feedback is not recorded as approval or rejection.
- New: prompt `00_Governance/Sessions/Prompts/2026-11-10-SETUP_PLAN_PURPOSE_REALIGN.md`; checkpoint `00_Governance/Sessions/Checkpoints/2026-11-10-SETUP_PLAN_PURPOSE_HANDOVER.md`.
- Approval needed: none yet. Brad agrees the purpose and the sorted list after the assessment.
- Next: setup plan purpose check and realignment, assessment first, Claude (Opus 5.5, high).
- Saves: local only, not committed.

## Setup plan step 1 built; three samples ready for Brad | 10 November 2026, 3:35 PM | CE-SETUPPLAN-STEP1-20261110, D-SETUPPLAN-CHANGEPLAN-20261110

- Done, Review, on `claude/form-platforms-chatgpt-20261030` (worktree `.claude/worktrees/chatgpt-business`), one commit per step, each pushed and read back: A c476f3eb main assessment form asks for every AI service with per-service plan, account and settings questions, work apps question, Claude Ultra, old records carried forward; B c08da06e three new "Check before setting up" topics under Protect first, "Your AI at a glance" and "Business rules this setup uses" pages, cards ChatGPT 1.4 and Claude 0.5; C 945bf043 one plan from several cards with service-named box ids and new refusals; D d35e6f35 review file.
- Review file: `02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/revisions/CE-SETUPPLAN-STEP1-20261110/REVIEW.md`, samples CE-DEMO-03 (ChatGPT Business), CE-DEMO-02 (Claude Team), CE-DEMO-04 (ChatGPT Business and Claude Pro). 11 building choices recorded there, including Codex shown as "Not used. Ask before anyone starts using it." rather than "not known", and one older test's question count changed.
- Checks: whole suite 183, 190, 195, 198 tests across the steps, the same 9 local-file failures each time (plan baseline 151 and 7 was out of date), no new failure; 15 new tests pass; one-service samples unchanged by step C; Cursor browser at 375 px and 1000 px (typing, picking, reload, print, header). Not run: Node browser checks (one already failing, two need settings the worktree lacks). Not done: paper print, other browsers, real phone, screen reader, real account or owner.
- Status: step 1 Review. Setup plan look and layout Approved (D-DOCHEADER-20261110); contents not approved.
- New: checkpoint `00_Governance/Sessions/Checkpoints/2026-11-10-SETUP_PLAN_STEP1_BUILT.md`; prompt `00_Governance/Sessions/Prompts/2026-11-10-SETUP_PLAN_STEP1_REVIEW.md`. Changed: `FIND_IT.md` (one line). Scope summary unchanged (v0.39).
- Approval needed: Brad reviews the three samples. Permits using the new questions, topics, pages and two-service plans in setup plans. Waiting: client use, step 2, card research (Claude recheck first, then ChatGPT), writing voice and design rules methods, training plan, button.
- Next: setup plan step 1 review with Brad, Claude.

## Setup plan change plan approved | 10 November 2026, 2:45 PM | CE-SETUPPLAN-CHANGEPLAN-20261110, D-SETUPPLAN-CHANGEPLAN-20261110

- Done: change plan `02_Discovery/Review/CE-SETUPPLAN-COVERAGE-20261110/CHANGE_PLAN.md` for step 1 (record and links): one page for Brad, then build detail (files, functions, new card keys `connected_apps`, `folders`, `permission_mode` and `record`, form fields `platform.services`, per-service account and settings fields, `platform.work_apps`, old-record carry-over, several-card join, tests). Pages stay at seven for one service: "Your AI at a glance" replaces Account profile; "Business rules this setup uses" replaces Account instructions and keeps its content.
- Brad (chat question form, 2:38 PM), D-SETUPPLAN-CHANGEPLAN-20261110: tick-all form change; new topics printed "Check before setting up" with record boxes, each first asking whether there is one yet (Brad: may be no folder or no folder with the right content); Claude Ultra added as "Check before setting up"; Claude card recheck first, then ChatGPT, after step 1 and before step 2; "Approve with my answers above", assuming the work begins with the main assessment form. Build order changed so the form is step A.
- Status: change plan Approved as a plan. Setup plan contents still not approved; look and layout Approved (D-DOCHEADER-20261110).
- Checks: every change traces to one of Brad's five coverage answers; every new topic "Not checked" until researched; 32 builder tests named must-still-pass, two counted expectations changing with reasons; full suite baseline on the builder worktree 151 Python tests, 144 pass, 7 fail from local-only files a worktree lacks (PDF add-ons, logo file, blank database), no new failure allowed. Em dashes 0. Read-through as a non-technical owner, not a trial.
- Changed: scope summary v0.39, `FIND_IT.md` (one line). New: checkpoint `00_Governance/Sessions/Checkpoints/2026-11-10-SETUP_PLAN_CHANGE_PLAN_APPROVED.md`; prompt `00_Governance/Sessions/Prompts/2026-11-10-SETUP_PLAN_STEP1_BUILD.md`. Builder branch untouched.
- Waiting: card research beyond "Check before setting up", step 2, writing voice and design rules methods, client use, training plan, button.
- Next: setup plan step 1 build on the builder branch, Claude.

## Setup plan coverage assessed; Brad agreed the recommendation | 10 November 2026, 2:10 PM | CE-SETUPPLAN-COVERAGE-20261110, D-SETUPPLAN-COVERAGE-20261110

- Done: assessment `02_Discovery/Review/CE-SETUPPLAN-COVERAGE-20261110/ASSESSMENT.md` with evidence `BACKGROUND.md` (local sources and provider pages read on the day, with dates). Coverage table for eight AI products and surfaces against nine setup areas; business documents table; recommendation; five questions.
- Findings: browser use well covered; Claude Desktop with Cowork, ChatGPT desktop with Work, Claude Code and Codex barely covered; no record of linked folders, connected apps or permission setting (Claude Auto by default on Pro, Max, Ultra, Team; ChatGPT Business apps on by default); writing voice, design style rules and AI policy not named; form takes one AI service per business; October Claude guide pair (Review) folder, voice and visual material not carried across.
- Brad (chat question form, 2:05 PM), D-SETUPPLAN-COVERAGE-20261110, all five recommended: one plan per business covering every AI service; coding tools "used / not used" only; writing voice and design style rules as own documents named on a "Business rules this setup uses" page; trusted folders, connected apps and permission setting recorded in the plan under "Protect first", folder rules from the AI policy; record and links first, step-by-step later. Permits planning only.
- Status: assessment complete; setup plan contents still not approved; look and layout Approved (D-DOCHEADER-20261110).
- Changed: CE-136 (evidence for CE-OPP-136-02), `FIND_IT.md` (one line), scope summary v0.38. New: checkpoint `00_Governance/Sessions/Checkpoints/2026-11-10-SETUP_PLAN_COVERAGE_AGREED.md`; prompt `00_Governance/Sessions/Prompts/2026-11-10-SETUP_PLAN_CHANGE_PLAN.md`.
- Checks: every product statement has a dated source; every gap names where it would go; em dashes 0; read-through as a non-technical owner, not a participant trial. Not done: any real account or app check; several pages read as search extracts (marked).
- Waiting: building, form change, card research and early card recheck, writing voice and design rules methods, client use, training plan, button.
- Next: setup plan change plan (planning only), Claude.

## Document header approved; setup plan coverage reopened for a new session | 10 November 2026, 1:10 PM | D-DOCHEADER-20261110, CE-SETUPPLAN-COVERAGE-20261110

- Brad (chat, 12:57 PM): "approved"; the setup plan's look and layout "looks great". Raised: no coverage of Cowork, Claude Desktop, Claude Code, ChatGPT desktop versus browser, Codex, the trusted folder linked to a desktop app project, brand voice or design style rules; separate documents should still be named in the setup plan; assess in a new session before continuing.
- Done: "Document header" added to `01_Brand_System/Current/GUIDE_AND_DOCUMENT_STYLE.md` (Approved, D-DOCHEADER-20261110; header colour means the kind of document, the one exception to colour rule 2); reference build moved to commit fbeb1a56. Scope summary v0.37. CE-CARD-CHATGPT-BUSINESS `REVIEW.md` records the approval.
- Status: setup plan look and layout Approved; contents not approved, coverage reopened. Typing boxes stay in the builder as designed.
- New: checkpoint `00_Governance/Sessions/Checkpoints/2026-11-10-SETUP_PLAN_COVERAGE_HANDOVER.md`; prompt `00_Governance/Sessions/Prompts/2026-11-10-SETUP_PLAN_COVERAGE_ASSESSMENT.md`.
- Next: setup plan coverage assessment in a new session (assessment only, no building).

## Setup plan header: logo left, kind of document right; label alignment fixed | 10 November 2026, 12:50 PM | CE-CARD-CHATGPT-BUSINESS-20261104 follow-on

- Brad (chat, two screenshots): fix band alignment; logo and "AI Setup Plan" on one line; business name below, larger, one line; coloured block with icon top right marks the kind of document (setup plan green, training guide purple).
- Done, Review: builder header (lockup left, mint block with the setup icon right, equal height); business name sized by length; label bands line up with their boxes; samples use the main copy's fonts. Both samples rebuilt; 32 tests pass; checked at 375 px and 1000 px.
- Approval needed: the header, and a style guide exception so a header colour can mean the kind of document (locked rule 2 gives each colour one meaning).
- Changed: worktree `pack.py`, `test_setup_plan.py`, both samples, CE-CARD-CHATGPT-BUSINESS `REVIEW.md`; checkpoint and prompt from 12:30 PM updated in place (new sections).
- Next: unchanged. Brad reviews the two samples, now including the header.

## Setup plan typing boxes for every topic, ready for Brad; brand kit v13 confirmed; v13 audit leftovers fixed | 10 November 2026, 12:30 PM | CE-CARD-CHATGPT-BUSINESS-20261104 follow-on, CE-BRANDKIT-V13-20261109, CE-WEB-V13-DOCSTYLE-20261107

- Brad (chat form): brand kit v13 records correct (CE-BRANDKIT-V13-20261109 confirmed); `GUIDE_AND_DOCUMENT_STYLE.md` line 14 left as is; smaller stage lines and matching band side text; change the repeated second screen; "I am relying on you adhering to copy and design best practices, and with impeccable I should be able to trust these things being done accurately and correctly!"
- Setup plan (D-FORMNEXT-20261109), Review: every topic has boxes and on/off choices from the platform card's write-down list; "Check before setting up" topics get one "What you found" box; What we found covers every topic, numbered as in the steps; Claude Team sharing findings typed once and listed once. ChatGPT card 1.3, Claude card 0.4. Branch `claude/form-platforms-chatgpt-20261030`, commit 330911ee, pushed and verified.
- Website, mockup only: stage lines 24 / 20 px; band side text 21 px in both bands; new second-screen sentence; walkthrough heading "From enquiry to paid invoice" (best-practice call, not Brad's pick). COPY_CHANGES items 55 to 58; `AUDIT_2026-11-09.md` and `DESIGN.md` type list updated.
- Changed: worktree `pack.py`, `platform_cards/chatgpt.json`, `platform_cards/claude.json`, `test_pack.py`, `test_setup_plan.py`, CE-CARD-CHATGPT-BUSINESS `REVIEW.md`; v13 `index.html`, `site.css`, `COPY_CHANGES.md`, `AUDIT_2026-11-09.md`; `DESIGN.md`; CE-136. New: samples CE-DEMO-03 chatgpt-1.3 and CE-DEMO-02 claude-0.4; checkpoint `00_Governance/Sessions/Checkpoints/2026-11-10-SETUP_PLAN_BOXES_READY.md`; prompt `00_Governance/Sessions/Prompts/2026-11-10-SETUP_PLAN_BOXES_REVIEW.md`.
- Checks: 32 tests pass; samples built with no warnings; typed, picked, reloaded and printed in the Cursor browser. Website at 1440 px and 375 px, no sideways scroll, detector unchanged (12 known). Not done: other browsers, real phones, screen reader, real account or owner.
- Approval needed: Brad approves the boxes for the other topics (permits use in setup plans; not client use, output 2 or the button).
- Next: Brad reviews the two setup plan samples.

## Website v13: Impeccable audit and fixes; "About Brad" link removed | 9 November 2026, 11:15 PM | CE-WEB-V13-DOCSTYLE-20261107

- Brad (chat, 11:03 PM): "why is the copy on this page so large"; audit for copy consistency and layout with Impeccable; remove "About Brad". Mockup only.
- Answer: normal text 18 px and openers 21 px follow DESIGN.md; the outlier was the "Working with us" paragraph at 32 px. Audit record: `01_Brand_System/Website_Mockup_v13_Document_Style/AUDIT_2026-11-09.md` (13 findings).
- Brad's choices (chat form): quote comes after the free chat, before the assessment (D-WEBV13-QUOTE-20261109). Fixed: "About Brad" removed; paragraph at opener size; "First safe" opener ("agree your setup plan", no quote); email switch "AI with no setup / Clarity Engine setup"; close button "Book a free chat"; "We read every answer" once; animation says "AI", not "agent" or "trained". COPY_CHANGES items 48 to 54.
- Left as they are: stage lines at 32 px, walkthrough heading size, band side-text sizes, the repeated message on the first two screens. Brad ticked "Other" on sizes with no text.
- Changed: v13 `index.html`, `site.css`, `site.js` (comment), `assets/enquiry-animation.html`, `COPY_CHANGES.md`. New: `AUDIT_2026-11-09.md`, checkpoint `00_Governance/Sessions/Checkpoints/2026-11-09-WEBSITE_V13_AUDIT.md`, prompt `00_Governance/Sessions/Prompts/2026-11-09-AUDIT_LEFTOVERS_THEN_SETUP_PLAN_BOXES.md`.
- Checks: 1440 px headless Chrome, 375 px Cursor browser; no sideways scroll; switches fit at 44 px; detector unchanged (12 known). Not done: other browsers, real phones, screen reader.
- Next: unchanged. Setup plan typing boxes after the brand kit check; first ask Brad what "Other" meant on sizes.

## Website v13 setup row accepted; walkthrough confirmed; form track caught up | 9 November 2026, 9:15 PM | CE-WEB-V13-DOCSTYLE-20261107

- Brad (chat form, about 9:00 PM): accepts the "Your AI, set up" row with the calendar line "Your calendar connected, to help book meetings. You confirm each one." (D-WEBV13-SETUPROW-20261109); "Tailored setup" to name the same items; the builder walkthrough rework reads clearly, including the merged step sentences (D-WEBV13-WALK-20261109). Mockup only.
- Changed: v13 `index.html` (calendar line, "Tailored setup" sentence), `COPY_CHANGES.md` items 45 to 47.
- Checks: Cursor browser at about 500 px and 1440 px (emulated), both rows wrap cleanly; Impeccable detector identical to the pre-session copy (8 known ruled-line findings). Not done: other browsers, real phones, screen reader.
- Form track catch-up: this branch's records were behind `claude/form-platforms-chatgpt-20261030`. Already approved there: setup plan format, 3 November (dd13c1be); Claude Team entry and admin steps (f7c67b11); ChatGPT Business admin steps in the banded layout with typing boxes and What we found page, 4 November (4a6c267d). Recorded next on 4 November: typing boxes for the other topics. Brad chose that as the next form task (D-FORMNEXT-20261109). Builder lives in worktree `.claude/worktrees/chatgpt-business`; that branch's own NEXT_SESSION is old.
- Open: brand kit v13 check not yet done by Brad (two questions). Email drafting, calendar help and daily brief are on the page but not built or tested; blocks publication only.
- New: checkpoint `00_Governance/Sessions/Checkpoints/2026-11-09-WEBSITE_V13_SETUP_ROW_ACCEPTED.md`, prompt `00_Governance/Sessions/Prompts/2026-11-09-BRANDKIT_CHECK_THEN_SETUP_PLAN_BOXES.md`.
- Next: Setup plan typing boxes, after a quick brand kit check. Model: Claude Opus 5.5, high.

## Website v13: setup step added to "What you get" | 9 November 2026, 8:45 PM | CE-WEB-V13-DOCSTYLE-20261107

- Status: Review, waiting on Brad. Brad (chat, 8:35 PM): "What you get" was missing the step after the setup plan where the client's environment is set up (brand voice, security and safety, email in their writing style, calendar for meeting bookings, daily brief).
- New row "Your AI, set up" after "Setup plan", with five points; lead line changed so the list is no longer described as documents only (COPY_CHANGES items 43 and 44). Wording is Claude's.
- Open: email drafting, calendar bookings and the daily brief are now described on the page, but none is a built, tested Clarity Engine method yet (AGENTS.md: the morning report must be defined and tested; integrations wait for their gates). Fine in a mockup; must be true before anything is published. The "Tailored setup" row in "First safe. Then useful." still lists only privacy settings, business instructions and voice.
- Changed: v13 `index.html`, `site.css` (`.setup-list`), `COPY_CHANGES.md`. New: checkpoint `00_Governance/Sessions/Checkpoints/2026-11-09-WEBSITE_V13_SETUP_ROW.md`, prompt `00_Governance/Sessions/Prompts/2026-11-09-SETUP_ROW_CHECK_THEN_WALKTHROUGH.md`.
- Checks: Cursor browser at 1280 and 390 px; row order, bullets and ruled lines correct. Not done: other browsers, real phones, Impeccable detector, full-page shots.
- Approval needed: Brad accepts the row wording, and says whether "Tailored setup" should list the same items.
- Next: Setup row check, then the walkthrough and brand kit questions still waiting.

## Website v13: builder walkthrough reworked | 9 November 2026, 7:49 PM | CE-WEB-V13-DOCSTYLE-20261107

- Status: Review, waiting on Brad. Brad (chat, 7:41 PM): the enquiry-to-invoice walkthrough was "atrociously designed, incredibly messy and unclear". Mockup only.
- Now one ruled list: heading, lead, switch and a "For this builder" tally on the left; eight steps on the right, each with its rating chip and one plain sentence. The switch changes only what happens at each step. Ratings key, counting sentence and fold-out detail removed; same facts kept (COPY_CHANGES items 39 to 42).
- Changed: v13 `index.html`, `site.css`, `site.js`, `COPY_CHANGES.md`, `SPEC.md`; `DESIGN.md` (Layout 4, Switch panel, Motion lines). New: `shots/walk-*.png`, checkpoint `00_Governance/Sessions/Checkpoints/2026-11-09-WEBSITE_V13_WALKTHROUGH_REWORK.md`, prompt `00_Governance/Sessions/Prompts/2026-11-09-WALKTHROUGH_CHECK_THEN_BRANDKIT.md`.
- Checks: 1440, 768 and 375 px in both views, no sideways scroll or script errors; works without script; Impeccable detector shows nothing new. Not done: other browsers, real phones, screen reader.
- Approval needed: Brad says the walkthrough reads clearly, and confirms the merged step sentences.
- Next: Walkthrough check, then brand kit v13 check (its questions still stand).

## Website v13: small "How we work" links removed | 9 November 2026, 7:45 PM | CE-WEB-V13-DOCSTYLE-20261107

- Brad (chat): remove the small teal "How we work" links; the page copy and the top menu should lead people on. Removed three (first screen, question band, "First safe. Then useful."); top menu and footer menu kept. Unused CSS removed.
- Changed: v13 `index.html`, `site.css`, `COPY_CHANGES.md` (item 38). v12 unchanged.
- Checks: 375 px no sideways scroll; "How we work" only in the top and footer menus; desktop section checked by eye. Shots in `shots/` not retaken.
- Next unchanged: Brand kit v13 check, then back to the form.

## Brand kit website records updated to v13 | 9 November 2026, 7:35 PM | CE-BRANDKIT-V13-20261109

- Status: Review, waiting on Brad. Website records only (D-WEBV13-LOOK-20261109); documents unchanged at Brad's instruction.
- Changed: `01_Brand_System/CURRENT_DESIGN_GUIDE.md` (website follows the document style, v13 is the reference), `01_Brand_System/Current/COLOUR_IDENTITY/DIRECTION_A/values.md` (website section added at the end; no colour value changed), `DESIGN.md` (rewritten for v13; v12 rules kept as Superseded), `01_Brand_System/DESIGN_GUIDE_HISTORY.md` (9 November row and rewind route), `01_Brand_System/Current/CONSUMERS.md` (rows 14 to 16), `FIND_IT.md` (v13 is the current website look). New: checkpoint `00_Governance/Sessions/Checkpoints/2026-11-09-BRANDKIT_V13_UPDATED.md`, prompt `00_Governance/Sessions/Prompts/2026-11-09-BRANDKIT_V13_CHECK_THEN_FORM.md`.
- Checks: every added hex is in v13 `site.css` or the document style; no change to `GUIDE_AND_DOCUMENT_STYLE.md`, `PRODUCT.md`, v12, v13 or any document file; links resolve (three older FIND_IT links point to another branch). `CONFLICTS.md` checked, unchanged.
- Blocked: `GUIDE_AND_DOCUMENT_STYLE.md` line 14 still says the website is "not yet" in the document style; file is protected. Flagged in `CURRENT_DESIGN_GUIDE.md`.
- Approval needed: Brad confirms the brand kit reads correctly; Brad says leave line 14 or allow a one-line change.
- Next: Brand kit v13 check, then back to the form (setup plan sample review or ChatGPT Business admin review, Brad picks).

## Brad keeps the v13 website look | 9 November 2026, 6:55 PM | D-WEBV13-LOOK-20261109

- Status: v13 look approved for the website (Brad, chat). First-screen gap at 1440 px left as it is. Mockup only; no publication, pricing, form wiring or other pages. Animation still a placeholder.
- Brad, 6:54 PM: "the documents have a style already and need to remain as is". The brand-kit update touches website records only; `GUIDE_AND_DOCUMENT_STYLE.md` and all forms, documents, guides and diagrams stay unchanged.
- Changed: `01_Brand_System/Website_Mockup_v13_Document_Style/README.md` (status line). New: checkpoint `00_Governance/Sessions/Checkpoints/2026-11-09-WEBSITE_V13_KEPT.md`, prompt `00_Governance/Sessions/Prompts/2026-11-09-BRANDKIT_V13_UPDATE.md`.
- Checks: none rerun (no page change). Still open: contrast, one gold per view and sideways scroll after the copy changes; other browsers and devices.
- Next: CE-BRANDKIT-V13-20261109, update the website records in the brand kit (`CURRENT_DESIGN_GUIDE.md`, a website section in `values.md`, `DESIGN.md`, history entry). Brad's choice, before returning to the main form, guides and training.
- Approval needed: Brad confirms the updated brand kit reads correctly.

## Website v13 copy says "we", ready for Brad's verdict | 9 November 2026, 5:30 PM | CE-WEB-V13-DOCSTYLE-20261107

- Status: Review. Brad: do not present Clarity Engine as a one-person business. First-screen Brad line removed; "You work with Brad" is now "Working with us" in Brad's wording; "I/me" changed to "we/us" in What happens first and two answers; "new things to try".
- Decision: "our team" allowed in website copy (Brad's own wording, 9 November 2026); never one-person still stands.
- Changed: v13 `index.html`, `site.css`, `COPY_CHANGES.md` (items 34 to 37), `README.md`, `shots/v13-1440.png`, `shots/v13-375.png`; `Website_Mockup_v13_Compare/index.html` (phone offsets, labels). Local only: `.impeccable/live/config.json` (live mode for v13; started and stopped, no annotations).
- Checks: shots retaken; desktop heights unchanged. Not rerun after the copy changes: contrast, one gold per view, sideways scroll (words only). Open: empty gap in the 1440 px first screen where the Brad line was.
- Approval needed: Brad keeps v13, keeps v12, or adjusts.
- Next: Website v13 verdict, prompt `00_Governance/Sessions/Prompts/2026-11-09-WEBSITE_V13_VERDICT.md`, checkpoint `00_Governance/Sessions/Checkpoints/2026-11-09-WEBSITE_V13_WE_VOICE.md`.

## Website v13 finished through Impeccable, ready for Brad | 9 November 2026, 3:15 PM | CE-WEB-V13-DOCSTYLE-20261107

- Status: Review. Completed through Impeccable (context, craft floor, polish): stage number tiles replaced by lilac stage-name bands; notes border, animation eyebrow and leftover keyframe removed; yellow heading lines and decorative hover underlines removed per Brad's "AI slop" rule (website only; documents keep the yellow topic line); hero proof box removed (box in a box).
- Changed: `01_Brand_System/Website_Mockup_v13_Document_Style/` (`site.css`, `site.js`, `index.html` comment, `assets/enquiry-animation.html`, `README.md`). New: `shots/v12-1440.png`, `v12-375.png`, `v13-1440.png`, `v13-375.png`; `01_Brand_System/Website_Mockup_v13_Compare/index.html`.
- Checks: no sideways scroll at 1440, 768, 375 px; 0 text below 4.5 to 1 (page and animation); one gold button per view; reduced motion starts the animation paused; brand fonts load. Not tested: Safari, Firefox, Edge, real phones, full keyboard, screen reader, no-JS, console.
- Approval needed: Brad keeps v13's look for the website, keeps v12, or adjusts. Keep v13 permits a separate brand kit and DESIGN.md update task; not publication.
- Next: Website v13 decision, prompt `00_Governance/Sessions/Prompts/2026-11-09-WEBSITE_V13_DECISION.md`, checkpoint `00_Governance/Sessions/Checkpoints/2026-11-09-WEBSITE_V13_READY_FOR_BRAD.md`.

## Website v13 started, paused for context | 9 November 2026, 2:25 PM | CE-WEB-V13-DOCSTYLE-20261107

- Status: In progress. Brad: enquiry pictures "average", keep the placeholder and move on. `01_Brand_System/Website_Mockup_v13_Document_Style/` created from v12, partly restyled in the document style, v5 animation placed in the "Fitted to your business" picture slot (copy in `assets/`, labels removed). `Website_Mockup_v13_Compare/` empty.
- Brad: never underline text decoratively ("AI slop"); added to AGENTS.md. Brad: the work must run through Impeccable; context loaded late and found faults (numbered stage tiles break PRODUCT.md rule 11, a 4 px coloured left border, an eyebrow in the animation, a leftover keyframe).
- Next: Website v13 through Impeccable, prompt `00_Governance/Sessions/Prompts/2026-11-09-WEBSITE_V13_IMPECCABLE_FINISH.md`, checkpoint `00_Governance/Sessions/Checkpoints/2026-11-09-WEBSITE_V13_STARTED.md`.
- Approval needed: none until the compare page is ready.

## Enquiry animation v5 accepted as a placeholder | 8 November 2026, 10:00 AM | CE-WORKFLOWMAP-20261107-c3a7

- Status: Review. Brad (chat): the Codex animation is not good enough but "for now lets just go with it so we can move on, I'll replace it later". Priority now is website sign-off, then back to the main form, guides and training.
- Placeholder: `09_Document_Templates/Review/CE-WORKFLOWMAP-20261107-c3a7/enquiry/v5/` (mp4, branded and portable HTML, website-fit preview). Not a master standard; no client use approved. Replacement is Brad's later job.
- Known gaps: "Example workflow" and "Illustrative workflow" labels on the poster (must go when placed on the website); Codex checks only. Local only, not saved to GitHub (never save `v5/frames/`, `v5/video-source/`, fonts).
- Next: one session builds website v13 in the document style with the animation placed, one compare page for Brad. Prompt `00_Governance/Sessions/Prompts/2026-11-08-WEBSITE_V13_WITH_ANIMATION.md`, checkpoint `00_Governance/Sessions/Checkpoints/2026-11-08-ENQUIRY_ANIMATION_V5_PLACEHOLDER.md`.
- Approval needed: Brad's verdict on v13 colours (keep v13, keep v12, adjust). Nothing live.

## Enquiry pictures handed to Codex or ChatGPT | 7 November 2026, 3:10 PM | CE-WORKFLOWMAP-20261107-c3a7

- Status: Review. Brad rejected `enquiry/enquiry-steps.html` (kept as history) and asked for a prompt for Codex or ChatGPT, which he finds better with visuals: mailbox screens for the emails, an AI agent window for the AI's work, the draft with "Approve and send" for Sam, "human in the loop" in the intro.
- New: `00_Governance/Sessions/Prompts/2026-11-07-ENQUIRY_VISUALS_CODEX.md` (links Brad's examples folder `01_Brand_System/Website - screenshots/Workflow examples/`), checkpoint `00_Governance/Sessions/Checkpoints/2026-11-07-ENQUIRY_VISUALS_HANDOFF.md`. Changed: `BACKGROUND.md` section 7d.
- Next: Brad runs the prompt in Codex or ChatGPT. Output goes to `09_Document_Templates/Review/CE-WORKFLOWMAP-20261107-c3a7/enquiry/v2/`. Codex does not commit; Claude reviews and saves after Brad's verdict.
- Approval needed: Brad's verdict on the new pictures. B2 not a master standard; no website, form or client use approved.

## Enquiry steps rebuilt simply (last attempt) | 7 November 2026, 3:15 PM | CE-WORKFLOWMAP-20261107-c3a7

- Status: Review. Brad said the three options were overcomplicated; this is the last attempt. New: `09_Document_Templates/Review/CE-WORKFLOWMAP-20261107-c3a7/enquiry/enquiry-steps.html`: four picture cards (Sarah emails, AI gets it ready, Sam as human in the loop approves, Sarah gets the reply) with "Next step" between them on phones. "Human in the loop" is in the intro.
- Options 2 and 3 renamed `NOT-THIS_option-2-handovers.html` and `NOT-THIS_option-3-sequence.html` (examples of what not to do); `build_enquiry.py` writes the new names. Option 1 kept as history. Changed: `BACKGROUND.md` section 7c, `FIND_IT.md`. New screenshots `enquiry/shots/enquiry-steps-1340.png`, `enquiry-steps-375.png`.
- Checks: 375 px is 375 of 375 px wide; brand fonts load; no price; nothing sent before Sam approves. Not checked: print, Safari, Firefox, screen reader, reader test.
- Recorded without asking Brad: hand-written HTML rather than diagram-design; rules check and "Message Sam" left out; Sarah's bands lilac.
- Approval needed: Brad accepts or rejects `enquiry-steps.html`. B2 not a master standard; no form change or client use approved.
- Next: Enquiry steps review (B2), prompt `00_Governance/Sessions/Prompts/2026-11-07-ENQUIRY_STEPS_REVIEW.md`, checkpoint `00_Governance/Sessions/Checkpoints/2026-11-07-ENQUIRY_STEPS_SIMPLE.md`. Parallel website v13 task unchanged.

## Enquiry to booking diagram options built | 7 November 2026, 2:30 PM | CE-WORKFLOWMAP-20261107-c3a7

- Status: Review. Completed: three options of Sam's enquiry to booking workflow in the document style, drawn with diagram-design from one form record: `09_Document_Templates/Review/CE-WORKFLOWMAP-20261107-c3a7/enquiry/option-1-swimlane.html`, `option-2-handovers.html`, `option-3-sequence.html`.
- New: `enquiry/record_enquiry.json` (`ce-managed-1`, passes `model.validate`), `enquiry/ai_fit_enquiry.json`, `enquiry/build_enquiry.py`, `enquiry/fonts.css`, `enquiry/shots/` (3 at 1340 px). Changed: `BACKGROUND.md` section 7b. Outside the project: `~/.diagram-design/profiles/clarity-engine.md` rewritten to the document style (approved in chat).
- Checks: `self_check.py` OK on all three; contrast 7.0 to 1 or better; true 375 px no page sideways scroll; brand fonts load; no price; nothing sent before Sam taps send; one family with the benchmark. Not checked: print, Safari, Firefox, screen reader, reader test.
- Recorded without asking Brad: Sarah is an outside handover recipient, not a form person; both rules-check branches are "only if"; third type is a sequence diagram.
- Approval needed: Brad picks one option (recommended: option 1). B2 not yet a master standard. No form change, rating field or client use approved.
- Next: Enquiry diagram choice (B2), prompt `00_Governance/Sessions/Prompts/2026-11-07-ENQUIRY_DIAGRAM_CHOICE.md`, checkpoint `00_Governance/Sessions/Checkpoints/2026-11-07-ENQUIRY_DIAGRAM_OPTIONS_BUILT.md`. Parallel website v13 task unchanged.

## Document style locked as the overruling style | 7 November 2026, 12:55 PM | D-DOCSTYLE-MASTER-20261107

- Status: Decided. Brad (chat): the guide and document style is "the over ruling style guide I want used for the project"; "100% confirmed that all forms and documents will follow the provided style". Benchmark: `09_Document_Templates/Review/CE-AIPOLICY-20261106-b1e4/example/AI_POLICY_EXAMPLE_BUILDER_v0.1_Review.html`.
- Scope: forms, documents and diagrams. Website stays on Kōwhai and Tide until Brad approves a mockup in the document style; brand kit and `values.md` updated only then.
- Why the workflow diagrams were off-style: the diagram-design profile `clarity-engine` was built from the website colours (off-white page, grey panel, rounded corners, Tide accent). The diagram prompt now requires the document style tokens.
- Changed: `01_Brand_System/Current/GUIDE_AND_DOCUMENT_STYLE.md`, `01_Brand_System/CURRENT_DESIGN_GUIDE.md`, `01_Brand_System/DESIGN_GUIDE_HISTORY.md`, `FIND_IT.md`, `00_Governance/Sessions/Prompts/2026-11-07-ENQUIRY_TO_BOOKING_DIAGRAMS.md`. New: `00_Governance/Sessions/Prompts/2026-11-07-WEBSITE_V13_DOCUMENT_STYLE.md`, checkpoint `00_Governance/Sessions/Checkpoints/2026-11-07-DOCUMENT_STYLE_LOCKED.md`.
- Not changed: the colour record, brand kit, v12, the diagram profile (outside the project folder).
- Next (this chat): enquiry to booking diagrams in the document style. Parallel: website v13 mockup in a new session. Model for both: Claude Opus 5.5, high.

## Workflow diagrams redirected to enquiry to booking | 7 November 2026, 12:45 PM | CE-WORKFLOWMAP-20261107-c3a7

- Brad (chat): the options should show the email enquiry through to the calendar visit and the "ready to send" note (D-ENQUIRYBOOKING-20261106), not the builder walkthrough, and must use the diagram-design tool only. The builder options are kept as history in `options/`.
- Next: redraw three options. Prompt `00_Governance/Sessions/Prompts/2026-11-07-ENQUIRY_TO_BOOKING_DIAGRAMS.md`. Model: Claude Opus 5.5, high.

## Workflow diagram options (B2) built | 7 November 2026, 12:30 PM | CE-WORKFLOWMAP-20261107-c3a7

- Status: Review. Brad rejected the text-list map (chat, 7 November 2026). Three diagram options were drawn from one form record with the diagram-design skill: swimlane, handovers and stages. Files: `09_Document_Templates/Review/CE-WORKFLOWMAP-20261107-c3a7/options/`.
- Brad's answers to the three B2 questions are recorded in BACKGROUND.md section 7 and the template. B2 is not approved as a master standard.
- Source of truth: `options/record_builder.json` (form format, passes `model.validate`). Ratings are in `options/ai_fit_builder.json`, because the form has no rating field.
- Skill style: profile `clarity-engine` in `~/.diagram-design/profiles/` (outside git) and the project marker `.diagram-design`, approved by Brad.
- Checks: skill self-check OK on all three; screenshots in `options/shots/`. Not checked: print, other browsers, screen reader, reader test.
- Next: Brad picks an option. Prompt `00_Governance/Sessions/Prompts/2026-11-07-WORKFLOW_DIAGRAM_CHOICE.md`. Checkpoint `00_Governance/Sessions/Checkpoints/2026-11-07-WORKFLOW_DIAGRAM_OPTIONS_BUILT.md`. Model: Claude Opus 5.5, high.
- Approval needed: the choice, and separate authority before any change to the form's `outputs.py` or record format.

## Workflow map and AI-fit rating (B2) drafted | 7 November 2026, 1:20 AM | CE-WORKFLOWMAP-20261107-c3a7

- Status: Review. Template (filling guide, four-question rating method, client map), filled Ridgeline Builders example and background note in `09_Document_Templates/Review/CE-WORKFLOWMAP-20261107-c3a7/`. Brad chose B2 in chat, 7 November 2026.
- Sources checked 7 Nov 2026: MBIE Responsible AI guidance (human oversight), business.govt.nz risk tiers, Dell'Acqua and others (jagged frontier), NIST AI 600-1. Existing: `outputs.py` review order and fields, outputs plan output 3, AI policy B1.
- Checks: method reproduces all 8 website ratings (first ordering failed 2, corrected); 3 A4 pages in Chrome; 375 px no sideways scroll; lowest contrast 7.0 to 1; 0 em dashes. No reader test.
- Open for Brad: when the map is made (assessment versus stage 5), "Not rated yet" shown to owner, chip colours. Recommendations in BACKGROUND.md section 7.
- Also: B1 approval saved to GitHub first (`9aba8396`, receipt `200b1cf7`). CE-136 entry added. `FIND_IT.md` updated.
- Next: Brad reviews B2. Prompt `00_Governance/Sessions/Prompts/2026-11-07-WORKFLOW_MAP_B2_REVIEW.md`. Checkpoint `00_Governance/Sessions/Checkpoints/2026-11-07-WORKFLOW_MAP_B2_DRAFTED.md`. Model: Claude Sonnet 5.5, medium.

## AI policy template (B1) approved | 7 November 2026, 12:58 AM | CE-AIPOLICY-20261106-b1e4

- Status: Approved as master standard. D-AIPOLICY-B1-20261107: Brad, chat, 7 November 2026, "for now approove it and will circle back on this later". Contractors included; customer notices go in the setup plan; no project adviser read, Brad to do his own assessment.
- Held: not cleared for first paying client until Brad confirms his own assessment. Files stay in `09_Document_Templates/Review/CE-AIPOLICY-20261106-b1e4/` with `_Review` names.
- Changed: BACKGROUND.md (sections 6, 8), template header, `FIND_IT.md`, `12_Business/Operations/README.md`. Not saved to GitHub.
- Next: Brad chooses B2 workflow map (recommended) or B6 photos. Prompt `00_Governance/Sessions/Prompts/2026-11-07-NEXT_AFTER_B1.md`. Checkpoint `00_Governance/Sessions/Checkpoints/2026-11-07-AI_POLICY_B1_APPROVED.md`. Model: Claude Opus 5.5, high.

## AI policy template (B1) drafted | 7 November 2026, 12:05 AM | CE-AIPOLICY-20261106-b1e4

- Status: Review. Template, filled builder example and background note in `09_Document_Templates/Review/CE-AIPOLICY-20261106-b1e4/`. Sources checked 6 Nov 2026 (Privacy Commissioner AI guidance, IPP3A, breach reporting; five tools' business and personal data settings).
- Checks: requirements R1 to R12 pass; two A4 pages; no sideways scroll at 375 px; labelled fields; lowest contrast 5.8 to 1; 0 em dashes. Not done: reader test, legal review, Safari and Firefox print.
- Also changed: `12_Business/Operations/README.md`, `FIND_IT.md`.
- Approval needed: Brad reviews and approves the template as a standard; three open questions (adviser read before first client use, contractors, IPP3A in setup plan).
- Next: `00_Governance/Sessions/Prompts/2026-11-07-AI_POLICY_B1_REVIEW.md`. Checkpoint: `00_Governance/Sessions/Checkpoints/2026-11-07-AI_POLICY_B1_DRAFTED.md`. Model: Claude Sonnet 5.5, medium.

## Website v12 headline swap and builder switch | 6 November 2026, 11:15 PM | CE-WEB-V12-LAST-ATTEMPT

- Status: Review. Mockup only. Last session's save receipt committed (`1b25a0e1`). Builder switch polished (Impeccable: AI lines at body size, balanced wrap), checked at 1440 and 375, detector unchanged (10 known false positives), saved `92b2108f`.
- Brad, chat, 11:04 PM: make the team question the first headline, reworded "Your team is already using AI. Do you know if they're using it well?"; "AI setup and training for your business." moves to screen 2. Done; earlier order kept at `index.html#header-2`. COPY_CHANGES 32 and 33. Shots: v12 `shots/headline-swap-*.png`.
- Approval needed: Brad confirms the swap on screen; the lead and band both end "use it well", echoing the new headline.
- Next task unchanged: B1 AI policy template. Checkpoint: `00_Governance/Sessions/Checkpoints/2026-11-06-WEBSITE_V12_HEADLINE_SWAP.md`.

## Website v12 kept | 6 November 2026, 10:17 PM | CE-WEB-V12-LAST-ATTEMPT

- Status: Decided. Brad, chat: "Keep v12" as the website direction (v11 stays as history). Mockup only; going live, hosting and the remaining pages are separate decisions. Brad also said save today's work to GitHub (CE-130).
- Next task: B1 AI policy template, prompt `00_Governance/Sessions/Prompts/2026-11-06-AI_POLICY_TEMPLATE_B1.md` (launch list suggested order step 3; B5 reviews and B6 photos wait on Brad). Model: Claude Opus 5.5, high.
- Still open: Pangram web licence; team photo; PRODUCT.md and DESIGN.md as standards; cross-browser and phone testing.

## Website heading font decided | 6 November 2026, 10:12 PM | CE-WEB-V12-LAST-ATTEMPT

- Status: Decided (font); v12 still Review. D-HEADFONT-OBJECT-20261106: Brad, chat, PP Object Sans Bold for all website headings. Documents unchanged. Recorded in `01_Brand_System/Current/FONT_DECISION.md`, `fonts/README.md`, `CURRENT_DESIGN_GUIDE.md`, `DESIGN.md`. North Star "Plain Paper, Real Work".
- v12: Object Sans is the default; comparison switches removed. Checks passed (widths, fonts, gold, no-JS, detector false positives only).
- Approval needed: keep v12 or v11; save to GitHub; Pangram web licence; team photo; PRODUCT.md and DESIGN.md as standards.
- Next: `00_Governance/Sessions/Prompts/2026-11-06-WEBSITE_V12_KEEP_OR_DROP.md`. Checkpoint: `00_Governance/Sessions/Checkpoints/2026-11-06-WEBSITE_V12_FONT_DECIDED.md`. Not saved to git. Model: Claude Sonnet 5.5, medium.

## Website v12 Impeccable review | 6 November 2026, 9:15 PM | CE-WEB-V12-LAST-ATTEMPT

- Status: Review. Mockup only. Impeccable context loaded PRODUCT.md and DESIGN.md cleanly. Critique 17/24 (Good), 3 P1: people picture off-brand, first screen generic, proof panel opening line promises automation. Reduced run (no helper agents, per AGENTS.md). Snapshot in `.impeccable/critique/`.
- Brad, chat: work to PRODUCT.md and DESIGN.md and suggest improvements (not approved as standards); wants a heading font comparison including a new font. Built on the v12 page: Frama (default), `?type=montreal`, `?type=mori` (PP Mori, comparison only). One fix: `.proof-sub` weight.
- Changed: `DESIGN.md`, `PRODUCT.md`, v12 `site.css`, `index.html`, `README.md`, `shots/fonts-*.png`.
- 9:45 PM: Brad chose all five fixes; applied (COPY_CHANGES 24 to 29) and rechecked. Builder rating count added. PRODUCT.md corrected (people picture is AI-made, not a photo).
- 9:55 PM: Brad kept COPY_CHANGES 25 and 26; chose North Star "Plain Paper, Real Work" (DESIGN.md). Font: the Mac had dropped the font setting when opening the Chrome tabs, so all three showed Frama; tabs corrected.
- 10:05 PM: Brad finds Neue Montreal "a little fancy" for the website, good for documents. New one-page comparison of seven heading fonts: v12 `heading-fonts.html`. 10:15 PM: Brad shortlisted PP Object Sans Bold; on the full page as `index.html?type=object`.
- Approval needed: heading font; keep v12 or v11.
- Next: `00_Governance/Sessions/Prompts/2026-11-06-WEBSITE_V12_FONT_AND_FIXES.md`. Checkpoint: `00_Governance/Sessions/Checkpoints/2026-11-06-WEBSITE_V12_IMPECCABLE_REVIEW.md`. Not yet saved to git (no push without Brad's go). Model: Claude Sonnet 5.5, medium.

## Website v12 built and checked | 6 November 2026 | CE-WEB-V12-LAST-ATTEMPT

- Status: Review. Mockup only, nothing approved or live. `01_Brand_System/Website_Mockup_v12/`: full home page (hero, question, how we work, what happens first, builder walkthrough, safe and fitted, what you get, Brad, questions, close, footer). Copy changes 1 to 23 in `COPY_CHANGES.md`.
- Checks: no sideways scroll at 5 widths in Chromium, WebKit and Firefox; contrast AA on 34 pairs; keyboard; no-JS; reduced motion; one gold button per view; 0 em dashes. Not run: impeccable (Brad runs it live), real Safari, real phones, screen reader.
- Approval needed: Brad keeps v12 or stays on v11; Frama Bold beyond the first title; brand or reference fonts.
- Next: `00_Governance/Sessions/Prompts/2026-11-06-WEBSITE_V12_DECISION.md`. Checkpoint: `00_Governance/Sessions/Checkpoints/2026-11-06-WEBSITE_V12_GATE3_DONE.md`. Model: Claude Sonnet 5.5, medium.

## Website strategy v2 approved | 4 November 2026 | CE-WEBSTRATEGY-V2-REVISE

- Status: Approved. D-WEBSTRATEGY-V2-20261104: Brad, chat, 4 November 2026, "Approve as recommended" (D1 to D9 in v2 section 14). `12_Business/Marketing/WEBSITE_STRATEGY_V2.md` replaces v1 (kept as history); `12_Business/Marketing/TERMS_TO_DECIDE.md` approved except T16 (screen headings, design stage). Allows mockups and build tasks B1 to B10 as their own tasks; no prices, going live, palette, paid tools or live site changes.
- Next: CE-WEB-DESIGN-RETHINK, prompt `00_Governance/Sessions/Prompts/2026-11-04-WEBSITE_DESIGN_RETHINK.md`. TypeUI must be authorised via `/mcp` first. Model: Claude Opus 5.5, high.

## Website strategy v2 revised | 4 November 2026 | CE-WEBSTRATEGY-V2-REVISE

- Status: Review. Stage 1 presented as a business assessment (conversations and short questions for each person), never as a form; copy rule 10 added. New `12_Business/Marketing/TERMS_TO_DECIDE.md` (T01 to T18, recommendations for each; AI Insights Decided). "Settling in" replaced by "Stage 4, name to decide" (recommended "Making it stick"). Reused content from wireframes v2, slot map and v1 diagrams recorded in v2 section 15; form and tool citations moved to section 16 (internal use only). Diagrams page and design rethink prompt updated. v1 untouched. No website page changed.
- Checks: 0 em dashes; all T codes resolve; all cited paths exist or are explained; quotes rechecked; one section citation and one what-happens-first gap fixed. Checkpoint: `00_Governance/Sessions/Checkpoints/2026-11-04-WEBSITE_STRATEGY_V2_REVISED.md`.
- Update, same day: Brad decided most names (menu How we work, Pricing, AI Insights, About, Contact; "Book a free chat"; "AI policy (staff agreement)"). Open with recommendations: T02 Tailored setup, T04 Building good habits, T08 core message, T12, T17. New copy rule 12 (plain, not too simple) and D9 (our part and your part).
- Approval needed: Brad confirms the remaining recommendations (D2, D5, D7, D8, D9) and approves revised v2 (D1).
- Next: CE-WEB-DESIGN-RETHINK, prompt `00_Governance/Sessions/Prompts/2026-11-04-WEBSITE_DESIGN_RETHINK.md`, after approval. Model: Claude Opus 5.5, high.

## Website strategy v2 revision queued | 4 November 2026 | CE-WEBSTRATEGY-V2-REVISE

- Status: Not started. Brad's feedback on v2: present stage 1 as a consultation or business assessment, not form-driven; "Settling in" rejected; a terms register was promised and is missing; reuse content from `12_Business/Marketing/Website/Wireframes_v2/index.html` and `WEBSITE_STRATEGY_DIAGRAMS.html` without copying design. v2 not approved. Prompt: `00_Governance/Sessions/Prompts/2026-11-04-WEBSITE_STRATEGY_V2_REVISE.md`. Model: Claude Opus 5.5, high.

## Website strategy v2 written | 4 November 2026 | CE-WEBSTRATEGY-V2

- Status: Review. `12_Business/Marketing/WEBSITE_STRATEGY_V2.md` and `WEBSITE_STRATEGY_V2_DIAGRAMS.html`: five stages (Understanding, Alignment, Hands-on training, Settling in, Bigger AI work), building-company walkthrough with AI-fit rated workflow, quiz as first free step, floating "Book a free intro" button, How we quote page (no prices), blog renamed AI Insights, Google-styled review strip (real reviews only), design-stage brief. Brad's answers of 4 Nov 2026 recorded in the checkpoint, including TypeUI authorised for design exploration in mockups only. v1 unchanged and still in force. Checkpoint: `00_Governance/Sessions/Checkpoints/2026-11-04-WEBSITE_STRATEGY_V2_WRITTEN.md`. Next: Brad reviews v2 (decisions D1 to D6). Then `00_Governance/Sessions/Prompts/2026-11-04-WEBSITE_DESIGN_RETHINK.md`. Blocked items before launch: AI policy, workflow output and AI-fit rating, quiz, email tool, privacy page, real reviews, Brad's photos and story, MBIE check, stage 4 name. Model: Claude Opus 5.5, high.

## Website strategy v2 queued | 4 November 2026 | CE-WEBSTRATEGY-V2

- Status: Not started. Brad wants a full review of the website strategy: the site does not show the real service stages (understanding, alignment, hands-on training, embedding, then bigger automation), safety, the form's ranked workflow sequences, or a worked example. Prompt: `00_Governance/Sessions/Prompts/2026-11-04-WEBSITE_STRATEGY_FULL_REVIEW.md`. The v10 mockup choice waits for this. Model: Claude Opus 5.5, high.

## Three website mockup approaches built | 4 November 2026 | CE-WEB-MOCKUP-V10-THREE

- Status: Review. Editorial, Rail and Tiles mockups, each with its own layout and copy approach (Brad's change, 4 November 2026). Fixed words D-FIRSTWORDS-336-9d2c kept. Comparison: `01_Brand_System/Website_Mockup_v10_Compare/index.html`. Checkpoint: `00_Governance/Sessions/Checkpoints/2026-11-04-WEBSITE_MOCKUP_V10_THREE_BUILT.md`. Prompt: `00_Governance/Sessions/Prompts/2026-11-04-WEBSITE_MOCKUP_V10_CHOOSE.md`. Checks: 0 contrast fails, no sideways scroll, links 200, impeccable run. Not checked: screen readers, real phones, other pages. Next: Brad chooses. Model: Claude Sonnet 5.5, high.

## v9 mockups rejected | 4 November 2026 | CE-WEB-MOCKUP-V9-THREE

- Brad reviewed v9a Balanced, v9b Light and v9c Bold and chose none (no reason given). They stay as history. Next: CE-WEB-MOCKUP-V10-THREE, three layouts that differ in structure (Editorial, Rail, Tiles). Prompt above. Model: Claude Sonnet 5.5, high.

## Website mockup, three versions | 4 November 2026 | CE-WEB-MOCKUP-V9-THREE

- Built `v9a_Balanced`, `v9b_Light` and `v9c_Bold` under `01_Brand_System/` (mockups, not the live site; Review) and a comparison page, `01_Brand_System/Website_Mockup_v9_Compare/index.html`. Same words and order; colour and block layout differ in `v9.css` only. v9 base left untouched.
- Checks: scripted contrast of all visible text on both pages of each version, home and services, at 1280 and 375 px: no pair under 4.5 to 1 after fixing one light-grey number on white (also fixed in a and b). No sideways scroll at 375 px. Images load, local links return 200. Not done: design assessment skills (audit, distill, polish, harden), manual click-through, external links.
- Next: Brad picks a version or a mix. Picking approves the look for the mockup only; the other pages then follow (separate task). Model: Claude Sonnet 5.5, high.

## Website mockup v9 | 4 November 2026 | CE-WEB-MOCKUP-V9-COLOUR

- Brad approved the plan in chat and asked to see the mockup. Built `01_Brand_System/Website_Mockup_v9/` (a mockup, not the live site): home and services restyled in `v9.css`; revised after Brad's feedback (less solid lilac and mint, more like the setup plan: white and dark sections, yellow on dark, swatches on white); other pages are unrestyled copies. Status: Review. Brad has not yet reviewed the two pages.
- Checks: ink on lilac, mint, yellow, pale grey, white, kōwhai all pass AA (10.29 to 17.61); home viewed at desktop and 375 px, no sideways scroll; services viewed at desktop only. Not done: design assessment skills, every link and button clicked, services at phone width.
- Next: Brad reviews the two pages; if approved, restyle the remaining pages. Model: Claude Sonnet 5.5, high.

## Guide style approved | 4 November 2026 | D-GUIDESTYLE-20261104

- ChatGPT Business admin steps: APPROVED by Brad, 4 November 2026 (not for client use). Saved: commit 4a6c267d on `claude/form-platforms-chatgpt-20261030`, pushed. Layout changed after his review: one action per line, coloured bands, typing boxes and a What we found page (Workspace admin only so far). 27 tests pass.
- Guide and document style: APPROVED by Brad in chat, 4 November 2026. Lilac, mint, yellow with dark text for guides, documents and a website mockup; an exception to the no-pale-tints rule. `01_Brand_System/Current/GUIDE_AND_DOCUMENT_STYLE.md`. Linked from `01_Brand_System/CURRENT_DESIGN_GUIDE.md`, `Current/CONSUMERS.md` (row 13) and `FIND_IT.md`. Colour record `values.md` not edited. Not applied to existing documents yet. Contrast ratios not checked.
- Next: website mockup, new session, prompt `00_Governance/Sessions/Prompts/2026-11-04-WEBSITE_MOCKUP_V9_LIVELY_COLOURS.md`. Approval needed: Brad's yes on a plan, then on two pages. Model: Claude Sonnet 5.5, high. After that: typing boxes for the other topics on both platform cards.

## ChatGPT Business admin | 4 November 2026 | CE-CARD-CHATGPT-BUSINESS

- ChatGPT card 1.2: Business plan Workspace admin steps, Review. Branch `claude/form-platforms-chatgpt-20261030`, commit 379c0270. Files: `platform_cards/chatgpt.json`, `test_setup_plan.py`, `revisions/CE-CARD-CHATGPT-BUSINESS-20261104/`.
- Checks: 26 pack and setup plan tests pass. Not tried in a real Business account.
- Next: Brad reviews `02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/revisions/CE-CARD-CHATGPT-BUSINESS-20261104/REVIEW.md`. Approval needed: Brad's yes on the Business admin steps. Model: Claude Sonnet 5.5, medium.

## Claude Team card | 3 November 2026 | CE-CARD-CLAUDE-TEAM

- Setup plan format (output 1): APPROVED by Brad, 3 November 2026, recorded in `CE-FORM-SETUPPLAN-20261103/REVIEW.md` (commit dd13c1be). Format only. Missing-privacy warning stays until the button is built.
- Claude card 0.3: Team plan entry with Workspace admin steps, APPROVED by Brad, 3 November 2026 (f7c67b11). Not approved for client use. Branch `claude/form-platforms-chatgpt-20261030`, commit caf102b9. Files: `platform_cards/claude.json`, `pack.py`, `model.py`, `test_setup_plan.py`, `revisions/CE-CARD-CLAUDE-TEAM-20261103/`.
- Checks: 25 pack and setup plan tests pass; full suite 171 of 176 (5 need ReportLab and Pillow). Not tried in a real Team account.
- Open: Anthropic's memory page contradicts itself on a Team workspace memory switch.
- Next: ChatGPT Business admin steps, prompt `00_Governance/Sessions/Prompts/2026-11-03-CHATGPT_BUSINESS_ADMIN_BUILD.md`. Model: Claude Sonnet 5.5, medium.

## Form outputs track catch-up | 30 October to 3 November 2026 | CE-FORM-PLATFORMS-MACWIN, CE-FORM-STAFFCHECK, CE-FORM-SETUPPLAN

Recorded 3 November 2026 from branch `claude/form-platforms-chatgpt-20261030` (commits a7cf4eb8 to c4976d8a), where these steps were saved while the shared records were held.

- Mac and Windows card differences: both platform cards hold the steps that differ on each computer; only the client's computers print. Review: `02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/revisions/CE-FORM-PLATFORMS-MACWIN-20261030/REVIEW.md`.
- Staff skills check strategy: APPROVED as a strategy, D-STAFFCHECK-20261102 (Brad, 2 November 2026). Nothing built. `02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/revisions/CE-FORM-STAFFCHECK-20261102/STAFF_CHECK_STRATEGY.md`.
- One-button outputs plan: APPROVED as a plan, D-OUTPUTSPLAN-20261103 (Brad, 3 November 2026). Four outputs, then the button; the button only makes drafts, Brad sends. `02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/revisions/CE-FORM-PLATFORMS-MACWIN-20261030/OUTPUTS_PLAN.md`.
- Setup plan, output 1: built, Review. The setup pack is now the setup plan: protection first, apps last, a What needs protecting page, who must agree on each item. 23 pack and setup plan tests pass; full suite 167 of 174 in the worktree (7 PDF and picture tests need a font kept outside git). Review: `02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/revisions/CE-FORM-SETUPPLAN-20261103/REVIEW.md`.
- Next: Brad reviews the setup plan sample. Approval needed: Brad's yes on the setup plan format. Then output 2, workflow sequences. Model: Claude Sonnet 5.5, medium.

## Brad's replies to the five quick reviews | 30 October 2026 | CE-MINDMAP-20261030-7b3e

- Step 3 photos: no images are accepted; work continues. Palette steps 4 to 6 stay held. All nine graphic photo treatments rejected. Natural photos: none accepted yet; numbers to keep or redo still needed.
- Not yet answered: ChatGPT card and Mac and Windows steps; guides accepted, GST, 30 hours per client; IP protection plan.
- Mind map rebuilt end to end and review files now open as web pages: `00_Governance/Reviews/CE-MINDMAP-20261030-7b3e/index.html`. Answers table: `00_Governance/Reviews/CE-MINDMAP-20261030-7b3e/BRAD_ANSWERS_2026-10-30.md`.
- Next: Brad answers the open reviews; colour-only photo wash session in Codex. Approval needed: Brad's yes on each open review. Model: Claude Sonnet 5.5, medium.

## Photo treatments | 30 October 2026 | CE-PHOTO-TREATMENTS-20261030-f7d2

Done, Review v1.0: six distinct finished treatments and three Open Arch colourways, all 1536 × 1024; recipes, colour rationale, source/prompt and checks in `01_Brand_System/Review/CE-PHOTO-TREATMENTS-20261030-f7d2/README.md`. Source photos and website unchanged. Built-in image generation can redraw photographic details; exact preservation/editable repeatability needs original photo layers. Site/mobile/user/12-photo checks not run. Next: Brad chooses a treatment and colourway or asks for a focused correction. Recommendation: Open Arch, Cobalt and Gold for brighter colour; Colour Echo second. Choice does not approve brand standards, rollout or website use. Checkpoint: `00_Governance/Sessions/Checkpoints/2026-10-30-PHOTO-TREATMENTS-f7d2_COMPLETE.md`. Prompt: `00_Governance/Sessions/Prompts/2026-10-30-PHOTO-TREATMENTS-f7d2_REVIEW.md`. Save: review folder SAVE_RECEIPT.md; unrelated history excluded. Model: gpt-6.1-sol, medium, for focused review/correction.


## ChatGPT form-to-guide example | 30 October 2026

- Done (Review): ChatGPT platform card v1.0 with OpenAI help links dated 30 October 2026; Claude starting card v0.1 (every plan Not checked); nine platform profile questions in the form; record-plus-card pack builder; sample pack for a made-up client. 161 tests pass, including the platforms review tests 1 to 6. Decision in force: D-PLATFORMCARDS-20261030.
- Files: `02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/` `model.py`, `test_first_corrections.py` (changed); `pack.py`, `test_pack.py`, `platform_cards/` (new). Review and sample: `02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/revisions/CE-FORM-PLATFORMS-CHATGPT-20261030/REVIEW.md`. On branch `claude/form-platforms-chatgpt-20261030`, not merged.
- Not done: test 7 (Brad's own test account); pack does not yet print instruction text or lessons; new questions not seen in the form's browser view. Originals kept locally only (ignored by Git).
- Next: Mac and Windows card differences and the one-button outputs plan (Brad's relayed confirmation, 30 October 2026). Model: Claude Opus 5.5, high. Approval needed: Brad reviews the ChatGPT card and sample pack.

## Website wireframes | 30 October 2026

Status: Approved as a starting point (D-WIREFRAMES-V2-30-c9e5, Brad in chat, 30 October 2026). Version 2 (Home screens 2 to 4 landscape, Brad confirmed 30 October 2026): 26 wireframes and an index in `12_Business/Marketing/Website/Wireframes_v2/`; version 1 kept in `Wireframes/`; slot map current copy in `12_Business/Marketing/Website/`. Slot map corrected (row S33 added: 33 rows, 112 placements). Live site untouched. Not checked: tablet, dark mode, print; only home page opened in a browser. Open for Brad: review the layouts.
- Checkpoint: `Sessions/Checkpoints/2026-10-30-WIREFRAMES_READY.md`. Prompt: `Sessions/Prompts/2026-10-30-WIREFRAMES_BRAD_REVIEW.md`. Not saved to GitHub from this record.

## Website picture slot map | 30 October 2026

Status: Approved for picture sizes only (D-IMAGESLOTS-30-c9e5, Brad in chat, 30 October 2026; yes to proposed additions, no to picture 13). `01_Brand_System/Review/CE-IMAGE-SLOTS-20261030-c9e5/` holds SLOT_MAP.md (32 rows, 107 placements), SIZES_SUMMARY.md, README.md and slots.json. Live site, stylesheets, pictures and prompt files untouched. Open for Brad: the Decide later list (Brad's photo, testimonials, Who we help, hero choice, natural or recoloured). Not checked: real browser sizes, tablet, dark mode, print.
- Checkpoint: `Sessions/Checkpoints/2026-10-30-IMAGE-SLOTS-c9e5_SLOT_MAP_READY.md`. Prompt: `Sessions/Prompts/2026-10-30-IMAGE-SLOTS-c9e5_BRAD_REVIEW.md`. Not saved to GitHub from this record.

## Palette step 3, website pictures | 29 October 2026

Status: Review. Five photos and the sun icon recoloured into real files in `01_Brand_System/Review/CE-S338-PALETTETEST-20261029-5e1b/STEP3_PICTURES/new/`; live site untouched. Purple share 0.0000 on all five. Open for Brad: the two bright photos become large gold areas; recommendation is ink and Tide only for those two.
- Checkpoint: `Sessions/Checkpoints/2026-10-29-PALETTE-5e1b_STEP3_PICTURES_DONE.md`. Step 4 prompt: `Sessions/Prompts/2026-10-29-PALETTE-5e1b_STEP4_CHEAT_SHEET_PDFS.md`. Not tested: the pictures inside a real page. Not saved to GitHub from this record.

## Palette step 2, kit makers, email and discovery form | 29 October 2026

D-KITMAKERS-338-5e1b: Brad in chat, 29 October 2026, approved step 2. He also allowed one exception to "gold is buttons only": the gold band on the setup plan cover (`build_word.js`) and the full gold background on the slide master (`build_slides.js`) stay as they are. The exception covers those two places only. Step 3 may start.
Status: Approved (step 2). Chalk, Mist and Foam removed from the Word and slide makers, icon checker, newsletter, signature files and the discovery form stylesheet; the four Word and slide templates were rebuilt. Tint search of all of these returned nothing.
- Checkpoint: `00_Governance/Sessions/Checkpoints/2026-10-29-PALETTE-5e1b_STEP2_KIT_MAKERS_DONE.md`. Step 3 prompt: `00_Governance/Sessions/Prompts/2026-10-29-PALETTE-5e1b_STEP3_WEBSITE_PICTURES.md`.
- Not tested: the templates and the discovery form were not looked at (LibreOffice cannot open even the old files). Open points: a gold band on the setup plan cover and a gold slide background still break "gold is buttons only". Not saved to GitHub from this record.

## Palette step 1, colour record approved | 29 October 2026

D-COLOURREC-338-5e1b: Brad in chat, 29 October 2026, approved the rewritten Kōwhai colour record and accepted both open points (Tide cap to be raised at step 5; logo no longer on a gold ground). Chalk, Mist and Foam are retired; page is White; gold is for buttons only. Not locked until step 6.
- Five files changed under `01_Brand_System/Current/` (`values.md`, `kit.html`, `03-colour.html`, `kit.css`, `LOGO_RULES.md`); before-copies in `01_Brand_System/Review/CE-S338-PALETTETEST-20261029-5e1b/STEP1_BEFORE_20261029/`. Checkpoint: `00_Governance/Sessions/Checkpoints/2026-10-29-PALETTE-5e1b_STEP1_COLOUR_RECORD_DONE.md`.
- Not tested: `run_tests.py` still tests the old 12-colour set; kit pages 04 to 10 still use the old names (step 2 removes them). Permits step 2 only (kit makers, email, discovery form). Not saved to GitHub from this record.

## Palette redo list approved | 29 October 2026

D-REDOLIST-338-5e1b: Brad in chat, "Approved: the redo list, with no pale tints anywhere (website, documents, email)." Chalk, Mist and Foam leave every role. Permits step 1 only (colour record); each later step needs its own session and Brad's approval of the step before.
- Redo list: `01_Brand_System/Review/CE-S338-PALETTETEST-20261029-5e1b/REDO_LIST.md`. Checkpoint: `00_Governance/Sessions/Checkpoints/2026-10-29-PALETTE-5e1b_REDO_LIST_READY.md`. Step 1 prompt: `00_Governance/Sessions/Prompts/2026-10-29-PALETTE-5e1b_STEP1_COLOUR_RECORD.md`.
- Status: step 1 started in a separate session. Nothing else changed. Not saved to GitHub from this record.

## Palette chosen: Kōwhai, pictures matched | 29 October 2026

D-PALETTE-338-5e1b: Brad confirmed in chat "Yes, option 1 Kōwhai with pictures matched is the proposed palette." Permits the redo list only (prompt `00_Governance/Sessions/Prompts/2026-10-29-PALETTE-5e1b_REDO_PLAN.md`). Recolouring, picture files, guides, PDFs, templates and kit changes wait for Brad to approve that list.

Manifest v4.64. CE-S338-PALETTETEST-20261029-5e1b (Claude, Opus 5.5). Status: Review. Three palettes on the home first screen beside today's page: 1 Kōwhai with pale tints removed (D-HOMEPLAN-335-9d2c) and photo matched, 2 Bush, 3 Ironsand (new proposal). Output `01_Brand_System/Review/CE-S338-PALETTETEST-20261029-5e1b/` (compare.html, option pages, screenshots, palettes.py, results.txt, REVIEW.md). No change to `Website_v8_2_First_Screen_Copy` or `Current/`.
- Found: the pale blue is Foam, Chalk and Mist; the purple is in the heatmap photo. The old-colour SVGs are not on the home page.
- Checks: all first-screen text pairs pass, lowest 5.83 to 1; colour-blind weakest 4.92; five logos visible; 390 px no sideways scroll. Not checked: print, email, other pages, other photos, readers.
- One next action: Brad reviews compare.html and confirms an option (recommended: 1). Approval gate: a yes makes it the proposed palette and permits the redo list only.
- Changed: new review folder; `.claude/launch.json` gained `palette-test`; this manifest, `NEXT_SESSION.md`, `NEXT_SESSION_MANIFEST.md`; checkpoint `00_Governance/Sessions/Checkpoints/2026-10-29-PALETTE-5e1b_PALETTE_TEST_READY.md`; prompt `00_Governance/Sessions/Prompts/2026-10-29-PALETTE-5e1b_REDO_PLAN.md`.
- Saving: review folder, checkpoint and prompts saved; shared records local only, because they also carry the unsaved website-strategy edits.

Recommended next-session model: Claude Sonnet 5.5.
Reasoning level: medium.
Reason: the redo list is planning from known records.

## Website strategy approved; offer and pricing planned | 29 October 2026

Manifest v4.65. CE-WEBSTRATEGY-20261029-4200 and CE-OFFERPRICING-20261029-4200 (Claude). D-WEBSTRATEGY-20261029-4200: Brad approved the website strategy with his answers in section 11 ("Approved: the strategy with my answers in section 11."). Permits page changes one at a time in the R13 order, each shown first. Does not approve prices, an email service, going live, new ideas N1 to N7 or a rating line in the home first screen. Planned next: offer and pricing framework, `Reviews/CE-OFFERPRICING-20261029-4200/OFFER_AND_PRICING_PLAN.md`. Nothing on the website changed. Not on GitHub yet since the first strategy save: Brad's answers, this approval and the plan.
- One next action for this thread: offer and pricing framework (Brad supplies five inputs). Gate: Brad approves it before any number appears on the site. The palette redo list (S338) runs separately.
- Checkpoint `00_Governance/Sessions/Checkpoints/2026-10-29-WEBSTRATEGY-4200_APPROVED.md`; prompt `00_Governance/Sessions/Prompts/2026-10-29-OFFERPRICING-4200_FRAMEWORK.md`.

Recommended next-session model: Claude Opus 5.5.
Reasoning level: high.
Reason: pricing structure is design and judgement.

## Website strategy written, waiting for Brad | 29 October 2026

Manifest v4.63. CE-WEBSTRATEGY-20261029-4200 (Claude). Status: Review. The website strategy and its diagrams are written; no website file, kit or picture was changed. Strategy: `00_Governance/Reviews/CE-WEBSTRATEGY-20261029-4200/WEBSITE_STRATEGY.md` (purpose, visitors, angle, ladder of six asks, all 21 live pages, after-the-website steps, 9 approved / 13 recommended / 7 new-idea decisions, 7 open questions). Diagrams: `WEBSITE_STRATEGY_DIAGRAMS.html` in the same folder, private Artifact https://claude.ai/artifact/KvyFW3qRdB2cSSQZmzDnmg. Checked: 21 live pages counted by `find`; NZ email consent rules read from the DIA page; MBIE AI pilot read from the Beehive release; six NZ/AU peer sites read briefly. Not checked: real visitors, peer results, whether the MBIE pilot is open, the penalty figure against the Act, the diagrams at every width. Not saved to GitHub (routine save not run).
- Later 29 October 2026: Brad answered the seven questions (section 11 of the strategy). New: testimonials with a 5 out of 5 rating on the home page. Not yet approved. Local edits after the GitHub save (`claude/website-strategy-20261029-4200`) are not saved.
- One next action: Brad reviews the strategy and answers the seven open questions. Approval gate: Brad approves before any page changes; page work then follows one page at a time (R13).
- Checkpoint `00_Governance/Sessions/Checkpoints/2026-10-29-WEBSTRATEGY-4200_STRATEGY_READY.md`; prompt `00_Governance/Sessions/Prompts/2026-10-29-WEBSTRATEGY-4200_REVIEW_AND_NEXT.md`.

Recommended next-session model: Claude Sonnet 5.5.
Reasoning level: medium.
Reason: editing the strategy from Brad's answers and recording the approval; the later home page build should use Claude Opus 5.5, high.


## Six industry image prompts prepared | 29 October 2026

Manifest v4.61. CE-IMAGE-PROMPTS-20261029-c6d4. Prompt preparation COMPLETE; six text assets Review; image generation NOT RUN. Brad requested six full prompts for a new session. Consultant/builder, dentist/patient, mechanic and two distinct tourism scenes supplied five; florist added as Codex's stated sixth-scene assumption. Saved: `01_Brand_System/Review/CE-IMAGE-PROMPTS-20261029-c6d4/`, individual full prompts and a combined copy-ready TXT, use notes and checks. Each repeats the heatmap/reference/photographic rules and asks for actual file verification at exact 2048 × 1152, disclosing any enlargement. Counts, full wording and matching collection checked. No image, website, master-standard or publication change. S337 home-page review and prior image selection remain independent. One next action for this pack: Brad uploads a reference and pastes his chosen prompt into a new session. Checkpoint: `00_Governance/Sessions/Checkpoints/2026-10-29-IMAGE-PROMPTS-c6d4_PROMPTS_READY.md`; prompt: `00_Governance/Sessions/Prompts/2026-10-29-IMAGE-PROMPTS-c6d4_NEW_SESSION.md`. Remote scope/exclusions: task SAVE_RECEIPT.md after verification.

Recommended next-session model: gpt-6.1-sol.
Reasoning level: medium.
Reason: generate a chosen scene, then check style and actual output dimensions.


## Website strategy comes first | 29 October 2026

Manifest v4.62 (renumbered from a duplicate v4.61). CE-WEBSTRATEGY-20261029-4200 (Claude). Brad rejected the S337 home page copy (text-only screens, more change than asked) and said there is no website strategy, so changes are guesses. The S337 copy `01_Brand_System/Website_v8_2_First_Screen_Copy/` is history only; do not build from it. Working copy unchanged.
- One next action: write the website strategy (purpose, drivers, values, marketing angle, page-by-page elements and copy, ladder of asks, sitemap, flow and journey diagrams). Build nothing.
- Fact for the strategy: guide and contact forms are in preview mode, so no email is collected yet.
- Approval gate: Brad approves the strategy before any page changes.
- Checkpoint: `00_Governance/Sessions/Checkpoints/2026-10-29-337-9d2c_COPY_REJECTED_STRATEGY_NEXT.md`. Prompt: `00_Governance/Sessions/Prompts/2026-10-29-WEBSTRATEGY-4200_WEBSITE_STRATEGY.md`.

Recommended next-session model: Claude Opus 5.5.
Reasoning level: high.
Reason: marketing strategy and linked journey decisions across the whole site, not a page edit.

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

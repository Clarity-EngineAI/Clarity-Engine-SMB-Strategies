Clarity Engine form and guides review: findings for Codex to check

Folder: /Users/admin/Developer/____Clarity Engine Business Setup/00_Governance/Reviews/CE-REVIEW-FORM-GUIDES-20261027-61dj
Review ID: CE-REVIEW-FORM-GUIDES-20261027-61dj (27 October 2026, Claude, read-only)
Full detail and the form-to-guide table: FINDINGS_FOR_CODEX.md in the same folder.

No tests, launchers or servers were run. Nothing outside this folder was changed. Earlier findings (S296 F01 to F10 and the two earlier Claude reviews) are treated as known and are not repeated, except where noted.

Short names:
- FORM = 02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/
- PAIR = 09_Document_Templates/Review/CE-S258-CHECKLIST-PREP-20261025-d3f8/continuations/2026-10-26-c7d2-full-guide-content/full-pair-v0.1/

Labels: NEW, RECORDED, UNVERIFIED.

ISSUES (wrong now), ranked

1. The guides and the form's instruction setup leave out the approved reply styles and command menu (NEW, high)
- Approved:
  - S263 APPROVAL_RECORD.md:9 "keep Quick update, Plain explanation, Step by step and Help me decide; recommend Plain explanation".
  - S264 APPROVAL_RECORD.md:9 "Record the six result requests and Show commands as accepted menu/meaning direction" (Log this, Pros and cons, Summarise this, Action list, Check this, Handover).
- Guides:
  - PAIR/RETENTION_MAP.md:55-64 teaches eight older shortcuts: /morning-brief, /draft-replies, /teach, /log-this, /pros-cons, /new-project, /new-doc, /new-deck.
  - The map, PAIR/FORM_TO_GUIDE_CONTENT_MAP.md:9, calls them "approved eight command-purpose adaptations".
  - A grep for the four style names and "Show commands", "Log this", "Help me decide" over every PAIR HTML and .md file returned nothing. No PAIR file cites S263 or S264.
- Form:
  - FORM/instruction_templates.py:9 loads the S232 templates (23 October), not the S264 combined text.
  - OVERALL_INSTRUCTIONS_v0.1_Review.txt:6-8 asks for free-text "Tone", "Presentation" and "Explanation level".
- Effect: if the pair is accepted as it stands, the client never meets the approved styles or commands. /morning-brief and /draft-replies also lean towards the email and calendar summary that S202 says not to presume. RETENTION_MAP:57-58 softens this with "no default inbox/schedule".
- Smallest fix: before guide acceptance, Brad decides which menu the guides teach, then a corrected new version is made.
- Trade-off: one more correction round before acceptance.
- Approves: Brad.
- Check: grep the corrected files for the seven approved command names and the four styles.

2. The client "Getting started" page opens a pre-filled sample business (NEW, high before any client release)
- FORM/START_HERE.html tells the reader to double-click OPEN_FORM.command.
- FORM/OPEN_FORM.command:6 runs "launch.py --mode walkthrough".
- FORM/launch.py:76-77 runs "if mode == 'walkthrough': seed(server.app.store)".
- launch.py:36-52 seeds 'Harbour Workshop', readers='Clarity Engine local reviewer' and restrictions='None'.
- FORM/REVIEW.md:13 confirms this is the populated review record.
- Effect: a client using this page would save real answers over a fictional business, under reviewer terms that already say "None".
- No client release is approved (S257), so this is a release blocker, not live harm.
- Fix: the client route uses --mode blank.
- Approves: Brad, in the release scope.
- Check: the first client open shows an empty record.

3. 23 follow-up questions tell a solo owner a facilitator will help (NEW, medium)
- FORM/full-questions.json:210 (CE-SETUP-01 hint): "Your facilitator will help check anything unclear."
- A count over title and hint found 23 such questions (CE-Q02-07, CE-Q02-08, CE-Q02-10, CE-Q04-04, CE-Q04-06, CE-SETUP-01 and more).
- FORM/model.py:66 shows these hints to the client.
- AGENTS.md says "never assume a group or facilitator is present".
- Fix: reword them to "Leave this as I don't know yet. Clarity Engine will check it with you."
- Approves: Brad.
- Check: the count is 0.

4. Edited instruction previews download with no record and no checks (NEW, medium)
- FORM/web/app.js:388-393: the preview textarea is editable ("Changes here are not saved in the record. Download or copy them before leaving.").
- The download uses the edited text.value. The only guard compares the saved snapshot, not the edit.
- Effect: a downloaded file can differ from the reviewed text, with no trace. It also bypasses the missing length ceiling (RECORDED F05).
- Fix: mark edited downloads as "Edited after review, not checked", or require a save first.
- Approves: Brad (it could sit inside F05).
- Check: an edited download carries the marker.

5. Retention map is missing two supplementary sections (RECORDED F07, confirmed)
- PAIR/RETENTION_MAP.md has 22 section rows; a grep for "screen-reference" or "helper-checks" returns 0.

6. Small wording and access items (NEW, low)
- CE-SETUP yes/no questions get free-text boxes. The hint says "Yes / no / I don't know yet / does not apply" (full-questions.json:210), but model.py:66 makes every follow-up text.
- Every status control is labelled only "Answer status" (app.js:178) and is not tied to its question.
- "Does AI use connected tools or services for this work?" (app.js:268) has no plain explanation.
- Staff questions have no hints (model.py:58-59).

HOLES (needed, nothing provides it)

7. No actor carries saved answers into guides (RECORDED F03; route traced)
- PAIR/FORM_TO_GUIDE_CONTENT_MAP.md:3: "Source-led local authoring, not a working form connection."
- Actual route: S292 candidate file (never saved through the form, map :22), then hand authoring by an assistant session, then no runtime check. All 201 FIELD_DISPOSITIONS rows say runtime "NOT RUN".

8. Traceability stops at guide-section level (NEW, medium)
- My check of local-evidence/FIELD_DISPOSITIONS.json:
  - 201 of 201 form ids exist in the form, and all 402 destination anchors exist in the HTML.
  - Labels match. The one difference, CE-Q01-03, is an intentional relabel at model.py:69-70.
  - But 191 of 201 rows share one disposition text, and the guide HTML has 0 placeholders.
- Effect: when an answer changes, nobody can tell which sentence to update. This blocks F03's "invalidates only affected output".
- Fix: slot ids per guide statement, inside the F03 scope.

9. Map rows I02 to I09 cite S292 sample files, not form questions (NEW, observed)
- I01 cites business.name and business.work (both MATCH, model.py:22-23). Its other ids (p-leon, tool-claude, project-workshop) are sample record values.
- I08 needs a Project field the form does not have (F04).
- This is consistent with "source-led", but it means the voice, visuals, files and first task have no form source at all.

10. The client computer may lack the Python the launcher needs (NEW, UNVERIFIED)
- OPEN_FORM.command:4-5 prefers a Codex runtime path that exists only on Brad's Mac, then falls back to system python3. There is no recorded client install route.

11. The guide skill does not mention the form map or the approved menus (NEW, low)
- clarity-guide-creator/SKILL.md is method-only (43 lines). It is held by S278 until an approved guide exists, so fold in item 1's outcome then.

IMPROVEMENTS

- Add a guide-review checklist line: "commands and styles match D-STYLEMENU-263 and D-COMMANDMENU-264".
- Blank mode for the client launcher.
- Reword the facilitator hints.
- Tie "Answer status" to its question; use choice controls for yes/no follow-ups.
- Mark edited instruction downloads.

INNOVATIONS (proposals only; each needs Brad's approval)

A. Reply-style taster
- One short answer shown in each of the four approved styles; the owner picks a default (Plain explanation preselected).
- Fixes the free-text Tone gap.
- Upkeep: four examples.
- Risk: drift from the final wording.

B. "Where this answer goes" line under each question
- Built from the dispositions file.
- Gives every question a visible purpose for a beginner.
- Risk: goes stale if the map changes.
- After guide acceptance.

C. Owner-facing "still to check" list
- Plain-words version of existing gaps. Outputs today speak to Brad (outputs.py:347 "Clarify this recorded gap with the responsible person").
- Helps an owner working alone.
- Must reuse the same permission filter.

D. Change impact list
- When a saved answer changes, show the affected guide slots and hold only those.
- Needs item 8's slot map; belongs in the F03 scope.

APPROVALS CHECKED (stage 5)

- Re-read by me: S263, S264, S278, S285 (L7), S293.
- Helper quotes, not re-read: S251, S257, S297.
- No implemented work beyond approval was found. Item 1 is a content conflict inside S293's authoring approval, to fix at review.
- S293 :11 says "It does not approve the resulting full guides before they exist."

NOT REVIEWED

- Rendered screens, keyboard use and print. Nothing was run.
- The bodies of collaboration.py and server save code (covered by earlier reviews).
- The S137 and S139 form authority records.
- The guide HTML read in full (grep and ranges only).
- local-evidence files other than FIELD_DISPOSITIONS.json.
- The test list and outputs.py were helper-summarised. I re-checked outputs.py:327, :333 and :347 only.

QUESTIONS CODEX MUST CHECK FIRST

1. Was the eight-shortcut set approved separately (S260 or S292)? Does it sit alongside or replace D-COMMANDMENU-264 for client guides?
2. Is the S232 template set still the intended source for the form's instruction setup after S264?
3. Is FORM/START_HERE.html meant for clients in this build, or for Brad only?
4. Are follow-up hints rendered to clients verbatim? Trace the hint from model.py:66 to the question render in app.js.
5. Does any S292 or S294 record already plan slot-level mapping (item 8)?
6. Re-derive the F07 section count from the exact v0.8 source edition.

# Findings for Codex: discovery form and guides

Review CE-REVIEW-FORM-GUIDES-20261027-61dj, 27 October 2026. Claude, read-only. No tests, form, launcher or server were run. Nothing outside this folder was changed.

Short names:
- FORM = `02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/`
- PAIR = `09_Document_Templates/Review/CE-S258-CHECKLIST-PREP-20261025-d3f8/continuations/2026-10-26-c7d2-full-guide-content/full-pair-v0.1/`

Labels: NEW (not in the earlier reviews or S296), RECORDED (already known), UNVERIFIED (reasoned or helper-reported, not re-checked by me). "Observed" means I ran the command or read the line myself this session.

## Part A. Issues (wrong now)

### A1. The guides and the form's instruction setup leave out Brad's approved reply styles and command menu (NEW, observed, high)

- What the approvals say:
  - `05_Instruction_Generators/Review/CE-S263-RESPONSE-COMMANDS-20261025-e6c4/APPROVAL_RECORD.md:9`: "keep Quick update, Plain explanation, Step by step and Help me decide; recommend Plain explanation as a starting point; each client chooses the default".
  - `05_Instruction_Generators/Review/CE-S264-INSTRUCTIONS-SCOPE-20261025-f8b2/APPROVAL_RECORD.md:9`: "Record the six result requests and Show commands as accepted menu/meaning direction." The six are Log this, Pros and cons, Summarise this, Action list, Check this and Handover (S263 record :19).
- What the guides have instead:
  - `PAIR/RETENTION_MAP.md:18` says "Keep/adapt all eight".
  - `PAIR/RETENTION_MAP.md:55-64` lists `/morning-brief`, `/draft-replies`, `/teach`, `/log-this`, `/pros-cons`, `/new-project`, `/new-doc` and `/new-deck`.
  - `PAIR/FORM_TO_GUIDE_CONTENT_MAP.md:9` (I03) says "approved eight command-purpose adaptations".
- Searches:
  - `grep -o -i "quick update|step by step|reply style|response style|log this|show commands|help me decide"` over the five PAIR HTML files and all PAIR `.md` files returned nothing.
  - `grep -c "Plain explanation"` gave 0 in every PAIR file.
  - No PAIR file cites S263 or S264.
- What the form has instead:
  - `FORM/instruction_templates.py:9` uses `TEMPLATE_DIR = LIBRARY / '05_Instruction_Generators/Review/CE-S232-TEMPLATES-20261023-c9e5'`. These templates predate S263 and S264.
  - `OVERALL_INSTRUCTIONS_v0.1_Review.txt:6-8` asks for free text: "Tone: {{preferences.tone}}", "Presentation: ...", "Explanation level: ...".
  - `grep -c` for the style and command names gave 0 in both S232 templates, against 5 in `CE-S264.../CUSTOM_INSTRUCTIONS_v0.1_Review.txt`.
- Effect: if the pair is accepted as it stands, a client would learn eight slash shortcuts and would never be offered the four styles or the approved commands. `/morning-brief` and `/draft-replies` also lean towards the email and calendar summary that the S202 plan says not to presume. RETENTION_MAP:57-58 softens this with "no default inbox/schedule".
- UNVERIFIED: whether the "eight command-purpose adaptations" had their own approval (RETENTION_MAP's P02 row cites "S260 explicit adaptation"). If they did, the two menus still need reconciling before the guides are accepted.
- Smallest recommendation: add one item to Brad's guide review, "commands and styles match D-STYLEMENU-263 and D-COMMANDMENU-264". Decide which menu the guides teach. Correct the content in a new version, so v0.1 is not edited in place.
- Trade-off and dependency: this sits before exact guide acceptance, so it may delay acceptance by one correction round. It reuses already-approved wording, so no new menu design is needed.
- Who approves: Brad (the guide content). Codex checks the authority for the eight.
- How to check: grep the corrected guide files for all seven approved command names and the four style names. Grep again for the eight old slash shortcuts.

### A2. The client "Getting started" page opens a pre-filled sample business with preset terms (NEW, observed, high before any client release)

- Route:
  - `FORM/START_HERE.html` (client-facing: "If Clarity Engine sent you a link ... Double-click OPEN_FORM.command").
  - `FORM/OPEN_FORM.command:6` runs `"$ce_python" launch.py --mode walkthrough`.
  - `FORM/launch.py:76-77` runs `if mode == 'walkthrough': seed(server.app.store)`.
- What it fills in:
  - `launch.py:36-52` writes `'business.name' ... 'Harbour Workshop'`.
  - It sets the terms `readers='Clarity Engine local reviewer'` and `restrictions='None'`, then saves revision 0.
  - `FORM/REVIEW.md:13` confirms the design: "Open OPEN_FORM.command for the separate populated record, or START_LOCAL.command..." for a blank one.
- Effect: in a review build, this is intended. If the folder or its START_HERE page reached a client, their real answers would be saved over a fictional business, under handling terms written for a reviewer, with "None" already in the restrictions. Nothing in the launcher stops that.
- Status: no client release is approved. S257 (helper quote, L7) says "No installed/active copy or client/publication approval." So this is a release blocker, not live harm.
- Smallest recommendation: before any client copy, make the client entry route open blank mode, and keep the walkthrough launcher for Brad only.
- Trade-off: none of substance.
- Who approves: Brad, as part of the client-release scope.
- How to check: read the launcher used by the client page and confirm it runs `--mode blank`. A first open then shows no business name and no terms until Brad sets them.

### A3. 23 follow-up questions tell a solo owner that a facilitator will help (NEW, observed, medium)

- Rule: AGENTS.md says to allow individual completion and "never assume a group or facilitator is present".
- Evidence:
  - `FORM/full-questions.json:208-210`, CE-SETUP-01 hint: "Your facilitator will help check anything unclear."
  - A Python count over `title` and `hint` found 23 questions mentioning a facilitator (CE-Q02-07, CE-Q02-08, CE-Q02-10, CE-Q04-04, CE-Q04-06, CE-SETUP-01 and 17 more). Seven more mention one in `after` text.
  - `FORM/model.py:66` turns the hints into the shown field hints: `field(q['id'],'followup',q['title'],q.get('hint',''),followup=True)`.
- Effect: an owner working alone is told someone will help who is not there.
- Smallest recommendation: reword those hints to "Leave this as I don't know yet. Clarity Engine will check it with you." Keep the facilitator notes in the background record.
- Trade-off: this changes question wording, so any hash-pinned map or test that copies hints needs a re-check.
- Who approves: Brad.
- How to check: re-run the count, which should be 0 in title and hint.

### A4. Edited instruction previews are downloaded with no record and no checks (NEW, observed, medium)

- Evidence:
  - `FORM/web/app.js:388-393` (in `renderInstructions`): the preview is an editable textarea.
  - The note reads "Changes here are not saved in the record. Download or copy them before leaving."
  - The download builds the file from `text.value`, the edited text, as `Clarity-Engine-overall-instructions.txt`.
  - The only guard before download compares `latest.snapshot!==result.snapshot`, the saved preview, not the edited text.
- Effect: the downloaded file can differ from the reviewed text, and no record shows that it was edited. It also skips the length ceiling that is already missing (RECORDED F05). Whoever applies it later cannot tell a reviewed copy from an edited one.
- Smallest recommendation: mark edited downloads plainly. For example, add a first line "Edited after review, not checked", or a filename suffix. Alternatively, block downloads of edited text until the edit is saved as bindings.
- Trade-off: a little friction for Brad, who is the only user (admin-only, `app.js:137`).
- Who approves: Brad, possibly folded into the F05 scope.
- How to check: edit a preview and download it. The file shows the edited marker, and the unedited file does not.

### A5. Two supplementary source sections are missing from the retention map (RECORDED S296 F07, confirmed)

- `awk 'NR>=7 && NR<=28' PAIR/RETENTION_MAP.md | grep -c "^|"` gave 22 rows.
- `grep -c -i "screen-reference\|helper-checks"` gave 0.
- Agree with the F07 fix as recorded.

### A6. Smaller wording and access issues (NEW, observed, low)

- **Yes/no questions get text boxes.** CE-SETUP hints say "Yes / no / I don't know yet / does not apply, with a reason" (`full-questions.json:210`), but `model.py:66` creates every follow-up as free text. A choice control would be easier for beginners and easier to check.
- **"Answer status" is not tied to its question.** Every question's status control is labelled only "Answer status" (`app.js:178`, `sl=E('label','Answer status')`). Screen reader users hear many identical controls. Add the question to its accessible name.
- **"Connected tools" is not explained.** The tools section asks "Does AI use connected tools or services for this work?" with no plain explanation (`app.js:268`). A one-line example would help.
- **Staff questions have no hints or examples** (`model.py:58-59`), unlike the owner questions.

## Part B. Holes (needed, but nothing provides it)

### B1. Nothing carries saved answers into the guides (RECORDED S296 F03; route traced)

- `PAIR/FORM_TO_GUIDE_CONTENT_MAP.md:3` reads "Source-led local authoring, not a working form connection."
- Actual route today, with an actor at each step:
  1. Saved form record. Actor: none. The guides were not built from a saved record.
  2. The S292 candidate file `FORM_RESPONSE_CANDIDATE_v0.2.json`. Actor: an earlier assistant session wrote it. It was "not entered/saved/reopened in the normal form" (map line 22).
  3. Guide prose. Actor: an assistant session authored it by hand (S294).
  4. Check. Actor: none at runtime. All 201 rows in `local-evidence/FIELD_DISPOSITIONS.json` carry `runtime: NOT RUN` (Python count).
- No server route builds guides (helper route list, consistent with S296).

### B2. Traceability stops at guide-section level (NEW, observed, medium)

- Field ids are fine. My Python check found that all 201 ids in FIELD_DISPOSITIONS.json exist in the form (50 in model.py, 151 in full-questions.json), none are missing, and all 402 destination anchors exist in the HTML.
- But 191 of the 201 rows share one disposition text, "Reviewed requirement source; minimum relevant facts selected, not wholesale transfer". There are only 27 distinct `purpose` values.
- The guide HTML has 0 placeholders (`grep -c -F "{{"` = 0 in all five files).
- Effect: when an answer changes, nobody can tell which sentence needs updating. Only the section is known, for example `#start`, which takes 53 fields. This also blocks F03's goal that a "changed/withdrawn source invalidates only affected output".
- Smallest recommendation: when F03 is scoped, give each populated guide statement a slot id and map fields to slots.
- Who approves: Brad, within the F03 scope.

### B3. The client computer may lack the Python the launcher needs (NEW, UNVERIFIED, medium for release)

- `OPEN_FORM.command:4-5` prefers `$HOME/.cache/codex-runtimes/.../python3`, which exists only on Brad's machine, and falls back to `command -v python3`.
- On a client Mac without developer tools, `python3` may be missing or may prompt an install. PNG export already fails without its converter (RECORDED F09).
- There is no recorded client install route. S257 keeps the installed copy separate.

### B4. The guide skill has no link to the form map or the approved menus (NEW, observed, low)

- `11_Training_and_Adoption/Skills/Review/clarity-guide-creator/SKILL.md` (43 lines) is method-level ("Map every source requirement to prepared material...", :26). It names no form ids, no dispositions file and no style or command menu.
- This is not wrong now, because S278 holds completion until an approved guide exists. It should pick up A1's outcome when it is completed.

## Part C. Improvements

1. Add a guide-review checklist line for approved menus (A1). It costs nothing to build.
2. Use blank mode for any client launcher (A2). This is a one-line change when release is scoped.
3. Reword the facilitator hints (A3).
4. Tie "Answer status" to its question and add choice controls for yes/no follow-ups (A6).
5. Mark edited instruction downloads (A4).

## Part D. Innovations (proposals only, none approved)

### D1. Reply-style taster in the form

- Gap: A1. Tone is free text now.
- Idea: show one short answer written in each of the four approved styles, and let the owner pick their default. Plain explanation is pre-selected, as approved.
- Benefit: the owner sees the difference instead of describing a tone.
- Upkeep: four short examples.
- Risk: the examples must match the final instruction wording.
- Needs: Brad's approval of the form change, and the wording kept in Review.

### D2. "Where this answer goes" line under each question

- Gap: B2, and the beginner standard of "clear purpose".
- Idea: generate one plain line per question from the dispositions file, for example "Used in: your safety notes".
- Benefit: a clear purpose for each question, and the owner can see why it is asked.
- Upkeep: kept in step with the map.
- Risk: it goes stale if the map changes.
- Needs: Brad's approval, after the guides are accepted.

### D3. Owner-facing "still to check" list

- Gap: outputs are written for Brad. For example, `outputs.py:347` reads "Clarify this recorded gap with the responsible person". The "I don't know yet" answers have no owner-friendly follow-up.
- Idea: a one-page list in plain words, built from existing gaps, showing what is still unknown and who could answer it.
- Benefit: the owner works alone, with no facilitator.
- Upkeep: it reuses `build_report`.
- Risk: private gaps shown to the wrong reader. It needs the same permission filter.
- Needs: Brad's approval of a new output.

### D4. Change impact list

- Gap: B2.
- Idea: when a saved answer changes, list the guide slots and instruction lines it affects, and hold only those.
- Benefit: safe monthly updates.
- Upkeep: needs the slot-level map.
- Risk: a design dependency on F03.
- Needs: Brad's approval, inside the F03 scope.

## Part E. Form-to-guide table

Map rows (`PAIR/FORM_TO_GUIDE_CONTENT_MAP.md:7-15`, re-read by me). Ids were searched with `grep -n -F` in FORM/model.py, FORM/full-questions.json and FORM/web/app.js (helper ran these; I re-checked business.name and business.work at model.py:22-23).

| Slot | Claimed source | Exists in form? | Mark |
| --- | --- | --- | --- |
| I01 | business.name | model.py:22 "What is the business called?" | MATCH |
| I01 | business.work ("business.name/work") | model.py:23 "What does the business do?" | MATCH |
| I01 | p-leon, tool-claude, acct-leon, project-workshop | Not form ids. These are record values from the S292 sample; no grep match. | NO SOURCE (sample record, not form id) |
| I02 | "Existing account + common 1335 + Leon addition, S292 complete candidate" | No form id named | NO SOURCE |
| I03 | "S292 workspace plan ... approved eight command-purpose adaptations" | No form id; conflicts with approved menu (A1) | NO SOURCE, WRONG MEANING against S264 |
| I04 | COMPANY.md, PROFILE_Leon.md, INFORMATION_RULES.md | Files, not form ids; no receipt route (F02) | NO SOURCE |
| I05 | "Six-email-derived S292 guidance" | No form id; voice comes from samples | NO SOURCE |
| I06 | S292 visual guidance, INPUT_CHOICES | No form id | NO SOURCE |
| I07 | wf-2; jobs_v1.csv | wf-2 is a record value; workflows defined at model.py:255 (helper) | NO SOURCE (sample record) |
| I08 | Leon/project-workshop, Mere/project-customer | No Project field in the form ("project" 0 hits in model.py; target is free text, F04) | MISSING ID |
| I09 | "Current candidate terms and S292 handling" | Terms exist in the server store, not as question ids | NO SOURCE |
| line 21 token | {{project.name}} | Not in model.py or the JSON; app.js:368 binds it from free-text target | MISSING ID (binding only) |

Other direction (my Python check on FIELD_DISPOSITIONS.json):
- 201 of 201 form ids are routed.
- Labels match, except CE-Q01-03 ("Where do you work?" against "Do the work arrangement and location answers need more detail?"). This is an intentional relabel at model.py:69-70, so it is a MATCH.
- Applicability: 151 optional follow-up, 40 active main, 7 staff, 2 conditional, 1 legacy.
- Guide content with no form source: I02 to I07 rely on S292 files and samples, not on answers (see table).

## Part F. Approvals (stage 5)

| Session | Permits | Still waits | Line relied on | Re-checked by me? |
| --- | --- | --- | --- | --- |
| S251 | Editorial visual direction for newsletter, guide, workbook | Exact brand guide, masters, exporter, live form integration | APPROVAL_RECORD L8, L12 | No (helper quote) |
| S257 | Four S246 local form corrections; prepare next group | Next group implementation; installed copy; client release | APPROVAL_RECORD L7, L9 | No (helper quote) |
| S263 | Four reply styles; Plain explanation recommended | Exact snippets, trials, client settings | APPROVAL_RECORD :9, :11 | Yes |
| S264 | Six commands plus Show commands; scope retention; skill exploration | Exact wording, product fit, master acceptance | APPROVAL_RECORD :9, :25 | Yes |
| S278 | Local guide skill build and bounded tests | Completion until an approved guide exists; install; live-form integration | `CE-S278.../APPROVAL_RECORD.md` :7, :9, :11 | Yes |
| S285 | Two linked documents (client reference, Brad setup) | Full guide acceptance; skill install | `.../2026-10-25-d6f2.../APPROVAL_RECORD.md` :7 | Yes (L7) |
| S293 | Author full pair "using the main form's content map" | "It does not approve the resulting full guides"; operational corrections | `.../2026-10-26-c7d2-approved-full-guide-handover/APPROVAL_RECORD.md` :7, :11 | Yes |
| S297 | Handover brief and understanding test | Any repair, guide acceptance, skill install | APPROVAL_RECORD L7, L9 | No (helper quote) |

Work beyond approval:
- None found that is implemented.
- One content conflict: A1. S293 approved authoring "using the actual main-form content map", but the authored commands depart from the S264 accepted menu. That is a content gap to fix at review, not unauthorised work.
- I found no record tying a decision to the CE-S137 folder by name (helper grep). The form's authority runs through the S137 and S139 records, which I did not open.

## Separation of facts

- Observed: every line quoted in A1 to A5, B1, B2 and B4, the Python counts, and the approvals marked "Yes".
- Helper-reported, not re-run: the test list, outputs.py advice lines other than :327 and :333, the server route list, and the accessibility counts.
- Assumed: B3 (client Python availability).

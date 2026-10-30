from pathlib import Path
import re,json
root=Path.cwd();gov=root/'00_Governance';manifest=gov/'PROJECT_MANIFEST.md';s=manifest.read_text();assert '**Version:** 1.63 REVIEW' in s and '| D75 |' not in s,'Governance changed; reconcile before writing.'
s=s.replace('**Version:** 1.63 REVIEW','**Version:** 1.64 REVIEW',1)
s=re.sub(r'^\*\*Status:\*\*.*$', '**Status:** REVIEW - owner discovery v0.3 and handling proposals ready for Brad; real use remains gated',s,count=1,flags=re.M)
a=s.index('- Current CE-MONTHLY-001');b=s.index('\n- Check relevant existing approvals',a)
s=s[:a]+'''- Current CE-005 owner discovery Review: header/2.1/D75/CE-005/CE-005-OWNER-003/Q09/Q11/Q16/7.1; CE-R068/CE-S068. Read `../02_Discovery/Internal/Full_Discovery/OWNER_FORM_REVISION.md` and `../03_Security/CE-005_DISCOVERY_HANDLING_DRAFT.md`. Master and BOOST owner copies v0.3 Review; one next task is Brad's form/handling review. Staff/full forms unchanged. Local fictional checks pass; no real collection or recording authorised.
- Monthly PDF remains v0.3 Review under D72-D74 / CE-S067. Its prompt/checkpoint and CE-WEB-002/Q15 are preserved; this owner-form request changes the current priority only.''' +s[b:]
a=s.index('**Completed, CE-S067:**');b=s.index('\n### 2.2',a)
s=s[:a]+'''**Completed, CE-S068:** reusable owner form CE-005-DIS-007 v0.3 Review and consistent BOOST recipient copy. Draft handling explanation replaces client-designed terms; separate notes/recording permissions, improved tools/recovery/record-quality/private-information/support/authority controls, editable workflow steps, learning choices/first preference and optional material references. Original files and original-answer import history preserved. Restrained company brand elements applied without adopting brand standards.

**Current/next:** CE-005 / CE-005-OWNER-003 REVIEW. One next task: Brad reviews the revised master/client owner form and confirms the handling decisions in CE-005-HANDLING-001. Real use waits for actual storage/access/return method, readers/recipients/contact, separate retention periods/start dates, support record and disposal/backups. A 30-day period remains proposed. No blocker to local review or unrelated form improvements. D60 participant timing/scope, D52 competency deferral and downstream gates retained.

**Authority/limits:** D75 authorises local form changes and fictional checks only. Nine automated browser check groups pass, with final print/current-build follow-up and desktop/mobile/A4 inspection. No external requests or browser errors. All four master/client staff/full HTML files unchanged; client owner differs only by recipient heading. No real data collection, recording, uploads, account changes, installation/settings, agents, sending, publication, commit/push or backup claim. References are saved text, not attachments. Privacy/retention terms are clearly drafts, not an active client agreement. CE-S067 monthly-PDF governance completed during this session; latest v1.63 records preserved and D74 left unchanged.''' +s[b:]
row='''| D75 | Revise the reusable owner discovery form and corresponding BOOST copy, preserving answers and boundaries | AUTHORISED local changes and fictional testing by Brad, 2026-10-10; outputs REVIEW, final approval NOT CONFIRMED | Current detailed user request and implementation: CE-S068 / CE-R068; owner form v0.3, OWNER_FORM_REVISION.md and CE-005-HANDLING-001. Covers proposed handling explanation/separate notes and recording choices, category/recovery/private-information/support/authority controls, editable workflows, learning/first preference, material references and restrained brand elements. Originals retained; staff/full unchanged. No real client collection, recording, external upload/service, business-account changes, final content/policy/brand approval, participant trial, agents or release authority. D05/D23, D52 and D60 retained. |\n\n'''
s=s.replace('## 4. Task',row+'## 4. Task',1) if '## 4. Task' in s else s
if '| D75 |' not in s:
 pos=s.index('\n## 4.');s=s[:pos]+'\n'+row+s[pos:]
s=re.sub(r'^\| CE-005 \|.*$', '| CE-005 | Business profile, current-state mapping and shared assessment | 02_Discovery; handling draft in 03_Security; BOOST copy external | CE-004, satisfied for assessment specification under D05/D23 | REVIEW | D75/CE-S068 owner v0.3 master/client revision and fictional checks complete. Brad reviews form/handling decisions next. Real use, participant scope and master adoption remain unconfirmed; D60 timing and D52 competency deferral retained. |',s,flags=re.M)
insert='''### Owner discovery review

| ID | Task / location | Status | Approval gate |
|---|---|---|---|
| CE-005-OWNER-003 | Owner form v0.3 master and BOOST copy; `../02_Discovery/Client-facing/Owner_Discovery/`; handling proposal `../03_Security/CE-005_DISCOVERY_HANDLING_DRAFT.md` | REVIEW | D75/CE-S068: Brad reviews revised forms and resolves handling decisions before real use. Original answers/permissions preserved; draft terms do not constitute agreement. Fictional local checks complete; no participant authority. |

'''
s=s.replace('### Separate deferred discovery task',insert+'### Separate deferred discovery task',1)
s=re.sub(r'^\| Q09 \|.*$', '| Q09 | CE-005 content approval and service fit | Brad | CE-S068/D75: review owner master/client v0.3 and handling proposal. Content adoption and real collection remain unconfirmed. Fictional browser/visual checks complete, not participant testing. D60 trial timing and separately agreed scope retained. |',s,flags=re.M)
s=re.sub(r'^\| Q11 \|.*$', '| Q11 | Digital form and audio capture route | Brad | D39 local HTML/manual return retained. CE-S068 owner v0.3 save/close/reopen/edit/correction, v0.1/v0.2 compatibility and original permissions checked with fictional data. Materials capture references only; durable attachments/service need a separate decision. Recording remains optional, unimplemented and separate from AI processing. Prior audio accuracy and intended-client device checks remain open. |',s,flags=re.M)
s=s.replace('## 7. Session close-out', '| Q16 | Discovery privacy, storage and retention | Brad | CE-005-HANDLING-001 v0.1 Review. Confirm actual client storage/device/access/return, readers/recipients/privacy contact, separate notes/recording/transcript/file periods and start dates, maximum review point for unfinished work, final setup/support record, disposal and backup copies. 30 days proposed only. No active discovery policy established; real use waits. |\n\n## 7. Session close-out',1)
a=s.index('### 7.1 Latest close-out');b=s.index('\n### 7.2',a)
s=s[:a]+'''### 7.1 Latest close-out | CE-S068 / CE-R068

**Date/outcome:** 10 October 2026. Owner master and BOOST recipient form v0.3 Review; handling proposal v0.1 Review. Local changes and fictional checks complete under D75.
**Completed/current/blocked/next:** Form improvements complete. One next task: Brad reviews form and handling decisions. Actual client collection/recording/use remains gated; no blocker to local review. Content/policy/brand adoption NOT CONFIRMED.
**Changed files:** Owner HTML/readme, owner question/map/runtime sources, owner-only handling source and builder branches; OWNER_FORM_REVISION; CE-005_DISCOVERY_HANDLING_DRAFT; local review/test scripts and proof/check artefacts; BOOST owner HTML/register/review note; manifest v1.64, context v0.65, pointer/index, checkpoint/prompt. No staff/full HTML changes.
**Checks:** Nine fictional browser groups pass: conditional/Other/unknown controls, tool reuse, workflow detail/order/remove/undo, per-workflow restoration, learning/first preference, reference-only materials, save/close/reopen/edit, original/correction distinction, v0.1/v0.2 archives and blank new permissions, malformed import, inert markup, notes export gate, keyboard/mobile and print. Final current-build/print follow-up passes; desktop, mobile viewport and final 13-page fictional A4 proof inspected. Four staff/full fingerprints, original snapshots and master/client parity pass. Files/paths read back.
**Limits:** No participant, assistive-technology, physical-print, intended-client-browser or real storage/access/retention test. No active handling policy, encrypted export, automatic expiry or durable attachments. No real collection/recording/upload, agents, installation/settings, account changes, sending/publication, commit/push or backup claim. Initial combined reads truncated; relevant sections recovered with bounded reads. No inaccessible source relied on. Concurrent CE-S067 governance v1.63 was read and preserved before this append; its D74 and review assets remain unchanged.
**Checkpoint:** `Sessions/Checkpoints/2026-10-10-68_OWNER_DISCOVERY_REVISION.md`.
**Full prompt:** `Sessions/Prompts/2026-10-10-68_CE-R068.md`.
**Evidence:** `Sessions/Checkpoints/2026-10-10-68_CHECKS/RESULTS.json`, `PRESERVATION.json`, `VISUAL_REVIEW.md`, final desktop/mobile captures and print proof; `2026-10-10-68_ORIGINALS/`, including `PRE_CLOSEOUT_v1.63/`. Client originals stay in the external BOOST preparation folder.
**Recommended next-session model:** gpt-6.1-sol.
**Reasoning level:** high.
**Reason:** Review the form and resolve storage, privacy and retention choices without treating proposals as approvals.
**Model evidence:** Exact name/level supported by current tool metadata; recommendation only, no switch.
''' +s[b:]
manifest.write_text(s)
context=root/'04_Memory_and_Knowledge/PROJECT_CONTEXT.md';t=context.read_text();assert 'Version: 0.64.' in t;t=t.replace('Version: 0.64.','Version: 0.65.',1);a=t.index('CE-S067/D74:');b=t.index('\n### Historical files',a)
t=t[:a]+'''CE-S068/D75: owner discovery v0.3 Review is saved in the reusable master and external BOOST recipient copy. Read manifest header/2.1/D75/CE-005/CE-005-OWNER-003/Q09/Q11/Q16/7.1, `02_Discovery/Internal/Full_Discovery/OWNER_FORM_REVISION.md` and `03_Security/CE-005_DISCOVERY_HANDLING_DRAFT.md`.

One next task: Brad reviews the form and resolves the handling decisions. Draft terms, new permission choices and conditional controls remain for fictional review. Confirm actual client storage/access/return, readers/recipients/contact, retention by information type and start date, support record and disposal/backups before real use. A universal 30 days is not approved.

Nine fictional browser groups plus final current-build/print checks pass. Desktop/mobile/A4 proof inspected. Earlier answers and permissions retained on v0.1/v0.2 import; new permissions remain blank. Materials are text references only. Master/client staff/full forms unchanged. No participant trial, real collection, recording/upload, service/account changes, agents, installation/settings, sending/publication, commit/push or backup claim. Original snapshots and latest concurrent governance v1.63 preserved in CE-S068 originals.

CE-S067 monthly PDF v0.3 Review remains preserved under D74 and CE-WEB-002/Q15; no change to its approval/release gates. D52 competency deferral and D60 participant timing/scope remain.
''' +t[b:]
t=t.replace('first-meeting form v0.2 Review','first-meeting form v0.3 Review').replace('conditional controls and deferred planning v0.2 Review','conditional controls and handling proposals v0.3 Review');context.write_text(t)
checkpoint='00_Governance/Sessions/Checkpoints/2026-10-10-68_OWNER_DISCOVERY_REVISION.md';prompt='00_Governance/Sessions/Prompts/2026-10-10-68_CE-R068.md'
(gov/'NEXT_SESSION.md').write_text(f'''# Next session

Updated: 10 October 2026, Pacific/Auckland. Latest: CE-R068 / CE-S068. Manifest v1.64; context v0.65.

**Completed:** Owner discovery master and BOOST copy v0.3 Review. Clear draft handling explanation and separate notes/recording choices; tools/recovery/private-information/support/authority controls; editable workflows; learning/first preference; optional material references. Original files/answers/permissions preserved. Staff/full forms unchanged.
**One next task:** Brad reviews revised form and confirms handling decisions. Real collection/recording/use waits; local review is ready. 30-day retention remains proposed.
**Read:** AGENTS; manifest header/2.1/D75/CE-005/CE-005-OWNER-003/Q09/Q11/Q16/7.1; context startup; form review and handling proposal below.
- Master: `02_Discovery/Client-facing/Owner_Discovery/START_HERE.html`.
- BOOST: `/Users/admin/Developer/__BOOST/Discovery_Preparation_2026-10-09/Forms/Owner_Discovery.html`.
- Form review: `02_Discovery/Internal/Full_Discovery/OWNER_FORM_REVISION.md`.
- Handling proposal: `03_Security/CE-005_DISCOVERY_HANDLING_DRAFT.md`.
- Checks: `00_Governance/Sessions/Checkpoints/2026-10-10-68_CHECKS/RESULTS.json` and `VISUAL_REVIEW.md`.
- Full prompt: `{prompt}`.
- Checkpoint: `{checkpoint}`.

**Decisions:** Actual storage/access/return method; readers/recipients/privacy contact; separate notes/recording/transcript/file periods/start dates and unfinished-work review point; final setup/support record; disposal and backup handling. Do not mistake embedded drafts or fictional Yes answers for an active agreement.
**Checks/limits:** Nine fictional automated browser groups and final-build/print follow-up pass; desktop/mobile/13-page A4 proof inspected. Not participant testing. No actual storage audit, screen-reader/physical-print trial, durable attachments, real collection/recording/upload, installations/settings/accounts, agents, sending/publication or commit/push. Latest CE-S067 monthly-PDF handover preserved; D74 unchanged. D52/D60 and other gates retained.

Recommended next-session model: gpt-6.1-sol.
Reasoning level: high.
Reason: Review the form and resolve storage, privacy and retention choices without treating proposals as approvals.

Exact name/level supported by current tool metadata. Recommendation only; no model change.

Resume Clarity Engine from 00_Governance/NEXT_SESSION.md.
''')
index=gov/'NEXT_SESSION_MANIFEST.md';t=index.read_text();assert '| CE-R068 |' not in t;t=t.replace('## Entry requirements',f'| CE-R068 | 2026-10-10 | D75 owner master/BOOST v0.3 Review and handling proposals; fictional/visual checks complete; Brad reviews form and handling decisions next | `{prompt}` | `{checkpoint}` | Resume Clarity Engine from 00_Governance/NEXT_SESSION.md. |\n\n## Entry requirements',1);index.write_text(t)
(root/checkpoint).write_text(f'''# Clarity Engine owner discovery revision

CE-S068 | 10 October 2026, Pacific/Auckland | CE-005-OWNER-003 REVIEW

## Authority and scope

Brad requested resuming from NEXT_SESSION, inspecting forms/sources/controls/styling/approvals, revising the reusable owner form and corresponding BOOST copy, preserving originals/answers and the client/master boundary, keeping assets Review, and testing fictionally. The detailed request covers handling explanations and separate notes/recording choices; software/recovery/records/private-information/support/authority; editable workflows; improvement priorities; learning and accessible preferences; optional material references; local persistence, compatibility and rendered checks.

Explicit limits: local changes and fictional tests only. No final content approval, real client collection, recording, external upload/service or business-account changes. Staff/full forms unchanged. D75 records this scope. D05/D23 assessment requirements, D52 competency deferral and D60 trial scope/timing remain.

## Inspection and findings

Master located at `02_Discovery/Client-facing/Owner_Discovery/START_HERE.html`, generated by owner schema/runtime and shared builder. Client copy at `/Users/admin/Developer/__BOOST/Discovery_Preparation_2026-10-09/Forms/Owner_Discovery.html`. Both were blank. External ancestor instruction checks found no additional AGENTS file. Existing source controls/save/review/legacy behaviour and brand/document proposals inspected. Approved baseline requires actual handling controls but is not a privacy policy. Website notice is draft and enquiry-specific. No approved discovery policy or actual live record-storage decision established.

The current request replaces the previous PDF-review priority. During work another local session completed CE-S067 and advanced governance to v1.63/context v0.64/D74. Those latest files were reread and preserved under `2026-10-10-68_ORIGINALS/PRE_CLOSEOUT_v1.63/`. This close-out appends D75, v1.64/context v0.65 and CE-R068; it preserves D74, CE-R067 and all monthly-PDF work. No private client facts copied to master. Initial broad reads truncated and root-level context/manifest guesses were absent; actual routed files and relevant bounded sections recovered. No inaccessible source is relied on. Memory registry had no relevant match; no memory facts used.

## Completed changes

Owner assets v0.3 Review: handling proposal, permissions, category tools and name reuse, storage/recovery distinction, record-quality choices, private-type checks/decision owner, separate AI/computer support, Anyone confirmation, workflow examples/step detail/order/remove/undo, outcome priorities/problem location, learning areas/optional first preference and material availability/owner/use/reference. Local rule-based prompts only; no AI calls.

New terms remain labelled draft and fictional-review only. Notes exports require the new Yes choice; No/blank blocks downloads/review and answer printing without silently deleting earlier work. Recording optional and unimplemented; permission does not allow AI processing. Legacy non-empty answers, removed questions and permissions archive under original titles/versions; old permissions never fill the new ones. No actual upload; references only. New brand elements preserve the existing layout/system fonts and original mark. Brand adoption remains unconfirmed.

Saved paths: master HTML/readme; `02_Discovery/Internal/Full_Discovery/owner-questions.json`, `owner-map.json`, `owner-ui.mjs`, `owner-handling.mjs`, `build.mjs`, `OWNER_FORM_REVISION.md`; `03_Security/CE-005_DISCOVERY_HANDLING_DRAFT.md`; audit scripts `02_Discovery/Internal/Owner_Review_68/`; CE-S068 originals/checks; client owner HTML, ASSET_REGISTER.json and OWNER_FORM_REVIEW.md. Source-edit scripts are one-time audit records, not supported regeneration commands. Use the existing owner builder for regeneration; keep client heading derivative aligned.

## Checks and limits

`2026-10-10-68_CHECKS/RESULTS.json`: nine fictional browser groups PASS; final current-build/print follow-up PASS. Includes all required conditional/Other/unknown routes, representative workflow details/order/undo/per-workflow preservation, multi-select/first preference, reference-only material fields, save/close/reopen/edit/correction, v0.1/v0.2 migration, original permissions, malformed import rejection, inert markup, notes export controls, keyboard/mobile and print. No browser errors or external requests. Initial harness races were corrected; native first-choice select keyboard behaviour was unreliable here, so replaced with a tested radio group. Corrupt JSON errors are generic. No new dependency or settings change.

`PRESERVATION.json`: all initial originals match, four staff/full forms unchanged, client owner equals master apart from recipient title/heading. Final desktop/mobile viewport and A4 render inspected. Print floats/stranded labels corrected, white paper applied; 13-page filled fictional proof. Preliminary tiled mobile full-page capture not used as evidence. Read `VISUAL_REVIEW.md` for specific captures and limits.

Not participant testing. No assistive-technology, physical-print, intended-client browser/email, actual live storage/access/recovery/retention or legal review. Export is ordinary HTML, not encrypted or expiring. No durable attachment service. No client collection/recording/upload, account changes, agents, installation/settings, sending, publication, commit/push or backup claim.

## Current and one next task

Local implementation and fictional checks complete; assets remain Review. Brad reviews the revised owner form and handling choices. Confirm actual client storage/access/return, readers/recipients/contact, separate retention periods/start dates and unfinished-work review point, final setup/support record, disposal/backups. Thirty days is proposed, not approved. Supporting draft lists exact questions. Content/policy approval and any participant/client authority must be recorded separately before dependent use.

Full prompt: `{prompt}`. Pointer: `00_Governance/NEXT_SESSION.md`. Manifest v1.64/current routing and index match. Client source facts and staff/full assets remain separate.

Recommended next-session model: gpt-6.1-sol.
Reasoning level: high.
Reason: Review the form and resolve storage, privacy and retention choices without treating proposals as approvals.

Exact name/level supported by current tool metadata; recommendation only, no switch.

Resume Clarity Engine from 00_Governance/NEXT_SESSION.md.
''')
(root/prompt).write_text(f'''# Clarity Engine owner form and handling review

CE-R068 | 10 October 2026, Pacific/Auckland

- **Manifest version:** 1.64 REVIEW. Validate current header before acting; later decisions override this prompt.
- **Task ID/status:** CE-005-OWNER-003 / CE-005, REVIEW. CE-005-DIS-007 master and BOOST owner v0.3; CE-005-HANDLING-001 v0.1 Review.
- **Objective:** Brad reviews the revised forms and confirms the handling decisions. Do not start client/participant collection or implementation.
- **Sources:** AGENTS; NEXT_SESSION; manifest header/2.1/D05/D23/D75/CE-005/CE-005-OWNER-003/Q09/Q11/Q16/7.1; context startup; master `02_Discovery/Client-facing/Owner_Discovery/START_HERE.html`; `02_Discovery/Internal/Full_Discovery/OWNER_FORM_REVISION.md`; `03_Security/CE-005_DISCOVERY_HANDLING_DRAFT.md`; client `/Users/admin/Developer/__BOOST/Discovery_Preparation_2026-10-09/Forms/Owner_Discovery.html` and OWNER_FORM_REVIEW.md. Read `{checkpoint}` for exact continuation/conflicts/checks; source schemas/runtime only if changing behaviour.
- **Approvals:** D75 authorises local form revision/fictional testing, not final content/privacy/retention/brand adoption or real handling. D05/D23 assessment-specification approval unchanged. D52 competency parked; D60 participant timing/scope retained. D74/CE-S067 monthly PDF unchanged. No agent authority.
- **Questions/blockers:** actual client storage/device/account access, return method, readers/recipients/privacy contact, separate notes/drafts/corrections/recording/transcript/file periods and start dates, unfinished-work review point, final setup/support record, disposal/backups. Thirty days proposed. No blocker to local review; real collection/use remains gated.
- **Constraints:** preserve originals and all answers/permissions; master/client boundary; owner-only changes; NZ English, plain beginner language, Clarity Engine branding and restraint. No client data, recording, external upload/service, installations/settings/account changes, agents, sending/publication, commit/push or backup claim. A dropdown does not authorise consequential changes.
- **Output/location:** if Brad supplies decisions, record exact date/scope/evidence in manifest first; update the local handling proposal and owner-only embedded wording consistently, retaining originals and Review until expressly approved. Rebuild master with existing owner builder and update external recipient derivative. Do not overwrite saved answers. Leave staff/full unchanged unless a shared dependency truly requires a scoped change.
- **Checks:** nine fictional browser groups and final-build/print follow-up passed in `00_Governance/Sessions/Checkpoints/2026-10-10-68_CHECKS/RESULTS.json`. Visual/preservation notes alongside. Recheck affected behaviour only if changed. No participant, screen-reader, physical-print or actual live storage/retention test. References only, no attachments. Original-answer imports preserve both old versions and leave new permissions blank.
- **Next action:** review. Brad assesses the actual forms and resolves the listed handling choices; do not infer approval from review or silence.
- **Approval gate:** explicit content/policy decisions, verified applicable actual controls and separately scoped participant/client authority before real use. No self-authorisation of dependent work.
- **Handover:** read back outputs, update manifest, set one next task, save unique dated checkpoint/prompt, append index and update NEXT_SESSION. Preserve concurrent work; CE-S068 used the latest v1.63 records rather than restoring the older startup snapshot.

Recommended next-session model: gpt-6.1-sol.
Reasoning level: high.
Reason: Review the form and resolve storage, privacy and retention choices without treating proposals as approvals.

Exact name/level supported by current tool metadata; recommendation only, no switch.

Resume Clarity Engine from 00_Governance/NEXT_SESSION.md.
''')
client=Path('/Users/admin/Developer/__BOOST/Discovery_Preparation_2026-10-09');(client/'00_Governance/Sessions/Checkpoints/2026-10-10-68_OWNER_FORM_REVIEW.md').write_text(f'''# Clarity Engine owner form revision for BOOST

CE-S068 | 10 October 2026 | Review

Owner copy v0.3 and ASSET_REGISTER updated from the reusable master with BOOST recipient heading only. Originals preserved in `2026-10-10-68_ORIGINALS/`. Staff/full forms unchanged. Existing owner copy was blank. No real collection, recording, upload or account changes. See `OWNER_FORM_REVIEW.md`.

Master checkpoint: `{root/checkpoint}`.
Full prompt: `{root/prompt}`.
Next: Brad reviews form and handling decisions before real use.
Recommended next-session model: gpt-6.1-sol.
Reasoning level: high.
Reason: Review the form and resolve storage, privacy and retention choices without treating proposals as approvals.

Resume Clarity Engine from 00_Governance/NEXT_SESSION.md.
''')
print('Saved manifest v1.64, context v0.65, CE-S068/CE-R068, index and pointer; retained D74/CE-R067.')

from pathlib import Path
import json,re

root=Path.cwd(); src=root/'02_Discovery/Internal/Full_Discovery'
client=Path('/Users/admin/Developer/__BOOST/Discovery_Preparation_2026-10-09')
checks='00_Governance/Sessions/Checkpoints/2026-10-10-74_CHECKS'
instructions='''# Clarity Engine owner discovery form

Open [the form](START_HERE.html) in your browser. Complete it yourself or with Brad.

- Read **Before you start**, including Privacy and Storage and deletion. Choose separately whether notes and recording are allowed.
- Start with your business and tools, then explore one workflow. “I don't know yet” is fine.
- Edit an example workflow or add your own steps. Use **Move up**, **Move down**, **Remove** and **Undo removal** as needed. Open **Step details** for more space.
- Enter file names or references only. This form does not attach files or record meetings.
- **Save draft** before closing. Check the downloaded file opens and your answers are there. Keep it where only the agreed people can access it.
- Reopen that file to continue, or choose **Open a saved draft** in the latest form. Keep the original when importing an older file. Answer the current notes and recording choices again.
- **Check answers** creates a separate correction copy. Add corrections, use **Save copy**, then reopen it to check they were saved. Keep the editable draft too.
- Ask Brad how to return the saved files and how to get help. Nothing is sent automatically.

With notes No, continue by discussion without saving, printing or sharing answers. Earlier downloads stay separate. Leave out passwords, sign-in codes and private record contents. Completing or checking answers does not approve changes to tools or accounts.

For Brad: [background and release checks](../../Internal/Full_Discovery/OWNER_FORM_REVISION.md).
'''
(root/'02_Discovery/Client-facing/Owner_Discovery/READ_ME_FIRST.md').write_text(instructions)
for name,desc in [('Staff_Discovery','Answer for yourself. Ask the business contact or Brad if anything is unclear.'),('Full_Discovery','Use this for detailed follow-up. Start with the [short owner form](../Owner_Discovery/START_HERE.html) for a first meeting.')]:
 (root/'02_Discovery/Client-facing'/name/'READ_ME_FIRST.md').write_text(f'''# Clarity Engine {'staff' if name.startswith('Staff') else 'full discovery'} form

Open [the form](START_HERE.html) in your browser. {desc}

- Read **Before you start**, including Privacy and Storage and deletion. Agree notes, readers and return arrangements with Brad. Reconfirm these when reopening an earlier file.
- Answer one question at a time. “I don't know yet” is fine. Leave out passwords, sign-in codes and private record contents.
- With notes No, continue by discussion without saving, printing or sharing answers.
- **Save draft** before closing. Reopen the downloaded file and check your answers are there.
- **Check answers** makes a separate correction copy. Add corrections, use **Save copy**, then reopen it to check they were saved. Keep the editable draft too.
- Save files where only the agreed people can access them. Ask Brad how to return them and how to get help.

Nothing is sent automatically. Recording, supplying files, AI use and changes to tools need separate permission.

For Brad: [facilitator notes](../../Internal/Full_Discovery/AUDIENCE_FORMS.md).
''')
handling='''# Clarity Engine discovery handling record

CE-005-HANDLING-001 | v0.2 | Review | 10 October 2026

Purpose: keep the current form wording, decisions and real-use checks together. Brad Friis approves master standards. D80 / CE-R072 and the current resumption request authorise local incorporation, supporting documents and checks. Incorporation is not adoption of every term. Approval of content and real client use: STATUS: NOT CONFIRMED.

## Current wording and boundaries

The two passages in [client privacy wording](CE-005_CLIENT_PRIVACY_DRAFT.md) are incorporated in owner v0.4, staff v0.2 and full v0.3, including the matching BOOST preparation copies. Embedded source: [owner-handling.mjs](../02_Discovery/Internal/Full_Discovery/owner-handling.mjs). Use one starting point: 30 calendar days after both setup completion and client sign-off. The older session-date recording periods and indefinite support exception are superseded proposals, preserved in CE-S074 originals.

The downloaded HTML contains answers. It does not transmit, encrypt or expire them. Only the selected saved draft is read locally; imported scripts do not run. Materials are text references, not attachments. There is no recording or AI feature. No actual client collection, deletion or account inspection occurred.

## Decision and evidence record

| Item | Current evidence/status | Decision or check needed before real use |
|---|---|---|
| Storage | User-stated, 10 October: encrypted Google Drive folder is Clarity Engine's client-record storage | Record actual account/folder owner, exact destination, encryption scope, authorised access/sharing, device syncing and recovery evidence in the client workspace. No end-to-end encryption or NZ-only claim. |
| Timing | User-stated: 30 days after setup and approval sign-off, then delete unless otherwise arranged | Record completion and sign-off dates, later date as the trigger, covered records, due date and responsible person. No automatic expiry is implemented. |
| Readers | Authorised people who need access is incorporated wording; actual roster unresolved | Brad confirms required roles, client access, any helper and provider processing/access. Do not promise sole access without checking. |
| Contact and return | Brad Friis is the proposed privacy contact; manual download/return retained under D39 | Confirm a reachable phone/email or other agreed contact and specific permitted return route. Ask Brad rather than inventing an address. |
| Scope | Purpose is planning/completing the agreed business AI setup | Confirm each person's authority and what may be discussed, saved, supplied or processed. Reuse relevant answers. |
| Exceptions | Written variations and specific legally required records are assistant-added terms, incorporated for review | Brad accepts/corrects them. Any exception needs purpose, exact records, reason, authority, duration/end date, access and next review. Get suitable advice where obligations are unclear. |
| Unfinished work | Completion/sign-off trigger leaves cancelled, stalled or unsigned work without an endpoint | Proposal: Brad reviews after 30 days without activity or on cancellation, contacts the business and records a definite disposal/return date. This is a proposed review point, not an approved deletion deadline. |
| Disposal | Responsibility and actual controls unverified | Brad confirms an accountable person, active storage, synced/downloaded/device copies, Drive bin, backup/recoverable/provider copies and copies held by others. Record feasible scope and any limits before promising deletion. No deletion is authorised here. |
| Release | Presentation finished; policy adoption and applicable controls pending | Brad records content decision and verified current-method controls, then separately authorises intended client use. Do not infer authority from a Yes entered during local checks. |

## Minimum record classes for Brad's decision

| Class | Recommended treatment, not approved |
|---|---|
| Notes, forms, drafts and correction copies | Covered setup files; the same completion-plus-sign-off trigger and 30 days. Keep originals/corrections distinct while needed. |
| Supplied working files | Same trigger; collect only necessary permitted content. Record source owner, destination and return/disposal choice. |
| Recordings and transcripts | Same trigger if separately authorised; no earlier session-date clock. Confirm any transcription service separately from recording. |
| Final setup handover | Give the business its own copy through the agreed method. Clarity Engine's copy follows the same rule unless a specific different arrangement is accepted. |
| Approval/support reference | Keep only the minimum agreed record. Support continuing does not extend all raw files. Any different period needs a recorded purpose and endpoint. |
| Required records | Identify actual obligations with suitable advice; separate only the necessary records. No blanket legal or support hold. |
| Downloads, sync, bin, backups and provider copies | Identify owners, access and recoverability; define feasible disposal and limits. This form cannot manage these copies. |

## Ask, check, record and act

1. **Ask:** confirm the rows above with Brad. Do not ask again whether local form changes are allowed.
2. **Check:** for the intended method, inspect authorised evidence for access, destination, return, recovery and disposal. A user statement or vendor page does not prove the account's configuration.
3. **Write down:** decision date, approver and scope; applicable form/terms version; allowed people/method/records; observed evidence; open point, responsible person and due/review date. Keep client identifiers and actual paths in the client workspace, outside the master repository.
4. **If missing:** hold the affected collection, transfer or processing. Ask the information owner or suitable support/adviser. Confirm a reachable incident/help contact and manual fallback. No AI upload, recording or changes follow from discovery permission.
5. **When approved:** keep a copy of the terms actually accepted with the client record. Record actual notes/recording decisions separately. Completion/sign-off dates are later setup milestones; checking discovery answers is not setup sign-off.

## Permission preservation

Owner imports from v0.1, v0.2 and v0.3 archive original question titles, answers and permissions with their source version. Current notes and recording choices start unanswered. Earlier original files and terms remain preserved. Original workflow and material answers survive. Notes No blocks owner save, correction export and print; direct print hides answer content. Existing files are not deleted. Screenshots/source editing are outside this interface's control.

Staff/full keep their existing questionnaire behaviour and manual permission arrangements. Their existing free-text permission fields are statements under their original arrangements, not agreement to new terms. Brad must reconfirm handling before use; these forms do not enforce the owner's Yes/No export gate. This existing limitation is internal and remains a release check.

## Checked sources and limits

- [CE-004 security baseline](CE-004_SECURITY_BASELINE.md), S01-S03/S09-S10, section 2.1, R01/R07 and stop/re-entry rules: approved assessment requirements, not actual client readiness.
- [Google Drive deletion guidance](https://support.google.com/drive/answer/2375102), checked 10 October 2026: bin entries can remain another 30 days; shared access can continue until permanent deletion. This is a reason to check feasible disposal, not an instruction or authority to delete.
- [NZ retention principle](https://www.privacy.org.nz/privacy-principles/9/), checked 10 October 2026: retain personal information only as long as needed for a lawful purpose. It does not prescribe or certify this policy.
- [NZ access guidance](https://www.privacy.org.nz/your-rights/ask-for-your-information/), checked 10 October 2026, supports a contact route for access/correction. Principle 7 refresh timed out this session; earlier CE-S070 check is retained, not reverified here.
- Functional/visual evidence: [CE-S074 checks](../00_Governance/Sessions/Checkpoints/2026-10-10-74_CHECKS/). No participant/assistive-technology trial, actual storage/access audit, deletion exercise, intended-client device check or legal certification.

One next task: Brad reviews the finished pack, resolves material handling choices and supplies applicable control evidence before any separately authorised real use.
'''
(root/'03_Security/CE-005_DISCOVERY_HANDLING_DRAFT.md').write_text(handling)
p=root/'03_Security/CE-005_CLIENT_PRIVACY_DRAFT.md';s=p.read_text().replace('v0.1, Review','v0.2, Review')
s=s.replace('Old proposal, owner-form embedded terms, staff/full forms and client copies remain unchanged. After wording decisions, reconcile affected sources in a separately authorised revision before use.','CE-S074 / D80 incorporates these passages in the rebuilt owner, staff and full forms and BOOST copies. The current handling record supersedes the older separate-period proposals. Incorporation does not approve proposed additions or verify controls.')
s=s.replace('- **One next task:** Brad reviews this wording and resolves the remaining handling details before any real use.','- **One next task:** Brad reviews the finished discovery pack and resolves the remaining handling details and actual-control evidence before any real use.')
p.write_text(s)
revision='''# Clarity Engine owner form background

CE-005-DIS-007 | v0.4 | Review | 10 October 2026

Purpose: maintain the reusable form and matching BOOST recipient copy. Brad Friis approves master standards. Local implementation authorised by D80 / CE-R072 and the current request. Presentation is finished; content/privacy approval and actual-control readiness remain NOT CONFIRMED. This is the internal release record, separate from short client instructions.

## Current files and maintenance

- Master: [owner form](../../Client-facing/Owner_Discovery/START_HERE.html) and [short instructions](../../Client-facing/Owner_Discovery/READ_ME_FIRST.md).
- Sources: owner-questions.json, owner-ui.mjs, owner-handling.mjs and build.mjs. Rebuild the affected variant using the existing Node/OpenSSL route in README.md. Generated owner-map.json is a source map, not answers.
- BOOST: /Users/admin/Developer/__BOOST/Discovery_Preparation_2026-10-09/Forms/Owner_Discovery.html. Same controls/terms, recipient heading only. Blank on delivery; no private BOOST facts entered the master.
- Matching staff v0.2/full v0.3 terms and client instructions updated narrowly. Their questions and existing behaviour are preserved.
- Privacy passages: [wording](../../../03_Security/CE-005_CLIENT_PRIVACY_DRAFT.md). Decisions, record classes and precise release blockers: [handling record](../../../03_Security/CE-005_DISCOVERY_HANDLING_DRAFT.md).
- Originals: ../../../00_Governance/Sessions/Checkpoints/2026-10-10-74_ORIGINALS/. BOOST originals remain in its own workspace at the matching path. Prior checkpoints and test fixtures are unchanged.

## What changed and how it works

- Privacy and storage links open inside the file and survive saving, reopening, correction copies and print. One retention trigger replaces conflicting proposals: 30 days after both completion and client sign-off.
- Removed fictional/made-up/review-only client instructions, including schema hints and generated copies. Useful examples, unknown options and Save draft remain. Asset status stays Review in background records.
- Owner source version is 0.4. Imports accept 0.1, 0.2 and 0.3. Original titles, answers and permissions stay in the versioned archive. New notes and recording choices are blank after upgrade and need fresh answers.
- Notes No or unanswered blocks owner save/correction/print controls and hides answer content during direct print. Recording is optional, unimplemented and separate from AI permission. Staff/full retain manual agreements and do not enforce the owner export gate.
- Existing category/private-information/support/authority, workflow editing/order/undo, learning preferences and material-reference controls remain. An authority answer is a statement to check, not permission to act.
- Earlier workflow details and inactive answers remain saved. Import reads bounded JSON locally, without executing imported scripts. Maximums remain 12,000 characters per answer, 30 steps, 60 added accounts and 100 workflow detail sets.
- Saving downloads readable HTML; no transmission, encryption, attachment, automatic deletion or AI call is provided. Keep downloaded copies in the agreed client location outside the master library.

## Facilitation

- **Ask this:** confirm agreed handling and separate notes/recording choices, then start with business, people and tools. Explore one representative workflow.
- **Check this:** the handling record's release conditions for the intended method. Old Yes answers apply only to old terms. A correction acknowledgement does not approve setup or changes.
- **Write down this:** answers as statements, necessary references, who can confirm unknowns, and exact permission/version/date/scope in the client workspace.
- **If missing:** use “I don't know yet”, identify a responsible contact and hold affected activity. Ask the owner or appropriate adviser. Do not assume access, backup protection or authority.
- **Do this:** save/reopen/check the editable draft; create/save/reopen the separate correction copy. **Expected result:** original answers and new comments remain distinct. Confirm the intended client device before live use.

## Checks, limits and next step

Evidence: ../../../00_Governance/Sessions/Checkpoints/2026-10-10-74_CHECKS/RESULTS.json and VISUAL_REVIEW.md. Local sample-data checks are author checks, not a participant or assistive-technology trial. No real collection, storage audit, recording, upload, deletion, account/settings change, installation, publication or backup claim.

One next task: Brad reviews the forms and remaining handling/control decisions. Successful build/rendering does not approve the policy or real use. D05/D23 assessment requirements and D52 competency deferral remain.
'''
(src/'OWNER_FORM_REVISION.md').write_text(revision)
# Update current navigation while retaining detailed coverage and earlier check evidence.
p=src/'AUDIENCE_FORMS.md';s=p.read_text().replace('Version 0.2 | Review | 9 October 2026','Version 0.3 | Review | 10 October 2026')
s=s.replace('## Purpose and authority','''Current pack: owner v0.4, staff v0.2, full v0.3. D80 / CE-R072 authorises local finalisation. Read [OWNER_FORM_REVISION.md](OWNER_FORM_REVISION.md) and the [handling record](../../../03_Security/CE-005_DISCOVERY_HANDLING_DRAFT.md) for current permissions, release blockers and CE-S074 checks. Prior version/check statements below are historical coverage evidence, not current release authority.

## Purpose and authority''')
s=s.replace('The owner v0.2 source contains 49 possible questions/follow-ups across four sections, with conditional questions shown only when relevant. Its six folded note fields remain. Staff v0.1 remains 18 questions in three sections, plus six note fields.', 'The owner v0.4 source contains 97 possible questions/follow-ups across four sections, with five permission fields and conditional questions shown only when relevant. Staff v0.2 retains 18 questions in three sections, plus six note fields.')
s=s.replace('Staff/full wording is unchanged.','Staff/full questionnaire wording and behaviour are preserved; shared privacy/storage presentation is updated.')
p.write_text(s)
p=src/'README.md';s=p.read_text();s=s.replace('## Audience forms | CE-S047','''## Current pack | CE-S074

Owner v0.4, staff v0.2 and full v0.3 share current privacy/storage text from owner-handling.mjs. Source versions remain staff 0.1 and full 0.7 because their question schema is unchanged. Owner 0.4 imports 0.1/0.2/0.3 with archived permissions and fresh current notes/recording choices. Read OWNER_FORM_REVISION.md and the handling record before use. Prior checks below are historical. Current checks are in 2026-10-10-74_CHECKS; policy adoption and real use remain unapproved.

## Audience forms | CE-S047, historical''');p.write_text(s)
p=root/'02_Discovery/CE-005_FACILITATOR_GUIDE.md';s=p.read_text().replace('Version 0.6 | Review | 9 October 2026','Version 0.7 | Review | 10 October 2026')
s=s.replace('## Before the conversation','''## Current handling

Read the [current handling record](../03_Security/CE-005_DISCOVERY_HANDLING_DRAFT.md) before arranging real use. Explain the form's Privacy and Storage and deletion sections. One proposed clock covers setup files: 30 days after both completion and client sign-off. Confirm exact coverage, readers/contact, return, unfinished work and disposal/copies with Brad; check actual protections. Those unresolved items block release, not the authorised local preparation.

Older owner permissions stay with their original version. Current notes/recording choices must be answered separately. Recording does not permit AI processing. Staff/full use manual permission agreements; check them before any saving or sharing. The form does not encrypt, transmit or expire downloads. Ask Brad for the agreed return/help route. Reuse established answers and ask only what is missing.

## Before the conversation''');p.write_text(s)
p=root/'02_Discovery/CE-005_ASSESSMENT_BACKGROUND.md';s=p.read_text().replace('Version 0.5 | Review | 9 October 2026','Version 0.6 | Review | 10 October 2026')
s=s.replace('| CE-005-DIS-001 | 0.6 Review','| CE-005-DIS-001 | 0.7 Review').replace('| CE-005-DIS-003 | 0.5 Review','| CE-005-DIS-003 | 0.7 Review').replace('| CE-005-DIS-004 | 0.5 Review','| CE-005-DIS-004 | 0.6 Review').replace('| CE-005-DIS-006 | 0.1 Review','| CE-005-DIS-006 | 0.3 Review')
s=s.replace('## 2. One record, with reusable answers','''Current owner v0.4 and staff v0.2 use the same privacy/storage wording as full v0.3. [Handling decisions and release checks](../03_Security/CE-005_DISCOVERY_HANDLING_DRAFT.md) are the current route; CE-S074 replaces earlier conflicting retention proposals. Keep master content approval, respondent permissions, setup sign-off and real-use authority separate. The 30-day trigger starts after both setup completion and client sign-off, not the interview date or correction acknowledgement.

## 2. One record, with reusable answers''');p.write_text(s)
# Deliver matching blank recipient forms, without copying client records to the master.
for folder,name in [('Owner_Discovery','Owner_Discovery'),('Staff_Discovery','Staff_Discovery'),('Full_Discovery','Full_Discovery')]:
 s=(root/'02_Discovery/Client-facing'/folder/'START_HERE.html').read_text()
 if folder=='Owner_Discovery':
  s=s.replace('<h1>Your business and AI</h1>','<p class="kicker">For BOOST</p><h1>Your business and AI</h1>')
 (client/'Forms'/f'{name}.html').write_text(s)
(client/'OWNER_FORM_INSTRUCTIONS.md').write_text(instructions.replace('# Clarity Engine owner discovery form','# Clarity Engine discovery for BOOST').replace('(START_HERE.html)','(Forms/Owner_Discovery.html)').replace('(../../Internal/Full_Discovery/OWNER_FORM_REVISION.md)','(OWNER_FORM_REVIEW.md)'))
(client/'OWNER_FORM_REVIEW.md').write_text('''# Clarity Engine discovery pack background for BOOST

BOOST-OWNER-001 | v0.4 | Review | 10 October 2026

Current entry: [all documents](START_HERE.html). Short owner instructions: [instructions](OWNER_FORM_INSTRUCTIONS.md). Owner form v0.4 matches the reusable master with a BOOST recipient heading. Staff v0.2 and full v0.3 share the same privacy/storage text; their existing questionnaires/behaviour are preserved. All delivered forms are blank. No client facts or answers were copied into the reusable master.

D80 / CE-R072 and the current resumption request authorise these local preparation changes. Finished presentation does not approve policy terms, controls or real use. Content approval and real-use release: NOT CONFIRMED.

Brad must resolve readers/contact/return, exact record coverage and exceptions, cancelled/stalled/unsigned work, disposal responsibility and downloaded/bin/backup/provider copies; verify applicable actual controls before release. One retention clock is 30 days after BOTH completion and client sign-off. Written variations/legal exceptions remain proposed additions, not silently approved. Recording and AI use need separate permission.

Owner imports archive old original questions/answers/permissions and require fresh notes/recording choices. Owner notes No blocks export/print; staff/full keep manual permission agreements and do not enforce that gate. Keep downloaded client records in the agreed operational location outside the master library. The preparation folder is not an approved live-answer location.

Master background: /Users/admin/Developer/____Clarity Engine Business Setup/02_Discovery/Internal/Full_Discovery/OWNER_FORM_REVISION.md.
Handling record: /Users/admin/Developer/____Clarity Engine Business Setup/03_Security/CE-005_DISCOVERY_HANDLING_DRAFT.md.
Checks: /Users/admin/Developer/____Clarity Engine Business Setup/00_Governance/Sessions/Checkpoints/2026-10-10-74_CHECKS/RESULTS.json.
Client originals: 00_Governance/Sessions/Checkpoints/2026-10-10-74_ORIGINALS/.

Current quick/detailed guides, worksheet, source comparison and asset register have matching routes. Earlier supplied-source facts remain statements awaiting owner verification; no new client facts were inferred. Local checks use sample data and are not participant trials.

One next task: Brad reviews the finished pack and remaining handling/control decisions before any separately authorised real use. No real collection, recording, upload, sending, deletion or account changes occurred.
''')
p=client/'BOOST_QUICK_GUIDE.md';s=p.read_text().replace('## 1. Agree notes · 0–10 min','[Save, reopen and return instructions](OWNER_FORM_INSTRUCTIONS.md).\n\n## 1. Agree notes · 0–10 min')
s=s.replace('Agree what you may discuss and note, who can agree, who may read the notes, where they go and how long they stay.','Read Before you start, including Privacy and Storage and deletion. Agree what may be discussed and noted, who may read it and how to return it. Setup files follow one clock: 30 days after both setup completion and client sign-off.')
p.write_text(s)
for name in ['BOOST_SESSION_RUN_SHEET','BOOST_DISCOVERY_ASSESSMENT','BOOST_JOB_WALKTHROUGH']:
 p=client/(name+'.md');s=p.read_text().replace('made-up example','example without private details')
 s=s.replace('owner form v0.2','owner form v0.4').replace('owner form/source v0.2','owner form/source v0.4').replace('facilitator guide v0.6','facilitator guide v0.7')
 if name=='BOOST_SESSION_RUN_SHEET':
  s=s.replace('## ', '## ',1)
  i=s.index('\n## ');s=s[:i]+'''\nCurrent form instructions: [save, check and return](OWNER_FORM_INSTRUCTIONS.md). Read the form's Privacy and Storage and deletion text before agreeing notes. The retention clock begins after both setup completion and client sign-off. Brad confirms the actual return route and handling arrangements before use. Detailed release checks are in [background](OWNER_FORM_REVIEW.md).\n'''+s[i:]
 p.write_text(s)
p=client/'Checks/build-pack.mjs';s=p.read_text().replace('Review copy · 10 October 2026','10 October 2026')
s=s.replace("'BOOST_QUICK_GUIDE'];","'BOOST_QUICK_GUIDE','OWNER_FORM_INSTRUCTIONS'];")
s=s.replace('Agree note handling first. Save a draft before closing.','Read Before you start. <a href="OWNER_FORM_INSTRUCTIONS.html">Save, reopen and return instructions</a>.')
s=s.replace('<p class="note">Review copy. Business details and actual note handling need confirmation.</p>','<p class="note">Ask Brad at Clarity Engine for help or the agreed return method.</p>')
p.write_text(s)
p=client/'ASSET_REGISTER.json';d=json.loads(p.read_text())
d['next_task']='Brad reviews the finished discovery pack and remaining handling/control decisions before separately authorised real use.'
d['client_form_changes']='CE-S074/D80: owner v0.4, staff v0.2 and full v0.3; current shared privacy/storage wording, short instructions and matching companion routes. Originals preserved. Blank forms delivered; no real-use approval inferred.'
d['owner_form'].update(version='0.4',authority='D80 / CE-R072 and current resumption request, 10 October 2026; CE-S074',handling='Current client presentation; proposed policy additions and actual-control/release decisions remain pending.',answers='Delivered blank. Earlier owner imports preserve original answers/permissions and require fresh current notes/recording choices.')
for a in d['assets']:
 a['version']='0.4' if a['id']!='BOOST-DIS-004' else '0.3'
 a['dependencies']=[x.replace('owner form v0.2 Review','owner form v0.4 Review').replace('BOOST-DIS-002 detailed guide v0.2 Review','BOOST-DIS-002 detailed guide v0.4 Review') for x in a['dependencies']]
 a['authority']+='; D80 / CE-S074 local handling/route consistency update'
d['assets'].append({'id':'BOOST-OWNER-INSTRUCTIONS-001','title':'Clarity Engine discovery for BOOST','version':'0.1','status':'Review','purpose':'Short client save/reopen/correction/return instructions','location':[str(client/'OWNER_FORM_INSTRUCTIONS.md'),str(client/'OWNER_FORM_INSTRUCTIONS.html')],'authority':'D80 / CE-R072; CE-S074','approval_evidence':None,'dependencies':['owner form v0.4 Review'],'branding':'Clarity Engine'})
d['companion_forms']={'staff_version':'0.2','full_version':'0.3','questionnaire_behaviour':'preserved','handling_source':'owner-handling.mjs v0.2 Review'}
p.write_text(json.dumps(d,indent=2)+'\n')
print('Supporting documents and BOOST source pack saved. Rebuild BOOST document HTML next.')

from pathlib import Path
import json,hashlib,re
root=Path.cwd(); rel='01_Brand_System/Review/CE-S102-FOUNDATIONS'; out=root/rel
manifest=root/'00_Governance/PROJECT_MANIFEST.md'; context=root/'04_Memory_and_Knowledge/PROJECT_CONTEXT.md'
checkpoint='00_Governance/Sessions/Checkpoints/2026-10-12-102_FOUNDATIONS_AND_TYPE_APPROVAL.md'
prompt='00_Governance/Sessions/Prompts/2026-10-12-102_CE-R102-FOUNDATIONS.md'
report=rel+'/FOUNDATIONS.md'; verify=rel+'/CLOSEOUT_VERIFICATION.json'
model='''Recommended next-session model: gpt-6.1-sol.
Reasoning level: medium.
Reason: Review the bounded visual foundations and human-control requirements before the booking prototype.
Exact available model and supported level from current host metadata; recommendation only, no model switch claimed.'''
brief=f'''**Completed, CE-S102-FOUNDATIONS / D112–D113:** Brad approved option A: Frama Regular headings, Neue Montreal Regular body and Medium emphasis. Selection task CE-TYPE-101 APPROVED within that scope. Logo held unchanged while Brad trials fonts and supplies an update. Stage 2 foundation sheet, shared CSS and background specification saved in `{rel}/`. Typography approval is separate from foundation/master/prototype/site/publication acceptance.

**Current/next:** CE-FOUNDATION-102 v1.0 REVIEW. One next task: Brad reviews the foundation sheet and accepts it for Stage 3 or gives precise corrections. Stage 3 booking story waits for that review decision; Stage 4 additional stories wait for prototype acceptance. The four already selected scenario categories remain booking, complaint, debtors report with human selection/email drafts, and meeting deliverables/owners/individual emails. No repeat A/B/C or category question.

**Human control, D113:** Read the supplied AI UX Playground article as guidance. Foundations distinguish prepared, review, editing/withheld, approved, sending, sent and failed/unknown outcomes. Full recipient, date/time/time zone, duration, subject and message stay visible. Edit requires approval of the revised content. No automatic approval; confirmed success only for Sent; partial/unknown failure must avoid duplicate sending. This is a static component reference with explanatory button feedback, not implemented sending or playback.

**Checks/limits:** Seven Chrome widths 320–1920 px pass layout/font/image checks; sampled custom families/macrons confirmed. Keyboard focus/Enter, explicit no-send feedback, 320 px font-unavailable fallback, reduced-motion zero durations, 17 text/boundary contrast calculations and sample Thursday/NZDT/30-minute date check pass. Final desktop/phone review panels visually inspected. All 266 protected earlier files match baseline hashes. No participant, physical-device, Safari/Firefox, assistive-technology, office-app, formal accessibility or animation/state-machine test. Logo dark-header contrast and full homepage above-fold composition remain deferred.

**Preservation/approval gate:** Existing sites, Stage 1 comparisons, logo and document rules unchanged. Font binaries read from the supplied Downloads location; not copied/installed. No live system, settings, agents, real sending, Git mutation or publication. Foundation acceptance for Stage 3 is next; master adoption, prototype acceptance, site replacement and publication remain separate. Prior P2–P7/API/BOOST/portal decisions retained.

{model}'''
# Abort if governance changed since this task began; preserve concurrent work.
for path in ['00_Governance/PROJECT_MANIFEST.md','00_Governance/NEXT_SESSION.md','00_Governance/NEXT_SESSION_MANIFEST.md','04_Memory_and_Knowledge/PROJECT_CONTEXT.md']:
 assert (root/path).read_bytes()==(out/'originals'/path).read_bytes(), 'Concurrent change: '+path
# Source preservation verified before writing governance.
base=json.loads((out/'BASELINE.json').read_text())
changes=[p for p,h in base.items() if not (root/p).is_file() or hashlib.sha256((root/p).read_bytes()).hexdigest()!=h]
assert not changes,changes
m=manifest.read_text();assert '**Version:** 2.00 REVIEW' in m
m=m.replace('**Version:** 2.00 REVIEW','**Version:** 2.01 REVIEW',1)
m=re.sub(r'^\*\*Status:\*\*.*$', '**Status:** REVIEW - Option A selected/approved under D112; Stage 2 foundations complete for review under D113. Logo held unchanged; Stage 3 waits for foundation acceptance; API BLOCKED retained',m,count=1,flags=re.M)
route=f'Current FOUNDATION route: header/2.1/D112–D113/CE-FOUNDATION-102/7.1; `{report}` and `{rel}/APPROVAL_RECORD.md`. A is approved for the staged direction. Review new foundations for Stage 3 next; logo unchanged pending Brad\'s file. No live systems or publication.\n\n'
m=m.replace('Current TYPE route:',route+'Preserved TYPE route:',1)
m=m.replace('### 2.1 Current task and approval briefing\n\n','### 2.1 Current task and approval briefing\n\n'+brief+'\n\n### Preserved Stage 1 briefing\n\nThe pending typography choice below is historical and superseded only by D112.\n\n',1)
decisions='''| D112 | Select option A and continue Stage 2; hold current logo unchanged | APPROVED typography direction by Brad, 2026-10-12; local foundation preparation AUTHORISED | Exact request: “A is the selected option - approved.” Frama Regular headings, Neue Montreal Regular body/Medium emphasis as rendered in CE-TYPE-101 v1.0. Brad is trialling fonts with the mark and will supply an updated file; leave current logo unchanged meanwhile. No wider master-standard, prototype, current-site replacement or publication approval. APPROVAL_RECORD.md in CE-S102-FOUNDATIONS records evidence and limits. |
| D113 | Apply supplied human-in-the-loop guidance within agreed workflow-animation stages | USER-REQUIRED design constraints, Brad, 2026-10-12; foundation outputs REVIEW | Read https://aiuxplayground.com/pattern/human-in-the-loop. Distinct prepared/review/approved/sending/sent/failed states; pause for explicit human decision; full recipient/date/time/message; Edit, Withhold, Approve and send; edit requires revised-content approval; confirmed success only; failures and duplicate prevention. Keep preparation concise and review still/readable. Guidance does not expand scope or connect systems. Logo hold reiterated. Stage 2 static specification and sheet complete; later behaviour tests deferred to Stage 3. |
'''
m=m.replace('\n## 4. Ordered build tasks','\n'+decisions+'\n## 4. Ordered build tasks',1)
old='| CE-TYPE-101 | Stage 1 typography comparisons; `01_Brand_System/Review/CE-S101-TYPE/REVIEW.md` and rendered boards/PDFs | 01_Brand_System | D111 / current staged request | REVIEW | Brad chooses A/B/C or gives typography corrections; no Stage 2 rule adoption, full animation, master adoption or publication inferred |'
new='| CE-TYPE-101 | Stage 1 typography comparisons and option A selection; CE-S101-TYPE preserved; CE-S102-FOUNDATIONS/APPROVAL_RECORD.md | 01_Brand_System | D111 / D112 | APPROVED | Option A pairing approved for staged direction only; no blanket comparison-layout, master-standard, prototype or publication approval |\n| CE-FOUNDATION-102 | Stage 2 visual foundations, human-control state specification and static sheet; `'+report+'` | 01_Brand_System | D112 / D113; A selected | REVIEW | Brad reviews foundations for Stage 3; logo remains unchanged; no animation/live-system/master/site/publication approval inferred |'
assert old in m;m=m.replace(old,new,1)
oldheading='### 7.1 Latest close-out | CE-S101-TYPE / CE-R101-TYPE'
newclose=f'''### 7.1 Latest close-out | CE-S102-FOUNDATIONS / CE-R102-FOUNDATIONS

Date: 12 October 2026. Manifest: 2.01 Review. Context: 1.02.

{brief}

Checkpoint: `{checkpoint}`. Full prompt: `{prompt}`. Verification: `{verify}`.
Changed files: new CE-S102-FOUNDATIONS folder; manifest; context; NEXT_SESSION.md; appended NEXT_SESSION_MANIFEST.md; new checkpoint and prompt. Prior Stage 1/website/document assets remain byte-for-byte unchanged.

### Preserved close-out | CE-S101-TYPE / CE-R101-TYPE'''
assert oldheading in m;m=m.replace(oldheading,newclose,1);manifest.write_text(m)
c=context.read_text();assert 'Version: 1.01.' in c;c=c.replace('Version: 1.01.','Version: 1.02.',1)
c=c.replace('Current TYPE route:',route+f'Current checkpoint: `{checkpoint}`. Full prompt: `{prompt}`. Visuals and checks: `{rel}/`. Prior A/B/C pending text below is historical; D112 resolves the bounded selection.\n\nPreserved TYPE route:',1);context.write_text(c)
nexttext=f'''# Next session

Updated: 12 October 2026, Pacific/Auckland. CE-S102-FOUNDATIONS / CE-R102-FOUNDATIONS. Manifest v2.01; context v1.02.

{brief}

Review sheet: `{rel}/index.html`. Desktop/phone workflow images: `{rel}/workflow-1440.png` and `workflow-390.png`. Background specification: `{report}`. Original local HTML auto-open limitation remains; use saved images or open manually. No claim of current preview visibility.

Checkpoint: `{checkpoint}`. Full prompt: `{prompt}`. Verification: `{verify}`.

Resume Clarity Engine from 00_Governance/NEXT_SESSION.md.
'''
(root/'00_Governance/NEXT_SESSION.md').write_text(nexttext)
(root/checkpoint).write_text(f'''# Clarity Engine typography approval and Stage 2 checkpoint

ID: CE-S102-FOUNDATIONS. Date: 12 October 2026, Pacific/Auckland.
Manifest: 2.01 Review. Context: 1.02. Asset: CE-FOUNDATION-102 v1.0 Review.

## Scope and authority

D112 records Brad's explicit selection of A and instruction to continue. Current logo held unchanged while he trials fonts and supplies an updated file. D113 records the supplied article and current human-control requirements. The existing staged brief authorises local Stage 2 foundation preparation following selection. It does not authorise Stage 3 ahead of review, live systems or publication.

## Completed and next

{brief}

## Evidence and preservation

Specification: `{report}`. Exact approval evidence: `{rel}/APPROVAL_RECORD.md`. Font sources, browser, contrast and calendar checks in the same folder. Previous governance saved in `originals/`; BASELINE.json covers 266 protected prior files. All hashes matched before governance writes. No earlier website/document/comparison asset changed.

The article was readable through the web tool. It is design guidance only. Manifest/context startup routing was read selectively; early combined tool output clipped historical sections, so current handover, decision/task rows and close-out were retrieved separately. Unrelated historical sections were not relied on. No remaining required source is inaccessible.

Full continuation prompt: `{prompt}`. Verification: `{verify}`.

Resume Clarity Engine from 00_Governance/NEXT_SESSION.md.
''')
(root/prompt).write_text(f'''# Full continuation prompt

ID: CE-R102-FOUNDATIONS. Date: 12 October 2026, Pacific/Auckland.

- Manifest version: 2.01 REVIEW; context 1.02.
- Task ID/status: CE-FOUNDATION-102 / REVIEW. CE-TYPE-101 option A selection APPROVED within D112 scope. CE-S102-FOUNDATIONS preparation complete.
- Objective: Review the concrete Stage 2 foundations with Brad and record acceptance for Stage 3 or precise corrections. This is the one next task.
- Sources: AGENTS.md; 00_Governance/NEXT_SESSION.md; manifest header/2.1/D112–D113/CE-FOUNDATION-102/7.1; context startup; {report}; {rel}/APPROVAL_RECORD.md; index.html and saved desktop/phone renders; browser/contrast/calendar/font-source checks. Stage 1 baseline: CE-S101-TYPE/REVIEW.md and prior prompt CE-R101-TYPE.
- Approvals: D112 explicitly selects A: Frama Regular headings, Neue Montreal Regular body/Medium emphasis. It releases local Stage 2 preparation only. Do not ask A/B/C again. D113 requires visible human control using the supplied article as guidance. Brad remains approval authority. Logo must stay unchanged while Brad trials fonts and supplies an updated file.
- Questions/blockers: Foundation acceptance for Stage 3 pending; no preparation blocker. Existing dark-header logo contrast issue deferred under the explicit logo hold. Current font paths depend on Downloads; Brad will copy files later. Full homepage above-fold fit and playback/reading pace unresolved until Stage 3.
- Constraints: Preserve previous sites, comparison artefacts, master/document rules and separate P2–P7/API/BOOST/portal gates. No agents, installation, settings, live connections, sending, Git mutation or publication. No new logo treatment. Keep natural concise NZ English, no em dashes/emojis. Reader-facing statuses/provenance stay in background; maintain truthful unavailable-feature statements.
- Output/location: Use {rel}/ for bounded corrections with version preservation. New accepted rules must name their approval scope; do not silently amend master standards. Existing source files and governance snapshots preserved.
- Checks: Seven widths, actual font families/macrons, keyboard focus/Enter, explicit no-send feedback, full review fields/states, static review unchanged by button examples, font-blocked fallback, reduced motion, 17 contrast checks, date/time zone/duration and desktop/phone visual inspection. All 266 protected hashes match. No participant, physical-device, assistive-technology, Safari/Firefox, office-app, formal accessibility or playback/state-machine validation.
- Next action: Brad reviews Stage 2. After explicit foundation acceptance, inspect Gorgias and storyboard/build one local booking prototype under the existing brief. Keep preparation concise and all review details still/readable. Require a real human choice before simulated approval. Show full recipient/date/time/time zone/duration/subject/message. Edit invalidates approval. Withhold stays unsent. Approved, Sending, Sent and Failed are distinct; Sent needs simulated confirmed success. Unknown/partial failures and repeat clicks must not duplicate invitations. Test these when the behaviour exists.
- Approval gate: Stage 2 foundation acceptance for Stage 3 first. Prototype acceptance gates Stage 4. Master-standard adoption, site replacement and publication remain separate. Four user-selected scenario categories already retained; no repeat question.
- Model recommendation: gpt-6.1-sol; reasoning level medium. Reason: review bounded visual foundations and human-control requirements before the booking prototype. Exact available host-supported recommendation only; no switch claimed.

Resume Clarity Engine from 00_Governance/NEXT_SESSION.md.
''')
idx=root/'00_Governance/NEXT_SESSION_MANIFEST.md'
with idx.open('a') as file:file.write(f'''\n\n## CE-S102-FOUNDATIONS / CE-R102-FOUNDATIONS | 12 October 2026 | Typography A approval and Stage 2 foundations

- Manifest: v2.01 Review; context 1.02. CE-TYPE-101 selection APPROVED; CE-FOUNDATION-102 REVIEW.
- Checkpoint: `{checkpoint}`.
- Full prompt: `{prompt}`.
- Specification: `{report}`.
- Snippet: Resume Clarity Engine from 00_Governance/NEXT_SESSION.md. A is selected; review Stage 2 foundations for Stage 3. Keep logo unchanged and preserve the supplied human-control requirements.
- {model.replace(chr(10),chr(10)+'- ')}
''')
# Read back all new/changed outputs and verify cross-file pointers.
required=[checkpoint,prompt,report,rel+'/APPROVAL_RECORD.md',rel+'/index.html',rel+'/foundations.css',rel+'/specimen.js',rel+'/BROWSER_CHECKS.json',rel+'/FONT_SOURCES.json',rel+'/CONTRAST_CHECKS.json',rel+'/CALENDAR_CHECKS.json',rel+'/workflow-1440.png',rel+'/workflow-390.png','00_Governance/NEXT_SESSION.md','00_Governance/NEXT_SESSION_MANIFEST.md','00_Governance/PROJECT_MANIFEST.md','04_Memory_and_Knowledge/PROJECT_CONTEXT.md']
for path in required: assert (root/path).is_file() and (root/path).stat().st_size>0,path
for path in ['00_Governance/NEXT_SESSION.md','00_Governance/NEXT_SESSION_MANIFEST.md','00_Governance/PROJECT_MANIFEST.md','04_Memory_and_Knowledge/PROJECT_CONTEXT.md']:
 t=(root/path).read_text();assert checkpoint in t and prompt in t,path
assert 'One next task: Brad reviews' in manifest.read_text()
assert '**Version:** 2.01 REVIEW' in manifest.read_text()
changes=[p for p,h in base.items() if hashlib.sha256((root/p).read_bytes()).hexdigest()!=h];assert not changes,changes
result={'session':'CE-S102-FOUNDATIONS','manifest_version':'2.01 REVIEW','context_version':'1.02','protected_paths':len(base),'protected_changes':changes,'required_paths':required,'pointer_matches':True,'outputs_read_back':True,'approval':'D112 option A only; D113 constraints; foundations Review','next_task':'Brad reviews Stage 2 foundations for Stage 3','model':'gpt-6.1-sol','reasoning':'medium','files':{p:{'bytes':(root/p).stat().st_size,'sha256':hashlib.sha256((root/p).read_bytes()).hexdigest()} for p in required}}
(out/'CLOSEOUT_VERIFICATION.json').write_text(json.dumps(result,indent=2)+'\n');assert json.loads((out/'CLOSEOUT_VERIFICATION.json').read_text())['pointer_matches']
print(json.dumps({'manifest':'2.01','context':'1.02','protected_paths':len(base),'protected_changes':changes,'required_paths_verified':len(required),'pointer_matches':True,'checkpoint':checkpoint,'prompt':prompt},indent=2))

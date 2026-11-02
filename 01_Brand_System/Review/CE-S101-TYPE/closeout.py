from pathlib import Path
import json,hashlib
root=Path.cwd();O=root/'01_Brand_System/Review/CE-S101-TYPE'
manifest=root/'00_Governance/PROJECT_MANIFEST.md';pointer=root/'00_Governance/NEXT_SESSION.md';context=root/'04_Memory_and_Knowledge/PROJECT_CONTEXT.md';index=root/'00_Governance/NEXT_SESSION_MANIFEST.md'
checkpoint='00_Governance/Sessions/Checkpoints/2026-10-12-101_TYPOGRAPHY_COMPARISONS.md'
prompt='00_Governance/Sessions/Prompts/2026-10-12-101_CE-R101-TYPE.md'
for p in [checkpoint,prompt]:
 if (root/p).exists():raise RuntimeError('Refusing to overwrite existing handover '+p)
summary='''**Completed, CE-S101-TYPE / D111:** Stage 1 local typography research and three fair rendered comparisons complete. A: Frama Regular + Neue Montreal Regular/Medium; B: Frama Regular + Frama Text Regular/Bold; C: Editorial New Regular + Neue Montreal Regular/Medium. Identical website content/layout includes the four requested static use-case samples; final TTF PDFs show the same document page. Exact files, versions, weights, macrons, numbers and proposed role sizes are recorded in `01_Brand_System/Review/CE-S101-TYPE/REVIEW.md`. Recommendation A; this is not Brad's choice.

**Current/next:** Brad chooses A/B/C or requests a precise typography correction. CE-TYPE-101 v1.0 Review; selection NOT CONFIRMED. One next task is typography review. Stage 2 foundation changes wait for the explicit choice; full booking animation waits for the staged foundation work; additional stories wait for prototype acceptance. The four requested scenario categories are retained: booking, complaint, debtors report/human selection/email drafts, meeting deliverables/owners/individual task emails. No repeat category-selection question is needed. Master-standard, prototype, current-site replacement and publication decisions remain separate. Prior Satoshi/Instrument decisions and v8.1/CE-S100 files preserved.

**Checks/limits:** 24 browser records across six website and two document widths per pairing; no recorded overflow, missing image, failed font load or page error. Actual browser custom-family checks and glyph samples; 104 OTF/TTF metadata/character-map audits; selected fonts include Māori macrons. Final three one-page A4 PDFs generated with supplied TTF files, text/macrons extracted, embedded fonts checked and final pages visually inspected. Eight measured text/fill pairs pass normal-text contrast; white-on-yellow fails and is unused. Tuesday/Thursday October dates and 30-minute slots agree, without shown booking overlap. Keyboard type links and inert sample buttons checked; reduced motion has no animation. Existing black mark on dark header is a Stage 2 contrast issue; long headline/above-fold composition needs Stage 3 work. No participant, Safari/Firefox, physical-device, office-app, formal accessibility, playback or reading-pace test. Stage 1 is still imagery, not a completed workflow animation.

**Files/preservation:** `01_Brand_System/Review/CE-S101-TYPE/` contains HTML/CSS/JS, website/phone/document comparison boards, three final PDFs, font/file manifests, checks, research/recommendation, source builders, reference image and governance originals. Font files are read from Brad's supplied Downloads path, not copied or installed. No further download needed for the shown treatments; optional Frama Text Medium/Semibold absent. 214 prior website/document files retain baseline hashes. No Git mutation, installation, settings, agents, real account, booking, sending or publication.

**Preview opening limitation:** Browser URL policy rejected automatic local HTML opening because `file:` is blocked. No workaround attempted. Three native comparison-image preview requests returned queued; actual tab visibility is unconfirmed. Saved images/PDFs can be reviewed directly.

**Approval gate:** Brad's typography/direction choice only. No master rule or production adoption inferred.

Recommended next-session model: gpt-6.1-sol.
Reasoning level: medium.
Reason: Review the rendered typography options and record the bounded choice before design foundations.
Recommendation from exact available current-host metadata; no model switch claimed.'''
m=manifest.read_text()
assert '**Version:** 1.99 REVIEW' in m
m=m.replace('**Version:** 1.99 REVIEW','**Version:** 2.00 REVIEW',1)
a=m.index('**Status:**');b=m.index('\n',a);m=m[:a]+'**Status:** REVIEW - Stage 1 typography comparisons complete under D111; Brad pairing/direction choice next. Prior site/brand decisions preserved; Stages 2–4 gated; API BLOCKED retained'+m[b:]
route='Current TYPE route: header/2.1/D111/CE-TYPE-101/7.1; `01_Brand_System/Review/CE-S101-TYPE/REVIEW.md`. Brad chooses among three rendered typography directions. No brand rules, full animation or publication before the staged decisions. Prior routes below retain their own evidence.\n\n'
m=m.replace('## Read for current task\n\n','## Read for current task\n\n'+route,1)
m=m.replace('### 2.1 Current task and approval briefing\n\n','### 2.1 Current task and approval briefing\n\n'+summary+'\n\n### Preserved HERO briefing\n\n',1)
decision='| D111 | Prepare Stage 1 typography comparisons before staged design foundations and animation | AUTHORISED local research/comparison/checking by Brad, 2026-10-12; choice NOT CONFIRMED | Current staged request and supplied Pangram pack reopen typography comparison. Three candidate pairings, actual-file checks, desktop/phone/UI/document specimens; recommend A. Stop for Brad’s choice. Prior Satoshi/Instrument and CE-S100/v8 decisions preserved, not silently revoked. Stage 2 explicit choice, Stage 3 prototype acceptance and publication separate. Four scenario categories supplied for later use. No installation, system settings, commercial licence expansion, connection, real action, agents or publication authority. |\n\n'
m=m.replace('## 4. Ordered build tasks',decision+'## 4. Ordered build tasks',1)
row='| CE-TYPE-101 | Stage 1 typography comparisons; `01_Brand_System/Review/CE-S101-TYPE/REVIEW.md` and rendered boards/PDFs | 01_Brand_System | D111 / current staged request | REVIEW | Brad chooses A/B/C or gives typography corrections; no Stage 2 rule adoption, full animation, master adoption or publication inferred |\n'
anchor='| CE-WEB-DIRECTION-097 |';pos=m.index(anchor);m=m[:pos]+row+m[pos:]
m=m.replace('### 7.1 Latest close-out | CE-S100-HERO / CE-R100-HERO','### 7.1 Latest close-out | CE-S101-TYPE / CE-R101-TYPE\n\nDate: 12 October 2026.\n\n'+summary+'\n\nCheckpoint: `'+checkpoint+'`; full prompt: `'+prompt+'`; verification: `01_Brand_System/Review/CE-S101-TYPE/CLOSEOUT_VERIFICATION.json`.\n\n### Preserved close-out | CE-S100-HERO / CE-R100-HERO',1)
manifest.write_text(m)
header='# Next session\n\nUpdated: 12 October 2026, Pacific/Auckland. CE-S101-TYPE / CE-R101-TYPE. Manifest v2.00; context v1.01.\n\n'
pointer.write_text(header+summary+'\n\nCheckpoint: `'+checkpoint+'`. Full prompt: `'+prompt+'`. Verification: `01_Brand_System/Review/CE-S101-TYPE/CLOSEOUT_VERIFICATION.json`.\n\nResume Clarity Engine from 00_Governance/NEXT_SESSION.md.\n')
c=context.read_text().replace('Version: 1.00. Updated: 12 October 2026.','Version: 1.01. Updated: 12 October 2026.',1)
c=c.replace('### Read for the current task\n\n','### Read for the current task\n\n'+route+'Current checkpoint: `'+checkpoint+'`. Full prompt: `'+prompt+'`. Research, exact file specification and checks: `01_Brand_System/Review/CE-S101-TYPE/REVIEW.md`. Font binaries remain in the supplied Downloads location. Review the boards/PDFs; local HTML automatic opening was blocked by browser URL policy. Prior website versions/document rules preserved.\n\n',1);context.write_text(c)
cp='''# Stage 1 typography comparisons checkpoint

ID: CE-S101-TYPE. Date: 12 October 2026, Pacific/Auckland. Manifest: 2.00 Review. Asset: CE-TYPE-101 v1.0 Review.

## Request and authority

Brad requested a four-stage homepage visual direction and reusable animated workflow process. Stage 1 explicitly requires actual supplied font inspection, current foundry research, three fair website/UI/document comparisons and a stop for his choice. Candidates: Frama/Neue Montreal, Frama/Frama Text, Editorial New/Neue Montreal. Purchased pack location supplied; Brad will copy fonts into the project. No system installation or settings authority. Current request supersedes the earlier immediate full-animation request through the staged gates.

The supplied four-panel image is visual reference only. Four later scenario categories are user-selected: booking a meeting; customer complaint; debtors report with human selection and email drafts; meeting follow-up with deliverables, owners and individual task emails. No repeat category selection needed. Detailed stories remain gated by accepted prototype.

## Outcome and handover

'''+summary+'\n\n## Evidence and exact continuation\n\nReport: `01_Brand_System/Review/CE-S101-TYPE/REVIEW.md`. Full prompt: `'+prompt+'`. Source route: AGENTS, NEXT_SESSION, manifest header/2.1/D111/CE-TYPE-101/7.1 and context startup. Original governance snapshots in the review folder.\n\nResume Clarity Engine from 00_Governance/NEXT_SESSION.md.\n'
(root/checkpoint).write_text(cp)
pr='''# Full continuation prompt

ID: CE-R101-TYPE. Date: 12 October 2026, Pacific/Auckland.

- Manifest version: 2.00 REVIEW; context 1.01.
- Task ID/status: CE-TYPE-101 / REVIEW; CE-S101-TYPE complete for Stage 1 preparation.
- Objective: Review the rendered typography comparisons with Brad and record his bounded pairing/direction choice or exact corrections. This is the one next task.
- Sources: AGENTS.md; 00_Governance/NEXT_SESSION.md; manifest header/2.1/D111/CE-TYPE-101/7.1; PROJECT_CONTEXT startup; 01_Brand_System/Review/CE-S101-TYPE/REVIEW.md; REQUIRED_FILES.json, FONT_AUDIT.json and checks. Latest previous separate homepage preview is CE-S100-HERO, not v8.1. Supplied reference image saved in the new review folder.
- Approvals: Stage 1 local research/comparisons/checks authorised in current staged request. Prior Satoshi/Instrument decisions preserved. New pairing NOT CONFIRMED. Brad remains approval authority. Stages 2–4, master standards and publication have separate decisions.
- Questions/blockers: Brad's A/B/C choice or typography correction pending. No preparation blocker. Font files remain at /Users/admin/Downloads/the-pangram-pangram-font/PPF Fonts - v7.8; do not move them. No additional download needed for shown pairings. Frama Text Medium/Semibold absent; optional only. Local binary versions differ from current catalogue. Auto-opening local HTML was rejected by browser URL policy; no workaround. Native preview requests queued, visibility unconfirmed.
- Constraints: Preserve existing versions/modified work and all separate project gates. No agents, installation, system settings, accounts, real bookings, sending, publication or Git mutation. No whole animation before the typography decision and foundation stage. No participant-validation claims. Natural concise NZ English; no em dashes/emojis. Brand reader-facing material Clarity Engine; statuses/provenance stay in background.
- Output/location: Use 01_Brand_System/Review/CE-S101-TYPE/ for review corrections; preserve versioned originals. Final comparison boards and three one-page PDFs are available there. Do not amend master brand or document rules before explicit choice.
- Checks: 24 browser records, selected actual custom-font checks, 104 OTF/TTF metadata/character audits, Māori macrons, contrast, dates/slots, keyboard and no-motion state. Final TTF PDFs embedded/extracted/visually inspected. 214 protected paths baseline-verified. Details and limits in REVIEW. Black source mark has poor contrast on dark header; Stage 2 needs reversal or light backing. Long headline/hero balance remains Stage 3 work. No formal accessibility, office-app, physical-device, participant or playback test.
- Next action: Present/review A/B/C. Recommend A: Frama Regular headings, Neue Montreal Regular body/Medium emphasis; trade-off two families. Do not infer acceptance from praise. After an explicit decision, record its exact scope/date and start only Stage 2 agreed foundations, preserving previous rules. Do not build Stage 3 early.
- Approval gate: Typography/direction choice first. Prototype acceptance, master-standard approval and publication remain separate.
- Model recommendation: gpt-6.1-sol; reasoning level medium. Reason: assess concrete typography options and record a bounded choice before design foundations. Exact current host-supported recommendation only, no switch claimed.

Resume Clarity Engine from 00_Governance/NEXT_SESSION.md.
'''
(root/prompt).write_text(pr)
with index.open('a') as f:f.write('\n\n## CE-S101-TYPE / CE-R101-TYPE | 12 October 2026 | Stage 1 typography comparisons\n\n- Manifest: v2.00 Review. Task: CE-TYPE-101 Review.\n- Checkpoint: `'+checkpoint+'`.\n- Full prompt: `'+prompt+'`.\n- Snippet: Resume Clarity Engine from 00_Governance/NEXT_SESSION.md. Review A/B/C typography; recommend A, await Brad’s choice before Stage 2. Four requested scenario categories retained.\n- Recommended next-session model: gpt-6.1-sol. Reasoning level: medium. Reason: review concrete type options and record the bounded choice.\n')
base=json.loads((O/'BASELINE.json').read_text());changed=[p for p,h in base.items() if not (root/p).is_file() or hashlib.sha256((root/p).read_bytes()).hexdigest()!=h]
assert not changed,changed
paths=[checkpoint,prompt,str(pointer.relative_to(root)),str(manifest.relative_to(root)),str(context.relative_to(root)),str(index.relative_to(root))]
for p in paths:assert (root/p).is_file() and (root/p).read_text()
for p in [checkpoint,prompt]:assert p in pointer.read_text() and p in index.read_text() and p in manifest.read_text() and p in context.read_text()
checks=json.loads((O/'BROWSER_CHECKS.json').read_text());assert len(checks['records'])==24 and not checks['errors']
for r in checks['records']:assert not r['overflow'] and not r['textOutside'] and not r['images'] and all(f['status']=='loaded' for f in r['fonts'])
pdfs=json.loads((O/'PDF_CHECKS.json').read_text());assert all(r['pages']==1 and not r['missing'] for r in pdfs)
outputs={str(p.relative_to(root)):hashlib.sha256(p.read_bytes()).hexdigest() for p in O.iterdir() if p.is_file() and p.name!='CLOSEOUT_VERIFICATION.json'}
verification={'session':'CE-S101-TYPE','manifestVersion':'2.00','contextVersion':'1.01','date':'2026-10-12','status':'REVIEW','nextTask':'Brad chooses typography A/B/C or requests precise correction','approval':'NOT CONFIRMED','protectedFiles':len(base),'protectedChanges':changed,'handoverPaths':paths,'pathsConsistent':True,'browserRecords':len(checks['records']),'pdfChecks':pdfs,'previewOpen':'Three native image preview requests queued; actual visibility unconfirmed. Browser file URL opening blocked; no workaround.','outputs':outputs}
(O/'CLOSEOUT_VERIFICATION.json').write_text(json.dumps(verification,indent=2))
print(json.dumps({k:v for k,v in verification.items() if k!='outputs'},indent=2))

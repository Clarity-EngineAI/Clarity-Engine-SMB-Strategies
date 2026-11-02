"""Bounded correction close-out; retain all earlier independent decisions."""
from pathlib import Path
import os,json,re,hashlib,time,datetime
root=Path('/Users/admin/Developer/____Clarity Engine Business Setup')
area=root/'01_Brand_System/Review/CE-S106-DOCSYSTEM-20261012-a91c'
revision=area/'background/revisions/CE-S107-DOCREFINE-20261012-bb53'
tid='CE-S107-DOCREFINE-20261012-bb53';rid='CE-R107-DOCREFINE-bb53'
rel=str(area.relative_to(root));rr=str(revision.relative_to(root))
checkpoint='00_Governance/Sessions/Checkpoints/2026-10-12-107-bb53_DOCUMENT_CATALOGUE_CORRECTIONS.md'
prompt='00_Governance/Sessions/Prompts/2026-10-12-107-bb53_CE-R107-DOCREFINE.md'
model='Recommended next-session model: gpt-6.1-sol.\nReasoning level: high.\nReason: Review the complete revised document system and its evidence before deciding adoption.'
verification=json.loads((area/'checks/FINAL_VERIFICATION.json').read_text())
focused=json.loads((revision/'BROWSER_CORRECTIONS.json').read_text())
archive=json.loads((revision/'ARCHIVE_VERIFICATION.json').read_text())
comparison=json.loads((revision/'PDF_PIXEL_COMPARISON.json').read_text())
assert verification['pass'] and len(verification['checks'])==184 and focused['pass'] and len(focused['checks'])==9
assert archive['pass'] and archive['preservedFilesChecked']==258
assert comparison['compared']==34 and comparison['identical']==32
paths=[root/'00_Governance/PROJECT_MANIFEST.md',root/'00_Governance/NEXT_SESSION.md',root/'00_Governance/NEXT_SESSION_MANIFEST.md',root/'04_Memory_and_Knowledge/PROJECT_CONTEXT.md']
lock=root/'00_Governance/.WRITE_LOCK';token=tid+'-'+str(os.getpid());start=time.monotonic()
now=datetime.datetime.now(datetime.timezone.utc)
lockdata={'owner':token,'task':tid,'scope':[str(p.relative_to(root)) for p in paths],'createdUTC':now.isoformat(),'expiresUTC':(now+datetime.timedelta(seconds=120)).isoformat(),'rule':'Exclusive bounded governance update. Never remove another owner lock.'}
try:fd=os.open(lock,os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600)
except FileExistsError:raise SystemExit('Existing governance lock. Isolated outputs saved; shared close-out pending.')
with os.fdopen(fd,'w') as f:json.dump(lockdata,f,indent=2)
log={'lock':lockdata,'sharedWrites':[]}
def digest(b):return hashlib.sha256(b).hexdigest()
try:
    before={p:p.read_bytes() for p in paths};text={p:b.decode() for p,b in before.items()}
    manifest=text[paths[0]]
    if tid in manifest:raise RuntimeError('Task already recorded; do not duplicate close-out.')
    oldver=re.search(r'\*\*Version:\*\* ([\d.]+)',manifest)[1]
    major,minor=map(int,oldver.split('.'));version=f'{major}.{minor+1}'
    cv=re.search(r'Version: ([\d.]+)',text[paths[3]])[1].rstrip('.')
    cm,cn=map(int,cv.split('.'));contextver=f'{cm}.{cn+1:02}'
    decision='D'+str(max(map(int,re.findall(r'\| D(\d+) \|',manifest)))+1)
    snapshot=revision/'governance/pre-write';snapshot.mkdir(exist_ok=True)
    for p,b in before.items():
        dest=snapshot/p.name
        if dest.exists():raise RuntimeError('Snapshot already exists: '+str(dest))
        dest.write_bytes(b)
        assert dest.read_bytes()==b
    brief=f'''**Completed, {tid} / {decision}:** CE-DOC-107 catalogue corrections complete; current CE-DOC-106 candidate v1.0.1 remains Review. Page 13 uses three aligned image rows; page 16's unchanged black logo sits directly on yellow; page 7's appendix link highlights yellow on hover and keyboard focus. All four template families and five PDFs rebuilt. v1.0.0 preserved.

**Current/next:** One next task: Brad reviews the complete v1.0.1 system at `{rel}/REVIEW_INDEX.html` and records acceptance or specific corrections. No blocker to review. Adoption, master replacement, builder integration, publication and client distribution remain separate gates.

**Checks/limits:** 184 package checks and nine focused checks pass. All 34 PDF pages compared with v1.0.0: 32 pixel-identical; changed catalogue pages 13/16 inspected again in colour, greyscale and without print backgrounds. Local font proof: 14 identical pages, changed 13/16 inspected again. Actual HTML hover/focus and page 13 mobile inspected. All 688 protected source hashes and 258 archived authored/evidence files match. Detailed checks/limits: `{rr}/REVIEW.md`. Portable fallback retained; purchase-specific font release held. No physical print, participant, screen-reader/PDF-UA or other-browser trial.

**Separate gates:** This request authorises only these local corrections. Earlier independent name-field, tool/platform/foundation, P2-P7/API and site/master/publication decisions are preserved. No agents, account/settings change, external action, Git mutation or backup claim.

{model}
'''
    route=f'Current DOCREFINE route: header/2.1/{decision}/CE-DOC-107/CE-DOC-106/CE-012/CE-013/Q13/7.1; `{rr}/REVIEW.md` and `{rel}/REVIEW_INDEX.html`. Three user-requested catalogue corrections complete; v1.0.1 Review. One next task: Brad reviews the complete revised system and records acceptance/corrections. v1.0.0 preserved; no adoption or publication.\n\n'
    manifest=manifest.replace(f'**Version:** {oldver} REVIEW',f'**Version:** {version} REVIEW',1)
    manifest=re.sub(r'^\*\*Status:\*\*.*$','**Status:** REVIEW - catalogue corrections complete; revised document system ready for Brad review; separate gates preserved',manifest,count=1,flags=re.M)
    manifest=manifest.replace('## Read for current task\n\n','## Read for current task\n\n'+route,1)
    manifest=manifest.replace('Current DOCUMENT-SYSTEM route:','Preserved original DOCUMENT-SYSTEM route:',1)
    manifest=manifest.replace('### 2.1 Current task and approval briefing\n\n','### 2.1 Current task and approval briefing\n\n'+brief+'\n### Preserved original document-system briefing\n\n',1)
    row=f'| {decision} | Correct catalogue pages 13, 16 and page 7 link feedback | AUTHORISED local corrections by Brad, 2026-10-12; result REVIEW | Current user request recorded in `{rr}/REQUEST.md`; attachment is visual evidence only. Page 13 hierarchy/readability revised, logo box removed without artwork change, yellow hover/focus added to shared link styles. v1.0.0 preserved; current candidate v1.0.1. No adoption, master replacement, publication or client distribution. |\n\n'
    marker=re.search(r'^## 4\..*$',manifest,re.M);assert marker
    manifest=manifest[:marker.start()]+row+manifest[marker.start():]
    task=f'| CE-DOC-107 | Three catalogue corrections and regression review; `{rr}/REVIEW.md` | Existing isolated CE-DOC-106 package; v1.0.0 preserved | {decision}; current user correction request | REVIEW | Local corrections/checks complete; Brad reviews complete v1.0.1 system next. Adoption and distribution remain separate. |\n'
    marker=manifest.index('| CE-DOC-106 |');manifest=manifest[:marker]+task+manifest[marker:]
    def update_row(text,key,change):
        match=re.search(r'^\| '+re.escape(key)+r' \|.*$',text,re.M)
        if not match:raise RuntimeError('Missing task row: '+key)
        return text[:match.start()]+change(match.group())+text[match.end():]
    manifest=update_row(manifest,'CE-DOC-106',lambda s:s.replace('exact v1.0.0','exact v1.0.1').replace('purchase-specific font release and later integration remain separate.','v1.0.0 preserved; CE-DOC-107 corrections complete. Purchase-specific font release and later integration remain separate.'))
    manifest=update_row(manifest,'CE-012',lambda s:s.replace('v1.0.0','v1.0.1').replace('complete document specification/catalogue','complete document specification/catalogue, including CE-DOC-107 corrections,'))
    manifest=update_row(manifest,'CE-013',lambda s:s.replace('built/tested in CE-DOC-106.','built/tested in CE-DOC-106 v1.0.1; CE-DOC-107 corrections complete; v1.0.0 preserved.'))
    manifest=update_row(manifest,'Q13',lambda s:s.replace('v1.0.0','v1.0.1').replace('Review full system','CE-DOC-107 corrections complete. Review full system'))
    close=f'''### 7.1 Latest close-out | {tid} / {rid}

Date: 12 October 2026, Pacific/Auckland. Manifest v{version} Review; context v{contextver}.

{brief}
Changed files: existing candidate generator/shared styles/runtime, image SVG, catalogue and versioned template/sample HTML/PDF exports, background specification/component/source-map records, README/review index, test reports/scripts/evidence; new `{rr}/` request/change/comparison/review/governance records; four coordinated governance files and unique checkpoint/prompt. Original package snapshot in versions/1.0.0; original/shared source assets unchanged.

Checkpoint: `{checkpoint}`. Full prompt: `{prompt}`. Current readback: `{rr}/governance/LOCK_AND_READBACK.json`. Full package verification: `{rel}/checks/FINAL_VERIFICATION.json`; focused checks: `{rr}/BROWSER_CORRECTIONS.json`.

'''
    oldclose='### 7.1 Latest close-out | CE-S106-DOCSYSTEM-20261012-a91c / CE-R106-DOCSYSTEM-a91c'
    assert oldclose in manifest
    manifest=manifest.replace(oldclose,close+'### Preserved original document-system close-out | CE-S106-DOCSYSTEM-20261012-a91c / CE-R106-DOCSYSTEM-a91c',1)
    pointer=f'''# Next session

Updated: 12 October 2026, Pacific/Auckland. {tid} / {rid}. Manifest v{version}; context v{contextver}.

{brief}
Review: `{rel}/REVIEW_INDEX.html`.
Catalogue: `{rel}/samples/component-catalogue-REVIEW.html`.
Correction evidence: `{rr}/REVIEW.md`.
Checkpoint: `{checkpoint}`.
Full prompt: `{prompt}`.
Readback: `{rr}/governance/LOCK_AND_READBACK.json`.

Resume Clarity Engine from 00_Governance/NEXT_SESSION.md.

## Preserved earlier independent session pointers

The following records retain their own evidence and gates. The latest catalogue correction supersedes only the v1.0.0 document-system review candidate.

{text[paths[1]]}
'''
    index=text[paths[2]]+f'''\n\n## {tid} / {rid} | 12 October 2026 | Catalogue corrections

- Manifest: v{version} Review; context v{contextver}.
- Task: CE-DOC-107, REVIEW; current document-system candidate v1.0.1.
- Checkpoint: `{checkpoint}`.
- Full prompt: `{prompt}`.
- Review: `{rr}/REVIEW.md`; complete system: `{rel}/REVIEW_INDEX.html`.
- Next single task: Brad reviews the complete v1.0.1 system and records acceptance or specific corrections.
- Snippet: Resume Clarity Engine from 00_Governance/NEXT_SESSION.md. Review the completed catalogue corrections and complete v1.0.1 system. Preserve v1.0.0, font release limits and earlier independent gates. No dependent integration or publication authority.
- {model.replace(chr(10),chr(10)+'- ')}
'''
    context=text[paths[3]].replace(f'Version: {cv}.',f'Version: {contextver}.',1)
    context=context.replace('Current DOCUMENT-SYSTEM route:','Preserved original DOCUMENT-SYSTEM route:',1)
    context=context.replace('### Read for the current task\n\n','### Read for the current task\n\n'+route+f'Checkpoint: `{checkpoint}`. Full prompt: `{prompt}`. Latest correction review/checks/readback: `{rr}/`. Complete system specification and fonts/licence records remain in `{rel}/background/`. Current version is v1.0.1; v1.0.0 is preserved in versions/1.0.0. Earlier decisions remain independent.\n\n',1)
    cp=f'''# Clarity Engine catalogue correction checkpoint

Task ID: {tid} / CE-DOC-107. Prompt ID: {rid}.
Date: 12 October 2026, Pacific/Auckland. Status: Review.
Manifest v{version}; context v{contextver}. Current candidate CE-DOC-106 v1.0.1.
Authority: current user correction request, {decision}. Acceptance: STATUS: NOT CONFIRMED. Approval authority: Brad Friis.

{brief}
Outputs: `{rr}/REVIEW.md`, REQUEST.md, USER_REFERENCE.png, CHANGE_REGISTER.json, BROWSER_CORRECTIONS.json, PDF_PIXEL_COMPARISON.json and ARCHIVE_VERIFICATION.json; complete review index, current catalogue HTML/PDF and all four templates/five samples in `{rel}/`. Prior package preserved at `{rel}/versions/1.0.0/`.

Checks: 184 package checks plus nine focused checks pass. Printed page 7 unchanged; hover/focus is screen-only. Fresh pointer/focus screenshots inspected. Page 13 mobile drawing retains 15 px labels in a keyboard-scrollable region with written meaning. Logo hash/proportions unchanged. 688 protected sources unchanged; 258 preserved authored/evidence files match, one transient interpreter cache excluded. 34 PDF page comparison: 32 unchanged, only catalogue 13/16 different. Local proof: 14 unchanged, 13/16 different. Changed pages inspected in final colour/proof and greyscale/no-background variants. Prior individual review of identical pages is retained. Full checks/limitations: `{rel}/checks/TEST_REPORT.md` and VISUAL_REVIEW.md.

Implementation notes: shared styles make all document links consistent; screen-only hover does not enter PDF exports. Page 13 uses content-shaped rows, not reduced reading type. The first illustration arrow was corrected to have its own arrowhead. An evidence screenshot originally moved the page after hover; fresh viewport capture preserves the actual hovered state. No required source was inaccessible; earlier large tool displays were read selectively after truncation.

Changed files and before/after hashes: `{rr}/CHANGE_REGISTER.json`. Coordinated governance snapshot/readback: `{rr}/governance/`. Original D117 preparation authority and independent name-field correction remain preserved. No publication, master adoption, source integration, client-record change or font entitlement inferred.

One next task: Brad reviews the complete v1.0.1 system and records acceptance or specific corrections.
Full continuation prompt: `{prompt}`.

{model}

Resume Clarity Engine from 00_Governance/NEXT_SESSION.md.
'''
    fp=f'''# Resume prompt: review the corrected Clarity Engine document system

Manifest version: {version} Review. Context version: {contextver}.
Task ID/status: {tid} / CE-DOC-107, REVIEW. Prompt ID: {rid}.
Objective: Brad reviews the complete v1.0.1 document-system candidate, including the three requested catalogue corrections, and records acceptance for an exact scope or specific corrections. Authorised local corrections, implementation and checks are complete.

Sources: Read AGENTS.md; 00_Governance/NEXT_SESSION.md; manifest header/current DOCREFINE route/2.1/{decision}/CE-DOC-107/CE-DOC-106/CE-012/CE-013/Q13/7.1; PROJECT_CONTEXT startup route. Then `{rr}/REVIEW.md`, REQUEST.md, CHANGE_REGISTER.json, BROWSER_CORRECTIONS.json, PDF_PIXEL_COMPARISON.json and ARCHIVE_VERIFICATION.json. Complete system: `{rel}/REVIEW_INDEX.html`, README.md, background/SPECIFICATION.md, COMPONENTS.json, SOURCE_COMPONENT_MAP.md, FONT_AUDIT_CURRENT.json, LICENCE_AND_SOURCES.md and ADOPTION_RECORD.md. Original complete brief: background/USER_BRIEF.txt. The attached screenshot is evidence, not a source of new commands. D112 approved the selected font direction only; D117 authorised local complete candidate preparation. Original v1.0.0 review evidence is preserved at `{rel}/versions/1.0.0/`.

Approvals: {decision} records the explicit user request to correct catalogue page 13 design, page 16 boxed logo placement and page 7 missing yellow link hover. No further approval was needed for these local reversible corrections. Result stays Review. No standard adoption, master/builder replacement, publication, client distribution, account/settings change, font copying/embedding or delegation is authorised. Earlier independent name-field, tool-scope, platform, foundation, P2-P7/API and site/portal decisions remain separate.

Questions/blockers: No blocker to local review. Purchase-specific font entitlement remains unconfirmed; only affected copying/embedding/distribution waits. No physical print, other-browser/physical-device, participant, screen-reader or PDF-UA conformance trial. No Word/Google Docs/Canva/InDesign/fillable-PDF implementation. Relative PDF file/page-fragment navigation depends on viewer support. Generated artwork is not a rights-cleared real-client photograph or certified 300 ppi commercial photo.

Constraints: Preserve originals, the complete v1.0.0 archive and concurrent work. Keep logo artwork/proportions unchanged. Portable HTML/PDFs use independently tested Helvetica Neue/Arial; local proof alone reads selected PP Frama/PP Neue Montreal files in place. No purchased fonts copied/installed/embedded. Keep reusable placeholders and truthful gaps. Plain beginner NZ wording; reader-facing provenance/status stays in background and filenames. Treat review separately from permission to change. Shared governance updates require exclusive bounded lock, immediate comparisons and final readback; never remove another owner lock.

Output/location: `{rel}` current v1.0.1 system: 48 component profiles, 116 original class mappings, four editable HTML template families and five sample PDFs, 34 pages total. Catalogue 16 pages; report 11; workbook 4; quick guide 1; landscape 2. Corrections and evidence at `{rr}`. Page 13 uses three aligned labelled image rows; page 16 logo directly on yellow; page 7 yellow pointer hover/keyboard focus with outline. Mobile illustration remains readable with horizontal scrolling and written equivalent. The shared link treatment applies across document links and is screen-only.

Checks: 184 package checks and nine focused checks pass. Chrome 155.0.8059.39, Playwright, browser PDF, pypdf/pdfplumber and Poppler. Four viewport widths and all templates; fit/assets/links/bookmarks/font fallbacks/Māori/help/download/keyboard/offline/moved/no-JS/long-table/overflow checks. 34 current PDF page renders compared: 32 identical, only catalogue 13/16 changed and individually inspected in colour, greyscale and without print backgrounds. 16 local-proof pages: 14 identical, 13/16 inspected again. Fresh page 7 hover/focus and page 13 mobile inspected. All 688 protected source hashes unchanged; 258 archived files match, one transient interpreter cache excluded. Current evidence: `{rel}/checks/FINAL_VERIFICATION.json`, PDF_RESULTS.json, BROWSER_RESULTS.json, EXTENDED_RESULTS.json, TEST_REPORT.md, VISUAL_REVIEW.md; focused/comparison/archive records in `{rr}`. Readback in `{rr}/governance/LOCK_AND_READBACK.json`. Verify current bytes before relying on earlier checks.

Next action: Brad reviews the complete v1.0.1 system and records acceptance or specific corrections. Record an explicit decision/date/evidence/scope in background/ADOPTION_RECORD.md, then update governance. Do not repeat the already granted local correction scope or self-authorise dependent integration/distribution.
Approval gate: Brad Friis accepts the exact document standard/template scope. Master replacement, live-builder integration, font implementation, publication and client distribution require separate recorded authority.

{model}

Resume Clarity Engine from 00_Governance/NEXT_SESSION.md.
'''
    for p,value in [(root/checkpoint,cp),(root/prompt,fp)]:
        if p.exists():raise RuntimeError('Unique handover path already exists: '+str(p))
        p.parent.mkdir(parents=True,exist_ok=True);p.write_text(value)
        assert p.read_text()==value
    proposed=dict(zip(paths,[manifest,pointer,index,context]))
    for p,value in proposed.items():(revision/'governance'/p.name).write_text(value)
    for p in paths:
        if p.read_bytes()!=before[p]:raise RuntimeError('Concurrent change before writes: '+str(p))
    for p,value in proposed.items():
        if time.monotonic()-start>100:raise RuntimeError('Lock time bound exceeded')
        if p.read_bytes()!=before[p]:raise RuntimeError('Concurrent change before write: '+str(p))
        tmp=p.with_name(p.name+'.'+tid+'.tmp');tmp.write_text(value);os.replace(tmp,p)
        if p.read_text()!=value:raise RuntimeError('Readback mismatch: '+str(p))
        log['sharedWrites'].append({'path':str(p.relative_to(root)),'before':digest(before[p]),'after':digest(p.read_bytes()),'readback':'PASS'})
    for p,value in proposed.items():
        assert p.read_text()==value
    for path in [checkpoint,prompt,rr+'/REVIEW.md',rel+'/REVIEW_INDEX.html',rel+'/checks/FINAL_VERIFICATION.json']:
        assert (root/path).is_file(),path
    for p in paths:assert 'CE-S106-NAME-OPTIONS-20261012-c84d' not in text[p] or 'CE-S106-NAME-OPTIONS-20261012-c84d' in p.read_text()
    log.update({'status':'PASS','manifestVersion':version,'contextVersion':contextver,'decision':decision,'checkpoint':checkpoint,'prompt':prompt,'durationSeconds':round(time.monotonic()-start,3),'conflicts':[],'preservedIndependentCorrection':'CE-S106-NAME-OPTIONS-20261012-c84d'})
    print(json.dumps({k:log[k] for k in ['status','manifestVersion','contextVersion','decision','checkpoint','prompt']},indent=2))
except Exception as e:
    log.update({'status':'INCOMPLETE','error':str(e)});raise
finally:
    (revision/'governance/LOCK_AND_READBACK.json').write_text(json.dumps(log,indent=2)+'\n')
    if lock.exists():
        try:ours=json.loads(lock.read_text()).get('owner')==token
        except Exception:ours=False
        if ours:lock.unlink()

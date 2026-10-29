"""Bounded cooperative governance update. Never replace source/design masters."""
from pathlib import Path
import os,json,re,hashlib,time,datetime
root=Path('/Users/admin/Developer/____Clarity Engine Business Setup')
area=root/'01_Brand_System/Review/CE-S106-DOCSYSTEM-20261012-a91c'
tid='CE-S106-DOCSYSTEM-20261012-a91c';rid='CE-R106-DOCSYSTEM-a91c';rel=str(area.relative_to(root))
checkpoint='00_Governance/Sessions/Checkpoints/2026-10-12-106-a91c_DOCUMENT_SYSTEM_REVIEW.md'
prompt='00_Governance/Sessions/Prompts/2026-10-12-106-a91c_CE-R106-DOCSYSTEM.md'
model='Recommended next-session model: gpt-6.1-sol.\nReasoning level: high.\nReason: Review the complete reusable standard, rendered evidence and font limits before deciding adoption.'
v=json.loads((area/'checks/FINAL_VERIFICATION.json').read_text())
if not v['pass']:raise SystemExit('Final package verification has not passed. No shared write.')
paths=[root/'00_Governance/PROJECT_MANIFEST.md',root/'00_Governance/NEXT_SESSION.md',root/'00_Governance/NEXT_SESSION_MANIFEST.md',root/'04_Memory_and_Knowledge/PROJECT_CONTEXT.md']
lock=root/'00_Governance/.WRITE_LOCK';token=tid+'-'+str(os.getpid());start=time.monotonic()
now=datetime.datetime.now(datetime.timezone.utc)
lockdata={'owner':token,'task':tid,'scope':[str(p.relative_to(root)) for p in paths],'createdUTC':now.isoformat(),'expiresUTC':(now+datetime.timedelta(seconds=120)).isoformat(),'rule':'Exclusive bounded governance update only. Never remove another owner lock.'}
try:fd=os.open(lock,os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600)
except FileExistsError:raise SystemExit('Shared governance lock exists. Preserve isolated package; shared close-out remains pending.')
with os.fdopen(fd,'w') as f:json.dump(lockdata,f,indent=2)
log={'lock':lockdata,'sharedWrites':[]}
def digest(b):return hashlib.sha256(b).hexdigest()
try:
    before={p:p.read_bytes() for p in paths};text={p:b.decode() for p,b in before.items()}
    snapshot=area/'governance/pre-write';snapshot.mkdir(exist_ok=True)
    for p,b in before.items():(snapshot/p.name).write_bytes(b)
    manifest=text[paths[0]]
    if tid in manifest:raise RuntimeError('Task already recorded. Do not duplicate close-out.')
    oldver=re.search(r'\*\*Version:\*\* ([\d.]+)',manifest)[1]
    major,minor=map(int,oldver.split('.'));version=f'{major}.{minor+1}'
    cv=re.search(r'Version: ([\d.]+)',text[paths[3]])[1].rstrip('.')
    cm,cn=map(int,cv.split('.'));contextver=f'{cm}.{cn+1:02}'
    decision='D'+str(max(map(int,re.findall(r'\| D(\d+) \|',manifest)))+1)
    summary=f'''**Completed, {tid} / {decision}:** CE-DOC-106 v1.0.0 document system complete for Review. One specification/shared implementation, 48 component profiles, 116 original source-class mappings, four editable template families, 11-page report, four-page workbook, one-page quick guide, two-page landscape guide and 16-page catalogue. The actual black logo is unchanged on light placement; website charcoal/paper/yellow/lilac direction is adapted to reading and print. No lime. Original/source masters are preserved.

**Current/next:** One next task: Brad reviews the complete document system at `{rel}/REVIEW_INDEX.html` and records acceptance or specific corrections. All candidate assets remain Review. Acceptance, master replacement, builder integration, publication and client distribution are separate gates.

**Checks:** {len(v['checks'])} package verification checks pass. All 34 final PDF pages individually rendered/visually inspected; all 16 local font-proof pages individually inspected. Chrome 155.0.8059.39, HTML/browser PDF, pypdf and Poppler. Four viewport widths, template fit, real print/download/help behaviour, keyboard focus, no JavaScript, Arial-forced fallback, purchased-font absence and moved/offline assets checked. Five-page/60-row flow repeats headers. PDF geometry/text/macrons, footer sequence, bookmark destinations and links checked. Greyscale/no-background overview of all pages and selected detailed checks completed. All 688 protected source fingerprints match.

**Limits/held work:** PP Frama Regular 400 v1.000; PP Neue Montreal Regular 400, Medium 500 and genuine Italic 400 v2.700 verified in local proof only. Purchase-specific entitlement remains NOT CONFIRMED; only affected copying/embedding/distribution waits. Portable HTML/PDFs actually use tested Helvetica Neue/Arial fallback. No Word/Google Docs/fillable PDF, physical print, participant or screen-reader/full accessibility/PDF-UA trial. PDF file links/page fragments depend on viewer support. No account, framework, setting, automation, agent, external action, Git mutation or backup claim.

**Preserved gates/concurrency:** Independent discovery name-field correction and earlier tool-scope, platform, foundation, P2-P7/API, portal/site/master/publication decisions remain separate. This brief explicitly authorises local CE-012/CE-013 candidate preparation previously deferred, without adopting either standard. Four shared governance files are updated under a bounded lock with immediate compare and final readback; no shared design/builder/form source is replaced.

{model}
'''
    brief=f'''**Completed, {tid} / {decision}:** CE-DOC-106 v1.0.0 complete for Review: shared specification/implementation, 48 component profiles, 116 source mappings, four editable HTML template families and five PDFs (34 pages). Actual black logo unchanged on light placement; website charcoal/paper/yellow/lilac adapted to reading. Originals preserved.

**Current/next:** Brad reviews `{rel}/REVIEW_INDEX.html` and records acceptance or specific corrections. All assets Review; no master adoption, builder replacement, publication or client distribution.

**Checks/limits:** {len(v['checks'])} checks pass; all 34 PDF pages and 16 local font-proof pages individually inspected. Chrome 155, four screen widths, templates, links/bookmarks, keyboard/help/download, offline/moved/fallback, long-table and greyscale/no-background checks completed. All 688 protected hashes match. Selected PP Frama/PP Neue Montreal verified locally; portable PDFs use Helvetica Neue fallback. Purchase-specific font release waits. No Office/fillable PDF, physical-print, participant, screen-reader or PDF-UA certification. Detailed evidence/limits in `{rel}/checks/TEST_REPORT.md` and background/.

**Separate gates:** {decision} grants local CE-012/CE-013 preparation previously deferred, without adoption. Independent discovery name-field correction, tool/platform/foundation and other earlier decisions remain separate. No source integration, account/setting change, agents, Git mutation or backup claim.

{model}
'''

    route=f'Current DOCUMENT-SYSTEM route: header/2.1/{decision}/CE-DOC-106/CE-012/CE-013/Q13/7.1; `{rel}/REVIEW_INDEX.html`. Complete local design/templates/exports/testing for Review. One next task: Brad reviews the complete system and records acceptance or specific corrections. No master adoption or publication. Earlier independent routes remain preserved.\n\n'
    manifest=manifest.replace(f'**Version:** {oldver} REVIEW',f'**Version:** {version} REVIEW',1)
    manifest=re.sub(r'^\*\*Status:\*\*.*$','**Status:** REVIEW - complete document system/templates ready for Brad review; font release held; earlier independent gates preserved',manifest,count=1,flags=re.M)
    manifest=manifest.replace('## Read for current task\n\n','## Read for current task\n\n'+route,1)
    manifest=manifest.replace('### 2.1 Current task and approval briefing\n\n','### 2.1 Current task and approval briefing\n\n'+brief+'\n### Preserved tool-scope briefing\n\n',1)
    row=f'| {decision} | Build complete Clarity Engine document design system and reusable templates locally | AUTHORISED local design/implementation/testing by Brad, 2026-10-12; candidate REVIEW | Current complete brief at `{rel}/background/USER_BRIEF.txt` explicitly includes previously deferred design/template work. Single coordinating agent; no delegation. Actual logo unchanged, D112 pairing retained, purchase-specific font release held. No adoption, master replacement, client distribution or publication. CE-DOC-106 v1.0.0 ready for Brad review. |\n\n'
    marker=re.search(r'^## 4\..*$',manifest,re.M)
    if not marker:raise RuntimeError('Decision-table boundary missing')
    manifest=manifest[:marker.start()]+row+manifest[marker.start():]
    task=f'| CE-DOC-106 | Complete document specification, 48-component catalogue, four editable HTML template families and five PDFs; `{rel}/REVIEW_INDEX.html` | 01_Brand_System/Review; no shared-master replacement | {decision}; explicit local candidate scope, D112 typography/logo hold | REVIEW | Brad reviews exact v1.0.0 system and records acceptance/corrections; purchase-specific font release and later integration remain separate. |\n'
    marker=manifest.index('| CE-TOOL-105 |');manifest=manifest[:marker]+task+manifest[marker:]
    manifest=re.sub(r'^\| CE-012 \|.*$',f'| CE-012 | Clarity Engine brand and client-branding rules | 01_Brand_System | CE-001; {decision} local candidate authority | REVIEW | CE-DOC-106 v1.0.0 complete document specification/catalogue for Brad review. D112 pairing and unchanged logo retained; original CE-012 v0.2 preserved. No master adoption or wider brand approval; purchase-specific font release held. |',manifest,count=1,flags=re.M)
    manifest=re.sub(r'^\| CE-013 \|.*$',f'| CE-013 | Essential master document layouts/templates | 09_Document_Templates; isolated candidate in 01_Brand_System/Review | {decision} explicitly authorises local preparation before adoption | REVIEW | Four editable HTML template families and representative PDFs built/tested in CE-DOC-106. Master location/originals unchanged; Brad reviews candidate; integration/adoption/distribution require separate authority. |',manifest,count=1,flags=re.M)
    manifest=re.sub(r'^\| Q13 \|.*$',f'| Q13 | Document system acceptance and font-release evidence | Brad | CE-DOC-106 v1.0.0 complete for Review under {decision}. Review full system and record acceptance/corrections. D112 selected PP Frama/PP Neue Montreal, superseding older Inter Tight proposals for this candidate. Purchase-specific embedding/redistribution rights remain unconfirmed; portable fallback tested. No physical print/participant/screen-reader/PDF-UA certification or master adoption. |',manifest,count=1,flags=re.M)
    close=f'''### 7.1 Latest close-out | {tid} / {rid}

Date: 12 October 2026, Pacific/Auckland. Manifest v{version} Review; context v{contextver}.

{brief}
Review: `{rel}/REVIEW_INDEX.html`. Specification, components, source mapping, font audit/licence and adoption record: `{rel}/background/`. Checks/readback: `{rel}/checks/FINAL_VERIFICATION.json`, `{rel}/checks/TEST_REPORT.md`, `{rel}/governance/LOCK_AND_READBACK.json`.
Checkpoint: `{checkpoint}`. Full prompt: `{prompt}`.
Changed files: unique isolated package (shared styles/runtime, generator, four templates, five HTML/PDF samples, assets/proof, background and checks); unique checkpoint/prompt; four coordinated governance records. No source/master/builder replacement. Earlier independent name-field correction retained.

'''
    manifest=manifest.replace('### 7.1 Latest close-out | CE-S105-TOOL-SCOPE / CE-R105-TOOL-SCOPE',close+'### Preserved tool-scope close-out | CE-S105-TOOL-SCOPE / CE-R105-TOOL-SCOPE',1)
    pointer=f'''# Next session

Updated: 12 October 2026, Pacific/Auckland. {tid} / {rid}. Manifest v{version}; context v{contextver}.

{brief}
Review: `{rel}/REVIEW_INDEX.html`.
Visual catalogue: `{rel}/samples/component-catalogue-REVIEW.html`.
Templates/editing guide: `{rel}/README.md`.
Checkpoint: `{checkpoint}`.
Full prompt: `{prompt}`.
Final verification: `{rel}/checks/FINAL_VERIFICATION.json`.

Resume Clarity Engine from 00_Governance/NEXT_SESSION.md.

## Preserved earlier independent session pointers

The following records retain their separate gates. They do not replace this document-system review task.

{text[paths[1]]}
'''
    index=text[paths[2]]+f'''\n\n## {tid} / {rid} | 12 October 2026 | Complete document system review

- Manifest: v{version} Review; context v{contextver}.
- Task: CE-DOC-106, REVIEW; local candidate preparation complete under {decision}.
- Checkpoint: `{checkpoint}`.
- Full prompt: `{prompt}`.
- Review: `{rel}/REVIEW_INDEX.html`.
- Next single task: Brad reviews the complete document system and records acceptance or specific corrections.
- Snippet: Resume Clarity Engine from 00_Governance/NEXT_SESSION.md. Review CE-DOC-106 v1.0.0; preserve selected-font release limits and earlier independent decisions. Do not self-authorise integration, distribution or publication.
- {model.replace(chr(10),chr(10)+'- ')}
'''
    context=text[paths[3]].replace(f'Version: {cv}.',f'Version: {contextver}.',1)
    context=context.replace('### Read for the current task\n\n','### Read for the current task\n\n'+route+f'Checkpoint: `{checkpoint}`. Full prompt: `{prompt}`. Complete specification, source map and typography evidence are in `{rel}/background/`; final checks in checks/. All 688 protected source hashes match. No adoption or font-distribution entitlement is inferred.\n\n',1)
    cp=f'''# Clarity Engine document system checkpoint

Task: {tid} / CE-DOC-106. Prompt: {rid}. Date: 12 October 2026, Pacific/Auckland. Status: Review. Manifest v{version}; context v{contextver}. Local preparation authority: current user brief, {decision}; approval authority: Brad Friis. Acceptance: STATUS: NOT CONFIRMED.

{summary}
Outputs and files: `{rel}/REVIEW_INDEX.html`; complete versioned specification and component/source map in background/; four reusable HTMLs in templates/; five representative HTMLs in samples/ and PDFs in pdf/; common styles/runtime in shared/. README.md explains editing/rebuild and exact unsupported formats.

Evidence: checks/FINAL_VERIFICATION.json ({len(v['checks'])} passing checks), checks/PDF_RESULTS.json, BROWSER_RESULTS.json, EXTENDED_RESULTS.json, TEST_REPORT.md, VISUAL_REVIEW.md, print-review/, PACKAGE_HASHES.json. Starting fingerprints: background/STARTING_FINGERPRINTS.json. Bounded write/readback: governance/LOCK_AND_READBACK.json. Preserved pre-write governance copies: governance/pre-write/.

Corrections: overfull text shortened without reducing reading type; screen-only media queries corrected; SVG marker IDs made unique; connector label and screenshot crop fixed; standalone SVG styling repaired; repeated table heading confirmed; palette chips separated from dark labels so no-background printing remains readable. Rebuilt affected pages were rechecked. Final output hashes are recorded; no source conflict detected.

Sources: user brief; AGENTS.md/current governance routes; original portrait/landscape/document/style-guide HTMLs; CE-012 guide/preview; D112 foundation records; website v8 visual direction; CE-S104 review/style evidence; existing Discovery_Pack_Tool HTML/PDF route; supplied font binaries and current official foundry references. Eight source views rendered. No inaccessible required source remains. Some large tool displays were truncated; relevant content was subsequently read selectively.

Full prompt: `{prompt}`. One next task remains Brad's complete-system review. No pending design implementation is concealed behind the font hold.

{model}

Resume Clarity Engine from 00_Governance/NEXT_SESSION.md.
'''
    fp=f'''# Resume prompt: review the complete Clarity Engine document system

Manifest version: {version} Review. Context version: {contextver}.
Task ID/status: {tid} / CE-DOC-106, REVIEW. Prompt ID: {rid}.
Objective: Brad reviews the completed v1.0.0 document system and records acceptance for an exact scope or specific corrections. Local design, implementation, exports and testing are complete.

Sources: Read AGENTS.md; 00_Governance/NEXT_SESSION.md; manifest header/current DOCUMENT-SYSTEM route/2.1/{decision}/CE-DOC-106/CE-012/CE-013/Q13/7.1; PROJECT_CONTEXT startup route. Then `{rel}/REVIEW_INDEX.html`, README.md, background/SPECIFICATION.md, COMPONENTS.json, SOURCE_COMPONENT_MAP.md, FONT_AUDIT_CURRENT.json, LICENCE_AND_SOURCES.md and ADOPTION_RECORD.md. The exact original request is background/USER_BRIEF.txt. Prior authority: CE-S102-FOUNDATIONS/APPROVAL_RECORD.md D112 selected A and holds logo unchanged. Old CE-012/transfer sources are proposal evidence, not newer approval. The source map records held features and new requested components.

Approvals: {decision} records the explicit request for complete local Review candidates, including work previously deferred pending design approval. It grants no adoption, approved-master replacement, publication, client distribution, external action, installations, settings or font entitlement. D112 selected fonts; it does not approve this standard. All outputs remain Review. No agents were used or newly authorised. Earlier foundation/tool-scope/platform/BOOST/name-field/P2-P7/API/site/portal gates remain independent.

Questions/blockers: No blocker to reviewing the complete system. Purchase-specific licensee/order/tier/date/accepted terms/term/project allocation/document subsetting/offline editable HTML/client redistribution remain unconfirmed. Hold only affected font copying/embedding/distribution. No physical print, participant, screen-reader/PDF-UA or Office-format trial. Relative PDF file links/page fragments require viewer support. Generated artwork is below the 300 ppi commercial-photo target; no licensed real-client photograph was supplied.

Constraints: Preserve originals and all concurrent work. Do not promote pilot/client facts into reusable assets. Retain required placeholders. Keep actual logo artwork/proportions unchanged, on light placement; no reversal or recolour. No lime or decorative gradients. Plain beginner NZ wording; reader-facing status/provenance stays in background/filenames. Use the existing HTML/PDF route; no Word/Google Docs/fillable PDF claim. Exact local proof reads supplied font files in place; portable HTML/PDFs intentionally use independently tested Helvetica Neue/Arial. A font change requires rebuilt wrapping/PDF inspection, never silent substitution. No dependent integration before recorded authority. Any necessary shared governance update needs exclusive bounded lock, immediate comparisons and final readback; never remove another active lock.

Output/location: `{rel}`. Review index; complete 16-page catalogue and 48-profile specification; four template families; report 11 pages, workbook 4, quick guide 1, landscape 2; five final PDFs total 34 pages. Shared styles/runtime and reusable generator; editable SVG figures; local proof; background evidence and full checks. These are complete Review artifacts, not recommendations alone.

Checks: {len(v['checks'])} passing package checks. Chrome 155.0.8059.39/Playwright, browser PDF, pypdf/pdfplumber and Poppler. All 34 rebuilt PDF pages and 16 local-font proof pages individually inspected. All-page greyscale/no-background overviews plus selected detailed checks. Four viewport widths, four templates, real print/help/download and keyboard focus; moved/offline/no-JS/font-absent/forced-Arial cases; five-page repeated table headings; overflow detection; PDF geometry/text/macrons/footers/outline destinations/links/fonts; 688 protected source hashes unchanged. Evidence/hashes: checks/FINAL_VERIFICATION.json, PDF_RESULTS.json, BROWSER_RESULTS.json, EXTENDED_RESULTS.json, TEST_REPORT.md, VISUAL_REVIEW.md, PACKAGE_HASHES.json. Check current bytes before relying on past verification.

Next action: Brad reviews the complete document system and records acceptance or specific corrections. Put the decision/date/evidence/exact scope in background/ADOPTION_RECORD.md, then update governance. Do not ask again for already granted local preparation scope. Do not self-authorise dependent work.
Approval gate: Brad Friis accepts exact v1.0.0 standard/template scope. Master replacement, live-builder integration, font implementation, publication and client distribution remain separate decisions.

{model}

Resume Clarity Engine from 00_Governance/NEXT_SESSION.md.
'''
    for p,value in [(root/checkpoint,cp),(root/prompt,fp)]:
        if p.exists():raise RuntimeError('Unique handover path already exists: '+str(p))
        p.parent.mkdir(parents=True,exist_ok=True);p.write_text(value)
        if p.read_text()!=value:raise RuntimeError('Handover readback mismatch')
    proposed=dict(zip(paths,[manifest,pointer,index,context]))
    for p,value in proposed.items():(area/'governance'/p.name).write_text(value)
    for p in paths:
        if p.read_bytes()!=before[p]:raise RuntimeError('Concurrent change before write: '+str(p))
    for p,value in proposed.items():
        if time.monotonic()-start>100:raise RuntimeError('Lock time bound exceeded')
        if p.read_bytes()!=before[p]:raise RuntimeError('Concurrent governance change: '+str(p))
        tmp=p.with_name(p.name+'.'+tid+'.tmp');tmp.write_text(value);os.replace(tmp,p)
        if p.read_text()!=value:raise RuntimeError('Shared readback mismatch: '+str(p))
        log['sharedWrites'].append({'path':str(p.relative_to(root)),'before':digest(before[p]),'after':digest(p.read_bytes()),'readback':'PASS'})
    for p,value in proposed.items():
        if p.read_text()!=value:raise RuntimeError('Final drift: '+str(p))
    for path in [checkpoint,prompt,rel+'/REVIEW_INDEX.html',rel+'/checks/FINAL_VERIFICATION.json']:
        if not (root/path).is_file():raise RuntimeError('Recorded path missing: '+path)
    log.update({'status':'PASS','manifestVersion':version,'contextVersion':contextver,'decision':decision,'checkpoint':checkpoint,'prompt':prompt,'durationSeconds':round(time.monotonic()-start,3),'conflicts':[],'preservedIndependentCorrection':'CE-S106-NAME-OPTIONS-20261012-c84d'})
    print(json.dumps({k:log[k] for k in ['status','manifestVersion','contextVersion','decision','checkpoint','prompt']},indent=2))
except Exception as e:
    log.update({'status':'INCOMPLETE','error':str(e)});raise
finally:
    (area/'governance/LOCK_AND_READBACK.json').write_text(json.dumps(log,indent=2)+'\n')
    if lock.exists():
        try:ours=json.loads(lock.read_text()).get('owner')==token
        except Exception:ours=False
        if ours:lock.unlink()

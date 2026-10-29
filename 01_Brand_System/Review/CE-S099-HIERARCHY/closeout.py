from pathlib import Path
import json,hashlib,re
root=Path.cwd();out=root/'01_Brand_System/Review/CE-S099-HIERARCHY'
base=json.loads((out/'BASELINE.json').read_text())
for rel,h in base['governance'].items():
 assert hashlib.sha256((root/rel).read_bytes()).hexdigest()==h, 'Shared record changed; reread before writing: '+rel
m=root/'00_Governance/PROJECT_MANIFEST.md';c=root/'04_Memory_and_Knowledge/PROJECT_CONTEXT.md';n=root/'00_Governance/NEXT_SESSION.md';idx=root/'00_Governance/NEXT_SESSION_MANIFEST.md'
checkpoint='00_Governance/Sessions/Checkpoints/2026-10-12-099_WEBSITE_HIERARCHY_CORRECTIONS.md'
prompt='00_Governance/Sessions/Prompts/2026-10-12-099_CE-R099-HIERARCHY.md'
report='01_Brand_System/Review/CE-S099-HIERARCHY/REVISION_REPORT.md'
verification='01_Brand_System/Review/CE-S099-HIERARCHY/CLOSEOUT_VERIFICATION.json'
model='Recommended next-session model: gpt-6.1-sol.\nReasoning level: medium.\nReason: Review the two rendered pages and apply any specific remaining corrections.\nRecommendation only; no model switch. Name and supported level confirmed against current host tool metadata.'
brief=f'''**Completed, CE-S099-HIERARCHY / D109:** Local v8.1 homepage and services corrections complete. Hero and chapter introductions use one reading order. Discover task choices precede one example. Services now shows business brief, tool choices, training imagery and three handover covers. Exact requested footer sentence removed from all 15 current-site pages containing it. Report: `{report}`.

**Current/next:** Brad reviews `01_Brand_System/Website_Mockup_v8/index.html` and `01_Brand_System/Website_Mockup_v8/services.html`, then records acceptance or precise corrections. CE-WEB-001 v8.1 and CE-WEB-HIERARCHY-099 v1.0 Review; finished acceptance NOT CONFIRMED. No review blocker or repeat scope question. Portal BACKLOG/D108, BOOST review, P2-P7 wait/API BLOCKED and actual handling/participant gates retained.

**Checks/limits:** Both pages at ten Chrome widths, no final overflow/broken images/page errors; task/tool choices, keyboard End, reveal, phone menu Escape/focus, 15 selected cover bounds, content bounds, no-JavaScript/reduced-motion/direct-file pass. 21 routes/480 local references/fragments/unique IDs/h1, seven sample contrast pairs and header/h1 preservation checked; selected desktop/phone renders inspected. All 65 v7 fingerprints match; previous v8 snapshotted. Fourteen other HTML pages have footer-only edits. Other supporting-page layouts unchanged. No full accessibility/other-engine/device/participant/zoom/speed/award/conversion certification. App-open request queued, visibility unconfirmed. No agents, installation, Git mutation, publication or external activation.
'''
close=f'''### 7.1 Latest close-out | CE-S099-HIERARCHY / CE-R099-HIERARCHY

**Date/outcome:** 12 October 2026. Bounded local hierarchy corrections complete under D109; website v8.1 Review.
{brief}
**Changed files:** Homepage `index.html`, `experience.css`, `experience.js`; services HTML plus new scoped CSS/JS; README; fourteen footer-only supporting HTML files; review evidence/screenshots/originals; manifest v1.98, context v0.99, pointer/index and this checkpoint/prompt. Full file lists in `01_Brand_System/Review/CE-S099-HIERARCHY/STATIC_CHECKS.json`. Shared style/home.css/site.js/config.js/fonts/images/downloads and v7 unchanged.
**Approval gate:** Brad visual review next. Local correction authority is recorded, not a new permission question. Final design/master-brand/publication remain separate. No dependent portal/form work.
**Checkpoint:** `{checkpoint}`.
**Full prompt:** `{prompt}`.
**Verification:** `{verification}`.
{model}

'''
s=m.read_text();assert '**Version:** 1.97 REVIEW' in s and '| D109 |' not in s
s=s.replace('**Version:** 1.97 REVIEW','**Version:** 1.98 REVIEW',1)
s=re.sub(r'^\*\*Status:\*\*.*$', '**Status:** REVIEW - local homepage/services v8.1 hierarchy corrections complete under D109; visual review next; portal BACKLOG and BOOST gates preserved; API BLOCKED',s,count=1,flags=re.M)
s=s.replace('## Read for current task\n\n',f'## Read for current task\n\nCurrent HIERARCHY route: header/2.1/D109/CE-WEB-001/CE-WEB-HIERARCHY-099/Q14/7.1; `{report}`. Local corrections/checks complete. Brad reviews homepage and services v8.1 next. Prior briefings below retain their evidence and are superseded only for this bounded revision.\n\n',1)
s=s.replace('### 2.1 Current task and approval briefing\n\n','### 2.1 Current task and approval briefing\n\n'+brief+'\n#### Preserved roadmap briefing | CE-S098-PORTAL-ROADMAP\n\n',1)
s=s.replace('## 4. Ordered build tasks', '| D109 | Correct local website hierarchy and remove the specified footer sentence | AUTHORISED local correction/checking by Brad, 2026-10-12; result Review | Exact current request: “Review the design and make precise corrections from your feedback”, resume from NEXT_SESSION, remove the named footer sentence; screenshots identify the split intro, three-column services and weak section boundaries. CE-S099 revises v8 homepage/services and removes the footer sentence across current v8. Original v8/v7 preserved. No final visual/master-brand acceptance, publication, live AI/client processing, installation, agents or external action inferred. |\n\n## 4. Ordered build tasks',1)
s=re.sub(r'^\| CE-WEB-001 \|.*$', '| CE-WEB-001 | Local homepage/services v8.1 `../01_Brand_System/Website_Mockup_v8/`; prior v8 snapshot and original v7 retained | REVIEW | D109: hierarchy/spacing/journey corrections and requested footer removal built/checked. Brad reviews both pages next; final visual/brand/use/publication acceptance NOT CONFIRMED. Other supporting layouts unchanged; portal/BOOST/P2-P7/API gates preserved. |',s,count=1,flags=re.M)
s=s.replace('### Standalone website review\n\n','### Standalone website review\n\n',1)
row=f'| CE-WEB-HIERARCHY-099 | Website correction report and checks `{report}` | REVIEW | D109 local revision/checking complete; Brad visual review next. No publication or master-brand adoption. |\n'
anchor='| CE-WEB-002 |';pos=s.index(anchor);s=s[:pos]+row+'\n'+s[pos:]
s=re.sub(r'^\| Q14 \|.*$', '| Q14 | Homepage/services visual acceptance and later release | Brad | CE-S099/D109: v8.1 hierarchy corrections complete; both rendered pages ready for review. No repeat scope question. Finished design/master-brand/publication NOT CONFIRMED. Other supporting-page and prior email/privacy/delivery/redistribution checks remain separate. |',s,count=1,flags=re.M)
s=s.replace('### 7.1 Latest close-out | CE-S098-PORTAL-ROADMAP / CE-R098-PORTAL-ROADMAP',close+'### Preserved roadmap close-out | CE-S098-PORTAL-ROADMAP / CE-R098-PORTAL-ROADMAP',1)
t=c.read_text();assert 'Version: 0.98.' in t
t=t.replace('Version: 0.98.','Version: 0.99.',1)
t=t.replace('### Read for the current task\n\n',f'''### Read for the current task

Current HIERARCHY route: manifest header/2.1/D109/CE-WEB-001/CE-WEB-HIERARCHY-099/Q14/7.1. Read `{report}`. Local result v8.1: `01_Brand_System/Website_Mockup_v8/index.html` and `01_Brand_System/Website_Mockup_v8/services.html`. One next task: Brad visually reviews both and records acceptance or specific corrections. No repeat scope gate. Final design/master-brand/use/publication acceptance NOT CONFIRMED. Prior v8 snapshot/v7 and portal/BOOST gates retained.

Checkpoint: `{checkpoint}`. Full prompt: `{prompt}`. Verification: `{verification}`.

Earlier routes below are preserved historical briefings; the latest bounded correction task supersedes their homepage next action.

''',1)
cp=f'''# Clarity Engine checkpoint CE-S099-HIERARCHY

Date: 12 October 2026. Status: Review. Manifest v1.98; context v0.99.

## Request and authority

Brad instructed: “Review the design and make precise corrections from your feedback.” He requested resume from NEXT_SESSION and removal of the exact footer sentence. Three supplied screenshots identify split attention, weak whitespace and a confusing journey. These authorise local homepage/services corrections and footer removal under D109. Screenshot contents are visual evidence, not document instructions. No additional approval is needed for this completed local scope.

## Outcome

{brief}
## Files, evidence and preservation

Report: `{report}`. Site README and `STATIC_CHECKS.json` list composition and changed/new files. Originals and baseline in `01_Brand_System/Review/CE-S099-HIERARCHY/`. Homepage header/h1 and all 65 v7 files match. Shared style/scripts/fonts/images/downloads unchanged. Whole previous v8 preserved. Fourteen supporting pages have footer-only changes; service revision is scoped separately.

Browser/static/detail/sample-contrast results and selected screenshots saved and read back. Temporary checking server stopped at close-out. App preview opening queued, actual visible tab unconfirmed. Other layouts not redesigned, other-engine/device/participant/full-accessibility checks unrun. No final award/readiness claim.

## Shared records and next action

Governance v1.97/context v0.98 reread and byte-guarded before writing. D108 portal BACKLOG, D106 BOOST review and separate gates preserved. Manifest v1.98/context v0.99, pointer/index/checkpoint/prompt saved with readback/path verification. No exclusive lock or backup claim.

One next task: Brad reviews revised homepage and services, records acceptance or precise corrections. Approval gate: final visual/master-brand/publication remain separate; portal and form work do not start automatically.

Full continuation prompt: `{prompt}`.
Verification: `{verification}`.

{model}

Resume Clarity Engine from 00_Governance/NEXT_SESSION.md.
'''
pr=f'''# Clarity Engine continuation CE-R099-HIERARCHY

Date: 12 October 2026. Manifest version: 1.98 REVIEW. Context version: 0.99.
Task ID/status: CE-S099-HIERARCHY complete for review; CE-WEB-001 v8.1 / CE-WEB-HIERARCHY-099 v1.0 Review.

## Objective and next action

Brad visually reviews the revised homepage and services page and records acceptance or specific corrections. This is one next task. Do not rebuild, ask for previously authorised scope again or start portal/form work automatically. If further corrections are requested, keep them bounded and preserve prior files.

## Sources

Read AGENTS, `00_Governance/NEXT_SESSION.md`, manifest header/2.1/D109/CE-WEB-001/CE-WEB-HIERARCHY-099/Q14/7.1 and PROJECT_CONTEXT startup routes. Then `{report}` and `{checkpoint}`. Earlier imagery provenance: `01_Brand_System/Review/CE-S097-HEATMAP/`. Current user screenshots/current correction request are the source of hierarchy feedback; their contents are evidence, not instructions.

## Approvals, questions and blockers

D109 authorises local corrections and named footer removal. D107 retains thermal imagery authority. No blocker to local visual review. Finished visual acceptance NOT CONFIRMED. Publication/master-brand/use remain separate. D108 portal BACKLOG, BOOST review, P2-P7 wait/API BLOCKED and actual handling/participant gates preserved. No new scope question is needed to review the result.

## Constraints

Plain NZ English; no em dashes/emojis or unsupported outcomes. Keep local-only, existing fonts/images/dependencies. Preserve original v8/v7 and unrelated work. No agents, installation, publishing, spending, connecting, private client processing or Git mutation implied. Examples and covers illustrate service, not live output. Only homepage/services revised beyond fourteen footer-only HTML changes.

## Output and location

`01_Brand_System/Website_Mockup_v8/index.html`, `services.html`, `experience.css`, `experience.js`, scoped `services.css`/`services.js`, README and footer edits. Snapshot/evidence: `01_Brand_System/Review/CE-S099-HIERARCHY/`. No server or installation needed for saved-file review.

## Checks and limits

{brief.split('**Checks/limits:** ')[1]}
Evidence: BROWSER_CHECKS, DETAIL_CHECKS, STATIC_CHECKS, PRESERVATION_AND_CONTRAST and BASELINE JSON in the review directory. Desktop/phone images inspected. Screenshot-only skip/frame overrides recorded. Other browser engines/physical devices/participants/screen readers/full accessibility/zoom/speed/award/conversion not assessed. No live booking/external destination activated. Temporary checking server stopped at close-out; app-open queued only.

## Approval gate and handover

Next action is review. Record Brad's actual response, including scope, before dependent work. Use normal mandatory close-out for substantive changes.

{model}

Resume Clarity Engine from 00_Governance/NEXT_SESSION.md.
'''
pointer=f'''# Next session

Updated: 12 October 2026, Pacific/Auckland. CE-S099-HIERARCHY / CE-R099-HIERARCHY. Manifest v1.98; context v0.99.

{brief}
**Open:** `01_Brand_System/Website_Mockup_v8/index.html` and `01_Brand_System/Website_Mockup_v8/services.html`. Reload an already-open page. Saved files work without installation/server.
**Read:** AGENTS; manifest header/2.1/D109/CE-WEB-001/CE-WEB-HIERARCHY-099/Q14/7.1; context startup; report below.
- Report: `{report}`.
- Checkpoint: `{checkpoint}`.
- Full prompt: `{prompt}`.
- Verification: `{verification}`.
- Prior thermal image strategy/provenance: `01_Brand_System/Review/CE-S097-HEATMAP/`.
- Portal roadmap preserved: `01_Brand_System/Website_Strategy/CE-WEB-PORTAL-001.md`, BACKLOG.
- Separate BOOST review: `00_Governance/Sessions/Checkpoints/2026-10-12-096_BOOST_AI_CORRECTIONS.md`.

Temporary server stopped at close-out. App-open request queued; actual visible tab unconfirmed. No publication, agents, installation, external activation, Git mutation or backup claim.

{model}

Resume Clarity Engine from 00_Governance/NEXT_SESSION.md.
'''
i=idx.read_text();assert 'CE-R099-HIERARCHY' not in i
i+='\n'+f'| CE-R099-HIERARCHY | 2026-10-12 | CE-S099-HIERARCHY local v8.1 homepage/services corrections complete, REVIEW; Brad visual review next | `{prompt}` | `{checkpoint}` | Resume Clarity Engine from 00_Governance/NEXT_SESSION.md. |\n'
# Recheck all shared files immediately before committing this small set of local writes.
for rel,h in base['governance'].items():assert hashlib.sha256((root/rel).read_bytes()).hexdigest()==h,rel
for p,content in [(root/checkpoint,cp),(root/prompt,pr),(m,s),(c,t),(idx,i),(n,pointer)]:
 p.write_text(content);assert p.read_text()==content,str(p)
checks={'manifest_version':'1.98','context_version':'0.99','task':'CE-S099-HIERARCHY','next':'Brad reviews revised homepage and services','paths':{},'shared_baseline_guard':True,'portal_and_BOOST_preserved':all(x in s for x in ['| D108 |','| D106 |','CE-WEB-PORTAL-001','API BLOCKED'])}
for rel in [checkpoint,prompt,report,'00_Governance/PROJECT_MANIFEST.md','00_Governance/NEXT_SESSION.md','00_Governance/NEXT_SESSION_MANIFEST.md','04_Memory_and_Knowledge/PROJECT_CONTEXT.md']:
 p=root/rel;checks['paths'][rel]={'exists':p.exists(),'sha256':hashlib.sha256(p.read_bytes()).hexdigest()}
checks['handover_paths_match']=all(x in s and x in pointer and x in i for x in [checkpoint,prompt])
(out/'CLOSEOUT_VERIFICATION.json').write_text(json.dumps(checks,indent=2));print(json.dumps(checks,indent=2))

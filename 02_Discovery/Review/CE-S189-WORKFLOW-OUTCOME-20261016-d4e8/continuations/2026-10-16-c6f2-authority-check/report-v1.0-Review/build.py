"""Build the approved local representative report from one checked source payload.
Uses only the existing Python standard library; render.mjs uses installed Chrome.
"""
from pathlib import Path
import json, hashlib, html

HERE = Path(__file__).resolve().parent
ROOT = next(p for p in HERE.parents if (p / 'AGENTS.md').exists())
SOURCE = ROOT / '03_Security/Internal/CE-S196-OUTPUTFIX-20261016-d2f7/samples'
esc = lambda value: html.escape(str(value), quote=True)
payload = {
    'input': json.loads((SOURCE / 'permitted-neutral-input.json').read_text()),
    'original_findings': json.loads((SOURCE / 'Clarity-Engine-discovery-r0.json').read_text())['findings'],
    'source_hashes': {n: hashlib.sha256((SOURCE/n).read_bytes()).hexdigest() for n in ['permitted-neutral-input.json', 'Clarity-Engine-discovery-r0.json']},
}
assert payload['source_hashes']['permitted-neutral-input.json'] == '4effc50ee3a3248fad00f7af6e13d0a26f5d284d418358c7a602e5630927ad9e'
assert payload['source_hashes']['Clarity-Engine-discovery-r0.json'] == 'c1b247ba3dd013e3441b4b28e705227ab1e7348b1383fe9992eb11e14973f7ee'
assert len(payload['original_findings']) == 132
(HERE/'content.json').write_text(json.dumps(payload, ensure_ascii=False, indent=2)+'\n')

SVG = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 980 286" role="img" aria-labelledby="work-title work-desc">
<title id="work-title">Recorded work and missing routes</title>
<desc id="work-desc">Receive request leads to Prepare work, which has parallel links to Choose suitable route and Combine checks. The selected route must be checked before Review combined work. Required details missing returns to Receive request. Review also requires Prepare work and Choose suitable route ready, without a direct Prepare work to review edge. Combine checks has no onward route. Clarify completion has an unknown next step. Close work is disconnected and marked finished. Related work is outside this view.</desc>
<defs><marker id="work-arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10Z" fill="#1c1b1f"/></marker></defs>
<g fill="none" stroke="#1c1b1f" stroke-width="1.6">
<path data-source="connection-next" d="M190 90H250" marker-end="url(#work-arrow)"/>
<path data-source="connection-parallel-a" d="M450 90H500" marker-end="url(#work-arrow)"/>
<path data-source="connection-parallel-b" d="M450 120H466Q474 120 474 128V202Q474 210 482 210H500" marker-end="url(#work-arrow)"/>
<path data-source="connection-condition" d="M720 90H770" marker-end="url(#work-arrow)"/>
<path data-source="connection-return" d="M972 148V246Q972 254 964 254H220Q212 254 212 246V122H190" stroke-dasharray="5 4" marker-end="url(#work-arrow)"/>
<path data-source="connection-related" d="M94 32V52" stroke-dasharray="3 3"/>
</g>
<g fill="white"><rect x="641" y="10" width="216" height="26"/><rect x="365" y="260" width="216" height="26"/></g>
<g class="svg-label"><text x="749" y="28" text-anchor="middle">Selected route is checked</text><text x="473" y="278" text-anchor="middle">Required details missing</text></g>
<g class="node"><rect x="0" y="0" width="220" height="32" stroke-dasharray="4 3"/><rect data-source="task-intake" x="0" y="52" width="190" height="82"/><rect data-source="task-all" x="250" y="52" width="200" height="100"/><rect data-source="task-any" x="500" y="52" width="220" height="100"/><rect data-source="task-join" x="770" y="52" width="210" height="96"/><rect data-source="task-combination" x="500" y="160" width="220" height="80"/><rect data-source="task-unknown" x="0" y="160" width="190" height="80"/><rect data-source="task-close" x="250" y="160" width="200" height="80"/></g>
<g class="svg-label">
<text x="110" y="22" text-anchor="middle">Related work outside this view</text>
<text class="name" x="12" y="76">Receive request</text><text x="12" y="100">In: General request</text><text x="12" y="122">Out: Recorded work</text>
<text class="name" x="262" y="76">Prepare work</text><text x="262" y="100">Prepare checklist</text><text x="262" y="121">Prepare materials</text><text x="262" y="142">Both subtasks required</text>
<text class="name" x="512" y="76">Choose suitable route</text><text x="512" y="100">Route A / Route B</text><text x="512" y="121">Any one required</text><text x="512" y="142">Other outcome not recorded</text>
<text class="name" x="782" y="76">Review combined work</text><text x="782" y="100">Both Prepare work and</text><text x="782" y="121">Choose suitable route ready</text><text x="782" y="142">Required before this review</text>
<text class="name" x="512" y="184">Combine checks</text><text x="512" y="206">Check one and check two</text><text x="512" y="228">No onward route recorded</text>
<text class="name" x="12" y="184">Clarify completion</text><text x="12" y="206">Known subtask</text><text x="12" y="228">Rule / next step unknown</text>
<text class="name" x="262" y="184">Close work</text><text x="262" y="206">Marked finished</text><text x="262" y="228">Disconnected from the rest</text>
<text x="782" y="172">Readiness is required,</text><text x="782" y="193">not an extra connection.</text><text x="782" y="220">No direct Prepare work</text><text x="782" y="241">to review link is recorded.</text>
</g></svg>'''
(HERE/'current-work.svg').write_text(SVG)

PAGE1 = '''<h1>Your business and<br>the decision ahead</h1>
<p class="lede">Te Kāinga Workshop<br>General service request · Source revision 0</p>
<h2>What the record tells us</h2>
<p>You receive and repair general equipment. A coordinator and service team do the work. The shared work tracker records progress.</p>
<p>Your personal AI-use answer is “No”. Business use is “Yes”: a support colleague summarises general instructions. AI is software that can help with writing or comparing information. It can make mistakes.</p>
<p>The tracker’s connection to AI is unknown. Automatic AI is recorded as “No”; externally prepared general summaries as incoming AI, “Yes”.</p>
<h2>Three findings to check</h2>
<ol class="findings"><li><strong>A person checks the request.</strong> The reviewer checks required details before acceptance.</li><li><strong>The work map has gaps.</strong> Some routes, responsibilities and completion rules are missing.</li><li><strong>Start with the checklist.</strong> Reviewing the existing checklist is the one recorded improvement. Savings have not been established.</li></ol>
<h2>What still needs confirming</h2>
<p>This account comes from recorded statements. Current work and checklist fields need confirmation. Contact and payment information need protection. Setup, sign-in help, backups and recovery have not been demonstrated.</p>
<div class="decision"><h2>Your next decision</h2><p>Confirm or correct this account, then decide whether to investigate the checklist. Confirm who can approve that decision.</p><p><strong>Correct the record / Investigate after the checks / I don’t know yet.</strong> No choice has been selected.</p></div>
<p>Agreement to investigate does not permit tool connections, private information in AI or changes to live work.</p>
<p class="reference"><a href="#background-index">Full record and supporting findings</a> · <span data-page-ref="background-index"></span></p>'''

PAGE2 = '''<h1>How a request moves through the work</h1><p class="intro">Recorded work. Arrows show routes; the dashed arrow returns work; the dashed boundary is related work only.</p>
<div class="map-scroll" tabindex="0" role="region" aria-label="Recorded work map. Scroll horizontally on a small screen.">'''+SVG+'''</div>
<h2>At Receive request</h2><table class="roles four"><thead><tr><th scope="col">Coordinator + tracker</th><th scope="col">Reviewer</th><th scope="col">Tracker / unknown</th><th scope="col">Responsible manager</th></tr></thead><tbody><tr><td>Record request; pass recorded request to reviewer for required-field review.</td><td>Confirm required information before acceptance. If wrong, return to coordinator.</td><td>Tracker shows status. Another contribution is “I don’t know yet”.</td><td>Agree scope before commitment. Approval evidence is blank.</td></tr></tbody></table>
<p class="compact">Job checklist v3, shared work folder: used, updated and created as a new work copy. Order and AI-use permission are not established.</p>
<p class="compact">Receive → Prepare; Prepare’s two links are parallel. Choose → Review is conditional; Review can return to Receive. Combine has no onward route; Clarify’s next step is unknown; Close is disconnected. Individual subtask rules and other main-task rules not shown are blank.</p>
<p class="reference"><a href="#routes">Expanded routes and exact records</a> · <span data-page-ref="routes"></span></p>'''

PAGE3 = '''<h1>One improvement to consider</h1><p class="intro">Review the checklist first; keeping the current human process is valid. No delay, cost or benefit has been measured.</p>
<table class="comparison"><thead><tr><th scope="col">Recorded today</th><th scope="col">Checklist first</th><th scope="col">Optional AI assistance</th></tr></thead><tbody>
<tr><td>Coordinator records the request; reviewer checks required details before acceptance. The required fields are not identified.</td><td>Recorded proposal: “Review the existing checklist”. Confirm work and checklist v3 fields. Estimate: one review; complexity unknown. Possible clearer handover, not measured.</td><td>Clarity Engine’s proposal: compare a permitted request with the agreed checklist; prepare missing-item notes. Untested. Before use, reviewer checks every fact and missing item against both sources.</td></tr></tbody></table>
<div class="trial-layout"><section><h2>What could go wrong?</h2><p>AI could miss a detail, invent an answer, use the wrong source or expose information. The reviewer could use an incorrect request. Consequences and likelihood remain unassessed; controls are untested.</p>
<h2>When to stop</h2><p>Stop if sources disagree, the checklist is missing, the reviewer is unavailable, permission is unclear or the tool fails. Keep the coordinator/reviewer process. Unknown facts stay unanswered.</p></section>
<section><h2>Confirm before a trial</h2><p class="compact">Settle these points first. Workflow confirmation is recorded; other trial conditions are Clarity Engine’s proposal.</p>
<table class="prerequisites"><thead><tr><th scope="col">Confirm first</th><th scope="col">Why it is needed</th></tr></thead><tbody>
<tr><th scope="row">Work and sources</th><td>Confirm current work, checklist fields/version and expected-answer examples.</td></tr>
<tr><th scope="row">People and permission</th><td>Agree permitted inputs/readers/use, reviewer/absence route and who authorises a bounded trial.</td></tr>
<tr><th scope="row">Tool and handling</th><td>If selected later, confirm tool/account/access, information handling, backup and recovery.</td></tr></tbody></table></section></div>
<div class="decision slim"><p><strong>Next:</strong> confirm the checklist and who checks and approves. Then consider a separately authorised trial. Manager scope approval is required before commitment; evidence is blank. <a href="#proposal">Full proposal and checks</a>, <span data-page-ref="proposal"></span>.</p></div>'''

def leaf_rows(obj, path=''):
    if isinstance(obj,dict) and obj:
        for k,v in obj.items(): yield from leaf_rows(v, path+'.'+k if path else k)
    elif isinstance(obj,list) and obj:
        for i,v in enumerate(obj): yield from leaf_rows(v,f'{path}[{i}]')
    else: yield path,obj

sections=[]; trace=[]
def section(key,title,rows,explanation=''):
    sections.append({'id':key,'title':title,'rows':rows,'explanation':explanation})

intro=[
('Purpose','Complete selected source records and all 132 original findings. The first three pages summarise this record; they are not a complete observed business assessment.'),
('How to read exact values','Values below use JSON notation: "" is an empty string, [] an empty list, false a saved false flag. Empty, unknown and unanswered are not interchangeable. Field paths preserve each item and its original position.'),
('Source and date','S196 permitted neutral input, revision 0. A source-record date is not established. Report prepared 16 October 2026, Pacific/Auckland.'),
('Authority','Brad Friis approved the exact AUTHORING_SCOPE_REVIEW.md and VISUAL_PLAN_REVIEW.md scope in this chat on 16 October 2026: “Yes, approve that exact scope and begin authoring.” Decision D-AUTHOR-199-c6f2. Scope: three reader pages, full in-file PDF background, matching static HTML, editable sources, traceability and checks. Assets remain Review.'),
('Permissions','Saved Yes values for terms, notes and sharing do not establish broader processing/access authority. AI-processing and recording consent are not supplied in this selected input. Use only this unchanged permitted neutral record. No confidential client information is included.'),
('Preserved gates','D13/D20/D05/D23 and G0-G6, bounded D-ADOPT-195-a6d1 and all prior scoped decisions remain. S196 technical completion and S197 presentation Fail are distinct. This report does not clear either by implication. No full-method adoption, client delivery, publication, connection, live change, participant or capability test is authorised.'),
('Design and font','Clarity Engine palette applied locally under D-BRANDOVERRIDE-199-b3c9. D112 selected PP Frama / PP Neue Montreal; this portable output uses the previously permitted Helvetica Neue, then Arial/sans-serif fallback. No purchased font files are copied. The actual PDF font is checked in inspection records. No global skill or master-standard changes.'),
('Inspection limits','See the separately saved inspection record for actual factual, graphic and reading checks. Physical printing, assistive-technology testing, Brad’s visual acceptance, participant understanding and software capability are separate evidence; do not infer them from authoring.'),
]+[(f'SHA-256 {k}',v) for k,v in payload['source_hashes'].items()]
section('provenance','Authority, provenance and handling',intro)

inp=payload['input']
groups=[('answers','Saved answers',inp['answers'],'answers',1),('people','People',inp['people'],'people',2),('tools','Tool records',inp['tools'],'tools',1),('materials','Materials',inp['materials'],'materials',2),('workflow','Workflow and all task records',inp['workflows'],'workflows',2),('improvements','Recorded improvement',inp['improvements'],'improvements',3),('review','Recorded review limits',inp['review'],'review',1),('labels','Source field labels',inp['field_labels'],'field_labels',None),('schema','Source schema and revision',{'schema':inp['schema'],'revision':inp['revision']},'',None)]
for key,title,obj,base,reader in groups:
    rows=[]
    for i,(path,value) in enumerate(leaf_rows(obj,base)):
        rid=f'{key}-{i+1:03}'
        rows.append((path,json.dumps(value,ensure_ascii=False,separators=(',',':')),rid))
        trace.append({'source':path,'exact_value':value,'target':rid,'section':key,'reader_page':reader,'reader_use':'supported summary; exact detail here' if reader else 'background only'})
    section(key,title,rows,'Exact saved fields, including empty values and permission states. No fields have been completed or corrected for this report.')

routes=[
('Next','Receive request → Prepare work.'),('Parallel links','Prepare work → Choose suitable route and Prepare work → Combine checks. These links do not order the subtasks inside either group.'),
('Conditional','Choose suitable route → Review combined work only when “Selected route is checked”. Required list: Choose suitable route. No other outcome is recorded.'),
('Return','Review combined work → Receive request when “Required details missing”. This is separate from the intake reviewer’s return to the coordinator.'),
('Readiness requirement','Review combined work requires both Prepare work and Choose suitable route recorded ready. No direct Prepare work-to-review connection is recorded; this requirement is not drawn as an extra edge.'),
('Missing routes','Combine checks has no onward route. Clarify completion has Known subtask but unknown completion rule/next step. Close work is disconnected and marked finished. The stated overall finish does not supply a missing route.'),
('Related boundary','Receive request is related to task-partial in workflow-partial. Only this boundary is selected. No hidden workflow content has been fetched.'),
('Subtask rules','Prepare work requires all its subtasks: Prepare checklist and Prepare materials. Choose suitable route requires any one: Route A or Route B. Combine checks requires the particular combination Check one and check two. Clarify completion has Known subtask and an unknown parent completion rule. All individual child completion_rule values are empty strings.'),
('Intake','Coordinator uses the tracker to record the request; reviewer checks required information; tracker shows status; one contribution is unknown. Input: General request. Output: Recorded work. Reviewer receives Recorded request to Review required fields.'),
('Checks and approval','Reviewer checks Required details Before acceptance; if wrong, Return to coordinator. Methods: Read source and Something else; other: Confirm with coordinator. Responsible manager must Agree scope Before commitment; evidence is empty. No approval has been inferred.'),
('Material actions','Job checklist version 3, Shared work folder: uses to Check fields; updates to Record progress; creates for New work copy. No chronology, retention or AI permission is inferred.'),
]
section('routes','Expanded route equivalent and intake meaning',routes)
proposal=[
('Attribution','Page 3 optional AI assistance is Clarity Engine’s S189 design illustration from REPRESENTATIVE_SAMPLE_REVIEW.md, not an original business answer or observed capability. The recorded improvement remains “Review the existing checklist”, state proposed.'),
('Inputs and action','Only a separately permitted request and an agreed checklist could be compared in a later authorised trial. Proposed output: missing-item notes for the responsible reviewer. No checklist fields, sources, tool, account, substitute reviewer or access have been invented.'),
('Error and check','Possible errors: omitted required details, invented facts, wrong/stale sources and information exposure. Reviewer must compare every proposed fact and missing item with the original request and agreed checklist before acceptance/use. Unknowns remain unanswered. Controls and consequences are not tested or scored.'),
('Stop and fallback','Stop assistance for conflicting sources, missing checklist, unavailable reviewer, unclear permission or tool failure. Retain the existing coordinator/reviewer process. No substitute approver or recovery service is assumed.'),
('Prerequisites','Confirm the recorded workflow; checklist fields/version; permitted inputs/readers/use; responsible reviewer and absence route; exact selected tool/account/access if any; expected-answer cases; handling/backup/recovery; exact bounded trial authority. Manager agreement before commitment remains separately required.'),
('Benefit and effort','Possible clearer handover; not measured. “Estimate: one review” is a recorded estimate, not a delivery promise. Complexity is “I don’t know yet”. Frequency, duration, cost, savings, likelihood and business consequences are not established.'),
('Exclusions','No all-step assessment, complete proposed-work map, setup rehearsal, app/exporter/schema change, new framework/dependency/font, skill/configuration change, real-client input, live connection/change, access expansion, sending, spending, commitments, deletion, master adoption, distribution or publication.'),
]
section('proposal','Separately attributed proposal and unresolved conditions',proposal)
findrows=[]
for i,f in enumerate(payload['original_findings'],1):
    rid=f'finding-{i:03}'
    findrows.append((f'{i:03} · {f["reference"]}',json.dumps(f,ensure_ascii=False,separators=(',',':')),rid))
    trace.append({'source':f'original_findings[{i-1}]','exact_value':f,'target':rid,'section':'findings','reader_page':None,'reader_use':'original finding retained individually; opening groups gaps without scoring'})
section('findings','All 132 original findings',findrows,'Original findings preserved in order and without reassessment. Each complete record includes its original reference, state and detail. Summary grouping does not change those states.')

claims=[
('Page 1 business/work/AI/protection','answers.business.name; business.work; ai.personal; ai.business; ai.business.detail; people.roles; protection.information; summary.limits. Tool record supplies tracker and incoming/automatic/connected AI values.'),
('Page 1 findings and decision','workflows[0].tasks[0].checks; all workflow tasks/connections; improvements[0]; review. Business decision wording is Clarity Engine’s proposal, not a recorded answer.'),
('Page 2 nodes, subtasks, rules','All workflows[0].tasks[0..13].name/parent/completion_rule/combination/join_rule/join_required/finished. Unknown or empty values remain explicit.'),
('Page 2 connectors and gaps','All workflows[0].connections[0..7]. Five task-to-task arrows; related-work boundary; finished state and unknown-next text. Readiness is a note, never an invented edge.'),
('Page 2 intake table and handling','workflows[0].tasks[0].inputs/outputs/contributions/material_links/handovers/checks/approval; people; tools; materials.'),
('Page 3 today and checklist','workflows[0].tasks[0]; materials[0]; improvements[0]. Recorded values and estimates are distinct from the next column’s proposal.'),
('Page 3 AI option/error/check/fallback/prerequisites','S189 REPRESENTATIVE_SAMPLE_REVIEW.md and approved authoring scope/visual plan. These remain attributed proposals and conditions, not sourced business approvals or tested results.'),
('Exact source reconciliation','Every selected input leaf, including schema and field labels, is in the indexed background. Every original finding is individually indexed. TRACEABILITY.json carries exact values and final PDF/HTML targets; source fingerprints guard the original files.'),
]
section('claims','Reader claims and source-to-page contract',claims)

def rows_html(rows):
    return ''.join('<tr'+(f' id="{esc(r[2])}"' if len(r)>2 else '')+'><th scope="row">'+esc(r[0])+'</th><td>'+esc(r[1])+'</td></tr>' for r in rows)
back=''
for sec in sections:
    back+=f'<section class="source-section" data-section="{sec["id"]}"><h2 id="{sec["id"]}">{esc(sec["title"])}</h2><p>{esc(sec["explanation"])}</p><table class="record-table"><thead><tr><th scope="col">Source field or item</th><th scope="col">Exact value or explanation</th></tr></thead><tbody>{rows_html(sec["rows"])}</tbody></table></section>'
def header():return '<header><strong>Clarity Engine</strong><span>Te Kāinga Workshop</span></header>'
def footer():return '<footer><span>General service request · 16 October 2026</span><span class="page-number"></span></footer>'
def page(n,body):return f'<article class="sheet reader {"landscape" if n>1 else ""}" id="reader-{n}" aria-label="Reader page {n}">{header()}<main class="page-content">{body}</main>{footer()}</article>'
index='<h1 id="background-index">Record and supporting detail</h1><p>Use this index to find the complete selected account, proposed assistance and original findings. All supporting detail is inside this PDF and reading copy.</p><nav aria-label="Background index"><ol class="index">'+''.join(f'<li><a href="#{s["id"]}">{esc(s["title"])}</a><span data-page-ref="{s["id"]}"></span></li>' for s in sections)+'</ol></nav><p><a href="#reader-1">Back to the business and decision</a> · page 1</p>'
out='<!doctype html><html lang="en-NZ"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Clarity Engine | Te Kāinga Workshop</title><link rel="stylesheet" href="report.css"></head><body><a class="skip" href="#reader-1">Skip to report</a><nav class="toolbar" aria-label="Report navigation"><a href="#reader-1">Business and decision</a><a href="#reader-2">Current work</a><a href="#reader-3">Checklist options</a><a href="#background-index">Full background</a></nav>'+''.join(page(n,b) for n,b in enumerate([PAGE1,PAGE2,PAGE3],1))+f'<article class="sheet index-sheet">{header()}<main class="page-content">{index}</main>{footer()}</article><div id="source-sections">{back}</div></body></html>'
(HERE/'report-unpaginated.html').write_text(out)
(HERE/'TRACEABILITY.json').write_text(json.dumps({'input_source_sha256':payload['source_hashes'],'items':trace,'reader_claims':[{'claim':a,'sources':b} for a,b in claims]},ensure_ascii=False,indent=2)+'\n')
print('Built:',len(trace),'exact source/finding targets;',len(sections),'background sections')

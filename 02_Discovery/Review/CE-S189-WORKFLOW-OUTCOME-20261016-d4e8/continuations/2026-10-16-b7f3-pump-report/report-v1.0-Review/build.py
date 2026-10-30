"""Build one local report, preserving the accepted source as indexed background.
Only Python standard library. render.mjs uses the already installed browser.
"""
from pathlib import Path
import re, html, json, hashlib
HERE=Path(__file__).resolve().parent
BASE=HERE.parent
ROOT=next(p for p in HERE.parents if (p/'AGENTS.md').exists())
SOURCE=BASE.parent/'2026-10-16-a4d7-replacement-scope/SOURCE_AND_SCOPE_REVIEW.md'
source=SOURCE.read_text()
esc=lambda s:html.escape(str(s),quote=True)
request='My water pump switches off after about ten minutes. Can you repair it and let me know the cost before you start?'
note='Reported fault: the pump switches off after about ten minutes. Ask for its make and model and the preferred drop-off day. The customer wants a quote before repair.'
reply='What make and model is the pump, and which day would you like to drop it off? We have noted that you would like a quote before any repair.'
for text in [request,note,reply]:assert text in source

def header():return '<header><strong>Clarity Engine</strong><span>Water-pump repair enquiry</span></header>'
def footer():return '<footer><a href="#background-index">Supporting records</a><span class="page-number"></span></footer>'
def sheet(target,title,body,wide=False,background=False):
 return f'<article id="{target}" class="sheet {"wide" if wide else ""} {"background" if background else "reader"}">{header()}<div class="content"><h1>{title}</h1>{body}</div>{footer()}</article>'

p1=f'''<p class="lede">Check what the customer has told us before arranging to receive the pump.</p>
<h2>The business and people</h2><p>An equipment-repair business receives a water-pump repair enquiry. The roles in this workflow are customer, coordinator, technician and manager.</p>
<dl class="context"><dt>Coordinator</dt><dd>Checks details and arranges receipt and collection.</dd><dt>Technician</dt><dd>Inspects and quotes, then repairs and tests after agreement.</dd><dt>Manager</dt><dd>Reviews the repair scope and quote before a commitment.</dd><dt>Customer</dt><dd>Supplies the missing details and agrees to the quote before repair.</dd></dl>
<h2>The customer’s exact request</h2><blockquote class="quote">“{request}”</blockquote>
<div class="columns"><section><h2>What we know</h2><p>The pump switches off after about ten minutes. The customer wants a quote before repair.</p></section><section><h2>What is missing</h2><p>The pump’s make and model, and a preferred drop-off day. A preferred day still needs to be agreed as a booking.</p></section></div>
<h2>What still needs checking</h2><p>The cause of the fault, booking availability, repair method and price are unknown. AI experience, existing accounts, tools and setup are also unknown. No connection is assumed.</p><p>No real customer details are needed here. Before using real information, check permission and how it will be protected.</p>
<div class="focus"><strong>Start with the checklist.</strong><p>A person can check this enquiry manually. AI, software that helps with text, could prepare a note and reply for a person to check. Its accuracy and benefit have not been tested.</p></div>
<p class="ref"><a href="#source-2">Business, assumptions and source</a> · <span data-page-ref="source-2"></span></p>'''

stages=[
('1','Receive the enquiry','Customer asks for repair and cost before work starts.','Exact request to coordinator. No diagnosis, price or booking supplied.'),
('2','Check the details','Coordinator records fault and quote request; checks four items.','Completed check. Missing details go to stage 3. Complete details allow receipt to be arranged, subject to availability.'),
('3','Ask for missing details','Coordinator checks reply and decides whether to send. Customer supplies make/model and a preferred day.','Answers return to stage 2. Agree a booking and receive the pump before inspection. A preferred day is not a booking.'),
('4','Inspect and prepare a quote','Technician inspects and prepares a repair recommendation and quote.','Scope and quote to manager. Wait for agreed booking and receipt before inspection. Findings, method and price unknown.'),
('5','Get agreement','Manager reviews scope and quote before commitment. Customer agrees before repair.','Record both decisions. Repair waits without both agreements. Declined, changed or unanswered quotes need a separate agreed route.'),
('6','Repair and test','Technician completes the agreed repair and checks the pump.','Repair and test record to coordinator. Procedure and passing result not supplied. Failed checks stop progress.'),
('7','Arrange collection and close','Coordinator tells customer it is ready after checks pass; arranges collection; closes after collection.','Collection and closure record. Actual collection, payment terms and closure evidence not supplied.')]
svg='''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 -32 1000 108" role="img" aria-labelledby="repair-title repair-desc"><title id="repair-title">From enquiry to collection</title><desc id="repair-desc">From stage 2, complete details continue to stage 4. Missing details go to stage 3 and answers return to stage 2. The table gives the booking, receipt and approval stop points.</desc><defs><marker id="repair-arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0L10 5L0 10Z" fill="#77717b" stroke="none"/></marker></defs>'''
for i in [0,3,4,5]:svg+=f'<path d="M{i*144+132} 32H{(i+1)*144}" marker-end="url(#repair-arrow)"/>'
svg+='<path d="M276 32H288" stroke-dasharray="4 3" marker-end="url(#repair-arrow)"/><path d="M196 4V-8Q196 -16 204 -16H488Q496 -16 496 -8V4" marker-end="url(#repair-arrow)"/><text x="320" y="-24">Details ready</text>'
svg+='<path d="M352 52V60Q352 68 344 68H216Q208 68 208 60V52" stroke-dasharray="4 3" marker-end="url(#repair-arrow)"/>'
for i,(a,b) in enumerate([('1 Receive','enquiry'),('2 Check','details'),('3 Ask for','missing details'),('4 Inspect','and quote'),('5 Get','agreement'),('6 Repair','and test'),('7 Collect','and close')]):
 x=i*144;svg+=f'<rect x="{x}" y="4" width="132" height="48" rx="4"/><text x="{x+8}" y="24" class="name">{a}</text><text x="{x+8}" y="43">{b}</text>'
svg+='</svg>'
svg=svg.replace('</defs>','</defs><style>text{font-family:Arial,sans-serif;fill:#1c1b1f;font-size:14.8px}.name{font-weight:700}path{fill:none;stroke:#77717b;stroke-width:1.3}marker path{fill:#77717b;stroke:none}rect{fill:white;stroke:#77717b}</style>')
(HERE/'repair-flow.svg').write_text(svg)
rows=''.join(f'<tr><th scope="row"><b>{n}. {title}</b></th><td data-label="Who does what">{action}</td><td data-label="Handover and stop point">{out}</td></tr>' for n,title,action,out in stages)
p2=f'''<p>Seven stages. Dashed arrows ask for missing details and return answers for checking. Later results describe what should happen.</p><figure class="rail">{svg}</figure>
<table class="workflow"><thead><tr><th>Stage</th><th>Who does what</th><th>Handover and stop point</th></tr></thead><tbody>{rows}</tbody></table>

<p class="ref"><a href="#source-3">Full stage conditions</a> · <span data-page-ref="source-3"></span></p>'''

p3=f'''<p>Use the customer’s words and the four-item checklist. Check the result before arranging a booking.</p>
<div class="work-columns"><section><h2>The exact request</h2><blockquote class="request">“{request}”</blockquote><h2>Checklist and completed check</h2>
<table class="checks"><thead><tr><th scope="col">Check for</th><th scope="col">Result from this enquiry</th></tr></thead><tbody>
<tr><th scope="row">Pump make and model</th><td><strong class="missing">Missing.</strong></td></tr><tr><th scope="row">Description of the fault</th><td>Switches off after about ten minutes. Customer-reported; cause unknown.</td></tr><tr><th scope="row">Preferred drop-off day</th><td><strong class="missing">Missing.</strong></td></tr><tr><th scope="row">Quote before repair</th><td><strong>Requested.</strong></td></tr></tbody></table>
<h2>Possible AI help</h2><p>AI could prepare the note and reply from the supplied request and agreed checklist. These words show the intended result. No AI run or measured benefit is supplied.</p><p>A checklist alone may be enough.</p></section>
<section><h2>Completed note</h2><div class="note"><p>“{note}”</p></div><h2>Reply for the coordinator to check</h2><div class="note"><p>“{reply}”</p></div>
<h2>Human check before sending</h2><p>Compare both with the original request and checklist. Keep the fault and quote request. Ask for both missing items. Remove any invented diagnosis, price, confirmed day or repair promise.</p><p>Check the wording against the business’s agreed process. A person decides whether to send the reply.</p>
<h2>If something is missing or wrong</h2><p>If the checklist is unavailable or the result adds unsupported details, check the enquiry manually. When answers arrive, check them again, then agree a booking. Do not treat a preferred day as confirmed.</p></section></div>
<p class="ref"><a href="#source-4">Full worked check and limits</a> · <span data-page-ref="source-4"></span></p>'''

# Exact source sections are retained in-file. Markdown links become in-file notes
# rather than dependent external files. Each original block has a trace target.
trace=[]
def inline(s):
 s=esc(s)
 s=re.sub(r'\[([^\]]+)\]\(([^)]+)\)',r'\1 (source reference: \2)',s)
 s=re.sub(r'\*\*([^*]+)\*\*',r'<strong>\1</strong>',s)
 s=re.sub(r'`([^`]+)`',r'<code>\1</code>',s)
 return s
def md_blocks(text,section):
 result=[]; blocks=re.split(r'\n\s*\n',text.strip())
 for i,block in enumerate(blocks,1):
  target=f'{section}-item-{i}';trace.append({'source_section':section,'source_block':i,'exact_source':block,'target':target})
  if block.startswith('|'):
   lines=block.splitlines(); cells=lambda l:[c.strip() for c in l.strip().strip('|').split('|')]
   heads=cells(lines[0]);r=['<table><thead><tr>'+''.join('<th scope="col">'+inline(c)+'</th>' for c in heads)+'</tr></thead><tbody>']
   for j,line in enumerate(lines[2:],1):
    rowtarget=f'{target}-row-{j}';trace.append({'source_section':section,'source_block':i,'source_row':j,'exact_source':line,'target':rowtarget})
    r.append(f'<tr id="{rowtarget}">'+''.join(f'<td data-label="{esc(heads[k])}">'+inline(c)+'</td>' for k,c in enumerate(cells(line)))+'</tr>')
   r.append('</tbody></table>');rendered=''.join(r)
  elif block.startswith('# '):rendered='<h3>'+inline(block[2:])+'</h3>'
  else:rendered='<p>'+inline(block).replace('\n',' ')+'</p>'
  result.append(f'<div class="record-block" id="{target}">{rendered}</div>')
 return ''.join(result)

sections=re.split(r'^## (.+)\n',source,flags=re.M)
source_sections=[]
# Section zero contains the original title/metadata; all bytes remain editable.
source_sections.append(('source-0','Source record header',md_blocks(sections[0],'source-0')))
for i in range(1,len(sections),2):
 n=(i+1)//2; source_sections.append((f'source-{n}',sections[i],md_blocks(sections[i+1],f'source-{n}')))

authority='''<p><strong>Internal background record.</strong> CE-PUMP-REPORT-199-b7f3 v1.0 Review. Task CE-S199-PUMPREPORT-20261016-b7f3. 16 October 2026, Pacific/Auckland.</p>
<h3>Current decision</h3><p>D-PUMPAUTHOR-199-b7f3: Brad’s current title-first prompt accepts the pump-repair example and explicitly authorises authoring, checks and routine private saving within the named scope. No repeat source or authoring approval is required. Finished quality acceptance remains pending Brad’s review.</p>
<p>This decision supersedes the source-decision-pending and authoring-not-confirmed statements in the source snapshot below. Those statements are preserved as historical evidence. The source’s exclusion of report authoring applied to its earlier review session; the current instruction releases that hold only for this replacement report.</p>
<h3>Provenance and limits</h3><p>This is an authored neutral scenario, not a real client assessment or observed repair. Roles, workflow, checklist, booking and receipt conditions are accepted example assumptions. The exact enquiry, note and reply come from the supplied source. Neither worked output is an observed AI result. No diagnosis, price, booking, agreement, repair, passing test, time saving or participant result is evidenced.</p>
<p>The old generic software input, 30 answers, 14 tasks, eight relationships and 132 technical findings remain with their original case. They are neither findings nor requirements of this replacement. No originals were overwritten.</p>
<h3>Boundary retained</h3><p>No app, exporter or schema changes; connections; settings; real client information; participant trials; sending; publication; master adoption or wider implementation. Preserve independent introductory rehearsal, bounded M6 and D13/D20/D05/D23/G0-G6/access/implementation/recovery/client/master/publication gates. A quality review does not approve any of these actions.</p>'''
unknowns='''<p><strong>Accepted assumptions:</strong> equipment-repair business; customer, coordinator, technician and manager roles; the four-item checklist; seven-stage route; a return for missing details; agreed booking and physical receipt before inspection; manager review and customer agreement before repair.</p><p><strong>Unknown:</strong> identities and actual staffing; AI experience; existing accounts, provider, plan, model, tools and setup; cause, booking availability, diagnosis, repair method and price; technical tests; payment terms; actual decisions, collection and closure.</p><p><strong>Not supplied:</strong> an alternative route for a declined, changed or unanswered quote, or a failed test. Hold progress and agree a separate route. Do not invent a successful outcome.</p><p><strong>Information handling:</strong> no real customer details are required. Before any real case, separately check necessity, permission, access, retention and protection. No connection is assumed. The business record remains separate from any possible AI assistance.</p><p><strong>Purpose:</strong> examine checking the first enquiry and preparing a missing-information note and reply. Later repair stages supply context only. No all-step AI suitability assessment or future-work redesign is included.</p>'''
coverage='''<p>The complete source is preserved in seven indexed sections. Every paragraph and every table row has a stable HTML target and a PDF page reference in TRACEABILITY.json. Exact source words remain in the editable source snapshot.</p><table class="record-table"><thead><tr><th>Source content</th><th>Reader location and supporting record</th></tr></thead><tbody>
<tr><th>Business, roles, tools, protection, unknowns</th><td>Reader page 1; Source to use; Assumptions and unknowns.</td></tr><tr><th>Exact enquiry and checklist</th><td>Reader pages 1 and 3; Source to use; Completed information check.</td></tr><tr><th>Seven stages and all conditions</th><td>Reader page 2; Seven stages and their handovers, complete table and commentary.</td></tr><tr><th>Four results, note, reply, human check, possible AI and fallback</th><td>Reader page 3; Completed information check, exact wording.</td></tr><tr><th>Three-page layout, indexed background, minimum type and checks</th><td>Future report boundary; Checks and scope limits; Inspection results.</td></tr><tr><th>Provenance and authority</th><td>Current authority and provenance; source snapshot preserves earlier statements as history.</td></tr></tbody></table><p>Source coverage, visual quality, owner understanding and AI capability are separate results. Assistant inspection cannot establish owner comprehension or software performance.</p>'''
inspection=json.loads((HERE/'inspection-content.json').read_text()) if (HERE/'inspection-content.json').exists() else {'body':'<p>Inspection is in progress. This file will be rebuilt with the completed results before delivery.</p>'}
support=[('authority','Current authority and provenance',authority),('unknowns','Assumptions and unknowns',unknowns)]+source_sections+[('coverage','Source reconciliation',coverage),('inspection','Inspection results',inspection['body'])]
index='<p>The first three pages explain the work. These supporting records preserve the complete source, its limits and the checks for both outputs.</p><ol class="index">'+''.join(f'<li><a href="#{target}">{title}</a><span class="page-ref" data-page-ref="{target}"></span></li>' for target,title,body in support)+'</ol><p>Earlier approval statements in the source snapshot are historical. The current decision is recorded first.</p>'
pages=sheet('reader-1','Handling a repair enquiry',p1)+sheet('reader-2','From enquiry to collection',p2,True)+sheet('reader-3','Check the enquiry before booking',p3,True)+sheet('background-index','Supporting records',index,background=True)
sources=''.join(f'<section class="build-section" data-target="{target}" data-title="{esc(title)}">'+('<p class="historical">Historical source snapshot. <a href="#authority">Current authority</a> supersedes earlier approval holds.</p>' if target.startswith('source-') else '')+body+'</section>' for target,title,body in support)
doc=f'''<!doctype html><html lang="en-NZ"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Clarity Engine | Water-pump repair enquiry</title><style>{(HERE/'report.css').read_text()}</style></head><body><a class="skip" href="#reader-1">Skip to report</a><nav class="toolbar" aria-label="Report navigation"><a href="#reader-1">Enquiry</a><a href="#reader-2">Workflow</a><a href="#reader-3">Information check</a><a href="#background-index">Supporting records</a></nav>{pages}<div id="build-sections">{sources}</div></body></html>'''
(HERE/'report-unpaginated.html').write_text(doc)
(HERE/'accepted-source-v1.0.md').write_text(source)
(HERE/'TRACEABILITY.json').write_text(json.dumps({'source':str(SOURCE.relative_to(ROOT)),'source_sha256':hashlib.sha256(SOURCE.read_bytes()).hexdigest(),'items':trace},ensure_ascii=False,indent=2)+'\n')
print('Built reader pages, complete source snapshot and',len(trace),'source targets')

from pathlib import Path
import json, copy, re

root=Path.cwd()
src=root/'02_Discovery/Internal/Full_Discovery'
client=Path('/Users/admin/Developer/__BOOST/Discovery_Preparation_2026-10-09')
privacy=root/'03_Security/CE-005_CLIENT_PRIVACY_DRAFT.md'
text=privacy.read_text()
storage=text.split('## Storage and deletion draft\n\n')[1].split('\n\n##')[0]
summary=text.split('## Short privacy summary draft\n\n')[1].split('\n\n##')[0]
handling=f'''// CE-005-HANDLING-001 v0.2 Review. Incorporation authorised by D80; release tracked internally.
export const HANDLING_HTML = `<div class="handling-review"><p>We will discuss your business, tools and how work gets done. Your answers help Clarity Engine plan your agreed business AI setup. Completing this form does not authorise changes to accounts or tools.</p><p class="small">Saving downloads a file with your answers. Nothing is sent automatically. Save it somewhere only the agreed people can access. Ask Brad how to return it. This form does not encrypt or delete saved files.</p><p class="policy-links"><a href="#privacy-summary">Privacy</a><a href="#storage-and-deletion">Storage and deletion</a></p><details id="privacy-summary"><summary>Privacy</summary><p class="small">{summary}</p></details><details id="storage-and-deletion"><summary>Storage and deletion</summary><p class="small">{storage}</p></details><p class="small">Leave out passwords, sign-in codes and private record contents. Describe information types instead. Files are references only; nothing is attached. Agree separately before supplying copies, recording or using an AI service.</p></div>`;
'''
(src/'owner-handling.mjs').write_text(handling)
d=json.loads((src/'owner-questions.json').read_text())
d['olderSchemas']['0.3']=copy.deepcopy(d['agreement']+[q for s in d['sections'] for q in s['questions']])
d['legacySourceVersions']=['0.1','0.2','0.3']
d['version']=d['sourceVersion']='0.4'
# Keep original question titles and permission scope; remove obsolete instruction hints.
def clean(v):
    if isinstance(v,str):
        return v.replace('Name and role. Use made-up details for this review.','Name and role.').replace('see a made-up example','see an example')
    if isinstance(v,list): return [clean(x) for x in v]
    if isinstance(v,dict): return {k:clean(x) for k,x in v.items()}
    return v
d=clean(d)
(src/'owner-questions.json').write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
d=json.loads((src/'staff-questions.json').read_text());d['version']='0.2'
(src/'staff-questions.json').write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
p=src/'owner-ui.mjs';s=p.read_text()
s=s.replace("const prompts=['Review only: handling terms need confirmation before real discovery.'];","const prompts=[];")
s=s.replace('Notes: choose Yes to test saved copies.','Notes: read Before you start and choose whether written notes may be kept.')
needle="  const taskDrafts={};if(input.taskDrafts)"
assert needle in s
s=s.replace(needle,"  // Earlier choices stay in their original versioned archive. New handling needs fresh choices.\n  if(legacy){answers['CE-PERM-NOTES']='';answers['CE-PERM-RECORD']='';}\n"+needle)
p.write_text(s)
p=src/'build.mjs';s=p.read_text()
s=s.replace("label:'Full discovery',version:'0.2'","label:'Full discovery',version:'0.3'")
s=s.replace("if(variant==='owner'){FORM.handlingHtml=HANDLING_HTML;", "FORM.handlingHtml=HANDLING_HTML;\nif(variant==='owner'){")
s=s.replace("if(FORM.kind==='ce-owner-discovery')rows.push('<section class=\"handling-review\">'+FORM.handlingHtml+'</section>');", "rows.push('<section class=\"handling-review\">'+FORM.handlingHtml+'</section>');")
s=s.replace("FORM.kind==='ce-owner-discovery'?'Proposed permissions (Review only)':'Note handling'", "'Permissions'")
s=s.replace('Earlier permissions do not accept these draft terms or approve new work.','Earlier permissions apply only to their original terms. Answer the current permission choices separately.')
s=s.replace("${variant==='owner'?'<p class=\"review-label\">Review only. Use fictional answers until handling terms are confirmed.</p>':''}",'')
s=s.replace("${variant==='owner'?HANDLING_HTML:'<p class=\"small\">Agree what may be discussed and how answers will be kept. Recording, document collection, AI use and tool changes need separate permission.</p>'}","${HANDLING_HTML}${variant==='owner'?'':'<p class=\"small\">When reopening an earlier file, reconfirm handling with Brad. Earlier permission applies only to its original terms.</p>'}")
s=s.replace('<p class="small">Agree what may be discussed, who may read the notes, where they may be kept and for how long. Recording, document collection, AI use and tool changes need separate permission.</p>','${HANDLING_HTML}<p class="small">Agree note handling with Brad before completing this form. When reopening an earlier file, reconfirm the arrangements.</p>')
s=s.replace('v${safe(FORM.version)} Review','v${safe(FORM.version)}').replace('v${ESC(FORM.version)} Review','v${ESC(FORM.version)}').replace('${sections.length} sections · Review draft','${sections.length} sections')
# Terms remain readable in print and in correction copies, for all three forms.
s=s.replace('summary{cursor:pointer;', '.policy-links{display:flex;gap:22px}.policy-links a{font-size:14px}.handling-review{max-width:700px}.handling-review details{border-top:1px solid #dedee3}summary{cursor:pointer;')
s=s.replace('@media print{.panel[hidden]', '@media print{.handling-review details{display:block}.handling-review details::details-content{content-visibility:visible!important;height:auto!important}.panel[hidden]')
# Generic correction copies use the same self-contained policy link behaviour.
s=s.replace(" const reviewer=document.getElementById('reviewer');", " document.querySelectorAll('.policy-links a').forEach(a=>a.addEventListener('click',()=>{const detail=document.querySelector(a.getAttribute('href'));detail.open=true;detail.querySelector('summary').focus();}));\n const reviewer=document.getElementById('reviewer');")
p.write_text(s)
print('Updated handling source, owner migration and shared presentation. Rebuild all three variants next.')

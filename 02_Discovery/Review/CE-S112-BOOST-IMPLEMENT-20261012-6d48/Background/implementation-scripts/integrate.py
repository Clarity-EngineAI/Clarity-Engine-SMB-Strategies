from pathlib import Path
import json
here=Path(__file__).parent
r=(here/'runtime.js').read_text()
def replace(old,new):
    global r
    assert old in r,old[:100]
    r=r.replace(old,new)
r=r.replace("legacy:null});", "legacy:null,linked:emptyLinked()});")
replace("'cases','legacy']);", "'cases','legacy','linked']);")
replace("    if(new TextEncoder().encode(JSON.stringify(next))", "    if(input.sourceVersion===FORM.version){if(!input.linked)throw Error('The linked answers are missing.');validateLinked(input.linked,next);}else if(input.linked)throw Error('Unexpected linked data in an earlier file.');\n    if(new TextEncoder().encode(JSON.stringify(next))")
replace("  function control(q, value, prefix, onInput) {", "  function control(q, value, prefix, onInput) {\n    if(['reference','links','multi'].includes(q.type))return linkedControl(q,value,prefix,onInput);")
replace("function fields(host, qs, values, prefix, onChange=()=>{}) {for(const q of qs)host.append(control(q,values[q.id],prefix,v=>{values[q.id]=v;onChange(q.id,v);}));}", """function fields(host, qs, values, prefix, onChange=()=>{}) {
    const refresh=()=>host.querySelectorAll(':scope > [data-condition]').forEach(el=>{const q=qs.find(q=>q.id===el.dataset.condition);el.hidden=!conditionMet(q.when||q.showWhen,q.showWhen?record.answers:values);});
    let extra;
    for(const q of qs){const el=control(q,values[q.id],prefix,v=>{values[q.id]=v;onChange(q.id,v);refresh();if(q.showWhen)renderLinked();});el.dataset.condition=q.id;
      if(q.optionalDetail){if(!extra){extra=document.createElement('details');extra.className='optional-fields';const summary=document.createElement('summary');summary.textContent='More detail, if useful';extra.append(summary);host.append(extra);}extra.append(el);}else host.append(el);
    }refresh();
  }""")
replace("record[type].splice(index,1);undo.push({type,index,item});", "const archive={type,index,item};record.linked.removed.push(archive);record[type].splice(index,1);undo.push(archive);renderArchive();")
replace("if(!confirm('Remove this '+config.singular+' and its answers? You can undo the removal while this tab stays open.'))return;", "if(!confirm('Archive this '+config.singular+'? Its answers and links stay saved. Restore it from the review section.'+(referencedBy(item.id).length?'\\nUsed by: '+referencedBy(item.id).join(', '):'')))return;")
replace("workflow.steps.splice(index,1);undo.push({type:'steps',workflowId:workflow.id,index,item:step});", "const archive={type:'steps',workflowId:workflow.id,index,item:step};record.linked.removed.push(archive);workflow.steps.splice(index,1);undo.push(archive);renderArchive();")
replace("if(!confirm('Remove this step? You can undo the removal while this tab stays open.'))return;", "if(!confirm('Archive this step? Its answers and links stay saved.'+(referencedBy(step.id).length?'\\nUsed by: '+referencedBy(step.id).join(', '):'')))return;")
replace("    record.section=index;", "    record.section=index;\n    if(record.linked){renderLinked();for(const type of ['systems','workflows','mappings','cases'])renderList(type);}")
replace("    updateTools();renderLegacy();", "    renderLinked();updateTools();renderLegacy();")
replace("'[id^=\"list-\"]','#legacy','#review-content'", "'[id^=\"list-\"]','[id^=\"linked-\"]','#removed-records','#legacy','#review-content'")
replace("    textEntry(host,'Reviewer'", "    linkedSummary(host);\n    textEntry(host,'Reviewer'")
replace("    const entry=undo.pop();if(!entry)return;", "    const entry=undo.pop();if(!entry)return;\n    const archivedIndex=record.linked.removed.indexOf(entry);if(archivedIndex>=0)record.linked.removed.splice(archivedIndex,1);")
replace("undo.push(entry);message('Restore the removed workflow", "undo.push(entry);record.linked.removed.push(entry);message('Restore the removed workflow")
replace("'Remove this '+config.singular", "'Archive this '+config.singular")
replace("'Remove step',", "'Archive step',")
# Readable exports show selected labels, while retaining stable references.
replace("p.textContent=value||'No answer recorded.';", "p.textContent=value||'Not recorded.';")
replace("  try{record=valid(JSON.parse($('ce-data').textContent));", (here/'linked-runtime.js').read_text()+"\n  try{record=valid(JSON.parse($('ce-data').textContent));")
r=r.replace('Save draft before closing.','Save a copy before closing.').replace('Save a draft before closing.','Save a copy before closing.').replace('Save your current draft','Save your current copy').replace('Keep the editable draft','Keep the editable copy')
(here/'runtime.js').write_text(r)
b=(here/'build.mjs').read_text()
b=b.replace("const runtime=await readFile(new URL('runtime.js',here),'utf8');", "const runtime=await readFile(new URL('runtime.js',here),'utf8');\nconst linkedModel=JSON.parse(await readFile(new URL('linked-model.json',here),'utf8'));")
b=b.replace('legacy:null};',"legacy:null,linked:{version:1,assessmentId:crypto.randomUUID(),lists:Object.fromEntries(Object.keys(linkedModel).map(k=>[k,[]])),removed:[],history:[]}};")
b=b.replace("['Yes','No',\"I don't know yet\"]", "['Yes','No','Discuss first']")
b=b.replace("<div id=\"questions-${s.id}\"></div>","<div id=\"questions-${s.id}\"></div>${Object.entries(linkedModel).filter(([k,c])=>c.section===s.id).map(([k,c])=>`<section data-linked-area=\"${k}\"><h3>${safe(c.title)}</h3><div id=\"linked-${k}\"></div></section>`).join('')}${s.id==='next'?'<details><summary>Archived records</summary><div id=\"removed-records\"></div></details>':''}")
b=b.replace('const FORM=${json(schema)};','const FORM=${json(schema)};const LINK_MODEL=${json(linkedModel)};')
b=b.replace('Save draft</button>','Save copy</button>').replace('Open a saved draft','Open a saved copy').replace('Short answers and “I don\'t know yet” are fine.','Short answers are fine. Leave optional details blank until checked.').replace('save a draft','save a copy').replace('No saved copy has been made','No saved copy has been made')
b=b.replace('<details class="agreement">','<details class="agreement" open>')
b=b.replace('body data-notes="hold"','body data-notes="hold"')
# Keep internal state words out of reader-facing headings and actions.
b=b.replace('Keep the editable draft','Keep the editable copy')
(here/'build.mjs').write_text(b)
with (here/'style.css').open('a') as f:f.write('''\n/* Linked selection controls use the existing document typography and spacing. */
.choices{border:0;padding:0;margin:.5rem 0;min-width:0}.choices legend{font-size:.9rem;color:#555}.check-choice{display:flex;align-items:center;gap:.7rem;min-height:48px;font-weight:400;margin:0}.check-choice input{width:20px;height:20px;min-height:20px;flex:none}.holding{border-left:3px solid #d4bd35;padding-left:1rem}.optional-fields{margin:1rem 0}.optional-fields>summary{cursor:pointer;min-height:48px;display:flex;align-items:center}fieldset{min-width:0}select{max-width:100%}\n''')
print('Integrated linked runtime and builder')

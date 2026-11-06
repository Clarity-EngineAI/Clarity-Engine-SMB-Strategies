from pathlib import Path
p=Path('02_Discovery/Internal/Full_Discovery/owner-ui.mjs');s=p.read_text()
s=s.replace("else if(q.type==='short')", "else if(['select','learningFirst'].includes(q.type))control=`<select id=\"a-${key}\" data-answer=\"${key}\" ${desc}><option value=\"\">Choose an option</option>${(q.options||[]).map(v=>`<option>${safe(v)}</option>`).join('')}</select><div data-previous-select=\"${key}\" class=\"small\" hidden></div>`;\n  else if(q.type==='workflow')control=`<div data-workflow=\"${key}\"></div>`;\n  else if(q.type==='short')")
s=s.replace('placeholder="${safe(q.placeholder||\'Your answer\')}" ${desc}', 'placeholder="${safe(q.placeholder||\'Your answer\')}" ${q.toolNames?\'list="known-tools"\':\'\'} ${desc}')
s=s.replace("${q.type==='tasks'?'task-'+key+'-0':'a-'+key}","${q.type==='tasks'?'task-'+key+'-0':q.type==='workflow'?'workflow-example':'a-'+key}")
s=s.replace("if(!['taskChoice','tasks'].includes(q.type))", "if(!['taskChoice','tasks','select','learningFirst','workflow'].includes(q.type))")
s=s.replace("![FORM.sourceVersion,FORM.legacySourceVersion].includes(input.sourceVersion)","![FORM.sourceVersion,...FORM.legacySourceVersions].includes(input.sourceVersion)")
s=s.replace("const legacy=input.sourceVersion===FORM.legacySourceVersion,keys=", "const legacy=input.sourceVersion!==FORM.sourceVersion,keys=")
s=s.replace("const legacyAnswers={};const legacyKeys", "const legacyAnswers={};const legacyKeys")
start=s.index('  const taskDrafts={};');end=s.index('\n }\n function put',start)
s=s[:start]+'''  const legacyEntries=[];
  const addEntry=(id,title,value,sourceVersion)=>{if(!value)return;const item={id:str(id,160),title:str(title,500),value:str(value),sourceVersion:str(sourceVersion,20)};if(!legacyEntries.some(x=>JSON.stringify(x)===JSON.stringify(item)))legacyEntries.push(item);};
  if(input.legacyEntries){if(!Array.isArray(input.legacyEntries)||input.legacyEntries.length>5000)throw Error('Too many earlier answers.');for(const x of input.legacyEntries)addEntry(x.id,x.title,x.value,x.sourceVersion);}
  for(const [id,value] of Object.entries(input.legacyAnswers||{})){const q=FORM.olderSchemas['0.1'].find(q=>q.id===id.split('--')[0]);addEntry(id,q?.title||id,value,'0.1');}
  if(legacy){for(const [id,value] of Object.entries(input.answers||{})){const q=FORM.olderSchemas[input.sourceVersion].find(q=>q.id===id.split('--')[0]);if(q)addEntry(id,q.title,value,input.sourceVersion);}}
  const taskDrafts={};if(input.taskDrafts){if(typeof input.taskDrafts!=='object'||Array.isArray(input.taskDrafts)||Object.keys(input.taskDrafts).length>100)throw Error('The saved task details could not be read.');for(const [name,details] of Object.entries(input.taskDrafts)){str(name);if(!details||typeof details!=='object'||Array.isArray(details))throw Error('The saved task details could not be read.');const clean={};for(const [id,value] of Object.entries(details)){if(!/^CE-(?:OWNER|WORK)-[A-Z0-9-]+$/.test(id))throw Error('The saved task details could not be read.');clean[id]=str(value);}Object.defineProperty(taskDrafts,name,{value:clean,enumerable:true,configurable:true,writable:true});}}
  // Structured workflow input is bounded and checked before any saved copy is created.
  for(const a of [answers,...Object.values(taskDrafts)]){const v=a['CE-OWNER-18'];if(v?.startsWith('{')){let w;try{w=JSON.parse(v);}catch{throw Error('The saved workflow could not be read.');}if(w.format!=='ce-workflow-1'||!Array.isArray(w.steps)||w.steps.length>30)throw Error('The saved workflow could not be read.');for(const step of w.steps){if(!step||typeof step!=='object'||Array.isArray(step))throw Error('The saved workflow could not be read.');for(const field of workflowFields)str(step[field]??'');}}}
  return {kind:FORM.kind,version:1,sourceVersion:FORM.sourceVersion,business:str(input.business,160),date:input.date,section:Number.isInteger(input.section)&&input.section>=0&&input.section<SECTIONS.length?input.section:0,skipExperience:legacy?input.skipExperience===true:answers['CE-OWNER-05']==='No',repeats,answers,legacyAnswers,legacyEntries,taskDrafts};''' +s[end:]
s=s.replace("const detailIds=['CE-OWNER-49',...Array.from({length:9},(_,i)=>'CE-OWNER-'+(i+18))];", "const detailIds=['CE-OWNER-49',...Array.from({length:9},(_,i)=>'CE-OWNER-'+(i+18)),'CE-WORK-OTHER','CE-WORK-PROBLEMS'];\n const workflowFields=['name','owner','starts','complete','tools','saved','output','requirements','confirm'];\n const workflowLabels=['What happens?','Who is responsible?','What starts this step?','What shows it is complete?','Which tools are used?','Where is information saved?','What is produced or communicated?','Requirements, deadlines, checks or reported obligations','Who can confirm anything missing?'];")
s=s.replace("record.answers[key]=value;dirty=true;refresh();", "record.answers[key]=value;dirty=true;refresh();if(key==='CE-OWNER-17')renderWorkflow();")
s=s.replace("if(p)p.textContent=record.answers[key]||'No answer recorded.';", "if(p)p.textContent=ownerDisplay(getQ(key),record.answers[key])||'No answer recorded.';")
s=s.replace("  taskOptions();\n  const selected", "  taskOptions();smartPrompts();\n  const selected")
s=s.replace("else{const el=[...scope.querySelectorAll('[data-answer]')].find(el=>el.dataset.answer===key);if(el)el.value=value;}", "else{const el=[...scope.querySelectorAll('[data-answer]')].find(el=>el.dataset.answer===key);if(el){if(el.tagName==='SELECT'&&value&&![...el.options].some(o=>o.value===value))el.add(new Option('Earlier answer: '+value,value));el.value=value;}}")
start=s.index(' function legacy(){');end=s.index('\n function show(',start)
s=s[:start]+''' function legacy(){
  const host=$('legacy-answers');host.replaceChildren();const entries=record.legacyEntries||[];$('legacy-wrap').hidden=!entries.length;
  for(const item of entries){const title=document.createElement('h3'),p=document.createElement('p');title.textContent=item.title+' (v'+item.sourceVersion+(item.id.includes('--')?', additional account '+item.id.split('--')[1]:'')+')';p.className='original';p.textContent=item.value;host.append(title,p);}
 }''' +s[end:]
s=s.replace("renderTasks();legacy();show(record.section);", "renderTasks();renderWorkflow();legacy();show(record.section);")
s=s.replace("function snapshot(){record=valid(record);", "function snapshot(){if(!canExport())throw Error('Written notes need Yes before saving. With No, continue a discussion without saving answers.');record=valid(record);")
s=s.replace("clone.querySelector('[data-tasks]').replaceChildren();", "clone.querySelector('[data-tasks]').replaceChildren();clone.querySelector('[data-workflow]').replaceChildren();")
s=s.replace("try{if(!record.business.trim())", "try{if(!canExport()){message('Written notes need Yes before creating a correction copy.',true);return;}if(!record.business.trim())")
s=s.replace("$('print-form').addEventListener('click',()=>window.print());", "$('print-form').addEventListener('click',()=>{if(canExport())window.print();else message('Written notes need Yes before printing.',true);});")
s=s.replace("window.addEventListener('beforeunload'", "record=valid(record);\n window.addEventListener('beforeunload'")
# Add scoped runtime functions before bind.
pos=s.index(' function bind(scope)')
s=s[:pos]+''' function canExport(){return record.answers['CE-PERM-NOTES']==='Yes';}
 function smartPrompts(){
  document.body.dataset.notes=canExport()?'yes':'hold';
  const prompts=['Review only: handling terms need confirmation before real discovery.'];
  if(!canExport())prompts.push('Notes: choose Yes to test saved copies. With No, continue by discussion without saving, printing or sharing answers.');
  if(record.answers['CE-OWNER-15']==='Anyone')prompts.push('Approval: confirm who “Anyone” includes and their limits before implementation.');
  if(record.answers['CE-BACKUP-RECOVERY']&&record.answers['CE-BACKUP-RECOVERY']!=='Recovery has been tested')prompts.push('Backups: ask the named contact to check recovery. Storage or syncing alone is not proof.');
  if(record.answers['CE-OWNER-23']?.includes('Automate suitable steps'))prompts.push('Automation: choose suitable steps after checking information, responsibility and approvals.');
  $('owner-guidance').textContent=prompts.join(' ');
  const names=[...new Set(Object.entries(record.answers).filter(([id])=>/^CE-AI-01(?:--\\d+)?$/.test(id)||/^CE-TOOLS-/.test(id)).flatMap(([,v])=>v.split(/[,\\n]/)).map(v=>v.trim()).filter(v=>v&&!/know|sure/i.test(v)))];
  const list=$('known-tools');list.replaceChildren(...names.map(v=>new Option(v,v)));
  const choices=(record.answers['CE-OWNER-29']||'').split('\\n').filter(v=>v&&v!=='Not sure yet');
  const first=$('a-CE-LEARN-FIRST'),previous=record.answers['CE-LEARN-FIRST']||'';
  first.replaceChildren(new Option('No first choice',''),...choices.map(v=>new Option(v,v)));
  const old=$('a-CE-LEARN-FIRST').parentElement.querySelector('[data-previous-select]');
  old.hidden=!previous||choices.includes(previous);old.textContent=previous?'Earlier first choice: '+previous+'. Select it again above or choose a new first choice.':'';
  first.value=choices.includes(previous)?previous:'';
 }
 function renderWorkflow(){
  const host=document.querySelector('[data-workflow]');host.replaceChildren();
  const raw=record.answers['CE-OWNER-18']||'';let steps=[];try{const w=JSON.parse(raw);if(w.format==='ce-workflow-1')steps=w.steps;}catch{}
  const examples={'Customer job':['Receive enquiry','Prepare and approve quote','Plan and do the work','Check and hand over','Invoice and follow up'],'Product order':['Receive order','Confirm details and price','Prepare or source goods','Check and deliver','Invoice and follow up'],'Professional service':['Discuss needs','Agree scope','Prepare work','Review with customer','Complete and invoice']};
  const select=document.createElement('select');select.id='workflow-example';select.setAttribute('aria-label','Editable workflow example');select.add(new Option('Choose an example or describe your own',''));for(const name of [...Object.keys(examples),'Describe my own'])select.add(new Option(name,name));
  select.addEventListener('change',()=>{if(!select.value)return;if(raw&& !confirm('Replace the current workflow steps? Save a draft first if you need to keep them.')){select.value='';return;}const names=examples[select.value]||[''];commit(names.map(name=>Object.fromEntries(workflowFields.map(f=>[f,f==='name'?name:'']))));renderWorkflow();host.querySelector('[data-step-name]')?.focus();});host.append(select);
  if(raw&&!steps.length){const p=document.createElement('p');p.className='original';p.textContent='Earlier description: '+raw;host.append(p);}
  const commit=next=>{const value=JSON.stringify({format:'ce-workflow-1',steps:next});if(value.length>12000){message('Keep this workflow under 12,000 characters. Save this version before adding more detail.',true);return false;}put('CE-OWNER-18',value);return true;};
  steps.forEach((step,i)=>{
   const block=document.createElement('div');block.className='workflow-step';const label=document.createElement('label');label.htmlFor='step-'+i+'-name';label.className='label';label.textContent='Step '+(i+1);block.append(label);
   const name=document.createElement('input');name.id='step-'+i+'-name';name.type='text';name.maxLength=12000;name.value=step.name||'';name.dataset.stepName='';name.placeholder='What happens?';name.addEventListener('input',()=>{const old=step.name;step.name=name.value;if(!commit(steps)){step.name=old;name.value=old;}});block.append(name);
   const actions=document.createElement('div');actions.className='step-actions no-print';
   const addButton=(text,disabled,fn)=>{const b=document.createElement('button');b.type='button';b.className='link-button';b.textContent=text;b.disabled=disabled;b.setAttribute('aria-label',text+' step '+(i+1));b.addEventListener('click',fn);actions.append(b);};
   for(const [text,delta] of [['Move up',-1],['Move down',1]])addButton(text,i+delta<0||i+delta>=steps.length,()=>{[steps[i],steps[i+delta]]=[steps[i+delta],steps[i]];if(commit(steps)){renderWorkflow();host.querySelectorAll('[data-step-name]')[i+delta]?.focus();}});
   addButton('Remove',false,()=>{const removed=steps.splice(i,1)[0];undo.push({type:'workflow',index:i,step:removed});commit(steps);renderWorkflow();showUndo('Workflow step removed.',host);});block.append(actions);
   const detail=document.createElement('details'),summary=document.createElement('summary');summary.textContent='Step details';detail.append(summary);
   workflowFields.slice(1).forEach((field,j)=>{const l=document.createElement('label');l.className='label';l.htmlFor='step-'+i+'-'+field;l.textContent=workflowLabels[j+1];const el=document.createElement('textarea');el.id=l.htmlFor;el.rows=2;el.maxLength=12000;el.value=step[field]||'';el.placeholder=field==='requirements'?'Reported obligations only; legal compliance is not verified.':'I don’t know is fine.';if(field==='tools')el.setAttribute('aria-describedby','workflow-tools-help');el.addEventListener('input',()=>{const old=step[field]||'';step[field]=el.value;if(!commit(steps)){step[field]=old;el.value=old;}grow(el);});detail.append(l,el);const unknown=document.createElement('button');unknown.type='button';unknown.className='link-button no-print';unknown.textContent='I don’t know';unknown.setAttribute('aria-label',workflowLabels[j+1]+': I don’t know');unknown.addEventListener('click',()=>{if(!el.value){step[field]='I don’t know';commit(steps);el.value=step[field];}});detail.append(unknown);});
   block.append(detail);host.append(block);
  });
  const help=document.createElement('p');help.id='workflow-tools-help';help.className='small';help.textContent='Reuse tool names from your earlier answers. Record reported obligations; Clarity Engine is not verifying legal compliance here.';host.append(help);
  const add=document.createElement('button');add.type='button';add.className='secondary no-print';add.textContent='Add a step';add.addEventListener('click',()=>{if(steps.length>=30){message('Keep this representative workflow to 30 steps.',true);return;}steps.push(Object.fromEntries(workflowFields.map(f=>[f,''])));if(commit(steps)){renderWorkflow();host.querySelectorAll('[data-step-name]')[steps.length-1]?.focus();}});host.append(add);
 }
''' +s[pos:]
s=s.replace("}else{const list=(record.answers['CE-OWNER-16']", "}else if(last.type==='workflow'){let w;try{w=JSON.parse(record.answers['CE-OWNER-18']);}catch{w={format:'ce-workflow-1',steps:[]};}w.steps.splice(last.index,0,last.step);put('CE-OWNER-18',JSON.stringify(w));renderWorkflow();}else{const list=(record.answers['CE-OWNER-16']")
s += '''\nexport function ownerDisplay(q,value){
 if(q?.type!=='workflow'||!value)return value||'';
 try{const w=JSON.parse(value);if(w.format!=='ce-workflow-1')return value;const labels={owner:'Responsible',starts:'Starts when',complete:'Complete when',tools:'Tools',saved:'Saved in',output:'Produced or communicated',requirements:'Reported requirements / checks',confirm:'Confirm missing details with'};return w.steps.map((s,i)=>(i+1)+'. '+(s.name||'Unnamed step')+'\\n'+Object.entries(labels).map(([f,l])=>l+': '+(s[f]||'Not known yet')).join('\\n')).join('\\n\\n');}catch{return value;}
}
'''
s += '''\n// Owner-only brand accents. Preserve the existing restrained document layout.
export const OWNER_REVIEW_STYLE=`
body{background:#f0f1ed;color:#17191b}.sheet{background:#fafbf8}.brand img{width:34px;height:36px}.rule{height:2px;background:#17191b}.rule:after{width:48px;height:4px;top:-1px;background:#dfff62;border-radius:0}.primary{background:#17191b;border-color:#17191b}.section-nav button[aria-current=step]{color:#17191b;border-bottom:3px solid #17191b}a{color:#293b44;text-underline-offset:3px}.review-label{font-size:13px;font-weight:600;border-left:3px solid #758c2a;padding-left:12px;margin:16px 0}.handling-review>p{max-width:740px}.policy-links{display:flex;flex-wrap:wrap;gap:8px 24px;font-size:14px}.policy-links a{padding:8px 0}.handling-review details{font-size:14px;border-top:1px solid #dedee3}.handling-review summary{font-weight:500}.handling-review details:target{outline:2px solid #61792a;outline-offset:4px}.workflow-step{margin:22px 0;border-top:1px solid #dedee3;padding:18px 0}.workflow-step input[type=text]{max-width:none}.workflow-step details{margin-top:6px}.workflow-step .label{margin-top:14px}.step-actions{display:flex;gap:22px;flex-wrap:wrap}.workflow-step textarea{min-height:70px}#owner-guidance{font-size:13px;border-left:2px solid #758c2a;padding-left:12px;margin:20px 0;max-width:740px}button,input,select,textarea{max-width:100%}.review-panel .original{overflow-wrap:anywhere}
@media(max-width:700px){.sheet{padding:28px 20px}.owner-row{grid-template-columns:22px minmax(0,1fr);gap:10px}.section-nav{gap:0 16px}.section-nav button{font-size:13px}.brand{font-size:18px}.step-actions{gap:18px}.workflow-step select{font-size:16px}}
@media print{body[data-notes=hold] .panel,body[data-notes=hold] .meta,body[data-notes=hold] #legacy-wrap,body[data-notes=hold] .note-agreement .row{display:none!important}.workflow-step,[data-workflow],#owner-guidance{display:none!important}.policy-links a{font-size:10pt}.handling-review details{display:block}.handling-review details::details-content{content-visibility:visible!important;height:auto!important}.handling-review{font-size:10pt}.review-label{font-size:10pt}.panel h2{margin-top:12px}.owner-row .print-answer{white-space:pre-wrap} .owner-row .question{font-size:12pt}.handling-review p{font-size:10pt}}
`;
'''
p.write_text(s)

// Owner-only controls and branching. Embedded in standalone HTML by build.mjs.
export function ownerActive(q,key,record){
 const answer=id=>record.answers[id]||'';
 if(q.id.startsWith('CE-AI-')&&!['Yes','I’m not sure'].includes(answer('CE-OWNER-05')))return false;
 if(record.skipExperience&&(q.id.startsWith('CE-AI-')||FORM.skip.ids.includes(q.id)))return false;
 if(q.id==='CE-OWNER-41'&&record.skipExperience)return false;
 const w=q.when;if(!w)return true;
 if(w.team)return !record.skipExperience&&answer('CE-OWNER-04')==='Yes, other people'&&(answer('CE-OWNER-41')==='Yes'||Object.entries(record.answers).some(([id,v])=>/^CE-AI-06(?:--\d+)?$/.test(id)&&v==='Yes'));
 if(w.task){const v=answer('CE-OWNER-17');return !!v&&!['Choose together at the meeting','Another task'].includes(v)||v==='Another task'&&!!answer('CE-OWNER-49').trim();}
 const suffix=key.includes('--')?'--'+key.split('--')[1]:'';
 const parent=w.id.startsWith('CE-AI-')?w.id+suffix:w.id;
 return (answer(parent).split('\n')).some(v=>w.values.includes(v));
}
export function ownerRow(q,key=q.id,number=''){
 const safe=v=>String(v??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
 const hint=q.hint?`<p class="hint" id="h-${key}">${safe(q.hint)}</p>`:'';
 const title=key.includes('--')?(q.repeatTitle||q.title):q.title;
 let control='';const desc=q.hint?`aria-describedby="h-${key}"`:'';
 if(['radio','checkbox'].includes(q.type)){
  control=`<fieldset class="choice-field" data-choice="${key}" data-type="${q.type}" ${desc}><legend class="question">${safe(title)}</legend>${hint}<div class="choices">${q.options.map((v,i)=>`<label class="choice" for="a-${key}-${i}"><input id="a-${key}-${i}" type="${q.type}" name="${key}" value="${safe(v)}"><span>${safe(v)}</span></label>`).join('')}</div><div data-previous="${key}" hidden><label class="label" for="previous-${key}">Previous answer, kept for review</label><textarea id="previous-${key}" rows="2" data-legacy-choice="${key}" maxlength="12000"></textarea><p class="small">Choose an option above to update this answer.</p></div><button type="button" class="link-button no-print" data-clear="${key}">Clear selection</button></fieldset>`;
 }else{
  if(q.type==='tasks')control=`<div data-tasks="${key}"></div><button type="button" class="link-button no-print" data-add-task="${key}">Add another task</button>`;
  else if(q.type==='taskChoice')control=`<select id="a-${key}" data-answer="${key}" ${desc}><option value="">Choose a task</option></select>`;
  else if(q.type==='learningFirst')control=`<div id="a-${key}" data-first-choice role="radiogroup" aria-label="${safe(title)}" class="choices"></div><p data-previous-select="${key}" class="small" hidden></p>`;
  else if(q.type==='select')control=`<select id="a-${key}" data-answer="${key}" ${desc}><option value="">Choose an option</option>${(q.options||[]).map(v=>`<option>${safe(v)}</option>`).join('')}</select><div data-previous-select="${key}" class="small" hidden></div>`;
  else if(q.type==='workflow')control=`<div data-workflow="${key}"></div>`;
  else if(q.type==='short')control=`<input type="text" id="a-${key}" data-answer="${key}" maxlength="12000" placeholder="${safe(q.placeholder||'Your answer')}" ${q.toolNames?'list="known-tools"':''} ${desc}>`;
  else control=`<textarea id="a-${key}" data-answer="${key}" rows="${q.rows||2}" maxlength="12000" placeholder="Your answer" ${desc}></textarea>`;
  control=`<label class="question" for="${q.type==='tasks'?'task-'+key+'-0':q.type==='workflow'?'workflow-example':'a-'+key}">${safe(title)}</label>${q.type==='tasks'?hint:''}${control}${q.type==='tasks'?'':hint}`;
  if(!['taskChoice','tasks','select','learningFirst','workflow'].includes(q.type))control+=`<div class="answer-tools no-print"><button type="button" class="link-button" data-unknown="${key}">I don’t know yet</button></div>`;
 }
 return `<div class="row owner-row" data-row="${key}"><span class="num">${safe(number)}</span><div>${control}<p class="print-answer" data-print="${key}"></p></div></div>`;
}
export const OWNER_STYLE=`
.owner-row{padding:20px 0}.owner-row textarea{min-height:70px;line-height:1.5;padding:10px 12px}.owner-row input[type=text]{max-width:400px;padding:10px 12px}.owner-row .question{font-size:18px}.choice-field{border:0;padding:0;margin:0;min-width:0}.choice-field legend{padding:0;float:left;width:100%}.choice-field legend+*{clear:both}.choices{display:flex;flex-wrap:wrap;gap:8px 22px;max-width:740px}.choice{display:flex;align-items:flex-start;gap:9px;font-size:14px;cursor:pointer;padding:8px 0;min-height:40px}.choice input{width:18px;height:18px;flex-shrink:0;margin:2px 0 0;accent-color:#1a3340}.choice-field .link-button{margin-top:3px}.choice-field[data-type=checkbox] .choices{display:grid;grid-template-columns:1fr 1fr;gap:0 20px}.owner-row select{font:inherit;width:100%;max-width:600px;background:#fff;color:#1a1e23;border:1px solid #c5c8ce;padding:12px;border-radius:2px}.task-entry{display:flex;gap:12px;align-items:center;margin-bottom:10px}.task-entry input[type=text]{max-width:none}.task-entry button{flex-shrink:0}.repeat-head{display:flex;justify-content:space-between;gap:16px;align-items:center}.repeat-head h3{margin:16px 0}.repeat-block{padding-left:20px}.undo-box{margin:14px 0;font-size:14px;padding:12px 0;border-top:1px solid #dedee3}.undo-box button{margin-left:15px}.legacy-record{border-top:1px solid #dedee3;margin:20px 0}.selected-task{font-size:14px;color:#1a3340;margin:18px 0}.owner-row [data-previous] textarea{margin-top:8px}.owner-row .hint{max-width:670px;margin-top:7px;margin-bottom:8px}.section-end{padding:22px 0;border-top:1px solid #dedee3;max-width:650px;font-size:15px}select:focus-visible,summary:focus-visible{outline:3px solid #466d82;outline-offset:3px}
@media(max-width:700px){.choice-field[data-type=checkbox] .choices{grid-template-columns:1fr}.choices{gap:4px 18px}.owner-row{padding:18px 0}.task-entry{gap:8px}.repeat-head{align-items:flex-start}.repeat-block{padding-left:12px}.owner-row .question{font-size:17px}}
@media print{.owner-row .choice-field,.owner-row label,.owner-row .hint,.owner-row select,.owner-row input,.owner-row [data-tasks],.owner-row [data-previous]{display:none}.owner-row .question,.owner-row .choice-field:has(legend){display:block}.owner-row .choice-field>*:not(legend){display:none}.owner-row .print-answer{display:block}.owner-row[hidden]{display:none!important}.owner-row .print-answer{min-height:0}.section-end{font-size:10pt}}
`;
export function ownerRuntime(){
 const $=id=>document.getElementById(id),json=v=>JSON.stringify(v).replace(/</g,'\\u003c').replace(/>/g,'\\u003e').replace(/&/g,'\\u0026');
 let record=JSON.parse($('ce-data').textContent),dirty=false,undo=[];
 const message=(s,error=false)=>{$('status').textContent=s;$('status').classList.toggle('error',error);};
 const grow=el=>{if(el.tagName==='TEXTAREA'&&!el.closest('[hidden]')){el.style.height='auto';el.style.height=Math.max(70,el.scrollHeight+2)+'px';}};
 const getQ=key=>ALLQUESTIONS.find(q=>q.id===key.split('--')[0]);
 const accountQs=QUESTIONS.filter(q=>q.id.startsWith('CE-AI-'));
 const detailIds=['CE-OWNER-49',...Array.from({length:9},(_,i)=>'CE-OWNER-'+(i+18)),'CE-WORK-OTHER','CE-WORK-PROBLEMS'];
 const workflowFields=['name','owner','starts','complete','tools','saved','output','requirements','confirm'];
 const workflowLabels=['What happens?','Who is responsible?','What starts this step?','What shows it is complete?','Which tools are used?','Where is information saved?','What is produced or communicated?','Requirements, deadlines, checks or reported obligations','Who can confirm anything missing?'];
 function valid(input){
  if(input?.kind!==FORM.kind||input.version!==1||![FORM.sourceVersion,...FORM.legacySourceVersions].includes(input.sourceVersion))throw Error('Choose a saved owner form.');
  const str=(v,max=12000)=>{if(typeof v!=='string'||v.length>max)throw Error('A saved answer is missing or too long.');return v;};
  if(typeof input.date!=='string'||!/^\d{4}-\d{2}-\d{2}$/.test(input.date)||(!Number.isFinite(Date.parse(input.date))||new Date(input.date).toISOString().slice(0,10)!==input.date))throw Error('Choose a valid interview date.');
  if(!Array.isArray(input.repeats)||input.repeats.length>60)throw Error('The extra accounts could not be read.');
  const legacy=input.sourceVersion!==FORM.sourceVersion,keys=new Set(ALLQUESTIONS.map(q=>q.id)),repeats=[];
  for(const item of input.repeats){if(item.code!=='CE-AI'||!Number.isInteger(item.number)||item.number<2||item.number>61||repeats.some(x=>x.number===item.number))throw Error('The extra accounts could not be read.');repeats.push({code:'CE-AI',number:item.number});accountQs.forEach(q=>keys.add(q.id+'--'+item.number));}
  const answers={};for(const key of keys)answers[key]=str(input.answers?.[key]??(legacy?'':undefined));
  const legacyAnswers={};const legacyKeys=new Set(FORM.legacyQuestions.map(q=>q.id));
  for(const item of repeats)FORM.legacyQuestions.filter(q=>q.id.startsWith('CE-AI-')).forEach(q=>legacyKeys.add(q.id+'--'+item.number));
  const archive=legacy?input.answers:(input.legacyAnswers||{});
  for(const key of legacyKeys)if(archive[key])legacyAnswers[key]=str(archive[key]);
  const legacyEntries=[];
  const addEntry=(id,title,value,sourceVersion)=>{if(!value)return;const item={id:str(id,160),title:str(title,500),value:str(value),sourceVersion:str(sourceVersion,20)};if(!legacyEntries.some(x=>JSON.stringify(x)===JSON.stringify(item)))legacyEntries.push(item);};
  if(input.legacyEntries){if(!Array.isArray(input.legacyEntries)||input.legacyEntries.length>5000)throw Error('Too many earlier answers.');for(const x of input.legacyEntries)addEntry(x.id,x.title,x.value,x.sourceVersion);}
  for(const [id,value] of Object.entries(input.legacyAnswers||{})){const q=FORM.olderSchemas['0.1'].find(q=>q.id===id.split('--')[0]);addEntry(id,q?.title||id,value,'0.1');}
  if(legacy){for(const [id,value] of Object.entries(input.answers||{})){const q=FORM.olderSchemas[input.sourceVersion].find(q=>q.id===id.split('--')[0]);if(q)addEntry(id,q.title,value,input.sourceVersion);}}
  // Earlier choices stay in their original versioned archive. New handling needs fresh choices.
  if(legacy){answers['CE-PERM-NOTES']='';answers['CE-PERM-RECORD']='';}
  const taskDrafts={};if(input.taskDrafts){if(typeof input.taskDrafts!=='object'||Array.isArray(input.taskDrafts)||Object.keys(input.taskDrafts).length>100)throw Error('The saved task details could not be read.');for(const [name,details] of Object.entries(input.taskDrafts)){str(name);if(!details||typeof details!=='object'||Array.isArray(details))throw Error('The saved task details could not be read.');const clean={};for(const [id,value] of Object.entries(details)){if(!/^CE-(?:OWNER|WORK)-[A-Z0-9-]+$/.test(id))throw Error('The saved task details could not be read.');clean[id]=str(value);}Object.defineProperty(taskDrafts,name,{value:clean,enumerable:true,configurable:true,writable:true});}}
  // Structured workflow input is bounded and checked before any saved copy is created.
  for(const a of [answers,...Object.values(taskDrafts)]){const v=a['CE-OWNER-18'];if(v?.startsWith('{"format":"ce-workflow-1"')){let w;try{w=JSON.parse(v);}catch{throw Error('The saved workflow could not be read.');}if(w.format!=='ce-workflow-1'||!Array.isArray(w.steps)||w.steps.length>30)throw Error('The saved workflow could not be read.');for(const step of w.steps){if(!step||typeof step!=='object'||Array.isArray(step))throw Error('The saved workflow could not be read.');for(const field of workflowFields)str(step[field]??'');}}}
  return {kind:FORM.kind,version:1,sourceVersion:FORM.sourceVersion,business:str(input.business,160),date:input.date,section:Number.isInteger(input.section)&&input.section>=0&&input.section<SECTIONS.length?input.section:0,skipExperience:legacy?input.skipExperience===true:answers['CE-OWNER-05']==='No',repeats,answers,legacyAnswers,legacyEntries,taskDrafts};
 }
 function put(key,value){
  if(key==='CE-OWNER-17'&&value!==record.answers[key]){
   const previous=record.answers[key];record.taskDrafts??={};
   if(previous&&detailIds.some(id=>record.answers[id]?.trim())){
    if(!Object.hasOwn(record.taskDrafts,previous)&&Object.keys(record.taskDrafts).length>=100){message('Save this form and discuss further tasks at the meeting.',true);taskOptions();return;}
    Object.defineProperty(record.taskDrafts,previous,{value:Object.fromEntries(detailIds.map(id=>[id,record.answers[id]||''])),enumerable:true,writable:true,configurable:true});
   }
   const details=Object.hasOwn(record.taskDrafts,value)?record.taskDrafts[value]:{};
   for(const id of detailIds){record.answers[id]=details[id]||'';paintControl(id);}
  }
  record.answers[key]=value;dirty=true;refresh();if(key==='CE-OWNER-17')renderWorkflow();
 }
 function active(key){const q=getQ(key);return q&&ownerActive(q,key,record);}
 function taskOptions(){
  const select=$('a-CE-OWNER-17'),previous=record.answers['CE-OWNER-17'];
  const tasks=[...new Set((record.answers['CE-OWNER-16']||'').split('\n').map(v=>v.trim()).filter(Boolean))];
  const choices=[...tasks,'Choose together at the meeting','Another task'];if(previous&&!choices.includes(previous))choices.push(previous);
  select.replaceChildren(new Option('Choose a workflow',''),...choices.map(v=>new Option(v,v)));select.value=previous;
 }
 function refresh(){
  record.skipExperience=record.answers['CE-OWNER-05']==='No'||(record.skipExperience&&!record.answers['CE-OWNER-05']);
  document.querySelectorAll('[data-row]').forEach(row=>{const key=row.dataset.row;row.hidden=!active(key);const p=row.querySelector('[data-print]');if(p)p.textContent=ownerDisplay(getQ(key),record.answers[key])||'No answer recorded.';});
  const accountsVisible=!record.skipExperience&&['Yes','I’m not sure'].includes(record.answers['CE-OWNER-05']);
  document.querySelector('[data-repeat="CE-AI"]').hidden=!accountsVisible;document.querySelector('[data-repeat-host="CE-AI"]').hidden=!accountsVisible;$('account-help').hidden=!accountsVisible;
  taskOptions();smartPrompts();
  const selected=record.answers['CE-OWNER-17'];$('selected-task').hidden=!selected;$('selected-task').textContent=selected==='Choose together at the meeting'?'We’ll choose a task together at the meeting.':selected==='Another task'?'Workflow to explore: '+(record.answers['CE-OWNER-49']||'add the task below'):'Workflow to explore: '+(selected||'');
  let number=0;document.querySelectorAll('.panel [data-row]').forEach(row=>{if(!row.hidden&&!row.dataset.row.includes('--'))row.querySelector('.num').textContent=String(++number).padStart(2,'0');});
  const n=[...document.querySelectorAll('.panel [data-row]')].filter(el=>!el.hidden&&record.answers[el.dataset.row]?.trim()).length;$('progress').textContent=`${n} answers recorded. Save a draft to continue later.`;
  document.querySelectorAll('.panel:not([hidden]) textarea').forEach(grow);
 }
 function paintControl(key,scope=document){
  const q=getQ(key),value=record.answers[key]||'';
  const choice=[...scope.querySelectorAll('[data-choice]')].find(el=>el.dataset.choice===key);
  if(choice){const values=q.type==='checkbox'?value.split('\n'):[value];choice.querySelectorAll('input').forEach(el=>el.checked=values.includes(el.value));const unmatched=values.filter(v=>v&&!q.options.includes(v));choice.querySelector('[data-clear]').hidden=!value;const prev=choice.querySelector('[data-previous]');prev.hidden=!unmatched.length;prev.querySelector('textarea').value=unmatched.join('\n');}
  else{const el=[...scope.querySelectorAll('[data-answer]')].find(el=>el.dataset.answer===key);if(el){if(el.tagName==='SELECT'&&value&&![...el.options].some(o=>o.value===value))el.add(new Option('Earlier answer: '+value,value));el.value=value;}}
 }
 function renderTasks(){
  const key='CE-OWNER-16',host=document.querySelector('[data-tasks]');host.replaceChildren();
  const values=(record.answers[key]||'').split('\n');
  values.forEach((v,i)=>{const row=document.createElement('div');row.className='task-entry';const el=document.createElement('input');el.type='text';el.id='task-'+key+'-'+i;el.maxLength=12000;el.value=v;el.placeholder='Workflow '+(i+1);el.setAttribute('aria-label','Workflow '+(i+1));const remove=document.createElement('button');remove.type='button';remove.className='link-button no-print';remove.textContent='Remove';remove.setAttribute('aria-label','Remove task '+(i+1));
   el.addEventListener('input',()=>{const list=[...host.querySelectorAll('input')].map(x=>x.value);const value=list.join('\n');if(value.length>12000){el.value=v;message('Keep the task list under 12,000 characters.',true);return;}if(record.answers['CE-OWNER-17']===v&&v!==el.value){record.answers['CE-OWNER-17']=el.value;}v=el.value;put(key,value);});
   remove.addEventListener('click',()=>{const list=[...host.querySelectorAll('input')].map(x=>x.value);const selected=record.answers['CE-OWNER-17']===list[i]?list[i]:'';undo.push({type:'task',index:i,value:list[i],selected});if(selected)put('CE-OWNER-17','');list.splice(i,1);put(key,list.join('\n'));renderTasks();showUndo('Task removed.',host);});row.append(el,remove);host.append(row);});
 }
 function showUndo(text,anchor){if(anchor)anchor.after($('undo-box'));$('undo-box').hidden=false;$('undo-label').textContent=text;$('undo-remove').focus();}
 function canExport(){return record.answers['CE-PERM-NOTES']==='Yes';}
 function smartPrompts(){
  document.body.dataset.notes=canExport()?'yes':'hold';
  const prompts=[];
  if(!canExport())prompts.push('Notes: read Before you start and choose whether written notes may be kept. With No, continue by discussion without saving, printing or sharing answers.');
  if(record.answers['CE-OWNER-15']==='Anyone')prompts.push('Approval: confirm who “Anyone” includes and their limits before implementation.');
  if(record.answers['CE-BACKUP-RECOVERY']&&record.answers['CE-BACKUP-RECOVERY']!=='Recovery has been tested')prompts.push('Backups: ask the named contact to check recovery. Storage or syncing alone is not proof.');
  if(record.answers['CE-OWNER-23']?.includes('Automate suitable steps'))prompts.push('Automation: choose suitable steps after checking information, responsibility and approvals.');
  $('owner-guidance').textContent=prompts.join(' ');
  const names=[...new Set(Object.entries(record.answers).filter(([id])=>/^CE-AI-01(?:--\d+)?$/.test(id)||/^CE-TOOLS-/.test(id)).flatMap(([,v])=>v.split(/[,\n]/)).map(v=>v.trim()).filter(v=>v&&!/know|sure/i.test(v)))];
  const list=$('known-tools');list.replaceChildren(...names.map(v=>new Option(v,v)));
  const choices=(record.answers['CE-OWNER-29']||'').split('\n').filter(v=>v&&v!=='Not sure yet');
  const first=$('a-CE-LEARN-FIRST'),previous=record.answers['CE-LEARN-FIRST']||'',signature=JSON.stringify(choices);
  if(first.dataset.choices!==signature){first.replaceChildren();first.dataset.choices=signature;for(const [i,value] of ['',...choices].entries()){const label=document.createElement('label');label.className='choice';const radio=document.createElement('input');radio.type='radio';radio.id='learn-first-'+i;radio.name='CE-LEARN-FIRST';radio.value=value;radio.addEventListener('change',()=>put('CE-LEARN-FIRST',radio.value));const span=document.createElement('span');span.textContent=value||'No first choice';label.append(radio,span);first.append(label);}}
  first.querySelectorAll('input').forEach(el=>el.checked=el.value===previous);
  const old=first.parentElement.querySelector('[data-previous-select]');old.hidden=!previous||choices.includes(previous);old.textContent=previous?'Earlier first choice: '+previous+'. Select it again above or choose a new first choice.':'';

 }
 function renderWorkflow(){
  const host=document.querySelector('[data-workflow]');host.replaceChildren();
  const raw=record.answers['CE-OWNER-18']||'';let steps=[];try{const w=JSON.parse(raw);if(w.format==='ce-workflow-1')steps=w.steps;}catch{}
  const examples={'Customer job':['Receive enquiry','Prepare and approve quote','Plan and do the work','Check and hand over','Invoice and follow up'],'Product order':['Receive order','Confirm details and price','Prepare or source goods','Check and deliver','Invoice and follow up'],'Professional service':['Discuss needs','Agree scope','Prepare work','Review with customer','Complete and invoice']};
  const select=document.createElement('select');select.id='workflow-example';select.setAttribute('aria-label','Editable workflow example');select.add(new Option('Choose a starting point',''));for(const name of [...Object.keys(examples),'Describe my own'])select.add(new Option(name,name));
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
 function bind(scope){
  scope.querySelectorAll('[data-answer]').forEach(el=>{paintControl(el.dataset.answer,scope);el.addEventListener(el.tagName==='SELECT'?'change':'input',()=>put(el.dataset.answer,el.value));});
  scope.querySelectorAll('[data-choice]').forEach(field=>{const key=field.dataset.choice,q=getQ(key);paintControl(key,scope);
   field.querySelectorAll('input').forEach(el=>el.addEventListener('change',()=>{if(q.type==='checkbox'){
    const inputs=[...field.querySelectorAll('input')];if(el.checked){if(q.exclusive?.includes(el.value))inputs.forEach(x=>{if(x!==el)x.checked=false;});else inputs.forEach(x=>{if(q.exclusive?.includes(x.value))x.checked=false;});}
    put(key,inputs.filter(x=>x.checked).map(x=>x.value).join('\n'));
   }else put(key,el.value);paintControl(key,scope);}));
   field.querySelector('[data-legacy-choice]').addEventListener('input',e=>put(key,e.target.value));
  });
  scope.querySelectorAll('[data-clear]').forEach(b=>b.addEventListener('click',()=>{put(b.dataset.clear,'');paintControl(b.dataset.clear,scope);}));
  scope.querySelectorAll('[data-unknown]').forEach(b=>b.addEventListener('click',()=>{const key=b.dataset.unknown;if(record.answers[key].trim()){message('Your answer is already recorded. Edit it to change it.');return;}put(key,'I don’t know yet');paintControl(key,scope);$('a-'+key).focus();}));
 }
 function repeat(item){
  const block=document.createElement('div');block.className='repeat-block';block.dataset.account=item.number;
  const head=document.createElement('div');head.className='repeat-head';const h=document.createElement('h3');h.textContent='Additional tool or account '+item.number;const remove=document.createElement('button');remove.type='button';remove.className='link-button no-print';remove.textContent='Remove this account';head.append(h,remove);block.append(head);
  for(const q of accountQs){const key=q.id+'--'+item.number;if(record.answers[key]===undefined)record.answers[key]='';block.insertAdjacentHTML('beforeend',ownerRow(q,key));}
  remove.addEventListener('click',()=>{const answers={};accountQs.forEach(q=>{const key=q.id+'--'+item.number;answers[key]=record.answers[key];delete record.answers[key];});undo.push({type:'account',item,index:record.repeats.findIndex(x=>x.number===item.number),answers});record.repeats=record.repeats.filter(x=>x.number!==item.number);block.remove();dirty=true;refresh();showUndo('Extra account removed.',document.querySelector('[data-repeat-host]'));});
  document.querySelector('[data-repeat-host="CE-AI"]').append(block);bind(block);
 }
 function legacy(){
  const host=$('legacy-answers');host.replaceChildren();const entries=record.legacyEntries||[];$('legacy-wrap').hidden=!entries.length;
  for(const item of entries){const title=document.createElement('h3'),p=document.createElement('p');title.textContent=item.title+' (v'+item.sourceVersion+(item.id.includes('--')?', additional account '+item.id.split('--')[1]:'')+')';p.className='original';p.textContent=item.value;host.append(title,p);}
 }
 function show(i,focus=false){record.section=i;document.querySelectorAll('.panel').forEach((el,n)=>el.hidden=n!==i);document.querySelectorAll('[data-section]').forEach(b=>{if(Number(b.dataset.section)===i)b.setAttribute('aria-current','step');else b.removeAttribute('aria-current');});$('previous').disabled=i===0;$('next').hidden=i===SECTIONS.length-1;refresh();if(focus)$('heading-'+i).focus();}
 function restore(){document.querySelector('[data-repeat-host="CE-AI"]').replaceChildren();$('business').value=record.business;$('date').value=record.date;ALLQUESTIONS.forEach(q=>paintControl(q.id));record.repeats.forEach(repeat);renderTasks();renderWorkflow();legacy();show(record.section);}
 function download(html,name){const url=URL.createObjectURL(new Blob([html],{type:'text/html'})),a=document.createElement('a');a.href=url;a.download=name;a.click();setTimeout(()=>URL.revokeObjectURL(url),2000);}
 function snapshot(){if(!canExport())throw Error('Written notes need Yes before saving. With No, continue a discussion without saving answers.');record=valid(record);const clone=document.documentElement.cloneNode(true);clone.querySelector('#ce-data').textContent=json(record);clone.querySelector('[data-repeat-host]').replaceChildren();clone.querySelector('[data-tasks]').replaceChildren();clone.querySelector('[data-workflow]').replaceChildren();clone.querySelector('#legacy-answers').replaceChildren();clone.querySelectorAll('[data-print]').forEach(el=>el.textContent='');clone.querySelectorAll('textarea').forEach(el=>el.textContent='');clone.querySelectorAll('input[type=text],input[type=date]').forEach(el=>el.setAttribute('value',''));clone.querySelectorAll('input[type=radio],input[type=checkbox]').forEach(el=>el.removeAttribute('checked'));clone.querySelector('#preview').removeAttribute('srcdoc');clone.querySelector('#preview-wrap').hidden=true;clone.querySelector('#undo-box').hidden=true;return '<!DOCTYPE html>\n'+clone.outerHTML;}
 document.querySelectorAll('[data-section]').forEach(b=>b.addEventListener('click',()=>show(Number(b.dataset.section),true)));
 $('previous').addEventListener('click',()=>show(Math.max(0,record.section-1),true));$('next').addEventListener('click',()=>show(Math.min(SECTIONS.length-1,record.section+1),true));
 for(const key of ['business','date'])$(key).addEventListener('input',()=>{record[key]=$(key).value;dirty=true;});
 document.querySelector('[data-add-task]').addEventListener('click',()=>{const n=document.querySelectorAll('[data-tasks] input').length;if(n>=60){message('Keep this list to 60 tasks.',true);return;}const value=record.answers['CE-OWNER-16']+'\n';if(value.length>12000){message('Keep the task list under 12,000 characters.',true);return;}put('CE-OWNER-16',value);renderTasks();document.querySelector('[data-tasks] .task-entry:last-child input').focus();});
 document.querySelector('[data-repeat]').addEventListener('click',()=>{const used=record.repeats.map(x=>x.number);const number=Array.from({length:60},(_,i)=>i+2).find(n=>!used.includes(n));if(!number){message('Keep this form to 60 additional accounts.',true);return;}const item={code:'CE-AI',number};record.repeats.push(item);repeat(item);dirty=true;refresh();document.querySelector(`[data-account="${number}"] input`).focus();});
 $('undo-remove').addEventListener('click',()=>{const last=undo.pop();if(!last)return;if(last.type==='account'){if(record.repeats.some(x=>x.number===last.item.number)){last.item.number=Array.from({length:60},(_,i)=>i+2).find(n=>!record.repeats.some(x=>x.number===n));if(!last.item.number){undo.push(last);message('Remove another account before restoring this one.',true);return;}const old=Object.keys(last.answers)[0].split('--')[1];last.answers=Object.fromEntries(Object.entries(last.answers).map(([k,v])=>[k.replace('--'+old,'--'+last.item.number),v]));}record.repeats.splice(last.index,0,last.item);Object.assign(record.answers,last.answers);dirty=true;restore();document.querySelector(`[data-account="${last.item.number}"] input`).focus();}else if(last.type==='workflow'){let w;try{w=JSON.parse(record.answers['CE-OWNER-18']);}catch{w={format:'ce-workflow-1',steps:[]};}if(w.steps.length>=30){undo.push(last);message('Remove a step before restoring this one.',true);return;}w.steps.splice(last.index,0,last.step);if(JSON.stringify(w).length>12000){undo.push(last);message('Shorten the workflow before restoring this step.',true);return;}put('CE-OWNER-18',JSON.stringify(w));renderWorkflow();}else{const list=(record.answers['CE-OWNER-16']||'').split('\n');if(list.length===1&&!list[0])list.pop();list.splice(last.index,0,last.value);put('CE-OWNER-16',list.join('\n'));renderTasks();if(last.selected&&!record.answers['CE-OWNER-17'])put('CE-OWNER-17',last.selected);document.querySelector('[data-tasks] input')?.focus();} $('undo-box').hidden=!undo.length;message('Removed entry restored.');});
 $('save-draft').addEventListener('click',()=>{try{download(snapshot(),'Clarity-Engine-Owner_Discovery-draft.html');dirty=false;message('Draft downloaded. Reopen that saved file to continue.');}catch(e){message(e.message,true);}});
 $('open-draft').addEventListener('change',async e=>{const file=e.target.files[0];if(!file)return;try{if(file.size>12*1024*1024)throw Error('That saved file is too large.');if(dirty&&!confirm('Open another draft and replace unsaved answers? Save this draft first if you need it.'))return;const doc=new DOMParser().parseFromString(await file.text(),'text/html'),data=doc.getElementById('ce-data');if(!data)throw Error('Choose a saved owner form.');const next=valid(JSON.parse(data.textContent));record=next;undo=[];$('undo-box').hidden=true;dirty=false;restore();message('Saved draft opened. Earlier wording and answers, if present, are kept below.');}catch(err){message(err instanceof SyntaxError?'The saved form data could not be read.':err.message||'The draft could not be opened.',true);}finally{e.target.value='';}});
 $('create-review').addEventListener('click',()=>{try{if(!canExport()){message('Written notes need Yes before creating a correction copy.',true);return;}if(!record.business.trim()){message('Add your business name first.',true);$('business').focus();return;}record=valid(record);const html=makeReview(record);download(html,'Clarity-Engine-discovery-review.html');$('preview').srcdoc=html;$('preview-wrap').hidden=false;message('Review copy downloaded. Save a draft to continue editing.');}catch(e){message(e.message,true);}});
 $('print-form').addEventListener('click',()=>{if(canExport())window.print();else message('Written notes need Yes before printing.',true);});let agreementOpen=false,legacyOpen=false;window.addEventListener('beforeprint',()=>{agreementOpen=document.querySelector('.note-agreement').open;legacyOpen=$('legacy-wrap').open;document.querySelector('.note-agreement').open=true;$('legacy-wrap').open=true;});window.addEventListener('afterprint',()=>{document.querySelector('.note-agreement').open=agreementOpen;$('legacy-wrap').open=legacyOpen;});
 document.querySelectorAll('.policy-links a').forEach(a=>a.addEventListener('click',e=>{e.preventDefault();const detail=document.querySelector(a.getAttribute('href'));detail.open=true;detail.querySelector('summary').focus();}));
 record=valid(record);
 window.addEventListener('beforeunload',e=>{if(dirty){e.preventDefault();e.returnValue='';}});bind(document);restore();
}

export function ownerDisplay(q,value){
 if(q?.type!=='workflow'||!value)return value||'';
 try{const w=JSON.parse(value);if(w.format!=='ce-workflow-1')return value;const labels={owner:'Responsible',starts:'Starts when',complete:'Complete when',tools:'Tools',saved:'Saved in',output:'Produced or communicated',requirements:'Reported requirements / checks',confirm:'Confirm missing details with'};return w.steps.map((s,i)=>(i+1)+'. '+(s.name||'Unnamed step')+'\n'+Object.entries(labels).map(([f,l])=>l+': '+(s[f]||'Not known yet')).join('\n')).join('\n\n');}catch{return value;}
}

// Owner-only brand accents. Preserve the existing restrained document layout.
export const OWNER_REVIEW_STYLE=`
body{background:#f0f1ed;color:#17191b}.sheet{background:#fafbf8}.brand img{width:34px;height:36px}.rule{height:2px;background:#17191b}.rule:after{width:48px;height:4px;top:-1px;background:#dfff62;border-radius:0}.primary{background:#17191b;border-color:#17191b}.section-nav button[aria-current=step]{color:#17191b;border-bottom:3px solid #17191b}a{color:#293b44;text-underline-offset:3px}.review-label{font-size:13px;font-weight:600;border-left:3px solid #758c2a;padding-left:12px;margin:16px 0}.handling-review>p{max-width:740px}.policy-links{display:flex;flex-wrap:wrap;gap:8px 24px;font-size:14px}.policy-links a{padding:8px 0}.handling-review details{font-size:14px;border-top:1px solid #dedee3}.handling-review summary{font-weight:500}.handling-review details:target{outline:2px solid #61792a;outline-offset:4px}.workflow-step{margin:22px 0;border-top:1px solid #dedee3;padding:18px 0}.workflow-step input[type=text]{max-width:none}.workflow-step details{margin-top:6px}.workflow-step .label{margin-top:14px}.step-actions{display:flex;gap:22px;flex-wrap:wrap}.workflow-step textarea{min-height:70px}#owner-guidance{font-size:13px;border-left:2px solid #758c2a;padding-left:12px;margin:20px 0;max-width:740px}button,input,select,textarea{max-width:100%}.review-panel .original{overflow-wrap:anywhere}
@media(max-width:700px){.sheet{padding:28px 20px}.owner-row{grid-template-columns:22px minmax(0,1fr);gap:10px}.section-nav{gap:0 16px}.section-nav button{font-size:13px}.brand{font-size:18px}.step-actions{gap:18px}.workflow-step select{font-size:16px}}
@media print{body[data-notes=hold] .panel,body[data-notes=hold] .meta,body[data-notes=hold] #legacy-wrap,body[data-notes=hold] .note-agreement .row{display:none!important}.workflow-step,[data-workflow],#owner-guidance{display:none!important}.policy-links a{font-size:10pt}.handling-review details{display:block}.handling-review details::details-content{content-visibility:visible!important;height:auto!important}.handling-review{font-size:10pt}.review-label{font-size:10pt}.panel h2{margin-top:12px;break-after:avoid}.panel>.kicker,.panel>p.small{break-after:avoid}.owner-row{break-inside:avoid}.owner-row .choice-field legend{float:none;width:auto}[data-row="CE-OWNER-18"]{break-inside:auto}.panel>.kicker{display:none}.sheet{background:white}.handling-review details{break-inside:avoid}.owner-row .print-answer{white-space:pre-wrap} .owner-row .question{font-size:12pt}.handling-review p{font-size:10pt}}
`;

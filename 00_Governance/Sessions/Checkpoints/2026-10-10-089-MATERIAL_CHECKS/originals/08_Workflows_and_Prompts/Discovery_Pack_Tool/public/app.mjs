import {parseForm,combine,processingData,readable,MAX_FILE} from './importer.mjs';
import {renderDocuments,layoutPreview} from './pack.mjs';
const $=id=>document.getElementById(id);let state=null,config=null,docs=[],urls=[],css='',busy=false;
const message=(value,error=false)=>{const target=$(error?'error':'status');target.textContent=value;target.hidden=false;if(!error)$('error').hidden=true;else target.focus();};
const node=(tag,value,className)=>{const n=document.createElement(tag);if(value!==undefined)n.textContent=value;if(className)n.className=className;return n;};
function stage(n){document.querySelectorAll('.stages li').forEach((li,i)=>{li.removeAttribute('aria-current');if(i===n-1)li.setAttribute('aria-current','step');});const section=$(['load','check','generate','review'][n-1]);section.hidden=false;section.querySelector('h2')?.focus();section.scrollIntoView({block:'start',behavior:'instant'});}
function invalidate(){
 $('permission').checked=false;$('generate').hidden=true;$('review').hidden=true;$('reviewed').checked=false;
 urls.forEach(URL.revokeObjectURL);urls=[];docs=[];$('downloads').replaceChildren();$('preview').removeAttribute('src');
}
function counts(){const missing=state.rows.filter(r=>!r.value.trim()).length,issues=state.rows.filter(r=>!r.resolved).length; $('counts').textContent=`${state.rows.filter(r=>r.include&&r.value.trim()).length} answers selected. ${missing} answers left blank, including conditional questions. ${issues} corrections or differences need a decision. Missing answers can stay blank.`;}
function applyFilter(){const f=$('filter').value;document.querySelectorAll('.answer-row').forEach(el=>{const r=state.rows.find(r=>r.key===el.dataset.key);el.hidden=f==='recorded'?!r.value.trim()&&!r.variants.some(v=>v.original||v.correction):f==='issues'?r.resolved:f==='missing'?!!r.value.trim():f==='selected'?!r.include:false;});}
function display(){
 $('business').value=state.business;
 $('detected').replaceChildren(...state.files.map((f,i)=>node('p',`F${i+1}: ${f.name} · Owner form v${f.version} · ${f.type} · Interview ${f.date}`)));
 const host=$('answers');host.replaceChildren();
 for(const [i,r] of state.rows.entries()){
  const row=node('div',undefined,'answer-row');row.dataset.key=r.key;row.append(node('small',r.section),node('h3',r.title));
  const details=document.createElement('details');details.open=!r.resolved;details.append(node('summary','Original answers and correction notes'));
  for(const v of r.variants){details.append(node('p',v.file+' · '+v.source,'small'),node('p',readable(v.original)||'No answer recorded.','original'));if(v.correction)details.append(node('p','Correction or addition: '+v.correction,'issue'));}
  row.append(details);
  const label=node('label','Answer to use');label.htmlFor='answer-'+i;const input=node('textarea');input.id=label.htmlFor;input.value=r.value;input.maxLength=12000;
  input.addEventListener('input',()=>{r.value=input.value;if(r.variants.some(v=>v.correction)||new Set(r.variants.map(v=>v.original)).size>1){r.resolved=false;resolve.checked=false;}invalidate();counts();});
  const includeLabel=node('label',undefined,'choice'),include=node('input');include.type='checkbox';include.checked=r.include;include.addEventListener('change',()=>{r.include=include.checked;invalidate();counts();});includeLabel.append(include,node('span','Use in pack'));
  const resolveLabel=node('label',undefined,'choice'),resolve=node('input');resolve.type='checkbox';resolve.checked=r.resolved;resolve.addEventListener('change',()=>{r.resolved=resolve.checked;invalidate();counts();});resolveLabel.hidden=r.resolved&&!r.variants.some(v=>v.correction)&&new Set(r.variants.map(v=>v.original)).size===1;resolveLabel.append(resolve,node('span','I have checked the originals and any corrections. This is the answer to use, or I have left it out.'));
  row.append(label,input,includeLabel,resolveLabel);host.append(row);
 }
 const prior=$('earlier');prior.replaceChildren(...state.files.flatMap(f=>f.context.flatMap(c=>[node('h3',c.title),node('p',c.value,'original')])));counts();applyFilter();
}
$('files').addEventListener('change',async e=>{
 const files=[...e.target.files];if(!files.length||busy)return;message('Reading saved answer fields locally…');
 try{
  if(files.length>2||files.some(f=>f.size>MAX_FILE))throw Error('Choose up to two owner HTML files, 12 MB each.');
  const next=[];for(const f of files){const parsed=parseForm(await f.text(),f.name,schema);parsed.sha256=[...new Uint8Array(await crypto.subtle.digest('SHA-256',await f.arrayBuffer()))].map(x=>x.toString(16).padStart(2,'0')).join('');next.push(parsed);}
  const candidate=combine(next);if(state&&!confirm('Replace the loaded work? Download the background record first if you need to keep it.')){message('Your current answers are kept.');return;}
  state=candidate;invalidate();display();stage(2);message('Owner answers loaded. Check corrections and differences before continuing.');
 }catch(err){message(err.message,true);}finally{e.target.value='';}
});
$('business').addEventListener('input',e=>{state.business=e.target.value;invalidate();});$('filter').addEventListener('change',applyFilter);
let schema;
function notesAllowed(){return state.files.every(f=>f.rows.find(r=>r.key==='CE-PERM-NOTES')?.original==='Yes');}
$('to-generate').addEventListener('click',()=>{
 try{const data=processingData(state);if(!data.answers.length)throw Error('Select at least one necessary answer.');if(!notesAllowed())throw Error('The original notes choice is No or absent. Hold processing and obtain a fresh permission record.');
 $('payload').textContent=JSON.stringify(data,null,2);$('service').textContent=`AI service: ${config.service}. Model: ${config.model}. ${config.reason}`;$('run').disabled=!config.ready;stage(3);message('Check the selected information and processing permission.');
 }catch(e){message(e.message,true);}
});
function provenance(){return {files:state.files.map((f,i)=>({id:'F'+(i+1),name:f.name,sha256:f.sha256,type:f.type,version:f.version,reviewer:f.reviewer,acknowledgedAt:f.acknowledgedAt})),rows:state.rows.map(r=>({question:r.key,title:r.title,originals:r.variants,answerUsed:r.value,included:r.include,resolved:r.resolved})),earlierRecords:state.files.flatMap(f=>f.context)};}
function showPack(pack,data,meta){
 urls.forEach(URL.revokeObjectURL);urls=[];docs=renderDocuments(pack,data,{...meta,date:new Intl.DateTimeFormat('en-NZ',{timeZone:'Pacific/Auckland',day:'numeric',month:'long',year:'numeric'}).format(new Date()),id:crypto.randomUUID(),provenance:provenance()},css);
 const background=URL.createObjectURL(new Blob([docs.at(-1).html],{type:'text/html'}));urls.push(background);
 const host=$('downloads');host.replaceChildren();$('reviewed').checked=false;
 for(const d of docs){
  const row=node('div'),preview=node('button','Preview'),download=node('button','Download HTML'),txt=node('button','Download text');preview.type=download.type=txt.type='button';preview.className=download.className=txt.className='secondary';download.dataset.download='';txt.dataset.download='';download.disabled=txt.disabled=true;
  preview.addEventListener('click',()=>{const url=URL.createObjectURL(new Blob([d.html.replaceAll('href="06-background.html"','href="'+background+'"')],{type:'text/html'}));urls.push(url);$('preview').src=url;});
  download.addEventListener('click',()=>save(d.html,d.name,'text/html'));
  txt.addEventListener('click',()=>{const doc=new DOMParser().parseFromString(d.html,'text/html');save([...doc.querySelectorAll('header,h1,h2,h3,p,li,footer,pre')].map(el=>el.textContent.trim()).join('\n\n')+'\n\nBackground record: 06-background.html\n',d.name.replace('.html','.txt'),'text/plain');});row.append(node('h3',d.title),preview,download,txt);host.append(row);
 }
 $('result-mode').textContent=meta.mode+' · All documents Draft v0.1.';stage(4);host.querySelector('button').click();message('Draft pack ready to review. Save the background record with the documents.');
}
function save(content,name,type){const url=URL.createObjectURL(new Blob([content],{type}));const a=node('a');a.href=url;a.download=name;a.click();setTimeout(()=>URL.revokeObjectURL(url),2000);}
$('reviewed').addEventListener('change',e=>document.querySelectorAll('[data-download]').forEach(b=>b.disabled=!e.target.checked));
$('layout').addEventListener('click',()=>{try{const data=processingData(state);showPack(layoutPreview(data),data,{mode:'Local layout preview only. No AI analysis or tailored recommendations',service:'Local layout renderer',model:'None'});}catch(e){message(e.message,true);}});
$('run').addEventListener('click',async()=>{
 if(busy)return;
 try{
  if(!$('fictional').checked||!$('permission').checked||!$('person').value.trim())throw Error('Confirm fictional records, your name and permission for the named AI service.');
  if(!notesAllowed())throw Error('Notes permission is absent or refused. Hold processing.');
  const data=processingData(state);busy=true;$('load').inert=$('check').inert=true;$('generate').querySelector('fieldset').inert=true;$('run').disabled=true;$('layout').disabled=true;
  message('Sending the selected answers to '+config.service+'. Drafting five coordinated documents…');
  const response=await fetch('/api/generate',{method:'POST',headers:{'Content-Type':'application/json','X-CE-Token':config.token},body:JSON.stringify({data,confirmation:{allowed:true,fictional:true,person:$('person').value.trim(),service:config.service,model:config.model}})});
  const result=await response.json();if(!response.ok)throw Error(result.error||'Generation failed. Your answers are kept.');
  showPack(result.pack,data,{mode:'AI-generated draft. Content needs human review',service:config.service,model:config.model,confirmation:$('person').value.trim()+': explicit confirmation for '+config.service+' / '+config.model+' at '+new Date().toISOString()});
 }catch(e){message(e.message||'The connection failed. Your answers are kept. Check the connection before retrying.',true);}finally{busy=false;$('load').inert=$('check').inert=false;$('generate').querySelector('fieldset').inert=false;$('run').disabled=!config?.ready;$('layout').disabled=false;$('permission').checked=false;}
});
window.addEventListener('beforeunload',e=>{if(state){e.preventDefault();e.returnValue='';}});
try{[schema,config,css]=await Promise.all([fetch('/questions.json').then(r=>r.json()),fetch('/api/config').then(r=>r.json()),fetch('/document.css').then(r=>r.text())]);message('Ready to load an owner form. '+config.reason);}catch{message('The local tool could not load. Start the local server and reopen its 127.0.0.1 address.',true);$('files').disabled=true;}

import {readFile,writeFile,mkdir} from 'node:fs/promises';
import {STYLE,ESC,JSON_SAFE} from '../Interview_Test/core.mjs';
import {ownerActive,ownerRow,ownerRuntime,OWNER_STYLE,ownerDisplay,OWNER_REVIEW_STYLE} from './owner-ui.mjs';
import {HANDLING_HTML} from './owner-handling.mjs';
const root=new URL('../../../',import.meta.url);
const source=await readFile(new URL('02_Discovery/CE-005_SHARED_ASSESSMENT_RECORD.md',root),'utf8');
let logo='data:image/png;base64,'+(await readFile(new URL('02_Discovery/Client-facing/Interview_Test/brand.png',root))).toString('base64');
const plain=s=>s.replace(/\[([^\]]+)\]\([^)]+\)/g,'$1').replace(/\*\*/g,'').replace(/<!--.*?-->/g,'').trim();
let sections=source.split(/^## /m).slice(1).map((block,index)=>{
 const lines=block.split('\n');const title=lines.shift().replace(/^\d+\. /,'');
 const chunks=lines.join('\n').split(/<!-- (CE-Q\d+-\d+) -->/);
 const questions=[];
 for(let i=1;i<chunks.length;i+=2){
  const id=chunks[i],body=chunks[i+1],match=body.match(/\*\*([^*]+)\*\*/);
  if(!match)throw Error('Missing question '+id);
  const [before,after='']=body.split('Answer: [Type here.]');
  questions.push({id,title:plain(match[1]),hint:plain(before.slice(before.indexOf(match[0])+match[0].length)),after:after.trim()});
 }
 return {index,title,intro:chunks[0].trim(),questions};
});
if(sections.flatMap(s=>s.questions).length!==137)throw Error('Expected all 137 source questions');
const background=await readFile(new URL('02_Discovery/CE-005_ASSESSMENT_BACKGROUND.md',root),'utf8');
const setupTable=background.split('## 3. Checking the setup')[1].split('## 4.')[0];
const setupQuestions=[...setupTable.matchAll(/^\| (.+\?) \| \[Answer[^\n]*$/gm)].map((m,i)=>({id:'CE-SETUP-'+String(i+1).padStart(2,'0'),title:m[1],hint:"Yes / no / I don't know yet / does not apply, with a reason. Your facilitator will help check anything unclear. No sign-in or setting change is needed just to answer.",after:''}));
if(setupQuestions.length!==14)throw Error('Expected all 14 linked setup checks');
sections[0].questions.at(-1).after+='\n\n### Setup checks\n\nLook at what is already in place. An answer is a starting point, not proof that a protection works. Unknowns need follow-up before the affected activity begins.';
sections[0].questions.push(...setupQuestions);
let questions=sections.flatMap(s=>s.questions);
let repeatGroups=[
 {code:'CE-Q03',title:'Another tool',from:2,to:6},
 {code:'CE-Q05',title:'Another product or service',from:2,to:11},
 {code:'CE-Q06',title:'Another writing audience',from:1,to:5},
 {code:'CE-Q08',title:'Another document',from:2,to:18},
 {code:'CE-Q10',title:'Another work step',from:5,to:14},
 {code:'CE-Q13',title:'Another person or task',from:1,to:4},
];
const variant=process.argv[2]||'full';
if(!['full','owner','staff'].includes(variant))throw Error('Choose full, owner or staff.');
const FORM=variant==='full'?{kind:'ce-full-discovery',sourceVersion:'0.7',legacySourceVersion:'0.6',label:'Full discovery',version:'0.3',folder:'Full_Discovery',title:'Your business and AI',audience:'For business owners and IT managers',intro:'Tell us about your business, the AI tools you use and the work you’d like to make easier. Fill this in yourself or during your meeting. “I don’t know” is fine.',agreement:[],skip:{answerId:'CE-Q01-06',ids:['CE-Q01-07','CE-Q01-08','CE-Q01-09','CE-Q01-10']}}:JSON.parse(await readFile(new URL(variant+'-questions.json',import.meta.url),'utf8'));
if(variant!=='full'){sections=FORM.sections;repeatGroups=FORM.repeatGroups;questions=sections.flatMap(s=>s.questions);}
FORM.handlingHtml=HANDLING_HTML;
if(variant==='owner'){logo='data:image/png;base64,'+(await readFile(new URL('Clarity_Engine_Transfer/01_Brand_Sources/Logomark_Black_MASTER.png',root))).toString('base64');}
const AGREEMENT=FORM.agreement;
const ALLQUESTIONS=[...AGREEMENT,...questions];
function prose(md){return md.split(/\n\n+/).map(p=>{
 p=p.trim();if(!p)return '';
 if(p.startsWith('### '))return `<h3>${ESC(plain(p.slice(4)))}</h3>`;
 if(p.startsWith('**Master content approval'))return '';
 return `<p class="small">${ESC(plain(p)).replace(/\n/g,'<br>')}</p>`;
}).join('');}
function row(q,key=q.id,label='') {if(variant==='owner')return ownerRow(q,key,String(questions.findIndex(x=>x.id===q.id)+1).padStart(2,'0'));return `<div class="row" data-row="${ESC(key)}"><span class="num">${String(questions.findIndex(x=>x.id===q.id)+1).padStart(2,'0')}</span><div><label class="question" for="a-${ESC(key)}">${ESC(q.title)}</label>${q.hint?`<p class="hint" id="h-${ESC(key)}">${ESC(q.hint).replace(/\n/g,'<br>')}</p>`:''}<textarea id="a-${ESC(key)}" data-answer="${ESC(key)}" maxlength="12000" ${q.hint?`aria-describedby="h-${ESC(key)}"`:''} placeholder="Your answer"></textarea>${['CE-STAFF-01','CE-NOTES-01'].includes(q.id)?'':`<div class="answer-tools no-print"><button type="button" class="link-button" data-unknown="${ESC(key)}">I don't know yet</button><button type="button" class="link-button" data-na="${ESC(key)}">Not applicable</button></div>`}</div></div>`;}
const panels=sections.map(s=>`<section class="panel" id="section-${s.index}" ${s.index?'hidden':''} aria-labelledby="heading-${s.index}"><span class="kicker">Section ${s.index+1} of ${sections.length}</span><h2 id="heading-${s.index}" tabindex="-1">${ESC(s.title)}</h2>${prose(s.intro)}${s.questions.map(q=>{
 const repeat=repeatGroups.find(g=>q.id===(g.anchor||`${g.code}-${String(g.to).padStart(2,'0')}`));
 return row(q)+(variant==='owner'&&q.id==='CE-OWNER-17'?'<p id="selected-task" class="selected-task" hidden></p>':'')+(q.id===FORM.skip.answerId&&variant!=='owner'?'<p class="small no-print"><button type="button" class="link-button" id="skip-experience">I don’t use AI. Skip these questions.</button><button type="button" class="link-button" id="show-experience" hidden>Show experience questions again</button></p>':'')+(repeat?`${variant==='owner'?`<p class="small no-print" id="account-help">${ESC(repeat.help)}</p>`:''}<div data-repeat-host="${repeat.code}"></div><button type="button" class="secondary add-repeat no-print" data-repeat="${repeat.code}">${variant==='owner'?'Add another AI tool or separate account':repeat.title==='AI account'?'Add another AI account':'Add '+repeat.title.toLowerCase()}</button>`:'')+prose(q.after);
}).join('')}${s.after?`<p class="section-end">${ESC(s.after)}</p>`:''}</section>`).join('');
const data={kind:FORM.kind,version:1,sourceVersion:FORM.sourceVersion,business:'',date:variant==='owner'?'2026-10-10':'2026-10-09',section:0,skipExperience:false,repeats:[],answers:Object.fromEntries(ALLQUESTIONS.map(q=>[q.id,'']))};
const extraStyle=(variant==='owner'?OWNER_STYLE:'')+`.policy-links{display:flex;gap:22px}.policy-links a{font-size:14px}.handling-review{max-width:700px}.handling-review details{border-top:1px solid #dedee3}summary{cursor:pointer;font-weight:500;padding:12px 0}.note-agreement{border-top:1px solid #dedee3;border-bottom:1px solid #dedee3;margin:20px 0}.note-agreement.num{visibility:hidden}.note-agreement.row{padding:16px 0}h3{font-size:17px;font-weight:600;margin:34px 0 12px}.panel h2{font-size:29px;margin:12px 0 18px;letter-spacing:-.7px}.section-nav{display:flex;flex-wrap:wrap;gap:0 22px;border-top:1px solid #dedee3;border-bottom:1px solid #dedee3;margin:28px 0 32px;padding:8px 0}.section-nav button{border:0;border-bottom:2px solid transparent;background:none;padding:10px 0;font-size:13px;color:#515154}.section-nav button[aria-current=step]{color:#1a3340;border-bottom-color:#1a3340;font-weight:600}.answer-tools{display:flex;gap:20px}.answer-tools button{padding:8px 0}.panel{scroll-margin-top:20px}.add-repeat{margin:12px 0 24px}.repeat-block{border-left:2px solid #a8b5bf;padding-left:18px;margin:20px 0}.section-actions{display:flex;justify-content:space-between;gap:20px;border-top:1px solid #dedee3;padding-top:24px;margin-top:28px}.save-actions{margin-top:30px}.progress{font-size:12px;color:#515154;margin-bottom:18px}textarea{overflow:hidden}.print-answer{display:none;white-space:pre-wrap;overflow-wrap:anywhere}.review-panel{border-top:1px solid #dedee3;padding-top:28px}.review-panel h2{font-size:27px}#preview{width:100%;height:1000px;border:1px solid #dedee3}.no-js{padding:15px;background:#edf5fa}@media(max-width:700px){.section-nav{gap:0 16px}.section-nav button{font-size:12px}.section-actions button{flex:1}.panel h2{font-size:25px}.repeat-block{padding-left:10px}}@media print{.handling-review details{display:block}.handling-review details::details-content{content-visibility:visible!important;height:auto!important}.panel[hidden]{display:block!important}.no-print{display:none!important}textarea{display:none}.print-answer{display:block;border-left:1px solid #c5c8ce;padding-left:12px;min-height:12mm}.section-nav{display:none}.panel{break-before:page}.panel:first-of-type{break-before:auto}.panel h2{font-size:20pt}.review-panel{break-before:page}.row{break-inside:auto}}
`;
const cssStyle=(STYLE+extraStyle+(variant==='owner'?OWNER_REVIEW_STYLE:'')).replaceAll('@media(max-width:700px)','@media screen and (max-width:700px)')+'\n@media print{html,body,.sheet{background:#fff!important}.review-row,.footer,.section-end{break-inside:avoid}.review-row.long-answer{break-inside:auto}.review-panel h2{break-after:avoid}}';
function runtime(){
 const $=id=>document.getElementById(id),safe=v=>String(v??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
 const json=v=>JSON.stringify(v).replace(/</g,'\\u003c').replace(/>/g,'\\u003e').replace(/&/g,'\\u0026');
 const grow=el=>{if(!el.closest('[hidden]')){el.style.height='auto';el.style.height=Math.max(110,el.scrollHeight+2)+'px';}};
 let record=JSON.parse($('ce-data').textContent),dirty=false;
 const message=(text,error=false)=>{$('status').textContent=text;$('status').classList.toggle('error',error);};
 function valid(input){
 if(input?.kind!==FORM.kind||input.version!==1||![FORM.sourceVersion,FORM.legacySourceVersion].filter(Boolean).includes(input.sourceVersion))throw Error('Choose a saved form of this type.');
 const text=(v,max)=>{if(typeof v!=='string'||v.length>max)throw Error('The saved file has a missing or oversized answer.');return v;};
 if(!/^\d{4}-\d{2}-\d{2}$/.test(input.date))throw Error('Choose a valid interview date.');
 if(!Array.isArray(input.repeats)||input.repeats.length>60)throw Error('The repeated items could not be read.');
 const repeats=[],keys=new Set(ALLQUESTIONS.map(q=>q.id));
 for(const item of input.repeats){
 const group=GROUPS.find(g=>g.code===item.code);
 if(!group||!Number.isInteger(item.number)||item.number<2||item.number>61||repeats.some(x=>x.code===item.code&&x.number===item.number))throw Error('The repeated items could not be read.');
 repeats.push({code:item.code,number:item.number});
 QUESTIONS.filter(q=>q.id.startsWith(group.code+'-')&&Number(q.id.slice(-2))>=group.from&&Number(q.id.slice(-2))<=group.to).forEach(q=>keys.add(q.id+'--'+item.number));
 }
 const answers={};for(const key of keys)answers[key]=text(input.answers?.[key]??(input.sourceVersion===FORM.legacySourceVersion?'':undefined),12000);
 return {kind:input.kind,version:1,sourceVersion:FORM.sourceVersion,business:text(input.business,160),date:input.date,section:Number.isInteger(input.section)&&input.section>=0&&input.section<SECTIONS.length?input.section:0,skipExperience:input.skipExperience===true,repeats,answers};
 }
 function refresh(){
  const entered=Object.values(record.answers).filter(v=>v.trim()).length;
 $('progress').textContent=`${entered} answers recorded. You can save and continue later.`;
 FORM.skip.ids.forEach(id=>{document.querySelector(`[data-row="${id}"]`).hidden=record.skipExperience;});
 document.querySelectorAll('[data-repeat]').forEach(b=>{if(b.dataset.repeat==='CE-AI'){b.hidden=record.skipExperience;document.querySelector('[data-repeat-host="CE-AI"]').hidden=record.skipExperience;}});
 $('show-experience').hidden=!record.skipExperience;$('skip-experience').hidden=record.skipExperience;
 }
 function show(index,focus=false){
 record.section=index;document.querySelectorAll('.panel').forEach((el,i)=>{el.hidden=i!==index;});
 document.querySelectorAll('[data-section]').forEach(el=>{if(Number(el.dataset.section)===index)el.setAttribute('aria-current','step');else el.removeAttribute('aria-current');});
 $('previous').disabled=index===0;$('next').hidden=index===SECTIONS.length-1;
 $('next').textContent='Next section';document.querySelectorAll('.panel:not([hidden]) textarea').forEach(grow);
 if(focus)$('heading-'+index).focus();
 }
 function bind(scope){
 scope.querySelectorAll('[data-answer]').forEach(el=>{
 el.value=record.answers[el.dataset.answer]||'';
 const printed=document.createElement('p');printed.className='print-answer';printed.textContent=el.value||'No answer recorded.';el.after(printed);
 el.addEventListener('input',()=>{record.answers[el.dataset.answer]=el.value;printed.textContent=el.value||'No answer recorded.';dirty=true;grow(el);refresh();});grow(el);
 });
 for(const [attr,value] of [['unknown',"I don't know yet"],['na','Not applicable']])scope.querySelectorAll('[data-'+attr+']').forEach(b=>b.addEventListener('click',()=>{
 const el=$('a-'+b.dataset[attr]);if(el.value.trim()&&el.value!==value){message('Your answer is already recorded. Edit the field if you want to change it.');return;}
 el.value=value;el.dispatchEvent(new Event('input',{bubbles:true}));el.focus();
 }));
 }
 function repeat(item){
 const group=GROUPS.find(g=>g.code===item.code),block=document.createElement('div');block.className='repeat-block';
 const h=document.createElement('h3');h.textContent=group.title+' '+item.number;block.append(h);
 const selected=QUESTIONS.filter(q=>q.id.startsWith(group.code+'-')&&Number(q.id.slice(-2))>=group.from&&Number(q.id.slice(-2))<=group.to);
 for(const q of selected){const key=q.id+'--'+item.number;const row=document.createElement('div');row.className='row';row.dataset.row=key;
 row.innerHTML=`<span class="num">${item.number}</span><div><label class="question" for="a-${key}">${safe(q.title)}</label><p class="hint" id="h-${key}">${safe(q.hint)}</p><textarea id="a-${key}" data-answer="${key}" aria-describedby="h-${key}" maxlength="12000" placeholder="Your answer"></textarea><div class="answer-tools no-print"><button type="button" class="link-button" data-unknown="${key}">I don't know yet</button><button type="button" class="link-button" data-na="${key}">Not applicable</button></div></div>`;block.append(row);if(record.answers[key]===undefined)record.answers[key]='';}
 document.querySelector(`[data-repeat-host="${item.code}"]`).append(block);bind(block);
 }
 function restore(){
 document.querySelectorAll('[data-repeat-host]').forEach(h=>h.replaceChildren());
 $('business').value=record.business;$('date').value=record.date;
 document.querySelectorAll('[data-answer]').forEach(el=>{el.value=record.answers[el.dataset.answer]||'';el.nextElementSibling.textContent=el.value||'No answer recorded.';});
 record.repeats.forEach(repeat);refresh();show(record.section);
 }
 function download(html,name){const url=URL.createObjectURL(new Blob([html],{type:'text/html'}));const a=document.createElement('a');a.href=url;a.download=name;document.body.append(a);a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(url),2000);}
 function snapshot(){record=valid(record);const clone=document.documentElement.cloneNode(true);clone.querySelector('#ce-data').textContent=json(record);
 clone.querySelectorAll('[data-repeat-host]').forEach(h=>h.replaceChildren());clone.querySelectorAll('.print-answer').forEach(el=>el.remove());
 clone.querySelector('#business').setAttribute('value','');clone.querySelector('#date').setAttribute('value','');clone.querySelectorAll('[data-answer]').forEach(el=>{el.textContent='';});
 clone.querySelector('#preview').removeAttribute('srcdoc');clone.querySelector('#preview-wrap').setAttribute('hidden','');return '<!DOCTYPE html>\n'+clone.outerHTML;}
 document.querySelectorAll('[data-section]').forEach(b=>b.addEventListener('click',()=>show(Number(b.dataset.section),true)));
 $('previous').addEventListener('click',()=>show(Math.max(0,record.section-1),true));$('next').addEventListener('click',()=>show(Math.min(SECTIONS.length-1,record.section+1),true));
 for(const key of ['business','date'])$(key).addEventListener('input',()=>{record[key]=$(key).value;dirty=true;});
 $('skip-experience').addEventListener('click',()=>{record.skipExperience=true;record.answers[FORM.skip.answerId]='No';$('a-'+FORM.skip.answerId).value='No';$('a-'+FORM.skip.answerId).dispatchEvent(new Event('input',{bubbles:true}));dirty=true;refresh();$('show-experience').focus();});
 $('show-experience').addEventListener('click',()=>{record.skipExperience=false;dirty=true;refresh();document.querySelectorAll('.panel:not([hidden]) textarea').forEach(grow);});
 document.querySelectorAll('[data-repeat]').forEach(b=>b.addEventListener('click',()=>{if(record.repeats.length>=60){message('Save this form and arrange any further detail with your facilitator.',true);return;}
 const code=b.dataset.repeat,number=Math.max(1,...record.repeats.filter(x=>x.code===code).map(x=>x.number))+1,item={code,number};record.repeats.push(item);repeat(item);dirty=true;refresh();}));
 $('save-draft').addEventListener('click',()=>{try{download(snapshot(),'Clarity-Engine-'+FORM.folder+'-draft.html');dirty=false;message('Draft downloaded. Reopen that saved file to continue.');}catch(e){message(e.message,true);}});
 $('open-draft').addEventListener('change',async e=>{const file=e.target.files[0];if(!file)return;try{
 if(file.size>12*1024*1024)throw Error('That saved file is too large.');
 if(dirty&&!confirm('Open another draft and replace unsaved answers? Save this draft first if you need it.'))return;
 const doc=new DOMParser().parseFromString(await file.text(),'text/html'),data=doc.getElementById('ce-data');if(!data)throw Error('Choose a saved copy of this form.');
 const next=valid(JSON.parse(data.textContent));record=next;dirty=false;restore();message('Saved copy opened.');
 }catch(err){message(err.message||'The draft could not be opened.',true);}finally{e.target.value='';}});
 $('create-review').addEventListener('click',()=>{try{if(!record.business.trim()){message('Add your business name first.',true);$('business').focus();return;}
 record=valid(record);const html=makeReview(record);download(html,'Clarity-Engine-'+record.business.replace(/[^a-z0-9]+/gi,'-').slice(0,60)+'-discovery-review.html');
 $('preview').srcdoc=html;$('preview-wrap').hidden=false;$('preview-wrap').scrollIntoView({behavior:'smooth'});message('Review copy downloaded. Your answers are still here. Save a copy to continue editing them.');
 }catch(e){message(e.message,true);}});
 let detailsOpen=false;window.addEventListener('beforeprint',()=>{const d=document.querySelector('.note-agreement');detailsOpen=d.open;d.open=true;});window.addEventListener('afterprint',()=>{document.querySelector('.note-agreement').open=detailsOpen;});
 $('print-form').addEventListener('click',()=>window.print());
 window.addEventListener('beforeunload',e=>{if(dirty){e.preventDefault();e.returnValue='';}});
 bind(document);restore();
}
function reviewRuntime(){
 const record=JSON.parse(document.getElementById('ce-review-data').textContent),status=document.getElementById('save-status');let dirty=false;
 const grow=el=>{el.style.height='auto';el.style.height=Math.max(110,el.scrollHeight+2)+'px';};
 const invalidate=()=>{record.acknowledgedAt='';document.getElementById('acknowledge').checked=false;dirty=true;status.textContent='Changes are ready to save.';};
 document.querySelectorAll('[data-note]').forEach(el=>{el.value=record.notes[el.dataset.note]||'';grow(el);el.addEventListener('input',()=>{record.notes[el.dataset.note]=el.value;el.parentElement.querySelector('.note-print').textContent=el.value||'No changes noted.';grow(el);invalidate();});});
 document.querySelectorAll('.policy-links a').forEach(a=>a.addEventListener('click',e=>{e.preventDefault();const detail=document.querySelector(a.getAttribute('href'));detail.open=true;detail.querySelector('summary').focus();}));
 const reviewer=document.getElementById('reviewer');reviewer.value=record.reviewer||'';reviewer.addEventListener('input',()=>{record.reviewer=reviewer.value;invalidate();});
 document.getElementById('acknowledge').checked=!!record.acknowledgedAt;
 document.getElementById('acknowledge').addEventListener('change',e=>{if(e.target.checked&&!record.reviewer.trim()){e.target.checked=false;status.textContent='Add your name before confirming your review.';return;}record.acknowledgedAt=e.target.checked?new Date().toISOString():'';dirty=true;});
 document.getElementById('save-review').addEventListener('click',()=>{
 const clone=document.documentElement.cloneNode(true);clone.querySelector('#ce-review-data').textContent=JSON.stringify(record).replace(/</g,'\\u003c').replace(/>/g,'\\u003e').replace(/&/g,'\\u0026');
 clone.querySelectorAll('[data-note]').forEach(el=>{el.textContent=record.notes[el.dataset.note]||'';});clone.querySelector('#reviewer').setAttribute('value',record.reviewer);
 const ack=clone.querySelector('#acknowledge');if(record.acknowledgedAt)ack.setAttribute('checked','');else ack.removeAttribute('checked');
 const url=URL.createObjectURL(new Blob(['<!DOCTYPE html>\n'+clone.outerHTML],{type:'text/html'}));const a=document.createElement('a');a.href=url;a.download='Clarity-Engine-discovery-review-with-notes.html';a.click();setTimeout(()=>URL.revokeObjectURL(url),2000);dirty=false;status.textContent='Copy downloaded. Return that file to your facilitator.';
 });
 document.getElementById('print-review').addEventListener('click',()=>window.print());window.addEventListener('beforeunload',e=>{if(dirty){e.preventDefault();e.returnValue='';}});
}
function makeReview(record){
 const data={kind:FORM.kind+'-review',version:1,business:record.business,date:record.date,notes:{},reviewer:'',acknowledgedAt:''};
 const safe=v=>String(v??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
 const rows=[];
 rows.push('<section class="handling-review">'+FORM.handlingHtml+'</section>');
 for(const section of [...(AGREEMENT.length?[{title:'Permissions',questions:AGREEMENT}]:[]),...SECTIONS]){rows.push(`<section class="review-panel"><h2>${safe(section.title)}</h2>`);
 const items=[];for(const q of section.questions){items.push({q,key:q.id,label:''});const group=GROUPS.find(g=>q.id===(g.anchor||`${g.code}-${String(g.to).padStart(2,'0')}`));
 if(group)for(const rep of record.repeats.filter(x=>x.code===group.code))for(const rq of QUESTIONS.filter(x=>x.id.startsWith(group.code+'-')&&Number(x.id.slice(-2))>=group.from&&Number(x.id.slice(-2))<=group.to))items.push({q:rq,key:rq.id+'--'+rep.number,label:group.title+' '+rep.number});
 }
 for(const {q,key,label} of items){const inactive=FORM.kind==='ce-owner-discovery'&&!ownerActive(q,key,record);if(inactive&&!record.answers[key]?.trim())continue;data.notes[key]='';const skipped=record.skipExperience&&FORM.skip.ids.includes(key)&&!record.answers[key].trim();
 rows.push(`<div class="row review-row${(record.answers[key]||'').length>1400?' long-answer':''}"><div class="num"></div><div>${label?`<p class="kicker">${safe(label)}</p>`:''}${inactive?'<p class="small">Earlier answer, kept after your choices changed.</p>':''}<h3 class="question">${safe(key.includes('--')?(q.repeatTitle||q.title):q.title)}</h3><p class="original" data-original="${key}">${safe((FORM.kind==='ce-owner-discovery'?ownerDisplay(q,record.answers[key]):record.answers[key])||(skipped?'Not asked: no previous AI experience.':'No answer recorded yet.'))}</p></div><div class="review-notes"><label class="review-note" for="note-${key}">Your correction or addition</label><textarea id="note-${key}" data-note="${key}" maxlength="12000" placeholder="Add a note if needed."></textarea><p class="note-print">No changes noted.</p></div></div>`);
 }rows.push('</section>');
 }
 if(FORM.kind==='ce-owner-discovery'&&record.legacyEntries?.length){rows.push('<section class="review-panel"><h2>Answers from your earlier form</h2><p class="small">Original wording and answers, kept for reference. Earlier permissions apply only to their original terms. Answer the current permission choices separately.</p>');for(const item of record.legacyEntries){rows.push(`<h3>${safe(item.title)} (v${safe(item.sourceVersion)}${item.id.includes('--')?', additional account '+safe(item.id.split('--')[1]):''})</h3><p class="original">${safe(item.value)}</p>`);}rows.push('</section>');}
 if(FORM.kind==='ce-owner-discovery'){for(const [task,answers] of Object.entries(record.taskDrafts||{})){if(task===record.answers['CE-OWNER-17'])continue;rows.push(`<section class="review-panel"><h2>Earlier task: ${safe(task)}</h2><p class="small">Kept for reference after the task choice changed.</p>`);for(const [id,value] of Object.entries(answers)){if(!value)continue;const q=QUESTIONS.find(q=>q.id===id);rows.push(`<h3>${safe(q?.title||id)}</h3><p class="original">${safe(ownerDisplay(q,value))}</p>`);}rows.push('</section>');}}
 const json=v=>JSON.stringify(v).replace(/</g,'\\u003c').replace(/>/g,'\\u003e').replace(/&/g,'\\u0026');
 return `<!DOCTYPE html><html lang="en-NZ"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Clarity Engine | Discovery answers for review</title><style>${CSS}</style></head><body><main class="sheet"><header class="mast"><div class="brand"><img src="${LOGO}" alt="">Clarity Engine</div><span class="kicker">Business discovery</span></header><div class="rule"></div><span class="kicker">Your answers, for review</span><h1>Have we understood<br>your business?</h1><p class="lede">Check your answers. Add a note for anything that needs changing.</p><p class="saved-meta"><span class="business-name">${safe(record.business)}</span><br>Interview date: ${safe(record.date)}</p>${rows.join('')}<section class="ack"><h2>When you have finished</h2><p>Save this copy. Share it through the agreed method.</p><label class="label" for="reviewer">Your name</label><input type="text" id="reviewer" maxlength="120"><label class="check"><input type="checkbox" id="acknowledge"><span>I have checked these answers. My notes show any changes needed.</span></label><p class="small">Checking these answers does not give permission to change tools, share information or start work.</p><div class="actions"><button type="button" class="primary" id="save-review">Save copy</button><button type="button" class="secondary" id="print-review">Print / save PDF</button></div><p class="status" id="save-status" role="status">Save a copy to keep your notes.</p></section><footer class="footer"><span>Clarity Engine · ${safe(FORM.label)} · v${safe(FORM.version)}</span><span>Source questions v${safe(FORM.sourceVersion)}</span></footer></main><script type="application/json" id="ce-review-data">${json(data)}</script><script>(${reviewRuntime.toString()})();</script></body></html>`;
}
const browserScript=(`const FORM=${JSON_SAFE(FORM)},AGREEMENT=${JSON_SAFE(AGREEMENT)},ALLQUESTIONS=${JSON_SAFE(ALLQUESTIONS)},QUESTIONS=${JSON_SAFE(questions)},SECTIONS=${JSON_SAFE(sections)},GROUPS=${JSON_SAFE(repeatGroups)},CSS=${JSON_SAFE(cssStyle)},LOGO=${JSON_SAFE(logo)};${variant==='owner'?ownerActive.toString()+'\n'+ownerRow.toString()+'\n'+ownerDisplay.toString():''}\n${reviewRuntime.toString()}\n${makeReview.toString()}\n(${(variant==='owner'?ownerRuntime:runtime).toString()})();`).replace(/<\/script/gi,'<\\/script');
const html=`<!DOCTYPE html><html lang="en-NZ"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="referrer" content="no-referrer"><title>Clarity Engine | ${ESC(FORM.label)}</title><style>${cssStyle}</style></head><body><main class="sheet"><header class="mast"><div class="brand"><img src="${logo}" alt="">Clarity Engine</div><span class="kicker">Business discovery</span></header><div class="rule"></div><span class="kicker">${ESC(FORM.audience)}</span><h1>${ESC(FORM.title)}</h1><p class="lede">${ESC(FORM.intro)}</p><p class="small">Leave out passwords, sign-in codes and private details.</p><div class="meta"><div><label class="label" for="business">Business name</label><input id="business" type="text" maxlength="160" autocomplete="organization" placeholder="Your business name"></div><div><label class="label" for="date">Interview date</label><input id="date" type="date"></div></div>${AGREEMENT.length?`<details class="note-agreement" ${variant==='owner'?'open':''}><summary>Before you start</summary>${HANDLING_HTML}${variant==='owner'?'':'<p class="small">When reopening an earlier file, reconfirm handling with Brad. Earlier permission applies only to its original terms.</p>'}${AGREEMENT.map(q=>row(q)).join('')}</details>`:`<details class="note-agreement"><summary>Before you start</summary>${HANDLING_HTML}<p class="small">Agree note handling with Brad before completing this form. When reopening an earlier file, reconfirm the arrangements.</p></details>`}${variant==='owner'?'<datalist id="known-tools"></datalist><p id="owner-guidance" role="status"></p>':''}<nav class="section-nav no-print" aria-label="Discovery sections">${sections.map(s=>s.title).map((t,i)=>`<button type="button" data-section="${i}" ${i?'':'aria-current="step"'}>${i+1}. ${ESC(t)}</button>`).join('')}</nav><p class="progress no-print" id="progress" aria-live="polite"></p><noscript><p class="no-js">Open this file in a browser with JavaScript enabled to use the form.</p></noscript>${panels}${variant==='owner'?'<div id="undo-box" class="undo-box no-print" hidden><span id="undo-label" role="status"></span><button id="undo-remove" class="link-button" type="button">Undo removal</button><p class="small">Undo is available until you close or open another draft.</p></div><details id="legacy-wrap" class="legacy-record" hidden><summary>Answers from your earlier form</summary><p class="small">Original wording and answers are kept here. Review the new choices above; some follow-up questions are new.</p><div id="legacy-answers"></div></details>':''}<div class="section-actions no-print"><button type="button" class="secondary" id="previous">Previous section</button><button type="button" class="primary" id="next">Next section</button></div><div class="actions save-actions no-print"><button type="button" class="primary" id="create-review">Check answers</button><button type="button" class="secondary" id="save-draft">Save draft</button><button type="button" class="secondary" id="print-form">Print / save PDF</button></div><div class="actions no-print"><label class="link-button" for="open-draft" style="cursor:pointer">Open a saved draft</label><input id="open-draft" type="file" accept=".html" class="hide"></div><p class="small no-print">Save a draft before closing. “Check answers” downloads a separate copy for corrections.</p><p id="status" class="status" role="status"></p><section id="preview-wrap" class="no-print" hidden><h2>Your client review</h2><p class="small">Open the downloaded copy to add notes, then save it.</p><iframe id="preview" title="Client discovery review" sandbox="allow-scripts allow-downloads allow-modals"></iframe></section><footer class="footer"><span>Clarity Engine · ${ESC(FORM.label)} · v${ESC(FORM.version)}</span><span>${sections.length} sections</span></footer></main><script id="ce-data" type="application/json">${JSON_SAFE(data)}</script><script>${browserScript}</script></body></html>`;
const destination=new URL('02_Discovery/Client-facing/'+FORM.folder+'/',root);await mkdir(destination,{recursive:true});await writeFile(new URL('START_HERE.html',destination),html);
await writeFile(new URL(variant==='full'?'QUESTIONS.json':variant+'-map.json',new URL('./',import.meta.url)),JSON.stringify({sourceVersion:FORM.sourceVersion,sections,repeatGroups},null,2)+'\n');
console.log('Built '+FORM.label+': '+questions.length+' questions, '+AGREEMENT.length+' note-handling fields.');

// Read only known data markers. Never mount, navigate to or execute imported HTML.
export const MAX_FILE = 12 * 1024 * 1024;
const fail = message => { throw new Error(message); };
const text = (v, max=12000) => typeof v === 'string' && v.length <= max ? v : fail('A field is missing, too long or has the wrong type.');
const plain = v => v && typeof v==='object' && !Array.isArray(v);
const entities = s => s.replace(/&(#x[0-9a-f]+|#\d+|amp|lt|gt|quot|apos|nbsp);/gi, (m,k) => {
 if(k[0]==='#'){const n=k[1].toLowerCase()==='x'?parseInt(k.slice(2),16):Number(k.slice(1));return n>0&&n<=0x10ffff?String.fromCodePoint(n):'\ufffd';}
 return ({amp:'&',lt:'<',gt:'>',quot:'"',apos:"'",nbsp:' '})[k.toLowerCase()];
});
function blocks(html,id){return [...html.matchAll(/<script\b([^>]*)>([\s\S]*?)<\/script\s*>/gi)].filter(m=>new RegExp('\\bid=["\']'+id+'["\']','i').test(m[1]));}
function dataBlock(html,id){const found=blocks(html,id);if(found.length!==1||! /\btype=["']application\/json["']/i.test(found[0][1]))fail('The saved form data is missing or duplicated.');try{return JSON.parse(found[0][2]);}catch{fail('The saved form data is not valid JSON.');}}
function date(v){text(v,10);if(!/^\d{4}-\d{2}-\d{2}$/.test(v)||!Number.isFinite(Date.parse(v))||new Date(v).toISOString().slice(0,10)!==v)fail('The interview date is invalid.');return v;}
export function parseForm(html,name,schema){
 if(typeof html!=='string'||new TextEncoder().encode(html).length>MAX_FILE)fail('Choose an HTML file smaller than 12 MB.');
 if(!/\.html?$/i.test(name))fail('Choose a saved HTML owner form. PDFs, staff forms and full forms are not supported yet.');
 const isDraft=blocks(html,'ce-data').length>0;const raw=dataBlock(html,isDraft?'ce-data':'ce-review-data');
 if(raw.kind!==schema.kind+(isDraft?'':'-review')||raw.version!==1)fail('This file is not a supported owner form. Staff and full forms are not supported yet.');
 if(isDraft&&raw.sourceVersion!=='0.4')fail('Only owner form v0.4 is supported. Reopen older forms in the current owner form and save a new draft first.');
 // Correction metadata has no sourceVersion. Require the exact existing footer evidence.
 if(!isDraft&&!/Clarity Engine\s*·\s*Owner discovery\s*·\s*v0\.4<\/span>\s*<span>Source questions v0\.4<\/span>/i.test(html))fail('This correction copy has no supported v0.4 version evidence. Load the matching current saved draft instead.');
 const questions=[...schema.agreement,...schema.sections.flatMap(s=>s.questions)];const qmap=new Map(questions.map(q=>[q.id,q]));
 const answers=isDraft?raw.answers:{};const notes=isDraft?{}:raw.notes;
 if(!plain(answers)||!plain(notes))fail('The answers or correction notes could not be read.');
 if(!isDraft){
  const originals=[...html.matchAll(/<p\b[^>]*\bdata-original=["']([^"']+)["'][^>]*>([\s\S]*?)<\/p\s*>/gi)];
  if(!originals.length)fail('This correction copy has no original answers.');
  for(const [,key,value] of originals){if(Object.hasOwn(answers,key)||value.includes('<'))fail('Original answer markers are duplicated or malformed.');answers[key]=entities(value);}
  for(const key of Object.keys(notes))if(!Object.hasOwn(answers,key))fail('A correction has no matching original answer.');
 }
 const repeats=isDraft?raw.repeats:[];if(!Array.isArray(repeats)||repeats.length>60)fail('The repeated accounts could not be read.');
 const repeatSet=new Set();for(const x of repeats){if(!plain(x)||x.code!=='CE-AI'||!Number.isInteger(x.number)||x.number<2||x.number>61||repeatSet.has(x.number))fail('The repeated accounts could not be read.');repeatSet.add(x.number);}
 const rows=[];
 for(const [key,value] of Object.entries(answers)){
  const [base,suffix,...extra]=key.split('--');const q=qmap.get(base);
  if(!q||extra.length||suffix&&(!base.startsWith('CE-AI-')||!/^\d+$/.test(suffix)||Number(suffix)<2||Number(suffix)>61||isDraft&&!repeatSet.has(Number(suffix))))fail('The file contains an unknown question or account.');
  let original=text(value);if(!isDraft&&['No answer recorded yet.','Not asked: no previous AI experience.'].includes(original))original='';
  if(isDraft&&base==='CE-OWNER-18'&&original.includes('ce-workflow-1')){
   let workflow;try{workflow=JSON.parse(original);}catch{fail('The structured workflow could not be read.');}
   const fields=new Set(['name','owner','starts','complete','tools','saved','output','requirements','confirm']);
   if(workflow.format!=='ce-workflow-1'||!Array.isArray(workflow.steps)||workflow.steps.length>30)fail('The structured workflow could not be read.');
   for(const step of workflow.steps){if(!plain(step)||Object.keys(step).some(k=>!fields.has(k)))fail('The structured workflow could not be read.');for(const value of Object.values(step))text(value);}
  }
  const correction=text(notes[key]??'');
  rows.push({key,title:q.title+(suffix?' (account '+suffix+')':''),original,correction,section:schema.agreement.some(q=>q.id===base)?'Original permissions':schema.sections.find(s=>s.questions.some(q=>q.id===base)).title});
 }
 if(isDraft&&questions.some(q=>!Object.hasOwn(answers,q.id)))fail('The saved draft is missing expected question fields.');
 const context=[];
 if(isDraft){
  if(raw.legacyEntries!==undefined){if(!Array.isArray(raw.legacyEntries)||raw.legacyEntries.length>5000)fail('Earlier answers could not be read.');for(const item of raw.legacyEntries)context.push({title:text(item.title,500)+' (earlier v'+text(item.sourceVersion,20)+')',value:text(item.value)});}
  if(raw.taskDrafts!==undefined){if(!plain(raw.taskDrafts)||Object.keys(raw.taskDrafts).length>100)fail('Earlier workflows could not be read.');for(const [task,details] of Object.entries(raw.taskDrafts)){text(task);if(!plain(details))fail('Earlier workflows could not be read.');for(const [id,value] of Object.entries(details)){if(!qmap.has(id))fail('Earlier workflow has an unknown question.');context.push({title:'Earlier workflow '+task+': '+qmap.get(id).title,value:text(value)});}}}
 }else if(/Answers from your earlier form|Earlier task:/i.test(html))context.push({title:'Earlier records exist in this correction copy',value:'They are not question-mapped. Load its matching saved draft to inspect earlier records. They are excluded from AI processing.'});
 return {name,business:text(raw.business,160),date:date(raw.date),version:'0.4',type:isDraft?'Saved draft':'Correction copy',rows,context,reviewer:text(raw.reviewer??'',120),acknowledgedAt:text(raw.acknowledgedAt??'',40)};
}
export function combine(files){
 if(!files.length||files.length>2)fail('Load one owner file, or its saved draft and one correction copy.');
 if(files.length===2&&(files[0].business!==files[1].business||files[0].date!==files[1].date||files[0].type===files[1].type))fail('Choose one draft and its correction copy with the same business name and interview date.');
 const map=new Map();files.forEach((file,i)=>file.rows.forEach(row=>{if(!map.has(row.key))map.set(row.key,{key:row.key,title:row.title,section:row.section,variants:[],value:row.original,include:!!row.original,resolved:true});const entry=map.get(row.key);entry.variants.push({source:'F'+(i+1)+':'+row.key,file:file.name,original:row.original,correction:row.correction});}));
 for(const row of map.values()){row.resolved=new Set(row.variants.map(v=>v.original)).size===1&&!row.variants.some(v=>v.correction.trim());}
 return {business:files[0].business,date:files[0].date,files,rows:[...map.values()]};
}
export function readable(value){try{const w=JSON.parse(value);if(w.format==='ce-workflow-1'&&Array.isArray(w.steps))return w.steps.map((s,i)=>`${i+1}. ${s.name||'Unnamed step'}\n`+Object.entries(s).filter(([k])=>k!=='name').map(([k,v])=>`${k}: ${v}`).join('\n')).join('\n\n');}catch{}return value;}
export function processingData(state){
 if(state.rows.some(r=>!r.resolved))fail('Resolve each correction or difference before continuing.');
 return {business:state.business,interviewDate:state.date,answers:state.rows.filter(r=>r.include&&r.value.trim()).map(r=>({id:r.key,question:r.title,value:text(r.value),sourceIds:r.variants.map(v=>v.source)}))};
}

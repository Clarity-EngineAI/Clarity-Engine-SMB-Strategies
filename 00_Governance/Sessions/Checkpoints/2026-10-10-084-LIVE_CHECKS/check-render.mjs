import {readFile,writeFile} from 'node:fs/promises';
import assert from 'node:assert/strict';
import {fileURLToPath} from 'node:url';
import {createHash} from 'node:crypto';
import {validatePack,renderDocuments,RULES,escapeHTML,TITLES} from '../../../../08_Workflows_and_Prompts/Discovery_Pack_Tool/public/pack.mjs';
const dir=new URL('./',import.meta.url);
const root=new URL('../../../../',import.meta.url);
const json=async p=>JSON.parse(await readFile(new URL(p,dir),'utf8'));
const css=await readFile(new URL('08_Workflows_and_Prompts/Discovery_Pack_Tool/public/document.css',root),'utf8');
await writeFile(new URL('GENERATION_RULES.txt',dir),RULES+'\n');
const results={testId:'CE-S084-LIVE',route:'Codex assistant content generation plus existing local pack validation/rendering; no API or importer/server end-to-end generation',apiCalls:0,model:'Exact current chat runtime not independently exposed',cases:[]};
for(const key of ['case-a','case-b']){
 const data=await json(key+'/SELECTED_INPUT.json'),pack=await json(key+'/GENERATED_PACK.json');
 validatePack(pack,data);
 assert.equal(pack.documents.length,5);
 const metadata={date:'10 October 2026',mode:'Fictional pack drafted in Codex chat. Local document checks and rendering only; API route untested',id:'CE-S084-LIVE-'+key,service:'Current Codex chat environment',model:'Exact runtime not independently exposed',confirmation:'Brad requested the fictional test, then asked to use this environment. No server-side API processing confirmation is fabricated.',provenance:{route:'Direct fictional source input; no owner importer/HTTP/API invocation',selectedInput:'SELECTED_INPUT.json',originals:key==='case-a'?'225 CE-S049 answers plus 3 separately labelled practice references; unchanged originals':'New invented library case, 20 input records',sourceVersion:key==='case-a'?'Original full form 0.7; no conversion':'Fictional scenario v0.1',status:'Draft; factual review and human approval remain necessary'}};
 const docs=renderDocuments(pack,data,metadata,css);
 assert.equal(docs.length,6);
 let review='# Clarity Engine claim review worksheet\n\n'+key+' | CE-S084-LIVE | Draft | Manual review is by the generating assistant, not independent assessment.\n\n';
 for(const doc of docs){
   assert.ok(doc.html.includes(escapeHTML(pack.firstTask.text)));
   assert.ok(doc.html.includes('06-background.html'));
   assert.ok(!doc.html.includes('<script'));
   await writeFile(new URL(key+'/'+doc.name,dir),doc.html);
 }
 let i=0;
 for(const doc of pack.documents){
   let text='Clarity Engine | '+doc.title+'\nDraft v0.1 | 10 October 2026 | CE-S084-LIVE\nPrepared for '+data.business+'\n'+metadata.mode+'\nProposed first task: '+pack.firstTask.text+'\n\n';
   for(const section of doc.sections){
     text+=section.heading+'\n';
     for(const e of section.entries){
       i++;text+=e.kind+': '+e.text+'\n\n';
       review+='## '+i+'. '+doc.title+' / '+section.heading+'\n\n'+e.kind+': '+e.text+'\n\n';
       for(const id of e.sourceIds){const source=data.answers.find(a=>a.sourceIds.includes(id));assert.ok(source);review+='- '+id+': '+source.value+'\n';}
       review+='\nReview result: see CLAIM_REVIEW.json and ASSESSMENT.md. Source existence alone is not support.\n\n';
     }
   }
   text+='Source details and practice inputs: 06-background.html, kept beside this file.\nDraft instructions are not applied settings. No setup or external action performed.\n';
   const html=docs.find(d=>d.title===doc.title);await writeFile(new URL(key+'/'+html.name.replace('.html','.txt'),dir),text);
 }
 await writeFile(new URL(key+'/CLAIM_WORKSHEET.md',dir),review);
 const bad=structuredClone(pack);bad.documents[0].sections[0].entries[0].sourceIds=['nonexistent'];assert.throws(()=>validatePack(bad,data));
 const missing=structuredClone(pack);missing.documents.pop();assert.throws(()=>validatePack(missing,data));
 const anchors=new Set([...docs.at(-1).html.matchAll(/id="([^"]+)"/g)].map(m=>m[1]));
 const refs=[...docs.at(-1).html.matchAll(/href="#([^"]+)"/g)].map(m=>m[1]);
 assert.ok(refs.every(r=>anchors.has(r)));
 assert.ok(!docs.some(d=>d.html.includes('—')));
 const allText=pack.documents.flatMap(d=>d.sections.flatMap(s=>s.entries.map(e=>e.text))).join('\n');
 if(key==='case-a'){
   assert.ok(allText.includes('18 minutes'));assert.ok(allText.includes('48 minutes'));assert.ok(allText.includes('manual'));
   assert.ok(!/15 minutes per enquiry|20 minutes per enquiry/.test(allText));
 }else{
   assert.ok(!/Alex|garden|Xero|18 minutes|48 minutes|Google Workspace/.test(allText));
   assert.ok(allText.includes('No AI account'));assert.ok(allText.includes('Sam'));assert.ok(allText.includes('Moana'));assert.ok(allText.includes('Priya'));
 }
 results.cases.push({case:key,selectedSources:data.answers.length,entries:i,documents:5,backgrounds:1,structuralValidation:'pass',sourceAnchors:'pass',missingDocumentAndUnknownSourceRejection:'pass',draftAndRouteLabels:'pass',bannedEmDash:'absent',contentSpotChecks:'pass',renderedFiles:docs.map(d=>key+'/'+d.name),sha256:createHash('sha256').update(JSON.stringify(pack)).digest('hex')});
}
const original=await json('case-a/SELECTED_INPUT.json');const raw=JSON.parse(await readFile(new URL('02_Discovery/Internal/Full_Discovery/Trials/CE-S049/COMPLETED_RECORD.json',root),'utf8'));
assert.equal(Object.keys(raw.answers).length,225);assert.equal(original.answers.length,228);
for(const [id,value] of Object.entries(raw.answers)){const a=original.answers.find(a=>a.id===id);assert.equal(a.value,value);assert.deepEqual(a.sourceIds,['CE-S049:'+id]);}
const repeats=original.answers.filter(a=>a.id.includes('--'));assert.equal(repeats.length,Object.keys(raw.answers).filter(id=>id.includes('--')).length);
const preserved=await json('PRESERVATION_BASELINE.json');
const mismatches=[];for(const [p,hash] of Object.entries(preserved)){const now=createHash('sha256').update(await readFile(new URL(p,root))).digest('hex');if(now!==hash)mismatches.push(p);}
assert.deepEqual(mismatches,[]);
results.originalAnswerFidelity='225/225 exact';results.repeatAnswersPreserved=repeats.length;results.originalsAndToolPreserved=Object.keys(preserved).length;
await writeFile(new URL('CHECK_RESULTS.json',dir),JSON.stringify(results,null,2)+'\n');
const E=escapeHTML;
const index=`<!doctype html><html lang="en-NZ"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta http-equiv="Content-Security-Policy" content="default-src 'none'; style-src 'unsafe-inline'; base-uri 'none'; form-action 'none'"><title>Clarity Engine | Fictional document test</title><style>${css}</style><main><header><b>Clarity Engine</b><span>Review · 10 October 2026</span></header><h1>Fictional document test</h1><p>Two packs drafted in the current Codex chat and checked with the existing document renderer. All content is Draft. The tool’s automatic OpenAI API route remains untested.</p><p><a href="ASSESSMENT.md">Read the assessment</a></p>${results.cases.map(c=>`<section><h2>${c.case==='case-a'?'Harbour Garden Care':'Kōwhai Community Library'}</h2><p>${c.case==='case-a'?'Full mock: 225 original answers and three invented practice sources. One owner; garden-enquiry drafting.':'Different case: three volunteers, no reported AI account; weekly event-notice drafting.'}</p><ol>${c.renderedFiles.map((p,i)=>`<li><a href="${E(p)}">${E(i<5?TITLES[i]:'Background and practice sources')}</a></li>`).join('')}</ol></section>`).join('')}<footer>Clarity Engine · CE-S084-LIVE · Draft content for fictional review only</footer></main>`;
await writeFile(new URL('START_HERE.html',dir),index);
console.log(JSON.stringify(results,null,2));

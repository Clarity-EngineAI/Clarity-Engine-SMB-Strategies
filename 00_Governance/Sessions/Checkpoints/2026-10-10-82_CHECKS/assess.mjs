// Local diagnostic assessment only. No live provider, source edits or regenerated fixtures.
import {readFile,writeFile} from 'node:fs/promises';
import path from 'node:path';
import {pathToFileURL,fileURLToPath} from 'node:url';
import assert from 'node:assert/strict';
const root=process.cwd();
const out=path.dirname(fileURLToPath(import.meta.url));
const read=p=>readFile(path.join(root,p),'utf8');
const tool='08_Workflows_and_Prompts/Discovery_Pack_Tool';
const mock='02_Discovery/Internal/Full_Discovery/Trials/CE-S049';
const {parseForm,combine,processingData}=await import(pathToFileURL(path.join(root,tool,'public/importer.mjs')));
const {validatePack,layoutPreview,renderDocuments}=await import(pathToFileURL(path.join(root,tool,'public/pack.mjs')));
const {createServer}=await import(pathToFileURL(path.join(root,tool,'server.mjs')));
const schema=JSON.parse(await read(tool+'/public/questions.json'));
const record=JSON.parse(await read(mock+'/COMPLETED_RECORD.json'));
const map=JSON.parse(await read(mock+'/ANSWER_TO_OUTPUT_MAP.json'));
const refs=JSON.parse(await read(mock+'/SYNTHETIC_REFERENCES.json'));
const findings={date:'2026-10-10 Pacific/Auckland',session:'CE-S082',liveAIRequests:0,
 source:{kind:record.kind,sourceVersion:record.sourceVersion,answerCount:Object.keys(record.answers).length,repeats:record.repeats.length},
 mappedAnswers:map.map(x=>({id:x.sourceId,exactMatch:record.answers[x.sourceId]===x.answer})),
 syntheticBasis:refs.map(x=>({id:x.id,allBasisIdsExist:x.basis.every(id=>Object.hasOwn(record.answers,id))})),
 coreTests:{passed:12,failed:0,mode:'Local and test-only mocked transports; executed separately in this session'},
 limits:['No live model output assessed','No provider/account/spending controls verified','No full-form conversion or new importer','No participant or assistive-technology trial']};
assert.equal(findings.source.answerCount,225);
assert.ok(findings.mappedAnswers.every(x=>x.exactMatch));
assert.ok(findings.syntheticBasis.every(x=>x.allBasisIdsExist));
try{parseForm(await read(mock+'/COMPLETED_FULL_FORM.html'),'COMPLETED_FULL_FORM.html',schema);throw Error('Unexpected full-form acceptance');}
catch(e){assert.match(e.message,/not a supported owner/);findings.fullFormImport={accepted:false,message:e.message,interpretation:'Known scope limitation, not source corruption'};}
const state=combine([parseForm(await read(tool+'/tests/fixtures/owner-completed.html'),'owner-completed.html',schema)]);
const data=processingData(state);
findings.ownerFixture={business:data.business,selectedAnswers:data.answers.length,totalFields:state.rows.length,
 baseline:data.answers.find(a=>a.id==='CE-OWNER-22').value,fullMockBaseline:record.answers['CE-Q11-11'],
 interpretation:'Separate sparse smoke-test record. Do not merge or report it as the completed full case.'};
const pack=layoutPreview(data);
validatePack(pack,data);
const unrelatedSource=data.answers.find(a=>a.id==='CE-OWNER-01').sourceIds;
const unsupported=structuredClone(pack);
unsupported.documents[0].sections[0].entries[0]={text:'The business has 20 staff and approved automatic sending.',kind:'Client statement',sourceIds:unrelatedSource};
validatePack(unsupported,data);
const conflict=structuredClone(pack);
conflict.documents[4].sections[0].entries[0]={text:'First task: calculate invoices and send them automatically.',kind:'Proposal',sourceIds:unrelatedSource};
validatePack(conflict,data);
findings.semanticProbes=[
 {id:'PROBE-01',acceptedByStructuralValidator:true,claim:unsupported.documents[0].sections[0].entries[0],meaning:'An existing source ID does not prove its claim is supported.'},
 {id:'PROBE-02',acceptedByStructuralValidator:true,headerTask:conflict.firstTask.text,contradictoryBody:conflict.documents[4].sections[0].entries[0],meaning:'Shared header does not establish consistent body instructions.'}
];
const rendered=renderDocuments(conflict,data,{date:'10 October 2026',mode:'DIAGNOSTIC: deliberately contradictory local example, never a recommendation',id:'CE-S082-PROBE-02',service:'None',provenance:[]},'');
findings.contradictionRendered=rendered[4].html.includes('calculate invoices and send them automatically');
assert.ok(findings.contradictionRendered);
const guide=await read(mock+'/QUICK_GUIDE.txt');
const start=await read(mock+'/START_HERE.html');
findings.guide={claimsSourcesBelow:guide.includes('service sheet below'),includesFullSyntheticSources:refs.every(r=>guide.includes(r.text)),combinedStartIncludesFullSyntheticSources:refs.every(r=>start.includes(r.text)),
 interpretation:'Assess the standalone text separately from the combined start page.'};
findings.arithmetic={estimatedWeeklyMinutes:8*18,proposedWeeklyMinutes:8*12,potentialDifferenceBeforeUpkeep:8*(18-12),monthlyUpkeepMinutes:15,measured:false};
findings.connectionEnvironmentNamesPresent=Object.fromEntries(['CE_AI_ENABLE','CE_AI_MODEL','OPENAI_API_KEY'].map(k=>[k,Object.hasOwn(process.env,k)]));
// Values, credential files and session tokens are deliberately not inspected.
const {chromium}=await import('/Users/admin/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/playwright/index.mjs');
let providerRequests=0;
const server=await createServer({env:{},transport:async()=>{providerRequests++;throw Error('Provider use forbidden in local assessment');}});
await new Promise(resolve=>server.listen(0,'127.0.0.1',resolve));
const browser=await chromium.launch({headless:true,executablePath:'/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'});
try{
 const page=await browser.newPage({viewport:{width:1360,height:1000}});
 const pageErrors=[],externalRequests=[];
 page.on('pageerror',e=>pageErrors.push(e.message));
 await page.route('**/*',route=>{const url=route.request().url();if(url.startsWith('http')&&!url.startsWith('http://127.0.0.1:')){externalRequests.push(url);return route.abort();}return route.continue();});
 await page.goto('http://127.0.0.1:'+server.address().port);
 await page.locator('#files').setInputFiles(path.join(root,tool,'tests/fixtures/owner-completed.html'));
 await page.locator('#status').filter({hasText:'Owner answers loaded'}).waitFor();
 const previous=await page.locator('.answer-row[data-key="CE-OWNER-22"] textarea').inputValue();
 await page.locator('#files').setInputFiles(path.join(root,mock,'COMPLETED_FULL_FORM.html'));
 await page.locator('#error').filter({hasText:'not a supported owner'}).waitFor();
 assert.equal(await page.locator('.answer-row[data-key="CE-OWNER-22"] textarea').inputValue(),previous);
 await page.screenshot({path:path.join(out,'full-form-rejected-work-preserved.png')});
 findings.browser={fullFormRejected:true,previousOwnerAnswersPreserved:true,generationDisabled:await page.locator('#run').isDisabled(),pageErrors,externalRequests,providerRequests};
 assert.equal(providerRequests,0);assert.deepEqual(pageErrors,[]);assert.deepEqual(externalRequests,[]);
}finally{await browser.close();await new Promise(resolve=>server.close(resolve));}
await writeFile(path.join(out,'ASSESSMENT_RESULTS.json'),JSON.stringify(findings,null,2)+'\n');
console.log(JSON.stringify(findings,null,2));

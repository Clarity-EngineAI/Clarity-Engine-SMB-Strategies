import {chromium} from '/Users/admin/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/playwright/index.mjs';
import {readFile,writeFile} from 'node:fs/promises';
import assert from 'node:assert/strict';
import path from 'node:path';
import {pathToFileURL} from 'node:url';

const root=process.cwd(),out=path.resolve('00_Governance/Sessions/Checkpoints/2026-10-10-74_CHECKS');
const master=path.resolve('02_Discovery/Client-facing/Owner_Discovery/START_HERE.html');
const client='/Users/admin/Developer/__BOOST/Discovery_Preparation_2026-10-09';
const browser=await chromium.launch({headless:true,executablePath:'/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'});
const ctx=await browser.newContext({acceptDownloads:true,viewport:{width:1280,height:1000}});
const errors=[],requests=[],checks=[],widths=[];
const page=await ctx.newPage();
ctx.on('page',p=>{p.on('pageerror',e=>errors.push(e.message));p.on('request',r=>{if(/^https?:/.test(r.url()))requests.push(r.url());});p.on('dialog',d=>d.accept());});
page.on('pageerror',e=>errors.push(e.message));page.on('dialog',d=>d.accept());page.on('request',r=>{if(/^https?:/.test(r.url()))requests.push(r.url());});
const goto=async(p,file)=>p.goto(pathToFileURL(file).href);
const row=id=>page.locator(`[data-row="${id}"]`);
const input=id=>page.locator(`[data-answer="${id}"]`);
const pick=async(id,value)=>row(id).locator('input').evaluateAll((es,v)=>{const e=es.find(e=>e.value===v);if(!e)throw Error('Missing option '+v);e.click();},value);
const save=async(p,button,name)=>{const d=p.waitForEvent('download');await p.locator(button).click();const file=path.join(out,name);await(await d).saveAs(file);return file;};
const scan=async file=>{const s=await readFile(file,'utf8');assert.doesNotMatch(s,/fictional|made.up|review.only|review draft|draft terms|draft, not an active policy/i);};
const fit=async(p,name,width)=>{await p.setViewportSize({width,height:900});const size=await p.evaluate(()=>({viewport:innerWidth,scroll:document.documentElement.scrollWidth}));widths.push({name,width,...size});assert.ok(size.scroll<=size.viewport+1,`${name} overflow at ${width}`);};
const pdf=async(p,name)=>p.pdf({path:path.join(out,name),format:'A4',printBackground:true,margin:{top:'15mm',bottom:'15mm',left:'15mm',right:'15mm'}});
try{
 await goto(page,master);await scan(master);
 for(const w of [320,390,768,1280])await fit(page,'owner',w);
 await page.setViewportSize({width:1280,height:1000});
 await page.locator('a[href="#privacy-summary"]').click();assert.equal(await page.locator('#privacy-summary').getAttribute('open'),'');
 await page.locator('a[href="#storage-and-deletion"]').click();assert.match(await page.locator('#storage-and-deletion').innerText(),/30 days after setup is complete and you have signed off/);
 assert.equal(await page.locator('#storage-and-deletion summary').evaluate(e=>e===document.activeElement),true);
 await page.screenshot({path:path.join(out,'owner-privacy-desktop.png'),fullPage:true});
 await page.setViewportSize({width:390,height:844});await page.screenshot({path:path.join(out,'owner-privacy-mobile.png'),fullPage:true});
 await page.locator('[data-section="1"]').click();assert.equal(await page.locator('#heading-1').evaluate(e=>e===document.activeElement),true);
 await page.locator('[data-section="0"]').click();await page.setViewportSize({width:1280,height:1000});
 await page.locator('#business').fill('Sample workshop');await input('CE-PERM-PERSON').fill('Sample owner');
 await pick('CE-PERM-NOTES','No');
 await page.locator('#save-draft').click();assert.match(await page.locator('#status').innerText(),/Written notes need Yes/);
 await page.locator('#create-review').click();assert.match(await page.locator('#status').innerText(),/Written notes need Yes/);
 await page.locator('#print-form').click();assert.match(await page.locator('#status').innerText(),/Written notes need Yes/);
 await page.emulateMedia({media:'print'});assert.equal(await page.locator('.meta').isVisible(),false);assert.equal(await page.locator('#section-0').isVisible(),false);
 await pdf(page,'notes-no-print.pdf');await page.emulateMedia({media:'screen'});
 checks.push('Owner No blocks all export controls and hides answers in direct print.');
 await pick('CE-PERM-NOTES','Yes');await pick('CE-PERM-RECORD','No');await pick('CE-OWNER-04','Just me');await pick('CE-OWNER-05','Yes');
 await input('CE-AI-01').fill('Sample AI tool');await pick('CE-AI-05','Yes, someone else');await input('CE-AI-08').fill('Account helper');
 assert.equal(await row('CE-AI-08').isVisible(),true);await pick('CE-AI-05','No');assert.equal(await row('CE-AI-08').isVisible(),false);await pick('CE-AI-05','Yes, someone else');assert.equal(await input('CE-AI-08').inputValue(),'Account helper');
 await page.locator('[data-repeat]').click();await input('CE-AI-01--2').fill('Second sample account');
 await page.locator('[data-account="2"]').getByRole('button',{name:'Remove this account'}).click();assert.equal(await page.locator('[data-account]').count(),0);await page.locator('#undo-remove').click();assert.equal(await input('CE-AI-01--2').inputValue(),'Second sample account');
 const long='Sample information for layout checks. '.repeat(70)+'END OF LONG ANSWER';
 await input('CE-OWNER-01').fill(long);
 await page.locator('[data-section="2"]').click();await page.locator('[data-tasks] input').fill('Prepare a quote');await input('CE-OWNER-17').selectOption('Prepare a quote');await page.locator('#workflow-example').selectOption('Customer job');
 await page.locator('[data-step-name]').first().fill('Read enquiry');await page.getByRole('button',{name:'Move down step 1',exact:true}).click();assert.equal(await page.locator('[data-step-name]').nth(1).inputValue(),'Read enquiry');
 await page.getByRole('button',{name:'Remove step 2',exact:true}).click();assert.equal(await page.locator('[data-step-name]').count(),4);await page.locator('#undo-remove').click();assert.equal(await page.locator('[data-step-name]').nth(1).inputValue(),'Read enquiry');
 await page.locator('.workflow-step').nth(1).locator('summary').click();await page.locator('#step-1-owner').fill('Owner');
 await page.locator('[data-add-task]').click();await page.locator('[data-tasks] input').nth(1).fill('Plan a visit');await input('CE-OWNER-17').selectOption('Plan a visit');await page.locator('#workflow-example').selectOption('Describe my own');await page.locator('[data-step-name]').fill('Check the diary');
 await input('CE-OWNER-17').selectOption('Prepare a quote');assert.equal(await page.locator('[data-step-name]').nth(1).inputValue(),'Read enquiry');
 await page.screenshot({path:path.join(out,'owner-workflow-desktop.png'),fullPage:true});
 await fit(page,'workflow',390);await page.screenshot({path:path.join(out,'owner-workflow-mobile.png'),fullPage:true});await page.setViewportSize({width:1280,height:1000});
 await page.locator('[data-section="3"]').click();await pick('CE-OWNER-29','Written steps');await page.locator('#a-CE-LEARN-FIRST').getByLabel('Written steps',{exact:true}).check();
 await pick('CE-MATERIALS','Logo');await input('CE-MAT-03-AVAILABLE').selectOption('Yes');await input('CE-MAT-03-REF').fill('sample-logo.png; layout use only');
 checks.push('Account/workflow conditions, removal/undo, ordering and workflow switching preserve detail. Learning choice and material references retained.');
 const draft=await save(page,'#save-draft','sample-draft.html');await scan(draft);await page.close();
 const edit=await ctx.newPage();await goto(edit,draft);await edit.locator('[data-section="0"]').click();assert.equal(await edit.locator('[data-answer="CE-OWNER-01"]').inputValue(),long);
 assert.equal(await edit.locator('[data-row="CE-PERM-NOTES"] input:checked').inputValue(),'Yes');assert.equal(await edit.locator('[data-row="CE-PERM-RECORD"] input:checked').inputValue(),'No');
 const hostile='<script>window.unwanted=1</script><img src="https://example.invalid/payload"> & "sample"';
 await edit.locator('[data-answer="CE-OWNER-01"]').fill(long+'\n'+hostile);
 const edited=await save(edit,'#save-draft','sample-edited.html');await goto(edit,edited);assert.equal(await edit.evaluate(()=>window.unwanted),undefined);
 const review=await save(edit,'#create-review','sample-correction.html');await scan(review);
 const rp=await ctx.newPage();await goto(rp,review);assert.equal(await rp.locator('[data-original="CE-OWNER-01"]').textContent(),long+'\n'+hostile);assert.equal(await rp.evaluate(()=>window.unwanted),undefined);
 assert.equal(await rp.locator('[data-original="CE-PERM-RECORD"]').innerText(),'No');assert.equal(await rp.locator('#storage-and-deletion').count(),1);
 await rp.locator('#reviewer').fill('Sample reviewer');await rp.locator('#acknowledge').check();await rp.locator('#note-CE-OWNER-01').fill('Sample correction');assert.equal(await rp.locator('#acknowledge').isChecked(),false);
 const corrected=await save(rp,'#save-review','sample-corrected.html');await goto(rp,corrected);assert.equal(await rp.locator('#note-CE-OWNER-01').inputValue(),'Sample correction');assert.equal(await rp.locator('[data-original="CE-OWNER-01"]').textContent(),long+'\n'+hostile);
 await pdf(edit,'owner-long-print.pdf');await pdf(rp,'correction-long-print.pdf');await rp.screenshot({path:path.join(out,'correction-desktop.png'),fullPage:true});
 checks.push('Draft saved, closed, reopened, edited and saved again. Correction notes survive saving/reopening; originals stay distinct; acknowledgement resets. Markup remains inert.');
 // Upgrade each earlier owner version. Old Yes must never accept the new terms.
 for(const v of ['0.1','0.2','0.3']){
  const fixture=path.resolve('00_Governance/Sessions/Checkpoints/2026-10-10-68_CHECKS/'+(v==='0.3'?'FICTIONAL_DRAFT.html':`FICTIONAL_v${v}_DRAFT.html`));
  let html=await readFile(fixture,'utf8');const match=html.match(/<script id="ce-data" type="application\/json">(.*?)<\/script>/s);assert.ok(match);const data=JSON.parse(match[1]);assert.equal(data.sourceVersion,v);
  if(v==='0.3'){data.answers['CE-PERM-NOTES']='Yes';data.answers['CE-PERM-RECORD']='Yes';}
  const oldAnswers=structuredClone(data.answers);html=html.replace(match[0],`<script id="ce-data" type="application/json">${JSON.stringify(data).replaceAll('<','\\u003c')}</script>`);html+='<script>window.importedScriptExecuted=true</script>';
  const imported=path.join(out,`sample-v${v}-import.html`);await writeFile(imported,html);
  const p=await ctx.newPage();await goto(p,master);await p.locator('#open-draft').setInputFiles(imported);await p.waitForFunction(()=>document.querySelector('#status').textContent.length>0);assert.match(await p.locator('#status').innerText(),/Saved draft opened/);
  assert.equal(await p.locator('[data-row="CE-PERM-NOTES"] input:checked').count(),0);assert.equal(await p.locator('[data-row="CE-PERM-RECORD"] input:checked').count(),0);assert.equal(await p.evaluate(()=>window.importedScriptExecuted),undefined);
  await p.locator('[data-row="CE-PERM-NOTES"] input[value="Yes"]').check();const migrated=await save(p,'#save-draft',`sample-v${v}-upgraded.html`);
  const record=JSON.parse((await readFile(migrated,'utf8')).match(/<script id="ce-data" type="application\/json">(.*?)<\/script>/s)[1]);assert.equal(record.sourceVersion,'0.4');
  for(const [id,value] of Object.entries(oldAnswers)){if(value)assert.ok(record.legacyEntries.some(x=>x.id===id&&x.value===value&&x.sourceVersion===v),`${v} lost ${id}`);}
  await goto(p,migrated);assert.equal(await p.locator('[data-row="CE-PERM-NOTES"] input:checked').inputValue(),'Yes');assert.equal(await p.locator('[data-row="CE-PERM-RECORD"] input:checked').count(),0);const legacyReview=await save(p,'#create-review',`sample-v${v}-correction.html`);const lp=await ctx.newPage();await goto(lp,legacyReview);const legacyText=await lp.locator('body').textContent();for(const [id,value] of Object.entries(oldAnswers)){if(value)assert.ok(legacyText.includes(value),`${v} correction lost ${id}`);}await lp.close();await p.close();
 }
 checks.push('v0.1/v0.2/v0.3 imports retain all populated original answers and permissions by source version; require fresh notes/recording choices; imported scripts never execute.');
 // Invalid import leaves current answers intact.
 const bad=path.join(out,'sample-invalid.html');await writeFile(bad,'<script id="ce-data" type="application/json">{"kind":"wrong"}</script>');await edit.locator('#open-draft').setInputFiles(bad);await edit.waitForFunction(()=>document.querySelector('#status').textContent.includes('Choose a saved owner form'));assert.match(await edit.locator('#status').innerText(),/Choose a saved owner form/);assert.equal(await edit.locator('#business').inputValue(),'Sample workshop');
 for(const folder of ['Staff_Discovery','Full_Discovery']){
  const p=await ctx.newPage(),file=path.resolve('02_Discovery/Client-facing/'+folder+'/START_HERE.html');await goto(p,file);await scan(file);
  await p.locator('.note-agreement summary').first().click();assert.equal(await p.locator('#privacy-summary').count(),1);await p.locator('a[href="#storage-and-deletion"]').click();
  for(const w of [320,390,1280])await fit(p,folder,w);
  const first=folder==='Staff_Discovery'?'CE-STAFF-01':'CE-Q01-01';await p.locator('#business').fill('Sample companion');await p.locator(`[data-answer="${first}"]`).fill('Sample answer');
  const f=await save(p,'#save-draft',`${folder}-sample-draft.html`);await goto(p,f);assert.equal(await p.locator(`[data-answer="${first}"]`).inputValue(),'Sample answer');
  const f2=await save(p,'#create-review',`${folder}-sample-correction.html`);await scan(f2);const c=await ctx.newPage();await goto(c,f2);assert.equal(await c.locator('#storage-and-deletion').count(),1);assert.equal(await c.locator(`[data-original="${first}"]`).innerText(),'Sample answer');
  await pdf(p,`${folder}-print.pdf`);await p.screenshot({path:path.join(out,folder+'-desktop.png'),fullPage:true});await c.close();await p.close();
 }
 checks.push('Staff/full shared terms, draft/reopen/correction and mobile width checks pass; existing questionnaire behaviour preserved.');
 const boost=await ctx.newPage();await goto(boost,path.join(client,'Forms/Owner_Discovery.html'));assert.equal(await boost.getByText('For BOOST',{exact:true}).count(),1);await fit(boost,'BOOST owner',390);await boost.locator('a[href="#storage-and-deletion"]').click();await boost.screenshot({path:path.join(out,'boost-owner-mobile.png'),fullPage:true});
 await goto(boost,path.join(client,'OWNER_FORM_INSTRUCTIONS.html'));await fit(boost,'BOOST instructions',390);await boost.screenshot({path:path.join(out,'boost-instructions-mobile.png'),fullPage:true});await pdf(boost,'boost-instructions-print.pdf');
 assert.deepEqual(errors,[]);assert.deepEqual(requests,[]);
 await writeFile(path.join(out,'RESULTS.json'),JSON.stringify({status:'PASS',date:'2026-10-10',checks,widths,browserErrors:errors,externalRequests:requests,limits:['Author/sample-data checks only','No participant or assistive-technology trial','Actual Drive controls, return route, disposal and intended client device unverified','Staff/full manual permissions do not enforce owner export gate']},null,2)+'\n');
 console.log('PASS: '+checks.length+' check groups; '+widths.length+' width checks; no browser errors or external requests.');
}catch(e){await writeFile(path.join(out,'FAILURE.txt'),e.stack+'\n');throw e;}finally{await browser.close();}

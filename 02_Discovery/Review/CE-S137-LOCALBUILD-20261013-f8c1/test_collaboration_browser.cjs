/* Synthetic two-context browser checks using the existing bundled Playwright. */
const {chromium}=require(process.env.CE_PLAYWRIGHT_MODULE||'/Users/admin/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/playwright');
const fs=require('fs');const assert=require('node:assert/strict');
const config=JSON.parse(fs.readFileSync(process.env.CE_COLLAB_TEST_CONFIG||'/tmp/ce-collaboration-browser.json'));
const output=process.env.CE_COLLAB_TEST_OUTPUT||config.folder+'/browser-checks';fs.mkdirSync(output,{recursive:true});
(async()=>{const browser=await chromium.launch({headless:true,executablePath:process.env.CE_CHROME_PATH||'/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'});const ac=await browser.newContext({viewport:{width:1440,height:1000}}),cc=await browser.newContext({viewport:{width:1440,height:1000}});const a=await ac.newPage(),c=await cc.newPage();const errors=[];for(const page of [a,c])page.on('pageerror',e=>errors.push(e.message));
try{
 await a.goto(config.admin);await c.goto(config.client);
 assert.equal(new URL(a.url()).searchParams.get('response'),config.response);
 assert.equal(new URL(a.url()).searchParams.has('key'),false);
 await a.locator('#shared-response').waitFor();await c.locator('#shared-response').waitFor();
 assert.equal(await a.locator('.signed-in-role').textContent(),'Brad: helping with this response');
 assert.equal(await c.locator('.signed-in-role').textContent(),'Client: your response');
 for(const page of [a,c]){
   assert.equal(await page.locator('#shared-business').textContent(),'Business: Meeting workshop');
   assert.match(await page.locator('#shared-response').textContent(),/Response: Meeting client/);
   assert.match(await page.locator('#shared-response').textContent(),new RegExp(config.response));
   assert.match(await page.locator('#shared-response').textContent(),/same client response/);
   assert.match(await page.locator('#shared-response').textContent(),/managed business record stays separate/);
   assert.match(await page.locator('#shared-response').textContent(),config.secure_rehearsal?/only on the two agreed computers/:/only on the computer running the form/);
   if(config.secure_rehearsal){assert.equal(await page.evaluate(()=>window.isSecureContext),true);assert.match(await page.evaluate(()=>crypto.randomUUID()),/^[a-f0-9-]{36}$/);}
 }
 await a.screenshot({path:output+'/opening-brad.png',fullPage:true});await c.screenshot({path:output+'/opening-client.png',fullPage:true});
 const field=(page,id)=>page.locator('[data-shared-fields]').filter({has:page.locator('#question-'+id.replaceAll('.','-'))});
 const go=async(page,id)=>{const sel=page.locator('#section-select');if(await sel.isVisible())await sel.selectOption(id);else {const label=await sel.locator('option[value="'+id+'"]').textContent();await page.locator('#navigation').getByRole('button',{name:label.replace(' · ',' ')}).click();}};
 const edit=async(page,id)=>{const box=field(page,id);await box.getByRole('button',{name:'Edit',exact:true}).click();await box.locator('input,textarea,select').first().waitFor();await page.waitForFunction(id=>!document.getElementById('question-'+id.replaceAll('.','-'))?.disabled,id);return box;};
 const saved=page=>page.waitForFunction(()=>document.querySelector('#save-state').textContent==='Saved');
 await go(a,'business');await go(c,'business');
 await edit(a,'business.name');await a.locator('#question-business-name').fill('Brad meeting answer');
 await edit(c,'business.work');await c.locator('#question-business-work').fill('Client meeting answer');
 await saved(a);await saved(c);
 await c.waitForFunction(()=>document.querySelector('#question-business-name').value==='Brad meeting answer');await a.waitForFunction(()=>document.querySelector('#question-business-work').value==='Client meeting answer');
 await c.waitForFunction(()=>[...document.querySelectorAll('.editing-presence')].some(x=>x.textContent.includes('Brad (admin access) is editing')));
 assert.equal(await field(c,'business.name').getByRole('button',{name:'Edit',exact:true}).isDisabled(),true);
 await field(a,'business.name').getByRole('button',{name:'Done',exact:true}).click();await c.waitForFunction(()=>!document.querySelector('#question-business-name').closest('[data-shared-fields]').querySelector('.shared-edit').disabled);
 // Remote polling must preserve a live local draft and caret.
 await edit(c,'business.name');await c.locator('#question-business-name').fill('Client active draft');
 await a.locator('#question-business-work').isDisabled();
 await field(c,'business.work').getByRole('button',{name:'Done',exact:true}).click();
 await edit(a,'business.work');await c.locator('#question-business-name').focus();await c.locator('#question-business-name').evaluate(el=>el.setSelectionRange(4,4));await a.locator('#question-business-work').fill('Separate field update');
 await saved(a);await saved(c);assert.equal(await c.locator('#question-business-name').inputValue(),'Client active draft');await c.waitForFunction(()=>document.querySelector('#question-business-work').value==='Separate field update');assert.equal(await c.locator('#question-business-name').evaluate(el=>el.selectionStart),4);
 await field(c,'business.name').getByRole('button',{name:'Done',exact:true}).click();
 // Disconnect an editor that already holds a field, then recover and retry.
 await edit(c,'business.name');await cc.setOffline(true);await c.locator('#question-business-name').fill('Offline draft retained');
 await c.waitForFunction(()=>document.querySelector('#save-state').textContent==='Offline');
 assert.equal(await c.locator('#question-business-name').inputValue(),'Offline draft retained');
 await cc.setOffline(false);await saved(c);await a.waitForFunction(()=>document.querySelector('#question-business-name').value==='Offline draft retained');
 // Reload with an unsaved draft: restoration comes from browser storage.
 await cc.route('**/api/collab/patch',route=>route.abort());await c.locator('#question-business-name').fill('Reload recovery draft');await c.waitForFunction(()=>document.querySelector('#save-state').textContent==='Offline');
 await c.reload();await c.locator('#shared-response').waitFor();assert.equal(await c.locator('#save-state').textContent(),'Unsaved changes');await go(c,'business');assert.equal(await c.locator('#question-business-name').inputValue(),'Reload recovery draft');
 // Previous tab lock expires. Use the synthetic admin API to fast-forward expiry in a separate server test, not here.
 // Browser waits for real expiry to validate the actual client retry path.
 await c.waitForTimeout(31000);await edit(a,'business.name');await a.locator('#question-business-name').fill('Newer saved answer');await saved(a);await field(a,'business.name').getByRole('button',{name:'Done',exact:true}).click();await cc.unroute('**/api/collab/patch');await c.getByRole('button',{name:'Save answers',exact:true}).click();await c.getByRole('button',{name:'Save my answer after review',exact:true}).waitFor();assert.equal(await c.locator('#question-business-name').inputValue(),'Reload recovery draft');await c.getByRole('button',{name:'Save my answer after review',exact:true}).click();await saved(c);
 // A server commit with a lost reply must retry once, without duplicate history.
 await edit(c,'business.name');let committed=false;await cc.route('**/api/collab/patch',async route=>{if(!committed){await route.fetch();committed=true;}await route.abort();});await c.locator('#question-business-name').fill('Lost reply answer');await c.waitForFunction(()=>document.querySelector('#save-state').textContent==='Offline');await cc.unroute('**/api/collab/patch');await saved(c);const hist=await c.evaluate(async response=>(await (await fetch('/api/collab/history?response='+response)).json()).changes,config.response);assert.equal(hist.filter(h=>h.value?.value==='Lost reply answer').length,1);
 // Admin consent controls are read-only; client keeps their own control.
 await go(a,'agreement');assert.equal(await a.locator('#accept-terms').isDisabled(),true);
 await go(c,'ai');await edit(c,'ai.business');await c.locator('#question-ai-business').selectOption('No');await saved(c);assert.equal(await c.locator('#question-ai-business-detail').count(),0);
 await c.locator('#question-ai-business').selectOption('Yes');await saved(c);assert.equal(await c.locator('#question-ai-business-detail').inputValue(),'Original conditional detail');
 // Stable repeated task fields remain editable in the assigned workflow.
 await go(c,'work');const task=c.locator('[data-object-id="workflow-main"]');await task.locator('summary').first().click();const t=task.locator('[data-object-id="task-intake"]');await t.locator('summary').first().click();const repeated=t.locator('[data-shared-fields]').filter({has:c.getByLabel('Task name',{exact:true})});await repeated.getByRole('button',{name:'Edit',exact:true}).click();await c.getByLabel('Task name',{exact:true}).first().fill('Client repeated task');await saved(c);
 await go(a,'business');await a.getByRole('button',{name:'Change history',exact:true}).click();assert.equal(await a.locator('dialog h3').filter({hasText:'answers/'}).count(),0);assert.equal(await a.locator('dialog pre').filter({hasText:'"state"'}).count(),0);await a.screenshot({path:output+'/history-readable.png',fullPage:true});const historical=a.locator('dialog section').filter({hasText:'Brad meeting answer'}).first();await historical.getByRole('button',{name:'Restore this answer',exact:true}).click();await a.locator('dialog').waitFor({state:'detached'});assert.equal(await a.locator('#question-business-name').inputValue(),'Brad meeting answer');await a.screenshot({path:output+'/shared-desktop.png',fullPage:true});await c.setViewportSize({width:390,height:844});await go(c,'business');await c.waitForFunction(()=>document.querySelector('#question-business-name').value==='Brad meeting answer');assert.equal(await c.locator('#save-state').isVisible(),true);assert.equal(await c.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),true);await c.screenshot({path:output+'/shared-mobile.png',fullPage:true});
 // Returning opens the unchanged managed record, with a distinct role/record label.
 await a.getByRole('button',{name:'Return to managed record',exact:true}).click();await a.locator('#record-context').waitFor();
 assert.equal(await a.locator('.signed-in-role').textContent(),'Brad: managed business record');
 assert.match(await a.locator('#record-context').textContent(),/Business: Sample Service Workshop/);
 assert.equal(await a.locator('#shared-response').count(),0);
 const managed=await a.evaluate(async()=>(await (await fetch('/api/record')).json()).answers['business.name'].value);
 assert.equal(managed,'Sample Service Workshop');
 assert.equal(errors.length,0,errors.join('\n'));fs.writeFileSync(output+'/RESULTS.json',JSON.stringify({passed:true,checks:['one-link admin sign-in selects response','distinct role/business/response/local-only labels','managed return and separation','two independent sessions','parallel fields','saved update polling','presence and lock contention','active draft and caret preservation','offline retry','reload draft recovery','stale conflict review and recovery','lost confirmation idempotent retry','real stale-lock expiry','admin consent denied','conditional hide/show retention','stable repeated field','plain history labels and values','history restore interface','desktop/mobile render and visible save status'],pageErrors:errors},null,2));console.log('Browser collaboration checks PASS');
}catch(error){fs.writeFileSync(output+'/FAILURE.json',JSON.stringify({error:error.message,notice:await c.locator('#notice').textContent({timeout:1000}).catch(()=>null),state:await c.locator('#save-state').textContent({timeout:1000}).catch(()=>null),errors},null,2));await c.screenshot({path:output+'/failure.png',fullPage:true}).catch(()=>{});throw error;}finally{await browser.close();}})().catch(e=>{console.error(e);process.exitCode=1;});

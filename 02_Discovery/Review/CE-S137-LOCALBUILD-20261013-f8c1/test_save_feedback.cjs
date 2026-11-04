/* Local synthetic browser checks. Access configuration and images stay in the caller's evidence folder. */
const {chromium}=require(process.env.CE_PLAYWRIGHT_MODULE||'/Users/admin/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/playwright');
const fs=require('node:fs');
const assert=require('node:assert/strict');
const config=JSON.parse(fs.readFileSync(process.env.CE_COLLAB_TEST_CONFIG));
const output=process.env.CE_SAVE_FEEDBACK_OUTPUT;
assert.ok(output,'A fresh evidence folder must be supplied');
fs.mkdirSync(output,{recursive:true});
(async()=>{
 const browser=await chromium.launch({headless:true,executablePath:process.env.CE_CHROME_PATH||'/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'});
 const ac=await browser.newContext({viewport:{width:1440,height:900}}),cc=await browser.newContext({viewport:{width:1440,height:900}});
 const a=await ac.newPage(),c=await cc.newPage(),errors=[],checks=[];
 for(const page of [a,c])page.on('pageerror',e=>errors.push(e.message));
 const box=(page,id)=>page.locator('[data-save-feedback="answers/'+id+'"]');
 const input=(page,id)=>page.locator('#question-'+id.replaceAll('.','-'));
 const message=(page,id)=>box(page,id).locator(':scope > .answer-save-status');
 const go=async(page,id)=>{const sel=page.locator('#section-select');if(await sel.isVisible())await sel.selectOption(id);else {const label=await sel.locator('option[value="'+id+'"]').textContent();await page.locator('#navigation').getByRole('button',{name:label.replace(' · ',' ')}).click();}};
 const edit=async(page,id)=>{await box(page,id).getByRole('button',{name:'Edit',exact:true}).click();await page.waitForFunction(id=>!document.getElementById('question-'+id.replaceAll('.','-'))?.disabled,id);};
 const status=async(page,text)=>page.waitForFunction(text=>document.querySelector('#save-state').textContent===text,text);
 const inline=async(page,id,text)=>{await page.waitForFunction(({id,text})=>document.querySelector('[data-save-feedback="answers/'+id+'"] > .answer-save-status')?.textContent===text,{id,text});assert.equal(await message(page,id).isVisible(),true);};
 const scroll=async(page,id)=>{await input(page,id).evaluate(el=>{window.scrollTo({top:window.scrollY+el.getBoundingClientRect().top,behavior:'instant'});});await page.waitForFunction(()=>document.querySelector('#save-state').getBoundingClientRect().bottom<=0);};
 try{
  await a.goto(config.admin);await c.goto(config.client);
  for(const page of [a,c]){await page.locator('#shared-response').waitFor();await go(page,'business');}
  // A delayed real reply makes the Saving state observable, rather than substituting a fake success.
  for(const [page,context,id,value] of [[a,ac,'business.name','Feedback host answer'],[c,cc,'business.work','Feedback client answer']]){
   await edit(page,id);await scroll(page,id);
   await context.route('**/api/collab/patch',async route=>{await new Promise(resolve=>setTimeout(resolve,450));await route.continue();});
   await input(page,id).fill(value);await inline(page,id,'Unsaved changes');
   await inline(page,id,'Saving…');await status(page,'Saved');await inline(page,id,'Answers saved');
   assert.equal(await input(page,id).inputValue(),value);
   assert.equal(await input(page,id).evaluate(el=>document.activeElement===el),true);
   await context.unroute('**/api/collab/patch');
   await page.screenshot({path:output+(page===a?'/host-saved.png':'/client-saved.png')});
  }
  checks.push('Both roles: inline unsaved/saving/confirmed saved with header above viewport; typing focus retained');
  await c.waitForFunction(()=>document.querySelector('#question-business-name').value==='Feedback host answer');
  await a.waitForFunction(()=>document.querySelector('#question-business-work').value==='Feedback client answer');
  // An unrelated incoming change must preserve the active answer, caret and inline feedback.
  await input(c,'business.work').focus();await input(c,'business.work').evaluate(el=>el.setSelectionRange(4,4));
  await input(a,'business.name').fill('Remote feedback update');await status(a,'Saved');
  await c.waitForFunction(()=>document.querySelector('#question-business-name').value==='Remote feedback update');
  assert.equal(await input(c,'business.work').evaluate(el=>el.selectionStart),4);await inline(c,'business.work','Answers saved');
  checks.push('Incoming update preserves active answer/caret and confirmed feedback');
  await cc.route('**/api/collab/patch',route=>route.fulfill({status:503,contentType:'application/json',body:JSON.stringify({error:'Synthetic save unavailable.'})}));
  await input(c,'business.work').fill('Failed save draft');await status(c,'Save failed');
  await inline(c,'business.work','Save failed. Your changes are not confirmed saved.');
  assert.equal(await input(c,'business.work').inputValue(),'Failed save draft');
  assert.notEqual(await a.locator('#question-business-work').inputValue(),'Failed save draft');
  await c.screenshot({path:output+'/client-save-failed.png'});await cc.unroute('**/api/collab/patch');
  await c.getByRole('button',{name:'Save answers',exact:true}).click();await status(c,'Saved');await scroll(c,'business.work');await inline(c,'business.work','Answers saved');
  checks.push('Rejected save never shows saved; draft retained and explicit retry confirms success');
  await cc.setOffline(true);await input(c,'business.work').fill('Offline feedback draft');await status(c,'Offline');
  await inline(c,'business.work','Offline. Your changes are not confirmed saved.');
  assert.equal(await input(c,'business.work').inputValue(),'Offline feedback draft');
  await cc.setOffline(false);await status(c,'Saved');await inline(c,'business.work','Answers saved');
  checks.push('Offline draft remains visible and is confirmed only after reconnect/save');
  await c.setViewportSize({width:390,height:844});await scroll(c,'business.work');await inline(c,'business.work','Answers saved');
  const bounds=await message(c,'business.work').boundingBox();assert.ok(bounds.y>=0&&bounds.y+bounds.height<=844,'Inline message fits mobile viewport');
  assert.equal(await c.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),true);
  assert.equal(await message(c,'business.work').getAttribute('role'),'status');
  assert.match(await input(c,'business.work').getAttribute('aria-describedby'),/save-feedback-answers-business-work/);
  await c.screenshot({path:output+'/client-mobile-saved.png'});
  checks.push('390 px mobile: inline confirmation fits viewport, no horizontal overflow, accessible status and field description');
  // Done and conditional rerenders must not remove the last edited question's confirmation.
  await box(c,'business.work').getByRole('button',{name:'Done',exact:true}).click();await inline(c,'business.work','Answers saved');
  await go(c,'ai');await edit(c,'ai.business');await input(c,'ai.business').selectOption('No');await status(c,'Saved');await inline(c,'ai.business','Answers saved');
  assert.equal(await c.locator('#question-ai-business-detail').count(),0);
  checks.push('Done and conditional select rerender preserve inline confirmation');
  await go(c,'work');const workflow=c.locator('[data-object-id="workflow-main"]');await workflow.locator('summary').first().click();
  const task=workflow.locator('[data-object-id="task-intake"]');await task.locator('summary').first().click();
  const taskbox=task.locator('[data-shared-fields]').filter({has:c.getByLabel('Task name',{exact:true})});
  await taskbox.getByRole('button',{name:'Edit',exact:true}).click();await taskbox.getByLabel('Task name',{exact:true}).fill('Inline repeated answer');await status(c,'Saved');
  assert.equal(await taskbox.locator(':scope > .answer-save-status').textContent(),'Answers saved');
  checks.push('Repeated workflow answer uses the same inline save state');
  await a.getByRole('button',{name:'Return to managed record',exact:true}).click();await a.locator('#record-context').waitFor();await go(a,'business');
  assert.equal(await input(a,'business.name').inputValue(),'Sample Service Workshop');
  await input(a,'business.work').fill('Managed inline answer');await inline(a,'business.work','Unsaved changes');
  await ac.route('**/api/save',route=>route.fulfill({status:503,contentType:'application/json',body:JSON.stringify({error:'Synthetic managed save unavailable.'})}));
  await a.getByRole('button',{name:'Save answers',exact:true}).click();await status(a,'Save failed');await scroll(a,'business.work');await inline(a,'business.work','Save failed. Your changes are not confirmed saved.');
  await ac.unroute('**/api/save');await a.getByRole('button',{name:'Save answers',exact:true}).click();
  await a.waitForFunction(()=>document.querySelector('#save-state').textContent.startsWith('All changes saved'));await scroll(a,'business.work');await inline(a,'business.work','Answers saved');
  checks.push('Managed record stays separate; manual save success/failure also displays beside the answer');
  assert.deepEqual(errors,[]);fs.writeFileSync(output+'/RESULTS.json',JSON.stringify({passed:true,checks,pageErrors:errors},null,2)+'\n');console.log('Save feedback browser checks PASS ('+checks.length+' groups)');
 }catch(error){fs.writeFileSync(output+'/FAILURE.json',JSON.stringify({message:error.message,pageErrors:errors},null,2)+'\n');await a.screenshot({path:output+'/failure-host.png'}).catch(()=>{});await c.screenshot({path:output+'/failure.png'}).catch(()=>{});throw error;}
 finally{await browser.close();}
})().catch(error=>{console.error(error);process.exitCode=1;});

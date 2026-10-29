const { chromium } = require('/Users/admin/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/playwright');
const fs=require('fs'),path=require('path'),assert=require('assert/strict');
(async()=>{
const out=path.resolve('01_Brand_System/Review/CE-S056');
const browser=await chromium.launch({channel:'chrome',headless:true});
const page=await browser.newPage({viewport:{width:1440,height:1000}});
const errors=[],external=[];
page.on('pageerror',e=>errors.push(e.message));page.on('request',r=>{if(!r.url().startsWith('http://127.0.0.1:8766/'))external.push(r.url())});
const response=await page.goto('http://127.0.0.1:8766/');assert.equal(response.status(),200);
const results={httpStatus:response.status(),interactions:{},responsive:{}};
const geometry=()=>page.evaluate(()=>({overflow:document.documentElement.scrollWidth>innerWidth,images:[...document.images].every(i=>i.complete&&i.naturalWidth>0),clippedText:[...document.querySelectorAll('button,h1,h2,h3,h4,p,summary')].filter(e=>e.clientWidth&&e.scrollWidth>e.clientWidth+1).map(e=>e.textContent.slice(0,100))}));
results.responsive[1440]=await geometry();
await page.screenshot({path:path.join(out,'desktop.png'),fullPage:true});await page.screenshot({path:path.join(out,'desktop-first-screen.png')});
await page.keyboard.press('Tab');assert(await page.locator('.skip').evaluate(e=>document.activeElement===e));await page.keyboard.press('Enter');assert(await page.locator('#main').evaluate(e=>document.activeElement===e));results.interactions.skip=true;
for(const [group,target,keys] of [['part','part-title',['knowledge','instructions','training','improvement']],['task','task-title',['email','document','knowledge']],['start','start-title',['new','trying','next']],['step','process-title-detail',['0','1','2','3']]]){
const texts=[];for(const key of keys){await page.locator(`[data-${group}="${key}"]`).click();assert.equal(await page.locator(`[data-${group}][aria-pressed="true"]`).count(),1);texts.push(await page.locator('#'+target).textContent());}assert.equal(new Set(texts).size,keys.length);results.interactions[group]=texts;
}
await page.locator('#next-step').click();assert.equal(await page.locator('[data-step="0"]').getAttribute('aria-pressed'),'true');await page.locator('#next-step').click();assert.equal(await page.locator('[data-step="1"]').getAttribute('aria-pressed'),'true');results.interactions.nextCycle=true;
await page.locator('[data-part="training"]').focus();await page.keyboard.press('Enter');assert.equal(await page.locator('[data-part="training"]').getAttribute('aria-pressed'),'true');await page.locator('[data-task="document"]').focus();await page.keyboard.press('Space');assert.equal(await page.locator('[data-task="document"]').getAttribute('aria-pressed'),'true');results.interactions.keyboardSelection=true;
for(const button of await page.locator('[data-contact]').all()){await button.click();assert(await page.locator('dialog').evaluate(e=>e.open));await page.keyboard.press('Escape');assert(await page.locator('dialog').evaluate(e=>!e.open));assert(await button.evaluate(e=>e===document.activeElement));}
await page.locator('[data-contact]').first().click();await page.locator('dialog .button.close').click();assert(await page.locator('dialog').evaluate(e=>!e.open));results.interactions.dialogAllTriggersEscapeCloseFocus=true;
await page.locator('[data-contact]').first().click();for(let i=0;i<5;i++){await page.keyboard.press('Tab');assert(await page.evaluate(()=>document.querySelector('dialog').contains(document.activeElement)));}await page.keyboard.press('Escape');results.interactions.dialogFocusContained=true;
for(const detail of await page.locator('details').all()){await detail.locator('summary').click();assert(await detail.evaluate(e=>e.open));await detail.locator('summary').click();}results.interactions.allFaq=true;
results.brokenFragments=await page.locator('a[href^="#"]').evaluateAll(links=>links.map(a=>a.hash).filter(h=>h&&!document.getElementById(h.slice(1))));assert.equal(results.brokenFragments.length,0);
for(const width of [320,390,550,768,850,1024]){await page.setViewportSize({width,height:844});results.responsive[width]=await geometry();for(const group of ['part','task','start','step']){for(const button of await page.locator(`[data-${group}]`).all()){await button.click();const g=await geometry();assert(!g.overflow,`${width}/${group} overflow`);assert.equal(g.clippedText.length,0,`${width}/${group} clipped text`);}}}
for(const group of ['part','task','start','step'])await page.locator(`[data-${group}]`).first().click();
await page.setViewportSize({width:390,height:844});await page.evaluate(()=>scrollTo(0,0));await page.screenshot({path:path.join(out,'mobile-first-screen.png')});await page.screenshot({path:path.join(out,'mobile.png'),fullPage:true});
await page.locator('[data-contact]').first().click();assert(await page.locator('dialog').evaluate(e=>e.open));await page.keyboard.press('Escape');results.interactions.mobileDialog=true;
await page.locator('.engine-visual').screenshot({path:path.join(out,'mobile-diagram.png')});await page.locator('.process-detail').screenshot({path:path.join(out,'mobile-process.png')});
await page.setViewportSize({width:1440,height:1000});await page.locator('.process').screenshot({path:path.join(out,'desktop-process.png')});
await page.emulateMedia({reducedMotion:'reduce'});assert.equal(await page.evaluate(()=>getComputedStyle(document.documentElement).scrollBehavior),'auto');results.reducedMotion=true;
results.forms=await page.locator('form').count();results.storage=await page.evaluate(()=>({local:localStorage.length,session:sessionStorage.length}));assert.equal(results.forms,0);assert.equal(results.storage.local,0);assert.equal(results.storage.session,0);
results.errors=errors;results.externalRequests=external;assert.equal(errors.length,0);assert.equal(external.length,0);
for(const [width,g] of Object.entries(results.responsive)){assert(!g.overflow,`${width} overflow`);assert(g.images,`${width} images`);assert.equal(g.clippedText.length,0,`${width} clipped text`);}
const noJs=await browser.newPage({javaScriptEnabled:false,viewport:{width:390,height:844}});await noJs.goto('http://127.0.0.1:8766/');assert(await noJs.locator('h1').isVisible());assert(await noJs.locator('.no-script').isVisible());results.noJsReadable=true;
results.limits=['System font fallback; final brand typography unapproved','No screen-reader, actual browser zoom, real-device or participant trial','No live AI, contact collection, sending, storage or publishing'];
fs.writeFileSync(path.join(out,'BROWSER_CHECKS.json'),JSON.stringify(results,null,2));console.log(JSON.stringify(results,null,2));await browser.close();
})().catch(error=>{console.error(error);process.exit(1)});

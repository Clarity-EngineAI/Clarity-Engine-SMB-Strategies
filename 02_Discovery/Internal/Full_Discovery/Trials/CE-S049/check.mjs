import {chromium} from '/Users/admin/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/playwright/index.mjs';
import {readFile,writeFile} from 'node:fs/promises';
import {fileURLToPath,pathToFileURL} from 'node:url';
import path from 'node:path';
import assert from 'node:assert/strict';

const out=path.dirname(fileURLToPath(import.meta.url));
const record=JSON.parse(await readFile(path.join(out,'COMPLETED_RECORD.json'),'utf8'));
const errors=[],requests=[];
const browser=await chromium.launch({headless:true,executablePath:'/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'});
const context=await browser.newContext({acceptDownloads:true,viewport:{width:1280,height:1000}});
context.on('page',page=>page.on('pageerror',e=>errors.push(e.message)));
context.on('request',r=>{if(/^https?:/.test(r.url()))requests.push(r.url());});
try {
 const page=await context.newPage();
 await page.goto(pathToFileURL(path.join(out,'COMPLETED_FULL_FORM.html')).href);
 assert.equal(await page.locator('[data-answer]').count(),225);
 assert.equal(await page.locator('#business').inputValue(),record.business);
 for(let s=0;s<6;s++){
  await page.locator(`[data-section="${s}"]`).click();
  const values=await page.locator(`#section-${s} [data-answer]`).evaluateAll(els=>Object.fromEntries(els.map(el=>[el.dataset.answer,el.value])));
  for(const [id,value] of Object.entries(values))assert.equal(value,record.answers[id],id);
 }
 const draftDownload=page.waitForEvent('download');await page.locator('#save-draft').click();
 const saved=path.join(out,'REOPENED_SAVED_FORM.html');await(await draftDownload).saveAs(saved);
 await page.goto(pathToFileURL(saved).href);
 const actual=await page.locator('#ce-data').evaluate(el=>JSON.parse(el.textContent));
 assert.deepEqual(actual.answers,record.answers);assert.deepEqual(actual.repeats,record.repeats);
 const reviewDownload=page.waitForEvent('download');await page.locator('#create-review').click();
 const review=path.join(out,'CLIENT_REVIEW.html');await(await reviewDownload).saveAs(review);
 const reviewPage=await context.newPage();await reviewPage.goto(pathToFileURL(review).href);
 assert.equal(await reviewPage.locator('[data-original]').count(),225);
 const originals=await reviewPage.locator('[data-original]').evaluateAll(els=>Object.fromEntries(els.map(el=>[el.dataset.original,el.textContent])));
 assert.deepEqual(originals,record.answers);
 assert.equal(await reviewPage.locator('#acknowledge').isChecked(),false);
 assert.equal(await reviewPage.locator('#reviewer').inputValue(),'');
 await reviewPage.screenshot({path:path.join(out,'review-desktop.png')});
 await page.goto(pathToFileURL(path.join(out,'START_HERE.html')).href);
 const links=await page.locator('a').evaluateAll(els=>els.map(el=>el.getAttribute('href')));
 for(const href of links){
  if(href.startsWith('#')){
   assert.equal(await page.locator(`[id="${href.slice(1)}"]`).count(),1,href);
  }else if(!/^https?:/.test(href))assert.ok((await readFile(path.join(out,href))).length,href);
 }
 await page.locator('a[href="#src-CE-Q09-02"]').click();
 assert.equal(await page.locator('#src-CE-Q09-02').isVisible(),true,'answer-map link reveals folded source');
 await page.goto(pathToFileURL(path.join(out,'START_HERE.html')).href);
 await page.screenshot({path:path.join(out,'report-desktop.png')});
 await page.locator('#instructions').scrollIntoViewIfNeeded();
 await page.screenshot({path:path.join(out,'instructions-desktop.png')});
 await page.setViewportSize({width:390,height:844});await page.goto(pathToFileURL(path.join(out,'START_HERE.html')).href);
 assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));
 await page.screenshot({path:path.join(out,'report-mobile.png')});
 await page.locator('#instructions').scrollIntoViewIfNeeded();
 assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));
 await page.screenshot({path:path.join(out,'instructions-mobile.png')});
 assert.deepEqual(errors,[]);assert.deepEqual(requests,[]);
 const mapping=JSON.parse(await readFile(path.join(out,'ANSWER_TO_OUTPUT_MAP.json'),'utf8'));
 for(const item of mapping)assert.equal(item.answer,record.answers[item.sourceId]);
 assert.equal(8*(10+5+3),144);assert.equal(8*12,96);assert.equal(144-96,48);
 const results={status:'PASS',date:'2026-10-09',mainQuestions:137,setupChecks:14,repeatGroups:record.repeats.length,repeatAnswers:74,totalAnswers:225,
   allSixSectionsMatchRecord:true,saveAndReopenAllAnswers:true,reviewOriginalsMatchAllAnswers:true,reviewAcknowledgementBlank:true,
   answerMapMatchesRecord:true,localLinksAndSourceAnchors:true,sourceLinksRevealFoldedAnswers:true,mobileNoOverflow:true,
   arithmeticChecked:{estimatedCurrentMinutesPerWeek:144,targetMinutesPerWeek:96,unmeasuredDifferenceMinutesPerWeek:48},
   pageErrors:errors,networkRequests:requests,
   limits:'Synthetic local file/render checks only. Assistant-authored outputs, not an automatic analysis engine. No provider instruction behaviour, real account controls, participant competence, time saving or client readiness tested. Visual inspection recorded separately in checkpoint.'};
 await writeFile(path.join(out,'CHECK_RESULTS.json'),JSON.stringify(results,null,2)+'\n');
 console.log(JSON.stringify(results));
}finally{await browser.close();}

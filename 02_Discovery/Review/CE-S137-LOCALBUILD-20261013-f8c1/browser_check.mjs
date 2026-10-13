import {chromium} from '/Users/admin/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/playwright/index.mjs';
import {readFile,mkdir,writeFile,stat} from 'node:fs/promises';
import assert from 'node:assert/strict';
import path from 'node:path';
import {fileURLToPath} from 'node:url';
const root=path.dirname(fileURLToPath(import.meta.url)),out=path.join(root,'Tests/browser-final');await mkdir(out,{recursive:true});
const key=(await readFile(path.join(root,'.local/walkthrough.admin-key'),'utf8')).trim();
const browser=await chromium.launch({headless:true,executablePath:'/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'});
const context=await browser.newContext({viewport:{width:1440,height:1000},acceptDownloads:true});const page=await context.newPage(),errors=[],external=[];
page.on('pageerror',e=>errors.push(e.message));page.on('request',r=>{if(/^https?:/.test(r.url())&&!r.url().startsWith('http://127.0.0.1:8767/'))external.push(r.url());});
await page.goto('http://127.0.0.1:8767/access?key='+key);await page.getByRole('button',{name:'10 Summary and next step',exact:true}).click();
assert.equal(await page.getByLabel('What was not checked or could not be seen?',{exact:true}).inputValue(),'');
await page.getByRole('button',{name:'Show permitted report and diagrams',exact:true}).click();await page.getByText('Source answer version 2',{exact:true}).waitFor();
assert.equal(await page.locator('.output svg').count(),9);
const reportDetails=page.locator('.output details').filter({has:page.locator('summary').filter({hasText:'Discovery report, findings and project plan'})}).first();
assert.ok(await reportDetails.count());
await page.locator('.output').scrollIntoViewIfNeeded();await page.screenshot({path:path.join(out,'summary-desktop.png')});
await page.setViewportSize({width:390,height:844});await page.locator('.output').scrollIntoViewIfNeeded();await page.screenshot({path:path.join(out,'summary-mobile.png')});
assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));
await page.locator('.diagram-scroll').first().focus();assert.equal(await page.evaluate(()=>document.activeElement.className),'diagram-scroll');await page.keyboard.press('ArrowRight');
const files=[];const select=page.getByLabel('Workflow diagrams',{exact:true});
for(const scope of ['wf_service','all']){
 const options=await select.locator('option').evaluateAll(opts=>opts.map(o=>({value:o.value,label:o.label})));const choice=scope==='all'?'all':options.find(o=>o.value!=='all').value;await select.selectOption(choice);
 for(const fmt of ['PDF','PNG','SVG']){
  const pending=page.waitForEvent('download');await page.getByRole('button',{name:'Download '+fmt,exact:true}).click();const dl=await pending;const target=path.join(out,(scope==='all'?'all-':'selected-')+dl.suggestedFilename());await dl.saveAs(target);assert.ok((await stat(target)).size>0);files.push(path.basename(target));
 }
}
for(const fmt of ['PDF','HTML']){const pending=page.waitForEvent('download');await page.getByRole('button',{name:'Report '+fmt,exact:true}).click();const dl=await pending;const target=path.join(out,dl.suggestedFilename());await dl.saveAs(target);files.push(path.basename(target));}
await page.getByRole('button',{name:'02 Your business',exact:true}).click();await page.getByLabel('What is the business called?',{exact:true}).focus();await page.keyboard.press('Tab');assert.ok(await page.evaluate(()=>document.activeElement.tagName==='SELECT'));
assert.deepEqual(errors,[]);assert.deepEqual(external,[]);
await writeFile(path.join(out,'RESULTS.json'),JSON.stringify({status:'PASS',sourceRevision:2,uiScriptErrors:errors,externalRequests:external,diagramPanels:9,limitsEmpty:true,desktop:[1440,1000],mobile:[390,844],mobileNoOverflow:true,keyboardQuestionAndScrollableDiagram:true,actualDownloadedFiles:files,limits:'Neutral walkthrough only. Chrome desktop and emulated mobile sizes; no physical device, screen-reader or participant trial.'},null,2));
await browser.close();console.log('PASS: rendered report and diagrams, empty review limits, mobile, keyboard and eight actual downloads.');

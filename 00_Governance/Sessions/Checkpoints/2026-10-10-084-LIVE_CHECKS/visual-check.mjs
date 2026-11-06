import {chromium} from '/Users/admin/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/playwright/index.mjs';
import {readFile,writeFile,access,mkdir} from 'node:fs/promises';
import {fileURLToPath} from 'node:url';
import assert from 'node:assert/strict';
const dir=new URL('./',import.meta.url);await mkdir(new URL('visuals/',dir),{recursive:true});
const browser=await chromium.launch({headless:true,executablePath:'/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'});
const context=await browser.newContext();const page=await context.newPage();
const errors=[],external=[];page.on('pageerror',e=>errors.push(e.message));page.on('request',r=>{if(/^https?:/.test(r.url()))external.push(r.url());});
const results={route:'isolated headless Chrome for saved local HTML files',pages:[],errors,externalRequests:external};
try{
 for(const caseId of ['case-a','case-b']){
  const files=['01-business-summary.html','02-priority-report.html','03-setup-workbook.html','04-ai-configuration.html','05-quick-guide.html','06-background.html'];
  for(const file of files){
   const url=new URL(caseId+'/'+file,dir);let linksChecked=0;
   for(const width of [1360,390]){
    await page.setViewportSize({width,height:1000});await page.goto(url.href);await page.waitForLoadState('load');
    const metrics=await page.evaluate(()=>({width:innerWidth,content:document.documentElement.scrollWidth,h1:document.querySelector('h1')?.textContent,headings:[...document.querySelectorAll('h2')].map(x=>x.textContent),links:[...document.querySelectorAll('a')].map(a=>a.getAttribute('href')),bodyHeight:document.body.scrollHeight}));
    assert.ok(metrics.content<=width,caseId+'/'+file+' horizontal overflow '+width);
    for(const href of metrics.links){
     const target=new URL(href,url);assert.equal(target.protocol,'file:');await access(fileURLToPath(target));
     if(target.hash){const id=decodeURIComponent(target.hash.slice(1));assert.ok(await page.locator('[id="'+id+'"]').count());}
     linksChecked++;
    }
    await page.screenshot({path:fileURLToPath(new URL('visuals/'+caseId+'-'+file.replace('.html','')+'-'+width+'.png',dir)),fullPage:file!=='06-background.html'});
    results.pages.push({case:caseId,file,width,horizontalOverflow:false,heading:metrics.h1,height:metrics.bodyHeight,linkChecks:linksChecked});
   }
   if(file==='05-quick-guide.html'){
    await page.keyboard.press('Tab');const focused=await page.evaluate(()=>document.activeElement?.tagName);assert.equal(focused,'A');
    await page.locator('footer a').click();assert.ok(page.url().endsWith('06-background.html'));
    const text=await page.locator('body').innerText();assert.ok(text.includes(caseId==='case-a'?'Made-up enquiry':'Invented event sheet for this test'));
   }
  }
 }
 await page.setViewportSize({width:1360,height:1000});await page.goto(new URL('START_HERE.html',dir).href);
 await page.screenshot({path:fileURLToPath(new URL('visuals/index-desktop.png',dir)),fullPage:true});
 assert.deepEqual(errors,[]);assert.deepEqual(external,[]);
 await writeFile(new URL('VISUAL_CHECK_RESULTS.json',dir),JSON.stringify(results,null,2)+'\n');
 console.log(JSON.stringify({savedPages:results.pages.length,pageErrors:errors.length,externalRequests:external.length,keyboardAndPracticeLinks:'pass',visuals:'visuals/'}));
}finally{await browser.close();}

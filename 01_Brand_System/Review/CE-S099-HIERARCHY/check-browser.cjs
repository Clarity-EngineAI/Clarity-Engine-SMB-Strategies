const { chromium }=require('/Users/admin/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/playwright');
const fs=require('fs');const path=require('path');
const out=__dirname;const base='http://127.0.0.1:8099/';
(async()=>{const browser=await chromium.launch({executablePath:'/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',headless:true});
const results={layouts:[],interaction:[],errors:[]};
for(const route of ['index.html','services.html']){
const page=await browser.newPage();page.on('pageerror',e=>results.errors.push(route+': '+e.message));
for(const width of [320,360,390,600,768,991,992,1024,1440,1920]){
await page.setViewportSize({width,height:1000});await page.goto(base+route);await page.evaluate(async()=>{await document.fonts.ready;await Promise.all([...document.images].map(i=>{i.loading='eager';return i.decode().catch(()=>{});}));});
const state=await page.evaluate(()=>({overflow:document.documentElement.scrollWidth>innerWidth,broken:[...document.images].filter(i=>!i.naturalWidth).map(i=>i.src),outside:[...document.querySelectorAll('main h1,main h2,main h3,main button,main p')].filter(e=>{if(!e.getClientRects().length)return false;const r=e.getBoundingClientRect();return r.left < -1||r.right>innerWidth+1}).map(e=>e.className||e.tagName)}));
results.layouts.push({route,width,...state});
if([390,1440].includes(width)){
await page.addStyleTag({content:'html{scroll-behavior:auto!important}.home-v8:before{display:none!important}.skip{visibility:hidden!important}'});
await page.screenshot({path:path.join(out,route.replace('.html','')+'-'+width+'.png'),fullPage:true});
if(width===1440&&route==='index.html')for(const sel of ['.discover-chapter','.create-chapter','.check-chapter','.use-chapter']){if(await page.locator(sel).count()) await page.locator(sel).screenshot({path:path.join(out,sel.slice(1)+'.png')});}
}
}
if(route==='index.html'){
await page.setViewportSize({width:390,height:844});await page.goto(base+route);
for(const tab of await page.locator('[data-task]').all()){await tab.click();results.interaction.push({task:await tab.getAttribute('id'),visible:await page.locator('#'+await tab.getAttribute('aria-controls')).isVisible()});}
await page.locator('[data-task]').first().focus();await page.keyboard.press('End');results.interaction.push({taskKeyboardEnd:await page.locator('[data-task]').last().getAttribute('aria-selected')});
await page.locator('.review-reveal').click();results.interaction.push({finding:await page.locator('#review-finding').isVisible()});
for(const width of [320,390,768,1024,1440]){await page.setViewportSize({width,height:1000});for(const button of await page.locator('[data-cover]').all()){await button.click();await page.waitForTimeout(450);const cover=await page.locator('.book.is-picked').boundingBox();results.interaction.push({cover:await button.getAttribute('data-cover'),width,inside:cover.x>=0&&cover.x+cover.width<=width});}}
}else{
for(const tab of await page.locator('.tool-tabs button').all()){await tab.click();results.interaction.push({tool:await tab.getAttribute('id'),visible:await page.locator('#'+await tab.getAttribute('aria-controls')).isVisible()});}
await page.locator('.tool-tabs button').first().focus();await page.keyboard.press('End');results.interaction.push({toolKeyboardEnd:await page.locator('.tool-tabs button').last().getAttribute('aria-selected')});
}
await page.close();
const fallback=await browser.newPage({javaScriptEnabled:false});await fallback.goto(base+route);
results.interaction.push({route,fallbackVisible:await fallback.locator(route==='index.html'?'.task-panel':'.tool-panel').evaluateAll(es=>es.every(e=>getComputedStyle(e).display!=='none'))});await fallback.close();
const file=await browser.newPage({reducedMotion:'reduce'});await file.goto('file://'+path.resolve('01_Brand_System/Website_Mockup_v8',route));results.interaction.push({route,directFileReady:await file.evaluate(()=>document.documentElement.classList.contains(document.body.classList.contains('home-v8')?'experience-ready':'tools-ready'))});await file.close();
}
fs.writeFileSync(path.join(out,'BROWSER_CHECKS.json'),JSON.stringify(results,null,2));console.log(JSON.stringify(results));await browser.close();})();

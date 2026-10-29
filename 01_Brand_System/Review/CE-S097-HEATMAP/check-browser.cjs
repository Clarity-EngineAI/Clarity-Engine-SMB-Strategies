const {chromium} = require('/Users/admin/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/playwright');
const fs=require('fs');const path=require('path');
const output=__dirname;
(async()=>{
 const browser=await chromium.launch({executablePath:'/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',headless:true});
 const page=await browser.newPage({viewport:{width:1440,height:1050},deviceScaleFactor:1});
 const errors=[],failed=[],external=[];
 page.on('pageerror',e=>errors.push(e.message));page.on('requestfailed',r=>failed.push(r.url()));
 page.on('request',r=>{if(!r.url().startsWith('http://127.0.0.1:8097')&&!r.url().startsWith('data:'))external.push(r.url())});
 await page.goto('http://127.0.0.1:8097',{waitUntil:'networkidle'});await page.evaluate(async()=>{await document.fonts.ready;for(const im of document.images){im.loading='eager';try{await im.decode()}catch{}}});
 const widths=[320,360,390,480,600,601,768,991,992,1024,1200,1440,1600,1920];const layouts=[];
 for(const width of widths){
  await page.setViewportSize({width,height:1050});await page.waitForTimeout(80);
  layouts.push(await page.evaluate(()=>{
   const vw=innerWidth;const bounds=e=>{const r=e.getBoundingClientRect();return {x:r.x,y:r.y,w:r.width,h:r.height,right:r.right}};
   return {width:vw,scrollWidth:document.documentElement.scrollWidth,images:[...document.images].filter(e=>!e.complete||!e.naturalWidth).map(e=>e.src),overflow:[...document.querySelectorAll('main *')].filter(e=>{const r=e.getBoundingClientRect();return r.width&&r.height&&(r.x< -1||r.right>vw+1)}).map(e=>({tag:e.tagName,class:e.className,...bounds(e)})),h1:bounds(document.querySelector('h1')),scene:bounds(document.querySelector('.human-scene')),book:bounds(document.querySelector('.handover-desk')),headingFont:getComputedStyle(document.querySelector('h1')).fontFamily,bodyFont:getComputedStyle(document.body).fontFamily};
  }));
 }
 await page.setViewportSize({width:1440,height:1050});
 await page.addStyleTag({content:'html{scroll-behavior:auto!important}.home-v8:before{display:none!important}'});
 await page.screenshot({path:path.join(output,'desktop-full.png'),fullPage:true});
 for(const selector of ['.v6-hero','#discover','#create','#check','#use','.closing-chapter'])await page.locator(selector).screenshot({path:path.join(output,'desktop-'+selector.replace(/[.#]/g,'')+'.png')});
 const interactions=[];
 for(const key of ['reply','notes','steps']){
  await page.locator('#task-'+key).click();
  interactions.push({task:key,selected:await page.locator('#task-'+key).getAttribute('aria-selected'),panelVisible:await page.locator('#panel-'+key).isVisible(),visiblePanels:await page.locator('.task-panel:visible').count()});
 }
 await page.locator('#task-steps').focus();await page.keyboard.press('ArrowDown');
 interactions.push({keyboardWrap:await page.locator('#task-reply').evaluate(e=>document.activeElement===e),selected:await page.locator('#task-reply').getAttribute('aria-selected')});
 await page.keyboard.press('End'); interactions.push({keyboardEnd:await page.locator('#task-steps').evaluate(e=>document.activeElement===e)});
 await page.keyboard.press('Home'); interactions.push({keyboardHome:await page.locator('#task-reply').evaluate(e=>document.activeElement===e)});
 await page.locator('.review-reveal').focus();await page.keyboard.press('Enter');
 interactions.push({reviewExpanded:await page.locator('.review-reveal').getAttribute('aria-expanded'),findingVisible:await page.locator('#review-finding').isVisible(),highlight:await page.locator('.review-work').evaluate(e=>e.classList.contains('is-revealed'))});
 await page.waitForTimeout(400);await page.locator('#check').screenshot({path:path.join(output,'desktop-check-revealed.png')});
 await page.locator('.review-reveal').click();interactions.push({reviewClosed:!(await page.locator('#review-finding').isVisible())});
 for(const id of ['cover-workbook','cover-configuration','cover-guide']){
  await page.locator(`[data-cover="${id}"]`).click();
  interactions.push({cover:id,pressed:await page.locator(`[data-cover="${id}"]`).getAttribute('aria-pressed'),raised:await page.locator('#'+id).evaluate(e=>e.classList.contains('is-picked'))});
 }
 await page.locator('.handover-desk').evaluate(e=>{e.classList.remove('has-picked');e.querySelectorAll('.book').forEach(b=>b.classList.remove('is-picked'))});
 await page.setViewportSize({width:390,height:844});await page.evaluate(()=>scrollTo(0,0));
 await page.screenshot({path:path.join(output,'mobile-full.png'),fullPage:true});
 for(const selector of ['.v6-hero','#discover','#create','#check','#use','.closing-chapter'])await page.locator(selector).screenshot({path:path.join(output,'mobile-'+selector.replace(/[.#]/g,'')+'.png')});
 await page.locator('.menu-toggle').focus();await page.keyboard.press('Enter');interactions.push({menuOpen:await page.locator('.menu-toggle').getAttribute('aria-expanded')});
 await page.keyboard.press('Escape');interactions.push({menuClosed:await page.locator('.menu-toggle').getAttribute('aria-expanded'),focusReturned:await page.locator('.menu-toggle').evaluate(e=>e===document.activeElement)});
 const nojs=await browser.newContext({javaScriptEnabled:false,viewport:{width:390,height:844}});const fallback=await nojs.newPage();await fallback.goto('http://127.0.0.1:8097',{waitUntil:'networkidle'});
 const nojsResult=await fallback.evaluate(()=>({width:innerWidth,scrollWidth:document.documentElement.scrollWidth,visiblePanels:[...document.querySelectorAll('.task-panel')].filter(e=>e.getBoundingClientRect().height>0).length,findingVisible:document.querySelector('#review-finding').getBoundingClientRect().height>0,navVisible:document.querySelector('#main-nav').getBoundingClientRect().height>0}));
 const reduced=await browser.newContext({reducedMotion:'reduce',viewport:{width:1440,height:1050}});const rp=await reduced.newPage();await rp.goto('http://127.0.0.1:8097');await rp.locator('.brief-machine').scrollIntoViewIfNeeded();
 const reducedResult=await rp.evaluate(()=>({scrollBehavior:getComputedStyle(document.documentElement).scrollBehavior,animation:getComputedStyle(document.querySelector('.brief-core')).animationName}));
 const direct=await browser.newPage();await direct.goto('file://'+path.resolve('01_Brand_System/Website_Mockup_v8/index.html'));await direct.locator('#task-notes').click();await direct.evaluate(async()=>{for(const im of document.images){im.loading='eager';try{await im.decode()}catch{}}});const directResult={panelVisible:await direct.locator('#panel-notes').isVisible(),loadedImages:await direct.evaluate(()=>[...document.images].every(e=>e.complete&&e.naturalWidth>0))};
 const result={date:'2026-10-12',engine:'Installed Chrome, headless, Playwright',layouts,interactions,nojs:nojsResult,reducedMotion:reducedResult,directFile:directResult,errors,failed,external};fs.writeFileSync(path.join(output,'BROWSER_CHECKS.json'),JSON.stringify(result,null,2)+'\n');
 console.log(JSON.stringify({widths:layouts.map(x=>({w:x.width,scroll:x.scrollWidth,overflow:x.overflow.length,brokenImages:x.images.length})),interactions,nojs:nojsResult,reducedMotion:reducedResult,directFile:directResult,errors,failed,external},null,2));
 await browser.close();
})().catch(e=>{console.error(e);process.exit(1)});

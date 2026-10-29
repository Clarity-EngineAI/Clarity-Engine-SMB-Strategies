const {chromium} = require('/Users/admin/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/playwright');
const fs = require('fs'); const path = require('path');
const dir = __dirname; const url = 'http://127.0.0.1:8767/';
const roles = ['#hero-heading','.v6-hero-copy>p','.v6-hero-copy .button','.v6-overview h2','.overview-copy','.how-label','.process-card h3','.process-card p','.number-disc','.process-tag','.process-description p','.brand','#main-nav a','.v6-footer p'];
(async()=>{
 const browser = await chromium.launch({headless:true, executablePath:'/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'});
 const page = await browser.newPage({viewport:{width:1440,height:1000},colorScheme:'light',reducedMotion:'reduce'});
 const errors=[],failedRequests=[],externalRequests=[];
 page.on('pageerror',e=>errors.push(e.message));page.on('requestfailed',r=>failedRequests.push({url:r.url(),failure:r.failure()}));
 page.on('request',r=>{if(!r.url().startsWith(url))externalRequests.push(r.url())});
 await page.goto(url);await page.evaluate(async()=>{await document.fonts.ready;await Promise.all([...document.images].map(i=>i.decode()))});
 const checks=[];
 for(const width of [320,360,390,479,480,481,720,767,768,769,991,992,993,1024,1200,1440,1600]){
  await page.setViewportSize({width,height:1000});await page.evaluate(()=>scrollTo(0,0));
  const result=await page.evaluate(roles=>{
   const b=el=>{const r=el.getBoundingClientRect();return{x:r.x,y:r.y,width:r.width,height:r.height,right:r.right,bottom:r.bottom}};
   const styles=el=>{const c=getComputedStyle(el);return{font:c.fontFamily,weight:c.fontWeight,stretch:c.fontStretch,variation:c.fontVariationSettings,synthesis:c.fontSynthesis,size:c.fontSize,lineHeight:c.lineHeight,spacing:c.letterSpacing,padding:[c.paddingTop,c.paddingRight,c.paddingBottom,c.paddingLeft],gap:c.gap,maxWidth:c.maxWidth,loaded:document.fonts.check(c.fontWeight+' '+c.fontSize+' '+c.fontFamily.split(',')[0])}};
   const selectors=['.header','.hero-inner','#hero-heading','.v6-hero-copy','.v6-hero-copy p','.v6-hero-copy .button','.hero-collage','.v6-overview h2','.overview-copy-width','.clear-word img','.process-card','.process-card h3','.process-card i','.process-card p','.process-description','.process-tag','.process-tag i','.number-disc','.process-art'];
   const all=[...document.querySelectorAll('main *,header *,footer *')].filter(e=>e.getClientRects().length&&getComputedStyle(e).display!=='inline');
   const overflow=all.filter(e=>{const r=b(e);return r.x<-.5||r.right>innerWidth+.5}).map(e=>({tag:e.tagName,class:e.className,rect:b(e)}));
   const contentOverlap=(a,c)=>{a=b(document.querySelector(a));c=b(document.querySelector(c));return Math.max(0,Math.min(a.right,c.right)-Math.max(a.x,c.x))*Math.max(0,Math.min(a.bottom,c.bottom)-Math.max(a.y,c.y))};
   return {width:innerWidth,clientWidth:document.documentElement.clientWidth,scrollWidth:document.documentElement.scrollWidth,overflow,brokenImages:[...document.images].filter(i=>!i.complete||!i.naturalWidth).map(i=>i.src),roles:roles.map(selector=>({selector,styles:styles(document.querySelector(selector))})),geometry:selectors.map(selector=>({selector,elements:[...document.querySelectorAll(selector)].map(e=>({...b(e),...styles(e)}))})),heroBodyArtOverlap:contentOverlap('.v6-hero-copy','.hero-collage'),headingArtOverlap:contentOverlap('#hero-heading','.hero-collage')};
  },roles);checks.push(result);
  if([1440,768,390].includes(width)){
   await page.screenshot({path:path.join(dir,'screenshots',`full-${width}.png`),fullPage:true});
   for(const [name,selector] of [['hero','.v6-hero'],['overview','.v6-overview'],['01','#step-1'],['02','#step-2'],['03','#step-3'],['04','#step-4'],['footer','.v6-footer']]){
    await page.locator(selector).screenshot({path:path.join(dir,'screenshots',`${name}-${width}.png`), style: '.home-v7::before{display:none!important}.skip:not(:focus){visibility:hidden!important}'});
   }
   await page.evaluate(()=>scrollTo(0,0));await page.locator('.header').screenshot({path:path.join(dir,'screenshots',`nav-${width}.png`)});
  }
 }
 const matched=[];
 const gutter=await page.addStyleTag({content:'html{scrollbar-gutter:stable}'});
 for(const width of [1440,768,390]){
  await page.setViewportSize({width,height:1000});await page.evaluate(()=>scrollTo(0,0));
  matched.push(await page.evaluate(()=>({width:innerWidth,bodyWidth:document.body.getBoundingClientRect().width,roles:[...document.querySelectorAll('#hero-heading,.v6-hero-copy p,.v6-hero-copy .button,.v6-overview h2,.overview-copy,.how-label,.process-card h3,.process-card p,.process-tag,.process-description p')].map(e=>{const c=getComputedStyle(e),r=e.getBoundingClientRect();return{tag:e.tagName,class:e.className,size:parseFloat(c.fontSize),lineHeight:parseFloat(c.lineHeight),width:r.width,height:r.height,padding:[c.paddingTop,c.paddingRight,c.paddingBottom,c.paddingLeft],gap:c.gap}}),caps:[...document.querySelectorAll('.v6-hero-copy,.overview-copy-width,.process-description')].map(e=>({class:e.className,width:e.getBoundingClientRect().width,maxWidth:getComputedStyle(e).maxWidth}))})));
  for(const [name,selector] of [['hero','.v6-hero'],['overview','.v6-overview'],['01','#step-1'],['02','#step-2'],['03','#step-3'],['04','#step-4'],['footer','.v6-footer']])await page.locator(selector).screenshot({path:path.join(dir,'screenshots',`matched-${name}-${width}.png`),style:'.home-v7::before{display:none!important}.skip:not(:focus){visibility:hidden!important}'});
 }
 await gutter.evaluate(e=>e.remove());
 await page.setViewportSize({width:1440,height:1000});await page.evaluate(()=>scrollTo(0,0));
 const cdp=await page.context().newCDPSession(page);await cdp.send('DOM.enable');await cdp.send('CSS.enable');const doc=await cdp.send('DOM.getDocument');const platformFonts=[];
 for(const selector of roles){const {nodeId}=await cdp.send('DOM.querySelector',{nodeId:doc.root.nodeId,selector});platformFonts.push({selector,...await cdp.send('CSS.getPlatformFontsForNode',{nodeId})});}
 await page.keyboard.press('Tab');const skipFocused=await page.locator('.skip').evaluate(e=>e===document.activeElement);await page.keyboard.press('Enter');const skipDestination=await page.locator('#main').evaluate(e=>e===document.activeElement);
 const menu=[];
 for(const width of [320,390,480,768,991]){
  await page.setViewportSize({width,height:1000});await page.evaluate(()=>scrollTo(0,0));
  await page.locator('.menu-toggle').focus();await page.keyboard.press('Enter');
  const opened=await page.locator('.menu-toggle').getAttribute('aria-expanded');const visible=await page.locator('#main-nav').isVisible();
  await page.keyboard.press('Tab');const tabbed=await page.evaluate(()=>document.activeElement.textContent.trim());
  if(width===390)await page.screenshot({path:path.join(dir,'screenshots','mobile-menu-390.png')});
  await page.keyboard.press('Escape');const closed=await page.locator('.menu-toggle').getAttribute('aria-expanded');const returned=await page.locator('.menu-toggle').evaluate(e=>e===document.activeElement);
  menu.push({width,opened,visible,tabbed,closed,returned});
 }
 await page.setViewportSize({width:390,height:1000});await page.locator('.menu-toggle').click();await page.locator('#main-nav a[href="services.html"]').click();
 const navigation={servicesReached:page.url().endsWith('/services.html'),supportingFont:await page.locator('body').evaluate(e=>getComputedStyle(e).fontFamily)};
 await page.goto(url);await page.evaluate(()=>document.fonts.ready);
 const links=[];for(const href of await page.locator('a[href]').evaluateAll(es=>[...new Set(es.map(e=>e.getAttribute('href')))])){
  if(/^https?:/.test(href)){links.push({href,external:true,followed:false});continue;}
  const r=await page.request.get(new URL(href,url).href);links.push({href,status:r.status()});
 }
 const nojs=await browser.newContext({javaScriptEnabled:false,viewport:{width:320,height:1000}});const np=await nojs.newPage();await np.goto(url);const noJavaScript={navigationVisible:await np.locator('#main-nav').isVisible(),scrollWidth:await np.locator('html').evaluate(e=>e.scrollWidth),viewport:320};await np.screenshot({path:path.join(dir,'screenshots','no-js-320.png'),fullPage:true});await nojs.close();
 const summary={widths:checks.length,overflowWidths:checks.filter(c=>c.scrollWidth>c.width||c.overflow.length).map(c=>c.width),overlaps:checks.filter(c=>c.heroBodyArtOverlap||c.headingArtOverlap).map(c=>({width:c.width,body:c.heroBodyArtOverlap,heading:c.headingArtOverlap})),unloaded:checks.flatMap(c=>c.roles.filter(r=>!r.styles.loaded).map(r=>({width:c.width,role:r.selector}))),smallText:checks.flatMap(c=>c.roles.filter(r=>parseFloat(r.styles.size)<16).map(r=>({width:c.width,role:r.selector,size:r.styles.size}))),broken:checks.filter(c=>c.brokenImages.length),errors,failedRequests,externalRequests,skipFocused,skipDestination,menu,navigation,links,noJavaScript};
 fs.writeFileSync(path.join(dir,'BROWSER_CHECKS.json'),JSON.stringify({summary,checks,matched,platformFonts},null,2)+'\n');console.log(JSON.stringify(summary,null,2));if(summary.overflowWidths.length||summary.overlaps.length||summary.smallText.length||summary.unloaded.length||summary.broken.length||errors.length||failedRequests.length||externalRequests.length||!skipFocused||!skipDestination||!menu.every(m=>m.opened==='true'&&m.closed==='false'&&m.returned&&m.visible)||noJavaScript.scrollWidth>320)throw new Error('Browser acceptance failure; see report');await browser.close();
})().catch(e=>{console.error(e);process.exitCode=1});

const {chromium}=require('/Users/admin/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/playwright');
const fs=require('fs');const path=require('path');
(async()=>{const b=await chromium.launch({headless:true,executablePath:'/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'});const checks=[],errors=[],requests=[];
for(const [slug,family] of [['clash-display','Clash Display'],['cabinet-grotesk','Cabinet Grotesk'],['satoshi','Satoshi']]){
const p=await b.newPage({viewport:{width:1440,height:1000},colorScheme:'light'});p.on('pageerror',e=>errors.push(e.message));p.on('request',r=>{if(/^https?:/.test(r.url()))requests.push(r.url())});
await p.goto('file://'+path.join(__dirname,slug+'.html'));await p.evaluate(async family=>{await document.fonts.load('500 40px "'+family+'"');await document.fonts.load('400 16px "CE Instrument"');await document.fonts.ready},family);
for(const width of [1440,1024,768,390,320]){
await p.setViewportSize({width,height:1000});await p.evaluate(async()=>{await document.fonts.ready;await Promise.all([...document.images].map(i=>i.decode().catch(()=>{})))});
checks.push(await p.evaluate(({slug})=>({slug,width:innerWidth,overflow:document.documentElement.scrollWidth>innerWidth,brokenImages:[...document.images].filter(i=>!i.complete||i.naturalWidth===0).map(i=>i.src),roles:[...document.querySelectorAll('h1,.v6-overview h2,.process-card h3,.v6-hero-copy>p,.v6-hero-copy .button')].map(el=>{const c=getComputedStyle(el);return {role:el.tagName,family:c.fontFamily,weight:c.fontWeight,size:c.fontSize,lineHeight:c.lineHeight,loaded:document.fonts.check(c.fontWeight+' '+c.fontSize+' '+c.fontFamily.split(',')[0])}})}),{slug}));
if([1440,390].includes(width))await p.screenshot({path:path.join(__dirname,slug+'-'+width+'.png'),fullPage:true});
}
await p.setViewportSize({width:1024,height:1000});await p.locator('.review-toolbar').evaluate(el=>el.style.display='none');await p.evaluate(()=>document.body.classList.remove('review-mode'));await p.screenshot({path:path.join(__dirname,slug+'-page.jpg'),type:'jpeg',quality:62,fullPage:true});
await p.locator('.review-toolbar').evaluate(el=>el.style.display='');await p.evaluate(()=>document.body.classList.add('review-mode'));await p.locator('#show-type').check();checks.push({slug,annotations:await p.locator('.type-note:visible').count()});await p.locator('#show-type').uncheck();
await p.locator('#font-choice').selectOption('Satoshi');checks.push({slug,fontChange:await p.locator('h1').evaluate(e=>getComputedStyle(e).fontFamily)});
await p.setViewportSize({width:390,height:1000});await p.locator('.menu-toggle').click();checks.push({slug,menuExpanded:await p.locator('.menu-toggle').getAttribute('aria-expanded')});
await p.close();}
fs.writeFileSync(path.join(__dirname,'BROWSER_CHECKS.json'),JSON.stringify({checks,errors,externalRequests:requests},null,2)+'\n');console.log(JSON.stringify({widthChecks:checks.filter(x=>x.width).length,overflows:checks.filter(x=>x.overflow),errors,externalRequests:requests,broken:checks.filter(x=>x.brokenImages?.length)}));await b.close()})();

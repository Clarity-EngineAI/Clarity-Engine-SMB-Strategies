// Clarity Engine website v4: local checks only; never submits a live booking or sends data.
const {chromium}=require('/Users/admin/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/playwright');
const fs=require('fs'),path=require('path'),crypto=require('crypto');
(async()=>{
 const site=path.resolve('01_Brand_System/Website_Mockup_v4'),out=path.resolve('01_Brand_System/Review/CE-S069');
 const base='http://127.0.0.1:8894/',booking='https://cal.com/brad-friis/ai-for-business';
 const browser=await chromium.launch({channel:'chrome',headless:true});
 const page=await browser.newPage();const errors=[],failed=[],external=[],failures=[],checks=[];
 const check=(value,label,detail)=>{checks.push(label);if(!value)failures.push({label,detail})};
 page.on('pageerror',e=>errors.push(e.message));page.on('requestfailed',r=>failed.push(r.url()));
 page.on('request',r=>{if(!r.url().startsWith(base))external.push(r.url())});
 const routes=fs.readdirSync(site,{recursive:true}).filter(f=>f.endsWith('.html'));let targets=0,bookings=0;
 const titles=new Set();
 for(const route of routes){
  for(const palette of ['olive','lime']){
   for(const width of [320,390,768,1024,1440]){
    await page.setViewportSize({width,height:1000});const response=await page.goto(base+route+'?palette='+palette);await page.evaluate(()=>document.fonts.ready);
    const label=`${route} / ${palette} / ${width}`;check(response.status()===200,label+' HTTP');
    const geometry=await page.evaluate(()=>({overflow:document.documentElement.scrollWidth>innerWidth,images:[...document.images].every(i=>i.complete&&i.naturalWidth>0),clipped:[...document.querySelectorAll('h1,h2,h3,h4,p,button,summary,select')].filter(e=>e.clientWidth&&e.scrollWidth>e.clientWidth+2).map(e=>e.textContent.slice(0,90)),palette:document.documentElement.dataset.palette,fonts:[getComputedStyle(document.querySelector('h1')).fontFamily,getComputedStyle(document.body).fontFamily]}));
    check(!geometry.overflow,label+' no overflow',geometry);check(geometry.images,label+' images');check(!geometry.clipped.length,label+' no clipping',geometry.clipped);
    check(geometry.palette===palette,label+' correct palette');check(geometry.fonts[0].startsWith('Baskervville')&&geometry.fonts[1].startsWith('Commissioner'),label+' intended typography',geometry.fonts);
   }
  }
  check(await page.locator('h1').count()===1,route+' one H1');
  const title=await page.title();check(!titles.has(title),route+' unique title');titles.add(title);
  check(await page.locator('meta[name=robots]').getAttribute('content')==='noindex,nofollow',route+' review indexing');
  check(await page.locator('#main-nav a').count()===7,route+' shared nav');
  const ids=await page.locator('[id]').evaluateAll(es=>es.map(e=>e.id));check(new Set(ids).size===ids.length,route+' unique ids');
  for(const a of await page.locator('[data-book]').all()){bookings++;check(await a.getAttribute('href')===booking,route+' exact booking');check(await a.getAttribute('rel')==='noopener noreferrer',route+' safe booking')}
  for(const json of await page.locator('script[type="application/ld+json"]').allTextContents())JSON.parse(json);
  const urls=await page.locator('a[href],link[href],script[src],img[src]').evaluateAll(es=>es.map(e=>e.getAttribute('href')||e.getAttribute('src')));
  for(const href of urls){const url=new URL(href,base+route);if(url.origin!==new URL(base).origin)continue;targets++;
   const target=path.join(site,decodeURIComponent(url.pathname).replace(/^\//,'')||'index.html');check(fs.existsSync(target),route+' local target '+href);
   if(url.hash&&fs.existsSync(target))check(fs.readFileSync(target,'utf8').includes(`id="${decodeURIComponent(url.hash.slice(1))}"`),route+' anchor '+href);
  }
 }
 for(const palette of ['olive','lime']){
  for(const [route,label] of [['index.html','home'],['services.html','services'],['pricing.html','pricing'],['guides.html','guides'],['about.html','about'],['contact.html','contact'],['setups/chatgpt.html','chatgpt'],['resources/chatgpt-cheat-sheet.html','reading'],['blog/ai-setup-auckland.html','article']]){
   await page.setViewportSize({width:1440,height:1000});await page.goto(base+route+'?palette='+palette);await page.evaluate(()=>document.fonts.ready);await page.screenshot({path:path.join(out,`${label}-${palette}-desktop.png`),fullPage:true});
   await page.setViewportSize({width:390,height:844});await page.screenshot({path:path.join(out,`${label}-${palette}-mobile.png`),fullPage:true});
  }
 }
 await page.goto(base);await page.keyboard.press('Tab');check(await page.locator('.skip').evaluate(e=>e===document.activeElement),'keyboard skip focus');await page.keyboard.press('Enter');check(await page.locator('#main').evaluate(e=>e===document.activeElement),'skip enters main');
 for(const example of ['reply','meeting','checklist']){await page.locator(`[data-example=${example}]`).click();check(await page.locator(`[data-example=${example}]`).getAttribute('aria-pressed')==='true',example+' example selection');check((await page.locator('#example-after').textContent()).length>70,example+' output visible')}
 await page.setViewportSize({width:390,height:844});await page.locator('.menu-toggle').click();check(await page.locator('.menu-toggle').getAttribute('aria-expanded')==='true','menu opens');await page.keyboard.press('Escape');check(await page.locator('.menu-toggle').getAttribute('aria-expanded')==='false','Escape closes menu');check(await page.locator('.menu-toggle').evaluate(e=>e===document.activeElement),'Escape returns focus');
 await page.goto(base+'index.html?palette=lime');await page.locator('.provider-logos a').first().click();check(new URL(page.url()).searchParams.get('palette')==='lime','palette carries to provider');
 await page.locator('.palette-review a').first().click();check(await page.locator('html').getAttribute('data-palette')==='olive','palette switch works');
 await page.goto(base+'index.html?palette=%3Cscript%3E');check(await page.locator('html').getAttribute('data-palette')==='olive','palette input allowlist');
 await page.goto(base+'contact.html');const form=page.locator('#enquiry-form');await form.locator('button').click();check(!await form.evaluate(e=>e.checkValidity()),'empty enquiry blocked');
 for(const [name,value] of [['name','Test Owner'],['email','test@example.invalid'],['business','Fictional business'],['message','<script>alert("test")</script>']])await form.locator(`[name=${name}]`).fill(value);
 await form.locator('[name=consent]').check();await form.locator('button').click();check((await form.locator('.form-status').textContent()).includes('has not been sent'),'honest enquiry preview');check(await form.locator('.form-status script').count()===0,'no injected HTML');
 for(const provider of ['chatgpt','claude','gemini','grok','copilot']){
  await page.goto(base+`guides.html?provider=${provider}&palette=lime#request`);const gf=page.locator('#guide-form');check(await gf.locator('[name=provider]').inputValue()===provider,provider+' selection carried');check(!await gf.locator('[name=newsletter]').isChecked(),provider+' newsletter unchecked');
  await gf.locator('[name=email]').fill('test@example.invalid');await gf.locator('button').click();check((await gf.locator('.form-status').textContent()).includes('has not been sent'),provider+' guide not sent');
 }
 const storage=await page.evaluate(()=>({local:localStorage.length,session:sessionStorage.length,cookies:document.cookie}));check(storage.local===0&&storage.session===0&&!storage.cookies,'no storage or cookies');
 const nojs=await browser.newPage({javaScriptEnabled:false,viewport:{width:390,height:844}});
 for(const route of ['index.html','contact.html','guides.html','resources/chatgpt-cheat-sheet.html']){
  await nojs.goto(base+route);check(await nojs.locator('[data-book]').first().getAttribute('href')===booking,route+' booking without JS');check(await nojs.locator('#main-nav').isVisible(),route+' no-JS navigation');for(const control of await nojs.locator('form input,form select,form textarea,form button').all())check(await control.isDisabled(),route+' no-JS form disabled');
 }
 await nojs.close();await page.emulateMedia({reducedMotion:'reduce'});await page.goto(base);check(await page.evaluate(()=>getComputedStyle(document.documentElement).scrollBehavior)==='auto','reduced motion');
 const preserved=JSON.parse(fs.readFileSync(path.join(out,'PRESERVED_BEFORE.json')));const changed=Object.entries(preserved).filter(([f,h])=>crypto.createHash('sha256').update(fs.readFileSync(f)).digest('hex')!==h).map(([f])=>f);check(!changed.length,'all earlier assets unchanged',changed);
 check(!errors.length,'no browser errors',errors);check(!failed.length,'no failed requests',failed);check(!external.length,'no external runtime requests',external);
 const result={passed:!failures.length,pages:routes.length,palettes:['olive','lime'],widths:[320,390,768,1024,1440],checks:checks.length,targets,bookings,failures,errors,failed,external,storage,preserved:Object.keys(preserved).length};fs.writeFileSync(path.join(out,'BROWSER_CHECKS.json'),JSON.stringify(result,null,2)+'\n');await browser.close();console.log(JSON.stringify(result));if(failures.length)process.exit(1);
})().catch(e=>{console.error(e);process.exit(1)});

// Clarity Engine CE-S062: local regression checks. Never submits a live booking or sends form data.
const {chromium}=require('/Users/admin/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/playwright');
const fs=require('fs'),path=require('path'),assert=require('assert/strict');
(async()=>{
 const site=path.resolve('01_Brand_System/Website_Mockup_v3'),out=path.resolve('01_Brand_System/Review/CE-S062');
 const base=process.env.CE_PREVIEW_URL||'http://127.0.0.1:8891/',booking='https://cal.com/brad-friis/ai-for-business';
 const browser=await chromium.launch({channel:'chrome',headless:true});
 const context=await browser.newContext();const page=await context.newPage();
 const errors=[],failed=[],external=[],failures=[],checks=[];
 const check=(condition,message)=>{checks.push(message);if(!condition)failures.push(message)};
 page.on('pageerror',e=>errors.push(e.message));page.on('requestfailed',r=>failed.push(r.url()));
 page.on('request',r=>{if(!r.url().startsWith(base))external.push(r.url())});
 const routes=fs.readdirSync(site,{recursive:true}).filter(f=>f.endsWith('.html'));
 const titles=new Set();let links=0,bookings=0;
 for(const route of routes){
  for(const width of [320,390,768,1024,1440]){
   await page.setViewportSize({width,height:1000});const response=await page.goto(base+route);await page.evaluate(()=>document.fonts.ready);
   check(response.status()===200,`${route} HTTP ${width}`);
   const geometry=await page.evaluate(()=>({overflow:document.documentElement.scrollWidth>innerWidth,images:[...document.images].every(i=>i.complete&&i.naturalWidth>0),clipped:[...document.querySelectorAll('h1,h2,h3,h4,p,button,summary,select')].filter(e=>e.clientWidth&&e.scrollWidth>e.clientWidth+2).map(e=>e.textContent.slice(0,80))}));
   check(!geometry.overflow,`${route} no overflow at ${width}`);check(geometry.images,`${route} images at ${width}`);check(!geometry.clipped.length,`${route} no text clipping at ${width}: ${geometry.clipped}`);
  }
  check(await page.locator('h1').count()===1,route+' one H1');
  const title=await page.title();check(!titles.has(title),route+' unique title');titles.add(title);
  check(!!await page.locator('meta[name=description]').getAttribute('content'),route+' description');
  check(await page.locator('meta[name=robots]').getAttribute('content')==='noindex,nofollow',route+' review indexing');
  check(await page.locator('#main-nav a').count()===7,route+' shared navigation');
  const ids=await page.locator('[id]').evaluateAll(es=>es.map(e=>e.id));check(new Set(ids).size===ids.length,route+' unique IDs');
  for(const json of await page.locator('script[type="application/ld+json"]').allTextContents())JSON.parse(json);
  const bs=await page.locator('[data-book]').all();check(bs.length>0,route+' booking present');
  for(const a of bs){bookings++;check(await a.getAttribute('href')===booking,route+' exact booking URL');check(await a.getAttribute('target')==='_blank',route+' booking new tab');check(await a.getAttribute('rel')==='noopener noreferrer',route+' booking safe relationship')}
  const targets=await page.locator('a[href],link[href],script[src],img[src]').evaluateAll(es=>es.map(e=>e.getAttribute('href')||e.getAttribute('src')));
  for(const href of targets){const url=new URL(href,base+route);if(url.origin!==new URL(base).origin)continue;links++;
   const target=path.join(site,decodeURIComponent(url.pathname).replace(/^\//,'')||'index.html');check(fs.existsSync(target),route+' local target '+href);
   if(url.hash&&fs.existsSync(target)){const source=fs.readFileSync(target,'utf8');check(source.includes(`id="${decodeURIComponent(url.hash.slice(1))}"`),route+' fragment '+href)}
  }
 }
 for(const route of ['index.html','services.html','pricing.html','guides.html','setups/chatgpt.html','resources/claude-cheat-sheet.html','contact.html']){
  await page.setViewportSize({width:1440,height:1000});await page.goto(base+route);await page.screenshot({path:path.join(out,route.replaceAll('/','-').replace('.html','')+'-desktop.png'),fullPage:true});
  await page.setViewportSize({width:390,height:844});await page.screenshot({path:path.join(out,route.replaceAll('/','-').replace('.html','')+'-mobile.png'),fullPage:true});
 }
 await page.goto(base);await page.keyboard.press('Tab');check(await page.locator('.skip').evaluate(e=>e===document.activeElement),'skip focus');await page.keyboard.press('Enter');check(await page.locator('#main').evaluate(e=>e===document.activeElement),'skip enters main');
 for(const priority of ['sales','operations','knowledge']){await page.locator(`[data-priority=${priority}]`).click();check(await page.locator(`[data-priority=${priority}]`).getAttribute('aria-pressed')==='true',priority+' selection')}
 await page.locator('.menu-toggle').click();check(await page.locator('.menu-toggle').getAttribute('aria-expanded')==='true','mobile menu opens');await page.keyboard.press('Escape');check(await page.locator('.menu-toggle').getAttribute('aria-expanded')==='false','Escape closes menu');
 for(const route of ['index.html','contact.html']){
  await page.goto(base+route);const form=page.locator('#enquiry-form');await form.locator('button').click();check(!await form.evaluate(e=>e.checkValidity()),route+' empty enquiry invalid');
  await form.locator('[name=name]').fill('Test Owner');await form.locator('[name=email]').fill('test@example.invalid');await form.locator('[name=business]').fill('Fictional business');await form.locator('[name=message]').fill('<script>alert("test")</script>');await form.locator('[name=consent]').check();await form.locator('button').click();check((await form.locator('.form-status').textContent()).includes('has not been sent'),route+' honest enquiry preview');check(await form.locator('.form-status script').count()===0,route+' no injected HTML');
 }
 for(const provider of ['chatgpt','claude','gemini','grok','copilot']){
  await page.goto(base+`guides.html?provider=${provider}#request`);const form=page.locator('#guide-form');
  check(await form.locator('[name=provider]').inputValue()===provider,provider+' choice carried');check(!await form.locator('[name=newsletter]').isChecked(),provider+' newsletter unchecked');
  await form.locator('[name=email]').fill('bad-address');await form.locator('button').click();check(!await form.evaluate(e=>e.checkValidity()),provider+' invalid guide email blocked');
  await form.locator('[name=email]').fill('test@example.invalid');await form.locator('button').click();check((await form.locator('.form-status').textContent()).includes('has not been sent'),provider+' honest guide preview');check((await page.locator('#selected-guide').getAttribute('href')).includes(provider),provider+' reading link');
  await form.locator('[name=newsletter]').check();await form.locator('button').click();check((await form.locator('.form-status').textContent()).includes('have not been saved'),provider+' newsletter not falsely confirmed');
  await form.locator('[name=provider]').selectOption(provider==='chatgpt'?'claude':'chatgpt');check((await form.locator('.form-status').textContent()).includes('Nothing is sent'),provider+' changing choice resets status');
 }
 await page.goto(base+'guides.html?provider=%3Cscript%3E#request');check(await page.locator('[name=provider]').inputValue()==='chatgpt','unrecognised provider defaults safely');
 const storage=await page.evaluate(()=>({local:localStorage.length,session:sessionStorage.length,cookies:document.cookie}));check(JSON.stringify(storage)===JSON.stringify({local:0,session:0,cookies:''}),'no personal-data storage');
 const nojs=await browser.newPage({javaScriptEnabled:false,viewport:{width:390,height:844}});
 for(const route of ['index.html','contact.html','guides.html','resources/chatgpt-cheat-sheet.html']){await nojs.goto(base+route);check(await nojs.locator('[data-book]').first().getAttribute('href')===booking,route+' booking without JavaScript');for(const fieldset of await nojs.locator('form fieldset').all())check(await fieldset.evaluate(e=>e.disabled),route+' no-JS fieldset disabled');for(const control of await nojs.locator('form input,form select,form textarea,form button').all())check(await control.isDisabled(),route+' no-JS form control disabled');check(await nojs.locator('#main-nav').isVisible(),route+' navigation without JavaScript')}
 await nojs.close();await page.emulateMedia({reducedMotion:'reduce'});await page.goto(base);check(await page.evaluate(()=>getComputedStyle(document.documentElement).scrollBehavior)==='auto','reduced motion');
 const baseline=JSON.parse(fs.readFileSync(path.join(out,'BASELINE.json')));const crypto=require('crypto');
 const preserved=Object.entries(baseline.files).filter(([f])=>f.startsWith('downloads/')||(f.startsWith('assets/')&&!['assets/favicon.svg','assets/PROVENANCE.json'].includes(f))).every(([f,hash])=>crypto.createHash('sha256').update(fs.readFileSync(path.join(site,f))).digest('hex')===hash);check(preserved,'PDFs and prior provider assets unchanged');
 const sourceMark=fs.readFileSync('Clarity_Engine_Transfer/01_Brand_Sources/Logomark_Black_MASTER.png');
 check(sourceMark.equals(fs.readFileSync(path.join(site,'assets/clarity-engine-logomark.png'))),'original mark exact byte copy');
 const favicon=fs.readFileSync(path.join(site,'assets/favicon.svg'),'utf8');check(favicon.includes(sourceMark.toString('base64')),'favicon embeds supplied mark');
 for(const route of routes){
  for(const width of [320,390,1440]){
   await page.setViewportSize({width,height:1000});await page.goto(base+route);
   const marks=await page.locator('.brand-mark').evaluateAll(es=>es.map(e=>({tag:e.tagName,src:e.getAttribute('src'),alt:e.alt,ratio:e.getBoundingClientRect().width/e.getBoundingClientRect().height,natural:e.naturalWidth/e.naturalHeight,width:e.getBoundingClientRect().width,visible:getComputedStyle(e).filter})));
   check(marks.length===2,route+' header/footer mark count '+width);
   check(marks.every(m=>m.tag==='IMG'&&m.src.endsWith('assets/clarity-engine-logomark.png')&&m.alt===''&&Math.abs(m.ratio-1987/2048)<.002&&m.width>=32),route+' original mark proportions/readable size '+width);
   check(!await page.locator('.brand').evaluateAll(es=>es.some(e=>/ce|c\s*e/.test(e.innerText.replace(/Clarity Engine|BUSINESS, SWITCHED ON./g,'')))),route+' no invented ce lettering '+width);
  }
 }
 for(const route of ['index.html','services.html']){
  await page.goto(base+route);check(await page.locator('#connections').count()===1,route+' connections present once');
  check(await page.locator('img[alt="Microsoft 365"]').count()===1,route+' Microsoft logo');check(await page.locator('img[alt="Google Workspace"]').count()===1,route+' Google logo');
  const text=await page.locator('#connections').innerText();for(const name of ['Outlook','OneDrive','Google Drive','Xero','permissions'])check(text.includes(name),route+' names '+name);
 }
 for(const width of [16,32]){
  await page.setContent('<div style="display:flex;gap:20px;padding:20px;background:#fff"><img width="'+width+'" height="'+width+'" src="'+base+'assets/favicon.svg"><span style="background:#17191b;padding:8px"><img width="'+width+'" height="'+width+'" src="'+base+'assets/favicon.svg"></span></div>');await page.screenshot({path:path.join(out,'favicon-'+width+'.png')});
 }
 check(!errors.length,'no browser errors');check(!failed.length,'no failed requests');check(!external.length,'no external requests while using local pages');
 const result={passed:!failures.length,pages:routes.length,widths:[320,390,768,1024,1440],checks:checks.length,links,bookings,failures,errors,failed,external,storage,preserved};fs.writeFileSync(path.join(out,'BROWSER_CHECKS.json'),JSON.stringify(result,null,2)+'\n');await browser.close();console.log(JSON.stringify(result));if(failures.length)process.exit(1);
})().catch(e=>{console.error(e);process.exit(1)});

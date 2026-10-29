const {chromium}=require('/Users/admin/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/playwright');
const fs=require('fs'),path=require('path'),assert=require('assert/strict'),crypto=require('crypto');
(async()=>{
 const site=path.resolve('01_Brand_System/Website_Mockup_v3'),kit=path.resolve('01_Brand_System/Brand_Kit_v3'),out=path.resolve('01_Brand_System/Review/CE-S059');
 const browser=await chromium.launch({channel:'chrome',headless:true});
 const page=await browser.newPage({viewport:{width:1440,height:1000},acceptDownloads:true});
 const errors=[],failed=[],external=[],results={routes:[],downloads:[],noJS:[],kit:[],errors,failed,external};
 page.on('pageerror',e=>errors.push(e.message));page.on('requestfailed',r=>failed.push(r.url()));page.on('request',r=>{if(!r.url().startsWith('http://127.0.0.1:')&&!r.url().startsWith('data:'))external.push(r.url())});
 const base='http://127.0.0.1:8767/';
 const geometry=()=>page.evaluate(()=>({overflow:document.documentElement.scrollWidth>innerWidth,images:[...document.images].every(x=>x.complete&&x.naturalWidth>0),clipped:[...document.querySelectorAll('h1,h2,h3,p,a,li')].filter(e=>e.clientWidth&&e.scrollWidth>e.clientWidth+2).map(e=>e.textContent.slice(0,70))}));
 for(const slug of ['chatgpt','claude','gemini','grok','copilot']){
  for(const route of [`setups/${slug}.html`,`resources/${slug}-cheat-sheet.html`]){
   for(const width of [320,390,1440]){
    await page.setViewportSize({width,height:1000});const res=await page.goto(base+route);assert.equal(res.status(),200);await page.evaluate(()=>document.fonts.ready);
    const g=await geometry();assert(!g.overflow,route+width);assert(g.images);assert.deepEqual(g.clipped,[],route+width);assert.equal(await page.locator('h1').count(),1);results.routes.push({route,width,...g});
   }
  }
  const link=page.locator('a[download]');await link.focus();const [dl]=await Promise.all([page.waitForEvent('download'),page.keyboard.press('Enter')]);
  const bytes=fs.readFileSync(await dl.path()),local=fs.readFileSync(path.join(site,'downloads',dl.suggestedFilename()));assert.deepEqual(bytes,local);assert(bytes.subarray(0,5).toString()==='%PDF-');
  results.downloads.push({slug,keyboard:true,filename:dl.suggestedFilename(),bytes:bytes.length,sha256:crypto.createHash('sha256').update(bytes).digest('hex')});
  await page.goto(base+`setups/${slug}.html`);const [dl2]=await Promise.all([page.waitForEvent('download'),page.locator('.provider-download a[download]').click()]);assert.equal(dl2.suggestedFilename(),dl.suggestedFilename());
  const nojs=await browser.newPage({javaScriptEnabled:false,acceptDownloads:true,viewport:{width:390,height:844}});await nojs.goto(base+`setups/${slug}.html`);
  assert(await nojs.locator('.provider-download').isVisible());const [d3]=await Promise.all([nojs.waitForEvent('download'),nojs.locator('.provider-download a[download]').click()]);assert.equal(d3.suggestedFilename(),dl.suggestedFilename());await nojs.locator('.provider-download .underlink').click();assert(await nojs.locator('#context').isVisible());results.noJS.push(slug);await nojs.close();
 }
 await page.setViewportSize({width:1440,height:1000});await page.goto(base+'setups/chatgpt.html');await page.locator('.provider-download').screenshot({path:path.join(out,'download-desktop.png')});
 await page.setViewportSize({width:390,height:844});await page.locator('.provider-download').screenshot({path:path.join(out,'download-mobile.png')});await page.goto(base+'resources/chatgpt-cheat-sheet.html');await page.screenshot({path:path.join(out,'reading-mobile.png'),fullPage:true});
 // Raster exports of local editable artwork. No remote resources or account actions.
 for(const file of fs.readdirSync(path.join(kit,'assets')).filter(x=>x.endsWith('.svg'))){
  const svg=fs.readFileSync(path.join(kit,'assets',file),'utf8');const isSocial=file.startsWith('social'),isRound=file.includes('roundel');const width=isSocial?1080:isRound?384:1260;
  await page.setViewportSize({width:1400,height:1200});await page.setContent(`<body style="margin:0"><img style="display:block;width:${width}px" src="data:image/svg+xml;base64,${Buffer.from(svg).toString('base64')}"></body>`);await page.locator('img').evaluate(i=>i.decode());await page.locator('img').screenshot({path:path.join(kit,'assets',file.replace('.svg','.png')),omitBackground:true});
 }
 for(const route of ['index.html','TECHNICAL_BRIDGE.html'])for(const width of [320,390,1440]){
  await page.setViewportSize({width,height:1000});assert.equal((await page.goto('http://127.0.0.1:8769/Brand_Kit_v3/'+route)).status(),200);await page.evaluate(()=>document.fonts.ready);const g=await geometry();assert(!g.overflow,route+width);assert(g.images,route);assert.deepEqual(g.clipped,[],route+width);results.kit.push({route,width,...g});
 }
 await page.screenshot({path:path.join(out,'technical-bridge-desktop.png'),fullPage:true});await page.locator('.sheet').screenshot({path:path.join(out,'technical-specimen.png')});await page.goto('http://127.0.0.1:8769/Brand_Kit_v3/');await page.screenshot({path:path.join(out,'brand-kit-desktop.png'),fullPage:true});
 // All local href/src targets on revised pages, including fragments and PDFs.
 for(const route of ['index.html','TECHNICAL_BRIDGE.html']){
  await page.goto('http://127.0.0.1:8769/Brand_Kit_v3/'+route);
  for(const href of await page.locator('[href],[src]').evaluateAll(es=>es.map(e=>e.getAttribute('href')||e.getAttribute('src')))){
   const u=new URL(href,'http://127.0.0.1:8769/Brand_Kit_v3/'+route);if(u.protocol==='data:'||u.port==='8767')continue;assert(fs.existsSync(path.join(path.dirname(kit),decodeURIComponent(u.pathname))));
  }
 }
 const nojs=await browser.newPage({javaScriptEnabled:false});await nojs.goto(base);assert(await nojs.locator('#enquiry-form button').isDisabled());assert.equal(await nojs.locator('#enquiry-form').getAttribute('action'),null);await nojs.close();
 assert.deepEqual(errors,[]);assert.deepEqual(failed,[]);assert.deepEqual(external,[]);
 fs.writeFileSync(path.join(out,'BROWSER_CHECKS.json'),JSON.stringify(results,null,2));await browser.close();console.log(JSON.stringify({passed:true,routes:results.routes.length,downloads:results.downloads.length,noJS:results.noJS.length,kit:results.kit.length,errors,external}));
})().catch(e=>{console.error(e);process.exit(1)});

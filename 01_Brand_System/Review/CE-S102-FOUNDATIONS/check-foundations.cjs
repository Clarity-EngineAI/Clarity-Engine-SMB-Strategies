const { chromium } = require('/Users/admin/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/playwright');
const fs = require('fs'), path = require('path');
(async () => {
 const browser = await chromium.launch({executablePath:'/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',headless:true});
 const records=[], errors=[], externalRequests=[];
 const page = await browser.newPage();
 page.on('pageerror',e=>errors.push(String(e)));
 page.on('request',r=>{if(/^https?:/.test(r.url())) externalRequests.push(r.url());});
 const url='file://'+path.join(__dirname,'index.html');
 for(const width of [320,390,600,768,1024,1440,1920]) {
  await page.setViewportSize({width,height:1000}); await page.goto(url); await page.evaluate(()=>document.fonts.ready);
  const record=await page.evaluate(()=>({width:innerWidth,overflow:document.documentElement.scrollWidth>innerWidth,
   textOutside:[...document.querySelectorAll('h1,h2,h3,p,dt,dd,button,.swatch')].filter(e=>{const r=e.getBoundingClientRect();return r.left<0||r.right>innerWidth+1||e.scrollWidth>e.clientWidth+1;}).map(e=>e.textContent.slice(0,100)),
   fonts:[...document.fonts].map(f=>({family:f.family,weight:f.weight,status:f.status})),
   images:[...document.images].filter(e=>!e.complete||!e.naturalWidth).map(e=>e.src),
   buttons:[...document.querySelectorAll('button')].map(e=>({name:e.textContent,width:e.offsetWidth,height:e.offsetHeight})),
   animations:document.getAnimations().length,
  }));
  const cdp=await page.context().newCDPSession(page);await cdp.send('DOM.enable');await cdp.send('CSS.enable');const doc=await cdp.send('DOM.getDocument');record.actualFonts={};
  for(const selector of ['h1','.message','.label','p[lang="mi"]']){const n=await cdp.send('DOM.querySelector',{nodeId:doc.root.nodeId,selector});record.actualFonts[selector]=(await cdp.send('CSS.getPlatformFontsForNode',{nodeId:n.nodeId})).fonts;}
  await cdp.detach();records.push(record);
  if([390,1440].includes(width)) {await page.screenshot({path:path.join(__dirname,`foundations-${width}.png`),fullPage:true});await page.locator('#workflow').screenshot({path:path.join(__dirname,`workflow-${width}.png`)});}
 }
 await page.setViewportSize({width:1440,height:1000});await page.goto(url);await page.evaluate(()=>document.fonts.ready);
 const keyboard=[];for(let i=0;i<5;i++){await page.keyboard.press('Tab');keyboard.push(await page.evaluate(()=>({text:document.activeElement.textContent,outline:getComputedStyle(document.activeElement).outlineStyle,width:getComputedStyle(document.activeElement).outlineWidth})));}
 await page.keyboard.press('Enter');const keyboardApprove=await page.locator('[role="status"]').textContent();
 const before = await page.locator('.invitation').textContent();
 const actions={};for(const action of ['edit','hold','approve']){await page.locator(`[data-action="${action}"]`).click();actions[action]=await page.locator('[role="status"]').textContent();}
 const humanControl = await page.evaluate(() => ({
  states: [...document.querySelectorAll('.state-list .status')].map(e => e.textContent),
  recipient: document.querySelector('.recipient').textContent,
  fullMessage: document.querySelector('.full-message').textContent,
  currentState: document.querySelector('.frametop .status').textContent,
  choices: [...document.querySelectorAll('[data-action]')].map(e => e.textContent)
 }));
 humanControl.invitationUnchangedByButtons = before === await page.locator('.invitation').textContent();
 const requiredStates=['Prepared','Awaiting human approval','Approved','Sending','Sent','Failed'];
 if(requiredStates.some(s=>!humanControl.states.includes(s)) || !humanControl.invitationUnchangedByButtons || humanControl.currentState !== 'Awaiting human approval' || !humanControl.recipient.includes('alex.morgan@example.com')) throw new Error('Human-control foundation mismatch');
 await page.emulateMedia({reducedMotion:'reduce'});const reduced=await page.evaluate(()=>({matches:matchMedia('(prefers-reduced-motion:reduce)').matches,animations:document.getAnimations().length,enter:getComputedStyle(document.documentElement).getPropertyValue('--motion-enter')}));
 await page.emulateMedia({reducedMotion:'no-preference'});await page.setViewportSize({width:320,height:1000});await page.route(/\.(woff2|ttf|otf)$/,route=>route.abort());await page.goto(url);await page.evaluate(()=>document.fonts.ready);
 const fallback=await page.evaluate(()=>({overflow:document.documentElement.scrollWidth>innerWidth,fonts:[...document.fonts].map(f=>({family:f.family,status:f.status})),textOutside:[...document.querySelectorAll('h1,h2,h3,p,dt,dd,button')].filter(e=>e.scrollWidth>e.clientWidth+1).map(e=>e.textContent)}));
 await page.screenshot({path:path.join(__dirname,'fallback-320.png'),fullPage:true});
 const result={records,errors,externalRequests,keyboard,keyboardApprove,actions,humanControl,reduced,fallback};fs.writeFileSync(path.join(__dirname,'BROWSER_CHECKS.json'),JSON.stringify(result,null,2)+'\n');
 const failures=records.filter(r=>r.overflow||r.textOutside.length||r.images.length||r.fonts.some(f=>f.status!=='loaded')||r.buttons.some(b=>b.height<44));
 console.log(JSON.stringify({records:records.length,failures,errors,externalRequests,keyboard,keyboardApprove,actions,humanControl,reduced,fallback},null,2));await browser.close();if(failures.length||errors.length||externalRequests.length||fallback.overflow||fallback.textOutside.length)process.exit(1);
})().catch(e=>{console.error(e);process.exit(1)});

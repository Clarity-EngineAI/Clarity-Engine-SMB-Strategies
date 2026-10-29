const {chromium}=require('/Users/admin/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/playwright');
const fs=require('fs');
(async()=>{
 const b=await chromium.launch({executablePath:'/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',headless:true});const p=await b.newPage();const covers=[];
 await p.goto('http://127.0.0.1:8097');await p.evaluate(()=>document.fonts.ready);
 for(const width of [320,390,768,1024,1440]){
  await p.setViewportSize({width,height:900});
  for(const id of ['cover-workbook','cover-configuration','cover-guide']){
   await p.locator(`[data-cover="${id}"]`).click();await p.waitForTimeout(600);
   covers.push(await p.evaluate(id=>{const r=document.getElementById(id).getBoundingClientRect();return {width:innerWidth,id,scrollWidth:document.documentElement.scrollWidth,left:r.left,right:r.right,withinPage:r.left>=0&&r.right<=innerWidth}},id));
  }
 }
 const metrics=await p.evaluate(()=>{
  const rgb=s=>(s.match(/[\d.]+/g)||[]).slice(0,3).map(Number);
  const lum=c=>c.map(v=>{v/=255;return v<=.04045?v/12.92:((v+.055)/1.055)**2.4}).reduce((s,v,i)=>s+v*[.2126,.7152,.0722][i],0);
  return ['.v6-hero-copy p','.chapter-kicker','.task-footnote','.connection-note p','.review-bottom','.working-rule strong','.handover-picker button'].map(selector=>{
   const e=document.querySelector(selector),s=getComputedStyle(e);let a=e,bg;
   while(a){const v=getComputedStyle(a).backgroundColor;if(v!=='rgba(0, 0, 0, 0)'&&v!=='transparent'){bg=v;break}a=a.parentElement}
   const l1=lum(rgb(s.color)),l2=lum(rgb(bg));return {selector,font:s.fontSize,color:s.color,background:bg,contrast:+((Math.max(l1,l2)+.05)/(Math.min(l1,l2)+.05)).toFixed(2)};
  });
 });
 await p.addStyleTag({content:'html{scroll-behavior:auto!important}.home-v8:before{display:none!important}'});await p.setViewportSize({width:390,height:844});await p.locator('[data-cover="cover-workbook"]').click();await p.waitForTimeout(600);await p.locator('#use').screenshot({path:__dirname+'/mobile-use-selected.png'});
 await p.locator('#task-notes').focus();await p.keyboard.press('ArrowRight');const mobileTab={selected:await p.locator('#task-steps').getAttribute('aria-selected'),focused:await p.locator('#task-steps').evaluate(e=>e===document.activeElement)};
 const result={covers,contrast:metrics,mobileTab};fs.writeFileSync(__dirname+'/EXTRA_CHECKS.json',JSON.stringify(result,null,2)+'\n');console.log(JSON.stringify(result,null,2));await b.close();
})().catch(e=>{console.error(e);process.exit(1)});

const {chromium}=require('/Users/admin/Developer/worker-saas/node_modules/playwright');
const fs=require('fs'),path=require('path');
const dir=__dirname, executablePath='/Users/admin/Library/Caches/ms-playwright/chromium_headless_shell-1248/chrome-headless-shell-mac-arm64/chrome-headless-shell';
(async()=>{
 const b=await chromium.launch({headless:true,executablePath});
 const p=await b.newPage({viewport:{width:1200,height:900},deviceScaleFactor:1});const errors=[];p.on('pageerror',e=>errors.push(e.message));
 await p.goto('file://'+path.join(dir,'enquiry-animation.html')+'?static=1');await p.evaluate(()=>document.fonts.ready);
 const layout=[];
 for(const width of [320,375,768,1050,1200,1440]){await p.setViewportSize({width,height:1000});for(let i=0;i<4;i++){
  await p.evaluate(i=>workflowDemo.show(i),i);await p.waitForTimeout(350);
  layout.push(await p.evaluate(()=>{const scene=document.querySelector('.scene').getBoundingClientRect();const bad=[];document.querySelectorAll('.stage.active p,.stage.active h3,.stage.active .thread-copy,.stage.active .calendar-detail,.stage.active .appointment').forEach(e=>{let r=e.getBoundingClientRect();if(!r.width||!r.height)return;const range=document.createRange();range.selectNodeContents(e);const t=range.getBoundingClientRect();const boundary=e.closest('.mail-app,.calendar-window').getBoundingClientRect();if(t.bottom>boundary.bottom+.5||t.right>boundary.right+.5||t.left<boundary.left-.5)bad.push(e.textContent)});return{width:innerWidth,step:workflowDemo.getState().current+1,scrollWidth:document.documentElement.scrollWidth,pageHeight:document.documentElement.scrollHeight,sceneHeight:scene.height,clipping:bad}}));
  if([375,1200].includes(width))await p.locator('.page').screenshot({path:path.join(dir,`shots/step-${i+1}-${width}.png`)});
 }}
 // User controls and accessible keyboard movement.
 await p.evaluate(()=>workflowDemo.show(0));await p.locator('#next').click();const next=(await p.evaluate(()=>workflowDemo.getState())).current===1;await p.locator('#previous').click();const previous=(await p.evaluate(()=>workflowDemo.getState())).current===0;await p.locator('#tab-0').focus();await p.keyboard.press('ArrowRight');const keyboard=(await p.evaluate(()=>workflowDemo.getState())).current===1;
 // Run real time through one automatic transition, pause, resume, and manual selection.
 await p.goto('file://'+path.join(dir,'enquiry-animation.html'));await p.waitForTimeout(8400);const autoAdvanced=(await p.evaluate(()=>workflowDemo.getState())).current===1;await p.locator('#play-toggle').click();const paused=await p.evaluate(()=>workflowDemo.getState());await p.waitForTimeout(700);const afterPause=await p.evaluate(()=>workflowDemo.getState());await p.locator('#play-toggle').click();const resumed=(await p.evaluate(()=>workflowDemo.getState())).running;await p.locator('#tab-3').click();const manual=await p.evaluate(()=>workflowDemo.getState());
 const reducedPage=await b.newPage({viewport:{width:375,height:900},reducedMotion:'reduce'});await reducedPage.goto('file://'+path.join(dir,'enquiry-animation.html'));const reducedMotionPaused=!(await reducedPage.evaluate(()=>workflowDemo.getState())).running;
 const fit=[];for(const width of [1440,375]){await p.setViewportSize({width,height:1000});await p.goto('file://'+path.join(dir,'website-fit-preview.html'));const f=p.frames().find(x=>x.url().includes('enquiry-animation.html'));await f.evaluate(()=>document.fonts.ready);await f.evaluate(()=>workflowDemo.show(0));await p.waitForTimeout(400);fit.push(await p.evaluate(()=>({width:innerWidth,scrollWidth:document.documentElement.scrollWidth,frameWidth:document.querySelector('iframe').getBoundingClientRect().width,frameHeight:document.querySelector('iframe').getBoundingClientRect().height})));await p.locator('.ce-preview-section').screenshot({path:path.join(dir,`shots/website-fit-${width}.png`)});}
 await p.goto('file://'+path.join(dir,'enquiry-animation-portable.html')+'?static=1');const portable=await p.evaluate(()=>performance.getEntriesByType('resource').map(e=>e.name));
 const result={layout,fit,next,previous,keyboard,autoAdvanced,pauseWorked:paused.current===afterPause.current&&paused.elapsed===afterPause.elapsed&&!afterPause.running,resumed,manualSelectionPauses:manual.current===3&&!manual.running,reducedMotionPaused,portableExternalResources:portable,errors};
 fs.writeFileSync(path.join(dir,'checks.json'),JSON.stringify(result,null,2));console.log(JSON.stringify(result,null,2));await b.close();
})();

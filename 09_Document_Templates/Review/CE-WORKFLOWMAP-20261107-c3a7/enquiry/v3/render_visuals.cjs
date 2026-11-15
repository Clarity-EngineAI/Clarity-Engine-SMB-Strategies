const {chromium}=require('/Users/admin/Developer/worker-saas/node_modules/playwright');
const fs=require('fs'),path=require('path');
const dir=__dirname;
(async()=>{
 const browser=await chromium.launch({headless:true,executablePath:'/Users/admin/Library/Caches/ms-playwright/chromium_headless_shell-1248/chrome-headless-shell-mac-arm64/chrome-headless-shell'});
 const page=await browser.newPage({viewport:{width:1340,height:810},deviceScaleFactor:1});
 const errors=[];page.on('pageerror',e=>errors.push(e.message));
 await page.goto('file://'+path.join(dir,'enquiry-visuals.html'));await page.evaluate(()=>document.fonts.ready);
 await page.screenshot({path:path.join(dir,'shots/enquiry-visuals-1340.png'),fullPage:true});
 const checks=[];
 for(const width of [320,375,768,1050,1340,1600]){
 await page.setViewportSize({width,height:850});await page.evaluate(()=>document.fonts.ready);
 checks.push(await page.evaluate(()=>({width:innerWidth,scrollWidth:document.documentElement.scrollWidth,fonts:[...document.fonts].map(f=>({family:f.family,status:f.status})),letterOverlap:document.querySelector('.letter').getBoundingClientRect().bottom>document.querySelector('.actions').getBoundingClientRect().top,agentOverlap:document.querySelector('.tasklist').getBoundingClientRect().bottom>document.querySelector('.wait').getBoundingClientRect().top,textClip:[...document.querySelectorAll('.window')].flatMap(w=>[...w.querySelectorAll('p,.subject,.sender,.sender-role')].filter(e=>e.getBoundingClientRect().bottom>w.getBoundingClientRect().bottom+.5).map(e=>e.textContent)),titles:[...document.querySelectorAll('.stage-head h2')].map(e=>({text:e.textContent,overflow:e.getBoundingClientRect().bottom>e.parentElement.getBoundingClientRect().bottom}))})));
 if(width===375)await page.screenshot({path:path.join(dir,'shots/enquiry-visuals-375.png'),fullPage:true});
 }
 const exportPage=await browser.newPage({viewport:{width:360,height:450},deviceScaleFactor:3});await exportPage.goto('file://'+path.join(dir,'enquiry-visuals.html'));await exportPage.evaluate(()=>document.fonts.ready);
 await exportPage.addStyleTag({content:'.page{padding:0;width:360px;margin:0}.page>.logo,.page>.intro,.quick-flow,.connector,.page-footer{display:none}.flow{display:block;margin:0;max-width:none}.step{width:360px}.picture{width:360px;height:450px;margin:0}'});
 const names=['01-sarah-emails.png','02-ai-gets-it-ready.png','03-sam-approves.png','04-sarah-gets-reply.png'];
 for(let i=0;i<4;i++){await exportPage.evaluate(n=>{document.querySelectorAll('.step').forEach((e,j)=>e.style.display=j===n?'block':'none');window.scrollTo(0,0)},i);await exportPage.screenshot({path:path.join(dir,names[i]),fullPage:false});}
 await page.goto('file://'+path.join(dir,'enquiry-visuals-portable.html'));await page.setViewportSize({width:375,height:850});
 await page.screenshot({path:path.join(dir,'shots/enquiry-visuals-portable-375.png'),fullPage:true});
 const portable=await page.evaluate(()=>({width:innerWidth,scrollWidth:document.documentElement.scrollWidth,externalResources:performance.getEntriesByType('resource').map(e=>e.name),letterOverlap:document.querySelector('.letter').getBoundingClientRect().bottom>document.querySelector('.actions').getBoundingClientRect().top,agentOverlap:document.querySelector('.tasklist').getBoundingClientRect().bottom>document.querySelector('.wait').getBoundingClientRect().top}));
 fs.writeFileSync(path.join(dir,'checks.json'),JSON.stringify({checks,portable,errors},null,2));console.log(JSON.stringify({checks,portable,errors},null,2));await browser.close();
})();

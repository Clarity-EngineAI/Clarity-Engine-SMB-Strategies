const {chromium}=require('/Users/admin/Developer/worker-saas/node_modules/playwright');
const path=require('path'),fs=require('fs');
const out=__dirname;
(async()=>{
 const browser=await chromium.launch({headless:true,executablePath:'/Users/admin/Library/Caches/ms-playwright/chromium_headless_shell-1248/chrome-headless-shell-mac-arm64/chrome-headless-shell'});
 const page=await browser.newPage({viewport:{width:1340,height:730},deviceScaleFactor:1});
 const errors=[];page.on('pageerror',e=>errors.push(e.message));
 await page.goto('file://'+path.join(out,'enquiry-visuals.html')); await page.evaluate(()=>document.fonts.ready);
 await page.screenshot({path:path.join(out,'shots/enquiry-visuals-1340.png'),fullPage:true});
 const checks=[];
 for(const width of [375,320,768,1050,1340,1600]){
 await page.setViewportSize({width,height:900}); await page.evaluate(()=>document.fonts.ready);
 checks.push(await page.evaluate(()=>({width:innerWidth,scrollWidth:document.documentElement.scrollWidth,fonts:[...document.fonts].map(f=>({family:f.family,status:f.status})),pictures:[...document.querySelectorAll('.picture')].map(e=>({id:e.id,w:e.getBoundingClientRect().width,h:e.getBoundingClientRect().height})),bodyOverlapsActions:document.querySelector('.compose-body').getBoundingClientRect().bottom>document.querySelector('.compose-actions').getBoundingClientRect().top,captionOverflow:[...document.querySelectorAll('.picture')].map(e=>({id:e.id,overflow:e.querySelector('.caption').getBoundingClientRect().bottom>e.getBoundingClientRect().bottom}))})));
 if(width===375) await page.screenshot({path:path.join(out,'shots/enquiry-visuals-375.png'),fullPage:true});
 }
 const pngpage=await browser.newPage({viewport:{width:360,height:450},deviceScaleFactor:3});
 await pngpage.goto('file://'+path.join(out,'enquiry-visuals.html'));await pngpage.evaluate(()=>document.fonts.ready);
 await pngpage.addStyleTag({content:'.page{padding:0;width:360px;margin:0}.page>header,.connector,.page-footer{display:none}.flow{display:block}.step{width:360px}.picture{width:360px;height:450px;margin:0}'});
 const names=['01-sarah-emails.png','02-ai-gets-it-ready.png','03-sam-approves.png','04-sarah-gets-reply.png'];
 for(let i=0;i<4;i++) await pngpage.locator('#picture-'+(i+1)).screenshot({path:path.join(out,names[i])});
 await page.goto('file://'+path.join(out,'enquiry-visuals-portable.html')); await page.setViewportSize({width:375,height:900});
 await page.screenshot({path:path.join(out,'shots/enquiry-visuals-portable-375.png'),fullPage:true});
 const portable=await page.evaluate(()=>({width:innerWidth,scrollWidth:document.documentElement.scrollWidth,externalResources:performance.getEntriesByType('resource').map(e=>e.name),bodyOverlapsActions:document.querySelector('.compose-body').getBoundingClientRect().bottom>document.querySelector('.compose-actions').getBoundingClientRect().top}));
 fs.writeFileSync(path.join(out,'checks.json'),JSON.stringify({checks,portable,errors},null,2));
 console.log(JSON.stringify({checks,portable,errors},null,2));
 await browser.close();
})();

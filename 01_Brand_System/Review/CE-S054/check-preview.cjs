const {chromium}=require('/Users/admin/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/playwright');
const fs=require('fs');const path=require('path');
(async()=>{
 const out=path.resolve('01_Brand_System/Review/CE-S054');fs.mkdirSync(out,{recursive:true});
 const browser=await chromium.launch({channel:'chrome',headless:true});const page=await browser.newPage({viewport:{width:1100,height:1000}});
 const errors=[],external=[];page.on('pageerror',e=>errors.push(e.message));page.on('request',r=>{if(/^https?:/.test(r.url()))external.push(r.url())});
 await page.goto('file://'+path.resolve('01_Brand_System/CE-012_DOCUMENT_STYLE_PREVIEW.html'));
 const geometry=()=>page.evaluate(()=>({overflow:document.documentElement.scrollWidth>innerWidth, sheets:[...document.querySelectorAll('.sheet')].map(s=>{const m=s.querySelector('main'),f=s.querySelector('footer');return {height:s.getBoundingClientRect().height,overlap:m.getBoundingClientRect().bottom>f.getBoundingClientRect().top,overflow:s.scrollHeight>s.clientHeight+1,mainOverflow:m.scrollHeight>m.clientHeight+1}})}));
 const results={pages:await page.locator('.sheet').count(),desktop:await geometry()};
 results.images=await page.locator('img').evaluateAll(xs=>xs.every(x=>x.complete&&x.naturalWidth>0));
 results.brokenFragments=await page.locator('a[href^="#"]').evaluateAll(as=>as.map(a=>a.hash).filter(h=>!document.getElementById(decodeURIComponent(h.slice(1)))));
 for(let i=0;i<6;i++)await page.locator('.sheet').nth(i).screenshot({path:path.join(out,`page-${i+1}.png`)});
 await page.keyboard.press('Tab');results.keyboardSkipLink=await page.locator('.skip').evaluate(x=>x===document.activeElement);
 await page.setViewportSize({width:390,height:844});results.mobile=await geometry();results.mobile.minimumVisualLabelPx=await page.locator('.node').first().evaluate(x=>getComputedStyle(x).fontSize);await page.screenshot({path:path.join(out,'mobile.png'),fullPage:true});
 await page.setViewportSize({width:550,height:1000});results.reflowProxy=await geometry();
 await page.setViewportSize({width:1100,height:1000});await page.emulateMedia({media:'print'});results.print=await geometry();await page.locator('.sheet').nth(5).screenshot({path:path.join(out,'print-flowchart.png')});
 results.errors=errors;results.externalRequests=external;results.limits=['System fallback font only','550 px reflow proxy, not actual 200% zoom','No physical print, screen reader, PDF export or participant trial'];
 fs.writeFileSync(path.join(out,'BROWSER_CHECKS.json'),JSON.stringify(results,null,2));console.log(JSON.stringify(results,null,2));await browser.close();
})().catch(e=>{console.error(e);process.exit(1)});

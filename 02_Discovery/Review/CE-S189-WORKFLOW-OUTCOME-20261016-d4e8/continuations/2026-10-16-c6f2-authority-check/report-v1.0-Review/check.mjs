import fs from 'node:fs';import path from 'node:path';import {createRequire} from 'node:module';import {fileURLToPath,pathToFileURL} from 'node:url';
const here=path.dirname(fileURLToPath(import.meta.url));const evidence=path.resolve(here,'../local-evidence/browser');fs.mkdirSync(evidence,{recursive:true});
const require=createRequire('/Users/admin/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/playwright/package.json');const {chromium}=require('playwright');
const browser=await chromium.launch({executablePath:'/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',headless:true});
const results={viewports:[],keyboard:{},source_rows:[],svg:{},unrun:['physical print','screen reader','participant understanding','software capability','Brad visual acceptance']};
try{const page=await browser.newPage({viewport:{width:1400,height:1100}});await page.goto(pathToFileURL(path.join(here,'Clarity-Engine-discovery-Review.html')).href);
const trace=JSON.parse(fs.readFileSync(path.join(here,'TRACEABILITY.json')));
results.source_rows=await page.evaluate(items=>items.map(x=>{const r=document.getElementById(x.target);return {source:x.source,page:x.pdf_page,ok:!!r&&r.children[1].textContent===JSON.stringify(x.exact_value)};}),trace.items);
results.links=await page.evaluate(()=>[...document.querySelectorAll('a[href^="#"]')].map(a=>({target:a.hash,exists:!!document.getElementById(a.hash.slice(1))})));results.static=await page.evaluate(()=>({scripts:document.scripts.length,externalResources:[...document.querySelectorAll('[src],link[href]')].map(x=>x.getAttribute('src')||x.getAttribute('href')).filter(x=>/^https?:/.test(x))}));
await page.emulateMedia({media:'print'});
results.svg=await page.evaluate(()=>{const s=document.querySelector('svg');return {labels:[...s.querySelectorAll('text')].map(x=>{const b=x.getBBox();return {text:x.textContent,x:b.x,y:b.y,width:b.width,height:b.height,outside:b.x<0||b.y<0||b.x+b.width>980||b.y+b.height>286}}),nodes:s.querySelectorAll('.node rect').length,arrows:s.querySelectorAll('[marker-end]').length,sourceIds:[...s.querySelectorAll('[data-source]')].map(x=>x.dataset.source)};});
for(let i=1;i<=3;i++)await page.locator('#reader-'+i).screenshot({path:path.join(evidence,`reader-${i}-print.png`)});
await page.emulateMedia({media:'screen'});
for(const width of [1400,390,320,195]){await page.setViewportSize({width,height:1000});const check=await page.evaluate(()=>({width:innerWidth,documentWidth:document.documentElement.scrollWidth,overflow:document.documentElement.scrollWidth>innerWidth,font:getComputedStyle(document.body).fontSize,mapOverflow:document.querySelector('.map-scroll').scrollWidth>document.querySelector('.map-scroll').clientWidth}));results.viewports.push(check);if(width===390)for(let i=1;i<=3;i++)await page.locator('#reader-'+i).screenshot({path:path.join(evidence,`reader-${i}-mobile-390.png`)});}
await page.setViewportSize({width:390,height:1000});await page.goto(pathToFileURL(path.join(here,'Clarity-Engine-discovery-Review.html')).href);
await page.keyboard.press('Tab');results.keyboard.first=await page.evaluate(()=>document.activeElement.className);await page.keyboard.press('Enter');results.keyboard.skipTarget=await page.evaluate(()=>location.hash);
await page.locator('.map-scroll').focus();await page.keyboard.press('ArrowRight');await page.waitForTimeout(200);results.keyboard.mapScroll=await page.locator('.map-scroll').evaluate(x=>({focused:document.activeElement===x,left:x.scrollLeft,outline:getComputedStyle(x).outlineStyle}));
await page.locator('a[href="#proposal"]').last().click();results.keyboard.proposalTarget=await page.evaluate(()=>location.hash);
await page.setViewportSize({width:1400,height:1000});await page.emulateMedia({media:'print'});
results.print=await page.evaluate(()=>({decisionBackground:getComputedStyle(document.querySelector('.decision')).backgroundColor,bodyFont:getComputedStyle(document.body).fontSize,comparisonProposalBackground:getComputedStyle(document.querySelector('.comparison thead th:nth-child(3)')).backgroundColor}));
fs.writeFileSync(path.join(here,'BROWSER_CHECKS.json'),JSON.stringify(results,null,2)+'\n');
console.log(JSON.stringify({rows:results.source_rows.length,rowFailures:results.source_rows.filter(x=>!x.ok),links:results.links.length,linkFailures:results.links.filter(x=>!x.exists),viewports:results.viewports,svgOutside:results.svg.labels.filter(x=>x.outside),keyboard:results.keyboard,static:results.static,print:results.print}));
}finally{await browser.close();}

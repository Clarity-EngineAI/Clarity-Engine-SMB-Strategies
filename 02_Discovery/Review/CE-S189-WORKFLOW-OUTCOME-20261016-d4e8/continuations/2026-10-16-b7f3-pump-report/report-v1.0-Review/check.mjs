import fs from 'node:fs';import path from 'node:path';import {createRequire} from 'node:module';import {fileURLToPath,pathToFileURL} from 'node:url';
const here=path.dirname(fileURLToPath(import.meta.url));const require=createRequire('/Users/admin/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/playwright/package.json');const {chromium}=require('playwright');
const browser=await chromium.launch({executablePath:'/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',headless:true});
try{
 const page=await browser.newPage({viewport:{width:1400,height:1200},javaScriptEnabled:false});const failures=[];const requests=[];
 page.on('request',r=>requests.push(r.url()));
 await page.goto(pathToFileURL(path.join(here,'Clarity-Engine-pump-repair-Review.html')).href);await page.evaluate(()=>document.fonts.ready);
 const desktop=await page.evaluate(()=>({
  pages:document.querySelectorAll('.sheet').length,readers:document.querySelectorAll('.reader').length,
  minFont:Math.min(...[...document.querySelectorAll('p,td,th,dd,dt,footer,a,svg text')].map(e=>parseFloat(getComputedStyle(e).fontSize))),
  fonts:[...new Set([...document.querySelectorAll('p,td,svg text')].map(e=>getComputedStyle(e).fontFamily))],
  overflow:[...document.querySelectorAll('.sheet')].flatMap((s,i)=>{const b=s.getBoundingClientRect();return [...s.querySelectorAll('p,table,svg,h1,h2,h3')].filter(e=>{const r=e.getBoundingClientRect();return r.right>b.right+1||r.left<b.left-1;}).map(e=>({page:i+1,text:e.textContent.slice(0,60)}));}),
  links:[...document.querySelectorAll('a')].map(a=>({href:a.getAttribute('href'),valid:!!document.querySelector(a.getAttribute('href'))})),
  scripts:document.scripts.length,ids:[...document.querySelectorAll('[id]')].map(x=>x.id),
  svg:{role:document.querySelector('svg').getAttribute('role'),name:document.querySelector('svg title').textContent,description:document.querySelector('svg desc').textContent}
 }));
 if(desktop.overflow.length||desktop.readers!==3||desktop.minFont<14.66||desktop.links.some(x=>!x.valid)||new Set(desktop.ids).size!==desktop.ids.length)failures.push('desktop');
 fs.mkdirSync(path.join(here.parent||path.dirname(here),'local-evidence/browser'),{recursive:true});
 const out=path.join(path.dirname(here),'local-evidence/browser');
 const mobile=[];
 for(const width of [320,390,700,768]){
  await page.setViewportSize({width,height:900});await page.goto(pathToFileURL(path.join(here,'Clarity-Engine-pump-repair-Review.html')).href);
  const result=await page.evaluate(()=>({width:innerWidth,scrollWidth:document.documentElement.scrollWidth,overflow:[...document.querySelectorAll('p,h1,h2,td,th,a')].filter(e=>e.getBoundingClientRect().width>0).filter(e=>{const r=e.getBoundingClientRect();return r.right>innerWidth+1||r.left< -1;}).map(e=>e.textContent.slice(0,80))}));mobile.push(result);if(result.scrollWidth>width||result.overflow.length)failures.push('mobile '+width);
  if(width===390){await page.locator('#reader-3').screenshot({path:path.join(out,'mobile-check.png')});await page.locator('#source-3').screenshot({path:path.join(out,'mobile-source-stages.png')});}
 }
 await page.setViewportSize({width:1400,height:1200});await page.goto(pathToFileURL(path.join(here,'Clarity-Engine-pump-repair-Review.html')).href);
 const keyboard=[];const linkCount=await page.locator('a').count();
 for(let i=0;i<linkCount;i++){await page.keyboard.press('Tab');keyboard.push(await page.evaluate(()=>({tag:document.activeElement.tagName,href:document.activeElement.getAttribute('href'),outline:getComputedStyle(document.activeElement).outlineStyle,visible:document.activeElement.getBoundingClientRect().width>0})));}
 if(keyboard.some(x=>x.tag!=='A'||!x.visible||x.outline==='none'))failures.push('keyboard');
 await page.goto(pathToFileURL(path.join(here,'Clarity-Engine-pump-repair-Review.html')).href);await page.keyboard.press('Tab');await page.keyboard.press('Enter');const skip=await page.evaluate(()=>location.hash);if(skip!=='#reader-1')failures.push('skip');
 const cells=await page.evaluate(()=>[...document.querySelectorAll('.sheet')].flatMap((sheet,index)=>{const outer=sheet.getBoundingClientRect();return [...sheet.querySelectorAll('td,th')].filter(e=>e.closest('thead')===null).map(e=>{const b=e.getBoundingClientRect();return {page:index+1,text:e.textContent,x:b.left-outer.left,y:b.top-outer.top,width:b.width,height:b.height,sheetWidth:outer.width,sheetHeight:outer.height};});}));
 fs.writeFileSync(path.join(here,'PDF_CELL_BOUNDS.json'),JSON.stringify(cells,null,2)+'\n');
 const trace=JSON.parse(fs.readFileSync(path.join(here,'TRACEABILITY.json')));const coverage=[];
 for(const item of trace.items){const text=await page.locator('#'+item.target).textContent();coverage.push({target:item.target,present:!!text,source_row:item.source_row});if(!text)failures.push('source '+item.target);}
 await page.emulateMedia({media:'print'});
 const print=await page.evaluate(()=>[...document.querySelectorAll('.sheet')].map((s,i)=>({page:i+1,width:s.offsetWidth,height:s.offsetHeight,contentBottom:Math.max(...[...s.querySelector('.content').children].map(e=>e.getBoundingClientRect().bottom)),footerTop:s.querySelector('footer').getBoundingClientRect().top})));
 if(print.some(x=>x.contentBottom>x.footerTop-6))failures.push('print');
 fs.writeFileSync(path.join(here,'BROWSER_CHECKS.json'),JSON.stringify({desktop,mobile,keyboard,skip,coverage,print,networkRequests:requests.filter(x=>!x.startsWith('file:')),failures,limits:['Headless installed Chrome only','700 px viewport is effective 200 percent reflow, not native zoom UI','Physical print, screen reader, other browsers/devices and participant trials unrun']},null,2)+'\n');
 console.log(JSON.stringify({pages:desktop.pages,links:desktop.links.length,mobile,keyboard:keyboard.length,failures}));if(failures.length)process.exitCode=1;
}finally{await browser.close();}

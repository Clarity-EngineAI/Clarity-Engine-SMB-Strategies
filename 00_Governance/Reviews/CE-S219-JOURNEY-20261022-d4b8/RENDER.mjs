import fs from 'node:fs';
import path from 'node:path';
import {marked} from '/Users/admin/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/marked/lib/marked.esm.js';
import {chromium} from '/Users/admin/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/playwright/index.mjs';
const root=process.cwd(), dir=path.join(root,'02_Discovery/Review/CE-S219-PLAN-EXAMPLE-20261022-d4b8'), evidence=path.join(root,'00_Governance/Reviews/CE-S219-JOURNEY-20261022-d4b8/local-evidence/render');
fs.mkdirSync(evidence,{recursive:true});
const css=`*{box-sizing:border-box}html{color-scheme:light}body{margin:0;background:#fff;color:#202020;font:17px/1.6 Arial,Helvetica,sans-serif}main{max-width:960px;margin:0 auto;padding:34px 32px 60px}.brand{font-size:15px;font-weight:700;letter-spacing:.03em;border-bottom:1px solid #aaa;padding-bottom:16px}nav{display:flex;flex-wrap:wrap;gap:8px 24px;padding:18px 0 12px}a{color:#153d66;text-underline-offset:3px}a:focus-visible{outline:3px solid #153d66;outline-offset:4px}h1{font-size:34px;line-height:1.2;margin:22px 0 14px;letter-spacing:-.6px}h2{font-size:23px;line-height:1.3;margin:34px 0 12px}p,ul,ol{margin:0 0 18px}li{margin-bottom:8px}table{border-collapse:collapse;width:100%;margin:18px 0 26px;font-size:16px;table-layout:fixed}th,td{padding:13px 12px;text-align:left;vertical-align:top;border-bottom:1px solid #b7b7b7;overflow-wrap:anywhere}th{border-top:2px solid #333;background:#f4f4f4}th:first-child{width:33%}footer{border-top:1px solid #aaa;margin-top:36px;padding-top:16px;font-size:14px;color:#444}section{scroll-margin-top:18px}@media(max-width:600px){main{padding:22px 18px 36px}h1{font-size:29px}h2{font-size:22px}table,thead,tbody,tr,th,td{display:block;width:100%;table-layout:auto}thead{display:none}tr{border-top:1px solid #777;margin-bottom:20px;padding-top:10px}td{border:0;padding:7px 0}td:before{content:attr(data-label);display:block;font-size:14px;font-weight:700;color:#444}td:first-child{font-size:18px}nav{font-size:16px}}@media print{body{font-size:11pt}main{max-width:none;padding:0}nav{display:none}h1{font-size:23pt}h2{font-size:16pt;break-after:avoid}table{font-size:10.5pt}tr{break-inside:avoid}a{color:inherit}footer{font-size:9pt}}`;
for(const name of ['SETUP_AND_LEARNING_PLAN','ROADMAP','BRAD_INSTRUCTIONS']){
 let md=fs.readFileSync(path.join(dir,name+'.md'),'utf8').replace('No saving is promised.','No time saving is promised.');fs.writeFileSync(path.join(dir,name+'.md'),md);
 const title=name==='SETUP_AND_LEARNING_PLAN'?'Setup and learning plan':name==='ROADMAP'?'Longer term roadmap':'Use the plan with an owner';
 let body=marked.parse(md).replace(/<h1>Clarity Engine \| /,'<h1>').replaceAll('<th>','<th scope="col">');
 let html=`<!doctype html><html lang="en-NZ"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="referrer" content="no-referrer"><title>Clarity Engine | ${title}</title><style>${css}</style></head><body><main><div class="brand">CLARITY ENGINE</div><nav aria-label="Documents"><a href="SETUP_AND_LEARNING_PLAN.html">Setup and learning plan</a><a href="ROADMAP.html">Later opportunities</a><a href="BRAD_INSTRUCTIONS.html">Brad's instructions</a></nav>${body}<footer>Clarity Engine · Harbour Garden Care · 22 October 2026<br><a href="../../../00_Governance/Reviews/CE-S219-JOURNEY-20261022-d4b8/PROTOTYPE_BACKGROUND.md">Background records</a></footer></main></body></html>`;
 fs.writeFileSync(path.join(dir,name+'.html'),html);
}
const browser=await chromium.launch({executablePath:'/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',headless:true});
const results=[];
for(const name of ['SETUP_AND_LEARNING_PLAN','ROADMAP','BRAD_INSTRUCTIONS']){
 for(const width of [1440,390,320]){
  const page=await browser.newPage({viewport:{width,height:1000}});const errors=[];page.on('pageerror',e=>errors.push(e.message));
  await page.goto('file://'+path.join(dir,name+'.html'));
  await page.evaluate(()=>{for(const t of document.querySelectorAll('table')){const labels=[...t.querySelectorAll('thead th')].map(x=>x.textContent);for(const row of t.querySelectorAll('tbody tr'))[...row.children].forEach((td,i)=>td.dataset.label=labels[i]);}});
  // Persist responsive table labels in the document once; labels retain proper table headers on desktop.
  if(width===1440){let doc=await page.content();fs.writeFileSync(path.join(dir,name+'.html'),doc)}
  const check=await page.evaluate(()=>({overflow:document.documentElement.scrollWidth>innerWidth,h1:document.querySelectorAll('h1').length,links:[...document.querySelectorAll('a')].map(a=>a.getAttribute('href')),externalAssets:[...document.querySelectorAll('[src]')].map(x=>x.getAttribute('src')),missingLabels:[...document.querySelectorAll('tbody td')].filter(x=>!x.dataset.label).length}));
  await page.keyboard.press('Tab');const focus=await page.evaluate(()=>({tag:document.activeElement.tagName,text:document.activeElement.textContent,outline:getComputedStyle(document.activeElement).outlineStyle}));
  await page.screenshot({path:path.join(evidence,name+'-'+width+'.png'),fullPage:true});
  results.push({name,width,...check,focus,errors});await page.close();
 }
}
await browser.close();fs.writeFileSync(path.join(evidence,'BROWSER_CHECKS.json'),JSON.stringify(results,null,2)+'\n');console.log(JSON.stringify(results.map(({name,width,overflow,missingLabels,focus,errors})=>({name,width,overflow,missingLabels,keyboardFocus:focus.outline,errors})),null,2));

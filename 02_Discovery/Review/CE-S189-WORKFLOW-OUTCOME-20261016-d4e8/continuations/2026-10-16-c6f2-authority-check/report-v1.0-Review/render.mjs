import fs from 'node:fs';
import path from 'node:path';
import {createRequire} from 'node:module';
import {fileURLToPath,pathToFileURL} from 'node:url';
const here=path.dirname(fileURLToPath(import.meta.url));
const require=createRequire('/Users/admin/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/playwright/package.json');
const {chromium}=require('playwright');
const browser=await chromium.launch({executablePath:'/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',headless:true});
try{
const page=await browser.newPage({viewport:{width:1400,height:1200},deviceScaleFactor:1});
await page.goto(pathToFileURL(path.join(here,'report-unpaginated.html')).href);
await page.emulateMedia({media:'print'});await page.evaluate(()=>document.fonts.ready);
const result=await page.evaluate(()=>{
const header=()=>document.querySelector('header').cloneNode(true),footer=()=>document.querySelector('footer').cloneNode(true);
let sheets=[];
for(const source of document.querySelectorAll('.source-section')){
 let current,body,table,tbody,count=0;
 const create=()=>{
  current=document.createElement('article');current.className='sheet background';current.append(header());body=document.createElement('main');body.className='page-content';current.append(body);current.append(footer());document.body.append(current);sheets.push(current);
  const heading=source.querySelector('h2').cloneNode(true);if(count++) {heading.removeAttribute('id');heading.innerHTML+=' <span class="continued">(continued)</span>';}body.append(heading);
  const explanation=source.querySelector('p').cloneNode(true);if(count===1&&explanation.textContent)body.append(explanation);
  table=document.createElement('table');table.className='record-table';table.append(source.querySelector('thead').cloneNode(true));tbody=document.createElement('tbody');table.append(tbody);body.append(table);
 };
 create();
 for(const row of Array.from(source.querySelectorAll('tbody>tr'))){
  tbody.append(row);const bottom=table.getBoundingClientRect().bottom,limit=current.querySelector('footer').getBoundingClientRect().top-10;
  if(bottom>limit){row.remove();if(!tbody.children.length)throw new Error('One row exceeds a full background page: '+row.textContent);create();tbody.append(row);if(table.getBoundingClientRect().bottom>current.querySelector('footer').getBoundingClientRect().top-10)throw new Error('Oversized record row');}
 }
}
document.querySelector('#source-sections').remove();
const all=[...document.querySelectorAll('.sheet')],map={};
all.forEach((s,i)=>{s.querySelector('.page-number').textContent=`${i+1} / ${all.length}`;for(const e of s.querySelectorAll('[id]'))map[e.id]=i+1;if(s.id)map[s.id]=i+1;});
document.querySelectorAll('[data-page-ref]').forEach(e=>{if(!map[e.dataset.pageRef])throw new Error('Missing target');e.textContent='page '+map[e.dataset.pageRef];});
document.querySelectorAll('.comparison tbody tr').forEach(tr=>[...tr.children].forEach((td,i)=>td.dataset.label=['Recorded today','Checklist first','Optional AI assistance'][i]));
const overflow=all.map((s,i)=>({page:i+1,bodyBottom:Math.max(...[...s.querySelector('.page-content').children].map(x=>x.getBoundingClientRect().bottom)),footerTop:s.querySelector('footer').getBoundingClientRect().top})).filter(x=>x.bodyBottom>x.footerTop-6);
return {pages:all.length,map,overflow,html:'<!doctype html>\n'+document.documentElement.outerHTML,font:getComputedStyle(document.body).fontFamily};
});
if(result.overflow.length){fs.writeFileSync(path.join(here,'FIT_FAILURE.json'),JSON.stringify(result.overflow,null,2));throw new Error('Reader or background overflow: '+JSON.stringify(result.overflow));}
fs.writeFileSync(path.join(here,'Clarity-Engine-discovery-Review.html'),result.html);
delete result.html;fs.writeFileSync(path.join(here,'PAGINATION.json'),JSON.stringify(result,null,2)+'\n');
const trace=JSON.parse(fs.readFileSync(path.join(here,'TRACEABILITY.json'),'utf8'));trace.items.forEach(x=>{x.pdf_page=result.map[x.target];if(!x.pdf_page)throw new Error('Unmapped source '+x.source);x.html_target='#'+x.target;});fs.writeFileSync(path.join(here,'TRACEABILITY.json'),JSON.stringify(trace,null,2)+'\n');
await page.pdf({path:path.join(here,'Clarity-Engine-discovery-Review.pdf'),preferCSSPageSize:true,printBackground:false,tagged:true,outline:true});
console.log(JSON.stringify({pages:result.pages,overflow:result.overflow,font:result.font}));
}finally{await browser.close();}

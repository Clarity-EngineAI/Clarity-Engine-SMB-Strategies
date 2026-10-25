import fs from 'node:fs';
import path from 'node:path';
import {createRequire} from 'node:module';
import {fileURLToPath,pathToFileURL} from 'node:url';
const here=path.dirname(fileURLToPath(import.meta.url));
const require=createRequire('/Users/admin/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/playwright/package.json');
const {chromium}=require('playwright');
const browser=await chromium.launch({executablePath:'/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',headless:true});
try{
 const page=await browser.newPage({viewport:{width:1400,height:1200}});
 await page.goto(pathToFileURL(path.join(here,'report-unpaginated.html')).href);
 await page.emulateMedia({media:'print'});await page.evaluate(()=>document.fonts.ready);
 const result=await page.evaluate(()=>{
  const clone=s=>document.querySelector(s).cloneNode(true);
  for(const source of [...document.querySelectorAll('.build-section')]){
   let current,body,count=0;
   const create=()=>{
    current=document.createElement('article');current.className='sheet background';
    if(count===0)current.id=source.dataset.target;
    current.append(clone('header'));body=document.createElement('div');body.className='content source-body';
    const h=document.createElement('h2');h.textContent=source.dataset.title+(count++?' (continued)':'');body.append(h);current.append(body);current.append(clone('footer'));document.body.append(current);
   };
   const fits=()=>body.lastElementChild.getBoundingClientRect().bottom<=current.querySelector('footer').getBoundingClientRect().top-10;
   create();
   for(const item of [...source.children]){
    const table=item.querySelector('table');
    if(table){
     const allRows=[...table.querySelectorAll('tbody>tr')];let tableBody,wrapper;
     const newTable=first=>{wrapper=document.createElement('div');if(first)wrapper.id=item.id;body.append(wrapper);const t=document.createElement('table');t.append(table.querySelector('thead').cloneNode(true));tableBody=document.createElement('tbody');t.append(tableBody);wrapper.append(t);};
     newTable(true);
     for(const row of allRows){tableBody.append(row);if(!fits()){row.remove();if(!tableBody.children.length){const id=wrapper.id;wrapper.remove();create();newTable(false);wrapper.id=id;}else{create();newTable(false);}tableBody.append(row);if(!fits())throw new Error('Oversized source row '+row.id);}}
    }else{
     body.append(item);if(!fits()){item.remove();create();body.append(item);if(!fits())throw new Error('Oversized source block '+item.id);}
    }
   }
  }
  document.querySelector('#build-sections').remove();
  const all=[...document.querySelectorAll('.sheet')],map={};
  all.forEach((s,i)=>{s.querySelector('.page-number').textContent=`${i+1} / ${all.length}`;if(s.id)map[s.id]=i+1;for(const e of s.querySelectorAll('[id]'))map[e.id]=i+1;});
  for(const ref of document.querySelectorAll('[data-page-ref]')){if(!map[ref.dataset.pageRef])throw new Error('Unresolved page reference');ref.textContent='page '+map[ref.dataset.pageRef];}
  for(const table of document.querySelectorAll('.source-body table')){const labels=[...table.querySelectorAll('thead th')].map(x=>x.textContent);for(const tr of table.querySelectorAll('tbody tr'))[...tr.children].forEach((td,i)=>td.dataset.label=labels[i]);}
  const overflow=all.map((s,i)=>({page:i+1,bottom:Math.max(...[...s.querySelector('.content').children].map(x=>x.getBoundingClientRect().bottom)),footer:s.querySelector('footer').getBoundingClientRect().top})).filter(x=>x.bottom>x.footer-6);
  const links=[...document.querySelectorAll('a')].map(a=>({href:a.getAttribute('href'),valid:!!document.querySelector(a.getAttribute('href'))}));
  return {pages:all.length,map,overflow,links,html:'<!doctype html>\n'+document.documentElement.outerHTML,font:getComputedStyle(document.body).fontFamily};
 });
 fs.writeFileSync(path.join(here,'PAGINATION.json'),JSON.stringify({...result,html:undefined},null,2)+'\n');
 if(result.overflow.length||result.links.some(x=>!x.valid))throw new Error('Fit/link failure '+JSON.stringify(result.overflow));
 fs.writeFileSync(path.join(here,'Clarity-Engine-pump-repair-Review.html'),result.html);
 const trace=JSON.parse(fs.readFileSync(path.join(here,'TRACEABILITY.json')));
 for(const x of trace.items){x.pdf_page=result.map[x.target];x.html_target='#'+x.target;if(!x.pdf_page)throw new Error('Source target missing '+x.target);}
 fs.writeFileSync(path.join(here,'TRACEABILITY.json'),JSON.stringify(trace,null,2)+'\n');
 await page.pdf({path:path.join(here,'Clarity-Engine-pump-repair-Review.pdf'),preferCSSPageSize:true,printBackground:false,tagged:true,outline:true});
 console.log(JSON.stringify({pages:result.pages,overflow:result.overflow,font:result.font}));
}finally{await browser.close();}

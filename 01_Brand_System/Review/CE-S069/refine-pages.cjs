const {chromium}=require('/Users/admin/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/playwright');
const fs=require('fs'),path=require('path');
(async()=>{const b=await chromium.launch({channel:'chrome',headless:true});const p=await b.newPage();await p.route('**/*',r=>r.abort());const root=path.resolve('01_Brand_System/Website_Mockup_v4');
 for(const route of fs.readdirSync(root,{recursive:true}).filter(f=>f.endsWith('.html')&&f!=='index.html')){
  const file=path.join(root,route);await p.setContent(fs.readFileSync(file,'utf8'));
  await p.evaluate(()=>{
   // Centre direct section introductions too; repeated detail remains below the introduction.
   document.querySelectorAll('main section.section:not(.detail-cta)').forEach(section=>{
    const first=section.firstElementChild;
    if(!first?.matches('p.eyebrow'))return;
    const group=document.createElement('div');group.className='v4-heading';section.prepend(group);
    let node=first;
    while(node&&node.matches('p,h2')){const next=node.nextElementSibling;group.append(node);node=next;}
   });
   const reading=document.querySelector('main.resource-body');
   if(reading){const group=document.createElement('div');group.className='v4-resource-heading';reading.prepend(group);let node=group.nextElementSibling;while(node&&node.matches('p,h1')){const next=node.nextElementSibling;group.append(node);node=next;}}
   document.querySelectorAll('a[href]').forEach(link=>{
    const value=link.getAttribute('href');if(value.endsWith('index.html#setups'))link.setAttribute('href',value.replace('#setups','#tools'));
    if(value.endsWith('index.html#contact'))link.setAttribute('href',value.replace('index.html#contact','contact.html'));
   });
  });fs.writeFileSync(file,'<!doctype html>'+await p.content().then(s=>s.replace(/<!doctype html>/i,''))+'\n');
 }
 await b.close();console.log('Supporting headings and legacy home links refined.');})();

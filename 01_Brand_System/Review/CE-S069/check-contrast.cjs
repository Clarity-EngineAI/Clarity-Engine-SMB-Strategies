const {chromium}=require('/Users/admin/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/playwright');const fs=require('fs'),path=require('path');
(async()=>{const b=await chromium.launch({channel:'chrome',headless:true});const p=await b.newPage({viewport:{width:390,height:844}});const issues=[];
for(const f of fs.readdirSync('01_Brand_System/Website_Mockup_v4',{recursive:true}).filter(f=>f.endsWith('.html'))){for(const palette of ['olive','lime']){await p.goto('http://127.0.0.1:8894/'+f+'?palette='+palette);const found=await p.evaluate(()=>{
 const rgba=s=>s.match(/[\d.]+/g)?.map(Number)||[0,0,0,0];
 const over=(c,b)=>{const a=c[3]??1;return c.slice(0,3).map((x,i)=>x*a+b[i]*(1-a))};
 const luminance=c=>c.map(n=>{n/=255;return n<=.04045?n/12.92:((n+.055)/1.055)**2.4}).reduce((v,x,i)=>v+x*[.2126,.7152,.0722][i],0);
 const issues=[];
 for(const e of document.querySelectorAll('body *')){
  if(![...e.childNodes].some(n=>n.nodeType===3&&n.textContent.trim())||!e.getClientRects().length||['SCRIPT','STYLE','OPTION','NOSCRIPT'].includes(e.tagName))continue;
  const cs=getComputedStyle(e);if(cs.visibility==='hidden'||cs.opacity==='0')continue;
  let layers=[],current=e;while(current){layers.unshift(rgba(getComputedStyle(current).backgroundColor));current=current.parentElement;}
  let bg=[255,255,255];for(const c of layers)bg=over(c,bg);const fg=over(rgba(cs.color),bg);const l1=luminance(fg),l2=luminance(bg),ratio=(Math.max(l1,l2)+.05)/(Math.min(l1,l2)+.05);const size=parseFloat(cs.fontSize),weight=parseInt(cs.fontWeight),required=size>=24||(weight>=700&&size>=18.66)?3:4.5;
  if(ratio<required-.02)issues.push({tag:e.tagName,cls:e.className,text:e.textContent.trim().slice(0,80),color:cs.color,bg,ratio:Math.round(ratio*100)/100,required});
 }return issues;
});if(found.length)issues.push({page:f,palette,issues:found});}}
await b.close();const r={passed:!issues.length,method:'Computed text and nearest opaque ancestor background, both palettes, 390 px. Excludes placeholders, hover/focus and images; not an accessibility certification.',issues};fs.writeFileSync('01_Brand_System/Review/CE-S069/CONTRAST_CHECKS.json',JSON.stringify(r,null,2)+'\n');console.log(JSON.stringify(r));})();

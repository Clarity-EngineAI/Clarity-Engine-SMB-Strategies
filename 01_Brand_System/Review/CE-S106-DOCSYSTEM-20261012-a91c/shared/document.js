/* CE-DOC-106 v1.0.1 Review. Local actions only; no network or automatic storage. */
document.querySelectorAll('[data-print]').forEach(b=>b.addEventListener('click',()=>window.print()));
document.querySelectorAll('.tooltip-trigger').forEach(e=>{e.addEventListener('keydown',v=>{if(v.key==='Escape')e.classList.add('dismissed')});e.addEventListener('blur',()=>e.classList.remove('dismissed'));e.addEventListener('mouseleave',()=>e.classList.remove('dismissed'))});
document.querySelectorAll('[data-download-answers]').forEach(b=>b.addEventListener('click',()=>{
 const lines=['Clarity Engine | '+document.title,'Saved locally: '+new Date().toISOString(),''];
 document.querySelectorAll('[data-answer]').forEach(e=>{const label=document.querySelector('label[for="'+e.id+'"]');let val=e.type==='checkbox'?(e.checked?'Checked':'Not checked'):e.value;lines.push((label?.textContent.trim()||e.name||e.id)+': '+(val||'Not answered'))});
 const blob=new Blob([lines.join('\n\n')],{type:'text/plain;charset=utf-8'});const u=URL.createObjectURL(blob);const a=document.createElement('a');a.href=u;a.download='Clarity_Engine_Workbook_Answers.txt';a.click();setTimeout(()=>URL.revokeObjectURL(u),1000);document.querySelector('[role=status]').textContent='Download requested. Open the saved text file and check your answers. This page does not save automatically.';
}));
let helpPrintState=[];window.addEventListener('beforeprint',()=>{helpPrintState=[...document.querySelectorAll('details.help')].map(e=>[e,e.open]);helpPrintState.forEach(([e])=>e.open=true)});window.addEventListener('afterprint',()=>helpPrintState.forEach(([e,open])=>e.open=open));

document.documentElement.classList.add('ce-js');

const picker=document.getElementById('font-choice');
const status=document.getElementById('review-status');
function updateNotes(){document.querySelectorAll('h1,h2,h3,.v6-hero-copy>p,.overview-copy').forEach(el=>{let note=el.querySelector(':scope > .type-note');if(!note){note=document.createElement('span');note.className='type-note';note.setAttribute('aria-hidden','true');el.prepend(note)}const c=getComputedStyle(el);const role=/^H/.test(el.tagName)?el.tagName:'Body';note.textContent=role+' · '+parseFloat(c.fontSize).toFixed(1)+' px / '+parseFloat(c.lineHeight).toFixed(1)+' px · '+c.fontWeight})}
picker.addEventListener('change',async()=>{document.body.style.setProperty('--review-heading',"'"+picker.value+"'");await document.fonts.load('500 40px "'+picker.value+'"');updateNotes();status.textContent='Preview: '+picker.value+'. Choice not recorded.'});
document.getElementById('show-type').addEventListener('change',e=>{document.body.classList.toggle('show-type',e.target.checked);updateNotes()});
const menu=document.querySelector('.menu-toggle');menu.addEventListener('click',()=>{const open=menu.getAttribute('aria-expanded')!=='true';menu.setAttribute('aria-expanded',String(open));document.getElementById('main-nav').classList.toggle('open',open)});
document.querySelectorAll('a:not(.skip)').forEach(a=>a.addEventListener('click',e=>{e.preventDefault();status.textContent='Page mockup only. Use the font menu to compare.'}));
window.addEventListener('resize',updateNotes);document.fonts.ready.then(updateNotes);

new ResizeObserver(()=>document.body.style.setProperty('--review-bar-height',document.querySelector('.review-toolbar').offsetHeight+'px')).observe(document.querySelector('.review-toolbar'));

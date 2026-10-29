from pathlib import Path
import re,json,hashlib
root=Path.cwd(); out=root/'01_Brand_System/Review/CE-S086-FONTMOCKUP'; site=root/'01_Brand_System/Website_Mockup_v6'
original=(site/'index.html').read_text()
fonts=[('clash-display','Clash Display'),('cabinet-grotesk','Cabinet Grotesk'),('satoshi','Satoshi')]
font_css='\n'.join("@font-face{font-family:'%s';src:url('review-fonts/%s-500.woff2') format('woff2');font-weight:500;font-style:normal;font-display:block;}"%(family,slug) for slug,family in fonts)
font_css+="\n@font-face{font-family:'CE Instrument';src:url('../CE-S084-TYPE500/review-fonts/InstrumentSans-variable.ttf') format('truetype');font-weight:400 700;font-style:normal;font-display:block;}\n"
(out/'comparison.css').write_text(font_css+'''
body.home-v6{font-family:'CE Instrument',Arial,sans-serif;font-synthesis:none}
.home-v6 h1,.home-v6 h2,.home-v6 h3{font-family:var(--review-heading);font-weight:500;font-synthesis:none}
.home-v6 .brand,.home-v6 .button,.home-v6 #main-nav,.home-v6 .how-label,.home-v6 .process-tag,.home-v6 .number-disc{font-family:'CE Instrument',Arial,sans-serif}
.home-v6 .process-card h3 span,.home-v6 .process-tag{font-family:var(--review-heading);font-weight:500}
.home-v6 .number-disc{font-weight:400}
/* Review chrome is outside the page and has no bearing on the proposed site. */
.review-toolbar{position:relative;z-index:60;display:flex;gap:16px;align-items:center;flex-wrap:wrap;padding:18px 24px;background:#f9f6f0;color:#1c1b1f;font:400 14px/1.4 'CE Instrument',Arial,sans-serif;border-bottom:1px solid #d4d0c8}
.review-toolbar label{display:flex;gap:8px;align-items:center;flex-wrap:wrap}
.review-toolbar select{padding:8px;font:inherit;max-width:100%;background:#fff;color:#1c1b1f;border:1px solid #676367;border-radius:5px}
.review-toolbar small{font-size:13px}.review-toolbar a{text-decoration:underline}.review-toolbar input{accent-color:#1c1b1f;width:18px;height:18px}
.review-toolbar button{font:inherit;padding:8px 12px;background:#1c1b1f;color:#fff;border:0;border-radius:5px}
.review-mode .header{top:calc(var(--review-bar-height,100px) + 8px)}.review-mode:before{display:none}
.type-note{display:none;background:#ffd64e;color:#1c1b1f;padding:4px 7px;border-radius:4px;font:400 12px/1.4 'CE Instrument',Arial,sans-serif;letter-spacing:0;white-space:normal;max-width:100%}
.show-type .type-note{display:block;width:fit-content;margin-bottom:10px}.show-type .process-card h3{flex-wrap:wrap}.show-type .v6-process h2{flex-wrap:wrap;gap:8px}.show-type .v6-process h2 .type-note{flex-basis:100%}
.review-mode .menu-toggle{font:400 14px/1.2 'CE Instrument',Arial,sans-serif!important}
@media(max-width:991px){.review-mode .header{top:calc(var(--review-bar-height,100px) + 8px)}.review-mode .hero-inner{padding-top:150px}.review-toolbar{padding:16px;gap:12px}}
''')
# Resolve all original page resources to the preserved site. Booking and unrelated navigation become local preview actions.
base='../../Website_Mockup_v6/'
page=re.sub(r'(href|src|srcset)="([^"#][^"]*)"',lambda m:m.group(0) if re.match(r'https?:|data:',m[2]) else f'{m[1]}="{base+m[2].removeprefix("./")}"',original)
page=re.sub(r'<script[^>]+src="[^"]+"[^>]*></script>','',page)
page=re.sub(r'<script type="application/ld\+json">.*?</script>','',page)
page=page.replace('</head>','<link rel="stylesheet" href="comparison.css"></head>')
page=page.replace('class="home home-v6"','class="home home-v6 review-mode" style="--review-heading:\'Clash Display\'"')
page=page.replace('<span aria-hidden="true">☰</span>','<span>Menu</span>')
page=page.replace('V6.0 · Local review','Typography comparison · Review')
# Preserve artwork as the existing reference. Only text roles change font.
for slug,family in fonts:
 p=page.replace("--review-heading:'Clash Display'",f"--review-heading:'{family}'")
 p=p.replace('<body class=', '<body class=',1)
 toolbar=f'''<aside class="review-toolbar" aria-label="Clarity Engine typography review"><label>Heading font <select id="font-choice" aria-label="Preview heading font">'''+''.join(f'<option value="{f}" {"selected" if f==family else ""}>{f} Medium 500</option>' for _,f in fonts)+'''</select></label><label><input id="show-type" type="checkbox"> Show type sizes</label><small>Body: Instrument Sans 400. Buttons: Instrument Sans 400.<br>Same v6 page and spacing. Font preview only.</small><span id="review-status" role="status" aria-live="polite"></span></aside>'''
 p=p.replace('<a class="skip"',toolbar+'<a class="skip"',1)
 p=p.replace('</body>','<script src="comparison.js"></script></body>')
 (out/(slug+'.html')).write_text(p)
(out/'START_HERE.html').write_text((out/'clash-display.html').read_text())
(out/'comparison.js').write_text('''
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
''')
print('Saved three complete homepage mockups and comparison controls.')

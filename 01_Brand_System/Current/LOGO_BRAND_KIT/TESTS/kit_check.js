// Brand kit check. CE-S307-LOGOKIT-20261028-9d2c, Stage 4.
// Run in the browser console on any page served from 01_Brand_System/Current on port 18309:
//   const s=document.createElement('script');s.src='/LOGO_BRAND_KIT/TESTS/kit_check.js';document.head.append(s);
//   then: await kitCheck()
// Loads each kit page in a hidden frame at 375 px and 1200 px wide and reports, per page:
// broken images, any text heavier than 500 (a faked bold), sideways scroll, and every logo
// that is not whole-pixel, out of proportion, under 32 px tall or on a ground LOGO_RULES.md section 6 does not allow.
// The favicon and the deliberate "do not" examples on LOGO_CHAPTER.html are expected to show up there.
const KIT_PAGES = ['index.html','01-idea.html','../LOGO_CHAPTER.html','03-colour.html','04-type.html','05-layout.html','06-buttons.html','07-applications.html','08-examples.html','09-icons.html','10-movement.html',
  ...['setup-plan','letter','flyer','slides','signature','newsletter','website','social','business-card','video-background','cheat-sheet','form','colour-in-use'].map(n => `examples/${n}.html`)];
// Inside [data-scaled] (A4 pages, slides and posts drawn at real size and shrunk to fit the screen) the
// 32 px minimum and whole-pixel checks do not apply: those sizes are set in mm or in the export's own pixels.
const GROUNDS = {
  black: ['rgb(255, 255, 255)','rgb(248, 250, 253)','rgb(235, 241, 244)','rgb(215, 244, 243)','rgb(252, 187, 32)'],
  white: ['rgb(5, 28, 31)','rgb(0, 88, 96)']
};
function groundOf(el, win){
  while (el){ const c = win.getComputedStyle(el).backgroundColor; if (c && c !== 'rgba(0, 0, 0, 0)') return c; el = el.parentElement; }
  return 'none';
}
async function checkFrame(url, width){
  const f = document.createElement('iframe');
  f.style.cssText = `position:absolute;left:-9999px;top:0;width:${width}px;height:900px;border:0`;
  document.body.append(f);
  await new Promise(r => { f.onload = r; f.src = url; });
  const w = f.contentWindow, d = f.contentDocument;
  await d.fonts.ready;
  await Promise.all([...d.images].map(i => i.complete ? 0 : new Promise(r => { i.onload = i.onerror = r; })));
  const res = { page: url.split('/').slice(-2).join('/'), width, broken: [], heavy: [], logoFails: [], logos: 0,
    overflow: d.documentElement.scrollWidth - w.innerWidth,
    fonts: [...d.fonts].filter(x => x.status === 'loaded').map(x => `${x.family} ${x.weight} ${x.style}`) };
  for (const img of d.images){
    const shown = img.getBoundingClientRect().width > 0;
    if (shown && img.naturalWidth === 0) res.broken.push(img.getAttribute('src'));
  }
  for (const el of d.querySelectorAll('body *')){
    if (el.children.length || !el.textContent.trim()) continue;
    const wt = parseInt(w.getComputedStyle(el).fontWeight, 10);
    if (wt > 500) res.heavy.push(`${el.tagName} "${el.textContent.trim().slice(0, 30)}" ${wt}`);
  }
  for (const img of d.images){
    const src = img.getAttribute('src') || '';
    if (!/ce-(lockup|mark)/.test(src)) continue;
    if (img.classList.contains('bgmark')){
      // Background mark: LOGO_RULES.md section 11 (proposal). Checked by its own rules, not the logo rules.
      res.bgmarks = (res.bgmarks || 0) + 1;
      const box = img.closest('.has-bgmark'), r = img.getBoundingClientRect();
      const op = parseFloat(w.getComputedStyle(img).opacity), g = box ? groundOf(box, w) : 'none';
      const f = [];
      if (!box) f.push('no .has-bgmark area');
      else {
        const b = box.getBoundingClientRect();
        if (r.height < b.height * 0.6 - 0.5) f.push(`height ${Math.round(r.height)} under 60% of ${Math.round(b.height)}`);
        if (box.querySelectorAll('img.bgmark').length > 1) f.push('two in one area');
        if (w.getComputedStyle(box).overflow !== 'hidden') f.push('area does not crop');
      }
      if (!/ce-mark-(black|white)\.svg|ce-mark-(black|white)-256px@3x\.png/.test(src)) f.push('not the master mark');
      if (/white/.test(src)){ if (g !== GROUNDS.white[0]) f.push('white mark off Tidal ink: ' + g); if (Math.abs(op - .08) > .001) f.push('opacity ' + op); }
      else { if (!GROUNDS.black.slice(0, 4).includes(g)) f.push('black mark off a light ground: ' + g); if (Math.abs(op - .06) > .001) f.push('opacity ' + op); }
      if (f.length) res.logoFails.push(`bgmark ${src.split('/').pop()}: ${f.join(', ')}`);
      continue;
    }
    const r = img.getBoundingClientRect(); if (!r.width) continue;
    res.logos++;
    const colour = /white/.test(src) ? 'white' : 'black';
    const ratio = r.width / r.height, want = /lockup/.test(src) ? 1293 / 314 : 305 / 314;
    const g = groundOf(img.parentElement, w);
    const fails = [];
    const scaled = !!img.closest('[data-scaled]');
    if (!scaled && (!Number.isInteger(r.width) || !Number.isInteger(r.height))) fails.push('part pixel');
    if (Math.abs(ratio - want) > 0.03) fails.push('proportion');
    if (!scaled && r.height < 32) fails.push('under 32 px');
    if (!GROUNDS[colour].includes(g)) fails.push('ground ' + g);
    if (w.getComputedStyle(img).filter !== 'none' || w.getComputedStyle(img).transform !== 'none') fails.push('filter or transform');
    if (fails.length) res.logoFails.push(`${src.split('/').pop()} ${r.width}x${r.height}: ${fails.join(', ')}`);
  }
  f.remove();
  return res;
}
async function kitCheck(){
  const base = '/LOGO_BRAND_KIT/KIT/';
  const out = [];
  for (const p of KIT_PAGES) for (const width of [375, 1200]) out.push(await checkFrame(new URL(p, location.origin + base).pathname, width));
  return out;
}

// Checks the v13+ mockup (v14: all five pages by default; set PAGES=index,about to narrow): full-page screenshots at 1440 and 390, word limits (data-max), sideways overflow,
// loaded fonts, console errors and section positions. Usage: serve the mockup folder, then
// node site-check.js <scratchpad-output-folder> http://localhost:8813
const { chromium } = require('playwright');
const out = process.argv[2], base = process.argv[3];
(async () => {
  const proxy = process.env.HTTPS_PROXY ? { server: process.env.HTTPS_PROXY } : undefined;
  const b = await chromium.launch({ proxy: proxy ? { ...proxy, bypass: 'localhost,127.0.0.1' } : undefined });
  for (const [w, h] of [[1440, 900], [390, 844]]) {
    const ctx = await b.newContext({ viewport: { width: w, height: h }, ignoreHTTPSErrors: true });
    const p = await ctx.newPage();
    const errs = []; p.on('console', m => m.type() === 'error' && errs.push(m.text())); p.on('pageerror', e => errs.push(e.message));
    for (const name of (process.env.PAGES || 'index,business-assessment,pricing,about,contact').split(',')) {
      await p.goto(`${base}/${name}.html`, { waitUntil: 'networkidle' });
      await p.evaluate(() => document.fonts.ready);
      await p.waitForTimeout(400);
      await p.screenshot({ path: `${out}/${name}-${w}.png`, fullPage: true });
      const r = await p.evaluate(() => {
        const fonts = [...document.fonts].filter(f => f.status === 'loaded').map(f => f.family + ' ' + f.weight);
        const over = document.documentElement.scrollWidth - innerWidth;
        const words = [...document.querySelectorAll('[data-max]')].map(e => { const n = e.innerText.replace(/[–]/g, '').trim().split(/\s+/).filter(Boolean).length; return n > +e.dataset.max ? `OVER ${n}/${e.dataset.max}: ${e.innerText.slice(0, 50)}` : null; }).filter(Boolean);
        const secs = [...document.querySelectorAll('header, main > section, footer')].map(s => `${s.className.split(' ').slice(0, 3).join('.')}:y${Math.round(s.getBoundingClientRect().top + scrollY)} h${Math.round(s.offsetHeight)}`);
        const wide = [...document.querySelectorAll('body *')].filter(e => e.getBoundingClientRect().right > innerWidth + 1 && !e.closest('.fan')).slice(0, 5).map(e => e.tagName + '.' + e.className);
        return { h: document.body.scrollHeight, over, words, secs, wide, fonts: [...new Set(fonts)].join(', ') };
      });
      console.log(`== ${name}@${w} h=${r.h} overflowX=${r.over}\n fonts: ${r.fonts}\n words: ${r.words.join(' | ') || 'all within limits'}\n wide: ${r.wide.join(', ')}\n ${r.secs.join('\n ')}`);
    }
    console.log('console errors:', errs.length ? errs : 'none');
    await ctx.close();
  }
  await b.close();
})();

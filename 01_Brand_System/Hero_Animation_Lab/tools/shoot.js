// Screenshots at deviceScaleFactor 2 (start and end frame, 1440 and iPhone 13) and real-speed recordings of hero-l3.html.
// Serve 01_Brand_System on 8821 first: cd 01_Brand_System && python3 -m http.server 8821
// Run: mkdir -p <out>/shots && node tools/shoot.js <out> [1.25]   (recordings land in <out>/vid-<desk|phone>-<pace> as .webm)
const { chromium, devices } = require('playwright');
const S = process.argv[2];
(async () => {
  const b = await chromium.launch();
  for (const dev of ['desk', 'phone']) {
    const ctx = dev === 'desk' ? await b.newContext({ viewport: { width: 1440, height: 900 }, deviceScaleFactor: 2 }) : await b.newContext({ ...devices['iPhone 13'] });
    const pg = await ctx.newPage(); const errs = [];
    pg.on('pageerror', e => errs.push(e.message)); pg.on('console', m => m.type() === 'error' && errs.push(m.text()));
    for (const s of [1, 3]) {
      await pg.goto(`http://localhost:8821/Hero_Animation_Lab/hero-l3.html?s=${s}`, { waitUntil: 'networkidle' });
      await pg.waitForTimeout(400);
      const h = await pg.evaluate(() => document.querySelector('.hero').getBoundingClientRect().bottom + scrollY);
      const ow = await pg.evaluate(() => document.documentElement.scrollWidth - innerWidth);
      await pg.screenshot({ path: `${S}/shots/L3-${dev}-${s}.png`, clip: { x: 0, y: 0, width: dev === 'desk' ? 1440 : 390, height: dev === 'desk' ? Math.max(900, h) : h }, fullPage: true });
      console.log(dev, s, Math.round(h), 'overflow', ow, errs.join('|'));
    }
    await ctx.close();
  }
  // Recordings at real speed. Pace 1 at both sizes, plus desktop at the extra paces given as argv[3] (e.g. 1.25).
  const HIDE = '.lab-bar,.site-header{display:none!important}';
  const runs = [['desk', 1], ['phone', 1], ...(process.argv[3] || '').split(',').filter(Boolean).map((x) => ['desk', Number(x)])];
  for (const [dev, pace] of runs) {
    const opts = dev === 'desk' ? { viewport: { width: 1280, height: 760 } } : { ...devices['iPhone 13'] };
    const size = dev === 'desk' ? { width: 1280, height: 760 } : { width: 390, height: 844 };
    const v = await b.newContext({ ...opts, recordVideo: { dir: `${S}/vid-${dev}-${pace}`, size } }); const vp = await v.newPage();
    await vp.addInitScript(() => { const d = []; let l = 0; const f = (t) => { if (l) d.push(t - l); l = t; requestAnimationFrame(f); }; requestAnimationFrame(f); window.__frames = d; });
    await vp.goto(`http://localhost:8821/Hero_Animation_Lab/hero-l3.html?tag=0&pace=${pace}`, { waitUntil: 'networkidle' });
    await vp.addStyleTag({ content: HIDE });
    await vp.waitForTimeout(1200);
    if (dev === 'phone') await vp.evaluate(() => scrollTo({ top: document.querySelector('.lw').getBoundingClientRect().top + scrollY - 140, behavior: 'smooth' }));
    await vp.waitForTimeout(9000 * pace + 3000);
    const fr = await vp.evaluate(() => { const d = window.__frames.slice(30); d.sort((a, b) => a - b); return { n: d.length, p50: d[d.length >> 1].toFixed(1), p99: d[Math.floor(d.length * 0.99)].toFixed(1), over33: d.filter((x) => x > 33).length }; });
    console.log('frames', dev, pace, JSON.stringify(fr));
    await v.close();
  }
  await b.close();
})();

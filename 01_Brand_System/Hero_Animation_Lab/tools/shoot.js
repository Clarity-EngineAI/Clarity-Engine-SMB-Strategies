// Screenshots (start and end frame, 1440 and iPhone 13) and real-speed recordings of hero-l3.html.
// Serve 01_Brand_System on 8821 first: cd 01_Brand_System && python3 -m http.server 8821
// Run: mkdir -p <out>/shots && node tools/shoot.js <out>   (recordings land in <out>/vid3-desk and <out>/vid3-phone as .webm)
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
  const HIDE = '.lab-bar,.site-header{display:none!important}';
  for (const dev of ['desk', 'phone']) {
    const opts = dev === 'desk' ? { viewport: { width: 1280, height: 760 } } : { ...devices['iPhone 13'] };
    const size = dev === 'desk' ? { width: 1280, height: 760 } : { width: 390, height: 844 };
    const v = await b.newContext({ ...opts, recordVideo: { dir: `${S}/vid3-${dev}`, size } }); const vp = await v.newPage();
    await vp.goto(`http://localhost:8821/Hero_Animation_Lab/hero-l3.html?tag=0`, { waitUntil: 'networkidle' });
    await vp.addStyleTag({ content: HIDE });
    if (dev === 'phone') await vp.evaluate(() => document.querySelector('.hero-vis').scrollIntoView({ block: 'center' }));
    await vp.reload({ waitUntil: 'networkidle' }); await vp.addStyleTag({ content: HIDE });
    if (dev === 'phone') await vp.evaluate(() => document.querySelector('.hero-vis').scrollIntoView({ block: 'center' }));
    await vp.waitForTimeout(7500); await v.close();
  }
  await b.close();
})();

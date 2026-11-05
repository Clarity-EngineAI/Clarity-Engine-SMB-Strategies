// Frames (s=1 start, 2 mark, 3 end; 1440 and iPhone 13), an overlap report, and real-speed recordings of hero-l3.html.
// Serve 01_Brand_System on 8821 first. Run: node tools/shoot2.js <out> [query] [secs]
const { chromium, devices } = require('playwright');
const [S, Q = '', SECS = '12.5'] = process.argv.slice(2);
const fs = require('fs'); fs.mkdirSync(`${S}/shots`, { recursive: true });
const URL = (q) => `http://localhost:8821/Hero_Animation_Lab/hero-l3.html?${q}${Q ? '&' + Q : ''}`;
(async () => {
  const b = await chromium.launch();
  for (const dev of ['desk', 'phone']) {
    const ctx = dev === 'desk' ? await b.newContext({ viewport: { width: 1440, height: 900 }, deviceScaleFactor: 2 }) : await b.newContext({ ...devices['iPhone 13'] });
    const pg = await ctx.newPage(); const errs = [];
    pg.on('pageerror', (e) => errs.push(e.message)); pg.on('console', (m) => m.type() === 'error' && errs.push(m.text()));
    for (const s of [1, 2, 3]) {
      await pg.goto(URL(`s=${s}&tag=0`), { waitUntil: 'networkidle' }); await pg.waitForTimeout(500);
      const info = await pg.evaluate(() => {
        const F = document.querySelector('.lw').getBoundingClientRect(), T = document.querySelector('.hero-text').getBoundingClientRect();
        const ws = [...document.querySelectorAll('#list span')].map((e) => [e.textContent, e.getBoundingClientRect()]);
        const rs = [...document.querySelectorAll('.lw-mark g path')].map((e) => e.getBoundingClientRect());
        const cap = document.querySelector('#cap').getBoundingClientRect();
        const hit = (a, b, m = 3) => !(a.right + m < b.left || a.left - m > b.right || a.bottom + m < b.top || a.top - m > b.bottom);
        const bad = [];
        ws.forEach(([n, r], i) => { if (r.left < F.left - 1 || r.right > F.right + 1) bad.push(n + ' out of column');
          if (hit(r, cap)) bad.push(n + ' on caption');
          rs.forEach((q) => hit(r, q, 2) && bad.push(n + ' under ray'));
          ws.slice(i + 1).forEach(([m, o]) => hit(r, o, 6) && bad.push(n + ' / ' + m)); });
        return { figH: Math.round(F.height), figMid: Math.round(F.top + F.height / 2), textMid: Math.round(T.top + T.height / 2), bad: [...new Set(bad)] };
      });
      const h = await pg.evaluate(() => document.querySelector('.hero').getBoundingClientRect().bottom + scrollY);
      const ow = await pg.evaluate(() => document.documentElement.scrollWidth - innerWidth);
      await pg.screenshot({ path: `${S}/shots/L3-${dev}-${s}.png`, clip: { x: 0, y: 0, width: dev === 'desk' ? 1440 : 390, height: dev === 'desk' ? 900 : h }, fullPage: true });
      console.log(dev, s, 'heroBottom', Math.round(h), 'overflow', ow, JSON.stringify(info), errs.join('|'));
    }
    await ctx.close();
  }
  if (SECS === '0') return b.close();
  const HIDE = '.lab-bar,.site-header{display:none!important}';
  for (const dev of ['desk', 'phone']) {
    const opts = dev === 'desk' ? { viewport: { width: 1280, height: 760 } } : { ...devices['iPhone 13'] };
    const size = dev === 'desk' ? { width: 1280, height: 760 } : { width: 390, height: 844 };
    const v = await b.newContext({ ...opts, recordVideo: { dir: `${S}/vid-${dev}`, size } }); const vp = await v.newPage();
    await vp.addInitScript((css) => addEventListener('DOMContentLoaded', () => { const st = document.createElement('style'); st.textContent = css; document.head.append(st); }), HIDE);
    await vp.goto(URL('tag=0'), { waitUntil: 'networkidle' });
    if (dev === 'phone') { await vp.waitForTimeout(1200); await vp.evaluate(() => window.scrollTo({ top: document.querySelector('.lw').getBoundingClientRect().top + scrollY - 80, behavior: 'smooth' })); }
    await vp.waitForTimeout(Number(SECS) * 1000); await v.close();
  }
  await b.close();
})();

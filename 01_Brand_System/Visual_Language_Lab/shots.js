// Before-and-after section shots of Website_Mockup_v16 (serve it on 8813). Run: node shots.js <out> after ../Visual_Language_Lab/vl-a.css
// node shots.js <out> <tag> [cssfile] [jsfile]  -> section screenshots at 1440 (dsf from env DSF, default 1)
const { chromium } = require('playwright'); const fs = require('fs');
const [out, tag, css, js] = process.argv.slice(2);
const SECS = [['index', '.how'], ['pricing', '.pillar'], ['contact', '.ct-hero'], ['index', '.setup'], ['about', '.ab-how']];
(async () => {
  const b = await chromium.launch(); const ctx = await b.newContext({ viewport: { width: 1440, height: 900 }, deviceScaleFactor: Number(process.env.DSF || 1) });
  const pg = await ctx.newPage(); pg.on('pageerror', e => console.log('ERR', e.message));
  for (const [page, sel] of SECS) {
    await pg.goto(`http://localhost:8813/${page}.html?bar=0&s=3`, { waitUntil: 'networkidle' });
    await pg.addStyleTag({ content: '.site-header{position:static!important}' });
    if (css) await pg.addStyleTag({ content: fs.readFileSync(css, 'utf8') });
    if (js) await pg.evaluate(fs.readFileSync(js, 'utf8'));
    await pg.waitForTimeout(250);
    const el = await pg.$(sel); await el.screenshot({ path: `${out}/${tag}-${page}-${sel.replace(/\W/g, '')}.png` });
  }
  await b.close();
})();

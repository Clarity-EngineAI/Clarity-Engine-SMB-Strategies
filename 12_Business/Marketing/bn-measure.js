// Measures brilliantnoise.com computed styles and takes full-page screenshots at 1440 and 390 px.
// Usage: node bn-measure.js <output-folder>. Output stays out of the repo (screenshots are their content).
const { chromium } = require('playwright');
const fs = require('fs');
const out = process.argv[2];
const pages = [['home', 'https://brilliantnoise.com/'], ['makesense', 'https://brilliantnoise.com/makesenseassess/']];
(async () => {
  const b = await chromium.launch(); const res = {};
  for (const [w, h] of [[1440, 900], [390, 844]]) {
    const p = await b.newPage({ viewport: { width: w, height: h } });
    for (const [name, url] of pages) {
      await p.goto(url, { waitUntil: 'networkidle', timeout: 60000 });
      await p.waitForTimeout(1200);
      await p.evaluate(() => { const btn = [...document.querySelectorAll('button')].find(x => /reject optional/i.test(x.textContent)); if (btn) btn.click(); });
      await p.waitForTimeout(500);
      // scroll through so lazy/animated content settles
      await p.evaluate(async () => { for (let y = 0; y < document.body.scrollHeight; y += 600) { scrollTo(0, y); await new Promise(r => setTimeout(r, 120)); } scrollTo(0, 0); });
      await p.waitForTimeout(600);
      await p.screenshot({ path: `${out}/${name}-${w}.png`, fullPage: true });
      res[`${name}@${w}`] = await p.evaluate(() => {
        const cs = (e) => getComputedStyle(e);
        const pick = (e) => { const s = cs(e); const r = e.getBoundingClientRect(); return {
          tag: e.tagName.toLowerCase(), cls: (e.className && e.className.baseVal === undefined ? e.className : '').toString().slice(0, 60),
          text: (e.innerText || '').trim().replace(/\s+/g, ' ').slice(0, 70),
          font: s.fontFamily.split(',')[0].replace(/"/g, ''), size: s.fontSize, weight: s.fontWeight, lh: s.lineHeight, ls: s.letterSpacing,
          tt: s.textTransform, color: s.color, bg: s.backgroundColor, radius: s.borderRadius, pad: s.padding, border: s.borderTopWidth + ' ' + s.borderTopStyle + ' ' + s.borderTopColor,
          w: Math.round(r.width), h: Math.round(r.height), x: Math.round(r.left), y: Math.round(r.top + scrollY) }; };
        const vis = (e) => { const r = e.getBoundingClientRect(); return r.width > 0 && r.height > 0 && cs(e).visibility !== 'hidden'; };
        const q = (sel, n = 40) => [...document.querySelectorAll(sel)].filter(vis).slice(0, n).map(pick);
        // text styles: every leaf-ish text element, deduped by style signature
        const seen = new Map();
        [...document.querySelectorAll('h1,h2,h3,h4,h5,h6,p,a,button,span,li,dt,dd,label,input,textarea,blockquote,figcaption,small,strong,em,div')].filter(vis).forEach((e) => {
          const own = [...e.childNodes].some(n => n.nodeType === 3 && n.textContent.trim().length > 1); if (!own) return;
          const x = pick(e); const sig = [x.tag, x.font, x.size, x.weight, x.lh, x.ls, x.tt, x.color].join('|');
          if (!seen.has(sig)) seen.set(sig, { ...x, count: 1 }); else seen.get(sig).count++;
        });
        const sections = [...document.querySelectorAll('main > *, body > section, section, footer, header')].filter(vis).map(e => { const x = pick(e); return { tag: x.tag, cls: x.cls, bg: x.bg, pad: x.pad, y: x.y, h: x.h, w: x.w, text: x.text.slice(0, 40) }; });
        const containers = [...new Set([...document.querySelectorAll('div,section')].filter(vis).map(e => cs(e).maxWidth).filter(v => v !== 'none'))];
        const rootVars = {}; for (const sh of document.styleSheets) { try { for (const r of sh.cssRules) { if (r.selectorText === ':root') for (const k of r.style) if (k.startsWith('--')) rootVars[k] = r.style.getPropertyValue(k).trim(); } } catch (e) {} }
        const fonts = [...document.fonts].filter(f => f.status === 'loaded').map(f => `${f.family} ${f.weight} ${f.style}`);
        const rules = [...document.querySelectorAll('hr, [class*=rule], [class*=divider]')].filter(vis).slice(0, 10).map(pick);
        return { title: document.title, height: document.body.scrollHeight, fonts: [...new Set(fonts)], rootVars, containers,
          textStyles: [...seen.values()].sort((a, b) => parseFloat(b.size) - parseFloat(a.size)),
          buttons: q('a[class*=btn], a[class*=button], button, .wp-element-button', 20), sections, images: q('img, svg, video, canvas', 30).map(i => ({ tag: i.tag, w: i.w, h: i.h, y: i.y, radius: i.radius })), rules };
      });
    }
    await p.close();
  }
  fs.writeFileSync(`${out}/measure.json`, JSON.stringify(res, null, 1)); await b.close();
  console.log(Object.keys(res).map(k => k + ' h=' + res[k].height + ' styles=' + res[k].textStyles.length).join('\n'));
})();

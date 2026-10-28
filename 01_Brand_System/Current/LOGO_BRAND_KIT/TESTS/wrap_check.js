// Sentence wrap check. CE-S307-LOGOKIT-20261028-9d2c, Stage 5 Part A1.
// Measures the rendered text, not the HTML, so it catches a fault however the page was written.
// For every text block on every page it fails:
//   mid-start  a sentence that starts after other words on a line and then runs onto the next line
//   split      a number split from its unit, or another pair that belongs together (Step 2, Kia ora)
//   lone       a sentence or heading whose last line holds a single word
// Blocks marked data-wrapcheck="skip" (deliberate bad examples) are not measured.
// Uses KIT_PAGES from kit_check.js. Run from wrap_check.html.
const WRAP_BLOCKS = 'p,li,dd,dt,td,th,h1,h2,h3,h4,figcaption,blockquote,label,.cap,.lede';
const WRAP_UNITS = 'mm|cm|px|pt|em|H|kB|KB|MB|percent|%|months?|weeks?|days?|hours?|minutes?|years?|people|staff|pages?|steps?|slides?|frames?|sessions?|am|pm|January|February|March|April|May|June|July|August|September|October|November|December';
const WRAP_PAIRS = new RegExp(`\\d[\\d.,]*[ \\u00a0]+(?:${WRAP_UNITS})\\b|\\b(?:Step|Part|Stage|Section|Rule|Page|Option|Chapter|Week)[ \\u00a0]+(?:\\d+|[A-Z])\\b|Kia[ \\u00a0]+ora|New[ \\u00a0]+Zealand|Ngā[ \\u00a0]+mihi|\\d[ \\u00a0]+x[ \\u00a0]+\\d`, 'g');

function textMap(el, win){
  const nodes = [], walk = el.ownerDocument.createTreeWalker(el, 4);
  let text = '', n;
  while ((n = walk.nextNode())){
    const p = n.parentElement;
    if (p.closest('svg,script,style,[aria-hidden=true]')) continue;
    if (!p.getClientRects().length) continue;
    nodes.push({ node: n, start: text.length }); text += n.data;
  }
  return { text, nodes };
}
function charTop(map, i, doc){
  // Top of the line box that holds character i, or null if it has no box (collapsed space).
  let k = map.nodes.length - 1;
  while (k > 0 && map.nodes[k].start > i) k--;
  const { node, start } = map.nodes[k];
  const r = doc.createRange(); r.setStart(node, i - start); r.setEnd(node, i - start + 1);
  const rs = r.getClientRects(); if (!rs.length) return null;
  return rs[0].top + rs[0].height / 2;
}
function checkBlock(el, win, doc){
  const fails = [], map = textMap(el, win), t = map.text;
  if (!t.trim()) return { fails, sentences: 0 };
  const lh = parseFloat(win.getComputedStyle(el).fontSize) * 0.6;
  const same = (a, b) => a !== null && b !== null && Math.abs(a - b) < lh;
  const firstNon = (a, b) => { for (let i = a; i < b; i++) if (/\S/.test(t[i]) && t[i] !== ' ') return i; return -1; };
  const lastNon = (a, b) => { for (let i = b - 1; i >= a; i--) if (/\S/.test(t[i]) && t[i] !== ' ') return i; return -1; };
  const seg = new Intl.Segmenter('en', { granularity: 'sentence' });
  let sentences = 0;
  for (const s of seg.segment(t)){
    const a = firstNon(s.index, s.index + s.segment.length), b = lastNon(s.index, s.index + s.segment.length);
    if (a < 0) continue;
    sentences++;
    const top = charTop(map, a, doc), end = charTop(map, b, doc);
    const multi = top !== null && end !== null && !same(top, end);
    const prev = lastNon(0, a);
    const snip = t.slice(a, Math.min(b + 1, a + 50)).replace(/\s+/g, ' ');
    // A list number such as "6." before a heading is not a sentence of its own (wrap_sentences.py agrees).
    const afterNumber = /^\s*(\d+|[A-Za-z])\.\s*$/.test(t.slice(0, a));
    if (prev >= 0 && multi && !afterNumber && same(charTop(map, prev, doc), top)) fails.push(`mid-start "${snip}"`);
    if (multi){
      // Last word: after the last space of any kind. Fails when it sits on a line of its own.
      let sp = -1; for (let i = b; i > a; i--) if (/[\s\u00a0]/.test(t[i])) { sp = i; break; }
      if (sp > a){ const before = lastNon(a, sp), w0 = firstNon(sp, b + 1);
        if (before >= 0 && w0 >= 0 && !same(charTop(map, before, doc), charTop(map, w0, doc))) fails.push(`lone "${t.slice(w0, b + 1)}" in "${snip}"`); }
    }
  }
  for (const m of t.matchAll(WRAP_PAIRS)){
    const a = m.index, b = m.index + m[0].length - 1;
    const ta = charTop(map, a, doc), tb = charTop(map, b, doc);
    if (ta !== null && tb !== null && !same(ta, tb)) fails.push(`split "${m[0]}"`);
  }
  return { fails, sentences };
}
async function wrapFrame(url, width){
  const f = document.createElement('iframe');
  f.style.cssText = `position:absolute;left:-9999px;top:0;width:${width}px;height:900px;border:0`;
  document.body.append(f);
  await new Promise(r => { f.onload = r; f.src = url; });
  const w = f.contentWindow, d = f.contentDocument;
  await d.fonts.ready;
  await new Promise(r => setTimeout(r, 50));
  const res = { page: url.split('/').slice(-2).join('/'), width, blocks: 0, sentences: 0, fails: [] };
  for (const el of d.querySelectorAll(WRAP_BLOCKS)){
    if (el.closest('[data-wrapcheck=skip]') || el.querySelector(WRAP_BLOCKS)) continue;
    if (!el.getClientRects().length || el.closest('svg')) continue;
    res.blocks++;
    const r = checkBlock(el, w, d); res.sentences += r.sentences;
    for (const x of r.fails) res.fails.push(`${el.tagName.toLowerCase()} ${x}`);
  }
  f.remove();
  return res;
}
async function wrapCheck(){
  const base = '/LOGO_BRAND_KIT/KIT/', out = [];
  for (const p of KIT_PAGES) for (const width of [375, 768, 1200]) out.push(await wrapFrame(new URL(p, location.origin + base).pathname, width));
  return out;
}

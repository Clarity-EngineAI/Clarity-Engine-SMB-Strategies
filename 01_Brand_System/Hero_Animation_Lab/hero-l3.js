// Hero L3, "Into place". The 27 rays and nine parts of the business start scattered, then draw together:
// the rays into the exact master mark, the words into a ruled list. Plays once, holds. Transform and opacity only.
(async function () {
  const p = new URLSearchParams(location.search);
  const bar = document.getElementById('lab-bar');
  if (p.get('tag') === '0') bar.hidden = true; else bar.textContent = 'L3 · Into place · finished build';
  const freeze = p.get('s');                       // 1 start frame, 2 the mark alone, 3 end frame
  const at = p.get('t');                           // freeze any moment, in seconds (?t=5.2); ?check=1 logs overlaps
  const K = Number(p.get('k')) || 1;               // pace multiplier, for comparing speeds
  const sweepOn = p.get('sweep') !== '0';
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  await document.fonts.ready;

  // The mark, inlined from the master file.
  const src = await (await fetch('../Website_Mockup_v16/shared/assets/brand/ce-mark-black.svg')).text();
  const host = document.getElementById('mark-host');
  host.innerHTML = src.replace(/<title>.*?<\/title>/, '');
  const svg = host.querySelector('svg');
  svg.classList.add('lw-mark'); svg.removeAttribute('width'); svg.removeAttribute('height'); svg.setAttribute('aria-hidden', 'true');

  // Rays found the same way as the kit (MOTION/make_animated_mark.html): the ring and the side dot never move.
  const paths = [...svg.querySelectorAll('g path')];
  const sb = (q) => q.getBoundingClientRect();
  const pts = paths.map((q) => { const b = sb(q); return { x: b.x + b.width / 2, y: b.y + b.height / 2, a: b.width * b.height }; });
  const ring = pts.indexOf(pts.reduce((m, q) => (q.a > m.a ? q : m)));
  const small = pts.indexOf(pts.reduce((m, q) => (q.a < m.a ? q : m)));
  const still = new Set(pts.map((q, i) => i).filter((i) => i === ring || Math.hypot(pts[i].x - pts[small].x, pts[i].y - pts[small].y) < 3));
  const rb = paths[ring].getBBox(); const c = { x: rb.x + rb.width / 2, y: rb.y + rb.height / 2 };   // local units
  const sc = pts[ring];                                                                               // screen
  // Rays in clockwise order from 12 o'clock.
  const rays = paths.map((q, i) => ({ q, i, ang: (Math.atan2(pts[i].x - sc.x, -(pts[i].y - sc.y)) * 180 / Math.PI + 360) % 360 }))
    .filter((r) => !still.has(r.i)).sort((a, b) => a.ang - b.ang);

  // Scattered rays: the whole set turned back 24 degrees (so they all arc in clockwise together), each loosened outward on
  // one of three alternating radii and tilted a little off true. The six rays after the side dot swing less, so none lands on it.
  // A fixed pattern, not random, so every visitor sees the same frame.
  const PUSH = [4, 28, 52], TILT = [-9, 6, -4, 10, -7, 3, 8, -10, 5], SWING = -24;
  const dotAng = (Math.atan2(pts[small].x - sc.x, -(pts[small].y - sc.y)) * 180 / Math.PI + 360) % 360;
  const afterDot = rays.findIndex((r) => r.ang > dotAng);
  rays.forEach((r, k) => {
    const b = r.q.getBBox(); const bx = b.x + b.width / 2, by = b.y + b.height / 2, d = Math.hypot(bx - c.x, by - c.y) || 1;
    const j = k - afterDot, ramp = j >= 0 && j < 6;   // the six rays after the dot ease into the swing, untilted
    const push = PUSH[k % 3], tilt = ramp ? 0 : TILT[k % 9], swing = ramp ? SWING * j / 6 : SWING;
    r.fn = (t) => { const u = 1 - t; return `translate(${c.x}px,${c.y}px) rotate(${swing * u}deg) translate(${-c.x}px,${-c.y}px) ` +
      `translate(${(bx - c.x) / d * push * u}px,${(by - c.y) / d * push * u}px) translate(${bx}px,${by}px) rotate(${tilt * u}deg) translate(${-bx}px,${-by}px)`; };
  });
  // One group for the rays, so faded rays that cross never darken each other. At full opacity it renders as the master.
  const rg = document.createElementNS('http://www.w3.org/2000/svg', 'g');
  paths[ring].parentNode.append(rg); rays.forEach((r) => rg.append(r.q));
  const RAY_OP = .3;

  // Words: hand-placed round the mark. dx, dy in mark widths from its centre; anchor l, r or c; size tier.
  // Order matches the list: voice, rules, reply, never say, prices | email, calendar, knowledge base, team, AI policy.
  const fig = document.getElementById('lw');
  const caps = [...document.querySelectorAll('#cap > p')];
  const items = [...document.querySelectorAll('#list li')];
  const words = items.map((li) => li.firstElementChild);
  const phone = innerWidth < 768;
  const TIER = { L: phone ? 1.2 : 1.35, M: 1, S: phone ? .84 : .82 };
  // Left-column words start left of the mark and right-column words right of it, each column in list order top to bottom,
  // so on the way down no two words cross. Sizes are Brad's (5 Nov): larger for voice, never say, prices.
  const SLOTS = phone ? [
    [-0.62, -0.58, 'r', 'L'], [-0.56, 0.72, 'r', 'M'], [-0.06, 0.92, 'r', 'M'], [-0.30, 1.26, 'r', 'L'], [-0.12, 1.62, 'r', 'L'],
    [0.72, -0.40, 'l', 'S'], [0.74, 0.26, 'l', 'S'], [0.12, 0.92, 'l', 'S'], [0.22, 1.42, 'l', 'M'], [0.30, 1.90, 'l', 'S']
  ] : [
    [-0.70, -0.30, 'r', 'L'], [-0.80, 0.06, 'r', 'M'], [-0.74, 0.30, 'r', 'M'], [-0.12, 0.84, 'r', 'L'], [-0.40, 1.40, 'r', 'L'],
    [0.72, -0.36, 'l', 'S'], [0.72, 0.12, 'l', 'S'], [0.74, 0.54, 'l', 'S'], [0.16, 1.12, 'l', 'M'], [0.30, 1.44, 'l', 'S']
  ];
  const F = fig.getBoundingClientRect(); const M = host.getBoundingClientRect();
  const mc = { x: M.left + M.width / 2, y: M.top + M.height / 2 };
  words.forEach((w, i) => {
    const home = w.getBoundingClientRect(); const [dx, dy, an, tier] = SLOTS[i]; const s = TIER[tier];
    const ww = home.width * s;
    const x = mc.x + dx * M.width, y = mc.y + dy * M.width;
    let left = an === 'l' ? x : an === 'r' ? x - ww : x - ww / 2;
    left = Math.max(F.left, Math.min(F.right - ww, left));
    w.tx = left + ww / 2 - (home.left + home.width / 2); w.ty = y - (home.top + home.height / 2); w.s = s;
    w.op = tier === 'S' ? .56 : tier === 'M' ? .66 : .85; w.y0 = y;
  });
  // The lowest word leaves first, so none catches up with another.
  [...words].sort((a, b) => b.y0 - a.y0).forEach((w, n) => { w.order = n; });
  // A curve, not a straight line: down first, then across (x keeps 1 - t^2, y keeps (1 - t)^2), so words pass outside the mark.
  const wordAt = (w, t) => { const u = 1 - t;
    return `translate(${w.tx * (1 - t * t)}px,${w.ty * u * u}px) scale(${1 + (w.s - 1) * u})`; };

  // States.
  const startState = () => {
    rays.forEach((r) => { r.q.style.transform = r.fn(0); }); rg.style.opacity = RAY_OP;
    words.forEach((w) => { w.style.transform = wordAt(w, 0); w.style.opacity = w.op; });
    fig.classList.remove('ruled');
  };
  const endState = () => {
    rays.forEach((r) => { r.q.style.transform = ''; }); rg.style.opacity = '';
    words.forEach((w) => { w.style.transform = ''; w.style.opacity = ''; });
    fig.classList.add('ruled');
  };
  // Timeline (ms, before the pace multiplier). Every frame is a function of time, render(ms), so any moment can be frozen.
  const T = { arrive: 800, cap1: 1000, cap1Out: 4000, rays: 4400, rayDur: 1900, rayStep: 42, words: 5000, wordDur: 1700, wordStep: 70, rules: 7000, cap2: 8300, sweep: 9500 };
  const END = (T.sweep + 1300 + 900) * K;
  const bez = (x1, y1, x2, y2) => (x) => {
    if (x <= 0) return 0; if (x >= 1) return 1;
    let s = x; for (let i = 0; i < 8; i++) { const e = 3 * x1 * s * (1 - s) ** 2 + 3 * x2 * s * s * (1 - s) + s ** 3 - x; const d = 3 * x1 * (1 - s) ** 2 + 6 * (x2 - x1) * s * (1 - s) + 3 * (1 - x2) * s * s; if (Math.abs(e) < 1e-5 || !d) break; s -= e / d; }
    return 3 * y1 * s * (1 - s) ** 2 + 3 * y2 * s * s * (1 - s) + s ** 3;
  };
  const EASE = bez(.25, .1, .2, 1), CSS_EASE = bez(.25, .1, .25, 1), OUT = bez(0, 0, .58, 1);   // ease out, no overshoot
  const pr = (ms, a, d) => Math.min(1, Math.max(0, (ms - a * K) / (d * K)));
  const sweepOp = (x) => (x <= 0 || x >= 1 ? 1 : x < .35 ? 1 - .75 * x / .35 : .25 + .75 * (x - .35) / .65);
  let ruled = null;

  function render(ms) {
    fig.style.opacity = OUT(pr(ms, 0, T.arrive));
    rays.forEach((r, n) => {
      const e = EASE(pr(ms, T.rays + n * T.rayStep, T.rayDur));
      r.q.style.transform = e >= 1 ? '' : r.fn(e);
      r.q.style.opacity = sweepOn && ms > T.sweep * K ? sweepOp(pr(ms, T.sweep + n * 1300 / rays.length, 900)) : '';
    });
    rg.style.opacity = RAY_OP + (1 - RAY_OP) * EASE(pr(ms, T.rays, T.rayDur + rays.length * T.rayStep));
    words.forEach((w) => {
      const e = EASE(pr(ms, T.words + w.order * T.wordStep, T.wordDur));
      w.style.transform = e >= 1 ? '' : wordAt(w, e); w.style.opacity = e >= 1 ? '' : w.op + (1 - w.op) * e;
    });
    const on = ms >= T.rules * K; if (on !== ruled) { fig.classList.toggle('ruled', on); ruled = on; }
    caps[0].style.opacity = CSS_EASE(pr(ms, T.cap1, 700)) * (1 - CSS_EASE(pr(ms, T.cap1Out, 400)));
    caps[1].style.opacity = CSS_EASE(pr(ms, T.cap2, 800));
  }
  fig.style.setProperty('--rule-ms', 700 * K + 'ms');

  if (at !== null) {
    fig.style.setProperty('--rule-ms', '0ms');
    render(Number(at) * 1000);
    if (p.get('check') === '1') {   // words on rays or on each other, at rest and every 50 ms of the flight
      const hit = (a, b, m) => !(a.right + m < b.left || a.left - m > b.right || a.bottom + m < b.top || a.top - m > b.bottom);
      const out = new Set();
      for (let ms = 3500; ms <= 7500 * K; ms += 50) {
        render(ms); const bx = words.map((w) => w.getBoundingClientRect());
        bx.forEach((a, i) => bx.forEach((b, k) => { if (k > i && hit(a, b, ms < 4400 ? 4 : 0) && ms < T.words * K + 1600 * K) out.add(`${words[i].textContent} / ${words[k].textContent} at ${ms} ms`); }));
        if (ms === 3500) rays.forEach((r, n) => { const rr = r.q.getBoundingClientRect(); bx.forEach((b, i) => { if (hit(rr, b, 4)) out.add(`ray ${n} on ${words[i].textContent}`); }); });
        if (ms < T.words * K + T.wordDur * K) rays.forEach((r, n) => { if (ms >= T.words * K) { const rr = r.q.getBoundingClientRect(); bx.forEach((b, i) => { if (hit(rr, b, 0)) out.add(`flight: ray ${n} under ${words[i].textContent}`); }); } });
      }
      console.log('CHECK', out.size ? [...out].slice(0, 12).join(' | ') + (out.size > 12 ? ` (+${out.size - 12})` : '') : 'clear');
      render(Number(at) * 1000);
    }
    return;
  }

  const play = () => {
    const t0 = performance.now();
    const tick = (now) => { const ms = now - t0; render(Math.min(ms, END)); if (ms < END) requestAnimationFrame(tick); };
    requestAnimationFrame(tick);
  };

  if (freeze !== null || reduce) {
    const s = reduce ? 3 : Number(freeze);
    fig.style.opacity = 1; fig.style.setProperty('--rule-ms', '0ms');
    if (s === 1) { startState(); caps[0].style.opacity = 1; caps[1].style.opacity = 0; }
    else { endState(); caps[0].style.opacity = 0; caps[1].style.opacity = s === 3 ? 1 : 0; }
    return;
  }
  // Start when the visual is mostly in view, so phone visitors see it from the beginning.
  render(0);
  const io = new IntersectionObserver((es) => { if (es.some((e) => e.intersectionRatio >= .6)) { io.disconnect(); play(); } }, { threshold: [0, .6, 1] });
  io.observe(fig);
})();

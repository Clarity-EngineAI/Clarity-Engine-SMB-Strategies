// Hero L3, "Into place". The 27 rays and nine parts of the business start scattered, then draw together:
// the rays into the exact master mark, the words into a ruled list. Plays once, holds. Transform and opacity only.
(async function () {
  const p = new URLSearchParams(location.search);
  const bar = document.getElementById('lab-bar');
  if (p.get('tag') === '0') bar.hidden = true; else bar.textContent = 'L3 · Into place · finished build';
  const freeze = p.get('s');                       // 1 start frame, 2 the mark alone, 3 end frame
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
  // Order matches the list: voice, rules, reply, never say, prices | email, calendar, knowledge base, team.
  const fig = document.getElementById('lw');
  const caps = [...document.querySelectorAll('#cap > p')];
  const items = [...document.querySelectorAll('#list li')];
  const words = items.map((li) => li.firstElementChild);
  const phone = innerWidth < 768;
  const TIER = { L: phone ? 1.2 : 1.35, M: 1, S: phone ? .84 : .82 };
  const SLOTS = phone ? [
    [-0.06, 0.92, 'r', 'L'], [0.72, -0.40, 'l', 'M'], [0.74, 0.26, 'l', 'M'], [0.10, 1.26, 'l', 'L'], [-0.12, 1.62, 'r', 'L'],
    [-0.70, 0.18, 'r', 'S'], [-0.70, -0.20, 'r', 'S'], [0.12, 0.92, 'l', 'S'], [0.22, 1.90, 'l', 'M']
  ] : [
    [-0.70, -0.30, 'r', 'L'], [0.72, -0.36, 'l', 'M'], [0.72, 0.12, 'l', 'M'], [-0.12, 0.84, 'r', 'L'], [0.16, 1.12, 'l', 'L'],
    [-0.74, 0.30, 'r', 'S'], [-0.80, 0.06, 'r', 'S'], [0.74, 0.54, 'l', 'S'], [-0.40, 1.40, 'r', 'M']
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
    w.op = tier === 'S' ? .56 : tier === 'M' ? .66 : .85;
  });
  const wordAt = (w, t) => { const u = 1 - t;   // a gentle arc: bow sideways a little at mid-flight
    const bow = Math.sin(Math.PI * t) * 0.10; const nx = -w.ty, ny = w.tx;
    return `translate(${w.tx * u + nx * bow}px,${w.ty * u + ny * bow}px) scale(${1 + (w.s - 1) * u})`; };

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
  const show = (el, on, ms, delay = 0) => el.animate([{ opacity: on ? 0 : 1 }, { opacity: on ? 1 : 0 }], { duration: ms, delay, fill: 'forwards', easing: 'ease' });

  // Timeline (ms, before the pace multiplier).
  const EASE = 'cubic-bezier(.25,.1,.2,1)';   // ease out, no overshoot
  const T = { arrive: 800, cap1: 1000, cap1Out: 4000, rays: 4400, rayDur: 1900, rayStep: 42, words: 5000, wordDur: 1700, wordStep: 70, rules: 7000, cap2: 8300, sweep: 9500 };
  const t = (ms) => ms * K;

  const play = () => {
    startState(); fig.style.opacity = 1; fig.style.setProperty('--rule-ms', t(700) + 'ms');
    fig.animate([{ opacity: 0 }, { opacity: 1 }], { duration: t(T.arrive), easing: 'ease-out', fill: 'backwards' });
    caps.forEach((cp) => (cp.style.opacity = 0));
    show(caps[0], true, t(700), t(T.cap1));
    setTimeout(() => show(caps[0], false, t(400)), t(T.cap1Out));
    setTimeout(() => {
      rays.forEach((r, n) => {
        const kf = [0, .25, .5, .75, 1].map((x) => ({ offset: x, transform: r.fn(x) }));
        r.q.style.transform = '';
        r.q.animate(kf, { duration: t(T.rayDur), delay: t(n * T.rayStep), easing: EASE, fill: 'backwards' });
      });
      rg.style.opacity = '';
      rg.animate([{ opacity: RAY_OP }, { opacity: 1 }], { duration: t(T.rayDur + rays.length * T.rayStep), easing: EASE });
    }, t(T.rays));
    setTimeout(() => {
      words.forEach((w, n) => {
        const kf = [0, .25, .5, .75, 1].map((x) => ({ offset: x, transform: wordAt(w, x), opacity: w.op + (1 - w.op) * x }));
        w.style.transform = ''; w.style.opacity = '';
        w.animate(kf, { duration: t(T.wordDur), delay: t(n * T.wordStep), easing: EASE, fill: 'backwards' });
      });
    }, t(T.words));
    setTimeout(() => fig.classList.add('ruled'), t(T.rules));
    setTimeout(() => show(caps[1], true, t(800)), t(T.cap2));
    if (sweepOn) setTimeout(() => rays.forEach((r, n) => r.q.animate([{ opacity: 1 }, { opacity: .25, offset: .35 }, { opacity: 1 }],
      { duration: t(900), delay: t(n * 1300 / rays.length), easing: 'linear' })), t(T.sweep));
  };

  if (freeze !== null || reduce) {
    const s = reduce ? 3 : Number(freeze);
    fig.style.opacity = 1;
    if (s === 1) { startState(); caps[0].style.opacity = 1; caps[1].style.opacity = 0; }
    else { endState(); caps[0].style.opacity = 0; caps[1].style.opacity = s === 3 ? 1 : 0; }
    return;
  }
  // Start when the visual is mostly in view, so phone visitors see it from the beginning.
  startState();
  const io = new IntersectionObserver((es) => { if (es.some((e) => e.intersectionRatio >= .6)) { io.disconnect(); play(); } }, { threshold: [0, .6, 1] });
  io.observe(fig);
})();

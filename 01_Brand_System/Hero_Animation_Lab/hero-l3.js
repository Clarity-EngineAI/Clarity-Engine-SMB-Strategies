// Lab L3, v2: the rays and the parts of the business start scattered, then come together. Black master mark on white, no panel.
// Everything on screen is a pure function of time, render(t), so any moment can be frozen: ?t=5.2 (seconds), ?s=1 start hold, ?s=3 end.
// Other lab switches: ?tag=0 hides the lab bar, ?pace=1.2 stretches the whole sequence, ?check=1 logs overlaps.
(async function () {
  const p = new URLSearchParams(location.search);
  const bar = document.getElementById('lab-bar');
  if (p.get('tag') === '0') bar.hidden = true; else bar.textContent = 'L3 v2 · Into place';
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const PACE = Number(p.get('pace')) || 1;

  // ---- Timeline, in seconds (before pace) ----
  const T = {
    arrive: [0, 0.8],          // scattered state fades in, nothing moves
    cap1: [1.0, 1.6],          // "Everyone's using AI their own way."
    cap1Out: [4.0, 4.45],      // caption out before anything moves
    rays: 4.35,                // first ray leaves; one per step, clockwise from 12
    rayStep: 0.045, rayDur: 1.55,
    words: 4.9,                // words follow a beat behind, lowest first
    wordStep: 0.08, wordDur: 1.5,
    cap2: [8.0, 8.6],          // the mark has held alone for about a second
    listOn: [8.15, 8.9],       // the list comes up to full strength
    end: 9.0,
  };
  const RAY_DIM = 0.2, WORD_DIM = 0.5;

  // ---- Easing: cubic-bezier, no overshoot ----
  const bez = (x1, y1, x2, y2) => (x) => {
    if (x <= 0) return 0; if (x >= 1) return 1;
    let t = x; for (let i = 0; i < 8; i++) { const cx = 3 * x1 * t * (1 - t) ** 2 + 3 * x2 * t * t * (1 - t) + t ** 3 - x; const d = 3 * x1 * (1 - t) ** 2 + 6 * (x2 - x1) * t * (1 - t) + 3 * (1 - x2) * t * t; if (Math.abs(cx) < 1e-5 || !d) break; t -= cx / d; }
    return 3 * y1 * t * (1 - t) ** 2 + 3 * y2 * t * t * (1 - t) + t ** 3;
  };
  const glide = bez(0.4, 0, 0.15, 1);   // soft start, long gentle landing
  const turn = bez(0.5, 0, 0.25, 1);    // the ray's own turn finishes late, as it arrives
  const fade = bez(0.33, 0, 0.67, 1);
  const prog = (t, a, b) => Math.min(1, Math.max(0, (t - a) / (b - a)));
  const frac = (x) => x - Math.floor(x);

  await document.fonts.ready;
  const fig = document.getElementById('lw');
  const host = document.getElementById('mark-host');
  host.innerHTML = (await (await fetch('../Website_Mockup_v16/shared/assets/brand/ce-mark-black.svg')).text()).replace(/<title>.*?<\/title>/, '');
  const svg = host.querySelector('svg');
  svg.classList.add('lw-mark'); svg.removeAttribute('width'); svg.removeAttribute('height'); svg.setAttribute('aria-hidden', 'true'); svg.setAttribute('focusable', 'false');

  // Rays found the same way as the kit (MOTION/make_animated_mark.html): the centre ring and the side dot never move.
  const paths = [...svg.querySelectorAll('g path')];
  const hb = svg.getBoundingClientRect();
  const pts = paths.map((q) => { const b = q.getBoundingClientRect(); return { x: b.x - hb.x + b.width / 2, y: b.y - hb.y + b.height / 2, a: b.width * b.height }; });
  const ring = pts.indexOf(pts.reduce((m, q) => (q.a > m.a ? q : m)));
  const small = pts.indexOf(pts.reduce((m, q) => (q.a < m.a ? q : m)));
  const still = new Set(pts.map((q, i) => i).filter((i) => i === ring || Math.hypot(pts[i].x - pts[small].x, pts[i].y - pts[small].y) < 3));
  const rb = paths[ring].getBBox(); const rc = { x: rb.x + rb.width / 2, y: rb.y + rb.height / 2 };
  const sc = pts[ring];

  // Rays in clockwise order from 12 o'clock as seen on screen. Each gets a fixed, designed offset:
  // swung round the ring (dTh), pushed out (dR, in mark units) and turned on itself (w). Same frame for every visitor.
  const rays = paths.map((q, i) => ({ q, i })).filter((r) => !still.has(r.i)).map((r) => {
    const s = pts[r.i]; const ang = (Math.atan2(s.x - sc.x, -(s.y - sc.y)) * 180 / Math.PI + 360) % 360;
    const b = r.q.getBBox(); const c = { x: b.x + b.width / 2, y: b.y + b.height / 2 };
    const d = Math.hypot(c.x - rc.x, c.y - rc.y) || 1;
    return { q: r.q, ang, c, u: { x: (c.x - rc.x) / d, y: (c.y - rc.y) / d } };
  }).sort((a, b) => a.ang - b.ang);
  rays.forEach((r, j) => {
    // Loosened, not thrown: each ray stays roughly radial, pushed out to an uneven radius, swung a little and turned a little.
    const g = frac(j * 0.618 + 0.13), h = frac(j * 0.382 + 0.41), k = frac(j * 0.7548 + 0.27);
    r.dR = 8 + 34 * h;
    r.dTh = (g < 0.5 ? -1 : 1) * (2 + 8 * k);
    r.w = (k < 0.5 ? -1 : 1) * (8 + 22 * g);
  });

  // ---- Words: scattered positions, hand-placed round and under the mark ----
  // [x, y] from the mark's centre in mark radii, anchor (l, r, c), size in px.
  const items = [...document.querySelectorAll('#list li')];
  const caps = [...fig.querySelectorAll('.lw-cap p')];
  const rule = document.getElementById('rule');
  const LAYOUT = {
    // Left-column items start on the left and right-column items on the right, so no two flight paths cross.
    desk: [ // Your voice, Brand rules, How to reply, What never to say, Prices and quotes, Email, Calendar, Knowledge base, Your team
      [-1.40, -0.66, 'r', 24], [-1.52, 0.30, 'r', 19], [-2.50, 1.72, 'l', 19], [0.02, 2.06, 'c', 24], [-0.62, 2.70, 'c', 24],
      [1.46, -0.92, 'l', 16], [1.54, 0.10, 'l', 16], [0.98, 1.58, 'l', 19], [1.40, 2.52, 'l', 16]
    ],
    phone: [
      [-1.46, -0.74, 'r', 18], [-1.44, 0.46, 'r', 15], [-0.86, 1.98, 'l', 15], [-2.80, 2.78, 'l', 18], [-2.40, 3.56, 'l', 18],
      [1.50, -0.55, 'l', 13], [1.56, 0.50, 'l', 13], [0.62, 2.40, 'l', 15], [0.90, 3.30, 'l', 13]
    ]
  };

  let G = null; // geometry, measured from the clean end layout
  function measure() {
    items.forEach((li) => { li.style.transform = ''; });
    const phone = innerWidth < 768;
    const F = fig.getBoundingClientRect(); const M = svg.getBoundingClientRect();
    const mc = { x: M.left + M.width / 2, y: M.top + M.height / 2 }; const R = M.width / 2;
    const base = parseFloat(getComputedStyle(items[0]).fontSize);
    const words = items.map((li, k) => {
      const home = li.getBoundingClientRect(); const [x, y, an, size] = LAYOUT[phone ? 'phone' : 'desk'][k];
      const s = size / base; const w = home.width * s, h = home.height * s;
      const cx = mc.x + x * R, cy = mc.y + y * R;
      let left = an === 'l' ? cx : an === 'r' ? cx - w : cx - w / 2;
      left = Math.max(F.left, Math.min(F.right - w, left));
      return { li, dx: left - home.left, dy: cy - h / 2 - home.top, s, y: cy };
    });
    // Lowest word leaves first, so none catches up with another on the way down.
    [...words].sort((a, b) => b.y - a.y).forEach((w, n) => { w.order = n; });
    // Hairline between the two columns.
    const ul = document.getElementById('list').getBoundingClientRect();
    const colB = items[5].getBoundingClientRect(); const colA = Math.max(...items.slice(0, 5).map((li) => li.getBoundingClientRect().right));
    rule.style.left = ((colA + colB.left) / 2 - ul.left + (ul.left - rule.parentElement.getBoundingClientRect().left)) + 'px';
    G = { words, F };
  }

  function render(t) {
    t /= PACE;
    // Rays
    rays.forEach((r, j) => {
      const a0 = T.rays + j * T.rayStep;
      const e = glide(prog(t, a0, a0 + T.rayDur)); const et = turn(prog(t, a0, a0 + T.rayDur));
      const k = 1 - e, kt = 1 - et;
      const op = (t < T.arrive[1] ? fade(prog(t, ...T.arrive)) : 1) * (RAY_DIM + (1 - RAY_DIM) * fade(prog(t, a0 + 0.1, a0 + T.rayDur * 0.75)));
      if (k === 0 && kt === 0) r.q.removeAttribute('transform');
      else r.q.setAttribute('transform', `rotate(${(r.dTh * k).toFixed(3)} ${rc.x} ${rc.y}) translate(${(r.u.x * r.dR * k).toFixed(3)} ${(r.u.y * r.dR * k).toFixed(3)}) rotate(${(r.w * kt).toFixed(3)} ${r.c.x} ${r.c.y})`);
      if (op >= 1) r.q.style.removeProperty('opacity'); else r.q.style.opacity = op.toFixed(3);
    });
    // Words
    const on = fade(prog(t, ...T.listOn));
    G.words.forEach((w, k) => {
      const a0 = T.words + w.order * T.wordStep; const e = glide(prog(t, a0, a0 + T.wordDur)); const m = 1 - e;
      // A curve, not a straight line: down first, then across, so side words pass outside the mark (x keeps 1 - e^2, y keeps (1 - e)^2).
      const op = fade(prog(t, ...T.arrive)) * (WORD_DIM + (1 - WORD_DIM) * on);
      w.li.style.transform = m ? `translate(${(w.dx * (1 - e * e)).toFixed(2)}px, ${(w.dy * m * m).toFixed(2)}px) scale(${(1 + (w.s - 1) * m).toFixed(4)})` : '';
      w.li.style.opacity = op >= 1 ? '' : op.toFixed(3);
    });
    rule.style.opacity = on.toFixed(3);
    // Captions: in and out only while nothing else is moving.
    caps[0].style.opacity = (fade(prog(t, ...T.cap1)) * (1 - fade(prog(t, ...T.cap1Out)))).toFixed(3);
    caps[1].style.opacity = fade(prog(t, ...T.cap2)).toFixed(3);
  }

  measure();
  const END = T.end * PACE + 0.01;
  const freeze = p.get('t') !== null ? Number(p.get('t')) : p.get('s') === '1' ? 3.5 : p.get('s') === '3' ? END : null;
  let now = freeze !== null ? freeze : reduce ? END : 0;
  render(now); fig.classList.add('ready');
  addEventListener('resize', () => { measure(); render(now); });

  if (p.get('check') === '1') {
    render(3.5);
    const boxes = items.map((li) => li.getBoundingClientRect());
    const hit = (a, b, m = 4) => !(a.right + m < b.left || a.left - m > b.right || a.bottom + m < b.top || a.top - m > b.bottom);
    const out = [];
    boxes.forEach((a, i) => { boxes.forEach((b, j) => { if (j > i && hit(a, b)) out.push(`word ${i}/${j}`); }); if (a.left < G.F.left - 1 || a.right > G.F.right + 1) out.push(`word ${i} outside`); });
    rays.forEach((r, j) => { const rr = r.q.getBoundingClientRect(); boxes.forEach((b, i) => { if (hit(rr, b, 6)) out.push(`ray ${j} on word ${i}`); }); if (hit(rr, caps[0].getBoundingClientRect(), 4)) out.push(`ray ${j} on caption`); });
    console.log('CHECK', out.length ? out.join(', ') : 'clear');
    render(now);
  }
  if (freeze !== null || reduce) return;

  // Start when the figure is at least half on screen (phones see the headline first).
  const play = () => {
    const t0 = performance.now();
    const tick = (ts) => { now = (ts - t0) / 1000; render(Math.min(now, END)); if (now < END) requestAnimationFrame(tick); };
    requestAnimationFrame(tick);
  };
  const io = new IntersectionObserver((es) => { if (es.some((e) => e.intersectionRatio >= 0.5)) { io.disconnect(); play(); } }, { threshold: [0.5] });
  io.observe(fig);
})();

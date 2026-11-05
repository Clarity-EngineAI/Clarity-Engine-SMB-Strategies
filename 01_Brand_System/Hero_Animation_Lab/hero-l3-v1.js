// Lab L3: rays and the parts of the business start scattered, then fall into place together. Black master mark, no panel.
(async function () {
  const p = new URLSearchParams(location.search);
  const bar = document.getElementById('lab-bar');
  if (p.get('tag') === '0') bar.hidden = true; else bar.textContent = 'Concept L3 · Into place, on white';
  const freeze = p.get('s');
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  await document.fonts.ready;

  const src = await (await fetch('../Website_Mockup_v16/shared/assets/brand/ce-mark-black.svg')).text();
  const host = document.getElementById('mark-host');
  host.innerHTML = src.replace(/<title>.*?<\/title>/, '');
  const svg = host.querySelector('svg');
  svg.classList.add('lw-mark'); svg.removeAttribute('width'); svg.removeAttribute('height'); svg.setAttribute('aria-hidden', 'true');

  // Rays found the same way as the kit (MOTION/make_animated_mark.html).
  const paths = [...svg.querySelectorAll('g path')];
  const hb = svg.getBoundingClientRect();
  const pts = paths.map((q) => { const b = q.getBoundingClientRect(); return { x: b.x - hb.x + b.width / 2, y: b.y - hb.y + b.height / 2, a: b.width * b.height }; });
  const ring = pts.indexOf(pts.reduce((m, q) => (q.a > m.a ? q : m)));
  const small = pts.indexOf(pts.reduce((m, q) => (q.a < m.a ? q : m)));
  const still = new Set(pts.map((q, i) => i).filter((i) => i === ring || Math.hypot(pts[i].x - pts[small].x, pts[i].y - pts[small].y) < 3));
  const rays = paths.filter((q, i) => !still.has(i));
  const rb = paths[ring].getBBox(); const rc = { x: rb.x + rb.width / 2, y: rb.y + rb.height / 2 };

  const fig = document.getElementById('lw');
  const caps = [...document.querySelectorAll('#cap > p')];
  const items = [...document.querySelectorAll('#list li')];
  const F = fig.getBoundingClientRect();
  const M = svg.getBoundingClientRect(); const mc = { x: M.left + M.width / 2, y: M.top + M.height / 2 };
  const capR = document.getElementById('cap').getBoundingClientRect();
  let seed = 11; const rnd = () => ((seed = (seed * 16807) % 2147483647) / 2147483647);
  const ok = (r, placed) => r.left > F.left + 4 && r.right < F.right - 4 && r.top > F.top - 40 && r.bottom < capR.top - 12 &&
    placed.every((o) => r.right + 10 < o.left || r.left - 10 > o.right || r.bottom + 6 < o.top || r.top - 6 > o.bottom);

  // Words: hand-placed round the mark (dx, dy in mark widths from its centre; anchor l, r or c), slightly tilted.
  const phone = innerWidth < 768;
  const SLOTS = phone ? [
    [-0.06, -0.66, 'r', -4], [0.30, -0.98, 'l', 3], [0.34, 0.66, 'l', -3], [-0.10, 0.92, 'r', 4], [-0.34, 0.66, 'r', -5],
    [-0.40, -0.98, 'r', 5], [0, -1.28, 'c', -3], [0.06, 0.96, 'l', 4], [0.06, -0.66, 'l', 3]
  ] : [
    [0.70, 0.18, 'l', 5], [0.66, 0.52, 'l', -4], [0.20, 0.72, 'l', 3], [-0.16, 0.70, 'r', -5], [-0.66, 0.42, 'r', 4],
    [-0.74, 0.02, 'r', -3], [-0.50, -0.62, 'r', 5], [0.08, -0.80, 'l', -4], [0.64, -0.42, 'l', 3]
  ];
  const placed = [];
  items.forEach((li, k) => {
    const home = li.getBoundingClientRect(); const w = home.width, h = home.height;
    const [dx, dy, an, tilt] = SLOTS[k];
    let x = mc.x + dx * M.width; const y = mc.y + dy * M.width;
    let left = an === 'l' ? x : an === 'r' ? x - w : x - w / 2;
    left = Math.max(F.left + 2, Math.min(F.right - w - 2, left));
    li.style.transform = `translate(${left - home.left}px, ${y - h / 2 - home.top}px) rotate(${tilt}deg)`;
    placed.push(li.getBoundingClientRect());
    li.style.color = 'var(--muted)';
    li.style.transition = `transform 1.6s cubic-bezier(.2,.7,.2,1) ${k * 0.05}s, color 1.2s`;
  });
  // Rays: scattered close round the ring, measured so none sit on the caption.
  rays.forEach((q, k) => {
    const b = q.getBBox(); const dx = b.x + b.width / 2 - rc.x, dy = b.y + b.height / 2 - rc.y; const d = Math.hypot(dx, dy) || 1;
    for (let t = 0; t < 300; t++) {
      const push = 14 + rnd() * 46, side = (rnd() - .5) * 70;
      q.style.transform = `translate(${(dx / d) * push - (dy / d) * side}px, ${(dy / d) * push + (dx / d) * side}px) rotate(${(rnd() - .5) * 200}deg)`;
      const r = q.getBoundingClientRect();
      const clear = placed.every((o) => r.right < o.left - 4 || r.left > o.right + 4 || r.bottom < o.top - 4 || r.top > o.bottom + 4);
      if (r.bottom < capR.top - 12 && r.left > F.left && r.right < F.right && clear) break;
    }
    q.style.opacity = .28;
    q.style.transition = `transform 1.6s cubic-bezier(.2,.7,.2,1) ${(k % 9) * 0.05}s, opacity 1.6s`;
  });

  const steps = [
    [0, () => caps[0].classList.add('on')],
    [2600, () => {
      caps[0].classList.remove('on');
      rays.forEach((q) => { q.style.transform = 'none'; q.style.opacity = 1; });
      items.forEach((li) => { li.style.transform = 'none'; li.style.color = ''; });
    }],
    [4500, () => { caps[1].classList.add('on'); fig.classList.remove('lw-rule-off'); }],
  ];
  if (freeze !== null || reduce) {
    fig.querySelectorAll('*').forEach((e) => { e.style.transition = 'none'; });
    steps.slice(0, freeze !== null ? Number(freeze) : steps.length).forEach(([, f]) => f());
  } else steps.forEach(([t, f]) => setTimeout(f, t));
})();

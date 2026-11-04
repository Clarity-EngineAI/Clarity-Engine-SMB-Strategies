// Clarity Engine website proof v1. The page works in full without this file:
// rays stay still, every task example shows, the menu links show on wide screens.
(function(){
  const root = document.documentElement;
  // ?still turns motion off for screenshots, the same as a reduced-motion setting.
  const calm = matchMedia('(prefers-reduced-motion: reduce)').matches || /still/.test(location.search);
  if (calm) root.classList.add('calm');

  // Menu on phones.
  const toggle = document.querySelector('.menu-toggle'), nav = document.getElementById('main-nav');
  toggle.addEventListener('click', () => {
    const open = toggle.getAttribute('aria-expanded') !== 'true';
    toggle.setAttribute('aria-expanded', open);
    toggle.textContent = open ? 'Close' : 'Menu';
    nav.classList.toggle('open', open);
  });

  // The engine: find the 27 rays and number them clockwise from 12 o'clock, as the kit's
  // Sweep does. The centre ring (largest shape) and the side dot (smallest) never change.
  document.querySelectorAll('.engine svg').forEach(svg => {
    const info = [...svg.querySelectorAll('path')].map(p => {
      const b = p.getBoundingClientRect();
      return { p, x: b.x + b.width / 2, y: b.y + b.height / 2, a: b.width * b.height };
    });
    const ring = info.reduce((m, i) => (i.a > m.a ? i : m)), dot = info.reduce((m, i) => (i.a < m.a ? i : m));
    ring.p.classList.add('ring');
    info.filter(i => Math.hypot(i.x - dot.x, i.y - dot.y) < 3).forEach(i => i.p.classList.add('dot'));
    const rays = info.filter(i => i !== ring && !i.p.classList.contains('dot'))
      .map(i => ({ p: i.p, t: (Math.atan2(i.x - ring.x, -(i.y - ring.y)) + 2 * Math.PI) % (2 * Math.PI) }))
      .sort((m, n) => m.t - n.t);
    rays.forEach((r, i) => { r.p.classList.add('ray'); r.p.style.setProperty('--i', i); r.p.style.setProperty('--n', rays.length); });
  });

  // Task examples become tabs.
  const list = document.querySelector('.task-tabs');
  if (list) {
    const tabs = [...list.querySelectorAll('[role="tab"]')];
    const show = tab => {
      tabs.forEach(t => {
        const on = t === tab;
        t.setAttribute('aria-selected', on);
        t.tabIndex = on ? 0 : -1;
        document.getElementById(t.getAttribute('aria-controls')).hidden = !on;
      });
    };
    list.hidden = false;
    show(tabs[0]);
    tabs.forEach((t, i) => {
      t.addEventListener('click', () => show(t));
      t.addEventListener('keydown', e => {
        const k = { ArrowDown: 1, ArrowRight: 1, ArrowUp: -1, ArrowLeft: -1 }[e.key];
        if (!k) return;
        e.preventDefault();
        const next = tabs[(i + k + tabs.length) % tabs.length];
        next.focus(); show(next);
      });
    });
  }

  // Fade and rise, once, for blocks below the first screen.
  if (!calm) {
    let waiting = [...document.querySelectorAll('.reveal')];
    const check = () => {
      waiting = waiting.filter(el => {
        if (el.getBoundingClientRect().top < innerHeight * 0.85) { el.classList.add('is-in'); return false; }
        return true;
      });
    };
    addEventListener('scroll', check, { passive: true });
    addEventListener('resize', check);
    check();
  }
})();

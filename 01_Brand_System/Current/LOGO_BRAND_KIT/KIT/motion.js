// Clarity Engine brand kit movement (proposal, Part B3, ../MOVEMENT_RULES.md).
// 1. Fade and rise: blocks marked .reveal move once, the first time they come into view.
// 2. Ray-sweep loading state: [data-rayload] gets the master mark inline; CSS changes only each ray's opacity.
// Nothing here runs when the person has asked for less motion. Without JavaScript, everything shows as normal.
(function(){
  const calm = matchMedia('(prefers-reduced-motion: reduce)').matches;

  if (!calm){
    document.documentElement.classList.add('mv-ready');
    const items = [...document.querySelectorAll('.reveal')];
    let pending = [];
    // Shows every waiting block whose top is above the lower tenth of the screen. Blocks a jump (a link,
    // the End key) carries past are above the screen, so they show too: nothing can be left hidden.
    const check = () => {
      pending = pending.filter(el => {
        if (el.getBoundingClientRect().top < innerHeight * 0.9){ el.classList.add('is-in'); return false; }
        return true;
      });
    };
    // Only a handful of blocks wait at once and each is checked until it shows, so this stays cheap.
    addEventListener('scroll', check, { passive: true });
    addEventListener('resize', check);
    // Blocks already on screen when the page opens show at once, without moving.
    items.forEach(el => { if (el.getBoundingClientRect().top < innerHeight) el.classList.add('is-in','is-now'); else pending.push(el); });
    window.ceReplay = root => {
      const els = [...(root || document).querySelectorAll('.reveal')];
      els.forEach(el => el.classList.remove('is-in','is-now'));
      void document.body.offsetWidth;
      pending.push(...els);
      setTimeout(check, 50);
    };
  }

  document.querySelectorAll('[data-rayload]').forEach(async box => {
    const src = box.getAttribute('data-rayload');
    try {
      const text = await (await fetch(src)).text();
      const svg = document.importNode(new DOMParser().parseFromString(text, 'image/svg+xml').documentElement, true);
      svg.querySelector('title')?.remove();
      svg.setAttribute('aria-hidden', 'true');
      box.prepend(svg);
      const paths = [...svg.querySelectorAll('path')], at = p => { const b = p.getBoundingClientRect(); return [b.x + b.width / 2, b.y + b.height / 2, b.width * b.height]; };
      const info = paths.map(p => ({ p, c: at(p) }));
      // The centre ring (largest shape) and the side dot (drawn three times in the master) never change.
      const ring = info.reduce((a, b) => (b.c[2] > a.c[2] ? b : a)), dot = info.reduce((a, b) => (b.c[2] < a.c[2] ? b : a));
      const rays = info.filter(i => i !== ring && Math.hypot(i.c[0] - dot.c[0], i.c[1] - dot.c[1]) >= 3)
        .map(i => ({ p: i.p, a: (Math.atan2(i.c[0] - ring.c[0], -(i.c[1] - ring.c[1])) + 2 * Math.PI) % (2 * Math.PI) }))
        .sort((x, y) => x.a - y.a);
      rays.forEach((r, i) => { r.p.classList.add('ray'); r.p.style.setProperty('--i', i); r.p.style.setProperty('--n', rays.length); });
    } catch (e) {
      const img = document.createElement('img'); img.src = src; img.alt = ''; img.width = 40; box.prepend(img);
    }
  });
})();

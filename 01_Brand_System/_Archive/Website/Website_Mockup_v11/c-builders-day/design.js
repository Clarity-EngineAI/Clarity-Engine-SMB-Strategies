// Design C: "A builder's day". Hero map, header version 2, walkthrough steps, document tabs.
(function () {
  const reduce = window.matchMedia('(prefers-reduced-motion: reduce)');

  /* ---------- Header version 2 (#header-2) ---------- */
  const swaps = document.querySelectorAll('[data-v1][data-v2]');
  const h1 = document.getElementById('hero-h');
  const qh = document.getElementById('q-h');
  function applyHeader() {
    const v2 = location.hash === '#header-2';
    swaps.forEach((el) => { el.textContent = v2 ? el.dataset.v2 : el.dataset.v1; });
    h1.classList.toggle('is-long', v2);
    qh.classList.toggle('is-short', v2);
    if (day && day.dataset.state === 'mapped') requestAnimationFrame(place);
  }

  /* ---------- Hero: their day / mapped with us ---------- */
  const day = document.querySelector('.day');
  const field = day.querySelector('.day-field');
  const frags = Array.from(day.querySelectorAll('.frag'));
  const thumbs = Array.from(day.querySelectorAll('.mapped .thumb'));
  const btns = Array.from(day.querySelectorAll('.switch-btn'));

  // Move each paper into its slot: one transform, bottom-aligned and centred.
  function place() {
    const fr = field.getBoundingClientRect();
    frags.forEach((f) => {
      const slot = thumbs[Number(f.dataset.step)];
      if (!slot) return;
      const sr = slot.getBoundingClientRect();
      const w = f.offsetWidth, h = f.offsetHeight;
      const s = Math.min(sr.width / w, sr.height / h);
      const x = sr.left - fr.left + (sr.width - w * s) / 2 - f.offsetLeft;
      const y = sr.top - fr.top + (sr.height - h * s) - f.offsetTop;
      f.style.transform = `translate(${x.toFixed(1)}px, ${y.toFixed(1)}px) rotate(0deg) scale(${s.toFixed(4)})`;
    });
  }
  function unplace() { frags.forEach((f) => { f.style.transform = ''; }); }

  function setState(to, focus) {
    day.dataset.state = to;
    btns.forEach((b) => b.setAttribute('aria-pressed', String(b.dataset.to === to)));
    if (to === 'mapped') place(); else unplace();
    if (focus) btns.find((b) => b.dataset.to === to).focus();
  }
  btns.forEach((b, i) => {
    b.addEventListener('click', () => setState(b.dataset.to));
    b.addEventListener('keydown', (e) => {
      if (e.key === 'ArrowRight' || e.key === 'ArrowLeft') {
        e.preventDefault();
        const n = btns[(i + (e.key === 'ArrowRight' ? 1 : btns.length - 1)) % btns.length];
        setState(n.dataset.to, true);
      }
    });
  });

  // Keep the row exact when the layout changes, without animating the correction.
  let raf = 0;
  function relayout() {
    if (day.dataset.state !== 'mapped') return;
    cancelAnimationFrame(raf);
    raf = requestAnimationFrame(() => {
      frags.forEach((f) => { f.style.transition = 'none'; });
      place();
      requestAnimationFrame(() => frags.forEach((f) => { f.style.transition = ''; }));
    });
  }
  if ('ResizeObserver' in window) new ResizeObserver(relayout).observe(field);
  else window.addEventListener('resize', relayout);
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(relayout);

  /* ---------- Walkthrough: steps open on click, Enter and Space ---------- */
  const stepBtns = Array.from(document.querySelectorAll('.step-btn'));
  function openStep(btn, open) {
    const d = document.getElementById(btn.getAttribute('aria-controls'));
    btn.setAttribute('aria-expanded', String(open));
    d.hidden = !open;
  }
  stepBtns.forEach((b, i) => {
    openStep(b, i === 0);
    b.addEventListener('click', () => {
      const open = b.getAttribute('aria-expanded') !== 'true';
      stepBtns.forEach((o) => { if (o !== b) openStep(o, false); });
      openStep(b, open);
    });
    b.addEventListener('keydown', (e) => {
      if (e.key !== 'ArrowDown' && e.key !== 'ArrowUp') return;
      e.preventDefault();
      const n = stepBtns[(i + (e.key === 'ArrowDown' ? 1 : stepBtns.length - 1)) % stepBtns.length];
      n.focus();
    });
  });

  // The hero's mapped row opens the matching step.
  document.querySelectorAll('.cap-name').forEach((a) => {
    a.addEventListener('click', (e) => {
      const li = document.querySelector(a.getAttribute('href'));
      if (!li) return;
      e.preventDefault();
      const b = li.querySelector('.step-btn');
      stepBtns.forEach((o) => openStep(o, o === b));
      li.scrollIntoView({ behavior: reduce.matches ? 'auto' : 'smooth', block: 'start' });
      b.focus({ preventScroll: true });
      history.replaceState(null, '', location.hash === '#header-2' ? '#header-2' : a.getAttribute('href'));
    });
  });

  /* ---------- What you get: vertical tabs ---------- */
  const tabs = Array.from(document.querySelectorAll('.doc-list [role="tab"]'));
  const stacked = window.matchMedia('(max-width: 1023px)');
  function select(tab, focus) {
    tabs.forEach((t) => {
      const on = t === tab;
      t.setAttribute('aria-selected', String(on));
      t.tabIndex = on ? 0 : -1;
      const p = document.getElementById(t.getAttribute('aria-controls'));
      p.hidden = !on;
      p.classList.toggle('is-in', on);
    });
    if (focus) tab.focus();
  }
  tabs.forEach((t, i) => {
    t.addEventListener('click', () => {
      select(t);
      // Stacked layout: the page sits under the list, so bring it into view.
      if (stacked.matches) document.getElementById(t.getAttribute('aria-controls')).scrollIntoView({ behavior: reduce.matches ? 'auto' : 'smooth', block: 'nearest' });
    });
    t.addEventListener('keydown', (e) => {
      let n = null;
      if (e.key === 'ArrowDown' || e.key === 'ArrowRight') n = tabs[(i + 1) % tabs.length];
      if (e.key === 'ArrowUp' || e.key === 'ArrowLeft') n = tabs[(i - 1 + tabs.length) % tabs.length];
      if (e.key === 'Home') n = tabs[0];
      if (e.key === 'End') n = tabs[tabs.length - 1];
      if (n) { e.preventDefault(); select(n, true); }
    });
  });
  if (tabs.length) {
    select(tabs[0]);
    document.getElementById(tabs[0].getAttribute('aria-controls')).classList.remove('is-in');
  }

  applyHeader();
  window.addEventListener('hashchange', applyHeader);
})();

// Design A: "Marked up". Header version swap, the two-sheet desk with margin notes,
// the walkthrough disclosures and the document list.
(function () {
  const root = document.documentElement;

  /* ---------- Header version 2 (#header-2) ---------- */
  function applyVersion() {
    const v2 = location.hash === '#header-2';
    root.classList.toggle('v2', v2);
    document.querySelectorAll('[data-v1][data-v2]').forEach((el) => {
      el.textContent = el.getAttribute(v2 ? 'data-v2' : 'data-v1');
    });
    if (typeof layoutNotes === 'function') requestAnimationFrame(layoutNotes);
  }
  window.addEventListener('hashchange', applyVersion);

  /* ---------- Tool picker ---------- */
  document.querySelectorAll('.tool').forEach((b) => {
    b.addEventListener('click', () => b.setAttribute('aria-pressed', String(b.getAttribute('aria-pressed') !== 'true')));
  });

  /* ---------- Vertical tab groups (desk and documents) ---------- */
  function tabGroup(list, onSelect) {
    const tabs = Array.from(list.querySelectorAll('[role="tab"]'));
    function select(tab, focus) {
      tabs.forEach((t) => {
        const on = t === tab;
        t.setAttribute('aria-selected', String(on));
        t.tabIndex = on ? 0 : -1;
      });
      if (focus) tab.focus();
      onSelect(tab);
    }
    tabs.forEach((t, i) => {
      t.addEventListener('click', () => select(t, false));
      t.addEventListener('keydown', (e) => {
        let n = null;
        if (e.key === 'ArrowDown' || e.key === 'ArrowRight') n = (i + 1) % tabs.length;
        if (e.key === 'ArrowUp' || e.key === 'ArrowLeft') n = (i - 1 + tabs.length) % tabs.length;
        if (e.key === 'Home') n = 0;
        if (e.key === 'End') n = tabs.length - 1;
        if (n !== null) { e.preventDefault(); select(tabs[n], true); }
      });
    });
  }

  /* ---------- The desk ---------- */
  const desk = document.getElementById('desk');
  const sheets = desk ? Array.from(desk.querySelectorAll('.sheet')) : [];
  const SVG = 'http://www.w3.org/2000/svg';

  function setFront(id) {
    sheets.forEach((s) => {
      const front = s.id === id;
      s.classList.toggle('is-front', front);
      s.toggleAttribute('inert', !front);
      s.setAttribute('aria-hidden', String(!front));
    });
  }

  if (desk) {
    desk.classList.add('has-js-tabs');
    setFront('sheet-untuned');
    tabGroup(desk.querySelector('.desk-tabs'), (tab) => setFront(tab.getAttribute('aria-controls')));
  }

  // Margin notes: placed beside the line they mark, joined by a thin leader.
  function layoutNotes() {
    if (!desk) return;
    const stage = desk.querySelector('.stage');
    const roomy = desk.clientWidth >= 660;
    desk.classList.toggle('is-margin', roomy);
    desk.querySelector('.desk-tabs').setAttribute('aria-orientation', desk.clientWidth >= 880 ? 'vertical' : 'horizontal');
    sheets.forEach((s) => {
      const svg = s.querySelector('.leaders');
      while (svg.firstChild) svg.removeChild(svg.firstChild);
      s.querySelectorAll('.note').forEach((n) => { n.style.top = ''; });
    });
    if (!roomy) return;

    desk.classList.add('measuring');
    sheets.forEach((s) => {
      const box = s.getBoundingClientRect();
      const svg = s.querySelector('.leaders');
      const textRight = s.querySelector('.mail').getBoundingClientRect().right - box.left;
      const noteX = box.width + 24; // matches left: calc(100% + 24px)
      const items = Array.from(s.querySelectorAll('.note')).map((note) => {
        let anchors, y, bracket = null;
        if (note.dataset.bracket) {
          // A closing remark about the whole reply: sits last in the margin, no leader.
          y = Infinity; anchors = []; bracket = true;
        } else {
          anchors = note.dataset.for.split(' ').map((id) => {
            const rects = document.getElementById(id).getClientRects();
            const r = rects[rects.length - 1];
            return { x: r.right - box.left, y: r.bottom - box.top + 1 };
          });
          y = anchors[anchors.length - 1].y;
        }
        return { note, anchors, y, bracket };
      }).sort((p, q) => p.y - q.y);

      let floor = -Infinity;
      items.forEach((it) => {
        const h = it.note.offsetHeight;
        let top = it.bracket ? floor + 24 : Math.max(it.y - h + 2, floor + 10);
        it.note.style.top = top + 'px';
        floor = top + h;
        const ny = top + Math.min(h, 26) / 2 + 1;
        const gx = textRight + 8; // gutter between text and paper edge
        it.anchors.forEach((a) => {
          const run = document.createElementNS(SVG, 'path');
          run.setAttribute('class', 'run');
          run.setAttribute('d', `M${a.x + 4} ${a.y} H${gx}`);
          svg.appendChild(run);
          const p = document.createElementNS(SVG, 'path');
          p.setAttribute('d', `M${gx} ${a.y} L${noteX - 6} ${ny} H${noteX}`);
          svg.appendChild(p);
          const c = document.createElementNS(SVG, 'circle');
          c.setAttribute('cx', a.x); c.setAttribute('cy', a.y); c.setAttribute('r', 2);
          svg.appendChild(c);
        });
      });
    });
    void stage.offsetWidth;
    desk.classList.remove('measuring');
  }

  if (desk) {
    let raf = 0;
    const queue = () => { cancelAnimationFrame(raf); raf = requestAnimationFrame(layoutNotes); };
    if ('ResizeObserver' in window) new ResizeObserver(queue).observe(desk);
    window.addEventListener('resize', queue);
    if (document.fonts && document.fonts.ready) document.fonts.ready.then(queue);
    window.addEventListener('load', queue);
  }

  /* ---------- Walkthrough steps ---------- */
  // Every step is open in the markup (readable without JS); JS closes all but the first.
  document.querySelectorAll('.step-btn').forEach((btn, i) => {
    const panel = document.getElementById(btn.getAttribute('aria-controls'));
    if (i > 0) { btn.setAttribute('aria-expanded', 'false'); panel.hidden = true; }
    btn.addEventListener('click', () => {
      const open = btn.getAttribute('aria-expanded') !== 'true';
      btn.setAttribute('aria-expanded', String(open));
      panel.hidden = !open;
    });
  });

  /* ---------- What you get ---------- */
  const docList = document.querySelector('.doc-list');
  if (docList) {
    const stage = document.querySelector('.doc-stage');
    const panels = Array.from(stage.querySelectorAll('[role="tabpanel"]'));
    const reduce = window.matchMedia('(prefers-reduced-motion: reduce)');
    const showDoc = (id) => panels.forEach((p) => { p.hidden = p.id !== id; });
    showDoc(docList.querySelector('[aria-selected="true"]').getAttribute('aria-controls'));
    tabGroup(docList, (tab) => showDoc(tab.getAttribute('aria-controls')));
    // Stacked layout: the page sits under the list, so bring it into view after a tap.
    docList.addEventListener('click', () => {
      const r = stage.getBoundingClientRect();
      if (r.top > window.innerHeight - 120) stage.scrollIntoView({ block: 'start', behavior: reduce.matches ? 'auto' : 'smooth' });
    });
  }

  applyVersion();
  layoutNotes();
})();

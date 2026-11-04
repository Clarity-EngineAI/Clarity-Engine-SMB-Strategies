// Clarity Engine v13 behaviour, shared by both pages. Each block checks for its own elements first.
(function () {
  // Mobile menu
  const toggle = document.querySelector('.menu-toggle');
  const nav = document.getElementById('site-nav');
  if (toggle && nav) {
    const setOpen = (open) => {
      nav.classList.toggle('open', open);
      toggle.setAttribute('aria-expanded', String(open));
      toggle.setAttribute('aria-label', open ? 'Close menu' : 'Menu');
    };
    toggle.addEventListener('click', () => setOpen(!nav.classList.contains('open')));
    document.addEventListener('keydown', (e) => {
      if (e.key === 'Escape' && nav.classList.contains('open')) { setOpen(false); toggle.focus(); }
    });
  }

  // Tabs (industry picker, email desk). Arrow keys move along the row; Home and End jump.
  document.querySelectorAll('[data-tabs]').forEach((group) => {
    const tabs = Array.from(group.querySelectorAll('[role="tab"]'));
    const select = (tab, focus) => {
      tabs.forEach((t) => {
        const on = t === tab;
        t.setAttribute('aria-selected', String(on));
        t.tabIndex = on ? 0 : -1;
        const panel = document.getElementById(t.getAttribute('aria-controls'));
        if (panel) panel.hidden = !on;
      });
      if (focus) tab.focus();
    };
    tabs.forEach((tab, i) => {
      tab.addEventListener('click', () => select(tab, false));
      tab.addEventListener('keydown', (e) => {
        const move = { ArrowRight: 1, ArrowDown: 1, ArrowLeft: -1, ArrowUp: -1 }[e.key];
        let next = null;
        if (move) next = tabs[(i + move + tabs.length) % tabs.length];
        if (e.key === 'Home') next = tabs[0];
        if (e.key === 'End') next = tabs[tabs.length - 1];
        if (next) { e.preventDefault(); select(next, true); }
      });
    });
    select(tabs.find((t) => t.getAttribute('aria-selected') === 'true') || tabs[0], false);
  });

  // Document fan: the chosen page swaps places with the front page
  const fan = document.querySelector('.fan');
  if (fan) {
    const docs = Array.from(fan.querySelectorAll('.doc'));
    const picks = docs.map((d) => d.querySelector('.doc-pick'));
    const capName = document.querySelector('[data-fan-name]');
    const front = () => docs.find((d) => d.dataset.rank === '0');
    const bringToFront = (doc) => {
      const current = front();
      if (current === doc) return;
      const oldRank = doc.dataset.rank;
      doc.classList.add('is-rising');
      doc.dataset.rank = '0';
      current.dataset.rank = oldRank;
      setTimeout(() => doc.classList.remove('is-rising'), 280);
      docs.forEach((d) => {
        const on = d === doc;
        const pick = d.querySelector('.doc-pick');
        pick.setAttribute('aria-pressed', String(on));
        pick.tabIndex = on ? 0 : -1;
        d.querySelector('.page-in').setAttribute('aria-hidden', String(!on));
      });
      if (capName) capName.textContent = doc.querySelector('.doc-pick').textContent.trim();
    };
    picks.forEach((btn, i) => {
      btn.tabIndex = i === 0 ? 0 : -1;
      btn.addEventListener('click', () => bringToFront(docs[i]));
      btn.addEventListener('keydown', (e) => {
        const move = { ArrowRight: 1, ArrowDown: 1, ArrowLeft: -1, ArrowUp: -1 }[e.key];
        if (!move) return;
        e.preventDefault();
        const next = (docs.indexOf(front()) + move + docs.length) % docs.length;
        bringToFront(docs[next]);
        picks[next].focus();
      });
    });
    document.querySelectorAll('.fan-step').forEach((b) => b.addEventListener('click', () => {
      const next = (docs.indexOf(front()) + Number(b.dataset.step) + docs.length) % docs.length;
      bringToFront(docs[next]);
    }));
  }

  // Demo panel. Version A: tiles step through the four businesses until someone touches the panel.
  // Version B: the dropdown picks the business and the switch flips between the two answers.
  const demo = document.querySelector('[data-demo-panel]');
  if (demo) {
    const tabs = Array.from(demo.querySelectorAll('[role="tab"]'));
    const sel = demo.querySelector('[data-demo-select]');
    const isB = () => document.documentElement.dataset.demo === 'b';
    let timer = null;
    const stop = () => { clearInterval(timer); timer = null; demo.classList.remove('is-cycling'); };
    const start = () => {
      if (isB() || matchMedia('(prefers-reduced-motion: reduce)').matches) return;
      demo.classList.add('is-cycling');
      timer = setInterval(() => {
        const i = tabs.findIndex((t) => t.getAttribute('aria-selected') === 'true');
        tabs[(i + 1) % tabs.length].click();
      }, 7000);
    };
    ['pointerdown', 'keydown', 'focusin'].forEach((ev) => demo.addEventListener(ev, (e) => { if (e.isTrusted) stop(); }));
    if (sel) {
      sel.addEventListener('change', () => { const t = document.getElementById(sel.value); if (t) t.click(); });
      tabs.forEach((t) => t.addEventListener('click', () => { sel.value = t.id; }));
    }
    demo.querySelectorAll('.flip button').forEach((b) => b.addEventListener('click', () => {
      demo.dataset.view = b.dataset.view;
      demo.querySelectorAll('.flip button').forEach((x) => x.setAttribute('aria-pressed', String(x === b)));
    }));
    document.addEventListener('ce:demo', () => { stop(); start(); });
    start();
  }

  // Mockup forms and booking links never send anything
  document.querySelectorAll('[data-booking]').forEach((a) => a.addEventListener('click', (e) => e.preventDefault()));
  document.querySelectorAll('form[data-mock]').forEach((form) => {
    form.addEventListener('submit', (e) => {
      e.preventDefault();
      if (!form.reportValidity()) return;
      const status = form.querySelector('[data-status]');
      if (status) status.textContent = status.dataset.status;
    });
  });
})();

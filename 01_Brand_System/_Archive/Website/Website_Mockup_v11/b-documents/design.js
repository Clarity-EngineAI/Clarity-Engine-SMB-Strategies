// Design B behaviour: header version 2, document fan, tool picker, reader, walkthrough steps.
(function () {
  document.documentElement.classList.add('js');

  // Header version 2: swap H1, sub and screen 2 heading when the hash is #header-2
  function applyHeader() {
    const v = location.hash === '#header-2' ? 'v2' : 'v1';
    document.documentElement.classList.toggle('v2', v === 'v2');
    document.querySelectorAll('[data-v1]').forEach((el) => { el.textContent = el.dataset[v]; });
  }
  applyHeader();
  window.addEventListener('hashchange', applyHeader);

  // Document fan: the chosen page swaps places with the front page
  const fan = document.querySelector('.fan');
  const docs = Array.from(fan.querySelectorAll('.doc'));
  const picks = docs.map((d) => d.querySelector('.doc-pick'));
  // Phones: the back pages are thin slivers, so a caption names the front page and steps through
  const fanCap = document.querySelector('.fan-cap');
  const fanName = fanCap.querySelector('.fan-name');
  fanCap.hidden = false;
  fanCap.querySelectorAll('.fan-step').forEach((b) => b.addEventListener('click', () => {
    const order = ['plan', 'policy', 'guide', 'skills', 'map', 'roadmap'];
    const front = docs.find((d) => d.dataset.rank === '0').dataset.doc;
    const next = order[(order.indexOf(front) + Number(b.dataset.step) + order.length) % order.length];
    bringToFront(fan.querySelector('[data-doc="' + next + '"]'));
  }));

  function bringToFront(doc) {
    const front = docs.find((d) => d.dataset.rank === '0');
    if (front === doc) return;
    const oldRank = doc.dataset.rank;
    doc.classList.add('is-rising');
    doc.dataset.rank = '0';
    front.dataset.rank = oldRank;
    setTimeout(() => doc.classList.remove('is-rising'), 260);
    fanName.textContent = doc.querySelector('.doc-pick').textContent;
    docs.forEach((d) => {
      const isFront = d === doc;
      d.querySelector('.doc-pick').setAttribute('aria-pressed', String(isFront));
      d.querySelector('.doc-pick').tabIndex = isFront ? 0 : -1; // one tab stop; arrows move along the fan
      d.querySelector('.page').setAttribute('aria-hidden', String(!isFront));
      if (isFront) d.querySelector('.page').removeAttribute('aria-hidden');
    });
  }
  picks.forEach((btn, i) => { btn.tabIndex = i === 0 ? 0 : -1; });
  picks.forEach((btn, i) => {
    btn.addEventListener('click', () => bringToFront(docs[i]));
    btn.addEventListener('keydown', (e) => {
      const keys = { ArrowRight: 1, ArrowDown: 1, ArrowLeft: -1, ArrowUp: -1 };
      if (!(e.key in keys)) return;
      e.preventDefault();
      const next = (i + keys[e.key] + picks.length) % picks.length;
      picks[next].focus();
      bringToFront(docs[next]);
    });
  });

  // Tool picker: the documents name the tool the team uses, and the staff guide comes forward
  const tools = Array.from(document.querySelectorAll('.tool'));
  tools.forEach((t) => t.addEventListener('click', () => {
    const on = t.getAttribute('aria-pressed') !== 'true';
    tools.forEach((o) => o.setAttribute('aria-pressed', String(o === t && on)));
    const name = on ? t.dataset.tool : 'ChatGPT';
    document.querySelectorAll('[data-tool-name]').forEach((s) => { s.textContent = name; });
    if (on) bringToFront(fan.querySelector('[data-doc="guide"]'));
    refreshReader();
  }));

  function pageFor(key) {
    const p = fan.querySelector('.doc[data-doc="' + key + '"] .page').cloneNode(true);
    p.removeAttribute('aria-hidden');
    return p;
  }

  // What you get: tabs list on the left, the first page on the right
  const tabs = Array.from(document.querySelectorAll('.doclist [role="tab"]'));
  const reader = document.getElementById('reader');
  let current = 'plan';
  function showDoc(key, focus) {
    current = key;
    tabs.forEach((t) => {
      const sel = t.dataset.doc === key;
      t.setAttribute('aria-selected', String(sel));
      t.tabIndex = sel ? 0 : -1;
      if (sel) {
        reader.setAttribute('aria-labelledby', t.id);
        if (focus) t.focus();
      }
    });
    reader.replaceChildren(pageFor(key));
  }
  function refreshReader() { reader.replaceChildren(pageFor(current)); }
  tabs.forEach((t, i) => {
    t.addEventListener('click', () => {
      showDoc(t.dataset.doc);
      // On narrow screens the page sits under the list: bring it into view
      if (window.matchMedia('(max-width: 900px)').matches) reader.scrollIntoView({ block: 'nearest' });
    });
    t.addEventListener('keydown', (e) => {
      let n = null;
      if (e.key === 'ArrowDown' || e.key === 'ArrowRight') n = (i + 1) % tabs.length;
      if (e.key === 'ArrowUp' || e.key === 'ArrowLeft') n = (i - 1 + tabs.length) % tabs.length;
      if (e.key === 'Home') n = 0;
      if (e.key === 'End') n = tabs.length - 1;
      if (n === null) return;
      e.preventDefault();
      showDoc(tabs[n].dataset.doc, true);
    });
  });
  showDoc('plan');

  // Thumbnails in How we work and the timeline open that document in the reader
  document.querySelectorAll('.thumb[data-open]').forEach((a) => {
    a.addEventListener('click', () => showDoc(a.dataset.open));
  });

  // The AI policy page beside "Fitted to your business"
  document.querySelectorAll('[data-clone]').forEach((slot) => {
    const p = pageFor(slot.dataset.clone);
    p.setAttribute('aria-hidden', 'true');
    slot.appendChild(p);
  });

  // Walkthrough: one step open at a time
  const stepBtns = Array.from(document.querySelectorAll('.step-btn'));
  function setStep(btn, open) {
    btn.setAttribute('aria-expanded', String(open));
    document.getElementById(btn.getAttribute('aria-controls')).hidden = !open;
  }
  // Without JavaScript every step stays open; with it, only the first
  stepBtns.forEach((b, i) => setStep(b, i === 0));
  stepBtns.forEach((btn, i) => {
    btn.addEventListener('click', () => {
      const open = btn.getAttribute('aria-expanded') !== 'true';
      stepBtns.forEach((b) => setStep(b, b === btn && open));
    });
    btn.addEventListener('keydown', (e) => {
      if (e.key !== 'ArrowDown' && e.key !== 'ArrowUp') return;
      e.preventDefault();
      const n = (i + (e.key === 'ArrowDown' ? 1 : -1) + stepBtns.length) % stepBtns.length;
      stepBtns[n].focus();
    });
  });
})();

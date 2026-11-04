// Preview bar for Brad's v14 comparisons. Mockup tooling only: delete this file (and copy-bn.js) before launch.
// Four switches, each one attribute on <html> that site.css reads:
//   copy    ours | bn          (bn swaps in shared/copy-bn.js)
//   font    archivo | montreal
//   palette blue | tidal
//   hero    headline | picker  (phone and tablet only)
// Set by the bar, by URL (?copy=bn&font=montreal&palette=tidal&hero=picker) or remembered in this browser.
(function () {
  const OPTIONS = {
    copy: { label: 'Copy', values: [['ours', 'Ours'], ['bn', 'BN copy']] },
    font: { label: 'Type', values: [['archivo', 'Archivo'], ['montreal', 'Neue Montreal']] },
    palette: { label: 'Colour', values: [['blue', 'Blue, acid'], ['tidal', 'Tidal, kōwhai']] },
    hero: { label: 'Phone hero', values: [['headline', 'Headline first'], ['picker', 'Picker first']] }
  };
  const KEY = 'ce-v14-preview';
  const root = document.documentElement;
  let saved = {};
  try { saved = JSON.parse(localStorage.getItem(KEY) || '{}') || {}; } catch (e) { saved = {}; }
  const params = new URLSearchParams(location.search);
  const state = {};
  Object.keys(OPTIONS).forEach((k) => {
    const allowed = OPTIONS[k].values.map((v) => v[0]);
    const want = params.get(k) || saved[k];
    state[k] = allowed.includes(want) ? want : allowed[0];
    root.dataset[k] = state[k];
  });
  const save = () => { try { localStorage.setItem(KEY, JSON.stringify(state)); } catch (e) { /* private window */ } };

  // Copy swap: keep our text, put theirs in, put ours back.
  const ours = new Map();
  const applyCopy = () => {
    const bn = state.copy === 'bn' && window.CE_COPY_BN;
    document.querySelectorAll('[data-c]').forEach((el) => {
      if (!ours.has(el)) ours.set(el, el.innerHTML);
      const k = el.dataset.c;
      const swap = bn && Object.prototype.hasOwnProperty.call(bn, k);
      el.innerHTML = swap && bn[k] !== null ? bn[k] : ours.get(el);
      el.toggleAttribute('data-bn-off', !!(swap && bn[k] === null));
    });
  };

  const css = `
  [data-bn-off], :root[data-copy="bn"] [data-bn-hide] { display: none !important; }
  @media (min-width: 1100px) { :root[data-copy="bn"] .stages { grid-template-columns: repeat(4, 1fr); gap: 32px; } }
  .pv { position: fixed; z-index: 90; left: 50%; bottom: 16px; transform: translateX(-50%); max-width: calc(100vw - 32px);
    background: #0A0A0A; color: #fff; border: 1px solid #2E2E2E; border-radius: 6px; font: 500 11px/1 "Geist Mono", ui-monospace, monospace;
    letter-spacing: .04em; box-shadow: 0 12px 32px -12px rgba(0,0,0,.5); }
  .pv-row { display: flex; align-items: center; gap: 20px; padding: 8px 8px 8px 14px; overflow-x: auto; scrollbar-width: none; }
  .pv-row::-webkit-scrollbar { display: none; }
  .pv-tag { color: #9A9A9A; text-transform: uppercase; letter-spacing: .1em; white-space: nowrap; }
  .pv-grp { display: flex; align-items: center; gap: 8px; white-space: nowrap; }
  .pv-seg { display: inline-flex; border: 1px solid #3A3A3A; border-radius: 4px; overflow: hidden; }
  .pv-seg button { height: 28px; padding: 0 10px; border: 0; background: transparent; color: #C8C8C8; font: inherit; letter-spacing: inherit; cursor: pointer; }
  .pv-seg button + button { border-left: 1px solid #3A3A3A; }
  .pv-seg button[aria-pressed="true"] { background: #fff; color: #0A0A0A; }
  .pv-seg button:focus-visible, .pv-hide:focus-visible { outline: 2px solid #E2FC09; outline-offset: -2px; }
  .pv-hide { height: 28px; padding: 0 10px; border: 0; background: transparent; color: #9A9A9A; font: inherit; cursor: pointer; text-decoration: underline; text-underline-offset: 3px; }
  .pv-warn { display: none; padding: 7px 14px; background: #E2FC09; color: #0A0A0A; border-radius: 0 0 5px 5px; letter-spacing: .06em; text-transform: uppercase; font-weight: 600; }
  :root[data-copy="bn"] .pv-warn { display: block; }
  .pv.is-min .pv-grp { display: none; }
  .pv.is-min { left: auto; right: 16px; transform: none; }
  @media (min-width: 900px) { .pv-phone-only { opacity: .55; } }
  @media (max-width: 899px) { .pv { left: 8px; right: 8px; bottom: 8px; transform: none; max-width: none; } .pv-row { flex-wrap: wrap; gap: 8px 12px; padding: 8px 10px; } .pv-grp { gap: 6px; } .pv-seg button { padding: 0 8px; } }
  @media print { .pv { display: none; } }`;

  const build = () => {
    const style = document.createElement('style');
    style.textContent = css;
    document.head.appendChild(style);
    const bar = document.createElement('div');
    bar.className = 'pv';
    bar.setAttribute('role', 'region');
    bar.setAttribute('aria-label', 'Preview switches');
    const row = document.createElement('div');
    row.className = 'pv-row';
    const tag = document.createElement('span');
    tag.className = 'pv-tag';
    tag.textContent = 'v14 preview';
    row.appendChild(tag);
    Object.keys(OPTIONS).forEach((k) => {
      const grp = document.createElement('div');
      grp.className = 'pv-grp' + (k === 'hero' ? ' pv-phone-only' : '');
      const lab = document.createElement('span');
      lab.className = 'pv-tag';
      lab.textContent = OPTIONS[k].label;
      const seg = document.createElement('div');
      seg.className = 'pv-seg';
      seg.setAttribute('role', 'group');
      seg.setAttribute('aria-label', OPTIONS[k].label);
      OPTIONS[k].values.forEach(([val, text]) => {
        const b = document.createElement('button');
        b.type = 'button';
        b.textContent = text;
        b.setAttribute('aria-pressed', String(state[k] === val));
        b.addEventListener('click', () => {
          state[k] = val;
          root.dataset[k] = val;
          seg.querySelectorAll('button').forEach((x) => x.setAttribute('aria-pressed', String(x === b)));
          if (k === 'copy') applyCopy();
          save();
        });
        seg.appendChild(b);
      });
      grp.append(lab, seg);
      row.appendChild(grp);
    });
    const hide = document.createElement('button');
    hide.type = 'button';
    hide.className = 'pv-hide';
    hide.textContent = 'Hide';
    hide.addEventListener('click', () => {
      const min = bar.classList.toggle('is-min');
      hide.textContent = min ? 'Show switches' : 'Hide';
    });
    row.appendChild(hide);
    const warn = document.createElement('p');
    warn.className = 'pv-warn';
    warn.textContent = 'Brilliant Noise copy, names swapped. Draft to edit, never to publish.';
    bar.append(row, warn);
    if (params.get('bar') === '0') return applyCopy();
    // On a phone the bar starts folded so it does not cover the page.
    if (matchMedia('(max-width: 899px)').matches) { bar.classList.add('is-min'); hide.textContent = 'Show switches'; }
    document.body.appendChild(bar);
    document.body.style.paddingBottom = '72px';
    applyCopy();
  };
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', build);
  else build();
})();

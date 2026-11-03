// Review colours only. No cookies, storage or external requests.
(() => {
 const choice = new URLSearchParams(location.search).get('palette') || document.documentElement.dataset.palette;
 document.documentElement.dataset.palette = choice === 'lime' ? 'lime' : 'olive';
 document.addEventListener('DOMContentLoaded', () => {
  const root = new URL(document.querySelector('.brand').href);
  const strip = document.createElement('div');
  strip.className = 'palette-review';
  strip.setAttribute('aria-label', 'Review colour options');
  strip.append('Clarity Engine v4 · Colour study: ');
  for (const [palette, label] of [['olive', 'Muted olive'], ['lime', 'Bright green']]) {
   const link = document.createElement('a');
   const url = new URL(location.href); url.searchParams.set('palette', palette);
   link.href = url.href; link.textContent = label;
   link.setAttribute('aria-current', String(palette === document.documentElement.dataset.palette));
   strip.append(link);
  }
  document.body.append(strip);
  // Carry the study through local HTML links, including links updated by the guide preview.
  document.addEventListener('click', event => {
   const link = event.target.closest('a[href]'); if (!link) return;
   const url = new URL(link.href);
   if (url.origin !== root.origin || !url.pathname.startsWith(root.pathname.replace(/index\.html$/, '')) || !url.pathname.endsWith('.html') || link.closest('.palette-review')) return;
   if (document.documentElement.dataset.palette === 'lime') url.searchParams.set('palette', 'lime');
   else url.searchParams.delete('palette');
   link.href = url.href;
  }, true);
 });
})();

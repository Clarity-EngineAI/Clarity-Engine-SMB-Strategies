// On a phone the kit menu is one row that scrolls sideways. This scrolls it so the page you are on is in view.
(function(){
  const nav = document.querySelector('.kitbar nav'), cur = nav && nav.querySelector('a[aria-current=page]');
  if (!cur) return;
  nav.scrollLeft += cur.getBoundingClientRect().left - nav.getBoundingClientRect().left - (nav.clientWidth - cur.offsetWidth) / 2;
})();

// On a phone, pictured items show whole and small. This adds an "Enlarge to read" button above the ones that are
// too small to read, which switches them to a readable size inside a box that scrolls sideways.
(function(){
  document.querySelectorAll('.stagebox').forEach(box => {
    if (!box.querySelector('.art.a4, .art.slide, .art.vid, .art.banner')) return;
    const b = document.createElement('button');
    b.type = 'button'; b.className = 'enlarge noprint'; b.setAttribute('aria-pressed', 'false'); b.textContent = 'Enlarge to read';
    b.addEventListener('click', () => {
      const on = box.classList.toggle('zoomed');
      b.setAttribute('aria-pressed', String(on)); b.textContent = on ? 'Show the whole item' : 'Enlarge to read';
    });
    box.prepend(b);
  });
})();

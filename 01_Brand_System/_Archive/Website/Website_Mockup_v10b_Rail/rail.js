'use strict';
// v10b Rail: marks the chapter in view on the side rail. Links work without this script.
(() => {
 const links = [...document.querySelectorAll('[data-rail]')];
 if (!links.length || !('IntersectionObserver' in window)) return;
 const sections = links.map(link => document.getElementById(link.dataset.rail)).filter(Boolean);
 function mark(id) {
  links.forEach(link => {
   const on = link.dataset.rail === id;
   link.classList.toggle('is-active', on);
   if (on) link.setAttribute('aria-current', 'location'); else link.removeAttribute('aria-current');
  });
 }
 const observer = new IntersectionObserver(entries => {
  entries.forEach(entry => { if (entry.isIntersecting) mark(entry.target.id); });
 }, { rootMargin: '-35% 0px -60% 0px' });
 sections.forEach(section => observer.observe(section));
 mark(sections[0].id);
})();

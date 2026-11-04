// Clarity Engine v11 shared behaviour: menu, floating button, disclosure helpers.
(function () {
  // Mobile menu
  const toggle = document.querySelector('.menu-toggle');
  const nav = document.getElementById('site-nav');
  if (toggle && nav) {
    toggle.addEventListener('click', () => {
      const open = nav.classList.toggle('open');
      toggle.setAttribute('aria-expanded', String(open));
      toggle.textContent = open ? 'Close' : 'Menu';
    });
    document.addEventListener('keydown', (e) => {
      if (e.key === 'Escape' && nav.classList.contains('open')) {
        nav.classList.remove('open');
        toggle.setAttribute('aria-expanded', 'false');
        toggle.textContent = 'Menu';
        toggle.focus();
      }
    });
  }

  // Floating "Book a free chat": hide while the closing section is on screen,
  // so it never sits next to the closing button.
  const float = document.querySelector('.float-cta');
  const close = document.getElementById('close');
  if (float && close && 'IntersectionObserver' in window) {
    new IntersectionObserver((entries) => {
      entries.forEach((en) => float.classList.toggle('is-hidden', en.isIntersecting));
    }, { threshold: 0.15 }).observe(close);
  }

  // Booking links never fire in a mockup
  document.querySelectorAll('[data-booking]').forEach((a) => {
    a.addEventListener('click', (e) => e.preventDefault());
  });
})();

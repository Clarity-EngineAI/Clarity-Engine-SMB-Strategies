/* Clarity Engine website v12. Vanilla JS, no build step. The page reads fully without it. */
(function () {
  'use strict';
  var doc = document.documentElement;

  /* Header version switch (#header-2) without a reload. */
  window.addEventListener('hashchange', function () {
    doc.classList.toggle('v2', location.hash === '#header-2');
  });

  /* Switch panels: the two emails (AI with no setup / Clarity Engine setup). */
  document.querySelectorAll('.switch[role="tablist"]').forEach(function (tablist) {
    var tabs = Array.prototype.slice.call(tablist.querySelectorAll('[role="tab"]'));
    tablist.hidden = false;

    var indexItems = function (panel) {
      ['.notes li', '.steps > li', '.rate'].forEach(function (sel) {
        panel.querySelectorAll(sel).forEach(function (el, i) { el.style.setProperty('--i', i); });
      });
    };

    var select = function (tab, animate) {
      tabs.forEach(function (t) {
        var on = t === tab;
        var panel = document.getElementById(t.getAttribute('aria-controls'));
        t.setAttribute('aria-selected', on ? 'true' : 'false');
        t.tabIndex = on ? 0 : -1;
        panel.hidden = !on;
        panel.classList.remove('is-entering');
        if (on && animate) {
          void panel.offsetWidth; /* restart the animation */
          panel.classList.add('is-entering');
        }
      });
    };

    tabs.forEach(function (tab, i) {
      indexItems(document.getElementById(tab.getAttribute('aria-controls')));
      tab.addEventListener('click', function () {
        if (tab.getAttribute('aria-selected') !== 'true') select(tab, true);
      });
      tab.addEventListener('keydown', function (e) {
        var next = null;
        if (e.key === 'ArrowRight' || e.key === 'ArrowDown') next = tabs[(i + 1) % tabs.length];
        if (e.key === 'ArrowLeft' || e.key === 'ArrowUp') next = tabs[(i - 1 + tabs.length) % tabs.length];
        if (e.key === 'Home') next = tabs[0];
        if (e.key === 'End') next = tabs[tabs.length - 1];
        if (next) { e.preventDefault(); next.focus(); select(next, true); }
      });
    });
    select(tabs[0], false);
  });

  /* Builder walkthrough: the steps stay put; the switch changes what happens at each one. */
  var walk = document.getElementById('walk');
  if (walk) {
    var viewBtns = Array.prototype.slice.call(walk.querySelectorAll('[data-view-btn]'));
    walk.querySelectorAll('.flow > li').forEach(function (li, i) { li.style.setProperty('--i', i); });
    var show = function (view, animate) {
      walk.setAttribute('data-view', view);
      viewBtns.forEach(function (b) { b.setAttribute('aria-pressed', b.getAttribute('data-view-btn') === view ? 'true' : 'false'); });
      walk.classList.remove('is-entering');
      if (animate) {
        void walk.offsetWidth; /* restart the animation */
        walk.classList.add('is-entering');
      }
    };
    viewBtns.forEach(function (b) {
      b.addEventListener('click', function () {
        if (b.getAttribute('aria-pressed') !== 'true') show(b.getAttribute('data-view-btn'), true);
      });
    });
    walk.querySelector('.switch').hidden = false;
    show('with', false);
  }

  /* One gold button per view: the header button turns gold only once the hero's gold button
     has scrolled away and no other gold button on the page is on screen. */
  var header = document.getElementById('site-header');
  var heroCta = document.getElementById('hero-cta');
  /* The enquiry animation has its own gold "Approve and send" button, so it counts as one. */
  var golds = Array.prototype.slice.call(document.querySelectorAll('main .btn-gold, #ce-workflow-frame'));
  if (header && heroCta && 'IntersectionObserver' in window) {
    var visible = new Set();
    var heroPast = false;
    var update = function () { header.classList.toggle('is-past', heroPast && visible.size === 0); };
    new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) visible.add(en.target); else visible.delete(en.target);
        if (en.target === heroCta) heroPast = !en.isIntersecting && en.boundingClientRect.top < 0;
      });
      update();
    }, { threshold: 0, rootMargin: '-' + header.offsetHeight + 'px 0px 0px 0px' }).observe(heroCta);
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) { if (en.isIntersecting) visible.add(en.target); else visible.delete(en.target); });
      update();
    }, { threshold: 0, rootMargin: '-' + header.offsetHeight + 'px 0px 0px 0px' });
    golds.forEach(function (g) { if (g !== heroCta) io.observe(g); });
  }

  /* The animation reports its height so the frame never scrolls inside itself. */
  var frame = document.getElementById('ce-workflow-frame');
  if (frame) {
    window.addEventListener('message', function (e) {
      if (e.source === frame.contentWindow && e.data && e.data.type === 'ce-workflow-height') frame.style.height = e.data.height + 'px';
    });
  }

  /* Phone menu. */
  var btn = document.getElementById('menu-btn');
  var nav = document.getElementById('nav');
  if (btn && nav) {
    var close = function () { nav.classList.remove('is-open'); btn.setAttribute('aria-expanded', 'false'); };
    btn.addEventListener('click', function () {
      var open = !nav.classList.contains('is-open');
      nav.classList.toggle('is-open', open);
      btn.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape') { close(); } });
    nav.addEventListener('click', function (e) { if (e.target.closest('a')) close(); });
  }
})();

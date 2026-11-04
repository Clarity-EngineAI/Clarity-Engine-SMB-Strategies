'use strict';
// Progressive enhancement: all examples and the human check remain readable without JS.
(() => {
 const tabs = [...document.querySelectorAll('[data-task]')];
 const panels = [...document.querySelectorAll('.task-panel')];
 function selectTask(tab, focus = false) {
  tabs.forEach(item => {
   const selected = item === tab;
   item.setAttribute('aria-selected', String(selected));
   item.tabIndex = selected ? 0 : -1;
  });
  panels.forEach(panel => { panel.hidden = panel.id !== tab.getAttribute('aria-controls'); });
  if (focus) tab.focus();
 }
 tabs.forEach((tab, index) => {
  tab.addEventListener('click', () => selectTask(tab));
  tab.addEventListener('keydown', event => {
   let next;
   if (['ArrowRight', 'ArrowDown'].includes(event.key)) next = (index + 1) % tabs.length;
   if (['ArrowLeft', 'ArrowUp'].includes(event.key)) next = (index + tabs.length - 1) % tabs.length;
   if (event.key === 'Home') next = 0;
   if (event.key === 'End') next = tabs.length - 1;
   if (next !== undefined) { event.preventDefault(); selectTask(tabs[next], true); }
  });
 });
 const tabList = document.querySelector('.task-tabs');
 tabList?.setAttribute('aria-orientation', 'horizontal');
 const reveal = document.querySelector('.review-reveal');
 const finding = document.querySelector('#review-finding');
 reveal?.addEventListener('click', () => {
  const expanded = reveal.getAttribute('aria-expanded') !== 'true';
  reveal.setAttribute('aria-expanded', String(expanded));
  finding.hidden = !expanded;
  reveal.querySelector('span').textContent = expanded ? 'Hide the check' : 'Reveal what needs checking';
  reveal.querySelector('span:last-child').textContent = expanded ? '−' : '+';
  reveal.closest('.review-work').classList.toggle('is-revealed', expanded);
 });
 const coverButtons = [...document.querySelectorAll('[data-cover]')];
 coverButtons.forEach(button => button.addEventListener('click', () => {
  coverButtons.forEach(item => item.setAttribute('aria-pressed', String(item === button)));
  const desk = document.querySelector('.handover-desk');
  desk.classList.add('has-picked');
  desk.querySelectorAll('.book').forEach(book => book.classList.toggle('is-picked', book.id === button.dataset.cover));
 }));
 document.documentElement.classList.add('experience-ready');
})();

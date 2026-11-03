'use strict';
document.documentElement.classList.add('ce-js');
const menuToggle = document.querySelector('.menu-toggle');
const navigation = document.querySelector('#main-nav');
function closeMenu() { navigation?.classList.remove('open'); menuToggle?.setAttribute('aria-expanded', 'false'); }
menuToggle?.addEventListener('click', () => { const open = menuToggle.getAttribute('aria-expanded') !== 'true'; menuToggle.setAttribute('aria-expanded', String(open)); navigation.classList.toggle('open', open); });
navigation?.addEventListener('click', event => { if (event.target.closest('a')) closeMenu(); });
document.addEventListener('keydown', event => { if (event.key === 'Escape' && navigation?.classList.contains('open')) { closeMenu(); menuToggle.focus(); } });
// HTML contains the booking destination too, so booking works without JavaScript.
function bookingUrl() {
 try {
  const url = new URL(window.CE_CONFIG?.bookingUrl);
  return url.protocol === 'https:' && url.hostname === 'cal.com' && !url.username && !url.password ? url.href : null;
 } catch { return null; }
}
const configuredBooking = bookingUrl();
if (configuredBooking) document.querySelectorAll('[data-book]').forEach(link => {
 link.href = configuredBooking;
 link.target = '_blank';
 link.rel = 'noopener noreferrer';
});
const form = document.querySelector('#enquiry-form');
form?.addEventListener('submit', event => {
 event.preventDefault();
 const fields = ['name', 'email', 'business', 'message'];
 fields.forEach(name => { const input = form.elements.namedItem(name); input.setCustomValidity(input.value.trim() ? '' : 'Please fill in this field.'); });
 if (!form.reportValidity()) return;
 const status = form.querySelector('.form-status');
 status.textContent = 'Your enquiry has not been sent or saved. Please use the booking link to get in touch.';
 status.classList.add('active'); status.focus();
});
form?.addEventListener('input', event => { if (event.target.setCustomValidity) event.target.setCustomValidity(''); });

// Keep every enquiry field disabled until the local-only submit handler is installed.
// This prevents a browser GET submission if JavaScript is disabled or fails to load.
if (form) form.querySelector('fieldset').disabled = false;

// Local guide-request preview. It never sends, stores or logs form entries.
const guideForm = document.querySelector('#guide-form');
if (guideForm) {
 const guideNames = {chatgpt:'ChatGPT',claude:'Claude',gemini:'Gemini',grok:'Grok',copilot:'Copilot'};
 const provider = guideForm.elements.namedItem('provider');
 const requested = new URLSearchParams(window.location.search).get('provider');
 if (Object.hasOwn(guideNames, requested)) provider.value = requested;
 function updateGuide() {
  const slug = Object.hasOwn(guideNames, provider.value) ? provider.value : 'chatgpt';
  const link = document.querySelector('#selected-guide');
  link.href = 'resources/' + slug + '-cheat-sheet.html';
  link.textContent = 'Read the ' + guideNames[slug] + ' guide now';
  const status = guideForm.querySelector('.form-status');
  status.textContent = 'Email delivery is unavailable. You can read and download the guides above.';
  status.classList.remove('active');
 }
 provider.addEventListener('change', updateGuide);
 updateGuide();
 guideForm.addEventListener('submit', event => {
  event.preventDefault();
  if (!guideForm.reportValidity()) return;
  const status = guideForm.querySelector('.form-status');
  status.textContent = 'Your ' + guideNames[provider.value] + ' guide request has not been sent. Your email and newsletter choice have not been saved. Use the reading link below to try the guide.';
  status.classList.add('active');
  status.focus();
 });
 guideForm.querySelector('fieldset').disabled = false;
}
// Keep the reference's quiet-on-scroll navigation. Keyboard focus always reveals it.
const header = document.querySelector('.header');
let previousScroll = window.scrollY;
window.addEventListener('scroll', () => {
 const current = window.scrollY;
 if (Math.abs(current - previousScroll) < 6) return;
 const hide = current > previousScroll && current > 180 && !navigation?.classList.contains('open') && !header?.contains(document.activeElement);
 header?.classList.toggle('header-hidden', hide);
 previousScroll = current;
}, {passive:true});
menuToggle?.addEventListener('click', () => header?.classList.remove('header-hidden'));

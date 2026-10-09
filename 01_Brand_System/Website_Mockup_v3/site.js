'use strict';
document.documentElement.classList.add('ce-js');
const menuToggle = document.querySelector('.menu-toggle');
const navigation = document.querySelector('#main-nav');
function closeMenu() { navigation?.classList.remove('open'); menuToggle?.setAttribute('aria-expanded', 'false'); }
menuToggle?.addEventListener('click', () => { const open = menuToggle.getAttribute('aria-expanded') !== 'true'; menuToggle.setAttribute('aria-expanded', String(open)); navigation.classList.toggle('open', open); });
navigation?.addEventListener('click', event => { if (event.target.closest('a')) closeMenu(); });
document.addEventListener('keydown', event => { if (event.key === 'Escape' && navigation?.classList.contains('open')) { closeMenu(); menuToggle.focus(); } });
const priorities = {
 sales: ['Turn interest into a better sales conversation.', 'Proposals, customer follow-ups and content that explain why your business is the right choice.', 'Your offer, customer questions, approved facts and business voice. Reusable briefs your team can put to work.', 'More consistent sales follow-through.'],
 operations: ['Raise the standard of repeatable work.', 'Internal updates, working instructions and routine documents that need to be clear and complete.', 'Agreed source information, useful templates and clear review steps. A shared starting point for the people doing the work.', 'More consistent work across the team.'],
 knowledge: ['Put business know-how within reach.', 'The service details, processes and answers that too often live in one person’s head.', 'Selected, approved knowledge organised around real team questions. Clear boundaries and steps for checking answers.', 'Better access to the knowledge you already have.']
};
document.querySelectorAll('[data-priority]').forEach(button => button.addEventListener('click', () => {
 const values = priorities[button.dataset.priority]; if (!values) return;
 document.querySelectorAll('[data-priority]').forEach(item => item.setAttribute('aria-pressed', String(item === button)));
 ['work', 'context', 'setup', 'result'].forEach((key, index) => { document.getElementById('priority-' + key).textContent = values[index]; });
}));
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
 status.textContent = 'Your enquiry is ready, but has not been sent. This review version has no delivery service connected. Your details have not been saved.';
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
  status.textContent = 'Try with a made-up email. Nothing is sent or saved.';
  status.classList.remove('active');
 }
 provider.addEventListener('change', updateGuide);
 updateGuide();
 guideForm.addEventListener('submit', event => {
  event.preventDefault();
  if (!guideForm.reportValidity()) return;
  const status = guideForm.querySelector('.form-status');
  status.textContent = 'Preview only: your ' + guideNames[provider.value] + ' guide request has not been sent. Your email and newsletter choice have not been saved. Use the reading link below to try the guide.';
  status.classList.add('active');
  status.focus();
 });
 guideForm.querySelector('fieldset').disabled = false;
}

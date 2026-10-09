'use strict';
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
const dialog = document.querySelector('#booking-dialog');
let bookingTrigger;
function bookingUrl() { try { const url = new URL(window.CE_CONFIG?.bookingUrl); return url.protocol === 'https:' && url.hostname === 'cal.com' ? url.href : null; } catch { return null; } }
const configuredBooking = bookingUrl();
document.querySelectorAll('[data-book]').forEach(link => {
 if (configuredBooking) { link.href = configuredBooking; link.target = '_blank'; link.rel = 'noopener noreferrer'; }
 else link.addEventListener('click', event => { event.preventDefault(); bookingTrigger = link; closeMenu(); dialog.showModal(); document.body.classList.add('modal-open'); });
});
function closeBooking() { dialog?.close(); }
dialog?.querySelector('.close-dialog')?.addEventListener('click', closeBooking);
dialog?.addEventListener('click', event => { if (event.target === dialog) { const r = dialog.getBoundingClientRect(); if (event.clientX < r.left || event.clientX > r.right || event.clientY < r.top || event.clientY > r.bottom) closeBooking(); } });
dialog?.addEventListener('close', () => { document.body.classList.remove('modal-open'); bookingTrigger?.focus(); });
dialog?.querySelector('#booking-enquiry')?.addEventListener('click', closeBooking);
dialog?.addEventListener('keydown', event => {
 if (event.key !== 'Tab') return;
 const controls = [...dialog.querySelectorAll('button, a[href]')];
 const first = controls[0], last = controls[controls.length - 1];
 if (event.shiftKey && document.activeElement === first) { event.preventDefault(); last.focus(); }
 else if (!event.shiftKey && document.activeElement === last) { event.preventDefault(); first.focus(); }
});
// Explicit Tab wrapping keeps focus within the modal. Native dialog handles Escape.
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

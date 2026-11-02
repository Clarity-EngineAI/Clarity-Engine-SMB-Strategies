// Local control feedback only. No storage, network requests or workflow progression.
const feedback = document.querySelector('.feedback');
const messages = {
  edit: 'In the workflow, this opens the invitation for editing, then requires approval of the revised version. This illustration changes no details and sends nothing.',
  hold: 'In the workflow, this keeps the invitation unsent. This illustration saves no decision and sends nothing.',
  approve: 'In the workflow, this requests sending after the final check. This illustration has no sending service. Nothing was sent.'
};
document.querySelectorAll('[data-action]').forEach(button => {
  button.addEventListener('click', () => { feedback.textContent = messages[button.dataset.action]; });
});

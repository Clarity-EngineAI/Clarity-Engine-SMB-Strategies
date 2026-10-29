'use strict';
const examples = {
  email: ['From rough notes to a useful reply.', 'The customer’s question, the facts you can share and a few notes about the reply.', 'A clear first draft in your business’s voice.', 'Names, dates, prices and any promises before sending.'],
  document: ['From a blank page to a first draft.', 'The purpose, audience and information you have permission to use.', 'A structured first draft of a report, guide or business document.', 'The facts, any missing information and whether it suits the reader.'],
  knowledge: ['From a question to a starting answer.', 'A question and current business notes you have permission to use.', 'A plain answer based on the information provided, with gaps flagged.', 'The source, how current it is and whether the answer is supported.']
};
document.querySelectorAll('[data-example]').forEach(button => button.addEventListener('click', () => {
  document.querySelectorAll('[data-example]').forEach(other => other.setAttribute('aria-pressed', String(other === button)));
  ['example-title', 'example-input', 'example-result', 'example-check'].forEach((id, index) => {
    document.getElementById(id).textContent = examples[button.dataset.example][index];
  });
}));
const contactDialog = document.getElementById('contact-dialog');
document.querySelectorAll('[data-contact]').forEach(button => button.addEventListener('click', () => contactDialog.showModal()));
contactDialog.querySelectorAll('.close').forEach(button => button.addEventListener('click', () => contactDialog.close()));

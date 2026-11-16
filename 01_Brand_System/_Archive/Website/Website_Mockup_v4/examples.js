'use strict';
const examples = {
 reply: {
  source: 'A customer asks about painting a house. Site visits are available. Prices and dates need to be agreed.',
  beforePrompt: '“Write a reply to a new customer.”',
  before: '“Thank you for your enquiry. We pride ourselves on delivering exceptional service. Please contact us to discuss your requirements.”',
  beforeNote: 'Polite. But it could come from almost any business.',
  afterPrompt: '“Use a friendly, direct tone. Ask the suburb and what needs painting. Don’t promise a price or date.”',
  after: '“Thanks for getting in touch. Which suburb is the house in, and what needs painting? We can then discuss a site visit and quote.”',
  afterNote: 'A useful next question. Your tone. No invented commitment.'
 },
 meeting: {
  source: 'Alex will check stock by Tuesday. Friday delivery was suggested, but has not been agreed.',
  beforePrompt: '“Summarise these meeting notes.”',
  before: '“The team discussed stock availability and the proposed delivery schedule. Further coordination is required.”',
  beforeNote: 'A summary of the discussion. The next action is still buried.',
  afterPrompt: '“List agreed actions with the person and due date. Keep suggestions separate. Mark missing decisions as still to confirm.”',
  after: '“Alex: check stock by Tuesday. Delivery date: still to confirm. Friday was suggested, not agreed.”',
  afterNote: 'An owner, an action and a date. A suggestion stays a suggestion.'
 },
 checklist: {
  source: 'Before booking a job: check the address, confirm access and ask the owner to approve the booking.',
  beforePrompt: '“Turn this note into staff instructions.”',
  before: '“Please ensure all necessary preparations are completed and the appropriate approvals obtained before proceeding.”',
  beforeNote: 'It sounds like a process. It doesn’t tell someone what to do.',
  afterPrompt: '“Write a short, numbered checklist. Use only the steps in the note. Keep the owner’s approval before the booking.”',
  after: '“1. Check the job address. 2. Confirm access with the customer. 3. Ask the owner to approve the booking.”',
  afterNote: 'Three clear steps. The approval stays with the owner.'
 }
};
const exampleIds = {source:'source',beforePrompt:'before-prompt',before:'before',beforeNote:'before-note',afterPrompt:'after-prompt',after:'after',afterNote:'after-note'};
document.querySelectorAll('[data-example]').forEach(button => button.addEventListener('click', () => {
 const example = examples[button.dataset.example]; if (!example) return;
 document.querySelectorAll('[data-example]').forEach(item => item.setAttribute('aria-pressed', String(item === button)));
 for (const [key, suffix] of Object.entries(exampleIds)) document.getElementById('example-' + suffix).textContent = example[key];
}));

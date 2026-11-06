// Shared questions and document format for both capture routes. No external dependencies.
export const QUESTIONS = [
  { id: 'CE-Q01-01', title: 'What does your business do?', hint: 'For example: “We repair garden equipment.”' },
  { id: 'CE-Q01-06', title: 'Have you used AI before?', hint: 'Tell us what you have tried, or write “not yet”.' },
  { id: 'CE-Q02-01', title: 'Who might use AI in the business?', hint: 'Roles are enough. You do not need to name everyone.' },
  { id: 'CE-Q03-01', title: 'Which tools do you use?', hint: 'Think of email, calendars, files and job records.' },
  { id: 'CE-Q04-04', title: 'What must stay out of AI?', hint: 'Name the kind of information, not its private contents.' },
  { id: 'CE-Q10-01', title: 'What work feels slow, repeated or frustrating?', hint: 'For example: replying to the same customer questions.' },
];

export const ESC = value => String(value ?? '').replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' })[c]);
export const JSON_SAFE = value => JSON.stringify(value).replace(/</g, '\\u003c').replace(/>/g, '\\u003e').replace(/&/g, '\\u0026');
export const MAX_TEXT = 12000;

export function newRecord() {
  const parts = new Intl.DateTimeFormat('en-NZ', { timeZone: 'Pacific/Auckland', year: 'numeric', month: '2-digit', day: '2-digit' }).formatToParts(new Date());
  const get = name => parts.find(p => p.type === name).value;
  return { kind: 'ce-interview-test', version: 1, id: crypto.randomUUID(), business: '', date: `${get('year')}-${get('month')}-${get('day')}`, route: 'typed',
    answers: Object.fromEntries(QUESTIONS.map(q => [q.id, { answer: '', status: 'missing', note: '', evidence: [] }])) };
}

export function validText(value, max = MAX_TEXT) {
  if (typeof value !== 'string' || value.length > max) throw new Error('A field is missing or too long.');
  return value;
}

export function validateRecord(input) {
  if (!input || input.kind !== 'ce-interview-test' || input.version !== 1) throw new Error('This is not a saved Clarity Engine test form.');
  if (!/^[a-zA-Z0-9-]{1,80}$/.test(input.id)) throw new Error('The form reference is invalid.');
  if (!/^\d{4}-\d{2}-\d{2}$/.test(input.date)) throw new Error('Choose the interview date.');
  const clean = { kind: input.kind, version: 1, id: input.id, business: validText(input.business, 160), date: input.date,
    route: ['typed', 'audio', 'example'].includes(input.route) ? input.route : 'typed', answers: {} };
  for (const q of QUESTIONS) {
    const a = input.answers?.[q.id];
    if (!a || !['answered', 'missing', 'needs_review'].includes(a.status)) throw new Error('The saved answers are incomplete.');
    const evidence = Array.isArray(a.evidence) ? a.evidence : [];
    if (evidence.length > 30) throw new Error('Too many source passages.');
    clean.answers[q.id] = { answer: validText(a.answer), status: a.status, note: validText(a.note ?? ''), evidence: evidence.map(e => ({
      quote: validText(e.quote, 3000), speaker: validText(e.speaker ?? 'Unknown speaker', 100),
      start: Number.isFinite(e.start) ? e.start : null, end: Number.isFinite(e.end) ? e.end : null,
    })) };
  }
  return clean;
}

export function validateMapping(mapping, transcript) {
  if (!mapping?.answers || !Array.isArray(transcript.segments)) throw new Error('The audio result is incomplete.');
  const keys = Object.keys(mapping.answers);
  if (keys.length !== QUESTIONS.length || keys.some(id => !QUESTIONS.some(q => q.id === id))) throw new Error('The audio result does not match these questions.');
  const out = {};
  for (const q of QUESTIONS) {
    const a = mapping.answers[q.id];
    if (!a || !['answered', 'missing', 'needs_review'].includes(a.status) || !Array.isArray(a.evidence)) throw new Error('The audio answer needs another check.');
    const answer = validText(a.answer), note = validText(a.note);
    if (!answer.trim() && a.status !== 'missing') throw new Error('An empty audio answer was marked complete.');
    if (answer.trim() && (a.status === 'missing' || !a.evidence.length)) throw new Error('An audio answer has no supporting passage.');
    if (a.status === 'needs_review' && !note.trim()) throw new Error('An uncertain answer needs an explanation.');
    if (a.evidence.length > 30) throw new Error('Too many source passages.');
    const evidence = a.evidence.map(e => {
      const segment = transcript.segments[e.segment_index];
      if (!Number.isInteger(e.segment_index) || !segment || !validText(e.quote, 3000).trim() || !segment.text.includes(e.quote)) {
        throw new Error('An audio answer refers to a passage we could not find.');
      }
      return { quote: e.quote, speaker: typeof segment.speaker === 'string' ? segment.speaker : 'Unknown speaker',
        start: Number.isFinite(segment.start) ? segment.start : null, end: Number.isFinite(segment.end) ? segment.end : null };
    });
    out[q.id] = { answer, status: a.status, note, evidence };
  }
  return out;
}

export const STYLE = `
*{box-sizing:border-box}html{color-scheme:light}body{margin:0;background:#f0f1f3;color:#1a1e23;font:16px/1.55 -apple-system,BlinkMacSystemFont,"Helvetica Neue",Arial,sans-serif;-webkit-font-smoothing:antialiased}
button,input,textarea{font:inherit}button{cursor:pointer}button:disabled{cursor:not-allowed;opacity:.55}button,a,input,textarea{touch-action:manipulation}button:focus-visible,a:focus-visible,input:focus-visible,textarea:focus-visible{outline:3px solid #466d82;outline-offset:3px}
.sheet{max-width:1060px;margin:36px auto;background:#fbfbfd;min-height:90vh;padding:42px 64px 30px}.mast{display:flex;justify-content:space-between;align-items:center;gap:24px}.brand{display:flex;align-items:center;gap:12px;font-size:20px;font-weight:600;letter-spacing:-.5px}.brand img{width:31px;height:31px;object-fit:contain}.kicker{font-size:11px;letter-spacing:.13em;text-transform:uppercase;color:#515154;font-weight:600}.rule{margin:27px 0 38px;height:1px;background:#dedeE3;position:relative}.rule:after{content:"";position:absolute;right:0;top:-3px;background:#1a1e23;width:7px;height:7px;border-radius:50%}
h1{font-size:clamp(34px,5vw,51px);line-height:1.12;letter-spacing:-1.7px;font-weight:400;margin:12px 0 18px;max-width:720px}h2{font-size:23px;line-height:1.3;font-weight:500;letter-spacing:-.5px;margin:0 0 12px}p{margin:0 0 15px}.lede{max-width:610px;color:#515154;font-size:17px;line-height:1.65}.small{font-size:13px;color:#515154}.muted{color:#515154}.test-label{border-left:2px solid #1a3340;padding-left:12px;color:#515154;font-size:13px;margin-top:24px}.meta{display:grid;grid-template-columns:1fr 190px;gap:24px;margin:30px 0 26px}.label{display:block;font-size:13px;font-weight:600;margin-bottom:7px}input[type=text],input[type=date],textarea{width:100%;border:1px solid #c5c8ce;border-radius:2px;background:#fff;padding:12px 14px;color:#1a1e23}textarea{resize:vertical;min-height:110px;overflow:hidden;line-height:1.55}textarea::placeholder{color:#777b80}.tabs{display:flex;gap:30px;border-bottom:1px solid #dedeE3;margin:34px 0 26px}.tabs button{padding:12px 0;border:0;border-bottom:2px solid transparent;background:none;color:#515154;font-weight:500}.tabs button[aria-selected=true]{border-color:#1a3340;color:#1a3340}.row{display:grid;grid-template-columns:40px 1fr;gap:20px;padding:27px 0;border-top:1px solid #dedeE3}.num{font-size:13px;color:#515154;padding-top:4px}.question{font-size:19px;line-height:1.4;font-weight:500;margin:0 0 7px;display:block;letter-spacing:-.2px}.hint{font-size:13px;color:#515154;margin-bottom:13px}.actions{display:flex;flex-wrap:wrap;gap:12px;margin-top:27px;align-items:center}.primary{padding:12px 21px;border:1px solid #1a3340;background:#1a3340;color:white;border-radius:2px;font-weight:500}.secondary{padding:12px 18px;border:1px solid #bfc4cb;background:transparent;border-radius:2px;color:#1a1e23}.link-button{border:0;background:none;text-decoration:underline;text-underline-offset:4px;padding:10px 0;font-size:13px;color:#515154}.status{font-size:13px;color:#1a3340;margin-top:15px;min-height:20px}.status.error{color:#9d3021}.footer{border-top:1px solid #dedeE3;margin-top:36px;padding-top:18px;display:flex;justify-content:space-between;gap:20px;font-size:11px;color:#515154}.audio-area{padding:20px 0 8px}.upload{display:block;border:1px dashed #a8b5bf;padding:26px 24px;margin:18px 0;background:#edf5fa}.upload input{display:block;width:100%;margin-top:12px;font-size:14px}.check{display:flex;align-items:flex-start;gap:10px;font-size:14px}.check input{margin-top:5px;flex-shrink:0}.flow{display:flex;gap:24px;font-size:12px;color:#515154;margin:25px 0;flex-wrap:wrap}.flow span{border-top:1px solid #a8b5bf;padding-top:9px;min-width:100px}.flow b{font-weight:500;color:#1a3340;margin-right:8px}.evidence{font-size:12px;margin:12px 0;color:#515154}.evidence p{margin:8px 0;white-space:pre-wrap}.review-row{grid-template-columns:40px minmax(0,1.05fr) minmax(0,1fr);gap:25px}.original{white-space:pre-wrap;overflow-wrap:anywhere;margin:15px 0 0;font-size:15px}.review-note{font-size:13px;font-weight:500;display:block;margin-bottom:8px}.review-row textarea{min-height:130px}.flag{font-size:12px;color:#8b392b;display:block;margin-top:10px}.note-print{display:none;white-space:pre-wrap;overflow-wrap:anywhere}.ack{border-top:1px solid #dedeE3;padding-top:25px;margin-top:12px}.ack input[type=text]{max-width:400px;margin:9px 0 16px}.review-heading{display:flex;justify-content:space-between;align-items:flex-end;border-top:1px solid #dedeE3;margin:27px 0 0;padding:16px 0;font-size:11px;color:#515154}.business-name{font-size:22px;font-weight:500;letter-spacing:-.4px;overflow-wrap:anywhere}.saved-meta{font-size:13px;color:#515154;margin:12px 0 25px}.callout{padding:16px 20px;background:#edf5fa;border-left:2px solid #1a3340;margin-top:20px;font-size:14px}.hide,[hidden]{display:none!important}
@media(max-width:700px){.sheet{margin:0;padding:28px 24px}.mast{gap:12px}.brand{font-size:17px}.mast .kicker{max-width:90px;text-align:right;font-size:10px}.rule{margin:22px 0 30px}.meta{grid-template-columns:1fr}.row{grid-template-columns:24px 1fr;gap:12px}.review-row{grid-template-columns:24px 1fr;gap:12px}.review-notes{grid-column:2}.review-heading span:last-child{display:none}.tabs{gap:25px}.footer{flex-direction:column;gap:5px}h1{letter-spacing:-1px}.actions button{flex-grow:1}}
@media print{@page{size:A4;margin:16mm}body{background:white;font-size:10pt}.sheet{margin:0;padding:0;max-width:none;min-height:0}.no-print,.actions,.status{display:none!important}.mast .brand{font-size:15pt}.brand img{width:24px;height:24px}h1{font-size:28pt}.lede{font-size:10pt}.review-row{grid-template-columns:20px 1.05fr 1fr;gap:18px;break-inside:avoid;padding:18px 0}.question{font-size:12pt}.original{font-size:10pt}.review-notes textarea{display:none}.note-print{display:block;border-left:1px solid #c5c8ce;padding-left:12px;min-height:28mm}.ack{break-inside:avoid}.ack input[type=text]{border:0;padding:0}.footer{font-size:8pt}.rule{margin:16px 0 24px}.row{break-inside:avoid}}
`;

export function reviewRuntime() {
  const record = JSON.parse(document.getElementById('ce-review-data').textContent);
  const status = document.getElementById('save-status');
  let dirty = false;
  const grow = el => { el.style.height = 'auto'; el.style.height = Math.max(110, el.scrollHeight + 2) + 'px'; };
  const invalidate = () => { dirty = true; record.acknowledgedAt = ''; document.getElementById('acknowledge').checked = false; status.textContent = 'Changes are ready to save.'; };
  document.querySelectorAll('[data-note]').forEach(el => {
    grow(el);
    el.addEventListener('input', () => { record.notes[el.dataset.note] = el.value; el.parentElement.querySelector('.note-print').textContent = el.value || 'No changes noted.'; invalidate(); grow(el); });
  });
  document.getElementById('reviewer').addEventListener('input', e => { record.reviewer = e.target.value; invalidate(); });
  document.getElementById('acknowledge').addEventListener('change', e => {
    if (e.target.checked && !record.reviewer.trim()) { e.target.checked = false; status.textContent = 'Add your name before confirming that you have checked this.'; document.getElementById('reviewer').focus(); return; }
    record.acknowledgedAt = e.target.checked ? new Date().toISOString() : ''; dirty = true; status.textContent = 'Ready to save and return.';
  });
  document.getElementById('save-review').addEventListener('click', () => {
    record.savedAt = new Date().toISOString();
    const clone = document.documentElement.cloneNode(true);
    clone.querySelector('#ce-review-data').textContent = JSON.stringify(record).replace(/</g, '\\u003c').replace(/>/g, '\\u003e').replace(/&/g, '\\u0026');
    clone.querySelectorAll('[data-note]').forEach(el => { el.textContent = record.notes[el.dataset.note] || ''; });
    clone.querySelector('#reviewer').setAttribute('value', record.reviewer || '');
    const checkbox = clone.querySelector('#acknowledge');
    if (record.acknowledgedAt) checkbox.setAttribute('checked', ''); else checkbox.removeAttribute('checked');
    clone.querySelector('#save-status').textContent = 'Saved copy. You can add further notes and save again.';
    const html = '<!DOCTYPE html>\n' + clone.outerHTML;
    const url = URL.createObjectURL(new Blob([html], { type: 'text/html' }));
    const a = document.createElement('a'); a.href = url; a.download = 'Clarity-Engine-' + (record.business || 'business').replace(/[^a-z0-9]+/gi, '-').slice(0,60) + '-review.html'; a.click(); setTimeout(() => URL.revokeObjectURL(url), 1500);
    dirty = false; status.textContent = 'A saved file has been downloaded. Return that file to Brad.';
  });
  document.getElementById('print-review').addEventListener('click', () => window.print());
  window.addEventListener('beforeunload', event => { if (dirty) { event.preventDefault(); event.returnValue = ''; } });
}

export function renderReview(input, logo) {
  const data = validateRecord(input);
  // This customer copy deliberately excludes the transcript and facilitator evidence.
  const record = { kind: 'ce-client-review', version: 1, id: data.id, business: data.business, date: data.date,
    answers: Object.fromEntries(QUESTIONS.map(q => [q.id, { answer: data.answers[q.id].answer, status: data.answers[q.id].status, note: data.answers[q.id].note }])),
    notes: Object.fromEntries(QUESTIONS.map(q => [q.id, ''])), reviewer: '', acknowledgedAt: '', savedAt: '' };
  const rows = QUESTIONS.map((q, i) => {
    const a = record.answers[q.id];
    return `<section class="row review-row"><div class="num">${String(i+1).padStart(2,'0')}</div><div><h2 class="question">${ESC(q.title)}</h2><p class="original" data-original="${q.id}">${ESC(a.answer || 'No answer collected yet.')}</p>${a.status === 'needs_review' ? `<span class="flag">Please check: ${ESC(a.note || 'The answer was unclear.')}</span>` : ''}</div><div class="review-notes"><label class="review-note" for="note-${q.id}">Your correction or addition</label><textarea id="note-${q.id}" data-note="${q.id}" maxlength="12000" placeholder="Add a note here, if needed."></textarea><p class="note-print">No changes noted.</p></div></section>`;
  }).join('');
  return `<!DOCTYPE html><html lang="en-NZ"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="referrer" content="no-referrer"><title>Clarity Engine | ${ESC(data.business || 'Business')} review</title><style>${STYLE}</style></head><body><main class="sheet"><header class="mast"><div class="brand"><img src="${logo}" alt="">Clarity Engine</div><span class="kicker">Business interview</span></header><div class="rule"></div><span class="kicker">Your answers, for review</span><h1>Have we understood<br>your business?</h1><p class="lede">Read each answer and add a note beside anything you want to correct or explain. Your original answers stay in place.</p><p class="test-label">Short test version · Six questions</p><div class="saved-meta"><span class="business-name">${ESC(data.business || 'Your business')}</span><br>Interview date: ${ESC(data.date)}</div><div class="review-heading"><span>WHAT WE COLLECTED</span><span>YOUR NOTES</span></div>${rows}<section class="ack"><h2>When you have finished</h2><p class="small">Save this document and return the downloaded file to Brad. Any notes will be checked with you before the record is updated.</p><label class="label" for="reviewer">Your name</label><input id="reviewer" type="text" maxlength="120" autocomplete="name" placeholder="Name of the person checking"><label class="check"><input id="acknowledge" type="checkbox"><span>I have checked these answers. My notes show any changes needed.</span></label><p class="small" style="margin-top:12px">This confirms your review of the answers. It does not give permission to change your tools or accounts.</p><div class="actions no-print"><button class="primary" id="save-review">Save and return</button><button class="secondary" id="print-review">Print / save PDF</button></div><p id="save-status" class="status no-print" role="status">Notes stay on this page until you save a copy.</p></section><footer class="footer"><span>Clarity Engine · Business interview · Test v0.1</span><span>Reference ${ESC(data.id.slice(0,8))}</span></footer></main><script type="application/json" id="ce-review-data">${JSON_SAFE(record)}</script><script>(${reviewRuntime.toString()})();</script></body></html>`;
}

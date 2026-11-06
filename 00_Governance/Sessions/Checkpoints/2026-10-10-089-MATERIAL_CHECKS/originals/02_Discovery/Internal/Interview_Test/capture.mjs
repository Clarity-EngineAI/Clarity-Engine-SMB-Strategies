import { readFile } from 'node:fs/promises';
import { QUESTIONS, STYLE, JSON_SAFE, newRecord, validateRecord } from './core.mjs';

function captureRuntime() {
  const saved = JSON.parse(document.getElementById('ce-data').textContent);
  const logo = document.querySelector('.brand img').src;
  let record = validateRecord(saved);
  let dirty = false, ready = false, busy = false, audio = null;
  const $ = id => document.getElementById(id);
  const message = (text, error = false) => { $('status').textContent = text; $('status').classList.toggle('error', error); };
  const resize = el => { el.style.height = 'auto'; el.style.height = Math.max(110, el.scrollHeight + 2) + 'px'; };
  const download = (html, name) => {
    const url = URL.createObjectURL(new Blob([html], { type: 'text/html' }));
    const a = document.createElement('a'); a.href = url; a.download = name; a.click(); setTimeout(() => URL.revokeObjectURL(url), 1500);
  };
  const hasAnswers = () => QUESTIONS.some(q => record.answers[q.id].answer.trim());
  const render = () => {
    $('business').value = record.business; $('date').value = record.date;
    $('questions').innerHTML = QUESTIONS.map((q, i) => {
      const a = record.answers[q.id];
      return `<section class="row"><span class="num">${String(i+1).padStart(2,'0')}</span><div><label class="question" for="${q.id}">${ESC(q.title)}</label><p class="hint">${ESC(q.hint)}</p><textarea id="${q.id}" data-answer="${q.id}" maxlength="12000" placeholder="Type your answer here." ${record.route === 'audio' ? 'readonly' : ''}>${ESC(a.answer)}</textarea>${record.route === 'audio' ? '' : `<button class="link-button" data-unknown="${q.id}" type="button">I don’t know yet</button>`}${a.status === 'needs_review' ? `<span class="flag">Needs checking: ${ESC(a.note)}</span>` : ''}${a.evidence.length ? `<details class="evidence"><summary>Check the recording evidence</summary>${a.evidence.map(e => `<p>${e.start === null ? 'Time unavailable' : Math.floor(e.start/60)+':'+String(Math.floor(e.start%60)).padStart(2,'0')} · ${ESC(e.speaker)}<br>${ESC(e.quote)}</p>`).join('')}</details>` : ''}</div></section>`;
    }).join('');
    document.querySelectorAll('[data-answer]').forEach(el => {
      resize(el);
      el.addEventListener('input', () => { const a = record.answers[el.dataset.answer]; a.answer = el.value; a.status = el.value.trim() ? 'answered' : 'missing'; a.note = ''; dirty = true; resize(el); message('Changes are ready to save.'); });
    });
    document.querySelectorAll('[data-unknown]').forEach(el => {
      el.disabled = !!record.answers[el.dataset.unknown].answer.trim();
      el.addEventListener('click', () => { record.answers[el.dataset.unknown].answer = 'I don’t know yet'; record.answers[el.dataset.unknown].status = 'answered'; dirty = true; render(); });
    });
    $('audio-check').hidden = record.route !== 'audio'; $('checked-audio').checked = false;
  };
  $('business').addEventListener('input', e => { record.business = e.target.value; dirty = true; });
  $('date').addEventListener('input', e => { record.date = e.target.value; dirty = true; });
  $('typed-tab').addEventListener('click', () => { $('typed-tab').setAttribute('aria-selected','true'); $('audio-tab').setAttribute('aria-selected','false'); $('audio-panel').hidden = true; $('questions').hidden = false; });
  $('audio-tab').addEventListener('click', () => { $('audio-tab').setAttribute('aria-selected','true'); $('typed-tab').setAttribute('aria-selected','false'); $('audio-panel').hidden = false; $('questions').hidden = !hasAnswers(); });
  $('audio-file').addEventListener('change', e => { audio = e.target.files[0] || null; updateAudioButton(); });
  $('audio-permission').addEventListener('change', updateAudioButton);
  function updateAudioButton() { $('process-audio').disabled = !ready || !audio || !$('audio-permission').checked || busy; }
  $('process-audio').addEventListener('click', async () => {
    if (!ready || !audio || !$('audio-permission').checked || busy) return;
    if (hasAnswers()) { message('Save this interview first. Open a fresh test before extracting another recording; existing answers will not be replaced.', true); return; }
    if (audio.size > 24 * 1024 * 1024) { message('Use a recording smaller than 24 MB for this short test.', true); return; }
    const initialId = record.id, initialAnswers = JSON.stringify(record.answers);
    busy = true; updateAudioButton();
    document.querySelectorAll('[data-answer], [data-unknown], #example, #open-draft, #create-review, #save-draft').forEach(el => { el.disabled = true; });
    message('Reading the recording and matching answers to the six questions…');
    try {
      const token = document.querySelector('meta[name="ce-token"]')?.content;
      if (!token) throw new Error('Open the local test to process a recording.');
      const response = await fetch('/api/audio', { method: 'POST', headers: { 'Content-Type': 'application/octet-stream', 'X-CE-Token': token, 'X-CE-Permission': 'agreed', 'X-CE-Filename': encodeURIComponent(audio.name) }, body: audio });
      const result = await response.json();
      if (!response.ok) throw new Error(result.error || 'The recording could not be processed.');
      if (record.id !== initialId || JSON.stringify(record.answers) !== initialAnswers) throw new Error('Answers changed during processing. The audio result has not replaced them.');
      const next = validateRecord({ ...record, route: 'audio', answers: result.answers });
      record = next; dirty = true; render(); $('questions').hidden = false;
      message('Answers are ready to check. Missing or uncertain answers stay marked.');
    } catch (error) { message(error.message || 'The recording could not be processed. Your existing answers are safe.', true); }
    finally { busy = false; updateAudioButton(); document.querySelectorAll('[data-answer], #example, #open-draft, #create-review, #save-draft').forEach(el => { el.disabled = false; }); document.querySelectorAll('[data-unknown]').forEach(el => { el.disabled = !!record.answers[el.dataset.unknown].answer.trim(); }); }
  });
  $('save-draft').addEventListener('click', () => {
    try {
      record = validateRecord(record);
      const clone = document.documentElement.cloneNode(true);
      clone.querySelector('#ce-data').textContent = JSON_SAFE(record);
      clone.querySelector('meta[name="ce-token"]')?.remove();
      clone.querySelector('#preview').removeAttribute('srcdoc');
      clone.querySelector('#preview-wrap').setAttribute('hidden', '');
      clone.querySelector('#status').textContent = 'Saved draft. You can continue typing.';
      download('<!DOCTYPE html>\n' + clone.outerHTML, 'Clarity-Engine-interview-draft.html');
      dirty = false; message('A saved draft has been downloaded. Reopen that file to continue.');
    } catch (error) { message(error.message, true); }
  });
  $('open-draft').addEventListener('change', async e => {
    const file = e.target.files[0]; if (!file) return;
    if (file.size > 8 * 1024 * 1024) { message('That file is too large to be a saved test draft.', true); return; }
    if (dirty && !window.confirm('Open a different draft? Unsaved changes on this page will be replaced.')) return;
    try {
      const parsed = new DOMParser().parseFromString(await file.text(), 'text/html');
      const data = parsed.getElementById('ce-data'); if (!data) throw new Error('Choose a saved interview draft, rather than a client review.');
      record = validateRecord(JSON.parse(data.textContent)); dirty = false; render(); message('Saved draft opened.');
    } catch (error) { message(error.message || 'The draft could not be opened.', true); }
    e.target.value = '';
  });
  $('create-review').addEventListener('click', () => {
    if (!record.business.trim()) { message('Add the business name first.', true); $('business').focus(); return; }
    if (record.route === 'audio' && !$('checked-audio').checked) { message('Check the audio answers and tick the review box first.', true); return; }
    try {
      record = validateRecord(record);
      const html = renderReview(record, logo);
      download(html, 'Clarity-Engine-' + record.business.replace(/[^a-z0-9]+/gi, '-').slice(0,60) + '-review.html');
      $('preview').srcdoc = html; $('preview-wrap').hidden = false;
      $('preview-wrap').scrollIntoView({ behavior: 'smooth', block: 'start' });
      dirty = false; message('The client review has been downloaded. Send that one file for notes.');
    } catch (error) { message(error.message || 'The review could not be created.', true); }
  });
  $('example').addEventListener('click', () => {
    if ((dirty || hasAnswers()) && !window.confirm('Replace the current test with fictional example answers? Save your draft first if you need it.')) return;
    const values = [ 'We service and repair garden equipment in Auckland.', 'Not yet. One staff member has tried ChatGPT at home.', 'The owner and our office administrator.', 'Outlook and a job spreadsheet. We need to confirm whether shared files are in Google Drive or OneDrive.', '', 'Replying to the same questions about servicing and collecting equipment.' ];
    record = newRecord(); record.business = 'Kauri Workshop · Fictional example'; record.route = 'example';
    QUESTIONS.forEach((q,i) => { record.answers[q.id] = { answer: values[i], status: i === 3 ? 'needs_review' : values[i] ? 'answered' : 'missing', note: i === 3 ? 'The file tool is not confirmed.' : '', evidence: [] }; });
    dirty = true; render(); $('questions').hidden = false; message('Fictional answers loaded. This example does not process audio.');
  });
  if (location.protocol !== 'file:' && document.querySelector('meta[name="ce-token"]')) {
    fetch('/api/health').then(r => r.json()).then(result => { ready = result.audioReady === true; $('audio-state').textContent = ready ? 'Audio processing is enabled for this session. Only upload a recording agreed for this test.' : 'Audio processing is not connected yet. You can test typing, saving and the client review now.'; updateAudioButton(); }).catch(() => { $('audio-state').textContent = 'The local audio connection is unavailable. The typed route still works.'; });
  } else $('audio-state').textContent = 'This saved form works for typing. Open the local test for audio processing.';
  window.addEventListener('beforeunload', e => { if (dirty) { e.preventDefault(); e.returnValue = ''; } });
  render();
}

export async function renderCapture(record = newRecord(), logo, token = '') {
  const core = (await readFile(new URL('./core.mjs', import.meta.url), 'utf8')).replace(/^export /gm, '').replace(/<\/script/gi, '<\\/script');
  return `<!DOCTYPE html><html lang="en-NZ"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="referrer" content="no-referrer">${token ? `<meta name="ce-token" content="${token}">` : ''}<title>Clarity Engine | Short interview test</title><style>${STYLE}#preview{width:100%;height:1100px;border:1px solid #dedeE3;background:#fff}#preview-wrap{margin-top:40px;padding-top:25px;border-top:1px solid #dedeE3}</style></head><body><main class="sheet"><header class="mast"><div class="brand"><img src="${logo}" alt="">Clarity Engine</div><span class="kicker">Interview test · 01</span></header><div class="rule"></div><span class="kicker">Getting to know your business</span><h1>A short conversation.<br>A clear record.</h1><p class="lede">Answer six questions together, or use an agreed recording. Both produce the same document for you to check and add notes.</p><p class="test-label">This is a short test, not the full business assessment. “I don’t know yet” is fine.</p><div class="flow" aria-label="Process"><span><b>01</b>Answer</span><span><b>02</b>Check</span><span><b>03</b>Add notes</span></div><div class="meta"><div><label class="label" for="business">Business name</label><input id="business" type="text" maxlength="160" placeholder="Your business name" autocomplete="organization"></div><div><label class="label" for="date">Interview date</label><input id="date" type="date"></div></div><div class="tabs" role="tablist" aria-label="How to collect answers"><button id="typed-tab" role="tab" aria-selected="true" aria-controls="questions">Type answers</button><button id="audio-tab" role="tab" aria-selected="false" aria-controls="audio-panel">Use a recording</button></div><section id="audio-panel" class="audio-area" hidden><h2>Use an interview recording</h2><p class="small">Ask the six questions below. Answers can come in any order. Check the extracted answers before making the client review.</p><label class="upload" for="audio-file">Choose a short recording<input id="audio-file" type="file" accept=".mp3,.mp4,.mpeg,.mpga,.m4a,.wav,.webm,.ogg,.flac"></label><p id="audio-state" class="small">Checking the audio connection…</p><label class="check"><input type="checkbox" id="audio-permission"><span>I have permission to send this recording to OpenAI for transcription and answer matching.</span></label><div class="actions"><button id="process-audio" class="primary" disabled>Extract answers</button></div><p class="small" style="margin-top:14px">For this test: under 24 MB. Names and unclear speech need checking.</p></section><div id="questions"></div><div id="audio-check" class="callout" hidden><label class="check"><input id="checked-audio" type="checkbox"><span>I have checked the extracted answers against the recording. Anything still unclear is marked for the client.</span></label><p class="small" style="margin:8px 0 0">Collected audio answers stay in place. Corrections go in the client review document.</p></div><div class="actions"><button id="create-review" class="primary">Create client review</button><button id="save-draft" class="secondary">Save draft</button></div><div class="actions"><button id="example" class="link-button">Try fictional answers</button><label class="link-button" for="open-draft" style="cursor:pointer">Open a saved draft</label><input id="open-draft" type="file" accept=".html" class="hide"></div><p class="small" style="margin-top:15px">Save a draft to continue later. Create the client review to download one branded file with space for correction notes.</p><p id="status" class="status" role="status" aria-live="polite"></p><section id="preview-wrap" hidden><h2>Your client review</h2><p class="small">A copy has been downloaded. Open that file in a browser, add notes, then use “Save and return”.</p><iframe id="preview" title="Client review document" sandbox="allow-scripts allow-downloads allow-modals"></iframe></section><footer class="footer"><span>Clarity Engine · Short test · v0.1 Review</span><span>Six questions · One review document</span></footer></main><script id="ce-data" type="application/json">${JSON_SAFE(validateRecord(record))}</script><script>${core}\n(${captureRuntime.toString()})();</script></body></html>`;
}

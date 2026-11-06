import assert from 'node:assert/strict';
import { test } from 'node:test';
import { Readable } from 'node:stream';
import vm from 'node:vm';
import { QUESTIONS, newRecord, renderReview, validateRecord, validateMapping, JSON_SAFE, reviewRuntime } from './core.mjs';
import { renderCapture } from './capture.mjs';
import { makeServer, answerSchema, processAudio } from './server.mjs';

const LOGO = 'data:image/png;base64,test';
function populated() {
  const record = newRecord(); record.business = 'Fictional test';
  QUESTIONS.forEach((q,i) => { record.answers[q.id] = {answer:'Answer '+(i+1),status:'answered',note:'',evidence:[]}; });
  return record;
}
const readJson = (html,id) => JSON.parse(html.match(new RegExp(`<script[^>]*id="${id}"[^>]*>([\\s\\S]*?)<\\/script>`))[1]);

test('both routes produce exactly the same client document from the same answers', () => {
  const record = populated(); const typed = renderReview(record,LOGO);
  const audio = renderReview({...record,route:'audio'},LOGO);
  assert.equal(typed,audio);
  assert.equal((typed.match(/data-original=/g)||[]).length,6);
  assert.equal((typed.match(/data-note=/g)||[]).length,6);
  assert.ok(!typed.includes('contenteditable'));
});

test('customer document excludes transcript evidence and preserves missing/unclear states', () => {
  const record = populated();
  record.answers[QUESTIONS[0].id].evidence = [{quote:'PRIVATE-TRANSCRIPT-PASSAGE',speaker:'A',start:1,end:2}];
  record.answers[QUESTIONS[3].id] = {answer:'Drive or OneDrive',status:'needs_review',note:'Tool not confirmed.',evidence:[]};
  record.answers[QUESTIONS[4].id] = {answer:'',status:'missing',note:'',evidence:[]};
  const html=renderReview(record,LOGO);
  assert.ok(!html.includes('PRIVATE-TRANSCRIPT-PASSAGE'));
  assert.ok(html.includes('Please check: Tool not confirmed.'));
  assert.ok(html.includes('No answer collected yet.'));
  assert.equal(readJson(html,'ce-review-data').answers[QUESTIONS[4].id].status,'missing');
});

test('untrusted answers cannot terminate scripts or create executable markup', async () => {
  const record=populated(); record.business='</script><img src=x onerror=alert(1)>';
  record.answers[QUESTIONS[0].id].answer='</script><script>BAD()</script> & "quotes"';
  for (const html of [renderReview(record,LOGO),await renderCapture(record,LOGO)]) {
    assert.equal((html.match(/<\/script>/gi)||[]).length,2);
    assert.ok(!html.includes('<img src=x onerror='));
    const code=html.match(/<script>([\s\S]*?)<\/script>/)[1];
    assert.doesNotThrow(()=>new vm.Script(code));
  }
  const capture=await renderCapture(record,LOGO);
  assert.deepEqual(validateRecord(readJson(capture,'ce-data')),validateRecord(record));
  assert.equal(JSON.parse(JSON_SAFE(record)).answers[QUESTIONS[0].id].answer,record.answers[QUESTIONS[0].id].answer);
});

test('mapping rejects unsupported answers, wrong question keys and fabricated evidence', () => {
  const transcript={segments:[{text:'We repair equipment.',speaker:'B',start:2,end:4}]};
  const answers=Object.fromEntries(QUESTIONS.map(q=>[q.id,{answer:'',status:'missing',note:'',evidence:[]} ]));
  answers[QUESTIONS[0].id]={answer:'We repair equipment.',status:'answered',note:'',evidence:[{segment_index:0,quote:'We repair equipment.'}]};
  const clean=validateMapping({answers},transcript);
  assert.equal(clean[QUESTIONS[0].id].evidence[0].start,2);
  assert.equal(clean[QUESTIONS[4].id].answer,'');
  assert.throws(()=>validateMapping({answers:{...answers,unknown:{}}},transcript));
  const unsupported=structuredClone(answers); unsupported[QUESTIONS[1].id]={answer:'Uses ChatGPT',status:'answered',note:'',evidence:[]};
  assert.throws(()=>validateMapping({answers:unsupported},transcript));
  const fabricated=structuredClone(answers); fabricated[QUESTIONS[0].id].evidence[0].quote='We invoice customers.';
  assert.throws(()=>validateMapping({answers:fabricated},transcript));
  const conflict=structuredClone(answers); conflict[QUESTIONS[0].id].status='needs_review'; conflict[QUESTIONS[0].id].note='Conflicting descriptions.';
  assert.equal(validateMapping({answers:conflict},transcript)[QUESTIONS[0].id].status,'needs_review');
});

test('extraction schema requires all six stable question references', () => {
  assert.deepEqual(answerSchema().properties.answers.required,QUESTIONS.map(q=>q.id));
  assert.equal(answerSchema().properties.answers.additionalProperties,false);
});

test('audio pipeline sends the documented requests and validates the returned source links (mock services)', async () => {
  const originalFetch=globalThis.fetch;
  const transcript={segments:[{text:'We repair garden equipment.',speaker:'B',start:3,end:7}]};
  const answers=Object.fromEntries(QUESTIONS.map(q=>[q.id,{answer:'',status:'missing',note:'',evidence:[]}]));
  answers[QUESTIONS[0].id]={answer:'We repair garden equipment.',status:'answered',note:'',evidence:[{segment_index:0,quote:'We repair garden equipment.'}]};
  let count=0;
  globalThis.fetch=async(url,options)=>{
    count++;
    assert.equal(options.headers.Authorization,'Bearer FAKE-TEST-KEY');
    if(count===1){assert.equal(url,'https://api.openai.com/v1/audio/transcriptions');assert.equal(options.body.get('model'),'gpt-4o-transcribe-diarize');assert.equal(options.body.get('response_format'),'diarized_json');assert.equal(options.body.get('file').size,12);return {ok:true,json:async()=>transcript};}
    assert.equal(url,'https://api.openai.com/v1/responses');
    const payload=JSON.parse(options.body);assert.equal(payload.store,false);assert.equal(payload.text.format.strict,true);assert.equal(payload.text.format.type,'json_schema');
    return {ok:true,json:async()=>({status:'completed',output:[{content:[{type:'output_text',text:JSON.stringify({answers})}]}]})};
  };
  try{const actual=await processAudio(Buffer.alloc(12),'interview.wav','FAKE-TEST-KEY');assert.equal(count,2);assert.equal(actual[QUESTIONS[0].id].evidence[0].speaker,'B');assert.equal(actual[QUESTIONS[4].id].status,'missing');}finally{globalThis.fetch=originalFetch;}
});

test('audio transport failure returns a clear error without substituting an answer', async () => {
  const originalFetch=globalThis.fetch; globalThis.fetch=async()=>{throw new Error('Network test failure');};
  try{await assert.rejects(processAudio(Buffer.alloc(12),'interview.wav','FAKE-TEST-KEY'),/could not be reached/);}finally{globalThis.fetch=originalFetch;}
});

test('correction notes leave originals intact and later edits reset confirmation', () => {
  // Executes the real review event handlers against a minimal DOM adapter; not a browser/layout trial.
  const initial=readJson(renderReview(populated(),LOGO),'ce-review-data');
  const original=JSON.stringify(initial.answers);
  const makeElement=(extra={})=>({value:'',textContent:'',checked:false,style:{},scrollHeight:100,events:{},addEventListener(type,fn){this.events[type]=fn;},focus(){},...extra});
  const fields=Object.fromEntries(['save-status','reviewer','acknowledge','save-review','print-review'].map(id=>[id,makeElement()]));
  fields['ce-review-data']=makeElement({textContent:JSON.stringify(initial)});
  const notes=QUESTIONS.map(q=>{const printed=makeElement();return makeElement({dataset:{note:q.id},parentElement:{querySelector(){return printed;}}});});
  let cloned;
  const clone={querySelector(selector){return cloned[selector];},querySelectorAll(){return notes;},get outerHTML(){return 'SAVED';}};
  const document={getElementById(id){return fields[id];},querySelectorAll(){return notes;},documentElement:{cloneNode(){cloned={ '#ce-review-data':makeElement(), '#reviewer':makeElement({setAttribute(){}}), '#acknowledge':makeElement({setAttribute(){},removeAttribute(){}}), '#save-status':makeElement() }; return clone;}},createElement(){return {click(){}};}};
  const window={addEventListener(){},print(){}};
  const context={document,window,Date,JSON,Math,Blob,URL:{createObjectURL(){return 'blob:test';},revokeObjectURL(){}},setTimeout(){}};
  vm.runInNewContext(`(${reviewRuntime.toString()})();`,context);
  notes[0].value='Please add mower sharpening.'; notes[0].events.input();
  fields.reviewer.value='Test reviewer'; fields.reviewer.events.input({target:fields.reviewer});
  fields.acknowledge.checked=true; fields.acknowledge.events.change({target:fields.acknowledge});
  fields['save-review'].events.click();
  const saved=JSON.parse(cloned['#ce-review-data'].textContent);
  assert.equal(JSON.stringify(saved.answers),original);
  assert.equal(saved.notes[QUESTIONS[0].id],'Please add mower sharpening.');
  assert.ok(saved.acknowledgedAt);
  notes[1].value='One more change.'; notes[1].events.input();
  assert.equal(fields.acknowledge.checked,false);
  fields['save-review'].events.click();
  assert.equal(JSON.parse(cloned['#ce-review-data'].textContent).acknowledgedAt,'');
});

async function dispatch(server,{method='GET',url='/',headers={},body=Buffer.alloc(0)}={}) {
  const req=Readable.from([body]); req.method=method; req.url=url; req.headers={host:'127.0.0.1:4318',...headers};
  return await new Promise(resolve=>{const res={status:200,headers:{},headersSent:false,setHeader(k,v){this.headers[k]=v;},writeHead(status,headers){this.status=status;this.headers={...this.headers,...headers};this.headersSent=true;},end(body=''){resolve({status:this.status,body:String(body),headers:this.headers});}};server.emit('request',req,res);});
}

test('local upload handler enforces authority, file limits and preserves the six-question result', async () => {
  let calls=0;
  const result=populated().answers;
  const {server,token}=await makeServer({logo:LOGO,enabled:true,key:'FAKE-TEST-KEY',processor:async(bytes,name,key)=>{calls++;assert.equal(name,'interview.wav');assert.equal(key,'FAKE-TEST-KEY');assert.equal(bytes.length,12);return result;}});
  const headers={'x-ce-token':token,origin:'http://127.0.0.1:4318','x-ce-permission':'agreed','content-type':'application/octet-stream','x-ce-filename':'test.wav','content-length':'12'};
  const good={method:'POST',url:'/api/audio',headers,body:Buffer.alloc(12)};
  assert.equal((await dispatch(server,{...good,headers:{...headers,'x-ce-token':'bad'}})).status,403);
  assert.equal((await dispatch(server,{...good,headers:{...headers,origin:'http://evil.invalid'}})).status,403);
  assert.equal((await dispatch(server,{...good,headers:{...headers,'x-ce-permission':'no'}})).status,403);
  assert.equal((await dispatch(server,{...good,headers:{...headers,'content-length':String(25*1024*1024)}})).status,413);
  assert.equal((await dispatch(server,{...good,headers:{...headers,'x-ce-filename':'test.html'}})).status,415);
  assert.equal(calls,0);
  const response=await dispatch(server,good); assert.equal(response.status,200); assert.deepEqual(JSON.parse(response.body).answers,result); assert.equal(calls,1);
  assert.equal((await dispatch(server,good)).status,429);
  assert.equal((await dispatch(server,{headers:{host:'evil.invalid'}})).status,403);
  server.close();
});

test('unconfigured audio is explicit; it never silently substitutes example answers', async () => {
  const {server,token}=await makeServer({logo:LOGO});
  assert.equal(JSON.parse((await dispatch(server,{url:'/api/health'})).body).audioReady,false);
  const response=await dispatch(server,{method:'POST',url:'/api/audio',headers:{'x-ce-token':token,origin:'http://127.0.0.1:4318','x-ce-permission':'agreed'}});
  assert.equal(response.status,503); assert.ok(JSON.parse(response.body).error.includes('not connected'));
  server.close();
});

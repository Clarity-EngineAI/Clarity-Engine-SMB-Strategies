"""Whole-schema and focused behavioural probes against new neutral records only."""
import sys,json,copy,time,threading,tempfile,hashlib,statistics,io,zipfile
from pathlib import Path
ROOT=Path(__file__).resolve().parents[4];SRC=ROOT/'02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1';sys.path.insert(0,str(SRC))
import server,model,test_app as h,outputs,instruction_templates as it
HERE=Path(__file__).resolve().parents[1];E=HERE/'local-evidence';results={};checks=[]
def note(id,observed,**kw):checks.append(dict(id=id,observed=observed,**kw))
with tempfile.TemporaryDirectory(prefix='ce-s241-isolated-') as td:
 http=server.make_server(Path(td)/'record.sqlite3',0);thread=threading.Thread(target=http.serve_forever,daemon=True);thread.start();app=http.app
 try:
  app.store.set('terms',h.TERMS);admin=h.Client(app.origin,app.admin_key)
  rec=h.fixture();assert admin.save(rec)[0]==200
  schema=copy.deepcopy(model.FIELDS);(HERE/'FIELD_INVENTORY.json').write_text(json.dumps(schema,ensure_ascii=False,indent=2)+'\n')
  # Every schema question: exact model validation of every state and every option.
  cases=[]
  for f in schema:
   tested=0
   vals=[[x] for x in f.get('options',[])] if f['type']=='multi' else f.get('options',['Neutral Kāpiti “answer” & <literal>\nSecond line'])
   for val in vals:
    for state in model.STATES:
     value=val if not(f['id'].startswith('consent.') and f['id']!='consent.restrictions' and state!='answered') else [] if f['type']=='multi' else ''
     candidate=model.new_record();candidate['answers'][f['id']]=h.answer(value,state)
     clean=model.validate(candidate);assert clean['answers'][f['id']]==candidate['answers'][f['id']];tested+=1
   cases.append(dict(id=f['id'],state_option_validation_cases=tested,result='PASS'))
  (HERE/'FIELD_CHECKS.json').write_text(json.dumps(cases,indent=2)+'\n')
  # Aggregate all admin-visible fields and all staff fields through HTTP save/reopen.
  for role in ['admin','staff']:
   c=admin
   if role=='staff':
    code,assign,_=admin.request('/api/assign',dict(role='staff',name='Neutral full staff',fields=[f['id'] for f in schema if f['id'].startswith('staff.')],shared_fields=[],workflow_ids=[],terms=h.TERMS));assert code==200
    c=h.Client(app.origin,assign['url'].split('key=')[1]);r=c.record();r['answers']=copy.deepcopy(rec['answers']);r['answers']={k:v for k,v in r['answers'].items() if k.startswith('consent.')};assert c.save(r)[0]==200
   visible={f['id'] for f in c.request('/api/session')[1]['fields']}
   for state in model.STATES:
    r=c.record();expected={}
    for f in schema:
     if f['id'] not in visible or f['id'].startswith('consent.'):continue
     value=[f['options'][0]] if f['type']=='multi' else f['options'][0] if f['type']=='select' else f['id']+': Kāpiti “quoted” & <literal>\nSecond line'
     r['answers'][f['id']]=h.answer(value,state);expected[f['id']]=r['answers'][f['id']]
    code,saved,_=c.save(r);assert code==200,(role,state,saved)
    reopened=c.record();assert all(reopened['answers'][k]==v for k,v in expected.items())
    note('roundtrip-'+role+'-'+state,'PASS',fields=len(expected),revision=reopened['revision'])
  # Clean source for targeted probes.
  r=h.fixture();assert admin.save(r,admin.record()['revision'])[0]==200
  for state in ['unknown','declined','deferred','conflict']:
   r=admin.record();r['answers']['consent.restrictions']=h.answer('',state);assert admin.save(r)[0]==200
   code,report,_=admin.request('/api/report');assert code==200
   code2,_,_=admin.request('/api/diagram?format=text');assert code2==200
   note('managed-limits-'+state,'report and diagram prepared',http=[code,code2])
  r=admin.record();r['answers'].pop('consent.restrictions');r['answers']['ai.personal']=h.answer('No');r['answers']['ai.tried']=h.answer('INACTIVE-DETAIL-S241');assert admin.save(r)[0]==200
  assert 'ai.tried' not in app.permitted(admin.record())['answers']
  code,assigned,_=admin.request('/api/assign',dict(role='staff',name='Neutral inactive source probe',fields=['staff.role'],shared_fields=['ai.tried'],sharing='Yes',workflow_ids=[],terms=h.TERMS));assert code==200
  client=h.Client(app.origin,assigned['url'].split('key=')[1]);shared=client.record()['context'];assert shared['ai.tried']['value']=='INACTIVE-DETAIL-S241'
  note('inactive-shared-context','inactive answer copied to assigned context',context=shared)
  r=admin.record();r['people'].append({'id':'handover-only','name':'Dispatch reviewer only','role':'Checks dispatch'})
  t=r['workflows'][0]['tasks'][0];t['handovers'].append({'id':'handover-only-use','recipient':'handover-only','receives':'Checklist','next':'Check dispatch'});t['contributions'][0]['continues']='handover-only';assert admin.save(r)[0]==200
  code,a2,_=admin.request('/api/assign',dict(role='owner',name='Neutral output probe',fields=['business.name'],shared_fields=[],sharing='Yes',workflow_ids=['workflow-main'],terms=h.TERMS));assert code==200
  c2=h.Client(app.origin,a2['url'].split('key=')[1]);cr=c2.record();cr['answers']={k:v for k,v in rec['answers'].items() if k.startswith('consent.')};assert c2.save(cr)[0]==200
  assert admin.request('/api/download-control',dict(id=a2['id'],enabled=True,workflows=['workflow-main']))[0]==200
  filtered=app.filtered_diagram(app.store.assignment(a2['id']),['workflow-main'])
  assert 'handover-only' not in [p['id'] for p in filtered['people']]
  code,body,_=c2.request('/api/diagram?workflow=all&format=text');assert code==200
  z=zipfile.ZipFile(io.BytesIO(body));text='\n'.join(z.read(n).decode() for n in z.namelist() if n.endswith('.txt'));assert 'Dispatch reviewer only' not in text;assert 'handover-only' in text
  note('assigned-handover-output','recipient name omitted from permitted export',snippet=[line for line in text.splitlines() if 'handover-only' in line])
  (E/'assigned-workflow.txt').write_text(text)
  # Baseline output formats and exact timings on fresh calls, plus export bytes.
  samples={}
  for route,filename in [('/api/report','report.json'),('/api/report?format=pdf','report.pdf'),('/api/report?format=html','report.html'),('/api/diagram?format=svg','diagrams.svg'),('/api/diagram?format=pdf','diagrams.pdf'),('/api/diagram?format=png','diagrams.png'),('/api/diagram?format=text','diagrams.txt'),('/api/backup','recovery.json')]:
   t0=time.perf_counter();code,body,headers=admin.request(route);elapsed=round((time.perf_counter()-t0)*1000,2);assert code==200,(route,body)
   payload=json.dumps(body,ensure_ascii=False).encode() if isinstance(body,dict) else body
   filename=filename+'.zip' if headers.get('Content-Type','').startswith('application/zip') else filename
   (E/filename).write_bytes(payload);samples[route]=dict(ms=elapsed,bytes=len(payload),sha256=hashlib.sha256(payload).hexdigest(),mime=headers.get('Content-Type'))
  note('all-outputs','PASS',measurements=samples)
  # 12k boundary, misleading blank state, stale references and current history.
  r=admin.record();r['answers']['business.base']=h.answer('');assert admin.save(r)[0]==200
  assert admin.record()['answers']['business.base']==h.answer('');note('answered-blank','saved answered with empty value')
  r=admin.record();r['answers']['business.base']=h.answer('x'*12001);code,error,_=admin.save(r);assert code==400;note('oversize','whole save rejected',error=error)
  r=admin.record();wf=r['workflows'][0];wf['connections'][0].update(workflow='workflow-partial',to='task-all');code,error,_=admin.save(r);assert code==400;note('stale-destination','save rejected; no field location',error=error)
  before=admin.record();assert admin.save(copy.deepcopy(before))[0]==200;code,error,_=admin.save(before);assert code==409
  note('repeat-managed-save','first saved; same revision retry reported conflict',error=error)
  # Current history remains and private recovery preserves the exact current record.
  assert admin.request('/api/backup')[1]==admin.record();note('recovery-exact','PASS')
  (HERE/'AUDIT_CHECKS.json').write_text(json.dumps(dict(checks=checks,field_cases=sum(x['state_option_validation_cases'] for x in cases),field_count=len(schema)),ensure_ascii=False,indent=2)+'\n')
 finally:http.shutdown();thread.join();http.server_close();app.store.db.close()
print('Completed',len(schema),'field inventory;',sum(x['state_option_validation_cases'] for x in cases),'state/option validation cases;',len(checks),'behaviour observations.')

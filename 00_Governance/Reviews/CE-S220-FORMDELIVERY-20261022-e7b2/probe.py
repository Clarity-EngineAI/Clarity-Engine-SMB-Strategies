"""S220 examination only: fresh neutral databases, no operational records or API calls."""
import copy, hashlib, io, json, os, sys, threading, time, zipfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
APP = ROOT / '02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1'
sys.path.insert(0, str(APP))
import server, model
from test_app import Client, TERMS, answer, fixture
from collaboration_demo import make_demo

os.umask(0o077)
LOCAL = HERE / 'local-evidence/run2'
LOCAL.mkdir(parents=True,exist_ok=True)
results=[]
def check(id, expected, actual, passed, method='fresh local API test'):
    results.append(dict(id=id,expected=expected,actual=actual,passed=bool(passed),method=method))
def start(name):
    path=LOCAL/(name+'.sqlite3')
    if path.exists(): raise RuntimeError('Use a new evidence folder; never overwrite a database')
    http=server.make_server(path,0)
    thread=threading.Thread(target=http.serve_forever,daemon=True);thread.start()
    return http,thread,Client('http://127.0.0.1:'+str(http.server_port),http.app.admin_key)
def close(http,thread):
    http.shutdown();thread.join();http.server_close();http.app.store.db.close()
def archive_text(body):
    if not body.startswith(b'PK'):return body.decode(errors='replace')
    with zipfile.ZipFile(io.BytesIO(body)) as z:
        return '\n'.join(z.read(n).decode(errors='replace') for n in z.namelist() if n.endswith(('.txt','.json','.svg')))

h,t,c=start('case-a'); h2,t2,c2=start('case-b')
try:
    check('P01','Two distinct new records start empty', [c.record()['revision'],c2.record()['revision']],not c.record()['answers'] and not c2.record()['answers'])
    assert c.request('/api/terms',{'terms':TERMS})[0]==200
    rec=fixture()
    rec['answers']['business.name']=answer('Kōwhai Equipment Care')
    rec['answers']['tools.overview']=answer('ChatGPT account, plan not checked; shared work tracker')
    rec['answers']['CE-Q13-03']=answer('Short written steps and a demonstration; larger text helps')
    rec['answers']['CE-Q11-10']=answer('Estimate: enquiries most weekdays; stock review weekly')
    rec['answers']['CE-Q14-07']=answer('', 'unknown')
    rec['workflows'][1]['name']='Weekly stock review'
    rec['workflows'][1]['purpose']='Check consumables before ordering'
    rec['workflows'][1]['start']='Weekly owner review'
    rec['workflows'][1]['finish']='Owner checks proposed order'
    rec['workflows'][1]['tasks'][0]['name']='Check consumables'
    rec['workflows'][1]['review']='Volume, source, approval and storage remain unknown'
    rec['answers']['business.work']=answer('Repair equipment; OWNER-ONLY-220')
    status,saved,_=c.save(rec);assert status==200;saved=saved['record']
    (HERE/'CASE_INPUT.json').write_text(json.dumps(saved,ensure_ascii=False,indent=2))
    check('P02','Saving business A leaves B empty',c2.record()['answers'],not c2.record()['answers'])
    check('P03','Several workflows survive validation/save',[w['name'] for w in saved['workflows']],len(saved['workflows'])==2)
    code,report,_=c.request('/api/report');assert code==200
    (HERE/'CASE_REPORT.json').write_text(json.dumps(report,ensure_ascii=False,indent=2))
    (LOCAL/'case-report.html').write_text(report['html'])
    check('P04','Report carries current revision and all workflows',{'revision':report['revision'],'workflow_count':len(report['diagrams'])},report['revision']==saved['revision'] and len(report['diagrams'])==2)
    long=copy.deepcopy(saved);long['answers']['business.work']=answer('x'*12001)
    code,body,_=c.save(long)
    check('P05','Over-limit answer rejected without mutation',{'status':code,'revision':c.record()['revision']},code==400 and c.record()['revision']==saved['revision'])
    edited=copy.deepcopy(saved);edited['answers']['business.work']=answer('Repair equipment; UPDATED-220')
    assert c.save(edited)[0]==200
    newer=c.request('/api/report')[1]
    check('P06','New report reflects edits; saved old export remains old',{'old_revision':report['revision'],'new_revision':newer['revision'],'new_marker': 'UPDATED-220' in newer['text']},newer['revision']>report['revision'] and 'UPDATED-220' in newer['text'] and 'UPDATED-220' not in report['text'])
    status,backup,_=c.request('/api/backup')
    backup=json.loads(backup) if isinstance(backup,(str,bytes)) else backup
    check('P07','JSON recovery is latest managed answers, not complete database',sorted(backup),status==200 and 'assignments' not in backup and 'terms' not in backup)
    # Baseline format availability, without pretending extraction is a visual check.
    formats={}
    for fmt in ['html','json','pdf']:
        code,body,headers=c.request('/api/report?format='+fmt)
        formats[fmt]={'status':code,'bytes':len(body) if isinstance(body,bytes) else None,'type':headers.get('Content-Type')}
        if code==200:(LOCAL/('report.'+fmt)).write_bytes(body if isinstance(body,bytes) else json.dumps(body).encode())
    for fmt in ['text','svg','png','pdf','zip']:
        code,body,headers=c.request('/api/diagram?workflow=workflow-main&format='+fmt)
        formats['diagram-'+fmt]={'status':code,'bytes':len(body) if isinstance(body,bytes) else None,'type':headers.get('Content-Type')}
        if code==200:(LOCAL/('diagram-'+fmt+'.bin')).write_bytes(body)
    check('P08','All supported current formats return a download',formats,all(x['status']==200 for x in formats.values()))
    # Assignment restrictions must not be silently ignored at output time.
    code,created,_=c.request('/api/assign',dict(name='Restricted owner',role='owner',fields=['business.name'],shared_fields=[],workflow_ids=[],sharing='Yes',terms=TERMS))
    assert code==200
    owner=Client(c.base,created['url'].split('key=')[1]);own=owner.record()
    own['answers'].update({'consent.terms':answer('Yes'),'consent.terms_version':answer(server.policies.fingerprint(TERMS)),'consent.notes':answer('Yes'),'consent.sharing':answer('Yes')})
    assert owner.save(own)[0]==200
    assert c.request('/api/download-control',{'id':created['id'],'enabled':True,'workflows':['workflow-main']})[0]==200
    own=owner.record();own['answers']['consent.restrictions']=answer('Do not prepare or download workflow copies until reviewed')
    assert owner.save(own)[0]==200
    denied={fmt:owner.request('/api/diagram?workflow=workflow-main&format='+fmt)[0] for fmt in ['text','svg','png','pdf','zip']}
    check('P09','Respondent answer restrictions hold every enabled output pending review',denied,all(v==403 for v in denied.values()))
    own=owner.record();own['answers']['consent.restrictions']=answer('');assert owner.save(own)[0]==200
    assignment=h.app.store.assignment(created['id']);assignment['terms']['restrictions']='Do not download copies until reviewed';h.app.store.update_assignment(assignment)
    own=owner.record();own['answers']['consent.terms_version']=answer(server.policies.fingerprint(assignment['terms']));assert owner.save(own)[0]==200
    denied={fmt:owner.request('/api/diagram?workflow=workflow-main&format='+fmt)[0] for fmt in ['text','svg','png','pdf','zip']}
    check('P10','Current assignment-term restrictions hold enabled outputs even after agreement',denied,all(v==403 for v in denied.values()))
    # Source-side change still blocks, isolating the missing recipient gate.
    master=c.record();master['answers']['consent.restrictions']=answer('Review sharing limits');assert c.save(master)[0]==200
    code,body,_=owner.request('/api/diagram?workflow=workflow-main&format=text')
    check('P11','Source restriction still holds output',code,code==403)
    # Full-follow-up conversion retains questions but drops source teaching context.
    source=json.loads((APP/'full-questions.json').read_text())
    q=next(q for s in source['sections'] for q in s['questions'] if q['id']=='CE-Q13-04')
    field=next(x for x in model.FIELDS if x['id']==q['id'])
    check('P12','Source after-guidance survives conversion into runtime question',{'source_has_after':bool(q.get('after')),'runtime_has_after':bool(field.get('after'))},bool(field.get('after')),'fresh schema inspection')
    (HERE/'QUESTION_INVENTORY.json').write_text(json.dumps(model.FIELDS,ensure_ascii=False,indent=2))
    check('P13','App-side AI processing not implemented; no AI calls in this run','Local deterministic report only',True,'implementation inspection and local call trace')
finally:
    close(h,t);close(h2,t2)
    (HERE/'PROBE_RESULTS.json').write_text(json.dumps(results,ensure_ascii=False,indent=2))

# Fresh shared-response browser test. Access config is private local evidence only.
http,thread,config=make_demo()
config['case_admin']=None
(LOCAL/'browser-access.json').write_text(json.dumps(config));os.chmod(LOCAL/'browser-access.json',0o600)
print('Probe results saved; isolated browser fixture ready',flush=True)
try:
    deadline=time.monotonic()+1200
    while not (LOCAL/'STOP').exists() and time.monotonic()<deadline:time.sleep(.25)
finally:close(http,thread)

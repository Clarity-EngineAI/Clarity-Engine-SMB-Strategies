"""Diagnostic evidence only. Never opens an existing record or changes app source."""
from pathlib import Path
import copy
import hashlib
import io
import json
import sys
import tempfile
import threading
import zipfile

ROOT = Path(__file__).resolve().parents[4]
SRC = ROOT / '02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1'
HERE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(SRC))
import model
import server
import test_app as h

checks = []
def note(finding, case, **observed):
    checks.append(dict(finding=finding, case=case, **observed))

with tempfile.TemporaryDirectory(prefix='ce-s243-neutral-') as temp:
    http = server.make_server(Path(temp) / 'neutral.sqlite3', 0)
    thread = threading.Thread(target=http.serve_forever, daemon=True)
    thread.start()
    app = http.app
    try:
        app.store.set('terms', h.TERMS)
        admin = h.Client(app.origin, app.admin_key)
        record = h.fixture()
        people = [('only-handover', 'Neutral handover reviewer'),
                  ('only-continues', 'Neutral continuation reviewer'),
                  ('only-contribution', 'Neutral contributor'),
                  ('unused-person', 'UNUSED-PERSON-S243')]
        record['people'] += [dict(id=i, name=n, role='Neutral role') for i,n in people]
        task = record['workflows'][0]['tasks'][0]
        task['handovers'].append(dict(id='s243-handover',recipient='only-handover',receives='General checklist',next='Review'))
        task['contributions'][0]['continues'] = 'only-continues'
        task['contributions'].append(dict(id='s243-contribution',person='only-contribution',kind='human',work='Check'))
        record['tools'][0]['accounts'] = [dict(id='unrelated-account',label='UNRELATED-ACCOUNT-S243',use='Unrelated account details')]
        record['tools'].append(dict(id='unused-tool',name='UNUSED-TOOL-S243'))
        record['materials'].append(dict(id='unused-material',name='UNUSED-MATERIAL-S243'))
        record['workflows'][1]['purpose'] = 'UNASSIGNED-WORKFLOW-S243'
        assert admin.save(record)[0] == 200
        seed = admin.record()
        code, assigned, _ = admin.request('/api/assign', dict(role='owner',name='Neutral export scope',fields=['business.name'],shared_fields=[],sharing='Yes',workflow_ids=['workflow-main'],terms=h.TERMS))
        assert code == 200
        owner = h.Client(app.origin, assigned['url'].split('key=')[1])
        own = owner.record()
        own['answers'] = {k:copy.deepcopy(v) for k,v in seed['answers'].items() if k.startswith('consent.')}
        assert owner.save(own)[0] == 200
        assert admin.request('/api/download-control',dict(id=assigned['id'],enabled=True,workflows=['workflow-main']))[0] == 200
        visible = owner.record()
        filtered = app.filtered_diagram(app.store.assignment(assigned['id']),['workflow-main'])
        note('F04','dependency divergence',view_people=[p['id'] for p in visible['people']],export_people=[p['id'] for p in filtered['people']])
        for fmt in ['text','svg','pdf','png']:
            code, body, headers = owner.request('/api/diagram?workflow=all&format='+fmt)
            assert code == 200, (fmt,body)
            archive = zipfile.ZipFile(io.BytesIO(body))
            written = '\n'.join(archive.read(n).decode() for n in archive.namelist() if n.endswith('.txt'))
            assert written
            (HERE/'local-evidence'/('assigned-'+fmt+'.zip')).write_bytes(body)
            present = {i:n in written for i,n in people}
            assert present == {'only-handover':False,'only-continues':False,'only-contribution':True,'unused-person':False}, present
            excluded = {m:m in written for m in ['UNUSED-TOOL-S243','UNUSED-MATERIAL-S243','UNASSIGNED-WORKFLOW-S243','UNRELATED-ACCOUNT-S243']}
            note('F04',fmt,people_names=present,markers_present=excluded,archive_files=archive.namelist(),sha256=hashlib.sha256(body).hexdigest())

        # Distinct neutral owner and staff records for ordinary answer validation.
        clients = [('managed',admin,'business.base')]
        for role, field in [('owner','business.base'),('staff','staff.role')]:
            code,a,_=admin.request('/api/assign',dict(role=role,name='Neutral '+role+' validation',fields=[field],shared_fields=[],workflow_ids=[],terms=h.TERMS))
            assert code == 200
            c=h.Client(app.origin,a['url'].split('key=')[1]);r=c.record()
            r['answers']={k:copy.deepcopy(v) for k,v in seed['answers'].items() if k.startswith('consent.')}
            assert c.save(r)[0] == 200
            clients.append((role,c,field))
        for role,c,field in clients:
            for value in ['', '   \n\t']:
                r=c.record();r['answers'][field]=h.answer(value)
                assert c.save(r)[0] == 200
                assert c.record()['answers'][field] == h.answer(value)
                note('F05',role+' answered blank',value=value,accepted=True)
            # An old mismatch must not become an unrelated-save blocker after the fix.
            r=c.record();r['answers'][field]=h.answer('')
            assert c.save(r)[0] == 200
            r=c.record()
            if role=='managed':r['review']['corrections']='Unrelated neutral correction'
            assert c.save(r)[0] == 200
            assert c.record()['answers'][field] == h.answer('')
            note('F05',role+' existing mismatch retained',accepted=True)
            for state in model.STATES:
                r=c.record();a=h.answer('Neutral Kāpiti explanation\nKept exactly',state);r['answers'][field]=a
                assert c.save(r)[0] == 200
                assert c.record()['answers'][field] == a
                note('F05',role+' state '+state,exact=True)
            for size in [11999,12000,12001]:
                # Each Python character here is one Unicode code point.
                value=('Kāpiti\n' * 2001)[:size]
                r=c.record();before=copy.deepcopy(r);r['answers'][field]=h.answer(value)
                code,result,_=c.save(r)
                assert code == (200 if size<=12000 else 400), (role,size,result)
                if code==200:assert c.record()['answers'][field]['value']==value
                else:
                    assert c.record()==before
                    assert r['answers'][field]['value']==value
                note('F11',role+' length '+str(size),http=code,error=result if code!=200 else None,exact=True)
        # Selection emptiness and repeated-row length have the same source issue.
        for field,value in [('business.areas',[]),('ai.personal','')]:
            r=admin.record();r['answers'][field]=h.answer(value)
            assert admin.save(r)[0]==200
            assert admin.record()['answers'][field]==h.answer(value)
            note('F05',field+' empty selection',accepted=True)
        r=admin.record();before=copy.deepcopy(r);r['people'][0]['role']='ā'*12001
        code,error,_=admin.save(r);assert code==400 and admin.record()==before
        note('F11','repeated person role',http=code,error=error,stored_unchanged=True)
        # Each connection kind must keep the old target until deliberate correction.
        for kind in ['next','parallel','conditional','related','return']:
            r=admin.record();before=copy.deepcopy(r)
            r['workflows'][0]['connections'][0].update(kind=kind,workflow='workflow-partial',to='task-all')
            code,error,_=admin.save(r);assert code==400 and admin.record()==before
            note('F10',kind+' incompatible destination',http=code,error=error,stored_unchanged=True)
        for case in ['improvement task mismatch','missing destination','missing parent workflow','end path with destination']:
            r=admin.record();before=copy.deepcopy(r)
            if case=='improvement task mismatch':r['improvements'][0]['workflow']='workflow-partial'
            elif case=='missing destination':r['workflows'][0]['connections'][0]['to']='missing-task'
            elif case=='missing parent workflow':r['workflows'][0]['connections'][0]['workflow']='missing-workflow'
            else:r['workflows'][0]['connections'][0]['kind']='finished'
            code,error,_=admin.save(r);assert code==400 and admin.record()==before
            note('F10',case,http=code,error=error,stored_unchanged=True)
        assert admin.request('/api/backup')[1]==admin.record()
        note('preservation','neutral current record recovery exact',exact=True)
    finally:
        http.shutdown();thread.join();http.server_close();app.store.db.close()

result=dict(task=HERE.name,kind='diagnostic, not correction acceptance',checks=checks,count=len(checks),app_source_changed=False,existing_records_opened=False,service_stopped=True,limits=['No new rendered interface, participant, native screen-reader, physical-phone, installed-copy or private-recovery check','Companion text checked in all four bundles; PDF/PNG pixels not visually reinspected','Shared-response error presentation requires acceptance testing after implementation'])
(HERE/'PROBE_RESULTS.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(dict(checks=len(checks),completed=True,account_marker=any(x.get('markers_present',{}).get('UNRELATED-ACCOUNT-S243') for x in checks))))

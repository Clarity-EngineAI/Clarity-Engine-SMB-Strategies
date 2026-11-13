"""Four authorised corrections. Temporary synthetic records; never an existing database."""
import copy,io,json,secrets,unittest,zipfile
import model,server,test_app as h
import test_collaboration as hc

class FourCorrections(unittest.TestCase):
    setUp=h.HTTPChecks.setUp
    tearDown=h.HTTPChecks.tearDown
    terms=h.HTTPChecks.terms
    seed=h.HTTPChecks.seed
    current_agreement=h.HTTPChecks.current_agreement
    def create(self,role='owner',field='business.base',graph=False):
        code,a,_=self.admin.request('/api/assign',dict(role=role,name='Neutral correction recipient',fields=[field],shared_fields=[],sharing='Yes',workflow_ids=['workflow-main'] if graph else [],terms=h.TERMS))
        self.assertEqual(code,200,a)
        c=h.Client(self.base,a['url'].split('key=')[1]);self.current_agreement(c)
        return a['id'],c
    def inject_historic(self,c,aid,field,value):
        # Store fixture simulates an earlier version, not a public validation bypass.
        a=self.http.app.store.assignment(aid) if aid else None
        r=self.http.app.store.own(a) if a else self.admin.record()
        r['answers'][field]=copy.deepcopy(value);self.http.app.store.save(r,r['revision'],a)
        return c.record()
    def clients(self):
        self.seed()
        result=[('managed','',self.admin,'business.base')]
        for role,field in [('owner','business.base'),('staff','staff.work')]:
            aid,c=self.create(role,field);result.append((role,aid,c,field))
        return result
    def test_new_blank_values_and_all_six_states(self):
        for role,aid,c,field in self.clients():
            for value in ['', ' \n\t']:
                before=c.record();r=copy.deepcopy(before);r['answers'][field]=h.answer(value)
                code,error,_=c.save(r);self.assertEqual(code,400,(role,error));self.assertEqual(error['issues'][0]['path'],['answers',field]);self.assertEqual(c.record(),before);self.assertEqual(r['answers'][field]['value'],value)
            for state in model.STATES:
                r=c.record();a=h.answer('Kāpiti explanation\nKept exactly',state);r['answers'][field]=a
                self.assertEqual(c.save(r)[0],200);self.assertEqual(c.record()['answers'][field],a)
        for field,value in [('business.priority_1',''),('ai.personal','')]:
            r=self.admin.record();r['answers'][field]=h.answer(value);self.assertEqual(self.admin.save(r)[0],400)
    def test_trusted_history_exemption_and_correction_are_same_record_only(self):
        for role,aid,c,field in self.clients():
            r=self.inject_historic(c,aid,field,h.answer(' \n'))
            old=copy.deepcopy(r['answers'][field])
            # Changing another permission answer must not strand the earlier mismatch.
            r['answers']['consent.sharing']=h.answer('No')
            self.assertEqual(c.save(r)[0],200,role);self.assertEqual(c.record()['answers'][field],old)
            if not aid:
                self.assertNotEqual(self.http.app.permitted(c.record())['answers'][field]['state'],'answered')
                r=c.record();r['review']['next']='Unrelated edit';self.assertEqual(c.save(r)[0],200)
            r=c.record();r['answers'][field]=h.answer('Corrected');self.assertEqual(c.save(r)[0],200)
            r=c.record();r['answers'][field]=old;self.assertEqual(c.save(r)[0],400)
            # A caller's invented baseline is not read by the endpoint.
            code,err,_=c.request('/api/save',dict(record={k:v for k,v in r.items() if k in model.new_record()},revision=r['revision'],baseline=r));self.assertEqual(code,400);self.assertIn('issues',err)
    def test_codepoint_boundaries_and_multiple_locations(self):
        for role,aid,c,field in self.clients():
            for size in [11999,12000,12001]:
                text=('😀ā\ne\u0301'*3000)[:size];self.assertEqual(len(text),size)
                r=c.record();before=copy.deepcopy(r);r['answers'][field]=h.answer(text)
                code,data,_=c.save(r);self.assertEqual(code,200 if size<=12000 else 400,(role,size,data))
                if code==200:self.assertEqual(c.record()['answers'][field]['value'],text)
                else:self.assertEqual(c.record(),before);self.assertEqual(r['answers'][field]['value'],text);self.assertIn('12,001',data['issues'][0]['message'])
        r=self.admin.record();r['answers']['business.base']=h.answer('x'*12001);r['people'][0]['role']='y'*12001
        code,e,_=self.admin.save(r);self.assertEqual(code,400);self.assertEqual(len(e['issues']),2);self.assertIn(['people','@person-coordinator','role'],[i['path'] for i in e['issues']])
    def test_historic_long_answer_unrelated_save_and_import_no_exemption(self):
        for role,aid,c,field in self.clients():
            value='😀ā\n'*4100;r=self.inject_historic(c,aid,field,h.answer(value));self.assertEqual(c.save(r)[0],200,role);self.assertEqual(c.record()['answers'][field]['value'],value)
            r=c.record();r['answers'][field]['value']+='!';self.assertEqual(c.save(r)[0],400)
            r=c.record();r['answers'][field]=h.answer('Shorter');self.assertEqual(c.save(r)[0],200)
        r=self.admin.record();r['answers']['business.base']=h.answer('x'*12001);before=copy.deepcopy(r)
        code,e,_=self.admin.request('/api/import',dict(record=r,revision=r['revision']));self.assertEqual(code,400);self.assertEqual(r,before);self.assertIn('issues',e)
    def test_historic_repeated_long_value_is_exempt_only_at_same_stable_item(self):
        self.seed();r=self.admin.record();long='ā'*12001;r['people'][0]['role']=long;self.http.app.store.save(r,r['revision'])
        r=self.admin.record();r['people'].reverse();r['review']['next']='Unrelated correction';self.assertEqual(self.admin.save(r)[0],200)
        self.assertEqual(next(p['role'] for p in self.admin.record()['people'] if p['id']=='person-coordinator'),long)
        r=self.admin.record();next(p for p in r['people'] if p['id']=='person-reviewer')['role']=long
        code,e,_=self.admin.save(r);self.assertEqual(code,400);self.assertEqual(e['issues'][0]['path'],['people','@person-reviewer','role'])

    def test_connections_and_improvement_have_stable_locations(self):
        self.seed()
        def rejected(edit,path):
            before=self.admin.record();r=copy.deepcopy(before);edit(r);code,e,_=self.admin.save(r);self.assertEqual(code,400,e);self.assertIn('issues',e);self.assertIn(path,[i['path'] for i in e['issues']]);self.assertEqual(self.admin.record(),before);return r
        path=['workflows','@workflow-main','connections','@connection-next','to']
        for kind in ['next','parallel','conditional','related','return']:
            rejected(lambda r:r['workflows'][0]['connections'][0].update(kind=kind,workflow='workflow-partial'),path)
        for kind in ['finished','unknown']:
            rejected(lambda r:r['workflows'][0]['connections'][0].update(kind=kind),path[:-1]+['kind'])
        for key,value in [('from','missing-task'),('workflow','missing-workflow'),('to','missing-task'),('required',['missing-task'])]:
            rejected(lambda r:r['workflows'][0]['connections'][0].update({key:value}),path[:-1]+[key])
        rejected(lambda r:r['improvements'][0].update(workflow='workflow-partial'),['improvements','@improvement-checklist','task'])
        r=rejected(lambda r:r['workflows'][0]['connections'][0].update(workflow='workflow-partial'),path)
        r['workflows'][0]['connections'][0]['to']='task-partial';self.assertEqual(self.admin.save(r)[0],200)
    def test_dependency_names_accounts_and_all_formats(self):
        self.terms();r=h.fixture();r['people'] += [dict(id='handover-only',name='Neutral handover only',role='Review'),dict(id='continues-only',name='Neutral continuation only',role='Next'),dict(id='unused-person',name='EXCLUDED-PERSON')]
        t=r['workflows'][0]['tasks'][0];t['handovers'].append(dict(id='handover-new',recipient='handover-only',receives='Checklist',next='Review'));t['contributions'][0]['continues']='continues-only'
        r['tools'][0]['accounts']=[dict(id='source-account',label='EXCLUDED-ACCOUNT')];r['tools'].append(dict(id='unused-tool',name='EXCLUDED-TOOL'));r['materials'].append(dict(id='unused-material',name='EXCLUDED-MATERIAL'));r['workflows'][1]['purpose']='EXCLUDED-WORKFLOW'
        self.assertEqual(self.admin.save(r)[0],200);aid,c=self.create(graph=True);a=self.http.app.store.assignment(aid);stored=copy.deepcopy(a)
        visible=c.record();self.assertEqual(self.http.app.workflow_subset(self.admin.record(),['workflow-main'])['revision'],self.admin.record()['revision']);self.assertEqual({p['id'] for p in visible['people']},{'person-coordinator','person-reviewer','handover-only','continues-only'});self.assertEqual(visible['tools'][0]['accounts'],[])
        self.assertEqual(self.admin.request('/api/download-control',dict(id=aid,enabled=True,workflows=['workflow-main']))[0],200)
        for fmt in ['text','svg','pdf','png']:
            code,data,_=c.request('/api/diagram?workflow=all&format='+fmt);self.assertEqual(code,200,(fmt,data));z=zipfile.ZipFile(io.BytesIO(data));text='\n'.join(z.read(n).decode() for n in z.namelist() if n.endswith('.txt'));self.assertTrue(text)
            for name in ['Neutral handover only','Neutral continuation only','Coordinator']:self.assertIn(name,text,fmt)
            for marker in ['EXCLUDED-ACCOUNT','EXCLUDED-PERSON','EXCLUDED-TOOL','EXCLUDED-MATERIAL','EXCLUDED-WORKFLOW']:self.assertNotIn(marker,text,fmt)
        self.assertEqual(self.admin.record()['tools'][0]['accounts'][0]['label'],'EXCLUDED-ACCOUNT')
        self.assertEqual(self.http.app.store.assignment(aid)['workflow_record'],stored['workflow_record'])
        r=c.record();r['tools'][0]['accounts']=[dict(id='own-account',label='Recipient-owned answer')];self.assertEqual(c.save(r)[0],200);self.assertEqual(c.record()['tools'][0]['accounts'][0]['label'],'Recipient-owned answer')
        self.assertEqual(self.admin.request('/api/download-control',dict(id=aid,enabled=False,workflows=[]))[0],200);self.assertEqual(c.request('/api/diagram?workflow=all&format=text')[0],403)
    def test_shared_owner_and_staff_historic_baselines_and_rejected_drafts(self):
        self.seed()
        for role,field in [('owner','business.base'),('staff','staff.work')]:
            aid,c=self.create(role,field);self.admin.request('/api/collab/enable',{'response':aid})
            code,joined,_=c.request('/api/collab/join',{'response':aid});self.assertEqual(code,200)
            editor=joined['editor']
            def patch(path,value):
                code,lock,_=c.request('/api/collab/lock',dict(response=aid,editor=editor,field=path));self.assertEqual(code,200,lock)
                return c.request('/api/collab/patch',dict(response=aid,editor=editor,operation=secrets.token_hex(12),changes=[dict(field=path,version=lock['version'],value=value)]))
            for value in ['', 'ā'*12001]:
                before=c.record();code,e,_=patch('answers/'+field,h.answer(value));self.assertEqual(code,400,(role,e));self.assertEqual(c.record(),before)
            self.inject_historic(c,aid,field,h.answer(''))
            self.assertEqual(patch('answers/consent.sharing',h.answer('No'))[0],200)
            self.assertEqual(c.record()['answers'][field],h.answer(''))
            self.assertEqual(patch('answers/'+field,h.answer('Corrected'))[0],200)
            self.assertEqual(patch('answers/'+field,h.answer(''))[0],400)

    def test_old_snapshot_projection_does_not_refresh_or_mutate(self):
        self.seed();code,d,_=self.admin.request('/api/assign',dict(role='owner',name='Old snapshot',fields=['business.name'],shared_fields=[],workflow_ids=['workflow-main'],sharing='Yes',terms=h.TERMS));self.assertEqual(code,200)
        a=self.http.app.store.assignment(d['id']);a['workflow_record']['tools'][0]['accounts']=[dict(id='old-account',label='OLD-EXCLUDED')];a['workflow_record']['instruction_setup']={'marker':'OLD-SETUP'};self.http.app.store.update_assignment(a);before=copy.deepcopy(a)
        c=h.Client(self.base,d['url'].split('key=')[1]);v=c.record();self.assertEqual(v['tools'][0]['accounts'],[]);self.assertNotIn('OLD-SETUP',json.dumps(v))
        r=self.admin.record();r['people'][0]['name']='NEW-SOURCE-NAME';self.assertEqual(self.admin.save(r)[0],200)
        self.assertEqual(c.record()['people'][0]['name'],before['workflow_record']['people'][0]['name']);self.assertEqual(c.record()['source_revision'],before['source_revision']);self.assertEqual(self.http.app.store.assignment(a['id']),before)
        r=self.admin.record();r['answers']['consent.sharing']=h.answer('No');self.assertEqual(self.admin.save(r)[0],200);self.assertEqual(c.record()['tools'],[])

class SharedFourCorrections(unittest.TestCase):
    setUp=hc.CollaborationChecks.setUp
    tearDown=hc.CollaborationChecks.tearDown
    terms=hc.CollaborationChecks.terms
    seed=hc.CollaborationChecks.seed
    assign=hc.CollaborationChecks.assign
    current_agreement=hc.CollaborationChecks.current_agreement
    join=hc.CollaborationChecks.join
    lock=hc.CollaborationChecks.lock
    release=hc.CollaborationChecks.release
    patch=hc.CollaborationChecks.patch
    state=hc.CollaborationChecks.state
    def test_shared_blank_long_and_reference_rejections_keep_draft_and_revision(self):
        before=self.state()['record'];field='answers/business.name'
        for value in ['', ' \n', '😀'*12001]:
            code,e=self.patch(self.client,self.c,field,h.answer(value));self.assertEqual(code,400,e);self.assertEqual(e['issues'][0]['path'],['answers','business.name']);self.assertEqual(self.state()['record'],before)
        path='workflows/@workflow-main/connections/@connection-next/workflow';code,e=self.patch(self.client,self.c,path,'missing-workflow');self.assertEqual(code,400,e);self.assertIn('issues',e);self.assertEqual(self.state()['record'],before)
    def test_shared_historic_values_survive_other_fields_then_cannot_reappear(self):
        a=self.http.app.store.assignment(self.response);r=self.http.app.store.own(a);r['answers']['business.name']=h.answer('');r['answers']['business.work']=h.answer('ā'*12001);self.http.app.store.save(r,r['revision'],a)
        self.assertEqual(self.patch(self.client,self.c,'answers/ai.business',h.answer('No'))[0],200)
        saved=self.state()['record'];self.assertEqual(saved['answers']['business.name'],h.answer(''));self.assertEqual(len(saved['answers']['business.work']['value']),12001)
        self.assertEqual(self.patch(self.client,self.c,'answers/business.name',h.answer('Corrected'))[0],200)
        self.assertEqual(self.patch(self.client,self.c,'answers/business.name',h.answer(''))[0],400)
        # Legacy whole-record route uses its own persisted baseline and retains exact incoming conflict.
        r=self.state()['record'];code,e,_=self.client.save(r);self.assertEqual(code,409,e)

if __name__=='__main__':unittest.main()

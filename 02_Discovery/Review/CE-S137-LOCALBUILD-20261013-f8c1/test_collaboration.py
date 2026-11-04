"""Synthetic response checks; no real records or external services."""
import http.client, secrets, threading, time, unittest
from urllib.parse import urlencode
import server
import test_app as existing
from test_app import Client, TERMS, answer

class CollaborationChecks(unittest.TestCase):
    tearDown=existing.HTTPChecks.tearDown
    terms=existing.HTTPChecks.terms
    seed=existing.HTTPChecks.seed
    assign=existing.HTTPChecks.assign
    current_agreement=existing.HTTPChecks.current_agreement
    def setUp(self):
        existing.HTTPChecks.setUp(self);self.seed()
        code, created, _=self.admin.request('/api/assign',dict(name='Invited client',role='owner',fields=['business.name','business.work','business.areas','work.sales','ai.business','ai.business.detail'],workflow_ids=['workflow-main'],shared_fields=[],sharing='Yes',terms=TERMS))
        self.assertEqual(code,200,created);self.response=created['id'];self.key=created['url'].split('key=')[1];self.client=Client(self.base,self.key);self.current_agreement(self.client)
        self.assertEqual(self.admin.request('/api/collab/enable',{'response':self.response})[0],200)
        self.a=self.join(self.admin);self.c=self.join(self.client)
    def join(self,c):
        code,data,_=c.request('/api/collab/join',{'response':self.response});self.assertEqual(code,200,data);return data['editor']
    def lock(self,c,e,f):return c.request('/api/collab/lock',dict(response=self.response,editor=e,field=f))[:2]
    def release(self,c,e,f):return c.request('/api/collab/release',dict(response=self.response,editor=e,field=f))[:2]
    def patch(self,c,e,f,v,version=None,operation=None,**extra):
        if version is None:
            code,lock=self.lock(c,e,f);self.assertEqual(code,200,lock);version=lock['version']
        return c.request('/api/collab/patch',dict(response=self.response,editor=e,operation=operation or secrets.token_hex(12),changes=[dict(field=f,version=version,value=v,**extra)]))[:2]
    def state(self,c=None):
        code,data,_=(c or self.admin).request('/api/collab/state?response='+self.response);self.assertEqual(code,200,data);return data
    def test_access_link_selects_response_without_changing_permissions(self):
        def access(key, response=None):
            query={'key':key}
            if response is not None:query['response']=response
            conn=http.client.HTTPConnection('127.0.0.1',self.http.server_port)
            try:
                conn.request('GET','/access?'+urlencode(query));reply=conn.getresponse()
                result=reply.status,dict(reply.getheaders());reply.read();return result
            finally:conn.close()
        code,headers=access(self.http.app.admin_key,self.response)
        self.assertEqual(code,303);self.assertEqual(headers['Location'],'/?response='+self.response)
        self.assertNotIn(self.http.app.admin_key,headers['Location'])
        self.assertIn('HttpOnly; SameSite=Strict',headers['Set-Cookie'])
        self.assertEqual(access(self.http.app.admin_key)[1]['Location'],'/')
        self.assertEqual(access('invalid',self.response)[0],403)
        for response in ['https://example.org','//example.org','missing','x\r\nLocation: https://example.org']:
            with self.subTest(response=response):self.assertEqual(access(self.http.app.admin_key,response)[0],403)
        other_id,other,_=self.assign()
        self.assertEqual(access(self.key,other_id)[0],403)
        self.assertEqual(access(self.key,self.response)[1]['Location'],'/?response='+self.response)
        self.assertEqual(self.client.request('/api/session')[1]['role'],'owner')
        # A selected route must not bypass a later client withdrawal of sharing.
        self.patch(self.client,self.c,'answers/consent.sharing',answer('No'))
        self.assertEqual(access(self.http.app.admin_key,self.response)[0],303)
        self.assertEqual(self.admin.request('/api/collab/join',{'response':self.response})[0],403)
        self.admin.request('/api/revoke',{'id':self.response})
        self.assertEqual(access(self.http.app.admin_key,self.response)[0],403)
    def test_meeting_instructions_offer_two_links_and_separate_sign_ins(self):
        from collaboration_demo import opening_instructions
        text=opening_instructions(dict(admin='BRAD-ACCESS',client='CLIENT-ACCESS',folder='MEETING-FOLDER'))
        for phrase in ['Brad access link: helping with this response','Client access link: your response','normal window','private window','separate browser profiles','same client response','managed business record stays separate','only on the computer running the form']:
            self.assertIn(phrase,text)
        self.assertEqual(text.count('BRAD-ACCESS'),1);self.assertEqual(text.count('CLIENT-ACCESS'),1)
        self.assertNotIn('Then open',text)
    def test_different_fields_and_managed_separation(self):
        self.assertEqual(self.patch(self.admin,self.a,'answers/business.name',answer('Client wording'))[0],200)
        self.assertEqual(self.patch(self.client,self.c,'answers/business.work',answer('Client detail'))[0],200)
        saved=self.state()['record'];self.assertEqual(saved['answers']['business.name'],answer('Client wording'));self.assertEqual(saved['answers']['business.work'],answer('Client detail'))
        self.assertEqual(self.state(self.client)['record'],saved);self.assertEqual(self.admin.record()['answers']['business.name']['value'],'Sample Service Workshop')
    def test_contention_release_heartbeat_expiry(self):
        f='answers/business.name';self.assertEqual(self.lock(self.admin,self.a,f)[0],200);self.assertEqual(self.lock(self.client,self.c,f)[0],409)
        code,data,_=self.admin.request('/api/collab/heartbeat',dict(response=self.response,editor=self.a));self.assertEqual(code,200,data);self.assertEqual(data['locks'][0]['label'],'Brad (admin access)')
        self.release(self.admin,self.a,f);self.assertEqual(self.lock(self.client,self.c,f)[0],200)
        with self.http.app.store.db:self.http.app.store.db.execute('UPDATE field_locks SET expires=?',(time.time()-1,))
        self.assertEqual(self.lock(self.admin,self.a,f)[0],200);self.assertEqual(self.patch(self.client,self.c,f,answer('Expired'),version=0)[0],409)
    def test_stale_save_retention_and_reviewed_recovery(self):
        f='answers/business.work';self.assertEqual(self.patch(self.client,self.c,f,answer('First'))[0],200);self.release(self.client,self.c,f);self.lock(self.admin,self.a,f)
        code,error=self.patch(self.admin,self.a,f,answer('Draft'),version=0);self.assertEqual(code,409,error);self.assertEqual(error['current'],answer('First'))
        self.assertGreater(self.http.app.store.db.execute('SELECT COUNT(*) FROM conflicts WHERE assignment=?',(self.response,)).fetchone()[0],0)
        self.assertEqual(self.patch(self.admin,self.a,f,answer('Reviewed'),version=error['version'])[0],200)
    def test_lost_confirmation_idempotent_retry(self):
        f='answers/business.name';op=secrets.token_hex(12);self.lock(self.client,self.c,f)
        first=self.patch(self.client,self.c,f,answer('Exactly once'),version=0,operation=op);again=self.patch(self.client,self.c,f,answer('Exactly once'),version=0,operation=op)
        self.assertEqual(first[0],200,first);self.assertEqual(again[0],200,again);self.assertEqual(first[1]['confirmed_revision'],again[1]['confirmed_revision']);self.assertTrue(again[1]['retried'])
        self.assertEqual(self.patch(self.client,self.c,f,answer('Different'),version=0,operation=op)[0],400)
    def test_scope_privileges_and_editor_identity(self):
        _,other,_=self.assign()
        for suffix in ['state','history']:self.assertEqual(other.request('/api/collab/'+suffix+'?response='+self.response)[0],403)
        self.assertEqual(other.request('/api/collab/enable',dict(response=self.response))[0],403)
        self.assertEqual(self.lock(self.client,self.a,'answers/business.name')[0],403)
        self.assertEqual(self.patch(self.client,self.c,'answers/staff.work',answer('Outside'),version=0)[0],403)
        for path in ['/api/backup','/api/assignments','/api/collab/state?response=other-business']:self.assertEqual(self.client.request(path)[0],403)
        self.assertEqual(self.client.request('/api/collab/lock',dict(response=self.response,editor=self.c,field='answers/business.name'),headers={'X-CSRF-Token':'wrong'})[0],403)
    def test_consent_client_only_and_sharing_hold(self):
        self.assertEqual(self.lock(self.admin,self.a,'answers/consent.sharing')[0],403)
        self.assertEqual(self.patch(self.admin,self.a,'answers/consent.sharing',answer('No'),version=0)[0],403)
        self.assertEqual(self.patch(self.client,self.c,'answers/consent.sharing',answer('No'))[0],200)
        for suffix in ['state','history']:self.assertEqual(self.admin.request('/api/collab/'+suffix+'?response='+self.response)[0],403)
        self.assertEqual(self.admin.request('/api/collab/heartbeat',dict(response=self.response,editor=self.a))[0],403)
        self.assertEqual(self.lock(self.admin,self.a,'answers/business.name')[0],403);self.assertEqual(self.state(self.client)['record']['answers']['consent.sharing'],answer('No'))
    def test_revocation(self):
        self.lock(self.client,self.c,'answers/business.name');self.admin.request('/api/revoke',dict(id=self.response))
        self.assertEqual(self.client.request('/api/collab/state?response='+self.response)[0],403);self.assertEqual(self.patch(self.client,self.c,'answers/business.name',answer('Denied'),version=0)[0],403)
    def test_history_attribution_and_restore(self):
        f='answers/business.name';self.assertEqual(self.patch(self.client,self.c,f,answer('Original wording'))[0],200);self.release(self.client,self.c,f);self.assertEqual(self.patch(self.admin,self.a,f,answer('Meeting correction'))[0],200)
        rows=self.client.request('/api/collab/history?response='+self.response)[1]['changes'];original=next(x for x in rows if x['value']==answer('Original wording'))
        self.assertEqual(original['principal'],'assignment:'+self.response);self.assertIsInstance(original['saved'],float)
        code,data=self.patch(self.admin,self.a,f,None,restore=original['id']);self.assertEqual(code,200,data);self.assertEqual(data['record']['answers']['business.name'],answer('Original wording'))
        self.assertEqual(self.admin.request('/api/collab/history?response='+self.response)[1]['changes'][0]['restored_from'],original['id'])
        self.lock(self.client,self.c,'answers/business.work');self.assertEqual(self.patch(self.client,self.c,'answers/business.work',None,version=0,restore=original['id'])[0],403)
    def test_stable_repeated_fields_and_explicit_add(self):
        f='workflows/@workflow-main/tasks/@task-intake/name';g='workflows/@workflow-main/tasks/@task-intake/outputs'
        self.assertEqual(self.patch(self.admin,self.a,f,'Meeting task')[0],200);self.assertEqual(self.patch(self.client,self.c,g,'Agreed result')[0],200)
        new=dict(id='account-new',label='Team account',use='',controller='',settings='',users='')
        self.assertEqual(self.patch(self.client,self.c,'tools/@tool-tracker/accounts/$items',new,kind='add')[0],200)
        self.assertEqual(self.patch(self.admin,self.a,'tools/@tool-tracker/accounts/@account-new/label','Office account')[0],200)
        self.assertEqual(self.admin.record()['workflows'][0]['tasks'][0]['name'],'Receive request')
    def test_conditionals_legacy_save_and_incremental_poll(self):
        for f,v in [('ai.business','Yes'),('ai.business.detail','Hidden detail retained'),('ai.business','No')]:self.assertEqual(self.patch(self.client,self.c,'answers/'+f,answer(v))[0],200)
        state=self.state(self.client);self.assertEqual(state['record']['answers']['ai.business.detail'],answer('Hidden detail retained'))
        code,data,_=self.client.request('/api/collab/state?response='+self.response+'&revision='+str(state['record']['revision']));self.assertEqual(code,200);self.assertNotIn('record',data);self.assertIn('locks',data)
        self.assertEqual(self.client.save(state['record'])[0],409)
    def test_batch_rollback_and_validation(self):
        self.lock(self.client,self.c,'answers/business.name');before=self.state(self.client)['record']['revision']
        code,data,_=self.client.request('/api/collab/patch',dict(response=self.response,editor=self.c,operation='batch',changes=[dict(field='answers/business.name',value=answer('Uncommitted'),version=0),dict(field='answers/business.work',value=answer('No lock'),version=0)]))
        self.assertEqual(code,409,data);self.assertEqual(self.state(self.client)['record']['revision'],before)
        self.assertEqual(self.lock(self.client,self.c,'workflows/@workflow-main/tasks/@missing/name')[0],400);self.assertEqual(self.patch(self.client,self.c,'answers/business.name',answer(42),version=0)[0],400)
    def test_source_withdrawal_preserves_private_graph_and_holds_history(self):
        field='workflows/@workflow-main/tasks/@task-intake/name'
        self.assertEqual(self.patch(self.client,self.c,field,'Private returned correction')[0],200)
        master=self.admin.record();master['answers']['consent.sharing']=answer('No');self.assertEqual(self.admin.save(master)[0],200)
        visible=self.state(self.client)['record'];self.assertEqual(visible['workflows'],[])
        rows=self.client.request('/api/collab/history?response='+self.response)[1]['changes'];self.assertFalse(any(x['field']==field for x in rows))
        self.assertEqual(self.patch(self.client,self.c,'answers/consent.sharing',answer('No'))[0],200)
        own=self.http.app.store.own(self.http.app.store.assignment(self.response))
        self.assertEqual(own['workflows'][0]['tasks'][0]['name'],'Private returned correction')
    def test_empty_multi_field_and_cross_business_session_denial(self):
        f='workflows/@workflow-main/tasks/@task-all/checks/methods'
        self.assertEqual(self.patch(self.client,self.c,f,['Reading it'])[0],200)
        other=server.make_server(self.path.with_name('other-business.sqlite3'),0)
        thread=threading.Thread(target=other.serve_forever,daemon=True);thread.start()
        try:
            import urllib.request, urllib.error
            target='http://127.0.0.1:'+str(other.server_port)
            request=urllib.request.Request(target+'/api/collab/state?response='+self.response)
            try:response=urllib.request.urlopen(request);self.fail('Unauthenticated other-business request allowed')
            except urllib.error.HTTPError as error:self.assertEqual(error.code,403);error.close()
            self.assertIsNone(other.app.login(self.key))
        finally:other.shutdown();thread.join();other.server_close();other.app.store.db.close()
    def test_additive_schema_and_complete_synthetic_recovery(self):
        import sqlite3
        path=self.path.with_name('pre-collaboration.sqlite3')
        old=server.Store(path);old.set('terms',TERMS);old.save(existing.fixture(),0)
        tables=['revisions','acceptances','settings','assignments','returns','conflicts']
        before={name:old.db.execute('SELECT * FROM '+name).fetchall() for name in tables};old.db.close()
        app=server.App(path,0)
        self.assertEqual(before,{name:app.store.db.execute('SELECT * FROM '+name).fetchall() for name in tables})
        self.assertEqual(app.store.db.execute('SELECT COUNT(*) FROM collaboration_responses').fetchone()[0],0)
        target=sqlite3.connect(self.path.with_name('complete-recovery.sqlite3'));self.http.app.store.db.backup(target);target.close()
        recovered=server.App(self.path.with_name('complete-recovery.sqlite3'),0)
        # Business identity and response scope survive a private database copy.
        self.assertTrue(recovered.collaboration.enabled(self.response))
        self.assertEqual(recovered.collaboration.business,self.http.app.collaboration.business)
        names=[row[0] for row in self.http.app.store.db.execute("SELECT name FROM sqlite_master WHERE type='table'")]
        self.assertEqual({name:self.http.app.store.db.execute('SELECT * FROM '+name).fetchall() for name in names},{name:recovered.store.db.execute('SELECT * FROM '+name).fetchall() for name in names})
        app.store.db.close();recovered.store.db.close()
    def test_business_label_does_not_bypass_source_sharing(self):
        aid, staff, _=self.assign()
        self.current_agreement(staff);self.assertEqual(self.admin.request('/api/collab/enable',dict(response=aid))[0],200)
        code,data,_=staff.request('/api/collab/join',dict(response=aid));self.assertEqual(code,200,data)
        self.assertNotIn('Sample Service Workshop',str(data));self.assertTrue(data['business_name'].startswith('Assigned business '))
    def test_restart_retains_data_and_rejects_old_session(self):
        f='answers/business.name';self.assertEqual(self.patch(self.client,self.c,f,answer('Restart retained'),operation='restart-operation')[0],200);revision=self.state(self.client)['record']['revision']
        self.http.shutdown();self.thread.join();self.http.server_close();self.http.app.store.db.close();self.http=server.make_server(self.path,0);self.thread=threading.Thread(target=self.http.serve_forever,daemon=True);self.thread.start();self.base='http://127.0.0.1:'+str(self.http.server_port)
        self.client=Client(self.base,self.key);self.admin=Client(self.base,self.http.app.admin_key);self.c=self.join(self.client);saved=self.state(self.client)
        self.assertEqual(saved['record']['revision'],revision);self.assertEqual(saved['record']['answers']['business.name'],answer('Restart retained'));self.assertGreater(saved['versions'][f],0)
        self.assertEqual(self.patch(self.client,self.c,f,answer('Restart retained'),version=0,operation='restart-operation')[0],200)
        self.assertEqual(self.patch(self.client,'old-editor',f,answer('Denied'),version=0)[0],403);self.assertTrue(self.client.request('/api/collab/history?response='+self.response)[1]['changes'])

if __name__=='__main__':unittest.main()

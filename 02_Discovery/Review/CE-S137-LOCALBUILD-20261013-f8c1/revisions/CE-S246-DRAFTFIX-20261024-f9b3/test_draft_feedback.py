"""Bounded administrative draft server checks. Fresh neutral databases only."""
import copy,concurrent.futures,secrets,unittest,uuid
import server,test_app as h
class DraftFeedback(unittest.TestCase):
    setUp=h.HTTPChecks.setUp
    tearDown=h.HTTPChecks.tearDown
    terms=h.HTTPChecks.terms
    seed=h.HTTPChecks.seed
    def payload(self):
        r=self.admin.record()
        return dict(name='Neutral recipient',role='staff',fields=['staff.work'],shared_fields=[],workflow_ids=[],sharing='Yes',terms=copy.deepcopy(h.TERMS),operation=str(uuid.uuid4()),source_revision=r['revision'],terms_version=server.policies.fingerprint(self.http.app.terms()))
    def test_stale_terms_are_rejected_without_changing_answers_or_history(self):
        self.seed();before=self.admin.record();history=self.admin.request('/api/history')[1];stamp=server.policies.fingerprint(self.http.app.terms());new=copy.deepcopy(h.TERMS);new['purpose']='Changed purpose'
        code,data,_=self.admin.request('/api/terms',dict(terms=new,terms_version=stamp));self.assertEqual(code,200);self.assertEqual(data['terms_version'],server.policies.fingerprint(new));self.assertFalse(self.http.app.accepted(self.admin.record()))
        rejected=copy.deepcopy(h.TERMS);rejected['purpose']='Stale update';self.assertEqual(self.admin.request('/api/terms',dict(terms=rejected,terms_version=stamp))[0],409)
        self.assertEqual(self.http.app.terms(),new);self.assertEqual(self.admin.record(),before);self.assertEqual(self.admin.request('/api/history')[1],history)
    def test_duplicate_requests_create_once_and_replay_exact_receipt(self):
        self.seed();p=self.payload();before=self.admin.record();code,a,_=self.admin.request('/api/assign',p);self.assertEqual(code,200,a)
        self.assertEqual(self.admin.request('/api/assign',p)[1],a);self.assertEqual(len(self.admin.request('/api/assignments')[1]['assignments']),1)
        self.assertEqual(self.admin.record(),before)
        q=copy.deepcopy(p);q['name']='Different recipient';self.assertEqual(self.admin.request('/api/assign',q)[0],409)
        self.assertEqual(len(self.admin.request('/api/assignments')[1]['assignments']),1)
        client=h.Client(self.base,a['url'].split('key=')[1]);self.assertEqual(client.request('/api/assign',p)[0],403)
    def test_concurrent_duplicate_requests_create_once(self):
        self.seed();p=self.payload()
        # Distinct authenticated sessions, same operation, simultaneous caller intent.
        c=h.Client(self.base,self.http.app.admin_key)
        with concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool:
            replies=list(pool.map(lambda client:client.request('/api/assign',p),[self.admin,c]))
        self.assertTrue(all(r[0]==200 for r in replies),replies);self.assertEqual(replies[0][1],replies[1][1]);self.assertEqual(len(self.admin.request('/api/assignments')[1]['assignments']),1)
    def test_failed_creation_can_retry_without_receipt_or_permission_expansion(self):
        self.seed();p=self.payload();p['terms']['purpose']='';self.assertEqual(self.admin.request('/api/assign',p)[0],400);self.assertFalse(self.http.app.store.setting('assignment-request:'+p['operation']))
        p['terms']=copy.deepcopy(h.TERMS);self.assertEqual(self.admin.request('/api/assign',p)[0],200)
        self.assertFalse(self.http.app.store.assignment(self.admin.request('/api/assign',p)[1]['id'])['downloads'])
    def test_changed_source_holds_new_creation_but_not_confirmed_receipt(self):
        self.seed();p=self.payload();code,a,_=self.admin.request('/api/assign',p);self.assertEqual(code,200)
        r=self.admin.record();r['review']['next']='Later source';self.assertEqual(self.admin.save(r)[0],200)
        self.assertEqual(self.admin.request('/api/assign',p)[1],a)
        q=copy.deepcopy(p);q['operation']=str(uuid.uuid4());self.assertEqual(self.admin.request('/api/assign',q)[0],409)
        q['source_revision']=self.admin.record()['revision'];new=copy.deepcopy(h.TERMS);new['purpose']='New purpose';self.assertEqual(self.admin.request('/api/terms',dict(terms=new))[0],200);self.assertEqual(self.admin.request('/api/assign',q)[0],409)
        self.assertEqual(len(self.admin.request('/api/assignments')[1]['assignments']),1)
    def test_bad_operation_and_unsigned_writes_rejected(self):
        self.seed()
        for value in ['',12,'../'+'x'*33,'x'*36]:
            p=self.payload();p['operation']=value;self.assertEqual(self.admin.request('/api/assign',p)[0],400)
        p=self.payload();self.assertEqual(self.admin.request('/api/assign',p,headers={'X-CSRF-Token':''})[0],403)
if __name__=='__main__':unittest.main()

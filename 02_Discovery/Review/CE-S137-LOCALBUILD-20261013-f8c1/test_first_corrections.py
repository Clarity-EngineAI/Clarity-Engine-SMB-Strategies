"""F02/F03 acceptance. New temporary neutral records; no active user database."""
import copy,unittest
from unittest.mock import patch
import model,server,test_app as h
class FirstCorrections(unittest.TestCase):
    setUp=h.HTTPChecks.setUp
    tearDown=h.HTTPChecks.tearDown
    terms=h.HTTPChecks.terms
    seed=h.HTTPChecks.seed
    assign=h.HTTPChecks.assign
    current_agreement=h.HTTPChecks.current_agreement

    def test_ambiguous_limits_hold_all_preparation_and_sharing_before_payload(self):
        self.seed();aid,owner,_=self.assign('owner',shared=['business.name']);self.current_agreement(owner)
        self.admin.request('/api/download-control',dict(id=aid,enabled=True,workflows=['workflow-main']))
        original=copy.deepcopy(self.admin.record());assignments=self.http.app.store.db.execute('SELECT count(*) FROM assignments').fetchone()[0]
        paths=['/api/report','/api/findings']+[f'/api/report?format={x}' for x in ['pdf','html']]+[f'/api/diagram?format={x}' for x in ['text','svg','png','pdf','zip']]
        for state in ['unknown','declined','deferred','conflict']:
            for value in ['', 'Review first']:
                r=self.admin.record();r['answers']['consent.restrictions']=h.answer(value,state);self.assertEqual(self.admin.save(r)[0],200)
                with patch('outputs.build_report',side_effect=AssertionError('No report extraction')),patch('outputs.report_export',side_effect=AssertionError('No report export')),patch('outputs.diagram_bundle',side_effect=AssertionError('No diagram extraction')):
                    for path in paths:self.assertEqual(self.admin.request(path)[0],403,(state,path))
                    self.assertEqual(owner.request('/api/diagram?workflow=workflow-main&format=text')[0],403)
                    self.assertEqual(self.admin.request('/api/instructions/preview',dict(revision=self.admin.record()['revision'],mode='sources'))[0],403)
                self.assertEqual(owner.record()['context'],{})
                code,_,_=self.admin.request('/api/assign',dict(name='Must wait',role='staff',fields=['staff.work'],shared_fields=['business.name'],sharing='Yes',terms=h.TERMS));self.assertEqual(code,403)
                self.assertEqual(self.http.app.store.db.execute('SELECT count(*) FROM assignments').fetchone()[0],assignments)
                saved=self.admin.record();self.assertEqual(saved['answers']['consent.restrictions'],h.answer(value,state))
                self.assertEqual(self.admin.request('/api/backup')[1],saved);self.assertEqual(self.admin.request('/api/history')[0],200)
        self.assertEqual(self.http.app.store.db.execute('SELECT data FROM revisions WHERE rev=?',(original['revision'],)).fetchone()[0],server.dumps(original))
        # F05 now rejects a newly blank Answer provided; no-extra-limits use stays available.
        r=self.admin.record();r['answers']['consent.restrictions']=h.answer('');self.assertEqual(self.admin.save(r)[0],400)
        for state in ['unanswered']:
            r=self.admin.record();r['answers']['consent.restrictions']=h.answer('',state);self.assertEqual(self.admin.save(r)[0],200)
            self.assertEqual(self.admin.request('/api/report')[0],200);self.assertIn('business.name',owner.record()['context'])
        r=self.admin.record();r['answers'].pop('consent.restrictions');self.assertEqual(self.admin.save(r)[0],200);self.assertEqual(self.admin.request('/api/report')[0],200)

    def test_recipient_unknown_limits_hold_return_without_losing_own_answers(self):
        self.seed();aid,owner,_=self.assign('owner');self.current_agreement(owner)
        for state in ['unknown','declined','deferred','conflict']:
            r=owner.record();r['answers']['business.name']=h.answer('Recipient answer');r['answers']['consent.restrictions']=h.answer('',state);self.assertEqual(owner.save(r)[0],200)
            self.assertEqual(self.admin.request('/api/returns?id='+aid)[0],403);self.assertEqual(owner.record()['answers']['business.name']['value'],'Recipient answer')

    def test_every_question_condition_uses_only_active_permitted_context(self):
        self.seed();count=0
        for f in model.FIELDS:
            if not f.get('when') or f.get('legacy_hidden'):continue
            w=f['when'];parent_id=(w.get('ids') or [w['id']])[0];parent=next(x for x in model.FIELDS if x['id']==parent_id)
            active=w['values'][0];other=next(x for x in parent['options'] if x not in w['values'] and x not in ('The whole business','None of these'))
            for value,state,allowed in [(active,'answered',True),(other,'answered',False),(active,'unknown',False),(active,'declined',False),(active,'deferred',False),(active,'conflict',False),(active,'unanswered',False)]:
                r=self.admin.record()
                # Ranking keeps nested area follow-ons visible in permitted() when their own parent matches.
                r['answers']['business.priority_1']=h.answer('Sales and customer relationships')
                r['answers']['business.priority_2']=h.answer('Marketing and promotion')
                r['answers']['business.priority_3']=h.answer('People and HR')
                r['answers'][parent_id]=h.answer([value] if parent['type']=='multi' else value,state);r['answers'][f['id']]=h.answer(f['options'][0] if f['type']=='select' else [f['options'][0]] if f['type']=='multi' else 'Retained source '+f['id']);self.assertEqual(self.admin.save(r)[0],200)
                before=self.http.app.store.db.execute('SELECT count(*) FROM assignments').fetchone()[0]
                code,response,_=self.admin.request('/api/assign',dict(name='Neutral conditional probe',role='staff',fields=['staff.work'],shared_fields=[f['id']],sharing='Yes',terms=h.TERMS))
                if allowed:
                    self.assertEqual(code,200,response);stored=self.http.app.store.assignment(response['id']);self.assertEqual(stored['shared'][f['id']],r['answers'][f['id']]);self.assertEqual(stored['source_revision'],self.admin.record()['revision'])
                else:
                    self.assertEqual(code,400,response);self.assertNotIn('Retained source',response['error']);self.assertEqual(self.http.app.store.db.execute('SELECT count(*) FROM assignments').fetchone()[0],before)
                self.assertEqual(self.admin.record()['answers'][f['id']],r['answers'][f['id']]);count+=1
        # 154 before CE-FORMQUESTIONS-20261113; area follow-ons now gate on priority_1, plus new private/frustration follow-ons.
        self.assertEqual(count,189)
        r=self.admin.record();r['answers']['business.priority_1']=h.answer('Sales and customer relationships');r['answers']['work.people']=h.answer('General training');self.assertEqual(self.admin.save(r)[0],200)
        _,staff,_=self.assign('staff',shared=['work.people']);self.assertEqual(staff.record()['context']['work.people'],h.answer('General training'))

    def test_existing_snapshot_filters_current_inactivity_without_rewrite_or_refresh(self):
        r=self.seed();r['answers']['ai.personal']=h.answer('Yes');r['answers']['ai.tried']=h.answer('Earlier permitted example');self.assertEqual(self.admin.save(r)[0],200)
        aid,client,_=self.assign('staff',shared=['ai.tried']);before=copy.deepcopy(self.http.app.store.assignment(aid));self.assertEqual(client.record()['context']['ai.tried'],h.answer('Earlier permitted example'))
        r=self.admin.record();r['answers']['ai.personal']=h.answer('No');self.assertEqual(self.admin.save(r)[0],200)
        self.assertEqual(client.record()['context'],{});self.assertEqual(self.http.app.store.assignment(aid),before)
        r=self.admin.record();r['answers']['ai.personal']=h.answer('Yes');r['answers']['ai.tried']=h.answer('Newer text not approved for old snapshot');self.assertEqual(self.admin.save(r)[0],200)
        self.assertEqual(client.record()['context']['ai.tried'],h.answer('Earlier permitted example'));self.assertEqual(client.record()['source_revision'],before['source_revision']);self.assertEqual(self.http.app.store.assignment(aid),before)
        self.assertNotIn('business.name',client.record()['context']);self.assertEqual(client.request('/api/backup')[0],403)

if __name__=='__main__':unittest.main()

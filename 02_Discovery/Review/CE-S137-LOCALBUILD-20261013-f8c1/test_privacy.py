"""Neutral privacy gate regressions. No acceptance is recorded in the user's form."""
import copy
import unittest
import model, policies
import test_app
from test_app import answer, TERMS, fixture

class PrivacyChecks(unittest.TestCase):
    setUp=test_app.HTTPChecks.setUp
    tearDown=test_app.HTTPChecks.tearDown
    terms=test_app.HTTPChecks.terms
    seed=test_app.HTTPChecks.seed
    def accept(self, record):
        record['answers'].update({'consent.terms':answer('Yes'),'consent.terms_version':answer(policies.fingerprint(self.http.app.terms())), 'consent.notes':answer('Yes'),'consent.no_limits':answer('Yes')})
        return self.admin.save(record)

    def test_old_notes_permission_is_not_acceptance(self):
        self.terms();r=fixture();r['answers'].pop('consent.terms');r['answers'].pop('consent.terms_version')
        self.assertEqual(self.admin.save(r)[0],403)
        self.assertEqual(self.admin.record()['revision'],0)

    def test_changed_terms_require_acceptance_and_preserve_answers(self):
        r=self.seed();changed=copy.deepcopy(TERMS);changed['readers']='A different named reviewer'
        self.admin.request('/api/terms',{'terms':changed})
        self.assertEqual(self.admin.request('/api/report')[0],403)
        unchanged=self.admin.record();self.assertEqual(unchanged,r)
        r['answers']['business.name']=answer('Must wait')
        self.assertEqual(self.admin.save(r)[0],403)
        self.assertEqual(self.accept(unchanged)[0],200)
        self.assertEqual(self.admin.record()['answers']['business.name'],answer('Sample Service Workshop'))

    def test_acceptance_receipt_records_exact_terms_and_time(self):
        self.seed();row=self.http.app.store.db.execute('SELECT rev,accepted,version,terms FROM acceptances').fetchone()
        self.assertEqual(row[0],1);self.assertGreater(row[1],0);self.assertEqual(row[2],policies.fingerprint(TERMS));self.assertIn(policies.VERSION,row[3])
        r=self.admin.record();r['answers']['business.name']=answer('Later answer');self.admin.save(r)
        self.assertEqual(self.http.app.store.db.execute('SELECT count(*) FROM acceptances').fetchone()[0],1)

    def test_withdrawal_blocks_changes_but_keeps_previous_answers(self):
        self.seed();r=self.admin.record();r['answers']['consent.terms']=answer('No');r['answers']['consent.notes']=answer('No')
        self.assertEqual(self.admin.save(r)[0],200)
        self.assertEqual(self.admin.request('/api/report')[0],403)
        r=self.admin.record();r['answers']['business.name']=answer('Blocked change');self.assertEqual(self.admin.save(r)[0],403)
        self.assertEqual(self.admin.record()['answers']['business.name']['value'],'Sample Service Workshop')

    def test_whole_business_activates_relevant_questions_in_outputs(self):
        r=fixture();r['answers']['business.priority_1']=answer('Sales and customer relationships');r['answers']['work.marketing']=answer('Referrals');r['answers']['work.people']=answer('Training')
        permitted=model.permitted(model.validate(r));self.assertEqual(permitted['answers']['work.marketing']['value'],'Referrals');self.assertEqual(permitted['answers']['work.people']['value'],'Training')

    def test_old_location_answer_preserved_and_direct_questions_active(self):
        r=fixture();r['answers']['business.location_relevant']=answer('No');r['answers']['business.base']=answer('Wellington');r['answers']['business.service_areas']=answer('New Zealand')
        r=model.validate(r);self.assertEqual(r['answers']['business.location_relevant']['value'],'No');out=model.permitted(r)
        self.assertEqual(out['answers']['business.base']['value'],'Wellington');self.assertEqual(out['answers']['business.service_areas']['value'],'New Zealand')

if __name__=='__main__':unittest.main()

"""Recipient download gates using temporary neutral records only."""
import unittest
from unittest.mock import patch
import test_app as helpers

class DownloadPermissions(unittest.TestCase):
    setUp = helpers.HTTPChecks.setUp
    tearDown = helpers.HTTPChecks.tearDown
    terms = helpers.HTTPChecks.terms
    seed = helpers.HTTPChecks.seed
    assign = helpers.HTTPChecks.assign
    current_agreement = helpers.HTTPChecks.current_agreement

    def setup_owner(self):
        self.seed()
        aid, owner, _ = self.assign('owner')
        self.current_agreement(owner)
        self.assertEqual(self.admin.request('/api/download-control', {
            'id': aid, 'enabled': True, 'workflows': ['workflow-main']})[0], 200)
        return aid, owner

    def held(self, owner):
        with patch('outputs.diagram_bundle', side_effect=AssertionError('Payload must not be prepared')) as build:
            for fmt in ['text', 'svg', 'png', 'pdf', 'zip']:
                with self.subTest(format=fmt):
                    code, body, _ = owner.request('/api/diagram?workflow=workflow-main&format=' + fmt)
                    self.assertEqual(code, 403, body)
                    self.assertEqual(set(body), {'error'})
                    self.assertNotIn('General service request', str(body))
            build.assert_not_called()

    def test_answer_and_current_terms_restrictions_hold_before_payload(self):
        aid, owner = self.setup_owner(); before = self.admin.record()
        r = owner.record()
        r['answers']['consent.restrictions'] = helpers.answer('Do not prepare or download workflow copies until reviewed')
        self.assertEqual(owner.save(r)[0], 200); self.held(owner)
        r = owner.record(); r['answers'].pop('consent.restrictions')
        self.assertEqual(owner.save(r)[0], 200)
        a = self.http.app.store.assignment(aid); a['terms']['restrictions'] = 'Hold downloads until reviewed'
        self.http.app.store.update_assignment(a); self.held(owner)
        self.current_agreement(owner); self.held(owner)
        self.assertEqual(self.admin.record(), before)
        self.assertEqual(self.admin.request('/api/backup')[0], 200)
        self.assertEqual(self.admin.request('/api/history')[0], 200)
        self.assertGreaterEqual(len(self.admin.request('/api/history')[1]['revisions']), 2)

    def test_unknown_recipient_limits_hold_even_without_retained_text(self):
        _,owner=self.setup_owner();r=owner.record()
        r['answers']['consent.restrictions']=helpers.answer('','unknown')
        self.assertEqual(owner.save(r)[0],200);self.held(owner)

    def test_reception_does_not_require_permission_to_share_own_answers(self):
        aid, owner = self.setup_owner()
        r = owner.record(); r['answers']['consent.sharing'] = helpers.answer('No')
        self.assertEqual(owner.save(r)[0], 200)
        for fmt in ['text', 'svg', 'png', 'pdf', 'zip']:
            code, body, _ = owner.request('/api/diagram?workflow=workflow-main&format=' + fmt)
            self.assertEqual(code, 200, body)
        self.assertEqual(self.admin.request('/api/returns?id=' + aid)[0], 403)
        self.assertEqual(owner.request('/api/diagram?workflow=workflow-partial&format=text')[0], 403)
        self.admin.request('/api/download-control', {'id': aid, 'enabled': False, 'workflows': []}); self.held(owner)

    def test_source_withdrawal_restrictions_roles_and_revocation(self):
        aid, owner = self.setup_owner()
        r = self.admin.record(); r['answers']['consent.restrictions'] = helpers.answer('Review first')
        self.assertEqual(self.admin.save(r)[0], 200); self.held(owner)
        r = self.admin.record(); r['answers'].pop('consent.restrictions'); r['answers']['consent.sharing'] = helpers.answer('No')
        self.assertEqual(self.admin.save(r)[0], 200); self.held(owner)
        _, staff, _ = self.assign('staff'); self.held(staff)
        self.admin.request('/api/revoke', {'id': aid}); self.held(owner)

if __name__ == '__main__': unittest.main()

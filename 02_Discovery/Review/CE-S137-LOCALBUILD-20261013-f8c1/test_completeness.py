"""CE-FORMFIRST-PART1 (D-SETUPPLAN-FORMFIRST-20261110): one completeness rule for the form, Brad's screen and every document builder.
10 November 2026."""
import unittest

import model


def answer(value, state='answered'):
    return dict(state=state, value=value)


def main_fields():
    return [d for d in model.FIELDS if not d.get('followup') and not d.get('legacy_hidden') and not d['id'].startswith(('staff.', 'consent.'))]


def filled(d):
    if d['type'] == 'select':
        return answer(next(o for o in d['options'] if o != model.UNKNOWN))
    if d['type'] == 'multi':
        return answer([next(o for o in d['options'] if o not in ('The whole business', model.UNKNOWN))])
    return answer('Made-up answer')


def complete_record(workflow=True):
    r = model.new_record()
    r['answers'] = {d['id']: filled(d) for d in main_fields()}
    if workflow:
        r['workflows'] = [dict(id='w1', name='New enquiry', tasks=[dict(id='t1', name='Reply to the enquiry')])]
    return r


def ids(items):
    return [i['id'] for i in items]


class Completeness(unittest.TestCase):
    def test_a_fully_answered_record_with_a_workflow_is_ready(self):
        r = complete_record()
        c = model.completeness(model.validate(r))
        self.assertEqual(c, dict(stage='ready', owner_open=[], review_open=[]))

    def test_blank_unknown_later_and_conflict_are_open(self):
        for key, a, reason in [('business.work', answer(''), 'Not answered yet'),
                               ('business.work', answer('', 'unanswered'), 'Not answered yet'),
                               ('business.work', answer('Some words', 'unanswered'), 'Not answered yet'),
                               ('business.work', answer('   '), 'Not answered yet'),
                               ('business.work', answer('Half an answer', 'unknown'), model.UNKNOWN),
                               ('business.work', answer('Half an answer', 'deferred'), 'Leave for later'),
                               ('business.work', answer('Two stories', 'conflict'), 'Conflicting answers'),
                               ('ai.personal', answer(model.UNKNOWN), model.UNKNOWN),
                               ('business.arrangements', answer([model.UNKNOWN]), model.UNKNOWN)]:
            r = complete_record()
            r['answers'][key] = a
            c = model.completeness(r)
            self.assertEqual(c['stage'], 'owner', (key, a))
            self.assertEqual(c['owner_open'], [dict(id=key, label=next(d['label'] for d in model.FIELDS if d['id'] == key),
                                                    section=next(d['section'] for d in model.FIELDS if d['id'] == key), reason=reason)])

    def test_a_missing_answer_is_open(self):
        r = complete_record()
        del r['answers']['people.roles']
        self.assertEqual(ids(model.completeness(r)['owner_open']), ['people.roles'])

    def test_prefer_not_to_answer_counts_as_answered(self):
        r = complete_record()
        r['answers']['business.work'] = answer('', 'declined')
        r['answers']['ai.help'] = answer('Something', 'declined')
        self.assertEqual(model.completeness(r)['stage'], 'ready')

    def test_a_question_shown_only_after_a_choice_counts_only_while_showing(self):
        r = complete_record()
        r['answers']['business.areas'] = answer(['Marketing and promotion'])
        self.assertNotIn('business.other_area', ids(model.completeness(r)['owner_open']))
        r['answers']['business.areas'] = answer(['The whole business'])
        self.assertNotIn('business.other_area', ids(model.completeness(r)['owner_open']))
        r['answers']['business.areas'] = answer(['Something else'])
        r['answers']['business.other_area'] = answer('')
        self.assertIn('business.other_area', ids(model.completeness(r)['owner_open']))
        r['answers']['business.areas'] = answer(['Something else'], 'deferred')
        self.assertNotIn('business.other_area', ids(model.completeness(r)['owner_open']))

    def test_the_whole_business_shows_every_area_question(self):
        r = complete_record()
        r['answers']['business.areas'] = answer(['The whole business'])
        for key in ['work.sales', 'work.marketing', 'work.people']:
            r['answers'][key] = answer('')
        self.assertEqual(ids(model.completeness(r)['owner_open']), ['work.sales', 'work.marketing', 'work.people'])

    def test_follow_up_staff_permission_and_retired_questions_do_not_count(self):
        r = complete_record()
        for d in model.FIELDS:
            if d.get('followup') or d.get('legacy_hidden') or d['id'].startswith(('staff.', 'consent.')):
                r['answers'].pop(d['id'], None)
        self.assertTrue(any(d.get('legacy_hidden') for d in model.FIELDS))
        self.assertTrue(any(d['id'].startswith('staff.') for d in model.FIELDS))
        self.assertEqual(model.completeness(r)['stage'], 'ready')

    def test_summary_and_a_workflow_are_needed_for_documents_but_not_for_the_owner(self):
        r = complete_record(workflow=False)
        for key in ['summary.review', 'summary.limits', 'summary.next']:
            r['answers'].pop(key)
        c = model.completeness(r)
        self.assertEqual(c['stage'], 'review')
        self.assertEqual(c['owner_open'], [])
        self.assertEqual(ids(c['review_open']), ['summary.review', 'summary.limits', 'summary.next', 'workflow'])
        self.assertEqual(c['review_open'][-1]['section'], 'work')

    def test_a_workflow_needs_a_name_and_a_named_task(self):
        for workflows in [[], [dict(id='w1', name='', tasks=[dict(id='t1', name='Reply')])],
                          [dict(id='w1', name='New enquiry', tasks=[])],
                          [dict(id='w1', name='New enquiry', tasks=[dict(id='t1', name=' ')])]]:
            r = complete_record()
            r['workflows'] = workflows
            c = model.completeness(r)
            self.assertEqual((c['stage'], ids(c['review_open'])), ('review', ['workflow']), workflows)

    def test_an_assigned_view_counts_only_its_own_questions(self):
        r = model.new_record()
        r['answers'] = {'business.work': answer('Garden repairs'), 'work.marketing': answer('')}
        r['context'] = {'business.areas': answer(['Marketing and promotion'])}
        c = model.completeness(r, ['business.work', 'work.marketing', 'consent.terms'])
        self.assertEqual(ids(c['owner_open']), ['work.marketing'])
        r['answers']['work.marketing'] = answer('Referrals')
        c = model.completeness(r, ['business.work', 'work.marketing'])
        self.assertEqual((c['stage'], c['owner_open'], ids(c['review_open'])), ('review', [], ['workflow']))

    def test_no_answer_contents_are_returned(self):
        r = complete_record()
        r['answers']['business.work'] = answer('Private words', 'unknown')
        self.assertNotIn('Private words', repr(model.completeness(r)))

    def test_the_report_and_the_form_agree_on_which_questions_show(self):
        r = complete_record()
        r['answers'].update({'consent.terms': answer('Yes'), 'consent.notes': answer('Yes'), 'consent.no_limits': answer('Yes'),
                             'business.areas': answer(['The whole business'])})
        r['answers'].pop('business.other_area')
        self.assertNotIn('business.other_area', model.permitted(model.validate(r))['answers'])


class ServerSendsTheOpenList(unittest.TestCase):
    """The screen shows the server's list, so it can never count differently from the builders."""
    def setUp(self):
        import tempfile
        import threading
        from pathlib import Path
        import server
        from test_app import Client, TERMS
        self.temp = tempfile.TemporaryDirectory(prefix='ce-completeness-')
        self.http = server.make_server(Path(self.temp.name) / 'record.sqlite3', 0)
        self.thread = threading.Thread(target=self.http.serve_forever, daemon=True)
        self.thread.start()
        self.base = 'http://127.0.0.1:' + str(self.http.server_port)
        self.Client, self.TERMS = Client, TERMS
        self.admin = Client(self.base, self.http.app.admin_key)
        self.assertEqual(self.admin.request('/api/terms', {'terms': TERMS})[0], 200)

    def tearDown(self):
        self.http.shutdown()
        self.thread.join(timeout=5)
        self.http.server_close()
        self.http.app.store.db.close()
        self.temp.cleanup()

    def agreed(self, session):
        return {'consent.notes': answer('Yes'), 'consent.no_limits': answer('Yes'), 'consent.sharing': answer('Yes'),
                'consent.terms': answer('Yes'), 'consent.terms_version': answer(session['terms_version'])}

    def test_brad_sees_the_owner_part_open_then_his_review_then_ready(self):
        session = self.admin.request('/api/session')[1]
        self.assertEqual(session['completeness']['stage'], 'owner')
        self.assertIn('business.name', ids(session['completeness']['owner_open']))
        r = complete_record(workflow=False)
        r['answers'].update(self.agreed(session))
        code, saved, _ = self.admin.save(r, session['record']['revision'])
        self.assertEqual(code, 200, saved)
        self.assertEqual((saved['completeness']['stage'], ids(saved['completeness']['review_open'])), ('review', ['workflow']))
        rec = saved['record']
        rec['workflows'] = [dict(id='w1', name='New enquiry', tasks=[dict(id='t1', name='Reply to the enquiry')])]
        code, saved, _ = self.admin.save(rec)
        self.assertEqual(code, 200, saved)
        self.assertEqual(saved['completeness'], dict(stage='ready', owner_open=[], review_open=[]))
        self.assertEqual(self.admin.request('/api/session')[1]['completeness']['stage'], 'ready')

    def test_an_owner_view_counts_only_its_assigned_questions(self):
        code, data, _ = self.admin.request('/api/assign', {'name': 'Owner', 'role': 'owner', 'fields': ['business.name', 'business.work'],
                                                           'shared_fields': [], 'sharing': 'Yes', 'terms': self.TERMS})
        self.assertEqual(code, 200, data)
        owner = self.Client(self.base, data['url'].split('key=')[1])
        session = owner.request('/api/session')[1]
        self.assertEqual(ids(session['completeness']['owner_open']), ['business.name', 'business.work'])
        rec = session['record']
        rec['answers'].update(self.agreed(session))
        rec['answers'].update({'business.name': answer('Moa Joinery'), 'business.work': answer(model.UNKNOWN, 'unknown')})
        code, saved, _ = owner.save(rec)
        self.assertEqual(code, 200, saved)
        self.assertEqual(saved['completeness']['owner_open'], [dict(id='business.work', label='What does the business do?', section='business', reason=model.UNKNOWN)])
        rec = saved['record']
        rec['answers']['business.work'] = answer('Kitchen joinery')
        code, saved, _ = owner.save(rec)
        self.assertEqual((saved['completeness']['stage'], saved['completeness']['owner_open']), ('review', []))
        self.assertNotIn('Kitchen joinery', repr(saved['completeness']))


if __name__ == '__main__':
    unittest.main()

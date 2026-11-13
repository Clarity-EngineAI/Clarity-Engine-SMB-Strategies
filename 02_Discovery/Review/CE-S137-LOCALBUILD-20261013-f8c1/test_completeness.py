"""CE-FORMFIRST-PART1 (D-SETUPPLAN-FORMFIRST-20261110): one completeness rule for the form, Brad's screen and every document builder.
10 November 2026."""
import unittest

import model


def answer(value, state='answered'):
    return dict(state=state, value=value)


def main_fields():
    return [d for d in model.FIELDS if not d.get('followup') and not d.get('legacy_hidden') and not d['id'].startswith(('staff.', 'consent.'))]


def filled(d):
    if d.get('optional'):
        return answer('', 'unanswered')
    if d['type'] == 'select':
        return answer(next(o for o in d['options'] if o != model.UNKNOWN))
    if d['type'] == 'multi':
        return answer([next(o for o in d['options'] if o not in ('The whole business', 'None of these', model.UNKNOWN, 'Something else'))])
    return answer('Made-up answer')


def complete_record(workflow=True):
    r = model.new_record()
    r['answers'] = {d['id']: filled(d) for d in main_fields()}
    # Distinct ranking for the three priority places.
    r['answers']['business.priority_1'] = answer('Sales and customer relationships')
    r['answers']['business.priority_2'] = answer('Marketing and promotion')
    r['answers']['business.priority_3'] = answer('People and HR')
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
        self.assertNotIn('business.other_area', ids(model.completeness(r)['owner_open']))
        r['answers']['business.priority_1'] = answer('Something else')
        r['answers']['business.other_area'] = answer('')
        self.assertIn('business.other_area', ids(model.completeness(r)['owner_open']))
        r['answers']['business.priority_1'] = answer('Something else', 'deferred')
        self.assertNotIn('business.other_area', ids(model.completeness(r)['owner_open']))

    def test_ranking_shows_every_area_question(self):
        r = complete_record()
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
        r['context'] = {'business.priority_1': answer('Marketing and promotion')}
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
        r['answers'].update({'consent.terms': answer('Yes'), 'consent.notes': answer('Yes'), 'consent.no_limits': answer('Yes')})
        r['answers'].pop('business.other_area', None)
        self.assertNotIn('business.other_area', model.permitted(model.validate(r))['answers'])


RETIRED = ['platform.seen_date', 'protection.information', 'protection.backup_help', 'protection.signin_help', 'protection.setup',
           'business.areas', 'work.marketing_checks', 'work.people_privacy', 'frustrations.work']
OLD_ANSWERS = {'platform.seen_date': answer('30 October 2026'), 'protection.information': answer('Customer job sheets and invoices'),
               'protection.backup_help': answer('Our IT person, Sam'), 'protection.signin_help': answer('', 'unknown'),
               'protection.setup': answer('Check the backup covers the shared drive'),
               'business.areas': answer(['Sales and customer relationships', 'Marketing and promotion']),
               'work.marketing_checks': answer('I read every post'), 'work.people_privacy': answer('Pay stays with me'),
               'frustrations.work': answer('Writing the same quotes')}


def descriptor(key):
    return next(d for d in model.FIELDS if d['id'] == key)


class QuestionRewrites(unittest.TestCase):
    def test_two_questions_leave_the_form_and_three_are_replaced(self):
        for key in RETIRED:
            d = descriptor(key)
            self.assertTrue(d['legacy_hidden'] and d['retired'], key)
            self.assertFalse(model.shown(d, {}), key)
        self.assertEqual({k: descriptor(k)['replaced_by'] for k in RETIRED},
                         {'platform.seen_date': [], 'protection.setup': [], 'protection.information': ['protection.kinds', 'protection.kinds_other'],
                          'protection.backup_help': ['protection.backup_by'], 'protection.signin_help': ['protection.signin_by'],
                          'business.areas': ['business.priority_1', 'business.priority_2', 'business.priority_3'],
                          'work.marketing_checks': ['work.marketing_planned', 'work.marketing_checked', 'work.marketing_approved'],
                          'work.people_privacy': ['work.people_private_kinds', 'work.people_private_other', 'work.people_private_who'],
                          'frustrations.work': ['frustrations.kinds', 'frustrations.kinds_other', 'frustrations.extra']})

    def test_the_tick_list_follows_the_ai_policy(self):
        d = descriptor('protection.kinds')
        self.assertEqual(d['type'], 'multi')
        self.assertEqual(d['options'], ['Customer contact details', 'Passwords, login codes and security answers', 'Bank account, card and payment details',
                                        'IRD, driver licence and passport numbers', 'Health information', 'Staff pay, performance or personal matters',
                                        'Anything a customer or contract says is confidential', 'Something else', 'None of these', model.UNKNOWN])
        for alone in ['None of these', model.UNKNOWN]:
            r = model.new_record()
            r['answers']['protection.kinds'] = answer([alone, 'Health information'])
            with self.assertRaises(ValueError):
                model.validate(r)
        r = complete_record()
        r['answers']['protection.kinds'] = answer(['Health information'])
        r['answers'].pop('protection.kinds_other')
        self.assertEqual(model.completeness(r)['stage'], 'ready')
        r['answers']['protection.kinds'] = answer(['Health information', 'Something else'])
        self.assertEqual(ids(model.completeness(r)['owner_open']), ['protection.kinds_other'])

    def test_backups_and_signing_in_are_choices(self):
        for key in ['protection.backup_by', 'protection.signin_by']:
            d = descriptor(key)
            self.assertEqual((d['type'], d['options']), ('select', ['Me (the owner)', 'Someone else in the business', 'An outside IT company',
                                                                    'Nobody does this yet', model.UNKNOWN]))
        r = complete_record()
        r['answers']['protection.backup_by'] = answer('Nobody does this yet')
        self.assertEqual(model.completeness(r)['stage'], 'ready')

    def test_an_old_record_keeps_its_typed_answers_and_nothing_is_guessed(self):
        r = complete_record()
        for key in ['protection.kinds', 'protection.kinds_other', 'protection.backup_by', 'protection.signin_by',
                    'business.priority_1', 'business.priority_2', 'business.priority_3',
                    'work.marketing_planned', 'work.marketing_checked', 'work.marketing_approved',
                    'work.people_private_kinds', 'work.people_private_other', 'work.people_private_who',
                    'frustrations.kinds', 'frustrations.kinds_other', 'frustrations.extra']:
            r['answers'].pop(key, None)
        r['answers'].update(OLD_ANSWERS)
        saved = model.validate(r)
        for key, a in OLD_ANSWERS.items():
            self.assertEqual(saved['answers'][key], a, key)
        for key in ['protection.kinds', 'protection.backup_by', 'protection.signin_by', 'business.priority_1',
                    'work.marketing_planned', 'work.people_private_kinds', 'frustrations.kinds']:
            self.assertNotIn(key, saved['answers'])
        self.assertEqual(ids(model.completeness(saved)['owner_open']),
                         ['business.priority_1', 'business.priority_2', 'business.priority_3', 'protection.kinds',
                          'protection.backup_by', 'protection.signin_by', 'frustrations.kinds'])
        self.assertEqual(model.validate(saved), saved)

    def test_the_full_questionnaire_reuses_the_new_questions(self):
        import server  # loads the full questionnaire
        self.assertEqual(descriptor('CE-Q04-01')['reuse_of'], 'protection.kinds')
        self.assertEqual(descriptor('CE-Q02-07')['reuse_of'], 'protection.signin_by')
        self.assertEqual(descriptor('CE-Q10-01')['reuse_of'], 'frustrations.kinds')

    def test_every_saved_sample_record_still_loads(self):
        from pathlib import Path
        import json
        samples = sorted(Path(__file__).resolve().parent.glob('revisions/*/sample/*/record.json'))
        self.assertTrue(samples)
        for path in samples:
            raw = json.loads(path.read_text(encoding='utf-8'))
            saved = model.validate(raw)
            for key in RETIRED:
                if key in raw.get('answers', {}):
                    self.assertEqual(saved['answers'][key], raw['answers'][key], f'{path.parent.name} {key}')

    def test_the_setup_plan_still_reads_the_old_answers_safely_until_part_2(self):
        import pack
        self.assertEqual(pack.PROTECTION_FIELDS[:4], ['protection.information', 'protection.backup_help', 'protection.signin_help', 'protection.setup'])
        self.assertEqual(pack._label('platform.seen_date'), 'When was the plan last seen in the account?')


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

    def test_a_link_made_before_the_rewrite_asks_the_new_questions_and_keeps_old_answers(self):
        code, data, _ = self.admin.request('/api/assign', {'name': 'Owner', 'role': 'owner', 'fields': ['protection.information', 'protection.backup_help'],
                                                           'shared_fields': [], 'sharing': 'Yes', 'terms': self.TERMS})
        self.assertEqual(code, 200, data)
        owner = self.Client(self.base, data['url'].split('key=')[1])
        session = owner.request('/api/session')[1]
        self.assertEqual([f['id'] for f in session['fields'] if not f['id'].startswith('consent.')],
                         ['protection.information', 'protection.backup_help', 'protection.kinds', 'protection.kinds_other', 'protection.backup_by'])
        self.assertEqual(ids(session['completeness']['owner_open']), ['protection.kinds', 'protection.backup_by'])
        rec = session['record']
        rec['answers'].update(self.agreed(session))
        rec['answers'].update({'protection.information': answer('Job sheets'), 'protection.backup_by': answer('An outside IT company')})
        code, saved, _ = owner.save(rec)
        self.assertEqual(code, 200, saved)
        self.assertEqual(saved['record']['answers']['protection.information'], answer('Job sheets'))
        self.assertEqual(ids(saved['completeness']['owner_open']), ['protection.kinds'])


class SharedResponseSendsTheOpenList(unittest.TestCase):
    """Brad and the owner editing one response see the same count after each save."""
    import test_collaboration as _c
    C = _c.CollaborationChecks
    setUp, tearDown, terms, seed, assign, current_agreement, join, lock, patch, state = (
        C.setUp, C.tearDown, C.terms, C.seed, C.assign, C.current_agreement, C.join, C.lock, C.patch, C.state)

    def test_join_save_and_refresh_carry_the_count(self):
        code, data, _ = self.client.request('/api/collab/join', {'response': self.response})
        self.assertEqual(code, 200, data)
        self.assertEqual(ids(data['completeness']['owner_open']),
                         ['business.name', 'business.work', 'business.priority_1', 'business.priority_2', 'business.priority_3', 'ai.business'])
        code, data = self.patch(self.client, self.c, 'answers/business.name', answer('Moa Joinery'))
        self.assertEqual(code, 200, data)
        self.assertEqual(ids(data['completeness']['owner_open']),
                         ['business.work', 'business.priority_1', 'business.priority_2', 'business.priority_3', 'ai.business'])
        self.assertEqual(ids(self.state()['completeness']['owner_open']),
                         ['business.work', 'business.priority_1', 'business.priority_2', 'business.priority_3', 'ai.business'])


if __name__ == '__main__':
    unittest.main()

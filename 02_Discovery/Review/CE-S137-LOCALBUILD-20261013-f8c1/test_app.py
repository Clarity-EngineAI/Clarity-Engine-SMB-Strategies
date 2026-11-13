"""Neutral local HTTP checks. Uses temporary databases, never client records."""
import copy
import hashlib
import http.cookiejar
import io
import json
from pathlib import Path
import tempfile
import threading
import time
import unittest
import urllib.error
import urllib.request
import zipfile

import model
import server

ROOT = Path(__file__).resolve().parent
TERMS = {key: 'Neutral review terms: ' + key for key in server.TERMS_KEYS}
TERMS['proposed'] = ['notes', 'sharing']
TERMS['restrictions'] = 'None'
CANARY = 'OWNER-PRIVATE-CANARY-137-NEVER-SHARE'


def answer(value, state='answered'):
    return {'state': state, 'value': value}


def fixture():
    record = model.new_record()
    record['answers'] = {
        'consent.notes': answer('Yes'), 'consent.sharing': answer('Yes'), 'consent.no_limits': answer('Yes'),
        'consent.terms': answer('Yes'), 'consent.terms_version': answer(server.policies.fingerprint(TERMS)),
        'business.name': answer('Sample Service Workshop'),
        'business.work': answer('Receive and repair general equipment'),
        'business.priority_1': answer('Sales and customer relationships'),
        'business.priority_2': answer('Operations, jobs and service delivery'),
        'business.priority_3': answer('Marketing and promotion'),
        'ai.personal': answer('No'), 'ai.business': answer('Yes'),
        'ai.business.detail': answer('A support colleague summarises general instructions'),
        'ai.tried': answer('Earlier personal example must be inactive'),
        'people.roles': answer('Coordinator and service team'),
        'protection.information': answer('Contact and payment information types only'),
        'summary.limits': answer('Statements only; backups and recovery not demonstrated'),
        'work.marketing': answer('', 'unknown'),
        'work.people': answer('', 'deferred'),
        'tools.overview': answer('', 'unanswered'),
    }
    record['people'] = [{'id': 'person-coordinator', 'name': 'Coordinator', 'role': 'Coordinates work'},
                        {'id': 'person-reviewer', 'name': 'Reviewer', 'role': 'Checks records'}]
    record['tools'] = [{'id': 'tool-tracker', 'name': 'Shared work tracker', 'business_use': 'Record progress',
                        'website': 'https://example.com', 'help_link': 'https://example.com/help',
                        'connected_ai': model.UNKNOWN, 'automatic_ai': 'No', 'incoming_ai': 'Yes',
                        'incoming_ai_detail': 'Externally prepared general summaries'}]
    record['materials'] = [{'id': 'material-job', 'name': 'Job checklist', 'kind': 'Checklist',
                            'version': '3', 'location': 'Shared work folder'}]
    def task(tid, name, **kw):
        return {'id': tid, 'name': name, **kw}
    tasks = [
        task('task-intake', 'Receive request', inputs='General request', outputs='Recorded work',
             contributions=[{'id': 'contrib-intake-human', 'person': 'person-coordinator', 'tool': 'tool-tracker',
                             'kind': 'mixed', 'work': 'Record request', 'continues': 'Reviewer checks it'},
                            {'id': 'contrib-intake-review', 'person': 'person-reviewer', 'kind': 'human',
                             'work': 'Confirm required information'},
                            {'id': 'contrib-intake-soft', 'tool': 'tool-tracker', 'kind': 'software',
                             'work': 'Show current status'},
                            {'id': 'contrib-intake-unknown', 'kind': 'unknown', 'work': model.UNKNOWN}],
             material_links=[{'id': 'mat-use', 'material': 'material-job', 'action': 'uses', 'purpose': 'Check fields', 'version': '3'},
                             {'id': 'mat-update', 'material': 'material-job', 'action': 'updates', 'purpose': 'Record progress', 'version': '3'},
                             {'id': 'mat-create', 'material': 'material-job', 'action': 'creates', 'purpose': 'New work copy', 'version': '3'}],
             handovers=[{'id': 'handover-review', 'recipient': 'person-reviewer', 'receives': 'Recorded request', 'next': 'Review required fields'}],
             checks={'who': 'person-reviewer', 'methods': ['Read source', 'Something else'], 'other': 'Confirm with coordinator',
                     'what': 'Required details', 'when': 'Before acceptance', 'wrong': 'Return to coordinator'},
             approval={'who': 'Responsible manager', 'action': 'Agree scope', 'wait': 'Before commitment', 'evidence': ''}),
        task('task-all', 'Prepare work', completion_rule='All subtasks'),
        task('task-all-child-a', 'Prepare checklist', parent='task-all'),
        task('task-all-child-b', 'Prepare materials', parent='task-all'),
        task('task-any', 'Choose suitable route', completion_rule='Any one'),
        task('task-any-child-a', 'Route A', parent='task-any'),
        task('task-any-child-b', 'Route B', parent='task-any'),
        task('task-combination', 'Combine checks', completion_rule='A particular combination', combination='Check one and check two'),
        task('task-comb-child-a', 'Check one', parent='task-combination'),
        task('task-comb-child-b', 'Check two', parent='task-combination'),
        task('task-unknown', 'Clarify completion', completion_rule=model.UNKNOWN),
        task('task-unknown-child', 'Known subtask', parent='task-unknown'),
        task('task-join', 'Review combined work', join_required=['task-all', 'task-any'], join_rule='Both paths recorded ready'),
        task('task-close', 'Close work', finished=True),
    ]
    def link(cid, source, target, kind, **kw):
        return {'id': cid, 'from': source, 'to': target, 'kind': kind, **kw}
    connections = [link('connection-next', 'task-intake', 'task-all', 'next'),
                   link('connection-parallel-a', 'task-all', 'task-any', 'parallel'),
                   link('connection-parallel-b', 'task-all', 'task-combination', 'parallel'),
                   link('connection-condition', 'task-any', 'task-join', 'conditional', condition='Selected route is checked', required=['task-any']),
                   link('connection-related', 'task-intake', 'task-partial', 'related', workflow='workflow-partial'),
                   link('connection-return', 'task-join', 'task-intake', 'return', condition='Required details missing'),
                   link('connection-finish', 'task-close', '', 'finished'),
                   link('connection-unknown', 'task-unknown', '', 'unknown')]
    record['workflows'] = [{'id': 'workflow-main', 'name': 'General service request', 'purpose': 'Understand current work',
                            'start': 'New request received', 'finish': 'Work checked and closed',
                            'performer_mode': 'More than one person', 'areas': ['Operations, jobs and service delivery'],
                            'tasks': tasks, 'connections': connections, 'review': 'Confirm with the responsible team'},
                           {'id': 'workflow-partial', 'name': 'Follow-up work', 'performer_mode': model.UNKNOWN,
                            'tasks': [task('task-partial', 'Clarify follow-up')], 'connections': [],
                            'review': 'Purpose and next work remain unknown'}]
    record['improvements'] = [{'id': 'improvement-checklist', 'title': 'Review the existing checklist',
                               'workflow': 'workflow-main', 'task': 'task-intake', 'type': 'process',
                               'dependency': 'Confirm the recorded workflow first', 'effort': 'Estimate: one review',
                               'complexity': model.UNKNOWN, 'value': 'Possible clearer handover; not measured',
                               'uncertainty': 'Statement only', 'risk': 'Incomplete information',
                               'human_checks': 'Responsible reviewer checks proposed changes', 'state': 'proposed'}]
    record['review'] = {'corrections': 'No participant trial performed', 'limits': 'Neutral local checks only',
                        'next': 'Owner reviews missing details before any implementation'}
    return model.validate(record)


class Client:
    def __init__(self, base, key):
        self.base = base
        self.opener = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(http.cookiejar.CookieJar()))
        self.csrf = ''
        code, _, _ = self.request('/access?key=' + key)
        assert code == 200, code  # urllib follows the login redirect.
        code, session, _ = self.request('/api/session')
        assert code == 200, session
        self.csrf = session['csrf']

    def request(self, path, data=None, headers=None, raw=None):
        merged = {}
        if data is not None or raw is not None:
            merged = {'Content-Type': 'application/json', 'X-CSRF-Token': self.csrf}
        merged.update(headers or {})
        payload = raw if raw is not None else json.dumps(data).encode() if data is not None else None
        request = urllib.request.Request(self.base + path, payload, merged)
        try:
            response = self.opener.open(request, timeout=10)
        except urllib.error.HTTPError as error:
            response = error
        body = response.read()
        result = json.loads(body) if response.headers.get('Content-Type', '').split(';')[0] == 'application/json' else body
        return response.code, result, dict(response.headers)

    def record(self):
        code, data, _ = self.request('/api/record')
        assert code == 200, data
        return data

    def save(self, record, revision=None):
        payload = {key: value for key, value in record.items() if key in model.new_record() or key == 'instruction_setup'}
        return self.request('/api/save', {'record': payload, 'revision': record['revision'] if revision is None else revision})


class HTTPChecks(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix='ce-neutral-api-')
        self.path = Path(self.temp.name) / 'record.sqlite3'
        self.http = server.make_server(self.path, 0)
        self.thread = threading.Thread(target=self.http.serve_forever, daemon=True)
        self.thread.start()
        self.base = 'http://127.0.0.1:' + str(self.http.server_port)
        self.admin = Client(self.base, self.http.app.admin_key)

    def tearDown(self):
        self.http.shutdown()
        self.thread.join(timeout=5)
        self.http.server_close()
        self.http.app.store.db.close()
        self.temp.cleanup()

    def terms(self):
        code, data, _ = self.admin.request('/api/terms', {'terms': TERMS})
        self.assertEqual(code, 200, data)

    def seed(self):
        self.terms()
        code, data, _ = self.admin.save(fixture())
        self.assertEqual(code, 200, data)
        return data['record']

    def assign(self, role='staff', shared=None):
        code, data, _ = self.admin.request('/api/assign', {'name': 'Neutral ' + role, 'role': role,
                    'fields': ['staff.work', 'staff.tools'] if role == 'staff' else ['business.name', 'business.work'],
                    'shared_fields': shared or [], 'sharing': 'Yes', 'terms': TERMS})
        self.assertEqual(code, 200, data)
        key = data['url'].split('key=')[1]
        return data['id'], Client(self.base, key), key

    def current_agreement(self, client):
        session = client.request('/api/session')[1]
        record = session['record']
        record['answers'].update({'consent.notes': answer('Yes'), 'consent.no_limits': answer('Yes'), 'consent.sharing': answer('Yes'),
                                  'consent.terms': answer('Yes'),
                                  'consent.terms_version': answer(session['terms_version'])})
        code, saved, _ = client.save(record)
        self.assertEqual(code, 200, saved)
        return saved['record']

    def assert_return_held(self, aid, canary='PRIVATE-RESPONDENT-145'):
        code, body, _ = self.admin.request('/api/returns?id=' + aid)
        self.assertEqual(code, 403, body)
        self.assertEqual(set(body), {'error'})
        self.assertNotIn(canary, json.dumps(body))
        self.assertIn('Private saved answers are kept', body['error'])

    def assert_source_held(self, client, own_answer=None):
        for path in ['/api/session', '/api/record']:
            with self.subTest(path=path):
                code, body, _ = client.request(path)
                self.assertEqual(code, 200, body)
                record = body['record'] if path == '/api/session' else body
                self.assertEqual(record['context'], {})
                self.assertIsNone(record['source_revision'])
                for key in ['people', 'tools', 'materials', 'workflows', 'improvements']:
                    self.assertEqual(record[key], [], key)
                self.assertNotIn('Sample Service Workshop', json.dumps(body))
                self.assertNotIn('General service request', json.dumps(body))
                if path == '/api/session':
                    self.assertEqual(body['context_labels'], {})
                    self.assertFalse(body['editable_workflows'])
                    self.assertIn('consent.terms', [f['id'] for f in body['fields']])
                    self.assertTrue(body['terms'])
                if own_answer:
                    self.assertEqual(record['answers']['staff.work']['value'], own_answer)

    def workflow_assignment(self):
        code, created, _ = self.admin.request('/api/assign', dict(
            name='Neutral workflow reviewer', role='owner', fields=[], shared_fields=['business.name'],
            workflow_ids=['workflow-main'], sharing='Yes', terms=TERMS))
        self.assertEqual(code, 200, created)
        return created['id'], Client(self.base, created['url'].split('key=')[1])

    def test_source_terms_hold_all_visibility_and_restore_selected_scope(self):
        master = self.seed()
        master['answers']['business.work'] = answer(CANARY)
        self.assertEqual(self.admin.save(master)[0], 200)
        _, staff, _ = self.assign(shared=['business.name'])
        _, unsaved_owner = self.workflow_assignment()
        owner_id, saved_owner = self.workflow_assignment()
        self.current_agreement(staff)
        own = staff.record()
        own['answers']['staff.work'] = answer('PRIVATE-RESPONDENT-145')
        self.assertEqual(staff.save(own)[0], 200)
        self.current_agreement(saved_owner)
        correction = saved_owner.record()
        correction['workflows'][0]['tasks'][0]['outputs'] = 'Private workflow correction 145'
        self.assertEqual(saved_owner.save(correction)[0], 200)
        stored_before = copy.deepcopy(self.http.app.store.own(self.http.app.store.assignment(owner_id)))
        changed = copy.deepcopy(TERMS)
        changed['retention'] = 'Changed neutral retention 145'
        self.assertEqual(self.admin.request('/api/terms', {'terms': changed})[0], 200)
        self.assert_source_held(staff, 'PRIVATE-RESPONDENT-145')
        for owner in [unsaved_owner, saved_owner]:
            self.assert_source_held(owner)
            self.assertEqual(owner.save(owner.record())[0], 403)
        # A successful staff save must use the same source hold as both read routes.
        code, body, _ = staff.save(staff.record())
        self.assertEqual(code, 200, body)
        self.assertEqual(body['record']['context'], {})
        self.assertIsNone(body['record']['source_revision'])
        self.assertNotIn('Sample Service Workshop', json.dumps(body))
        self.assertEqual(self.http.app.store.own(self.http.app.store.assignment(owner_id)), stored_before)
        master = self.admin.record()
        master['answers']['business.name'] = answer('Changed source name stays outside frozen context')
        master['workflows'].append({'id': 'workflow-new-145', 'name': 'New source work', 'tasks': [], 'connections': []})
        master['answers']['consent.terms_version'] = answer(server.policies.fingerprint(changed))
        self.assertEqual(self.admin.save(master)[0], 200)
        for client in [staff, unsaved_owner, saved_owner]:
            session = client.request('/api/session')[1]
            self.assertEqual(set(session['record']['context']), {'business.name'})
            self.assertEqual(session['record']['context']['business.name']['value'], 'Sample Service Workshop')
            self.assertNotIn(CANARY, json.dumps(session))
            self.assertNotIn('New source work', json.dumps(session))
        self.assertEqual([w['id'] for w in saved_owner.record()['workflows']], ['workflow-main'])
        self.assertEqual(saved_owner.record()['workflows'][0]['tasks'][0]['outputs'], 'Private workflow correction 145')
        self.assertEqual([w['id'] for w in unsaved_owner.record()['workflows']], ['workflow-main'])
        self.assertEqual(saved_owner.save(saved_owner.record())[0], 200)

    def test_source_choices_and_both_restriction_sources_hold_reads_and_saves(self):
        self.seed()
        _, staff, _ = self.assign(shared=['business.name'])
        _, owner = self.workflow_assignment()
        self.current_agreement(staff)
        self.current_agreement(owner)
        for field, value in [('consent.terms', answer('No')), ('consent.notes', answer('No')),
                             ('consent.sharing', answer('No')), ('consent.sharing', answer('', 'unanswered')),
                             ('consent.restrictions', answer('Discuss before sharing'))]:
            with self.subTest(field=field, value=value):
                master = self.admin.record()
                master['answers'][field] = value
                self.assertEqual(self.admin.save(master)[0], 200)
                self.assert_source_held(staff)
                self.assert_source_held(owner)
                response = staff.save(staff.record())
                self.assertEqual(response[0], 200, response[1])
                self.assertEqual(response[1]['record']['context'], {})
                self.assertEqual(owner.save(owner.record())[0], 403)
                master = self.admin.record()
                master['answers'].pop('consent.restrictions', None)
                master['answers'].update({k: answer('Yes') for k in ['consent.terms', 'consent.notes', 'consent.sharing', 'consent.no_limits']})
                self.assertEqual(self.admin.save(master)[0], 200)
                self.assertEqual(set(staff.record()['context']), {'business.name'})
        restrictive = copy.deepcopy(TERMS)
        restrictive['restrictions'] = 'Review the allowed subset before sharing'
        self.assertEqual(self.admin.request('/api/terms', {'terms': restrictive})[0], 200)
        self.current_agreement(self.admin)  # Current agreement does not clear a restriction.
        self.assert_source_held(staff)
        self.assert_source_held(owner)
        self.assertEqual(self.admin.request('/api/terms', {'terms': TERMS})[0], 200)
        self.assert_source_held(staff)  # Removing a restriction changes the terms too.
        self.current_agreement(self.admin)
        self.assertTrue(staff.record()['context'])

    def respondent_with_statement(self):
        self.seed()
        aid, staff, _ = self.assign()
        self.current_agreement(staff)
        own = staff.record()
        own['answers']['staff.work'] = answer('PRIVATE-RESPONDENT-145')
        self.assertEqual(staff.save(own)[0], 200)
        return aid, staff

    def test_return_policy_change_requires_current_respondent_agreement(self):
        aid, staff = self.respondent_with_statement()
        master_before = self.admin.record()
        original = server.policies.VERSION
        try:
            server.policies.VERSION = original + '-neutral-145'
            self.assert_return_held(aid)
            self.assertEqual(staff.record()['answers']['staff.work']['value'], 'PRIVATE-RESPONDENT-145')
            self.current_agreement(staff)
            code, returned, _ = self.admin.request('/api/returns?id=' + aid)
            self.assertEqual(code, 200, returned)
            self.assertEqual(returned['record']['answers']['staff.work']['value'], 'PRIVATE-RESPONDENT-145')
            self.assertEqual(self.admin.record(), master_before)
        finally:
            server.policies.VERSION = original

    def test_return_assignment_terms_and_restrictions_require_review_and_reagreement(self):
        aid, staff = self.respondent_with_statement()
        store = self.http.app.store
        a = store.assignment(aid)
        a['terms']['retention'] = 'Changed assignment retention 145'
        store.update_assignment(a)
        self.assert_return_held(aid)
        self.current_agreement(staff)
        self.assertEqual(self.admin.request('/api/returns?id=' + aid)[0], 200)
        a = store.assignment(aid)
        a['terms']['restrictions'] = 'No return until the permitted subset is reviewed'
        store.update_assignment(a)
        self.current_agreement(staff)
        self.assert_return_held(aid)
        private = copy.deepcopy(store.own(a))
        a['terms']['restrictions'] = 'None'
        store.update_assignment(a)
        self.assert_return_held(aid)
        self.assertEqual(store.own(a), private)
        self.current_agreement(staff)
        self.assertEqual(self.admin.request('/api/returns?id=' + aid)[0], 200)
        # Invalid applicable terms must fail closed without an answer object.
        a = store.assignment(aid)
        a['terms']['readers'] = ''
        store.update_assignment(a)
        code, body, _ = self.admin.request('/api/returns?id=' + aid)
        self.assertEqual(code, 400, body)
        self.assertEqual(set(body), {'error'})
        self.assertNotIn('PRIVATE-RESPONDENT-145', json.dumps(body))

    def test_return_choices_restrictions_revoke_and_owner_separation(self):
        aid, staff = self.respondent_with_statement()
        master = self.admin.record()
        for field, value in [('consent.terms', answer('No')), ('consent.notes', answer('No')),
                             ('consent.sharing', answer('No')), ('consent.sharing', answer('', 'unanswered')),
                             ('consent.notes', answer('', 'unanswered')),
                             ('consent.restrictions', answer('PRIVATE-RESPONDENT-145: review first'))]:
            with self.subTest(field=field, value=value):
                own = staff.record()
                own['answers'][field] = value
                self.assertEqual(staff.save(own)[0], 200)
                self.assert_return_held(aid)
                self.assertEqual(staff.record()['answers']['staff.work']['value'], 'PRIVATE-RESPONDENT-145')
                own = staff.record()
                own['answers'].pop('consent.restrictions', None)
                own['answers'].update({k: answer('Yes') for k in ['consent.terms', 'consent.notes', 'consent.sharing', 'consent.no_limits']})
                self.assertEqual(staff.save(own)[0], 200)
                self.assertEqual(self.admin.request('/api/returns?id=' + aid)[0], 200)
        self.assertEqual(self.admin.record(), master)
        self.assertEqual(self.admin.request('/api/revoke', {'id': aid})[0], 200)
        self.assertEqual(staff.request('/api/session')[0], 403)
        self.assertEqual(staff.request('/api/record')[0], 403)
        self.assertEqual(staff.save(own)[0], 403)
        # Link revocation preserves the existing managed archival-return rule.
        self.assertEqual(self.admin.request('/api/returns?id=' + aid)[0], 200)
        self.assertEqual(self.admin.record(), master)

    def test_output_formats_hold_on_stale_source_and_assignment_diagrams_hold(self):
        self.seed()
        aid, owner, _ = self.assign('owner')
        _, staff, _ = self.assign()
        self.current_agreement(owner)
        self.assertEqual(owner.request('/api/diagram?workflow=workflow-main&format=text')[0], 403)
        self.assertEqual(self.admin.request('/api/download-control', {'id': aid, 'enabled': True,
                         'workflows': ['workflow-main']})[0], 200)
        paths = ['/api/report', '/api/findings']
        paths += [route + '?format=' + fmt for route in ['/api/report', '/api/findings'] for fmt in ['html', 'json', 'pdf']]
        paths += ['/api/diagram?workflow=workflow-main&format=' + fmt for fmt in ['text', 'svg', 'png', 'pdf', 'zip']]
        for path in paths:
            code, body, _ = self.admin.request(path)
            if code == 400 and isinstance(body, dict) and 'unavailable' in body.get('error', ''):
                self.assertTrue('pdf' in path or 'png' in path, (path, body))
            else:
                self.assertEqual(code, 200, (path, body))
        changed = copy.deepcopy(TERMS)
        changed['purpose'] = 'Changed source purpose 145'
        self.assertEqual(self.admin.request('/api/terms', {'terms': changed})[0], 200)
        for path in paths:
            code, body, _ = self.admin.request(path)
            self.assertEqual(code, 403, (path, body))
            self.assertEqual(set(body), {'error'})
        self.assertEqual(owner.request('/api/diagram?workflow=workflow-main&format=text')[0], 403)
        self.current_agreement(self.admin)
        self.assertEqual(owner.request('/api/diagram?workflow=workflow-main&format=text')[0], 200)
        self.assertEqual(owner.request('/api/diagram?workflow=workflow-partial&format=text')[0], 403)
        self.assertEqual(staff.request('/api/diagram?workflow=workflow-main&format=text')[0], 403)
        a = self.http.app.store.assignment(aid)
        a['terms']['purpose'] = 'Changed assignment purpose 145'
        self.http.app.store.update_assignment(a)
        self.assertEqual(owner.request('/api/diagram?workflow=workflow-main&format=text')[0], 403)
        self.current_agreement(owner)
        self.assertEqual(owner.request('/api/diagram?workflow=workflow-main&format=text')[0], 200)

    def test_private_history_conflicts_import_restore_and_full_backup_survive_holds(self):
        aid, staff = self.respondent_with_statement()
        original = self.admin.record()
        stale = copy.deepcopy(original)
        current = self.admin.record()
        current['answers']['business.name'] = answer('Private current answer 145')
        self.assertEqual(self.admin.save(current)[0], 200)
        stale['answers']['business.name'] = answer('Private conflict answer 145')
        self.assertEqual(self.admin.save(stale)[0], 409)
        staff_stale = staff.record()
        self.assertEqual(staff.save(staff_stale)[0], 200)
        self.assertEqual(staff.save(staff_stale)[0], 409)
        changed = copy.deepcopy(TERMS)
        changed['storage'] = 'Changed neutral storage 145'
        self.assertEqual(self.admin.request('/api/terms', {'terms': changed})[0], 200)
        self.assertEqual(self.admin.request('/api/report')[0], 403)
        code, history, _ = self.admin.request('/api/history')
        self.assertEqual(code, 200, history)
        self.assertEqual(len(history['conflicts']), 2)
        for conflict in history['conflicts']:
            response = self.admin.request('/api/conflict?id=' + conflict['id'])
            self.assertEqual(response[0], 403 if conflict['assignment'] else 200)
        code, payload, _ = self.admin.request('/api/backup')
        self.assertEqual(code, 200)
        self.assertEqual(payload, self.admin.record())
        self.assertNotIn('PRIVATE-RESPONDENT-145', json.dumps(payload))
        # Complete SQLite recovery is distinct from the partial current-answer export.
        import sqlite3
        recovery_path = Path(self.temp.name) / 'private-recovery.sqlite3'
        db = sqlite3.connect(recovery_path)
        store = self.http.app.store
        try:
            with store.lock:
                store.db.backup(db)
                tables = ['revisions', 'acceptances', 'settings', 'assignments', 'returns', 'conflicts']
                for table in tables:
                    rows = store.db.execute('SELECT * FROM ' + table + ' ORDER BY rowid').fetchall()
                    self.assertTrue(rows, table)
                    self.assertEqual(db.execute('SELECT * FROM ' + table + ' ORDER BY rowid').fetchall(), rows, table)
        finally:
            db.close()
        reopened = server.Store(recovery_path)
        try:
            self.assertEqual(reopened.record(), store.record())
            self.assertEqual(reopened.own(reopened.assignment(aid)), store.own(store.assignment(aid)))
            self.assertEqual(reopened.setting('terms'), changed)
        finally:
            reopened.db.close()
        self.assertEqual(self.admin.request('/api/import', {'record': original, 'revision': self.admin.record()['revision']})[0], 200)
        self.assertFalse(any(k.startswith('consent.') for k in self.admin.record()['answers']))
        self.assertEqual(self.admin.request('/api/restore', {'target': original['revision'],
                         'revision': self.admin.record()['revision']})[0], 200)
        self.assertEqual(self.admin.record()['answers']['business.name'], original['answers']['business.name'])
        self.assertFalse(any(k.startswith('consent.') for k in self.admin.record()['answers']))
        self.assertEqual(staff.record()['answers']['staff.work']['value'], 'PRIVATE-RESPONDENT-145')

    def test_collection_terms_and_independent_consent(self):
        original = self.admin.record()
        record = model.new_record()
        record['answers'] = {'business.name': answer('Neutral business')}
        self.assertEqual(self.admin.save(record)[0], 400)
        self.assertEqual(self.admin.record(), original)
        self.terms()
        for state, value in [('unanswered', ''), ('answered', 'No'), ('answered', 'Discuss first')]:
            record['answers']['consent.notes'] = answer(value, state)
            self.assertEqual(self.admin.save(record)[0], 403)
            self.assertEqual(self.admin.record(), original)
        record['answers']['consent.notes'] = answer('Yes');record['answers']['consent.no_limits']=answer('Yes')
        record['answers']['consent.terms'] = answer('Yes')
        record['answers']['consent.terms_version'] = answer(server.policies.fingerprint(TERMS))
        code, saved, _ = self.admin.save(record)
        self.assertEqual(code, 200, saved)
        for field in ['consent.recording', 'consent.ai', 'consent.sharing']:
            self.assertNotIn(field, saved['record']['answers'])
        withdrawn = copy.deepcopy(saved['record'])
        withdrawn['answers']['consent.notes'] = answer('No')
        self.assertEqual(self.admin.save(withdrawn)[0], 200)
        self.assertEqual(self.admin.request('/api/report')[0], 403)
        withdrawn = self.admin.record()
        withdrawn['answers']['business.name'] = answer('New business answer blocked')
        self.assertEqual(self.admin.save(withdrawn)[0], 403)

    def test_staff_owner_canary_isolation_paths(self):
        master = self.seed()
        master['answers']['business.work'] = answer(CANARY)
        self.assertEqual(self.admin.save(master)[0], 200)
        _, staff, _ = self.assign()
        for path in ['/api/session', '/api/record', '/api/history', '/api/backup', '/api/report',
                     '/api/findings', '/api/conflict?id=missing', '/api/returns?id=missing',
                     '/api/assignments', '/api/diagram?workflow=all&format=text']:
            code, data, _ = staff.request(path)
            self.assertNotIn(CANARY, json.dumps(data), path)
            self.assertEqual(code, 200 if path in ['/api/session', '/api/record'] else 403, (path, data))
        own = staff.record()
        self.assertEqual(own['answers'], {})
        self.assertEqual(own['context'], {})
        self.assertEqual(own['workflows'], [])

    def test_shared_fields_frozen_context_withdrawal(self):
        self.seed()
        _, staff, _ = self.assign(shared=['business.name'])
        own = staff.record()
        self.assertEqual(set(own['context']), {'business.name'})
        self.assertNotIn('business.name', own['answers'])
        self.assertEqual(own['source_revision'], 1)
        master = self.admin.record()
        master['answers']['business.name'] = answer('Changed owner name')
        self.assertEqual(self.admin.save(master)[0], 200)
        self.assertEqual(staff.record()['context']['business.name']['value'], 'Sample Service Workshop')
        master = self.admin.record()
        master['answers']['consent.sharing'] = answer('No')
        self.assertEqual(self.admin.save(master)[0], 200)
        self.assertEqual(staff.record()['context'], {})
        self.assertIsNone(staff.record()['source_revision'])
        self.assertEqual(self.admin.request('/api/assign', {'name': 'Blocked', 'role': 'staff', 'fields': ['staff.work'],
                         'shared_fields': ['business.name'], 'sharing': 'Yes', 'terms': TERMS})[0], 403)

    def test_staff_permissions_return_separation_escalation_revoke(self):
        master = self.seed()
        aid, staff, key = self.assign()
        own = staff.record()
        own['answers'] = {'staff.work': answer('Independent staff statement'), 'consent.notes': answer('No')}
        self.assertEqual(staff.save(own)[0], 403)
        own['answers']['consent.notes'] = answer('Yes');own['answers']['consent.no_limits']=answer('Yes')
        own['answers']['consent.terms'] = answer('Yes')
        own['answers']['consent.terms_version'] = answer(server.policies.fingerprint(TERMS))
        self.assertEqual(staff.save(own)[0], 200)
        self.assertEqual(self.admin.request('/api/returns?id=' + aid)[0], 403)
        self.assertEqual(self.admin.record(), master)
        own = staff.record()
        own['answers']['consent.sharing'] = answer('Yes')
        self.assertEqual(staff.save(own)[0], 200)
        code, result, _ = self.admin.request('/api/returns?id=' + aid)
        self.assertEqual(code, 200, result)
        self.assertEqual(result['record']['answers']['staff.work']['value'], 'Independent staff statement')
        self.assertEqual(self.admin.record(), master)
        for change in ['owner-field', 'workflow', 'review']:
            invalid = staff.record()
            if change == 'owner-field': invalid['answers']['business.name'] = answer('Escalation')
            elif change == 'workflow': invalid['workflows'] = fixture()['workflows']
            else: invalid['review']['next'] = 'Attempt workflow-adjacent record mutation'
            # A respondent review is permitted only if explicitly represented in their form.
            expected = 400 if change != 'review' else 400
            self.assertEqual(staff.save(invalid)[0], expected, change)
        own = staff.record()
        own['answers']['consent.sharing'] = answer('No')
        self.assertEqual(staff.save(own)[0], 200)
        self.assertEqual(self.admin.request('/api/returns?id=' + aid)[0], 403)
        self.assertEqual(self.admin.request('/api/revoke', {'id': aid})[0], 200)
        self.assertEqual(staff.request('/api/record')[0], 403)
        anonymous = urllib.request.build_opener()
        with self.assertRaises(urllib.error.HTTPError) as error:
            anonymous.open(self.base + '/access?key=' + key)
        self.assertEqual(error.exception.code, 403)

    def test_explicit_owner_workflow_copy_return_and_scope(self):
        master=self.seed();master['answers']['business.work']=answer(CANARY);self.admin.save(master);before=self.admin.record()
        data=dict(name='Owner workflow reviewer',role='owner',fields=[],shared_fields=[],workflow_ids=['workflow-main'],sharing='Yes',terms=TERMS)
        code,created,_=self.admin.request('/api/assign',data);self.assertEqual(code,200,created)
        owner=Client(self.base,created['url'].split('key=')[1]);session=owner.request('/api/session')[1]
        self.assertTrue(session['editable_workflows']);self.assertNotIn(CANARY,json.dumps(session));self.assertEqual([w['id'] for w in session['record']['workflows']],['workflow-main'])
        r=owner.record();r['answers']['consent.notes']=answer('No');self.assertEqual(owner.save(r)[0],200)
        r=owner.record();r['answers']['consent.notes']=answer('Yes');r['answers']['consent.no_limits']=answer('Yes');r['answers']['consent.terms']=answer('Yes');r['answers']['consent.terms_version']=answer(server.policies.fingerprint(TERMS));r['answers']['consent.sharing']=answer('Yes');r['workflows'][0]['tasks'][0]['outputs']='Respondent correction'
        code,saved,_=owner.save(r);self.assertEqual(code,200,saved);self.assertEqual(self.admin.record(),before)
        code,returned,_=self.admin.request('/api/returns?id='+created['id']);self.assertEqual(code,200,returned);self.assertEqual(returned['record']['workflows'][0]['tasks'][0]['outputs'],'Respondent correction')
        r=owner.record();r['workflows'].append(copy.deepcopy(before['workflows'][1]));self.assertEqual(owner.save(r)[0],403)
        r=self.admin.record();r['answers']['consent.sharing']=answer('No');self.admin.save(r);self.assertEqual(owner.record()['workflows'],[])
        self.assertEqual(owner.save(owner.record())[0],403)
        data['role']='staff';data['fields']=['staff.work'];self.assertEqual(self.admin.request('/api/assign',data)[0],400)

    def test_owner_downloads_selected_workflow_only_and_withdrawal(self):
        self.seed()
        aid, owner, _ = self.assign('owner')
        self.assertEqual(owner.request('/api/diagram?workflow=workflow-main&format=text')[0], 403)
        self.assertEqual(self.admin.request('/api/download-control', {'id': aid, 'enabled': True, 'workflows': ['workflow-main']})[0], 200)
        own=owner.record();own['answers']['consent.terms']=answer('Yes');own['answers']['consent.terms_version']=answer(server.policies.fingerprint(TERMS));own['answers']['consent.notes']=answer('Yes');own['answers']['consent.no_limits']=answer('Yes');self.assertEqual(owner.save(own)[0],200)
        code, result, _ = owner.request('/api/diagram?workflow=workflow-main&format=text')
        self.assertEqual(code, 200, result)
        self.assertNotIn(b'Sample Service Workshop', result)
        self.assertIn(b'General service request', result)
        self.assertEqual(owner.request('/api/diagram?workflow=workflow-partial&format=text')[0], 403)
        code, result, _ = owner.request('/api/diagram?workflow=all&format=svg')
        self.assertEqual(code, 200, result)
        with zipfile.ZipFile(io.BytesIO(result)) as archive:
            index = json.loads(archive.read('index.json'))
            self.assertEqual([w['id'] for w in index['workflows']], ['workflow-main'])
        master = self.admin.record()
        master['answers']['consent.sharing'] = answer('No')
        self.assertEqual(self.admin.save(master)[0], 200)
        self.assertEqual(owner.request('/api/diagram?workflow=workflow-main&format=text')[0], 403)

    def test_csrf_origin_host_and_unauthed_access(self):
        self.seed()
        before = self.admin.record()
        payload = {'record': before, 'revision': before['revision']}
        for headers in [{'X-CSRF-Token': ''}, {'X-CSRF-Token': 'wrong'}, {'Origin': 'https://other.example'},
                        {'Host': 'other.example'}]:
            self.assertEqual(self.admin.request('/api/save', payload, headers)[0], 403, headers)
            self.assertEqual(self.admin.record(), before)
        self.assertEqual(self.admin.request('/api/record', headers={'Origin': 'https://other.example'})[0], 403)
        with self.assertRaises(urllib.error.HTTPError) as error:
            urllib.request.urlopen(self.base + '/api/record')
        self.assertEqual(error.exception.code, 403)
        code, _, headers = self.admin.request('/api/record')
        self.assertEqual(headers['Cache-Control'], 'no-store')
        self.assertIn("frame-ancestors 'none'", headers['Content-Security-Policy'])

    def test_restrictions_hold_outputs_and_shared_context(self):
        self.seed()
        _, staff, _ = self.assign(shared=['business.name'])
        restrictive = copy.deepcopy(TERMS)
        restrictive['restrictions'] = 'Owner review required before sharing any output'
        self.assertEqual(self.admin.request('/api/terms', {'terms': restrictive})[0], 200)
        self.assertEqual(staff.record()['context'], {})
        for path in ['/api/report', '/api/diagram?format=text']:
            self.assertEqual(self.admin.request(path)[0], 403)
        self.assertEqual(self.admin.request('/api/assign', {'name': 'Blocked context', 'role': 'staff',
                 'fields': ['staff.work'], 'shared_fields': ['business.name'], 'sharing': 'Yes', 'terms': TERMS})[0], 403)
        self.assertEqual(self.admin.request('/api/terms', {'terms': TERMS})[0], 200)
        record = self.admin.record()
        record['answers']['consent.restrictions'] = answer('No copies until separately checked')
        self.assertEqual(self.admin.save(record)[0], 200)
        self.assertEqual(self.admin.request('/api/report')[0], 403)
        self.assertEqual(staff.record()['context'], {})

    def test_client_cannot_change_managed_access_or_outputs(self):
        self.seed()
        aid, owner, _ = self.assign('owner')
        before = self.admin.record()
        for path, body in [('/api/terms', {'terms': TERMS}), ('/api/revoke', {'id': aid}),
                           ('/api/download-control', {'id': aid, 'enabled': True, 'workflows': ['workflow-main']}),
                           ('/api/restore', {'target': 0, 'revision': before['revision']}),
                           ('/api/import', {'record': before, 'revision': before['revision']}),
                           ('/api/assign', {'role': 'owner'})]:
            self.assertEqual(owner.request(path, body)[0], 403, path)
            self.assertEqual(self.admin.record(), before)

    def test_save_reopen_conflict_kept_restore_resets_permissions(self):
        original = self.seed()
        stale = copy.deepcopy(original)
        current = copy.deepcopy(original)
        current['answers']['business.name'] = answer('Current neutral answer')
        self.assertEqual(self.admin.save(current)[0], 200)
        stale['answers']['business.name'] = answer('Stale neutral correction')
        self.assertEqual(self.admin.save(stale)[0], 409)
        self.assertEqual(self.admin.record()['answers']['business.name']['value'], 'Current neutral answer')
        code, history, _ = self.admin.request('/api/history')
        self.assertEqual(code, 200, history)
        self.assertEqual([r['revision'] for r in history['revisions']], [2, 1, 0])
        self.assertEqual(len(history['conflicts']), 1)
        code, conflict, _ = self.admin.request('/api/conflict?id=' + history['conflicts'][0]['id'])
        self.assertEqual(code, 200, conflict)
        self.assertEqual(conflict['record']['answers']['business.name']['value'], 'Stale neutral correction')
        self.assertEqual(self.admin.request('/api/restore', {'revision': 2, 'target': 1})[0], 200)
        restored = self.admin.record()
        self.assertEqual(restored['revision'], 3)
        self.assertEqual(restored['answers']['business.name'], original['answers']['business.name'])
        self.assertFalse(any(k.startswith('consent.') for k in restored['answers']))
        self.assertEqual(self.admin.request('/api/report')[0], 403)
        reopener = server.Store(self.path)
        try: self.assertEqual(reopener.record(), restored)
        finally: reopener.db.close()

    def test_server_restart_keeps_versions_terms_and_assignments(self):
        original = self.seed()
        aid, staff, key = self.assign()
        own = staff.record()
        own['answers'] = {'consent.notes': answer('Yes'), 'consent.no_limits': answer('Yes'), 'consent.sharing': answer('Yes'),
        'consent.terms': answer('Yes'), 'consent.terms_version': answer(server.policies.fingerprint(TERMS)),
                          'staff.work': answer('Return retained over local server restart')}
        self.assertEqual(staff.save(own)[0], 200)
        self.http.shutdown()
        self.thread.join(timeout=5)
        self.http.server_close()
        self.http.app.store.db.close()
        self.http = server.make_server(self.path, 0)
        self.thread = threading.Thread(target=self.http.serve_forever, daemon=True)
        self.thread.start()
        self.base = 'http://127.0.0.1:' + str(self.http.server_port)
        self.admin = Client(self.base, self.http.app.admin_key)
        self.assertEqual(self.admin.record(), original)
        _, session, _ = self.admin.request('/api/session')
        self.assertEqual(session['terms'], TERMS)
        reopened_staff = Client(self.base, key)
        self.assertEqual(reopened_staff.record()['answers']['staff.work']['value'], 'Return retained over local server restart')
        code, returned, _ = self.admin.request('/api/returns?id=' + aid)
        self.assertEqual(code, 200, returned)
        self.assertEqual(returned['record']['revision'], 1)
        self.assertEqual(self.admin.request('/api/revoke', {'id': aid})[0], 200)
        self.assertEqual(reopened_staff.request('/api/record')[0], 403)

    def test_malformed_unsupported_import_export_no_mutation(self):
        self.seed()
        before = self.admin.record()
        for raw in [b'{', b'\xff', b'null', b'[]']:
            code, result, _ = self.admin.request('/api/save', raw=raw)
            self.assertIn(code, [400], (raw, result))
            self.assertEqual(self.admin.record(), before)
        self.assertEqual(self.admin.request('/api/save', raw=b'{}', headers={'Content-Type': 'text/html'})[0], 400)
        for value in ['<html>legacy saved form</html>', {'schema': 'legacy-0', 'revision': 1},
                      {**before, 'unknown_extension': 'unsupported'}]:
            code, result, _ = self.admin.request('/api/import', {'record': value, 'revision': before['revision']})
            self.assertEqual(code, 400, result)
            self.assertEqual(self.admin.record(), before)
        self.assertEqual(self.admin.request('/api/diagram?format=html')[0], 400)
        self.assertEqual(self.admin.request('/api/report?format=exe')[0], 400)
        self.assertEqual(self.admin.record(), before)
        code, result, _ = self.admin.request('/api/import', {'record': before, 'revision': before['revision']})
        self.assertEqual(code, 200, result)
        self.assertFalse(any(k.startswith('consent.') for k in result['record']['answers']))

    def test_staff_conflicts_not_owner_overwrite(self):
        master = self.seed()
        aid, staff, _ = self.assign()
        own = staff.record()
        own['answers'] = {'consent.notes': answer('Yes'), 'consent.no_limits': answer('Yes'), 'consent.sharing': answer('Yes'),
        'consent.terms': answer('Yes'), 'consent.terms_version': answer(server.policies.fingerprint(TERMS)), 'staff.work': answer('First')}
        self.assertEqual(staff.save(own)[0], 200)
        own['answers']['staff.work'] = answer('Conflict copy')
        self.assertEqual(staff.save(own)[0], 409)
        _, history, _ = self.admin.request('/api/history')
        self.assertEqual(history['conflicts'][0]['assignment'], aid)
        self.assertEqual(self.admin.request('/api/conflict?id=' + history['conflicts'][0]['id'])[0], 403)
        self.assertEqual(self.admin.record(), master)
        self.assertEqual(staff.record()['answers']['staff.work']['value'], 'First')


class ModelChecks(unittest.TestCase):
    def test_complex_graph_roundtrip_stable_links(self):
        record = fixture()
        self.assertEqual(model.validate(json.loads(json.dumps(record))), record)
        workflow = record['workflows'][0]
        self.assertEqual({c['kind'] for c in workflow['connections']}, {'next','parallel','conditional','related','return','finished','unknown'})
        self.assertEqual(workflow['tasks'][0]['contributions'][0]['person'], 'person-coordinator')
        self.assertEqual(workflow['tasks'][0]['contributions'][0]['tool'], 'tool-tracker')
        self.assertEqual(len(workflow['tasks'][0]['contributions']), 4)
        self.assertEqual(record['tools'][0]['connected_ai'], model.UNKNOWN)
        self.assertEqual(record['workflows'][1]['purpose'], '')
        renamed = copy.deepcopy(record)
        renamed['people'][0]['name'] = 'Renamed coordinator'
        renamed['tools'][0]['name'] = 'Renamed tool'
        self.assertEqual(model.validate(renamed)['workflows'], record['workflows'])

    def test_one_level_completion_rules_and_invalid_links(self):
        original = fixture()
        rules = {t['completion_rule'] for t in original['workflows'][0]['tasks'] if t['parent']=='' and t['completion_rule']}
        self.assertEqual(rules, {'All subtasks','Any one','A particular combination',model.UNKNOWN})
        for case in ['nested', 'self', 'missing-person', 'missing-tool', 'missing-material', 'missing-task', 'duplicate-id', 'invalid-rule', 'invalid-target', 'invalid-kind', 'missing-improvement-task', 'cross-workflow-improvement-task']:
            record = copy.deepcopy(original)
            tasks = record['workflows'][0]['tasks']
            if case == 'nested': tasks[3]['parent'] = tasks[2]['id']
            if case == 'self': tasks[0]['parent'] = tasks[0]['id']
            if case == 'missing-person': tasks[0]['contributions'][0]['person'] = 'absent'
            if case == 'missing-tool': tasks[0]['contributions'][0]['tool'] = 'absent'
            if case == 'missing-material': tasks[0]['material_links'][0]['material'] = 'absent'
            if case == 'missing-task': record['workflows'][0]['connections'][0]['from'] = 'absent'
            if case == 'duplicate-id': tasks[0]['id'] = record['people'][0]['id']
            if case == 'invalid-rule': tasks[0]['completion_rule'] = 'Random rule'
            if case == 'invalid-target': record['workflows'][0]['connections'][0]['to'] = 'absent'
            if case == 'invalid-kind': record['workflows'][0]['connections'][0]['kind'] = 'automatic'
            if case == 'missing-improvement-task': record['improvements'][0]['task'] = 'absent'
            if case == 'cross-workflow-improvement-task': record['improvements'][0]['task'] = 'task-partial'
            with self.subTest(case=case), self.assertRaises(ValueError): model.validate(record)

    def test_unknown_unanswered_no_and_conditional_business_ai(self):
        record = fixture()
        self.assertEqual(record['answers']['ai.personal'], answer('No'))
        permitted = model.permitted(record)
        self.assertNotIn('ai.tried', permitted['answers'])
        self.assertEqual(permitted['answers']['ai.business'], answer('Yes'))
        self.assertIn('ai.business.detail', permitted['answers'])
        self.assertEqual(record['answers']['work.marketing'], answer('', 'unknown'))
        self.assertEqual(record['answers']['tools.overview'], answer('', 'unanswered'))
        self.assertEqual(record['answers']['work.people'], answer('', 'deferred'))
        for state in model.STATES:
            record['answers']['business.work'] = answer('Statement retained', state)
            self.assertEqual(model.validate(record)['answers']['business.work']['state'], state)
        record['answers']['business.priority_1'] = answer('Sales and customer relationships')
        record['answers']['business.priority_2'] = answer('Sales and customer relationships')
        with self.assertRaises(ValueError): model.validate(record)
        record['answers']['business.priority_2'] = answer('Operations, jobs and service delivery')
        record['answers']['frustrations.kinds'] = answer([model.UNKNOWN, 'Replying to the same questions'])
        with self.assertRaises(ValueError): model.validate(record)

    def test_long_input_urls_and_no_unknown_fields(self):
        for url in ['http://example.com', 'https://example.com/account?token=private', 'https://me:secret@example.com',
                    'https://example.com/#private', 'javascript:alert(1)', 'https://example.com/private login',
                    'https://127.0.0.1', 'https://localhost', 'https://192.168.1.1', 'https://[::1]',
                    'https://10.0.0.1/help']:
            record = fixture()
            record['tools'][0]['website'] = url
            with self.subTest(url=url), self.assertRaises(ValueError): model.validate(record)
        record = fixture()
        record['answers']['business.work'] = answer('A' * 12000)
        self.assertEqual(len(model.validate(record)['answers']['business.work']['value']), 12000)
        record['answers']['business.work'] = answer('A' * 12001)
        with self.assertRaises(ValueError): model.validate(record)
        record = fixture()
        record['answers']['nonexistent'] = answer('Unsupported')
        with self.assertRaises(ValueError): model.validate(record)

    def test_full_followup_retained_explicit_not_migration(self):
        full = json.loads((ROOT / 'full-questions.json').read_text())
        questions = [q for section in full['sections'] for q in section['questions']]
        descriptors = {d['id']: d for d in model.FIELDS}
        record = model.new_record()
        for question in questions:
            self.assertIn(question['id'], descriptors)
            self.assertTrue(descriptors[question['id']]['followup'])
            if question['id']=='CE-Q01-03':
                self.assertIn('work arrangement and location',descriptors[question['id']]['label'])
                self.assertEqual(question['title'],'Where do you work?')
            else:self.assertEqual(descriptors[question['id']]['label'], question['title'])
            record['answers'][question['id']] = answer('Neutral follow-up statement for ' + question['id'])
        self.assertEqual(model.validate(record)['answers'], record['answers'])
        self.assertEqual(descriptors['CE-Q01-01']['reuse_of'],'business.work')


class RecordingResult(unittest.TextTestResult):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.rows = []

    def addSuccess(self, test):
        super().addSuccess(test)
        self.rows.append({'test': test.id(), 'status': 'passed'})

    def addFailure(self, test, err):
        super().addFailure(test, err)
        self.rows.append({'test': test.id(), 'status': 'failed', 'detail': self._exc_info_to_string(err, test)})

    def addError(self, test, err):
        super().addError(test, err)
        self.rows.append({'test': test.id(), 'status': 'error', 'detail': self._exc_info_to_string(err, test)})


if __name__ == '__main__':
    (ROOT / 'Tests').mkdir(exist_ok=True)
    (ROOT / 'Tests/neutral-record.json').write_text(json.dumps(fixture(), ensure_ascii=False, indent=2) + '\n')
    started = time.time()
    result = unittest.TextTestRunner(verbosity=2, resultclass=RecordingResult).run(unittest.defaultTestLoader.loadTestsFromModule(__import__(__name__)))
    report = {'scope': 'Neutral localhost API and managed model checks', 'fixture': 'Tests/neutral-record.json',
              'client_data_used': False, 'network': 'Loopback only; ephemeral ports and temporary SQLite databases',
              'source_hashes': {name: hashlib.sha256((ROOT/name).read_bytes()).hexdigest() for name in ['model.py','server.py','full-questions.json','test_app.py']},
              'run_seconds': round(time.time()-started, 3), 'tests_run': result.testsRun,
              'passed': result.wasSuccessful(), 'results': result.rows,
              'limits': ['No real participant trial', 'No remote or production deployment test',
                         'API tests do not verify rendered UI, PDF/PNG visual layout, or every export detail',
                         'No independent security audit or penetration test',
                         'Restart test creates a fresh HTTP server and Store in the same Python process, not an operating-system process restart',
                         'No backup/recovery simulation beyond local server and SQLite reopen']}
    (ROOT / 'Tests/API_RESULTS.json').write_text(json.dumps(report, ensure_ascii=False, indent=2) + '\n')
    raise SystemExit(0 if result.wasSuccessful() else 1)

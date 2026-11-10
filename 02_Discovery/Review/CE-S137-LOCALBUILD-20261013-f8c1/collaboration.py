"""Opt-in response collaboration. Credentials identify access, not verified people."""
import copy
import hashlib
import json
import secrets
import time
import model

TTL = 30
COLLECTIONS = {'people','tools','materials','workflows','improvements','accounts','tasks','connections','contributions','material_links','handovers'}
SCHEMA = '''
CREATE TABLE IF NOT EXISTS collaboration_business (singleton INTEGER PRIMARY KEY CHECK(singleton=1), business TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS collaboration_responses (response TEXT PRIMARY KEY, business TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS field_versions (response TEXT, field TEXT, version INTEGER NOT NULL, PRIMARY KEY(response,field));
CREATE TABLE IF NOT EXISTS field_locks (response TEXT, field TEXT, editor TEXT, principal TEXT, label TEXT, expires REAL, PRIMARY KEY(response,field));
CREATE TABLE IF NOT EXISTS answer_changes (id INTEGER PRIMARY KEY AUTOINCREMENT, response TEXT, revision INTEGER, field TEXT, before_value TEXT, after_value TEXT, principal TEXT, label TEXT, created REAL, restored_from INTEGER);
CREATE TABLE IF NOT EXISTS field_operations (response TEXT, principal TEXT, operation TEXT, fingerprint TEXT, revision INTEGER, PRIMARY KEY(response,principal,operation));
'''


def encoded(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(',', ':'))


def flatten(record):
    """Answer objects are atomic; repeated objects use IDs, never array positions."""
    result = {}
    def walk(value, path):
        if path == 'answers':
            for key, answer in value.items(): result['answers/' + key] = answer
        elif isinstance(value, dict):
            for key, child in value.items():
                if key != 'id': walk(child, path + '/' + key if path else key)
        elif isinstance(value, list) and path.split('/')[-1] in COLLECTIONS:
            result[path + '/$items'] = [x['id'] for x in value]
            for child in value: walk(child, path + '/@' + child['id'])
        else: result[path] = value
    for key in ['answers', 'people', 'tools', 'materials', 'workflows', 'improvements', 'review']:
        walk(record[key], key)
    return result


def locate(record, field):
    if not isinstance(field, str) or len(field) > 1000: raise ValueError('Choose a valid field.')
    parts = field.split('/')
    if not parts or parts[0] not in ['answers', 'people', 'tools', 'materials', 'workflows', 'improvements', 'review']:
        raise ValueError('This field is not part of the response.')
    node = record
    for part in parts[:-1]:
        if part.startswith('@') and isinstance(node, list):
            node = next((x for x in node if x['id'] == part[1:]), None)
        elif isinstance(node, dict): node = node.get(part)
        else: node = None
        if node is None: raise ValueError('This repeated entry no longer exists. Your draft is kept.')
    return node, parts[-1]


def value_at(record, field):
    node, key = locate(record, field)
    if key == '$items' and isinstance(node, list): return [x['id'] for x in node]
    if not isinstance(node, dict) or key == 'id': raise ValueError('Choose an editable field.')
    return copy.deepcopy(node.get(key))


def put(record, field, value, operation='set'):
    node, key = locate(record, field)
    if operation == 'add' and key == '$items' and isinstance(node, list):
        if not isinstance(value, dict): raise ValueError('An entry needs its own stable reference.')
        model.ident(value.get('id'))
        if any(x['id'] == value['id'] for x in node): raise ValueError('This entry already exists.')
        node.append(copy.deepcopy(value)); return
    if operation != 'set' or key == '$items' or not isinstance(node, dict) or key == 'id':
        raise ValueError('Use Add entry for a new repeated entry. Existing entries cannot be replaced as a list.')
    if value is None: node.pop(key, None)
    else: node[key] = copy.deepcopy(value)


class Rejected(Exception):
    def __init__(self, message, status=409, **details):
        self.status = status
        self.payload = dict(error=message, **details)


class Collaboration:
    def __init__(self, app):
        self.app = app
        self.store = app.store
        self.db = self.store.db
        self.db.executescript(SCHEMA)
        self.db.commit()
        # One database is one business. A response also has its own assignment ID.
        with self.db:
            self.db.execute('INSERT OR IGNORE INTO collaboration_business VALUES (1,?)', ('b_' + secrets.token_hex(16),))
        self.business = self.db.execute('SELECT business FROM collaboration_business WHERE singleton=1').fetchone()[0]

    def enabled(self, response):
        return bool(self.db.execute('SELECT 1 FROM collaboration_responses WHERE response=? AND business=?', (response, self.business)).fetchone())

    def identity(self, session, assignment):
        if session['role'] == 'admin': return 'admin', 'Brad (admin access)'
        return 'assignment:' + assignment['id'], assignment['name'] + ' (assigned link)'

    def scope(self, session, response):
        assignment = self.store.assignment(response)
        if not assignment or not assignment['active'] or not self.enabled(response):
            raise PermissionError('This shared response is unavailable.')
        if session['role'] != 'admin' and session['id'] != response:
            raise PermissionError('This response is outside your assigned access.')
        if session['role'] == 'admin': self.app.check_sharing(self.store.own(assignment), assignment)
        return assignment

    def clean(self, assignment):
        own = self.store.own(assignment)
        source = self.app.visible(assignment) if own['revision'] == 0 else own
        return {k: copy.deepcopy(source[k]) for k in model.new_record()}

    def check_field(self, session, assignment, field):
        record = self.clean(assignment)
        if field.startswith('answers/'):
            if field[8:] not in {d['id'] for d in self.app.visible_fields(assignment)}:
                raise PermissionError('This question is outside this response.')
            if session['role'] == 'admin' and field[8:].startswith('consent.'):
                raise PermissionError('Only the client may change their permission choices.')
        else:
            if assignment['role'] != 'owner' or not assignment.get('workflow_record'):
                raise PermissionError('Repeated workflow fields are not assigned to this response.')
            self.app.permitted(self.store.record())
            if model.choice(self.store.record(), 'sharing') != 'Yes': raise PermissionError('Workflow sharing is on hold.')
            if field.split('/')[0] not in ['people', 'tools', 'materials', 'workflows']:
                raise PermissionError('This response may return assigned workflow corrections only.')
            # Accept existing leaves only. Additions have a dedicated collection field.
            if field not in flatten(record): raise ValueError('This field does not exist in this response.')
        value_at(record, field)

    def version(self, response, field):
        row = self.db.execute('SELECT version FROM field_versions WHERE response=? AND field=?', (response, field)).fetchone()
        return row[0] if row else 0

    def locks(self, response):
        return [dict(field=r[0], editor=r[1], principal=r[2], label=r[3], expires=r[4]) for r in self.db.execute(
            'SELECT field,editor,principal,label,expires FROM field_locks WHERE response=? AND expires>?', (response, time.time()))]

    def snapshot(self, session, assignment):
        visible = self.app.visible(assignment)
        business_name = visible['answers'].get('business.name', {}).get('value') or visible.get('context', {}).get('business.name', {}).get('value') or 'Assigned business ' + self.business[:8]
        return dict(record=visible, completeness=self.app.completeness(assignment, visible), versions=dict(self.db.execute('SELECT field,version FROM field_versions WHERE response=?', (assignment['id'],))),
                    locks=self.locks(assignment['id']), business=self.business, response=assignment['id'], name=assignment['name'],
                    business_name=business_name,
                    server_time=time.time(), terms=self.app.terms(assignment), terms_hash=__import__('policies').fingerprint(self.app.terms(assignment)), terms_version=self.app.accepted(self.store.own(assignment), assignment))

    def editor(self, session, data):
        editor = data.get('editor')
        if editor not in session.get('editors', set()): raise PermissionError('Reopen this response to begin a new editing session. Your draft is kept.')
        return editor

    def acquire(self, session, assignment, data):
        editor = self.editor(session, data); field = data.get('field'); self.check_field(session, assignment, field)
        principal, label = self.identity(session, assignment)
        now = time.time(); response = assignment['id']
        try:
            self.db.execute('BEGIN IMMEDIATE')
            self.scope(session, response)
            row = self.db.execute('SELECT editor,label,expires FROM field_locks WHERE response=? AND field=?', (response, field)).fetchone()
            if row and row[2] > now and row[0] != editor:
                raise Rejected(row[1] + ' is editing this field. You can read it and try again shortly.', field=field, locked=True)
            self.db.execute('INSERT OR REPLACE INTO field_locks VALUES (?,?,?,?,?,?)', (response, field, editor, principal, label, now + TTL))
            self.db.commit()
        except Exception:
            self.db.rollback(); raise
        return dict(field=field, expires=now + TTL, version=self.version(response, field), value=value_at(self.clean(assignment), field))

    def retain_conflict(self, response, data, current):
        with self.db:
            self.db.execute('INSERT INTO conflicts VALUES (?,?,?,?,?,?)', (secrets.token_hex(12), response, time.time(), -1, current, encoded(data)))

    def patch(self, session, assignment, data):
        editor = self.editor(session, data); response = assignment['id']; principal, label = self.identity(session, assignment)
        operation_id = model.ident(data.get('operation')); changes = data.get('changes')
        if not isinstance(changes, list) or not 1 <= len(changes) <= 30: raise ValueError('Save between one and thirty changed fields.')
        fingerprint = hashlib.sha256(encoded(changes).encode()).hexdigest()
        previous = self.db.execute('SELECT fingerprint,revision FROM field_operations WHERE response=? AND principal=? AND operation=?', (response, principal, operation_id)).fetchone()
        if previous:
            if previous[0] != fingerprint: raise ValueError('A retry must keep the original changes.')
            return self.snapshot(session, assignment) | dict(confirmed_revision=previous[1], retried=True)
        current = self.clean(assignment); candidate = copy.deepcopy(current); touched = set(); restored = None
        # BEGIN IMMEDIATE makes checks and writes one transaction, including other processes.
        try:
            self.db.execute('BEGIN IMMEDIATE')
            self.scope(session, response)
            previous = self.db.execute('SELECT fingerprint,revision FROM field_operations WHERE response=? AND principal=? AND operation=?', (response, principal, operation_id)).fetchone()
            if previous:
                if previous[0] != fingerprint: raise ValueError('A retry must keep the original changes.')
                self.db.commit()
                return self.snapshot(session, assignment) | dict(confirmed_revision=previous[1], retried=True)
            current = self.clean(assignment); candidate = copy.deepcopy(current)
            for change in changes:
                if not isinstance(change, dict) or set(change) - {'field', 'version', 'value', 'kind', 'restore'}: raise ValueError('Invalid field change.')
                field = change.get('field'); self.check_field(session, assignment, field)
                if field in touched: raise ValueError('Save each field once.')
                touched.add(field)
                version = self.version(response, field)
                if type(change.get('version')) is not int or change['version'] != version:
                    raise Rejected('A newer answer was saved. Compare it with your draft before trying again.', field=field, current=value_at(current, field), version=version)
                lock = self.db.execute('SELECT editor,expires FROM field_locks WHERE response=? AND field=?', (response, field)).fetchone()
                if not lock or lock[0] != editor or lock[1] <= time.time(): raise Rejected('Your editing time expired. Your draft is kept while editing access is renewed.', field=field, expired=True)
                value = change.get('value'); kind = change.get('kind', 'set')
                if 'restore' in change:
                    if session['role'] != 'admin': raise PermissionError('Only Clarity Engine may restore an earlier answer.')
                    row = self.db.execute('SELECT after_value FROM answer_changes WHERE id=? AND response=? AND field=?', (change['restore'], response, field)).fetchone()
                    if not row: raise ValueError('This earlier answer is outside this response.')
                    value = json.loads(row[0]); restored = change['restore']
                put(candidate, field, value, kind)
            graph = bool(assignment['role'] == 'owner' and assignment.get('workflow_record'))
            allowed = [d['id'] for d in self.app.visible_fields(assignment)]
            candidate = model.validate(candidate, allowed, assigned=not graph, baseline=self.store.own(assignment))
            if graph and {w['id'] for w in candidate['workflows']} != set(assignment['workflow_ids']): raise PermissionError('Keep the explicitly assigned workflows.')
            if any(not field.startswith('answers/consent.') for field in touched):
                self.app.check_terms(self.app.terms(assignment))
                if not self.app.accepted(candidate, assignment) or model.choice(candidate, 'notes') != 'Yes':
                    raise PermissionError('The client must agree to the current terms before discovery answers can change.')
            # No context or source data is written back. Own returns remain separate.
            candidate['revision'] = self.store.own(assignment)['revision'] + 1
            now = time.time()
            self.db.execute('INSERT INTO returns VALUES (?,?,?,?)', (response, candidate['revision'], now, encoded(candidate)))
            before, after = flatten(current), flatten(candidate)
            # Record canonical changes too, such as newly added default object properties.
            for field in sorted(set(before) | set(after)):
                if before.get(field) == after.get(field): continue
                self.db.execute('INSERT OR REPLACE INTO field_versions VALUES (?,?,?)', (response, field, candidate['revision']))
                # Initial value plus each later value makes both sides restorable.
                if not self.db.execute('SELECT 1 FROM answer_changes WHERE response=? AND field=?', (response, field)).fetchone():
                    self.db.execute('INSERT INTO answer_changes(response,revision,field,before_value,after_value,principal,label,created) VALUES (?,?,?,?,?,?,?,?)', (response, current['revision'], field, 'null', encoded(before.get(field)), 'legacy', 'Earlier saved response (editor not recorded)', now))
                self.db.execute('INSERT INTO answer_changes(response,revision,field,before_value,after_value,principal,label,created,restored_from) VALUES (?,?,?,?,?,?,?,?,?)', (response, candidate['revision'], field, encoded(before.get(field)), encoded(after.get(field)), principal, label, now, restored))
            if self.app.accepted(candidate, assignment) and not self.app.accepted(current, assignment):
                import policies
                self.db.execute('INSERT INTO acceptances VALUES (?,?,?,?,?)', (response, candidate['revision'], now, policies.fingerprint(self.app.terms(assignment)), encoded(dict(policies=policies.bundle(), terms=self.app.terms(assignment), principal=principal, label=label))))
            self.db.execute('INSERT INTO field_operations VALUES (?,?,?,?,?)', (response, principal, operation_id, fingerprint, candidate['revision']))
            self.db.commit()
        except Rejected as error:
            self.db.rollback(); self.retain_conflict(response, data, self.store.own(assignment)['revision']); raise error
        except Exception:
            self.db.rollback(); raise
        return self.snapshot(session, assignment) | dict(confirmed_revision=candidate['revision'])

    def handle(self, path, write, session, own_assignment, query, data):
        if path == '/api/collab/enable' and write:
            if session['role'] != 'admin': raise PermissionError('Only Clarity Engine may enable a shared response.')
            assignment = self.store.assignment(data.get('response'))
            if not assignment or not assignment['active']: raise ValueError('Choose an active assigned response.')
            with self.db:
                self.db.execute('INSERT OR IGNORE INTO collaboration_responses VALUES (?,?)', (assignment['id'], self.business))
            return dict(response=assignment['id'], message='Shared editing enabled for this response only. The client controls their permission choices.')
        response = data.get('response') if write else query.get('response', [''])[0]
        assignment = self.scope(session, response)
        if path == '/api/collab/join' and write:
            editor = secrets.token_urlsafe(24); session.setdefault('editors', set()).add(editor)
            principal, label = self.identity(session, assignment)
            return self.snapshot(session, assignment) | dict(editor=editor, principal=principal, label=label,
                fields=self.app.visible_fields(assignment), terms_version_hash=__import__('policies').fingerprint(self.app.terms(assignment)),
                assignment={k: v for k, v in assignment.items() if k != 'shared' and k != 'workflow_record'},
                editable_workflows=bool(assignment.get('workflow_record') and self.app.visible(assignment)['workflows']))
        if path == '/api/collab/state' and not write:
            version = query.get('revision', ['-1'])[0]
            state = self.snapshot(session, assignment)
            if str(state['record']['revision']) == version: state.pop('record')
            return state
        if path == '/api/collab/lock' and write: return self.acquire(session, assignment, data)
        if path == '/api/collab/heartbeat' and write:
            editor = self.editor(session, data)
            # Recheck scope and field permission before extending any lock.
            for lock in self.locks(response):
                if lock['editor'] == editor:
                    self.check_field(session, assignment, lock['field'])
            with self.db:
                self.db.execute('UPDATE field_locks SET expires=? WHERE response=? AND editor=? AND expires>?', (time.time()+TTL, response, editor, time.time()))
            return dict(locks=self.locks(response), server_time=time.time())
        if path == '/api/collab/release' and write:
            editor = self.editor(session, data)
            with self.db:
                self.db.execute('DELETE FROM field_locks WHERE response=? AND editor=? AND field=?', (response, editor, data.get('field')))
            return dict(released=True)
        if path == '/api/collab/patch' and write: return self.patch(session, assignment, data)
        if path == '/api/collab/history' and not write:
            rows = self.db.execute('SELECT id,revision,field,before_value,after_value,principal,label,created,restored_from FROM answer_changes WHERE response=? ORDER BY id DESC LIMIT 300', (response,))
            rows = list(rows)
            allowed_answers = {'answers/' + d['id'] for d in self.app.visible_fields(assignment)}
            def readable(field):
                if field.startswith('answers/'): return field in allowed_answers
                try: self.check_field(session, assignment, field); return True
                except (PermissionError, ValueError): return False
            return dict(changes=[dict(id=r[0],revision=r[1],field=r[2],before=json.loads(r[3]),value=json.loads(r[4]),principal=r[5],label=r[6],saved=r[7],restored_from=r[8]) for r in rows if readable(r[2])])
        raise ValueError('This shared editing action was not found.')

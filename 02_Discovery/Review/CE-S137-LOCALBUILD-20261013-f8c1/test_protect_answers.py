"""S296 F06 save integrity and F01 explicit no-extra-limits checks. Temporary neutral databases only."""
import copy
from pathlib import Path
import sqlite3
import tempfile
import unittest

import model
import server

TERMS = {key: 'Neutral review terms: ' + key for key in server.TERMS_KEYS}
TERMS['proposed'] = ['notes', 'sharing']
TERMS['restrictions'] = 'None'


def answer(value, state='answered'):
    return {'state': state, 'value': value}


class FailingDb:
    """Wraps a real connection and fails one chosen step, like a full disk or lost file."""
    def __init__(self, db, fail_on):
        self.db, self.fail_on, self.armed = db, fail_on, True

    def execute(self, sql, *args):
        if self.armed and self.fail_on == 'insert' and sql.startswith('INSERT INTO ' + ('returns' if 'returns' in sql else 'revisions')):
            self.armed = False
            raise sqlite3.OperationalError('injected insert failure')
        return self.db.execute(sql, *args)

    def commit(self):
        if self.armed and self.fail_on == 'commit':
            self.armed = False
            raise sqlite3.OperationalError('injected commit failure')
        return self.db.commit()

    def __getattr__(self, name):
        return getattr(self.db, name)


class SaveIntegrity(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.path = Path(self.tmp.name) / 'answers.sqlite3'
        self.store = server.Store(self.path)

    def tearDown(self):
        self.store.db.close()
        self.tmp.cleanup()

    def durable(self, table='revisions'):
        other = sqlite3.connect(self.path)
        try:
            return other.execute(f'SELECT MAX(rev), COUNT(*) FROM {table}').fetchone()
        finally:
            other.close()

    def incoming(self, text):
        record = model.new_record()
        record['answers'] = {'business.name': answer(text)}
        return record

    def test_normal_save_and_reopen_is_exact(self):
        saved = self.store.save(self.incoming('Sample Workshop'), 0)
        self.assertEqual(saved['revision'], 1)
        self.store.db.close()
        self.store = server.Store(self.path)
        self.assertEqual(self.store.record(), saved)

    def check_failed_save(self, fail_on):
        real = self.store.db
        self.store.db = FailingDb(real, fail_on)
        incoming = self.incoming('Unconfirmed answer')
        before = copy.deepcopy(incoming)
        with self.assertRaises(sqlite3.OperationalError):
            self.store.save(incoming, 0)
        self.assertEqual(incoming, before, 'A failed save must not advance the caller copy.')
        self.assertEqual(self.store.record()['revision'], 0, 'Same connection must show the last confirmed version.')
        self.assertEqual(self.store.record()['answers'], {})
        self.assertEqual(self.durable(), (0, 1))
        retried = self.store.save(incoming, 0)
        self.assertEqual(retried['revision'], 1)
        self.assertEqual(self.store.record(), retried)
        self.assertEqual(self.durable(), (1, 2), 'Exactly one new confirmed version, no leaked row.')

    def test_commit_failure_keeps_last_confirmed_version(self):
        self.check_failed_save('commit')

    def test_insert_failure_keeps_last_confirmed_version(self):
        self.check_failed_save('insert')

    def test_assigned_form_commit_failure(self):
        a = {'id': 'neutral-assignment'}
        real = self.store.db
        self.store.db = FailingDb(real, 'commit')
        with self.assertRaises(sqlite3.OperationalError):
            self.store.save(self.incoming('Unconfirmed staff answer'), 0, a)
        self.assertEqual(self.store.own(a)['revision'], 0)
        self.assertEqual(self.durable('returns'), (None, 0))
        self.assertEqual(self.store.save(self.incoming('Staff answer'), 0, a)['revision'], 1)
        self.assertEqual(self.durable('returns'), (1, 1))

    def test_conflict_still_keeps_incoming_answers(self):
        self.store.save(self.incoming('First'), 0)
        with self.assertRaises(server.Conflict):
            self.store.save(self.incoming('Stale copy'), 0)
        self.assertEqual(self.store.db.execute('SELECT COUNT(*) FROM conflicts').fetchone()[0], 1)
        self.assertEqual(self.store.record()['answers']['business.name']['value'], 'First')


class NoExtraLimits(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.app = server.App(Path(self.tmp.name) / 'answers.sqlite3', 0)
        self.app.store.set('terms', TERMS)

    def tearDown(self):
        self.app.store.db.close()
        self.tmp.cleanup()

    def record(self, restrictions=None, no_limits=None):
        record = model.new_record()
        record['answers'] = {
            'consent.terms': answer('Yes'), 'consent.notes': answer('Yes'),
            'consent.terms_version': answer(server.policies.fingerprint(TERMS)),
            'business.name': answer('Sample Workshop'),
        }
        if restrictions is not None:
            record['answers']['consent.restrictions'] = restrictions
        if no_limits is not None:
            record['answers']['consent.no_limits'] = no_limits
        return record

    def allowed(self, record):
        kept = copy.deepcopy(record)
        try:
            self.app.permitted(record)
            result = True
        except PermissionError:
            result = False
        self.assertEqual(record, kept, 'A hold must never blank or change the saved answers.')
        return result

    def test_ticked_no_extra_limits_permits_local_preparation(self):
        self.assertTrue(self.allowed(self.record(no_limits=answer('Yes'))))
        self.assertTrue(self.allowed(self.record(answer(''), answer('Yes'))))

    def test_typed_none_is_not_treated_as_the_tick(self):
        self.assertFalse(self.allowed(self.record(answer('None'))))
        self.assertFalse(self.allowed(self.record(answer('No extra limits'))))

    def test_missing_answer_holds(self):
        self.assertFalse(self.allowed(self.record()))
        self.assertFalse(self.allowed(self.record(answer('', 'unanswered'))))

    def test_specific_or_conflicting_limits_hold(self):
        self.assertFalse(self.allowed(self.record(answer('Keep pricing private'))))
        self.assertFalse(self.allowed(self.record(answer('Keep pricing private'), answer('Yes'))))
        for state in ['unknown', 'declined', 'deferred', 'conflict']:
            self.assertFalse(self.allowed(self.record(answer('', state), answer('Yes'))), state)

    def test_withdrawn_tick_holds(self):
        self.assertFalse(self.allowed(self.record(no_limits=answer('', 'unanswered'))))

    def test_changed_terms_hold_even_with_tick(self):
        record = self.record(no_limits=answer('Yes'))
        self.app.store.set('terms', {**TERMS, 'purpose': 'A changed purpose'})
        self.assertFalse(self.allowed(record))

    def test_tick_is_a_saved_choice_only(self):
        self.assertIn('consent.no_limits', [f['id'] for f in self.app.visible_fields()])
        record = self.record(no_limits=answer('Yes'))
        self.assertEqual(model.validate(record)['answers']['consent.no_limits'], answer('Yes'))
        with self.assertRaises(ValueError):
            model.validate(self.record(no_limits=answer('Maybe')))
        with self.assertRaises(ValueError):
            model.validate(self.record(no_limits=answer('Yes', 'unanswered')))


if __name__ == '__main__':
    unittest.main()

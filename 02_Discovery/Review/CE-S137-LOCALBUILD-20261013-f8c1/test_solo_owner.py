"""Step 3 (CE-S300): the form must work for an owner filling it in alone."""
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def strings(node):
    if isinstance(node, dict):
        for value in node.values():
            yield from strings(value)
    elif isinstance(node, list):
        for value in node:
            yield from strings(value)
    elif isinstance(node, str):
        yield node


class SoloOwnerForm(unittest.TestCase):
    def test_no_question_text_depends_on_a_facilitator(self):
        data = json.loads((ROOT / 'full-questions.json').read_text(encoding='utf-8'))
        found = [text[:80] for text in strings(data) if 'acilitator' in text]
        self.assertEqual(found, [])

    def test_unsure_answers_point_to_a_choice_the_owner_can_make_alone(self):
        data = json.loads((ROOT / 'full-questions.json').read_text(encoding='utf-8'))
        unsure = [t for t in strings(data) if 'If you are unsure, choose' in t]
        self.assertEqual(len(unsure), 14)
        for text in unsure:
            self.assertIn('I don\'t know yet', text)

    def test_question_file_still_has_every_question_id(self):
        data = json.loads((ROOT / 'full-questions.json').read_text(encoding='utf-8'))
        ids = [q['id'] for s in data['sections'] for q in s['questions']]
        self.assertEqual(len(ids), len(set(ids)))
        self.assertEqual(len(ids), 151)

    def test_no_line_promises_a_one_at_a_time_flow_the_form_does_not_have(self):
        data = json.loads((ROOT / 'full-questions.json').read_text(encoding='utf-8'))
        found = [t[:80] for t in strings(data) if 'one at a time' in t and 'Add one step at a time' not in t]
        self.assertEqual(found, [])
        hints = {q['id']: q['hint'] for s in data['sections'] for q in s['questions']}
        self.assertEqual(hints['CE-Q05-08'], 'Describe the steps in order. Add one step at a time.')

    def test_open_form_launcher_and_open_button_use_the_blank_record(self):
        launcher = (ROOT / 'OPEN_FORM.command').read_text()
        button = (ROOT / 'web/reopen.js').read_text()
        self.assertIn('--mode blank', launcher)
        self.assertIn('127.0.0.1:8773/', button)
        self.assertNotIn('127.0.0.1:8772/', button)

    def test_blank_record_starts_with_the_sample_handling_terms(self):
        import shutil
        import tempfile
        import launch
        from server import make_server
        with tempfile.TemporaryDirectory() as tmp:
            copy = Path(tmp) / 'blank.sqlite3'
            shutil.copy(ROOT / '.local' / 'design-blank.sqlite3', copy)
            server = make_server(copy, 0)
            try:
                app = server.app
                self.assertFalse(any(str(v).strip() for k, v in app.terms().items() if k != 'proposed'))
                self.assertTrue(launch.apply_blank_terms(app.store, app.terms()))
                self.assertEqual(app.terms(), launch.HANDLING_TERMS)
                app.check_terms(app.terms())
                changed = dict(app.terms(), purpose='Agreed wording')
                app.store.set('terms', changed)
                self.assertFalse(launch.apply_blank_terms(app.store, app.terms()))
                self.assertEqual(app.terms()['purpose'], 'Agreed wording')
            finally:
                server.server_close()


if __name__ == '__main__':
    unittest.main()

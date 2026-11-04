"""Step 5 (CE-S302): the form saves the chosen reply style that the guides ask for."""
import re
import unittest
from pathlib import Path

import model

ROOT = Path(__file__).resolve().parent
GUIDES = ROOT.parents[2] / '09_Document_Templates/Review/CE-S258-CHECKLIST-PREP-20261025-d3f8/continuations/2026-10-26-c7d2-full-guide-content/full-pair-v0.2'
STYLES = ['Quick update', 'Plain explanation', 'Step by step', 'Help me decide']


def field(id):
    return next((d for d in model.FIELDS if d['id'] == id), None)


def record(answers):
    rec = model.new_record()
    rec['answers'] = answers
    return rec


class ReplyStyle(unittest.TestCase):
    def test_style_question_offers_the_four_approved_styles_and_unknown(self):
        d = field('reply.style')
        self.assertIsNotNone(d)
        self.assertEqual(d['section'], 'ai')
        self.assertEqual(d['type'], 'select')
        self.assertEqual(d['options'], STYLES + [model.UNKNOWN])

    def test_style_names_match_the_client_reference(self):
        html = (GUIDES / 'Client_Claude_reference_v0.2_Review.html').read_text(encoding='utf-8')
        start = html.rindex('Choose how replies look')
        section = html[start:html.index('Change your reply style', start)]
        for name in STYLES:
            self.assertIn(name, section)

    def test_tried_question_follows_a_chosen_style(self):
        d = field('reply.tried')
        self.assertIsNotNone(d)
        self.assertEqual(d['when'], {'id': 'reply.style', 'values': STYLES})

    def test_a_chosen_style_saves_and_reopens(self):
        saved = model.validate(record({
            'reply.style': {'state': 'answered', 'value': 'Plain explanation'},
            'reply.tried': {'state': 'answered', 'value': 'Plain explanation and Quick update'},
        }))
        self.assertEqual(saved['answers']['reply.style']['value'], 'Plain explanation')
        self.assertEqual(model.validate(saved)['answers'], saved['answers'])

    def test_an_unlisted_style_is_refused(self):
        with self.assertRaises(ValueError):
            model.validate(record({'reply.style': {'state': 'answered', 'value': 'Very formal'}}))

    def test_instruction_setup_shows_the_saved_style(self):
        app = (ROOT / 'web/app.js').read_text(encoding='utf-8')
        body = app[app.index('function renderInstructions'):]
        self.assertRegex(body[:body.index('const targetBox')], re.compile(r"answer\('reply\.style'\)"))


if __name__ == '__main__':
    unittest.main()

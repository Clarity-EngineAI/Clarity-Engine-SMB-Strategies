"""CE-SETUPPLAN-STEP1: checks for setup plan coverage step 1, record and links (CHANGE_PLAN.md, D-SETUPPLAN-CHANGEPLAN-20261110).
The form asks for every AI service, old one-service records still build, and the builder never prints a half plan."""
import json
import tempfile
import unittest
from pathlib import Path

import model
import pack
from test_pack import CHATGPT, TODAY, answer, record


def services_record(name, services, plans, accounts=None, controls=None):
    """A record saved after services could be ticked. plans, accounts and controls are keyed by service."""
    r = model.new_record()
    r['answers'] = {'business.name': answer(name), 'platform.services': answer(services)}
    for provider, plan in plans.items():
        k = model.SERVICE_KEYS.get(provider)
        r['answers'][f'platform.plan_{k}' if k else 'platform.plan_other'] = answer(plan)
    for provider, value in (accounts or {}).items():
        r['answers'][f'platform.account_{model.SERVICE_KEYS[provider]}'] = answer(value)
    for provider, value in (controls or {}).items():
        r['answers'][f'platform.control_{model.SERVICE_KEYS[provider]}'] = answer(value)
    return r


class CoverageTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)

    def tearDown(self):
        self.tmp.cleanup()

    def client(self, code, rec, root=None):
        d = (root or self.root) / code
        d.mkdir(parents=True)
        (d / 'record.json').write_text(json.dumps(model.validate(rec)), encoding='utf-8')
        return d

    def test_8_old_record_builds_the_same_plan_and_keeps_its_answers(self):
        old = record('Moa Joinery', 'ChatGPT (OpenAI)', 'Plus', 'Personal')
        old['answers']['platform.settings_control'] = answer('An outside IT helper')
        checked = model.validate(old)
        for key in ['platform.provider', 'platform.account_type', 'platform.settings_control']:
            self.assertEqual(checked['answers'][key], old['answers'][key])
        self.assertEqual(checked['answers']['platform.services'], answer(['ChatGPT (OpenAI)']))
        self.assertEqual(checked['answers']['platform.account_chatgpt'], answer('Personal'))
        self.assertEqual(checked['answers']['platform.control_chatgpt'], answer('An outside IT helper'))
        new = services_record('Moa Joinery', ['ChatGPT (OpenAI)'], {'ChatGPT (OpenAI)': 'Plus'},
                              {'ChatGPT (OpenAI)': 'Personal'}, {'ChatGPT (OpenAI)': 'An outside IT helper'})
        a, _ = pack.build(self.client('CE-OLD-01', old, self.root / 'a'), CHATGPT, TODAY)
        b, _ = pack.build(self.client('CE-OLD-01', new, self.root / 'b'), CHATGPT, TODAY)
        self.assertEqual(a.read_text(encoding='utf-8'), b.read_text(encoding='utf-8'))

    def test_8b_old_unknown_and_none_answers_carry_as_themselves(self):
        for value, state in [(model.UNKNOWN, 'unknown'), ('None yet', 'answered'), ('', 'declined')]:
            r = model.new_record()
            r['answers'] = {'platform.provider': answer(value, state), 'platform.account_type': answer('Business')}
            out = model.validate(r)['answers']
            self.assertEqual(out['platform.services'], dict(state=state, value=[value] if value else []))
            self.assertNotIn('platform.account_chatgpt', out)
            self.assertEqual(out['platform.account_type'], answer('Business'))

    def test_8c_new_answers_are_never_overwritten_by_old_ones(self):
        r = record('Moa Joinery', 'ChatGPT (OpenAI)', 'Plus', 'Personal')
        r['answers']['platform.services'] = answer(['Claude (Anthropic)'])
        out = model.validate(r)['answers']
        self.assertEqual(out['platform.services'], answer(['Claude (Anthropic)']))
        self.assertNotIn('platform.account_chatgpt', out)

    def test_9_form_none_and_unknown_choices_stand_alone(self):
        for key, alone, other in [('platform.services', 'None yet', 'ChatGPT (OpenAI)'),
                                  ('platform.services', model.UNKNOWN, 'Claude (Anthropic)'),
                                  ('platform.work_apps', 'None of these', 'Codex (writes code)'),
                                  ('platform.work_apps', model.UNKNOWN, 'Claude Code (writes code)')]:
            r = model.new_record()
            r['answers'] = {key: answer([alone, other])}
            with self.assertRaises(ValueError, msg=f'{key} {alone}'):
                model.validate(r)
            r['answers'] = {key: answer([alone])}
            model.validate(r)

    def test_9b_per_service_questions_leave_outputs_unless_that_service_is_ticked(self):
        r = services_record('Moa Joinery', ['Claude (Anthropic)'], {'Claude (Anthropic)': 'Ultra', 'ChatGPT (OpenAI)': 'Plus'},
                            {'ChatGPT (OpenAI)': 'Personal', 'Claude (Anthropic)': 'Personal'})
        r['answers'].update({'consent.terms': answer('Yes'), 'consent.notes': answer('Yes'), 'consent.no_limits': answer('Yes'),
                             'platform.provider': answer('ChatGPT (OpenAI)'), 'platform.work_apps': answer(['Claude Cowork (Claude doing tasks)'])})
        out = model.permitted(model.validate(r))['answers']
        self.assertEqual(out['platform.plan_claude']['value'], 'Ultra')
        self.assertEqual(out['platform.account_claude']['value'], 'Personal')
        self.assertIn('platform.work_apps', out)
        for key in ['platform.plan_chatgpt', 'platform.account_chatgpt', 'platform.provider']:
            self.assertNotIn(key, out)
        r['answers']['platform.services'] = answer(['Gemini (Google)'])
        self.assertNotIn('platform.work_apps', model.permitted(model.validate(r))['answers'])

    def test_9c_claude_ultra_is_a_plan_choice_and_builds_a_check_first_plan(self):
        self.assertIn('Ultra', next(f for f in model.FIELDS if f['id'] == 'platform.plan_claude')['options'])
        d = self.client('CE-ULTRA-01', services_record('Moa Joinery', ['Claude (Anthropic)'], {'Claude (Anthropic)': 'Ultra'}))
        doc = pack.build(d, None, TODAY)[0].read_text(encoding='utf-8')
        steps = doc.split('<h2>Setup steps for the facilitator</h2>')[1].split('<section class="page">')[0]
        self.assertNotIn('<ol class="steps">', steps)
        self.assertEqual(steps.count('Check before setting up.'), len(pack.FEATURES))

    def test_12_two_carded_services_are_refused_until_the_builder_joins_them(self):
        d = self.client('CE-TWO-01', services_record('Moa Joinery', ['ChatGPT (OpenAI)', 'Claude (Anthropic)'],
                                                     {'ChatGPT (OpenAI)': 'Plus', 'Claude (Anthropic)': 'Pro'}))
        with self.assertRaisesRegex(pack.PackRefused, 'more than one AI service'):
            pack.build(d, CHATGPT, TODAY)
        self.assertFalse((d / pack.OUT).exists())


if __name__ == '__main__':
    unittest.main()

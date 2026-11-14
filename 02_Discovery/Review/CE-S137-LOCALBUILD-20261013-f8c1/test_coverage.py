"""CE-SETUPPLAN-STEP1: checks for setup plan coverage step 1, record and links (CHANGE_PLAN.md, D-SETUPPLAN-CHANGEPLAN-20261110).
The form asks for every AI service, old one-service records still build, and the builder never prints a half plan."""
import json
import re
import tempfile
import unittest
from pathlib import Path

import model
import pack
from test_pack import CHATGPT, CLAUDE, TODAY, answer, record

NEW = ['connected_apps', 'folders', 'permission_mode']


def bare(r):
    """A finished, permitted record with every per-service answer taken out, ready to be given its own services."""
    r['answers'] = {k: v for k, v in r['answers'].items() if not k.startswith(('platform.services', 'platform.plan_', 'platform.account_', 'platform.control_'))}
    return r


def old_record(name, provider, plan, account, control=None):
    """A finished record saved before services could be ticked: one service, in the old one-service answers."""
    r = bare(record(name, provider, plan))
    r['answers'].update({'platform.provider': answer(provider), 'platform.account_type': answer(account), pack.PLAN_FIELDS[provider]: answer(plan)})
    if control:
        r['answers']['platform.settings_control'] = answer(control)
    return r


def services_record(name, services, plans, accounts=None, controls=None):
    """A finished record saved after services could be ticked. plans, accounts and controls are keyed by service.
    Accounts and controls not given keep the finished record's first choice."""
    r = record(name, services[0] if services and services[0] in pack.PLAN_FIELDS else 'ChatGPT (OpenAI)', 'Plus')
    keep = {k: v for k, v in r['answers'].items() if k.startswith(('platform.account_', 'platform.control_'))}
    r = bare(r)
    r['answers'].update({**keep, 'business.name': answer(name), 'platform.services': answer(services)})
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
        old = old_record('Moa Joinery', 'ChatGPT (OpenAI)', 'Plus', 'Personal', 'An outside IT helper')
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
        r = old_record('Moa Joinery', 'ChatGPT (OpenAI)', 'Plus', 'Personal')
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
        # Ultra on the real card is checked now (0.9), so test the check-first behaviour on a copy with every Ultra topic Not checked.
        card = json.loads(CLAUDE.read_text(encoding='utf-8'))
        for feature in card['plans']['Ultra']['features'].values():
            feature.clear()
            feature.update({'state': 'Not checked', 'note': '', 'sources': []})
        card_path = self.root / 'card-ultra-unchecked.json'
        card_path.write_text(json.dumps(card), encoding='utf-8')
        doc = pack.build(d, card_path, TODAY)[0].read_text(encoding='utf-8')
        steps = doc.split('<h2>Setup steps for the facilitator</h2>')[1].split('<section class="page">')[0]
        self.assertNotIn('<ol class="steps">', steps)
        self.assertEqual(steps.count('Check before setting up.'), len(pack.FEATURES))

    def build(self, code, rec, card=None):
        return pack.build(self.client(code, rec), card, TODAY)[0].read_text(encoding='utf-8')

    def test_1_new_topics_sit_under_protect_first_and_only_record(self):
        n = 0
        for card_path in [CHATGPT, CLAUDE]:
            card = pack.load_card(card_path)
            for plan in card['plans']:
                n += 1
                doc = self.build(f'CE-NEW-{n:02d}', services_record('Moa Joinery', [card['provider']], {card['provider']: plan}))
                steps = doc.split('<h2>Setup steps for the facilitator</h2>')[1].split('<section class="page">')[0]
                protect = steps.split('1. Protect first')[1].split('2. Then set up how it works')[0]
                for f in NEW:
                    name = card['features'][f]['name']
                    self.assertIn(f'<h3>{name}</h3>', protect, f'{card["card"]} {plan} {f}')
                    self.assertLess(steps.index(f'<h3>{name}</h3>'), steps.index('<h3>Account instructions</h3>'))
                    block = steps.split(f'<h3>{name}</h3>')[1].split('</section>')[0]
                    if card['plans'][plan]['features'][f]['state'] != 'Not checked':
                        self.assertIn('Available on this plan.', block)
                        continue
                    self.assertIn('Check before setting up.', block)
                    self.assertNotIn('<ol class="steps">', block)
                    for label in card['features'][f]['record']:
                        self.assertIn(re.sub(r':? \w+ / \w+$', '', label).rstrip(':'), block)

    def test_2_record_label_that_is_empty_or_not_text_is_refused(self):
        card = json.loads(CHATGPT.read_text(encoding='utf-8'))
        for broken in [[''], ['  '], [3], 'Read only: yes / no']:
            card['features']['folders']['record'] = broken
            path = self.root / 'broken-record.json'
            path.write_text(json.dumps(card), encoding='utf-8')
            with self.assertRaises(pack.PackRefused):
                pack.load_card(path)

    def glance(self, doc):
        return doc.split('<h2>Your AI at a glance</h2>')[1].split('<section class="page">')[0]

    def test_3_at_a_glance_shows_the_service_who_uses_it_and_each_app(self):
        rec = services_record('Moa Joinery', ['Claude (Anthropic)'], {'Claude (Anthropic)': 'Pro'}, {'Claude (Anthropic)': 'Personal'})
        rec['answers']['platform.work_apps'] = answer([], 'declined')
        page = self.glance(self.build('CE-GLANCE-01', rec))
        self.assertIn('<td>Claude (Anthropic)</td>', page)
        self.assertIn('<td>Pro</td>', page)
        self.assertIn('data-f="glance-0"', page)
        self.assertIn('Who uses it, and on which computer', page)
        self.assertEqual(page.count('The owner chose not to answer. Ask about it before setting up.'), 2)
        self.assertNotIn('ChatGPT', page)
        rec['answers']['platform.work_apps'] = answer(['Claude Cowork (Claude doing tasks)'])
        page = self.glance(self.build('CE-GLANCE-02', rec))
        self.assertIn('<th>Claude Cowork (Claude doing tasks)</th><td>Used. See Connected apps', page)
        self.assertIn('<th>Claude Code (writes code)</th><td>Not used. Ask before anyone starts using it.</td>', page)
        rec['answers']['platform.work_apps'] = answer(['Claude Code (writes code)'])
        page = self.glance(self.build('CE-GLANCE-03', rec))
        self.assertIn('<th>Claude Code (writes code)</th><td>Used. Coding work is set up as its own project, scoped separately.</td>', page)
        doc = self.build('CE-GLANCE-04', rec)
        self.assertNotIn('Claude Code', doc.split('<h2>Setup steps for the facilitator</h2>')[1])

    def test_4_business_rules_page_names_four_rules_and_never_copies_them(self):
        rec = services_record('Moa Joinery', ['ChatGPT (OpenAI)'], {'ChatGPT (OpenAI)': 'Business'}, {'ChatGPT (OpenAI)': 'Business'})
        doc = self.build('CE-RULES-01', rec)
        page = doc.split('<h2>Business rules this setup uses</h2>')[1].split('<section class="page">')[0]
        self.assertEqual(re.findall(r'<h3>(.*?)</h3>', page), ['AI policy (staff agreement)', 'Writing voice', 'Design style rules', 'Account instructions'])
        self.assertIn('Until a line is filled in, treat it as not ready. Anything that depends on it waits.', page)
        self.assertIn('<li>ChatGPT Business</li>', page)
        self.assertIn('List only accounts that are set up and checked.', page)
        self.assertEqual(len(set(re.findall(r'data-f="(rules-\d+)"', page))), 8)
        found = doc.split('<h2>What we found</h2>')[1].split('<section class="page">')[0]
        for fid in set(re.findall(r'data-f="([^"]+)"', doc.split('<script>')[0])):
            self.assertEqual(found.count(f'data-for="{fid}"'), 1, fid)
        self.assertIn('<th>Writing voice: Version or date</th>', found)
        self.assertNotIn('Section 1', found)
        claude = self.build('CE-RULES-02', services_record('Moa Joinery', ['Claude (Anthropic)'], {'Claude (Anthropic)': 'Pro'}))
        self.assertIn('<li>Claude Pro</li>', claude)

    def test_11_each_new_topic_first_asks_whether_there_is_one_yet(self):
        for card_path in [CHATGPT, CLAUDE]:
            card = pack.load_card(card_path)
            for f in NEW:
                feature = card['features'][f]
                self.assertRegex(feature['record'][0], r' yet: yes / no$')
                self.assertRegex(feature['plain'], r'Nothing is (made|connected|changed) today\.$')
        doc = self.build('CE-YET-01', services_record('Moa Joinery', ['ChatGPT (OpenAI)'], {'ChatGPT (OpenAI)': 'Plus'}))
        block = doc.split('<h3>Folders the AI can open</h3>')[1].split('</section>')[0]
        self.assertIn('name="folders-0" value="yes" data-f="folders-0"', block)

    def two(self, plans=None, accounts=None, controls=None):
        plans = plans or {'ChatGPT (OpenAI)': 'Business', 'Claude (Anthropic)': 'Pro'}
        return services_record('Moa Joinery', list(plans), plans, accounts, controls)

    def test_5_two_services_make_one_file_with_unlinked_boxes(self):
        rec = self.two(controls={'ChatGPT (OpenAI)': 'The owner', 'Claude (Anthropic)': 'An outside IT helper'})
        d = self.client('CE-TWO-01', rec)
        path, _ = pack.build(d, None, TODAY)
        self.assertEqual(path.name, f'CE-TWO-01_chatgpt-{pack.load_card(CHATGPT)["version"]}_claude-{pack.load_card(CLAUDE)["version"]}_setup-plan.html')
        self.assertEqual(len(list((d / pack.OUT).iterdir())), 1)
        doc = path.read_text(encoding='utf-8')
        self.assertEqual(pack.build(self.client('CE-TWO-02', rec), [CLAUDE, CHATGPT], TODAY)[0].read_text(encoding='utf-8').replace('CE-TWO-02', 'CE-TWO-01'), doc)
        html = doc.split('<script>')[0]
        steps = html.split('<h2>Setup steps for the facilitator</h2>')[1:]
        self.assertEqual(len(steps), 2)
        self.assertIn('These steps are for ChatGPT (OpenAI), on the Business plan.', steps[0])
        self.assertIn('These steps are for Claude (Anthropic), on the Pro plan.', steps[1])
        self.assertNotIn('Claude', steps[0].split('<section class="page">')[0])
        self.assertIn('<p class="label agree">Who must agree</p><p>The owner.</p>', steps[0])
        self.assertNotIn('<p>The owner.</p>', steps[1].split('<section class="page">')[0])
        ids = re.findall(r'data-f="([^"]+)"', html)
        self.assertTrue(ids)
        self.assertTrue(all(i.startswith(('chatgpt-', 'claude-', 'rules-')) for i in ids), ids)
        self.assertIn('chatgpt-memory-0', ids)
        self.assertIn('claude-memory-0', ids)
        radios = {}
        for name, fid in re.findall(r'<input type="radio" name="([^"]+)" value="[^"]*" data-f="([^"]+)"', html):
            radios.setdefault(fid, set()).add(name)
        self.assertTrue(radios)
        self.assertTrue(all(len(names) == 1 for names in radios.values()))
        self.assertEqual(len({n for names in radios.values() for n in names}), len(radios))
        boxes = re.findall(r'<(?:textarea|input type="text")[^>]*data-f="([^"]+)"', html)
        self.assertEqual(len(boxes), len(set(boxes)))
        found = html.split('<h2>What we found</h2>')[1].split('<section class="page">')[0]
        for fid in set(ids):
            self.assertEqual(found.count(f'data-for="{fid}"'), 1, fid)
        self.assertLess(found.index('<p class="group">ChatGPT (OpenAI)</p>'), found.index('<p class="group">Claude (Anthropic)</p>'))
        rules = html.split('<h2>Business rules this setup uses</h2>')[1].split('<section class="page">')[0]
        self.assertIn('<li>ChatGPT Business</li><li>Claude Pro</li>', rules)
        self.assertEqual(re.findall(r'>Fit check, (\w+)<', rules), ['ChatGPT', 'Claude'])
        for page in ['Your setup in short', 'Change record']:
            part = html.split(f'<h2>{page}</h2>')[1].split('<section class="page">')[0]
            self.assertLess(part.index('ChatGPT (OpenAI)'), part.index('Claude (Anthropic)'), page)
        for stamp in re.findall(r'<p class="stamp">(.*?)</p>', html):
            self.assertIn('chatgpt', stamp.lower())
            self.assertIn('claude', stamp.lower())

    def test_6_two_service_refusals_save_nothing(self):
        cases = [(self.two(), CHATGPT, 'The record also uses Claude, but its card was not given'),
                 (services_record('Moa Joinery', ['ChatGPT (OpenAI)'], {'ChatGPT (OpenAI)': 'Plus'}), [CHATGPT, CLAUDE], 'but the card is for Claude'),
                 (self.two({'ChatGPT (OpenAI)': 'Plus', 'Claude (Anthropic)': model.UNKNOWN}), None, r'Which Claude plan is it\? \(I don'),
                 (self.two(), [CHATGPT, CHATGPT], 'given twice')]
        for n, (rec, cards, message) in enumerate(cases, 1):
            d = self.client(f'CE-REFUSE-{n:02d}', rec)
            with self.assertRaisesRegex(pack.PackRefused, message):
                pack.build(d, cards, TODAY)
            self.assertFalse((d / pack.OUT).exists(), message)

    def test_7_a_service_without_a_card_gets_one_line_and_no_steps(self):
        rec = services_record('Moa Joinery', ['ChatGPT (OpenAI)', 'Gemini (Google)'], {'ChatGPT (OpenAI)': 'Plus', 'Gemini (Google)': 'Gemini Pro'})
        path, _ = pack.build(self.client('CE-GEMINI-01', rec), None, TODAY)
        self.assertEqual(path.name, f'CE-GEMINI-01_chatgpt-{pack.load_card(CHATGPT)["version"]}_setup-plan.html')
        doc = path.read_text(encoding='utf-8')
        self.assertIn('<th>Gemini (Google)</th><td>No Clarity Engine card yet. Nothing in this plan sets it up.</td>', self.glance(doc))
        self.assertEqual(doc.count('Gemini (Google)'), 1)
        self.assertEqual(doc.count('<h2>Setup steps for the facilitator</h2>'), 1)
        self.assertNotIn('Gemini', doc.split('<h2>Setup steps for the facilitator</h2>')[1].split('<section class="page">')[0])
        self.assertIn('<li>ChatGPT Plus</li><li>Gemini</li>', doc)
        d = self.client('CE-GEMINI-02', services_record('Moa Joinery', ['Gemini (Google)'], {'Gemini (Google)': 'Gemini Pro'}))
        with self.assertRaisesRegex(pack.PackRefused, 'no platform card for Gemini'):
            pack.build(d, None, TODAY)
        self.assertFalse((d / pack.OUT).exists())

    def test_10_another_clients_name_in_a_two_service_plan_is_refused(self):
        d = self.client('CE-OTHER-01', self.two())
        with self.assertRaisesRegex(pack.PackRefused, 'Another client'):
            pack.build(d, None, TODAY, other_clients=['Moa Joinery'])
        self.assertFalse((d / pack.OUT).exists())


if __name__ == '__main__':
    unittest.main()

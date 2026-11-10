"""CE-FORM-SETUPPLAN: checks for output 1 of the outputs plan (D-OUTPUTSPLAN-20261103), on top of test_pack.py.
Protection items always come before files, every blank protection answer is listed as still to find out, and each item says who must agree."""
import datetime
import json
import re
import tempfile
import unittest
from pathlib import Path

import model
import pack
from test_pack import CHATGPT, CLAUDE, TODAY, answer, record


class SetupPlanTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)

    def tearDown(self):
        self.tmp.cleanup()

    def build(self, code, rec, card=None):
        d = self.root / code
        d.mkdir()
        (d / 'record.json').write_text(json.dumps(model.validate(rec)), encoding='utf-8')
        path, warnings = pack.build(d, card, TODAY)
        return path.read_text(encoding='utf-8'), warnings, path

    def test_order_lists_every_feature_once(self):
        self.assertEqual(sorted(pack.ORDER), sorted(pack.FEATURES))
        self.assertEqual(len(pack.ORDER), len(set(pack.ORDER)))

    def test_protection_items_come_before_files_on_every_plan(self):
        n = 0
        for card_path in [CHATGPT, CLAUDE]:
            card = pack.load_card(card_path)
            for plan in card['plans']:
                n += 1
                doc, _, _ = self.build(f'CE-PLAN-{n:02d}', record('Moa Joinery', card['provider'], plan))
                steps = doc.split('<h2>Setup steps for the facilitator</h2>')[1].split('<section class="page">')[0]
                names = re.findall(r'<h3>(.*?)</h3>', steps)
                admin = [card['plans'][plan]['admin']['name']] if card['plans'][plan].get('admin') else []
                self.assertEqual(names, admin + [card['features'][f]['name'] for f in pack.ORDER], f'{card["card"]} {plan}')
                files = names.index(card['features']['files']['name'])
                for f in pack.SETUP_ORDER[0][1]:
                    self.assertLess(names.index(card['features'][f]['name']), files)
                self.assertLess(steps.index('1. Protect first'), steps.index('2. Then set up how it works'))
                self.assertLess(steps.index('2. Then set up how it works'), steps.index('3. Apps last'))

    def test_blank_protection_answers_are_listed_as_still_to_find_out(self):
        rec = record('Moa Joinery', 'ChatGPT (OpenAI)', 'Plus')
        rec['answers']['protection.information'] = answer('Customer job sheets and invoices')
        rec['answers']['protection.signin_help'] = answer(model.UNKNOWN)
        doc, _, _ = self.build('CE-PLAN-30', rec)
        page = doc.split('<h2>What needs protecting</h2>')[1].split('<section class="page">')[0]
        self.assertIn('Customer job sheets and invoices', page)
        todo = page.split('Still to find out')[1].split('</ul>')[0]
        for key in ['protection.backup_help', 'protection.setup', 'people.outside']:
            self.assertIn(pack._label(key), todo)
        self.assertNotIn(pack._label('protection.information'), todo)
        self.assertIn(model.UNKNOWN, page)

    def test_all_protection_answered_has_no_gap_list(self):
        rec = record('Moa Joinery', 'ChatGPT (OpenAI)', 'Plus')
        for key in pack.PROTECTION_FIELDS:
            rec['answers'][key] = answer('Answered for ' + key)
        doc, _, _ = self.build('CE-PLAN-31', rec)
        page = doc.split('<h2>What needs protecting</h2>')[1].split('<section class="page">')[0]
        self.assertNotIn('Still to find out', page)
        self.assertIn('Outside helpers change settings only when the owner agrees.', page)

    def test_each_item_says_who_must_agree(self):
        rec = record('Moa Joinery', 'ChatGPT (OpenAI)', 'Go')
        rec['answers']['platform.settings_control'] = answer('An outside IT helper')
        doc, _, _ = self.build('CE-PLAN-32', rec)
        self.assertEqual(doc.count('The owner, and an outside IT helper, who can change the settings.'), len(pack.FEATURES))
        unknown = record('Moa Joinery', 'ChatGPT (OpenAI)', 'Plus')
        doc, _, _ = self.build('CE-PLAN-33', unknown)
        self.assertIn('Who else can change the settings is still to find out.', doc)
        self.assertEqual(pack.who_agrees(dict(settings_control='The owner')), 'The owner.')

    def test_not_on_plan_item_asks_nobody_to_agree(self):
        card = json.loads(CHATGPT.read_text(encoding='utf-8'))
        card['plans']['Free']['features']['memory'] = dict(state='Not on this plan', note='', sources=[])
        path = self.root / 'no-memory.json'
        path.write_text(json.dumps(card), encoding='utf-8')
        doc, _, _ = self.build('CE-PLAN-34', record('Moa Joinery', 'ChatGPT (OpenAI)', 'Free'), path)
        block = doc.split('<h3>Memory</h3>')[1].split('</section>')[0]
        self.assertNotIn('Who must agree', block)

    def test_permissions_are_shown_and_missing_ones_warn(self):
        rec = record('Moa Joinery', 'ChatGPT (OpenAI)', 'Plus')
        doc, warnings, _ = self.build('CE-PLAN-35', rec)
        self.assertTrue(any('privacy terms' in w for w in warnings))
        self.assertIn('Permissions the owner gave Clarity Engine', doc)
        self.assertIn('Not answered', doc)
        agreed = record('Moa Joinery', 'ChatGPT (OpenAI)', 'Plus')
        agreed['answers'].update({'consent.terms': answer('Yes'), 'consent.notes': answer('Yes'), 'consent.ai': answer('Discuss first')})
        doc, warnings, _ = self.build('CE-PLAN-36', agreed)
        self.assertFalse(any('privacy terms' in w for w in warnings))
        self.assertIn('<td>Discuss first</td>', doc)

    def test_claude_team_puts_workspace_admin_first(self):
        rec = record('Moa Joinery', 'Claude (Anthropic)', 'Team')
        rec['answers']['platform.account_type'] = answer('Business')
        rec['answers']['platform.settings_control'] = answer('A workplace administrator')
        doc, warnings, _ = self.build('CE-PLAN-38', rec)
        steps = doc.split('<h2>Setup steps for the facilitator</h2>')[1].split('<section class="page">')[0]
        self.assertLess(steps.index('1. Protect first'), steps.index('<h3>Workspace admin</h3>'))
        self.assertLess(steps.index('<h3>Workspace admin</h3>'), steps.index('<h3>Training on your chats</h3>'))
        admin = steps.split('<h3>Workspace admin</h3>')[1].split('</section>')[0]
        self.assertIn('Primary Owner', admin)
        self.assertIn('Change nothing yet.', admin)
        self.assertIn('The owner, and a workplace administrator, who can change the settings.', admin)
        self.assertFalse(any('account types' in w or 'is for' in w for w in warnings))
        for n, plan in enumerate(['Pro', 'Max'], 39):
            doc, _, _ = self.build(f'CE-PLAN-{n}', record('Moa Joinery', 'Claude (Anthropic)', plan))
            self.assertNotIn('Workspace admin', doc)

    def test_chatgpt_business_puts_workspace_admin_first(self):
        rec = record('Moa Joinery', 'ChatGPT (OpenAI)', 'Business')
        rec['answers']['platform.account_type'] = answer('Business')
        doc, warnings, _ = self.build('CE-PLAN-41', rec)
        steps = doc.split('<h2>Setup steps for the facilitator</h2>')[1].split('<section class="page">')[0]
        self.assertLess(steps.index('1. Protect first'), steps.index('<h3>Workspace admin</h3>'))
        self.assertLess(steps.index('<h3>Workspace admin</h3>'), steps.index('<h3>Training on your chats</h3>'))
        admin = steps.split('<h3>Workspace admin</h3>')[1].split('</section>')[0]
        self.assertIn('Workspace settings, then Members', admin)
        self.assertIn('Change nothing yet.', admin)
        self.assertFalse(any('account types' in w or 'is for' in w for w in warnings))
        for n, plan in enumerate(['Free', 'Plus', 'Enterprise'], 42):
            doc, _, _ = self.build(f'CE-PLAN-{n}', record('Moa Joinery', 'ChatGPT (OpenAI)', plan))
            self.assertNotIn('Workspace admin', doc)

    def test_admin_findings_have_boxes_and_a_summary_page(self):
        rec = record('Moa Joinery', 'ChatGPT (OpenAI)', 'Business')
        rec['answers']['platform.account_type'] = answer('Business')
        doc, _, _ = self.build('CE-PLAN-45', rec)
        admin = doc.split('<h3>Workspace admin</h3>')[1].split('</section>')[0]
        self.assertIn('<textarea id="admin-0"', admin)
        self.assertIn('type="radio" name="admin-3" value="on"', admin)
        found = doc.split('<h2>What we found</h2>')[1].split('<section class="page">')[0]
        self.assertEqual(found.count('data-for="admin-'), 5)
        self.assertIn('Not found out yet', found)
        free, _, _ = self.build('CE-PLAN-46', record('Moa Joinery', 'ChatGPT (OpenAI)', 'Free'))
        self.assertNotIn('data-for="admin-', free)

    def test_every_topic_has_boxes_listed_under_what_we_found_with_matching_numbers(self):
        n = 50
        for card_path in [CHATGPT, CLAUDE]:
            card = pack.load_card(card_path)
            for plan, entry in card['plans'].items():
                n += 1
                doc, _, _ = self.build(f'CE-PLAN-{n:02d}', record('Moa Joinery', card['provider'], plan))
                steps = doc.split('<h2>Setup steps for the facilitator</h2>')[1].split('<section class="page">')[0]
                found = doc.split('<h2>What we found</h2>')[1].split('<section class="page">')[0]
                self.assertNotIn('What it was before, what it is now', steps, f'{card["card"]} {plan}')
                topics = ([(entry['admin']['name'], 'Available')] if entry.get('admin') else []) + [(card['features'][f]['name'], entry['features'][f]['state']) for f in pack.ORDER]
                seen = set()
                for i, (topic, state) in enumerate(topics, 1):
                    block = steps.split(f'<h3>{topic}</h3>')[1].split('</section>')[0]
                    if state == 'Not on this plan':
                        self.assertNotIn('data-f=', block)
                        continue
                    ids = set(re.findall(r'data-f="([^"]+)"', block))
                    self.assertTrue(ids, f'{card["card"]} {plan} {topic}')
                    self.assertEqual(f'<h3>{i}. {topic}</h3>' in found, not ids <= seen, f'{card["card"]} {plan} {topic}')
                    seen |= ids
                    for fid in ids:
                        self.assertEqual(found.count(f'data-for="{fid}"'), 1, f'{card["card"]} {plan} {fid}')

    def test_topic_not_checked_on_the_plan_asks_what_was_found(self):
        doc, _, _ = self.build('CE-PLAN-70', record('Moa Joinery', 'Claude (Anthropic)', 'Pro'))
        block = doc.split('<h3>Memory</h3>')[1].split('</section>')[0]
        self.assertIn('Check before setting up.', block)
        self.assertIn('<textarea id="memory-0" rows="2" data-f="memory-0"', block)
        self.assertIn('What you found in the account and on the help page', block)

    def test_same_finding_in_two_topics_is_typed_once_and_listed_once(self):
        rec = record('Moa Joinery', 'Claude (Anthropic)', 'Team')
        rec['answers']['platform.account_type'] = answer('Business')
        doc, _, _ = self.build('CE-PLAN-71', rec)
        sharing = doc.split('<h3>Sharing</h3>')[1].split('</section>')[0]
        self.assertIn('name="sharing-0" value="on" data-f="admin-2"', sharing)
        self.assertIn('name="admin-2" value="on" data-f="admin-2"', doc)
        found = doc.split('<h2>What we found</h2>')[1].split('<section class="page">')[0]
        self.assertEqual(found.count('<th>Share projects</th>'), 1)
        self.assertEqual(found.count('data-for="admin-2"'), 1)

    def test_business_training_asks_for_the_workspace_and_date_not_a_switch(self):
        rec = record('Moa Joinery', 'ChatGPT (OpenAI)', 'Business')
        rec['answers']['platform.account_type'] = answer('Business')
        doc, _, _ = self.build('CE-PLAN-72', rec)
        block = doc.split('<h3>Training on your chats</h3>')[1].split('</section>')[0]
        self.assertIn('The account is a Business workspace', block)
        self.assertIn('Date checked', block)
        self.assertNotIn('Improve the model for everyone', block)

    def test_write_down_without_a_label_is_refused(self):
        card = json.loads(CHATGPT.read_text(encoding='utf-8'))
        for broken in [['  '], 'Memory: on / off', [3]]:
            card['features']['memory']['write'] = broken
            path = self.root / 'broken-write.json'
            path.write_text(json.dumps(card), encoding='utf-8')
            with self.assertRaises(pack.PackRefused):
                pack.load_card(path)

    def test_admin_without_steps_or_with_unknown_source_is_refused(self):
        card = json.loads(CLAUDE.read_text(encoding='utf-8'))
        for broken in [dict(name='Workspace admin', plain='', steps=[], sources=[]),
                       dict(name='Workspace admin', plain='', steps=['Look'], sources=['Z9'])]:
            card['plans']['Team']['admin'] = broken
            path = self.root / 'broken-admin.json'
            path.write_text(json.dumps(card), encoding='utf-8')
            with self.assertRaises(pack.PackRefused):
                pack.load_card(path)

    def test_summary_and_change_record_follow_the_same_order(self):
        doc, _, path = self.build('CE-PLAN-37', record('Moa Joinery', 'ChatGPT (OpenAI)', 'Plus'))
        card = pack.load_card(CHATGPT)
        names = [card['features'][f]['name'] for f in pack.ORDER if card['plans']['Plus']['features'][f]['state'] == 'Available']
        summary = doc.split('<h2>Your setup in short</h2>')[1].split('<section class="page">')[0]
        self.assertEqual(re.findall(r'<li><strong>(.*?)\.</strong>', summary), names)
        changes = doc.split('<h2>Change record</h2>')[1]
        self.assertEqual(re.findall(r'<tr><td>(.*?)</td><td>Proposed', changes), names)
        self.assertEqual(path.parent.name, pack.OUT)
        self.assertTrue(path.name.endswith('_setup-plan.html'))
        self.assertIn('AI Setup Plan</span></p></header><h1 class="client" style="--n:11">Moa Joinery</h1>', doc)


if __name__ == '__main__':
    unittest.main()

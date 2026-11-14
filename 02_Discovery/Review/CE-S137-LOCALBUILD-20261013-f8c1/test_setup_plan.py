"""CE-FORM-SETUPPLAN: checks for output 1 of the outputs plan (D-OUTPUTSPLAN-20261103), on top of test_pack.py.
Protection items always come before files, the plan is made only from a finished, permitted form (part 2, D-SETUPPLAN-FORMFIRST-20261110), and each item says who must agree."""
import datetime
import html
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

    def protection(self, doc):
        return doc.split('<h2>What needs protecting</h2>')[1].split('<section class="page">')[0]

    def test_ticks_and_choices_say_what_changes_in_the_setup(self):
        rec = record('Moa Joinery', 'ChatGPT (OpenAI)', 'Plus')
        rec['answers'].update({'protection.kinds': answer(['Customer contact details', 'Health information', 'Something else']),
                               'protection.kinds_other': answer('Plans for unreleased products'),
                               'protection.backup_by': answer('Nobody does this yet'), 'protection.signin_by': answer('An outside IT company')})
        page = self.protection(self.build('CE-PLAN-30', rec)[0])
        self.assertIn('Customer contact details, Health information, Plans for unreleased products', page)
        self.assertIn(html.escape(pack.CUSTOMER_RULE), page)
        self.assertIn('Never put these into the AI: health information.', page)
        self.assertIn('Also keep this out of the AI: Plans for unreleased products.', page)
        self.assertIn('Nobody looks after backups yet.', page)
        self.assertIn('Backing up and exporting', page)
        self.assertIn('Settings, then Data controls. Under Export data', page)
        self.assertNotIn('Check before setting up', page)
        self.assertIn('An outside IT company helps when someone cannot sign in.', page)

    def test_a_plan_without_export_steps_still_says_check_before_setting_up(self):
        rec = record('Moa Joinery', 'ChatGPT (OpenAI)', 'Enterprise')
        rec['answers']['protection.backup_by'] = answer('Nobody does this yet')
        page = self.protection(self.build('CE-PLAN-32', rec)[0])
        self.assertNotIn('Backing up and exporting', page)
        self.assertIn('<strong>Check before setting up.</strong> The backup and export steps for ChatGPT (OpenAI) on the Enterprise plan', page)

    def test_business_owner_exports_for_members(self):
        rec = record('Moa Joinery', 'Claude (Anthropic)', 'Team')
        page = self.protection(self.build('CE-PLAN-33', rec)[0])
        self.assertIn('Organization settings, then Data and privacy', page)
        self.assertIn('Allow members to export their own data', page)

    def test_none_of_these_and_a_helper_add_no_backup_step(self):
        rec = record('Moa Joinery', 'ChatGPT (OpenAI)', 'Plus')
        rec['answers'].update({'protection.kinds': answer(['None of these']), 'protection.backup_by': answer('Me (the owner)')})
        page = self.protection(self.build('CE-PLAN-31', rec)[0])
        self.assertIn('keeps none of these kinds', page)
        self.assertIn('The owner looks after backups.', page)
        self.assertNotIn('Check before setting up', page)
        self.assertIn('Outside helpers change settings only when the owner agrees.', page)

    def test_prefer_not_to_answer_takes_the_safe_default(self):
        rec = record('Moa Joinery', 'ChatGPT (OpenAI)', 'Plus')
        rec['answers']['protection.kinds'] = answer([], 'declined')
        for key in ['protection.backup_by', 'protection.signin_by']:
            rec['answers'][key] = answer('', 'declined')
        page = self.protection(self.build('CE-PLAN-32', rec)[0])
        self.assertIn('Treat every kind on the AI policy', page)
        self.assertIn('Nobody looks after backups yet.', page)
        self.assertIn('Nobody helps with signing in yet.', page)
        self.assertEqual(page.count(pack.DECLINED), 3)

    def test_a_finished_plan_holds_no_unanswered_questions(self):
        doc, _, _ = self.build('CE-PLAN-33', record('Moa Joinery', 'ChatGPT (OpenAI)', 'Plus'))
        for gone in ['Still to find out', model.UNKNOWN, html.escape(model.UNKNOWN), 'Plan last seen', 'still to find out']:
            self.assertNotIn(gone, doc)
        glance = doc.split('<h2>Your AI at a glance</h2>')[1].split('<section class="page">')[0]
        self.assertIn('check the plan name matches', glance)
        self.assertIn('data-f="glance-1"', glance)
        found = doc.split('<h2>What we found</h2>')[1]
        self.assertIn('data-for="glance-1"', found)

    def test_unfinished_form_is_refused_with_its_open_questions(self):
        rec = record('Moa Joinery', 'ChatGPT (OpenAI)', 'Plus')
        rec['answers']['protection.backup_by'] = answer(model.UNKNOWN)
        rec['answers']['business.work'] = answer('', 'deferred')
        d = self.root / 'CE-PLAN-34'
        d.mkdir()
        (d / 'record.json').write_text(json.dumps(model.validate(rec)), encoding='utf-8')
        with self.assertRaises(pack.PackRefused) as e:
            pack.build(d, None, TODAY)
        msg = str(e.exception)
        self.assertIn('The owner has not finished the form', msg)
        self.assertIn('2 still open', msg)
        self.assertIn(f"- {pack._label('protection.backup_by')} ({model.UNKNOWN})", msg)
        self.assertIn(f"- {pack._label('business.work')} (Leave for later)", msg)
        self.assertFalse((d / pack.OUT).exists())

    def test_owner_finished_but_brad_has_not_reviewed_is_refused(self):
        rec = record('Moa Joinery', 'ChatGPT (OpenAI)', 'Plus')
        rec['workflows'] = []
        with self.assertRaises(pack.PackRefused) as e:
            self.build('CE-PLAN-35', rec)
        self.assertIn("Brad's review is not", str(e.exception))
        self.assertIn('Walk through at least one piece of work', str(e.exception))

    def test_same_permission_check_as_the_discovery_report(self):
        cases = [('CE-PLAN-36', {'consent.terms': answer('No')}), ('CE-PLAN-37', {'consent.notes': answer('Discuss first')}),
                 ('CE-PLAN-38', {'consent.no_limits': answer('', 'unanswered')}), ('CE-PLAN-39', {'consent.restrictions': answer('Only the owner')})]
        for code, change in cases:
            rec = record('Moa Joinery', 'ChatGPT (OpenAI)', 'Plus')
            rec['answers'].update(change)
            with self.assertRaises(PermissionError):
                model.permitted(model.validate(rec))
            with self.assertRaises(pack.PackRefused) as e:
                self.build(code, rec)
            self.assertIn('Nothing was built.', str(e.exception))
            self.assertFalse((self.root / code / pack.OUT).exists())

    def test_each_item_says_who_must_agree(self):
        rec = record('Moa Joinery', 'ChatGPT (OpenAI)', 'Go')
        rec['answers']['platform.control_chatgpt'] = answer('An outside IT helper')
        doc, _, _ = self.build('CE-PLAN-40', rec)
        self.assertEqual(doc.count('The owner, and an outside IT helper, who can change the settings.'), len(pack.FEATURES))
        quiet = record('Moa Joinery', 'ChatGPT (OpenAI)', 'Plus')
        quiet['answers']['platform.control_chatgpt'] = answer('', 'declined')
        doc, _, _ = self.build('CE-PLAN-41', quiet)
        self.assertIn('Who must agree', doc)
        self.assertNotIn('who can change the settings.', doc)
        self.assertEqual(pack.who_agrees(dict(settings_control='The owner')), 'The owner.')

    def test_not_on_plan_item_asks_nobody_to_agree(self):
        card = json.loads(CHATGPT.read_text(encoding='utf-8'))
        card['plans']['Free']['features']['memory'] = dict(state='Not on this plan', note='', sources=[])
        path = self.root / 'no-memory.json'
        path.write_text(json.dumps(card), encoding='utf-8')
        doc, _, _ = self.build('CE-PLAN-34', record('Moa Joinery', 'ChatGPT (OpenAI)', 'Free'), path)
        block = doc.split('<h3>Memory</h3>')[1].split('</section>')[0]
        self.assertNotIn('Who must agree', block)

    def test_permissions_are_shown(self):
        rec = record('Moa Joinery', 'ChatGPT (OpenAI)', 'Plus')
        rec['answers']['consent.ai'] = answer('Discuss first')
        doc, warnings, _ = self.build('CE-PLAN-42', rec)
        self.assertIn('Permissions the owner gave Clarity Engine', doc)
        self.assertIn('<td>Discuss first</td>', doc)
        self.assertIn('<td>Not answered</td>', doc)
        self.assertFalse(any('privacy terms' in w for w in warnings))

    def test_claude_team_puts_workspace_admin_first(self):
        rec = record('Moa Joinery', 'Claude (Anthropic)', 'Team', 'Business')
        rec['answers']['platform.control_claude'] = answer('A workplace administrator')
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
        rec = record('Moa Joinery', 'ChatGPT (OpenAI)', 'Business', 'Business')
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
        rec = record('Moa Joinery', 'ChatGPT (OpenAI)', 'Business', 'Business')
        doc, _, _ = self.build('CE-PLAN-45', rec)
        admin = doc.split('<h3>Workspace admin</h3>')[1].split('</section>')[0]
        self.assertIn('<textarea id="admin-0"', admin)
        self.assertIn('type="radio" name="admin-3" value="on"', admin)
        found = doc.split('<h2>What we found</h2>')[1].split('<section class="page">')[0]
        self.assertEqual(found.count('data-for="admin-'), 5)
        self.assertNotIn('Not found out yet', found)
        self.assertIn('data-none', found)
        self.assertIn('data-left hidden', found)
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
        # Ultra on the real card is checked now (0.9), so use a copy with every Ultra topic Not checked.
        card = json.loads(CLAUDE.read_text(encoding='utf-8'))
        for feature in card['plans']['Ultra']['features'].values():
            feature.clear()
            feature.update({'state': 'Not checked', 'note': '', 'sources': []})
        card_path = self.root / 'card-ultra-unchecked.json'
        card_path.write_text(json.dumps(card), encoding='utf-8')
        doc, _, _ = self.build('CE-PLAN-70', record('Moa Joinery', 'Claude (Anthropic)', 'Ultra'), card_path)
        block = doc.split('<h3>Memory</h3>')[1].split('</section>')[0]
        self.assertIn('Check before setting up.', block)
        self.assertIn('<textarea id="memory-0" rows="2" data-f="memory-0"', block)
        self.assertIn('What you found in the account and on the help page', block)

    def test_same_finding_in_two_topics_is_typed_once_and_listed_once(self):
        rec = record('Moa Joinery', 'Claude (Anthropic)', 'Team', 'Business')
        doc, _, _ = self.build('CE-PLAN-71', rec)
        sharing = doc.split('<h3>Sharing</h3>')[1].split('</section>')[0]
        self.assertIn('name="sharing-0" value="on" data-f="admin-2"', sharing)
        self.assertIn('name="admin-2" value="on" data-f="admin-2"', doc)
        found = doc.split('<h2>What we found</h2>')[1].split('<section class="page">')[0]
        self.assertEqual(found.count('<th>Share projects</th>'), 1)
        self.assertEqual(found.count('data-for="admin-2"'), 1)

    def test_business_training_asks_for_the_workspace_and_date_not_a_switch(self):
        rec = record('Moa Joinery', 'ChatGPT (OpenAI)', 'Business', 'Business')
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

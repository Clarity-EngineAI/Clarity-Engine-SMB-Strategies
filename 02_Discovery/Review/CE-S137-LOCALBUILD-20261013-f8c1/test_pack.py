"""CE-FORM-PLATFORMS-CHATGPT: the review's tests 1 to 6 for the record-plus-card pack builder.
Gemini, Copilot and Grok have no real cards yet, so test 1 uses stand-in cards marked Not checked, made only inside a temporary folder."""
import copy
import datetime
import json
import re
import tempfile
import unittest
from pathlib import Path

import model
import pack
from test_completeness import complete_record

TODAY = datetime.date(2026, 10, 30)
CHATGPT = pack.CARDS / 'chatgpt.json'
CLAUDE = pack.CARDS / 'claude.json'


def answer(value, state='answered'):
    return dict(state=state, value=value)


CONSENT = {'consent.terms': answer('Yes'), 'consent.notes': answer('Yes'), 'consent.no_limits': answer('Yes')}


def record(name, provider, plan, account='Personal'):
    """A finished form with permission given (part 2: the builder refuses anything less), for one AI service."""
    r = complete_record()
    k = model.SERVICE_KEYS.get(provider)
    r['answers'].update({'business.name': answer(name), 'platform.services': answer([provider]), **CONSENT})
    r['answers'][pack.PLAN_FIELDS.get(provider, 'platform.plan_other')] = answer(plan)
    if k:
        r['answers'][f'platform.account_{k}'] = answer(account)
    return r


def stand_in(provider, plan, folder):
    card = json.loads(CHATGPT.read_text(encoding='utf-8'))
    card.update(card='standin-' + provider.split()[0].lower(), provider=provider, version='0.0', sources={})
    card.pop('computers')
    card.pop('practice_file', None)
    for f in card['features'].values():
        f.update(steps=[], sources=[], plain='Not described yet.')
    card['plans'] = {plan: dict(account_types=[], features={f: dict(state='Not checked', note='', sources=[]) for f in pack.FEATURES})}
    path = Path(folder) / (card['card'] + '.json')
    path.write_text(json.dumps(card), encoding='utf-8')
    return path


class PackTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)

    def tearDown(self):
        self.tmp.cleanup()

    def client(self, code, rec):
        d = self.root / code
        d.mkdir()
        (d / 'record.json').write_text(json.dumps(model.validate(rec)), encoding='utf-8')
        return d

    def text(self, path):
        return path.read_text(encoding='utf-8')

    def test_cards_load_and_match_form_plan_choices(self):
        for path, provider in [(CHATGPT, 'ChatGPT (OpenAI)'), (CLAUDE, 'Claude (Anthropic)')]:
            card = pack.load_card(path)
            self.assertEqual(card['provider'], provider)
            self.assertEqual(list(card['plans']), model.PLANS[provider])
            self.assertIn(provider, model.PROVIDERS)

    def test_1_five_clients_five_providers_stay_separate(self):
        clients = [('CE-TEST-01', 'Pōhutukawa Plumbing', 'ChatGPT (OpenAI)', 'Plus', CHATGPT),
                   ('CE-TEST-02', 'Ruru Accounting', 'Claude (Anthropic)', 'Pro', CLAUDE),
                   ('CE-TEST-03', 'Tōtara Tiling', 'Gemini (Google)', 'Standard', None),
                   ('CE-TEST-04', 'Weka Web Design', 'Copilot (Microsoft)', 'Business Basic', None),
                   ('CE-TEST-05', 'Kea Courier Runs', 'Grok (xAI)', 'Basic', None)]
        names = [c[1] for c in clients]
        built = {}
        for code, name, provider, plan, card in clients:
            card = card or stand_in(provider, plan, self.root)
            path, _ = pack.build(self.client(code, record(name, provider, plan)), card, TODAY, [n for n in names if n != name])
            built[code] = (path, name, pack.load_card(card))
        for code, (path, name, card) in built.items():
            doc = self.text(path)
            self.assertIn(name, doc)
            self.assertIn(f'{code} · {card["provider"]} card {card["version"]}', doc)
            for other_code, (_, other_name, other_card) in built.items():
                if other_code != code:
                    self.assertNotIn(other_name, doc)
                    self.assertNotIn(other_code, doc)
                    self.assertNotIn(other_card['provider'], doc)
            self.assertEqual(doc.count(f'<p class="stamp">Clarity Engine · {code}'), 7)

    def test_1a_a_client_copy_carries_its_fonts_and_a_demo_copy_links_them(self):             # R-03
        client_path, _ = pack.build(self.client('CE-TEST-11', record('Moa Plumbing', 'ChatGPT (OpenAI)', 'Plus')), CHATGPT, TODAY)
        demo_path, _ = pack.build(self.client('CE-DEMO-11', record('Moa Plumbing', 'ChatGPT (OpenAI)', 'Plus')), CHATGPT, TODAY)
        client, demo = self.text(client_path), self.text(demo_path)
        self.assertEqual(client.count("data:font/woff2;base64,"), 3)
        self.assertNotIn('../', re.findall(r"url\('[^']*'\)", client).__str__())             # no file link in the font rules
        self.assertNotIn('.woff2\')', client.replace("format('woff2')", ''))
        self.assertEqual(demo.count("data:font/woff2;base64,"), 0)
        self.assertEqual(demo.count('.woff2'), 3)
        self.assertGreater(len(client) - len(demo), 250000)                                        # about 280 KB bigger, as the roadmap said

    def test_1b_builder_refuses_a_pack_holding_another_clients_name(self):
        d = self.client('CE-TEST-06', record('Tūī Cafe', 'ChatGPT (OpenAI)', 'Plus'))
        with self.assertRaises(pack.PackRefused):
            pack.build(d, CHATGPT, TODAY, ['Tūī Cafe'])
        self.assertFalse((d / pack.OUT).exists())

    def test_2_plan_without_projects_gives_no_steps(self):
        card = json.loads(CHATGPT.read_text(encoding='utf-8'))
        card['plans']['Free']['features']['projects'] = dict(state='Not on this plan', note='', sources=[])
        path = self.root / 'no-projects.json'
        path.write_text(json.dumps(card), encoding='utf-8')
        out, _ = pack.build(self.client('CE-TEST-07', record('Moa Joinery', 'ChatGPT (OpenAI)', 'Free')), path, TODAY)
        block = self.text(out).split('<h3>Projects</h3>')[1].split('</section>')[0]
        self.assertIn('Not available on this plan', block)
        self.assertNotIn('<ol>', block)
        self.assertNotIn('Project settings', block)

    def test_3_not_checked_feature_says_check_first(self):
        out, _ = pack.build(self.client('CE-TEST-08', record('Moa Joinery', 'ChatGPT (OpenAI)', 'Free')), CHATGPT, TODAY)
        block = self.text(out).split('<h3>Folders the AI can open</h3>')[1].split('</section>')[0]
        self.assertIn('Check before setting up', block)
        self.assertNotIn('<ol>', block)

    def test_4_card_past_recheck_date_warns(self):
        d = self.client('CE-TEST-09', record('Moa Joinery', 'ChatGPT (OpenAI)', 'Plus'))
        _, fresh = pack.build(d, CHATGPT, TODAY)
        self.assertFalse(any('recheck' in w for w in fresh))
        out, late = pack.build(d, CHATGPT, datetime.date(2027, 3, 1))
        self.assertTrue(any('due for a recheck on 14 February 2027' in w for w in late))
        self.assertIn('due for a recheck', self.text(out))

    def test_5_changed_plan_saved_and_reopened_changes_the_pack(self):
        d = self.client('CE-TEST-10', record('Moa Joinery', 'ChatGPT (OpenAI)', 'Free'))
        first = self.text(pack.build(d, None, TODAY)[0])
        self.assertIn('Only 3 uploads a day', first)
        saved = json.loads((d / 'record.json').read_text(encoding='utf-8'))
        saved['answers']['platform.plan_chatgpt'] = answer('Pro')
        (d / 'record.json').write_text(json.dumps(model.validate(saved)), encoding='utf-8')
        reopened = model.validate(json.loads((d / 'record.json').read_text(encoding='utf-8')))
        self.assertEqual(reopened['answers']['platform.plan_chatgpt']['value'], 'Pro')
        second = self.text(pack.build(d, None, TODAY)[0])
        self.assertNotIn('Only 3 uploads a day', second)
        self.assertIn('100 GB of file storage', second)
        self.assertIn('<td>Pro</td>', second)

    def test_6_record_and_card_that_do_not_match_are_refused(self):
        claude_client = self.client('CE-TEST-11', record('Moa Joinery', 'Claude (Anthropic)', 'Pro'))
        with self.assertRaises(pack.PackRefused):
            pack.build(claude_client, CHATGPT, TODAY)
        chatgpt_client = self.client('CE-TEST-12', record('Moa Joinery', 'ChatGPT (OpenAI)', 'Plus'))
        with self.assertRaises(pack.PackRefused):
            pack.build(chatgpt_client, CLAUDE, TODAY)
        unknown = self.client('CE-TEST-13', record('Moa Joinery', 'ChatGPT (OpenAI)', model.UNKNOWN, ))
        with self.assertRaises(pack.PackRefused):
            pack.build(unknown, CHATGPT, TODAY)
        nocard = self.client('CE-TEST-14', record('Moa Joinery', 'Gemini (Google)', 'Standard'))
        with self.assertRaises(pack.PackRefused):
            pack.build(nocard, None, TODAY)
        for d in [claude_client, chatgpt_client, unknown, nocard]:
            self.assertFalse((d / pack.OUT).exists())

    def test_bad_client_code_is_refused(self):
        d = self.root / 'kereru'
        d.mkdir()
        (d / 'record.json').write_text(json.dumps(model.validate(record('X', 'ChatGPT (OpenAI)', 'Plus'))), encoding='utf-8')
        with self.assertRaises(pack.PackRefused):
            pack.build(d, CHATGPT, TODAY)

    def test_business_plan_on_personal_account_warns(self):
        _, warnings = pack.build(self.client('CE-TEST-15', record('Moa Joinery', 'ChatGPT (OpenAI)', 'Business', 'Personal')), CHATGPT, TODAY)
        self.assertTrue(any('Check the account' in w for w in warnings))

    def desktop(self, code, provider, plan, devices):
        rec = record('Moa Joinery', provider, plan)
        if devices is not None:
            rec['answers']['platform.devices'] = answer(devices)
        out, _ = pack.build(self.client(code, rec), None, TODAY)
        return self.text(out).split('<h3>Desktop app</h3>')[1].split('</section>')[0]

    def test_7_mac_record_gets_mac_steps_only(self):
        for code, provider, plan, mac, windows in [('CE-TEST-16', 'ChatGPT (OpenAI)', 'Plus', 'macOS 14', 'Microsoft Store'),
                                                   ('CE-TEST-17', 'Claude (Anthropic)', 'Pro', 'macOS 13', 'Start menu')]:
            block = self.desktop(code, provider, plan, ['Web browser', 'Mac app'])
            self.assertIn('On a Mac', block)
            self.assertIn(mac, block)
            self.assertNotIn('On a Windows', block)
            self.assertNotIn(windows, block)

    def test_8_windows_record_gets_windows_steps_only(self):
        block = self.desktop('CE-TEST-18', 'Claude (Anthropic)', 'Max', ['Windows app'])
        self.assertIn('On a Windows', block)
        self.assertIn('not on Windows', block)
        self.assertNotIn('On a Mac', block)
        self.assertNotIn('Option key', block)

    def test_9_computers_not_given_get_both(self):
        rec = record('Moa Joinery', 'ChatGPT (OpenAI)', 'Plus')
        rec['answers']['platform.devices'] = answer([], 'declined')
        block = self.text(pack.build(self.client('CE-TEST-19', rec), None, TODAY)[0]).split('<h3>Desktop app</h3>')[1].split('</section>')[0]
        self.assertIn('On a Mac', block)
        self.assertIn('On a Windows', block)

    def test_10_web_and_phone_only_get_neither_and_no_menu_warning(self):
        rec = record('Moa Joinery', 'ChatGPT (OpenAI)', 'Plus')
        rec['answers']['platform.devices'] = answer(['Web browser', 'Android app'])
        text = self.text(pack.build(self.client('CE-TEST-21', rec), None, TODAY)[0])
        self.assertNotIn('On a Mac', text)
        self.assertNotIn('On a Windows', text)
        self.assertNotIn('were not compared with the web', text)

    def test_11_computer_steps_need_listed_sources_and_known_names(self):
        card = json.loads(CHATGPT.read_text(encoding='utf-8'))
        bad_source = copy.deepcopy(card)
        bad_source['computers']['Mac app']['features']['desktop_app']['sources'] = ['O99']
        bad_name = copy.deepcopy(card)
        bad_name['computers']['Linux app'] = bad_name['computers']['Mac app']
        for i, broken in enumerate([bad_source, bad_name]):
            path = self.root / f'broken-{i}.json'
            path.write_text(json.dumps(broken), encoding='utf-8')
            with self.assertRaises(pack.PackRefused):
                pack.load_card(path)


if __name__ == '__main__':
    unittest.main()

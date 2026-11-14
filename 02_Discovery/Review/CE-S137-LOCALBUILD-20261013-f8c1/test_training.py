"""CE-TRAININGPLAN-BUILD-20261114: checks for the owner training plan builder (training.py) and the lesson packs (training_lessons.py).
Each test names the teaching requirement it marks (TEACHING_REQUIREMENTS.md, checks 1 to 21, D-TEACHREQ-20261114). Checks that need a person to judge (is a word explained well, does a beginner follow it)
are not here: they are marked by a read-through, which is not a trial."""
import copy
import datetime
import json
import re
import tempfile
import unittest
from html import unescape
from pathlib import Path

import model
import pack
import training
from html import escape as html_escape
import training_lessons as lessons
from test_pack import CHATGPT, CLAUDE, TODAY, answer, record

ALL_SETUP = list(lessons.SETUP)
POLICY = {'signed': True, 'contact': 'Mere', 'business_never': ["Alarm and gate codes for customers' homes"]}
SCREEN_WORDS = re.compile(r'\b(settings?|menus?|buttons?|tabs?|sidebar|screens?|click|tap|icon|dropdown|toggle|personalization)\b', re.I)


def strip_html(html):
    html = re.sub(r'<style>.*?</style>|<svg.*?</svg>|<script>.*?</script>', '', html, flags=re.S)
    return re.sub(r'\s+', ' ', unescape(re.sub(r'<[^>]+>', ' ', html)))


class TrainingTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.n = 0

    def tearDown(self):
        self.tmp.cleanup()

    def build(self, rec, setup=ALL_SETUP, policy=POLICY, card=None, raw_inputs=None, others=()):
        self.n += 1
        d = self.root / f'CE-DEMO-{self.n:02d}'
        d.mkdir()
        (d / 'record.json').write_text(json.dumps(model.validate(rec)), encoding='utf-8')
        if raw_inputs is not None:
            (d / training.INPUTS).write_text(raw_inputs, encoding='utf-8')
        elif setup is not None:
            (d / training.INPUTS).write_text(json.dumps({'setup_checked': setup, 'ai_policy': policy}), encoding='utf-8')
        result = training.build(d, card, TODAY, others)
        path, warnings, shown, out = result[0]
        return path.read_text(encoding='utf-8'), shown, out, warnings

    def lesson_html(self, html, title):
        """The page for one lesson."""
        pages = html.split('<section class="page">')
        return next(p for p in pages if f'<h2>{title}</h2>' in p)

    def chatgpt(self, plan='Business', personal='Yes'):
        rec = record('Moa Plumbing', 'ChatGPT (OpenAI)', plan)
        rec['answers']['ai.personal'] = answer(personal)
        return rec

    # Check 1, 3, 8, 10, 11
    def test_every_pack_has_the_parts_the_checks_ask_for(self):
        for l in [lessons.STARTER] + lessons.LESSONS:
            with self.subTest(l['key']):
                self.assertTrue(l['goal'].startswith('You will '))                      # 1
                self.assertGreaterEqual(len(l['terms']), 1)                              # 8
                self.assertTrue(l['example'])                                            # 10
                self.assertTrue(2 <= len(l['ready']) <= 4)                               # 11
                self.assertTrue(all(name.strip() for _, name, _ in l['ready']))          # 11: each line says what it is for
                self.assertTrue(l['must'].strip() and l['must_include'].strip())         # 11, 14
                self.assertIn(l['key'], lessons.SHORT)                                   # 19
                self.assertTrue(l['come_back'].endswith('?') and l['answer'])            # 20
                for step in ['s1', 's2']:
                    self.assertTrue(all(l[step].get(k) for k in ['check', 'expect', 'fix']))  # 17, 18
                self.assertEqual(len(l['skeleton'].split('[')) - 1, len(l['skeleton'].split(']')) - 1)

    def test_no_pack_or_built_page_says_ask_brad_as_the_only_proof(self):                # 17
        for l in [lessons.STARTER] + lessons.LESSONS:
            self.assertNotIn('brad', json.dumps(l).lower())
        html, _, _, _ = self.build(self.chatgpt('Business', 'No'))
        self.assertNotIn('brad', strip_html(html).lower())

    def test_ready_lines_and_skeletons_hold_no_private_details(self):                    # 11, 15
        pattern = re.compile(r'@|\b\d{3}[ -]?\d{3,4}\b|\b(john|mere|smith)\b', re.I)
        for l in [lessons.STARTER] + lessons.LESSONS:
            for _, _, text in l['ready']:
                self.assertIsNone(pattern.search(text), (l['key'], text))
            self.assertIsNone(pattern.search(l['skeleton']), l['key'])

    # Check 4, 5, 13, 14, 16, 17, 18, 19, 20 on every filled lesson
    def test_a_filled_lesson_has_every_part_in_order(self):
        html, shown, out, _ = self.build(self.chatgpt('Business', 'No'))
        self.assertEqual(len(shown), 10)
        for number, key in enumerate(shown):
            l = next(x for x in [lessons.STARTER] + lessons.LESSONS if x['key'] == key)
            page = self.lesson_html(html, l['title'])
            text = strip_html(page)
            for a, b in [('Look back', 'Words in this lesson'), ('Where you start: step 1.', 'Finished example'), ('Step 1: copy and paste', 'Step 2: choose and edit'),
                         ('Step 2: choose and edit', 'Step 3: fill in the blanks'), ('Step 3: fill in the blanks', 'Step 4: write your own'),
                         ('Step 4: write your own', 'If you get stuck'), ('If you get stuck', 'Come back to this'), ('Come back to this', 'Done once:')]:
                self.assertLess(text.index(a), text.index(b), f'{key}: {a} before {b}')
            for n in (2, 3, 4):
                self.assertIn(f'(only after step {n - 1} worked)', text)                  # 13
            self.assertIn('Before you start: step 1 should have left', text)            # 16
            self.assertIn('Leave out customer, staff, money and health details.', text)  # 15
            self.assertEqual(page.count('<p class="label">Check this</p>'), 4, key)        # 17: every step has its own
            self.assertEqual(page.count('<strong>Check this</strong> and'), 0, key)       # steps 3 and 4 print their own check, no flip back to step 2
            self.assertEqual(text.count('If you do not see this:'), 4, key)               # 18: one fix per step
            self.assertIn('Finished example (skip this if you have done it before)', text)  # 10
            self.assertIn('Ticking Stuck, or Check this not working twice, both count as stuck.', text)  # 19
            self.assertIn('Can do it alone:', text)                                       # 20
            self.assertIn('<textarea', page)
            self.assertIn('type="checkbox"', page)
            ols = re.findall(r'<ol class="steps">(.*?)</ol>', page, flags=re.S)
            self.assertTrue(ols, key)
            for ol in ols:                                                                # 4, 5
                rows = re.findall(r'<li>', ol)
                self.assertLessEqual(len(rows), 5, f'{key}: five Do this lines or fewer')
                self.assertNotIn(';', strip_html(ol))
            if number == 0:
                self.assertIn('First lesson. Nothing to look back on yet.', text)       # 2

    def test_look_back_asks_the_lesson_before_it_with_the_answer(self):                   # 2
        html, shown, _, _ = self.build(self.chatgpt('Business', 'No'))
        by = {x['key']: x for x in [lessons.STARTER] + lessons.LESSONS}
        for before, after in zip(shown, shown[1:]):
            text = strip_html(self.lesson_html(html, by[after]['title']))
            self.assertIn(by[before]['come_back'], text)
            self.assertIn(by[before]['answer'], text)

    # Check 6: only card lines name a screen
    def test_no_screen_word_outside_a_card_line(self):
        html, shown, _, _ = self.build(self.chatgpt('Business', 'No'))
        for key in shown:
            l = next(x for x in [lessons.STARTER] + lessons.LESSONS if x['key'] == key)
            page = self.lesson_html(html, l['title'])
            bare = re.sub(r'<span class="cardline".*?</span>', '', page, flags=re.S)
            bare = strip_html(bare)
            self.assertIsNone(SCREEN_WORDS.search(bare), f'{key}: {SCREEN_WORDS.search(bare)}')

    def test_card_lines_are_the_card_word_for_word(self):                                  # 6
        card = pack.load_card(CHATGPT)
        html, _, _, _ = self.build(self.chatgpt('Business'))
        seen = re.findall(r'<span class="cardline" data-card="(\w+)\.steps\.(\d+)">(.*?)</span>', html)
        self.assertTrue(seen)
        for feature, index, text in seen:
            from html import unescape
            self.assertEqual(unescape(text), card['features'][feature]['steps'][int(index)])
        self.assertEqual({f for f, _, _ in seen}, {'memory', 'files'})

    def test_a_card_change_changes_the_lesson_without_touching_the_pack(self):            # 6
        card = json.loads(CHATGPT.read_text(encoding='utf-8'))
        card['features']['memory']['steps'][0] = 'Open the Brain page.'
        path = self.root / 'chatgpt-changed.json'
        path.write_text(json.dumps(card), encoding='utf-8')
        html, _, _, _ = self.build(self.chatgpt('Business'), card=path)
        self.assertIn('Open the Brain page.', html)
        self.assertNotIn('Personalization', html)

    # Check 7
    def card_with(self, feature, state, plan='Business'):
        card = json.loads(CHATGPT.read_text(encoding='utf-8'))
        card['plans'][plan]['features'][feature]['state'] = state
        path = self.root / f'card-{feature}-{state[:3]}.json'
        path.write_text(json.dumps(card), encoding='utf-8')
        return path

    def test_not_on_this_plan_leaves_the_lesson_out_with_a_reason(self):
        html, shown, out, _ = self.build(self.chatgpt('Business'), card=self.card_with('files', 'Not on this plan'))
        self.assertNotIn('files', shown)
        line = next(o for o in out if o.startswith('Using files and apps safely'))
        self.assertEqual(line, 'Using files and apps safely: left out, because the Business plan does not include Files.')
        self.assertIn(line, strip_html(html))
        self.assertNotIn('Using files and apps safely</h2>', html)

    def test_not_checked_says_after_we_check_your_plan_and_gives_no_steps(self):
        html, shown, out, _ = self.build(self.chatgpt('Business'), card=self.card_with('memory', 'Not checked'))
        self.assertNotIn('memory', shown)
        self.assertIn('Memory habits: after we check your plan.', out)
        self.assertNotIn('Memory habits</h2>', html)
        self.assertNotIn('Personalization', html)

    def test_a_card_with_no_steps_for_a_lesson_says_the_steps_are_missing(self):         # F5
        card = json.loads(CLAUDE.read_text(encoding='utf-8'))
        card['features']['memory']['steps'] = []
        card['features']['files']['steps'] = []
        path = self.root / 'claude-nosteps.json'
        path.write_text(json.dumps(card), encoding='utf-8')
        html, shown, out, _ = self.build(record('Moa Plumbing', 'Claude (Anthropic)', 'Team'), card=path)
        self.assertIn('Memory habits: after we add the steps for your AI.', out)
        self.assertIn('Using files and apps safely: after we add the steps for your AI.', out)
        self.assertIn('projects', shown)
        self.assertIn('Claude', strip_html(self.lesson_html(html, 'Working in projects')))

    def test_a_plan_without_projects_leaves_that_lesson_out(self):
        _, shown, out, _ = self.build(self.chatgpt('Business'), card=self.card_with('projects', 'Not on this plan'))
        self.assertNotIn('projects', shown)
        self.assertIn('Working in projects: left out, because the Business plan does not include Projects.', out)

    def test_an_unchecked_plan_leaves_the_lesson_out_and_says_so(self):
        # Ultra on the real card is checked now (0.9), so use a copy with every Ultra topic Not checked.
        card = json.loads(CLAUDE.read_text(encoding='utf-8'))
        for feature in card['plans']['Ultra']['features'].values():
            feature.clear()
            feature.update({'state': 'Not checked', 'note': '', 'sources': []})
        card_path = self.root / 'card-ultra-unchecked.json'
        card_path.write_text(json.dumps(card), encoding='utf-8')
        _, shown, out, _ = self.build(record('Moa Plumbing', 'Claude (Anthropic)', 'Ultra'), card=card_path)
        self.assertNotIn('projects', shown)
        self.assertIn('Working in projects: after we check your plan.', out)

    # Check 21 and the leave-out rule
    def test_nothing_that_relies_on_a_setup_step_prints_until_that_step_is_checked(self):
        for step in lessons.SETUP:
            with self.subTest(step):
                _, shown, out, _ = self.build(self.chatgpt('Business'), setup=[s for s in ALL_SETUP if s != step])
                for l in lessons.LESSONS:
                    if step in l['needs']:
                        self.assertNotIn(l['key'], shown)
                        self.assertIn(f'{l["title"]}: after {lessons.SETUP[step]}.', out)
                    elif 'ai_policy' not in l['needs'] or POLICY['signed']:
                        self.assertIn(l['key'], shown, l['key'])

    def test_no_inputs_file_means_no_policy_is_signed_so_nothing_is_built(self):          # R-20
        with self.assertRaises(pack.PackRefused) as e:
            self.build(self.chatgpt('Business', 'Yes'), setup=None)
        self.assertIn('AI policy is not signed', str(e.exception))

    def test_a_signed_policy_with_no_setup_steps_checked_shows_no_lessons(self):
        html, shown, out, _ = self.build(self.chatgpt('Business', 'Yes'), setup=[])
        self.assertEqual(shown, [])
        self.assertEqual(len(out), 9)  # nine lessons; the starter is not asked for here
        self.assertIn('No lesson is ready for you yet.', strip_html(html))

    def test_every_pack_names_the_setup_step_it_relies_on(self):                           # 21
        for l in lessons.LESSONS:
            self.assertIn('work_account', l['needs'], l['key'])                           # every lesson says "your work account"
            for n in l['needs']:
                self.assertTrue(n in lessons.SETUP or n == 'ai_policy')

    def test_lines_pointing_at_the_shared_place_are_held_until_that_step_is_checked(self):     # R-04
        self.assertIn('shared_place', lessons.SETUP)
        with_it = [l['key'] for l in lessons.LESSONS if any(lessons.KEEP in str(v) for v in l.values())]
        self.assertEqual(sorted(with_it), ['memory', 'projects', 'repeat', 'voice'])
        held, shown, _, _ = self.build(self.chatgpt('Business'), setup=[s for s in ALL_SETUP if s != 'shared_place'])
        full, shown_full, _, _ = self.build(self.chatgpt('Business'))
        self.assertNotIn('one place your business keeps', strip_html(held))
        self.assertIn('one place your business keeps', strip_html(full))
        self.assertEqual(shown, shown_full)                                                   # held lines, not held lessons
        self.assertNotIn('files inside your projects', strip_html(full))
        self.assertNotIn('files in your projects', strip_html(full))
        self.assertIn('Not for memory: prices, customer names and house rules.', strip_html(held))   # the teaching stays

    def test_without_a_signed_policy_no_training_plan_is_built_and_no_file_is_written(self):   # R-20
        with self.assertRaises(pack.PackRefused) as e:
            self.build(self.chatgpt('Business'), policy=dict(POLICY, signed=False))
        self.assertIn('Make it safe first, then train', str(e.exception))
        self.assertEqual(list(self.root.glob('CE-DEMO-*/outputs/*')), [])

    def test_a_real_client_code_is_refused_until_the_policy_template_is_cleared(self):        # R-17
        d = self.root / 'CE-MOA-01'
        d.mkdir()
        (d / 'record.json').write_text(json.dumps(model.validate(self.chatgpt('Business'))), encoding='utf-8')
        (d / training.INPUTS).write_text(json.dumps({'setup_checked': ALL_SETUP, 'ai_policy': POLICY}), encoding='utf-8')
        with self.assertRaises(pack.PackRefused) as e:
            training.build(d, None, TODAY)
        self.assertIn('not cleared for a real client', str(e.exception))
        self.assertFalse((d / 'outputs').exists())
        pack.POLICY_TEMPLATE_CLEARED = True
        try:
            path = training.build(d, None, TODAY)[0][0]
            self.assertIn('data:font/woff2;base64,', path.read_text(encoding='utf-8'))   # R-03: a client copy carries its fonts
        finally:
            pack.POLICY_TEMPLATE_CLEARED = False

    def test_policy_lines_come_from_the_form_and_the_policy_with_your_business_marks(self):  # 12
        rec = self.chatgpt('Business')
        rec['answers']['protection.kinds'] = answer(['Health information', 'Bank account, card and payment details'])
        html, _, _, _ = self.build(rec)
        page = self.lesson_html(html, 'What can go into the AI')
        items = re.findall(r'<li>(.*?)</li>', page.split('What stays out (your AI policy, section 3)')[1].split('</ul>')[0])
        self.assertEqual(items[0], "Alarm and gate codes for customers' homes. (your business)".replace("'", '&#x27;'))
        self.assertTrue(items[1].startswith('Bank account') and items[1].endswith('(your business)'))
        self.assertTrue(items[2].startswith("Anyone&#x27;s health") and items[2].endswith('(your business)'))
        self.assertEqual(len(items), 7)
        self.assertEqual([i for i in items if '(your business)' in i].__len__(), 3)
        self.assertIn('ask Mere', strip_html(page))

    def test_unticked_kinds_are_not_marked_your_business(self):
        rec = self.chatgpt('Business')
        rec['answers']['protection.kinds'] = answer(['None of these'])
        html, _, _, _ = self.build(rec, policy=dict(POLICY, business_never=[]))
        page = self.lesson_html(html, 'What can go into the AI')
        self.assertNotIn('(your business)', page)

    def test_the_cover_says_setup_is_done_only_when_every_step_is_checked(self):          # F6
        done, _, _, _ = self.build(self.chatgpt('Business'))
        self.assertIn('Clarity Engine setup has already done the settings.', strip_html(done))
        part, _, _, _ = self.build(self.chatgpt('Business'), setup=['work_account'])
        text = strip_html(part)
        self.assertNotIn('has already done the settings', text)
        self.assertIn('Some settings are still being set up.', text)

    def test_something_else_in_the_form_reaches_the_stays_out_list(self):                # F21
        rec = self.chatgpt('Business')
        rec['answers']['protection.kinds'] = answer(['Something else'])
        rec['answers']['protection.kinds_other'] = answer('Supplier price lists')
        html, _, _, _ = self.build(rec)
        page = self.lesson_html(html, 'What can go into the AI')
        self.assertIn('Supplier price lists. (your business)', strip_html(page))

    def test_memory_check_passes_in_a_good_account_and_lessons_name_one_place_to_keep(self):  # F3, F15
        html, _, _, _ = self.build(self.chatgpt('Business'))
        page = strip_html(self.lesson_html(html, 'Memory habits'))
        self.assertNotIn('Both lists say the same things', page)
        self.assertIn('Look in the list there for a customer name, a price or a staff matter.', page)
        self.assertNotIn('shared folder', strip_html(html))
        self.assertNotIn('phone or computer', strip_html(html))

    def test_the_files_lesson_starts_with_a_made_up_file(self):                           # F17
        html, _, _, _ = self.build(self.chatgpt('Business'))
        page = strip_html(self.lesson_html(html, 'Using files and apps safely'))
        self.assertIn('Use a made-up file for this step', page)
        self.assertIn('Use a real file from this week.', page)

    def test_the_ongoing_lesson_teaches_one_habit(self):                                   # F14
        html, _, _, _ = self.build(self.chatgpt('Business'))
        page = strip_html(self.lesson_html(html, 'Ongoing work'))
        self.assertEqual(lessons.LESSONS[5]['come_back'], 'Why ask for a plan first?')
        self.assertEqual(len(lessons.LESSONS[5]['ready']), 2)
        self.assertIn('Optional, for a long chat', page)

    # Starter and opening
    def test_never_used_ai_gets_the_starter_first_and_others_do_not(self):
        for personal, expected in [('No', True), ('Yes', False), ('A little', False)]:
            _, shown, _, _ = self.build(self.chatgpt('Business', personal))
            self.assertEqual(shown[0] == 'starter', expected, personal)
        _, shown, _, _ = self.build(self.chatgpt('Business', 'No'))
        self.assertEqual(shown.index('starter'), 0)
        self.assertEqual(shown[1], 'privacy')

    def test_opening_quotes_what_the_owner_asked_for_and_does_not_guess(self):
        rec = self.chatgpt('Business')
        rec['answers']['ai.help'] = answer('How to keep customer details out of it.')
        html, _, _, _ = self.build(rec)
        text = strip_html(html)
        self.assertIn('How to keep customer details out of it.', text)
        self.assertIn('We will match this to a lesson at your next check-in.', text)

    def test_every_lesson_starts_at_step_one_in_version_one(self):                         # table "Starting step by level"
        html, shown, _, _ = self.build(self.chatgpt('Business'))
        self.assertEqual(html.count('Where you start:</strong> step 1.'), len(shown))
        self.assertNotIn('Where you start: step 2', strip_html(html))

    # Invented promises, dates and money
    def test_no_prices_or_promised_dates_are_invented(self):
        html, _, _, _ = self.build(self.chatgpt('Business', 'No'))
        text = strip_html(html)
        self.assertNotIn('$', text)
        self.assertNotRegex(text, r'\b(guarantee|within \d+ (days|weeks)|by (monday|friday))\b')
        dates = set(re.findall(r'\b\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \d{4}\b', text))
        self.assertEqual(dates, {'14 November 2026'})                                          # the card's checked date, nothing else

    # Gates shared with the setup plan
    def test_an_unfinished_form_is_refused_and_says_training_plan(self):
        rec = self.chatgpt('Business')
        rec['answers']['ai.personal'] = answer(model.UNKNOWN)
        with self.assertRaises(pack.PackRefused) as e:
            self.build(rec)
        self.assertIn('no training plan was made', str(e.exception))

    def test_a_service_without_a_card_is_refused(self):
        with self.assertRaises(pack.PackRefused):
            self.build(record('Moa Plumbing', 'Gemini (Google)', 'Pro'))

    def test_another_clients_name_in_the_plan_stops_the_build(self):
        with self.assertRaises(pack.PackRefused):
            self.build(self.chatgpt('Business'), others=['Moa Plumbing'])

    # Small roadmap rows R-10, R-11, R-13, R-16 (15 Nov 2026)
    def test_r10_labels_are_at_least_15_px(self):
        m = re.search(r'\.label\{[^}]*font-size:([\d.]+)rem', pack.STYLE)
        self.assertGreaterEqual(float(m.group(1)) * 16, 15)

    def test_r11_a_client_named_engine_does_not_block_the_build(self):
        html, _, _, _ = self.build(self.chatgpt('Business'), others=['Engine', 'clarity engine'])
        self.assertIn('Clarity Engine', html)
        with self.assertRaises(pack.PackRefused):
            self.build(self.chatgpt('Business'), others=['Moa Plumbing'])
        self.assertNotIn('Engine', pack.visible_text('<style>.x{}</style><p title="Engine">Clarity  Engine and ChatGPT</p>'))

    def test_r11_a_service_without_a_card_gets_one_line(self):
        rec = self.chatgpt('Business')
        rec['answers']['platform.services'] = answer(['ChatGPT (OpenAI)', 'Gemini (Google)'])
        html, _, _, _ = self.build(rec)
        self.assertIn('Gemini (Google): no training plan yet.', strip_html(html))
        self.assertNotIn('no training plan yet', strip_html(self.build(self.chatgpt('Business'))[0]))

    def test_r13_the_cover_warns_about_private_windows(self):
        html, _, _, _ = self.build(self.chatgpt('Business'))
        self.assertEqual(strip_html(html.split('<section class="page">')[1]).count('In a private window, notes are lost when you close it.'), 1)

    def test_r16_business_line_ends_with_a_full_stop_and_bullets_are_gone(self):
        html, _, _, _ = self.build(self.chatgpt('Business'))
        self.assertNotIn('bullet', strip_html(html).lower())
        self.assertIn("customers' homes. (your business)", strip_html(html))

    def test_r16_voice_check_can_fail_and_every_do_line_has_a_tick_box(self):
        self.assertNotIn('or none at all', ''.join(str(l) for l in lessons.LESSONS))
        self.assertIn('at least one phrase to change', ''.join(str(l) for l in lessons.LESSONS))
        html, _, _, _ = self.build(self.chatgpt('Business'))
        for ol in re.findall(r'<ol class="steps">(.*?)</ol>', html, flags=re.S):
            lis = re.findall(r'<li>(.*?)</li>', ol, flags=re.S)
            self.assertTrue(lis and all('type="checkbox"' in li for li in lis))

    # R-19 (15 Nov 2026): the files lesson shows how to make its made-up file
    def test_r19_files_lesson_prints_the_three_lines_and_the_card_save_steps(self):
        for card_path, svc in ((CHATGPT, self.chatgpt('Business')), (CLAUDE, None)):
            rec = svc or record('Moa Plumbing', 'Claude (Anthropic)', 'Team')
            html, shown, _, _ = self.build(rec)
            page = self.lesson_html(html, 'Using files and apps safely')
            for line in lessons.LESSONS[-1]['made_up']:
                self.assertIn(line, strip_html(page))
            self.assertEqual(len(lessons.LESSONS[-1]['made_up']), 3)
            card = pack.load_card(card_path)
            for key in ('Mac', 'Windows'):
                for i, step in enumerate(card['practice_file'][key]['steps']):
                    self.assertIn(f'data-card="practice_file.{key}.steps.{i}">{html_escape(step)}</span>', page)
            self.assertIn('Paste the three lines into the note.', page)
            self.assertEqual(page.count('On a Mac'), 1)
            self.assertEqual(page.count('On a Windows computer'), 1)

    def test_r19_save_step_sources_are_listed_and_the_lesson_does_not_break_without_them(self):
        card = json.loads(CHATGPT.read_text(encoding='utf-8'))
        for item in card['practice_file'].values():
            self.assertTrue(all(code in card['sources'] for code in item['sources']))
        del card['practice_file']
        path = self.root / 'card-no-practice-file.json'
        path.write_text(json.dumps(card), encoding='utf-8')
        html, _, _, _ = self.build(self.chatgpt('Business'), card=path)
        text = strip_html(self.lesson_html(html, 'Using files and apps safely'))
        self.assertIn('Not sure how to save them as a file? Ask at the next check-in', text)

    def test_a_bad_inputs_file_is_refused(self):
        for raw in ['not json', json.dumps({'setup_checked': ['nonsense']}), json.dumps({'ai_policy': {'business_never': 'x'}})]:
            with self.assertRaises(pack.PackRefused):
                self.build(self.chatgpt('Business'), raw_inputs=raw)

    def test_a_wrongly_shaped_inputs_file_is_refused_not_a_crash(self):                  # audit 2
        for raw in [json.dumps({'setup_checked': None}), json.dumps({'setup_checked': [{'a': 1}]}), json.dumps({'ai_policy': []}), '[]',
                    json.dumps({'project_name': {'a': 1}}), json.dumps({'ai_policy': {'signed': True, 'contact': 42}})]:
            with self.subTest(raw), self.assertRaises(pack.PackRefused):
                self.build(self.chatgpt('Business'), raw_inputs=raw)
        self.n += 1
        d = self.root / f'CE-DEMO-{self.n:02d}'
        d.mkdir()
        (d / 'record.json').write_text(json.dumps(model.validate(self.chatgpt('Business'))), encoding='utf-8')
        (d / training.INPUTS).write_bytes(b'\xff\xfe{')
        with self.assertRaises(pack.PackRefused):
            training.build(d, None, TODAY)

    # The page record box (mutation test, audit 2): each lesson saves under its own names, on its own key
    def test_each_lesson_saves_under_its_own_names(self):
        html, shown, _, _ = self.build(self.chatgpt('Business', 'No'))
        fields = re.findall(r'data-f="([^"]+)"', html)
        for key in shown:
            page = self.lesson_html(html, next(x for x in [lessons.STARTER] + lessons.LESSONS if x['key'] == key)['title'])
            self.assertEqual(set(re.findall(r'data-f="([^"]+)"', page)), {f'{key}-step', f'{key}-box', f'{key}-done', f'{key}-stuck'})
            self.assertEqual(set(re.findall(r'name="([^"]+)"', page)), {f'{key}-step'})
            self.assertIn('> Stuck</label>', page)
        self.assertEqual(len(fields), len(set(fields)) + 3 * len(shown))  # four radios share one name per lesson
        self.assertIn("key='ce-training-CE-DEMO-01-chatgpt'", html)

    def test_the_page_saves_without_losing_another_tabs_notes_and_says_when_it_cannot(self):
        html, _, _, _ = self.build(self.chatgpt('Business'))
        script = re.search(r'<script>(.*?)</script>', html, flags=re.S).group(1)
        listener = script[script.index("addEventListener('input'"):]
        self.assertIn('load()', listener)                                                 # reads what another tab saved before writing
        self.assertIn('localStorage.setItem(key', listener)
        self.assertIn('id="nosave" hidden', html)
        self.assertIn('This web browser is not saving what you write.', strip_html(html))

    def test_lessons_are_numbered_from_one_in_order(self):
        html, shown, _, _ = self.build(self.chatgpt('Business', 'No'))
        self.assertEqual(re.findall(r'<p class="lessonno">Lesson (\d+)</p>', html), [str(n) for n in range(1, len(shown) + 1)])

    def test_step_one_says_copy_before_paste_and_step_four_checks_the_leave_out_list(self):
        html, shown, _, _ = self.build(self.chatgpt('Business', 'No'))
        for key in shown:
            l = next(x for x in [lessons.STARTER] + lessons.LESSONS if x['key'] == key)
            text = strip_html(self.lesson_html(html, l['title']))
            s1 = text[text.index('Step 1: copy and paste'):text.index('Step 2: choose and edit')]
            self.assertLess(s1.index('Copy'), s1.index('send it'), key)
            s4 = text[text.index('Step 4: write your own'):text.index('If you get stuck')]
            self.assertRegex(s4, r'Read it against the (leave-out list|"What stays out" list)\.', key)

    def test_a_card_lesson_points_to_the_features_own_help_page_in_steps_one_and_two(self):
        card = pack.load_card(CHATGPT)
        html, _, _, _ = self.build(self.chatgpt('Business'))
        for l in lessons.LESSONS:
            if l.get('card'):
                src = card['sources'][card['features'][l['card']['feature']]['sources'][0]]
                self.assertEqual(self.lesson_html(html, l['title']).count(f'href="{src["url"]}"'), 2, l['key'])

    def test_steps_three_and_four_work_in_a_new_chat(self):                               # audit 2: "the request I just sent" in a fresh chat
        for l in [lessons.STARTER] + lessons.LESSONS:
            if l.get('open_line', lessons.NEW_CHAT) == lessons.NEW_CHAT:
                self.assertNotIn('just sent', l['skeleton'], l['key'])

    def test_an_empty_memory_list_passes(self):                                            # audit 2
        html, _, _, _ = self.build(self.chatgpt('Business'))
        page = strip_html(self.lesson_html(html, 'Memory habits'))
        self.assertEqual(page.count('It may also say it remembers nothing yet. That passes too.'), 4)  # step 1, and steps 2 to 4 share one check

    def test_each_check_and_fix_fits_what_the_step_sends(self):                           # audit 2 part 2
        by = {l['key']: l for l in [lessons.STARTER] + lessons.LESSONS}
        st = by['starter']
        self.assertEqual(st['s1']['check'], st['s2']['check'])      # step 1 line A says nothing about checking, so look for a thing to check
        self.assertEqual(st['s2_do'][1], 'Copy line A from step 1.')  # only line A says "a small business"
        privacy_lines = ' '.join(r[2] for r in by['privacy']['ready'])
        self.assertRegex(privacy_lines, r'\d')                       # every ready line holds a number, so the shorter check cannot fail on numbers
        self.assertNotIn('name or number', lessons.SHORT['privacy'])
        self.assertNotIn('line B', by['repeat']['s2']['fix'])        # steps 3 and 4 share this fix and send no line B
        self.assertIn('line C', by['asking']['s1']['check'])         # line C answers with questions first
        self.assertNotIn('open tomorrow', by['voice']['ready'][0][2])  # the AI would make up opening hours
        self.assertNotIn('that number', by['ongoing']['s1']['fix'])  # "3 to 5" is not one number

    def test_a_help_page_title_ending_in_a_question_mark_gets_no_full_stop(self):        # audit 2 part 2
        rec = record('Kiwi Builders', 'Claude (Anthropic)', 'Team')
        html, _, _, _ = self.build(rec, card=CLAUDE)
        self.assertNotIn('?</a>.', html)

    def test_an_overdue_card_warns_and_prints_the_warning(self):
        card = json.loads(CHATGPT.read_text(encoding='utf-8'))
        card['recheck_by'] = '2026-01-01'
        path = self.root / 'late.json'
        path.write_text(json.dumps(card), encoding='utf-8')
        html, _, _, warnings = self.build(self.chatgpt('Business'), card=path)
        self.assertEqual(len(warnings), 1)
        self.assertIn('was due for a recheck', html)

    def test_output_file_is_named_for_the_client_card_and_version(self):
        self.n += 1
        d = self.root / 'CE-DEMO-81'
        d.mkdir()
        (d / 'record.json').write_text(json.dumps(model.validate(self.chatgpt('Business'))), encoding='utf-8')
        (d / training.INPUTS).write_text(json.dumps({'setup_checked': ALL_SETUP, 'ai_policy': POLICY}), encoding='utf-8')
        path = training.build(d, None, TODAY)[0][0]
        version = json.loads(CHATGPT.read_text(encoding='utf-8'))['version']
        self.assertEqual(path.name, f'CE-DEMO-81_chatgpt-{version}_owner-training-plan.html')

    def test_a_two_service_client_gets_one_plan_for_each_card(self):
        rec = record('Moa Plumbing', 'ChatGPT (OpenAI)', 'Business')
        rec['answers']['platform.services'] = answer(['ChatGPT (OpenAI)', 'Claude (Anthropic)'])
        rec['answers']['platform.plan_claude'] = answer('Team')
        rec['answers']['platform.account_claude'] = answer('Personal')
        d = self.root / 'CE-DEMO-82'
        d.mkdir()
        (d / 'record.json').write_text(json.dumps(model.validate(rec)), encoding='utf-8')
        (d / training.INPUTS).write_text(json.dumps({'setup_checked': ALL_SETUP, 'ai_policy': POLICY}), encoding='utf-8')
        results = training.build(d, None, TODAY)
        version = json.loads(CHATGPT.read_text(encoding='utf-8'))['version']
        claude_version = json.loads(CLAUDE.read_text(encoding='utf-8'))['version']
        self.assertEqual(sorted(r[0].name for r in results), [f'CE-DEMO-82_chatgpt-{version}_owner-training-plan.html', f'CE-DEMO-82_claude-{claude_version}_owner-training-plan.html'])


if __name__ == '__main__':
    unittest.main()

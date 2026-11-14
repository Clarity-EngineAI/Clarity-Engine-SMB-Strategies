"""Owner training plan builder, version 1 (CE-TRAININGPLAN-BUILD-20261114). Output 2 of the outputs plan, after the setup plan (D-TRAININGPLAN-PATH-20261114).
Joins one finished client record with the platform card for each AI service it uses and the lesson packs in training_lessons.py.
Owner only: no staff check exists yet, so every lesson starts at ladder step 1 (teaching requirements, "Starting step by level").
No model calls, no network, no account changes. A lesson that needs a feature Not on this plan or Not checked, a setup step not yet Checked,
or a signed AI policy that does not exist is left out with one line saying why. It never prints invented steps or a default policy."""
import datetime
import json
import os
from pathlib import Path

import model
import pack
import training_lessons as lessons

OUT = pack.OUT
INPUTS = 'training_inputs.json'
OPEN = 'ai.help'
START_STEP = 1
# Wording from the AI policy template, section 3 "What stays out" (CE-AIPOLICY-20261106-b1e4, v0.1). The template is not cleared for a paying client.
# Each line is paired with the form's kind of information it matches, so the lines the business keeps print first (teaching check 12).
POLICY_LINES = [('Passwords, login codes and security answers.', 'Passwords, login codes and security answers'),
                ('Bank account, card and payment details.', 'Bank account, card and payment details'),
                ('IRD, driver licence and passport numbers.', 'IRD, driver licence and passport numbers'),
                ("Anyone's health information.", 'Health information'),
                ('Staff pay, performance or personal matters.', 'Staff pay, performance or personal matters'),
                ('Anything a customer asked us to keep private, or a contract says stays confidential.', 'Anything a customer or contract says is confidential')]
CUSTOMER_LINE = 'Customer details: use only what the task needs. A first name, or "the customer", is often enough.'
POLICY_FALLBACK_CONTACT = 'the person named in your AI policy'


def load_inputs(client_dir):
    """What the change record and the signed policy say, as a small file in the client folder. A missing file means nothing is Checked and no policy is signed."""
    path = Path(client_dir) / INPUTS
    if not path.exists():
        return dict(setup_checked=[], project_name='', policy=dict(signed=False, contact='', business_never=[]))
    try:
        data = json.loads(path.read_text(encoding='utf-8'))
    except (json.JSONDecodeError, UnicodeDecodeError):
        raise pack.PackRefused(f'{INPUTS} is not valid JSON. Nothing was built.') from None
    if not isinstance(data, dict):
        raise pack.PackRefused(f'{INPUTS} must hold one set of answers, not a list. Nothing was built.')
    checked = data.get('setup_checked', [])
    if not isinstance(checked, list) or not all(isinstance(c, str) and c in lessons.SETUP for c in checked):
        raise pack.PackRefused(f'{INPUTS}: setup_checked can only hold {", ".join(lessons.SETUP)}. Nothing was built.')
    policy = data.get('ai_policy', {})
    if not isinstance(policy, dict):
        raise pack.PackRefused(f'{INPUTS}: ai_policy must be a set of answers. Nothing was built.')
    never = policy.get('business_never', [])
    if not isinstance(never, list) or not all(isinstance(n, str) and n.strip() for n in never):
        raise pack.PackRefused(f'{INPUTS}: business_never must be a list of lines. Nothing was built.')
    project, contact = data.get('project_name', ''), policy.get('contact', '')
    if not isinstance(project, str) or not isinstance(contact, str):
        raise pack.PackRefused(f'{INPUTS}: project_name and contact must be words. Nothing was built.')
    return dict(setup_checked=checked, project_name=project.strip(),
                policy=dict(signed=policy.get('signed') is True, contact=contact.strip(), business_never=never))


def policy_items(record, policy):
    """The "What stays out" lines in print order, each marked True when it is the business's own kind (form tick or policy line)."""
    ticked = pack._value(record, 'protection.kinds') or []
    other = pack._value(record, 'protection.kinds_other') if 'Something else' in ticked else ''
    mine = [(n, True) for n in policy['business_never']] + ([(str(other).strip(), True)] if other and str(other).strip() else [])
    keeps = [(line, True) for line, kind in POLICY_LINES if kind in ticked]
    rest = [(line, False) for line, kind in POLICY_LINES if kind not in ticked]
    return mine + keeps + rest


def feature_state(card, plan, feature):
    return card['plans'][plan]['features'][feature]['state']


def decide(lesson, card, plan, inputs):
    """('show', None) or ('out', the one line saying why). Order: policy, setup steps (check 21), then the card (checks 6 and 7)."""
    needs = lesson['needs']
    if 'ai_policy' in needs and not inputs['policy']['signed']:
        return 'out', f'{lesson["title"]}: after your AI policy is signed.'
    for step in [n for n in needs if n in lessons.SETUP]:
        if step not in inputs['setup_checked']:
            return 'out', f'{lesson["title"]}: after {lessons.SETUP[step]}.'
    use = lesson.get('card')
    if use:
        name = card['features'][use['feature']]['name']
        state = feature_state(card, plan, use['feature'])
        if state == 'Not on this plan':
            return 'out', f'{lesson["title"]}: left out, because the {plan} plan does not include {name}.'
        steps = card['features'][use['feature']]['steps']
        wanted = [use['index']] if use['use'] == 'line' else use.get('indexes', [])
        if state == 'Not checked':
            return 'out', f'{lesson["title"]}: after we check your plan.'
        if any(i >= len(steps) for i in wanted):
            return 'out', f'{lesson["title"]}: after we add the steps for your AI.'
    return 'show', None


def starter_needed(record):
    return pack._value(record, 'ai.personal') == 'No'


def _e(value):
    return pack._e(value)


def _held(text, ctx):
    """R-04: a line that points at the shared place is held until that setup step is Checked."""
    return lessons.KEEP in text and not ctx['shared']


def _fill(text, ctx):
    return text.replace('{ai}', ctx['ai'])


def _card_line(text, feature, index):
    return f'<span class="cardline" data-card="{_e(feature)}.steps.{index}">{_e(text)}</span>'


def _open(lesson, ctx):
    """The first Do this line. A project lesson names the project when the change record gives its name; otherwise it says who to ask."""
    line = lesson.get('open_line', lessons.NEW_CHAT)
    named = f', called "{ctx["project_name"]}"' if ctx.get('project_name') else ' (not sure which one? Ask at the next check-in)'
    return line.replace('{named}', named)


def _help_note(card, feature):
    """One line pointing to the provider help page the card already lists for this feature, so a beginner who cannot find a button has somewhere to look."""
    ids = card['features'][feature].get('sources', [])
    if not ids:
        return '<p>Not sure where to find it? Ask at the next check-in and we will show you.</p>'
    src = card['sources'][ids[0]]
    stop = '' if src['title'].endswith('?') else '.'
    return f'<p>Help page: <a href="{_e(src["url"])}">{_e(src["title"])}</a>{stop} Cannot find it? Ask at the next check-in.</p>'


def _lines(lesson, key, default, ctx):
    """The Do this lines for one ladder step. {open}, {card0} and {card1} are filled in; card lines carry a marker so tests can find them."""
    rows = []
    for item in lesson.get(key, default):
        if item == '{open}':
            rows.append(_e(_open(lesson, ctx)))
        elif item in ('{card0}', '{card1}'):
            idx = int(item[5])
            use = lesson['card']
            rows.append(_card_line(ctx['card'].get('steps', [])[use['indexes'][idx]], use['feature'], use['indexes'][idx]))
        elif lessons.KEEP in item and not ctx['shared']:
            continue
        else:
            rows.append(_e(_fill(item, ctx)))
    return rows


def _do(rows):
    return '<p class="label do">Do this</p><ol class="steps">' + ''.join(f'<li><label><input type="checkbox"> <span>{r}</span></label></li>' for r in rows) + '</ol>'


def _check(check, expect, fix, ctx, card_html=''):
    return (f'<p class="label">Check this</p><p>{card_html}{" " if card_html else ""}{_e(_fill(check, ctx))}</p>'
            f'<p class="label know">Expected result</p><p>{_e(_fill(expect, ctx))}<br>If you do not see this: {_e(_fill(fix, ctx))}</p>')


def _terms(lesson, ctx):
    rows = []
    for term, meaning in lesson['terms']:
        if meaning is None:
            meaning = ctx['card']['plain']
        meaning = _fill(meaning, ctx)
        rows.append(f'<strong>{_e(term)}</strong> is {_e(meaning[0].lower() + meaning[1:])}')
    return '<p>' + '<br>'.join(rows) + '</p>'


def _practice_file(lesson, card):
    """The three made-up lines to copy into a new note, and the card's steps for saving it on a Mac and on Windows."""
    html = ['<p class="label">Your made-up file: copy these three lines</p><ul>' + ''.join(f'<li>{_e(x)}</li>' for x in lesson['made_up']) + '</ul>']
    sets = card.get('practice_file', {})
    if not sets:
        return html[0] + '<p>Not sure how to save them as a file? Ask at the next check-in and we will show you.</p>'
    for key, heading in (('Mac', 'On a Mac'), ('Windows', 'On a Windows computer')):
        item = sets.get(key)
        if not item:
            continue
        rows = [_card_line(s, f'practice_file.{key}', i) for i, s in enumerate(item['steps'])]
        paste = 'Paste the three lines into the note.'
        rows.insert(1 if key == 'Windows' else 2, paste)
        src = card['sources'][item['sources'][0]]
        html.append(f'<p class="label">{heading}</p>' + _do(rows) + f'<p class="source">Source: <a href="{_e(src["url"])}">{_e(src["title"])}</a></p>')
        if item.get('not_checked'):
            html.append(f'<p class="state check">{_e(item["not_checked"])}</p>')
    return ''.join(html)


def render_lesson(lesson, number, previous, card, plan, ctx_extra, record, inputs):
    """One filled lesson: every one of the 21 teaching checks is marked on this, not on an empty pack."""
    use = lesson.get('card')
    feature = card['features'][use['feature']] if use else {}
    ctx = dict(ai=card['provider'].split()[0], card=feature, project_name=inputs.get('project_name', ''), shared=lessons.HOLD_UNTIL in inputs['setup_checked'])
    key = lesson['key']
    contact = inputs['policy']['contact'] or POLICY_FALLBACK_CONTACT
    html = [f'<p class="lessonno">Lesson {number}</p><p>{_e(_fill(lesson["goal"], ctx))}</p>']
    html.append('<p class="label ask">Look back</p><p>' + ('First lesson. Nothing to look back on yet.' if previous is None else
                'Nothing to look back on yet.' if _held(previous['answer'], ctx) else
                f'{_e(previous["come_back"])}<br><span class="source">Answer: {_e(previous["answer"])}</span>') + '</p>')
    html.append('<p class="label know">Words in this lesson</p>' + _terms(lesson, ctx))
    html.append(f'<p><strong>Where you start:</strong> step {START_STEP}.</p>')
    html.append('<p class="label">Finished example (skip this if you have done it before)</p>'
                + '<p>' + '<br>'.join(_e(_fill(line, ctx)) for line in lesson['example'] if not _held(line, ctx)) + '</p>')
    if lesson.get('leave_out_policy'):
        items = policy_items(record, inputs['policy'])
        html.append('<p class="label know">What stays out (your AI policy, section 3)</p><ul>'
                    + ''.join(f'<li>{_e(text if not mine or text.endswith((".", "!", "?")) else text + ".")}{" (your business)" if mine else ""}</li>' for text, mine in items) + f'</ul><p>{_e(CUSTOMER_LINE)}</p>')
    leave_out = ('everything on the "What stays out" list above' if lesson.get('leave_out_policy')
                 else 'customer, staff, money and health details')
    # Step 1
    html.append('<h3>Step 1: copy and paste</h3>')
    html.append('<p class="label">Ready lines</p><ul>'
                + ''.join(f'<li><strong>{_e(a)}. {_e(name)}:</strong> “{_e(text)}”</li>' for a, name, text in lesson['ready']) + '</ul>'
                f'<p>Every line above {_e(lesson["must"])}. {lessons.SAFE}</p>')
    if lesson.get('s1_note'):
        html.append(f'<p>{_e(lesson["s1_note"])}</p>')
    if lesson.get('made_up'):
        html.append(_practice_file(lesson, card))
    if use:
        html.append(_help_note(card, use['feature']))
    s1 = lesson.get('s1_do', ['{open}', 'Copy one line from the list above.', 'Paste it into the chat and send it.'])
    html.append(_do(_lines(lesson, 's1_do', s1, ctx)))
    html.append(_check(lesson['s1']['check'], lesson['s1']['expect'], lesson['s1']['fix'], ctx))
    # Step 2
    html.append('<h3>Step 2: choose and edit (only after step 1 worked)</h3>')
    html.append(f'<p>Before you start: step 1 should have left {_e(_fill(lesson["left_in_place"], ctx))} If it did not, go back to step 1.</p>')
    html.append(f'<p>{_e(lesson.get("real_note", "Use a real job from this week."))} Leave out customer, staff, money and health details.</p>')
    if use:
        html.append(_help_note(card, use['feature']))
    s2 = ['{open}', 'Copy one line from step 1.', lesson.get('job_hint', lessons.JOB_HINT), 'Send it.']
    html.append(_do(_lines(lesson, 's2_do', s2, ctx)))
    card_html = _card_line(feature['steps'][use['index']], use['feature'], use['index']) if use and use['use'] == 'line' else ''
    html.append(_check(lesson['s2']['check'], lesson['s2']['expect'], lesson['s2']['fix'], ctx, card_html))
    # Steps 3 and 4 repeat only the last card line (adding the file), so each step stays at five Do this lines or fewer. Steps 1 and 2 carry the owner-agreed rule line.
    card_rows = [_card_line(feature['steps'][i], use['feature'], i) for i in use['indexes'][-1:]] if use and use['use'] == 'lines' else []
    html.append('<h3>Step 3: fill in the blanks (only after step 2 worked)</h3>')
    s3 = [_e(_open(lesson, ctx))] + card_rows + [
        f'Copy this: “{_e(lesson["skeleton"])}”', 'Fill in the blanks.', 'Send it.']
    html.append(_do(s3))
    html.append(_check(lesson['s2']['check'], lesson['s2']['expect'], lesson['s2']['fix'], ctx, card_html))
    html.append('<h3>Step 4: write your own (only after step 3 worked)</h3>')
    html.append(f'<p><strong>Must include:</strong> {_e(lesson["must_include"])}. <strong>Leave out:</strong> {_e(leave_out)}.'
                + (f' Not sure about something? Leave it out and ask {_e(contact)}' + ('' if contact == POLICY_FALLBACK_CONTACT else ', the person named in your AI policy') + '.' if lesson.get('leave_out_policy') else '') + '</p>')
    s4 = [_e(_open(lesson, ctx))] + card_rows + [
        'Write your own request for a real job, using the must-include list.',
        'Read it against the leave-out list.' if not lesson.get('leave_out_policy') else 'Read it against the "What stays out" list.', 'Send it.']
    html.append(_do(s4))
    html.append(_check(lesson['s2']['check'], lesson['s2']['expect'], lesson['s2']['fix'], ctx, card_html))
    # Stuck path, once
    html.append('<p class="label gap">If you get stuck</p><ol>'
                '<li>Re-do the step you are on, with the ready lines' + (' and the "What stays out" list' if lesson.get('leave_out_policy') else '') + ' showing.</li>'
                f'<li>Shorter check: {_e(lessons.SHORT[key])}</li>'
                '<li>Still not right? Write what happened below, tick Stuck, and bring it to the next check-in.</li></ol>'
                '<p>Ticking Stuck, or Check this not working twice, both count as stuck.</p>'
                f'<p>Optional practice: {_e(_fill(lesson["practice"], ctx))} Practice only, not the check.</p>')
    if lesson.get('extra_note') and not _held(lesson['extra_note'], ctx):
        html.append(f'<p>{_e(lesson["extra_note"])}</p>')
    if not _held(lesson['answer'], ctx):
        html.append(f'<p class="label ask">Come back to this</p><p>{_e(lesson["come_back"])}</p>')
    html.append('<p><strong>Done once:</strong> the step you were on worked today, and Check this showed the expected result.<br>'
                f'<strong>Can do it alone:</strong> at the next check-in, you {"answer the question above and " if not _held(lesson["answer"], ctx) else ""}do the task again without this lesson in front of you. We record that with you there.</p>')
    record_box = ('<p class="label write">What happened</p>'
                  '<p>Step you finished today: ' + ''.join(f'<label class="pick"><input type="radio" name="{key}-step" data-f="{key}-step" value="{n}"> {n}</label>' for n in range(1, 5)) + '</p>'
                  f'<p><textarea rows="3" data-f="{key}-box" aria-label="What happened in lesson {number}"></textarea></p>'
                  f'<p><label class="pick"><input type="checkbox" data-f="{key}-done" value="yes"> Done once</label> '
                  f'<label class="pick"><input type="checkbox" data-f="{key}-stuck" value="yes"> Stuck</label></p>')
    html.append(record_box)
    return ''.join(html)


# Each change re-reads what is saved before writing, so a second tab of the same page does not wipe the first tab's notes (audit 2).
# When the browser will not save (storage blocked), the hidden "nosave" line shows.
SCRIPT = """<script>
(function(){var key='ce-training-CODE';
function load(){try{return JSON.parse(localStorage.getItem(key)||'{}')||{}}catch(e){return {}}}
function nosave(){var n=document.getElementById('nosave');if(n)n.hidden=false}
var data=load();
try{localStorage.setItem(key+'-test','1');localStorage.removeItem(key+'-test')}catch(e){nosave()}
document.querySelectorAll('[data-f]').forEach(function(el){var id=el.dataset.f;
if(el.type==='radio'){el.checked=data[id]===el.value}else if(el.type==='checkbox'){el.checked=data[id]==='yes'}else if(data[id]){el.value=data[id]}
el.addEventListener('input',function(){var v;if(el.type==='radio'){if(!el.checked)return;v=el.value}else if(el.type==='checkbox'){v=el.checked?'yes':''}else{v=el.value.trim()}
var now=load();now[id]=v;try{localStorage.setItem(key,JSON.stringify(now))}catch(e){nosave()}})});
})();
</script>"""

EXTRA_STYLE = """.cardline{border-left:4px solid #ffd64e;padding-left:.4rem}.lessonno{font-weight:600;margin:0;color:var(--slate)}
.label+ol:not(.steps){padding-left:2.25rem}.label+ol:not(.steps) li{padding-left:.25rem}.steps li label span{display:block}.page h3{margin-top:1.5rem}@media print{textarea{border:1px solid var(--ink)}}"""


def _head(name):
    logo = pack._svg(pack.KIT / 'MASTER_FILES/svg/ce-lockup-black.svg', 'role="img" aria-label="Clarity Engine"')
    icon = pack._svg(pack.KIT / 'ICONS/svg/ce-icon-setup.svg', 'aria-hidden="true" focusable="false"')
    return (f'<header class="doc-head"><span class="logo">{logo}</span><p class="doc-type training">{icon}<span>AI Training Plan</span></p></header>'
            f'<h1 class="client" style="--n:{len(name)}">{_e(name)}</h1>')


def plan_for(record, card, svc, inputs, today):
    """What is shown and what is left out, in lesson order, with the starter first when the owner has not used AI. Returns (shown, out)."""
    order = ([lessons.STARTER] if starter_needed(record) else []) + lessons.LESSONS
    shown, out = [], []
    for lesson in order:
        verdict, why = decide(lesson, card, svc['plan'], inputs)
        (shown.append(lesson) if verdict == 'show' else out.append(why))
    return shown, out


def render(code, record, card, svc, inputs, today, out_dir, no_card=()):
    name = pack._value(record, 'business.name') or 'Business name not recorded'
    shown, out = plan_for(record, card, svc, inputs, today)
    warnings = []
    if today > datetime.date.fromisoformat(card['recheck_by']):
        warnings.append(f'This card was due for a recheck on {pack._date(card["recheck_by"])}. Check the provider\'s help pages before using these lessons.')
    warn = ''.join(f'<p class="warn">{_e(w)}</p>' for w in warnings)
    ai = card['provider'].split()[0]
    wish = pack._value(record, OPEN)
    opening = ('<p>This plan teaches you to use ' + _e(ai) + ' on your own plan, one small lesson at a time. ' + ('Clarity Engine setup has already done the settings.' if set(lessons.SETUP) <= set(inputs['setup_checked']) else 'Some settings are still being set up. Lessons that need them are listed at the end.') + ' Each lesson teaches a habit.</p>'
               + (f'<p class="label ask">You said you would like help with</p><p>{_e(wish)}</p><p>We will match this to a lesson at your next check-in.</p>' if wish else '')
               + ('<p class="label know">Where you start</p><p>You said you have not used AI before, so the first lesson is a short starter.</p>' if starter_needed(record) else '')
               + '<p class="label do">Your lessons, in order</p><ol>' + ''.join(f'<li>{_e(l["title"])}</li>' for l in shown) + '</ol>'
               + ('<p class="label do">How to use this plan</p><ol>'
                  '<li>Do one lesson at a time. Finish it before you start the next.</li>'
                  '<li>Start each lesson with its example and its ready lines.</li>'
                  '<li>Work through Step 1, 2, 3 and 4 in order.</li>'
                  '<li>Move to the next step only when Check this shows the expected result.</li>'
                  '<li>At the end of the lesson, write what happened in the box.</li>'
                  '<li>If you cannot finish a step, tick Stuck and bring it to the next check-in.</li></ol>'
                  '<p class="label know">Where your notes are saved</p><p>Your notes save in this web browser, on this device only. In a private window, notes are lost when you close it. There is no deadline.</p>'
                  '<p class="warn" id="nosave" hidden>This web browser is not saving what you write. Write it on paper instead, and bring it to the next check-in.</p>' if shown else
                  '<p>No lesson is ready for you yet. See the last page for what each one waits on.</p>'))
    if no_card:
        opening += '<p class="label know">Not in this plan</p><p>' + _e(', '.join(no_card)) + ': no training plan yet. Clarity Engine has no checked card for ' + ('it' if len(no_card) == 1 else 'them') + '.</p>'
    pages = [pack._page(code, [card], 'Start here', opening)]
    previous = None
    for number, lesson in enumerate(shown, 1):
        pages.append(pack._page(code, [card], f'{lesson["title"]}', render_lesson(lesson, number, previous, card, svc['plan'], None, record, inputs)))
        previous = lesson
    waiting = ('<p>These lessons are not in your plan yet. Each says what it waits on.</p><ul>' + ''.join(f'<li>{_e(o)}</li>' for o in out) + '</ul>') if out else \
              '<p>Every lesson is in your plan.</p>'
    pages.append(pack._page(code, [card], 'Not in your plan yet', waiting))
    style = pack.page_style(code, out_dir, EXTRA_STYLE)
    body = _head(name) + warn + ''.join(pages)
    doc = (f'<!doctype html><html lang="en-NZ"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
           f'<title>{_e(code)} AI training plan</title><style>{style}</style></head><body><main>{body}</main>{SCRIPT.replace("CODE", code + "-" + card["card"])}</body></html>')
    return doc, warnings, shown, out


def build(client_dir, card_path=None, today=None, other_clients=()):
    """Build one training plan for each AI service with a card, into client_dir/outputs/. Same gates as the setup plan: finished form, permission, one card per service."""
    client_dir = Path(client_dir)
    code = client_dir.name
    if not pack.CODE.match(code):
        raise pack.PackRefused(f'"{code}" is not a client code like CE-DEMO-01. Nothing was built.')
    if not pack.DEMO_CODE.match(code) and not pack.POLICY_TEMPLATE_CLEARED:
        raise pack.PackRefused('The AI policy template is not cleared for a real client yet, so no training plan was made. Only demo codes like CE-DEMO-01 can be built. Nothing was built.')
    record = model.validate(json.loads((client_dir / 'record.json').read_text(encoding='utf-8')))
    try:
        record = model.permitted(record)
    except PermissionError as e:
        raise pack.PackRefused(f'{e} Nothing was built.') from None
    still = pack.completeness_refusal(record)
    if still:
        raise pack.PackRefused(still.replace('no setup plan was made', 'no training plan was made'))
    inputs = load_inputs(client_dir)
    if not inputs['policy']['signed']:
        raise pack.PackRefused('The AI policy is not signed yet, so no training plan was made. Make it safe first, then train. Nothing was built.')
    prof = pack.profile(record)
    paths = pack.cards_for([s['provider'] for s in prof['services']]) if card_path is None else \
        [Path(p) for p in (card_path if isinstance(card_path, (list, tuple)) else [card_path])]
    if not paths:
        first = prof['services'][0]['provider'] if prof['services'] else None
        raise pack.PackRefused(f'There is no platform card for {first or "an unanswered AI service"} yet. Nothing was built.')
    cards = sorted((pack.load_card(p) for p in paths), key=lambda c: model.PROVIDERS.index(c['provider']) if c['provider'] in model.PROVIDERS else len(model.PROVIDERS))
    pairs = pack.check_match(prof, cards)
    no_card = [s['provider'] for s in prof['services'] if s['provider'] not in [c['provider'] for c in cards]]
    out_dir = client_dir / OUT
    results = []
    docs = []
    for card, svc in pairs:
        doc, warnings, shown, out = render(code, record, card, svc, inputs, today or datetime.date.today(), out_dir, no_card)
        seen = pack.visible_text(doc).casefold()
        for other in other_clients:
            if other and other.casefold() in seen:
                raise pack.PackRefused('Another client\'s name was found in this training plan. Nothing was saved.')
        docs.append((card, doc, warnings, shown, out))
    out_dir.mkdir(exist_ok=True)
    for card, doc, warnings, shown, out in docs:
        path = out_dir / f'{code}_{card["card"]}-{card["version"]}_owner-training-plan.html'
        path.write_text(doc, encoding='utf-8')
        results.append((path, warnings, [l['key'] for l in shown], out))
    return results

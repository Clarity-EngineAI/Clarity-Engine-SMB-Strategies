"""Owner training plan builder, version 1 (CE-TRAININGPLAN-BUILD-20261114), in the layout Brad signed off on 15 November 2026 (CE-TRAININGREDESIGN-20261115). Output 2 of the outputs plan, after the setup plan (D-TRAININGPLAN-PATH-20261114).
Joins one finished client record with the platform card for each AI service it uses and the lesson packs in training_lessons.py.
Owner only: no staff check exists yet, so every lesson starts at ladder step 1 (teaching requirements, "Starting step by level").
No model calls, no network, no account changes. A lesson that needs a feature Not on this plan or Not checked, a setup step not yet Checked,
or a signed AI policy that does not exist is left out with one line saying why. It never prints invented steps or a default policy."""
import datetime
import json
import os
import re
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
    """The first action. A project lesson names the project when the change record gives its name ("not sure which" sits in the before section)."""
    line = lesson.get('open_line', lessons.NEW_CHAT)
    named = f', called "{ctx["project_name"]}"' if ctx.get('project_name') else ''
    return line.replace('{named}', named)


def _help_note(card, feature):
    """One line pointing to the provider help page the card already lists for this feature, so a beginner who cannot find a button has somewhere to look."""
    ids = card['features'][feature].get('sources', [])
    if not ids:
        return '<p>Not sure where to find it? Ask at the next check-in and we will show you.</p>'
    src = card['sources'][ids[0]]
    stop = '' if src['title'].endswith('?') else '.'
    return f'<p>Help page: <a href="{_e(src["url"])}">{_e(src["title"])}</a>{stop} Cannot find it? Ask at the next check-in.</p>'


def _lines(lesson, rows_in, ctx):
    """The actions for one step. {open}, {card0} and {card1} are filled in; card lines carry a marker so tests can find them."""
    rows = []
    for item in rows_in:
        if item == '{open}':
            rows.append(_e(_open(lesson, ctx)))
        elif item in ('{card0}', '{card1}'):
            use = lesson['card']
            i = use['indexes'][int(item[5])]
            rows.append(_card_line(ctx['card'].get('steps', [])[i], use['feature'], i))
        elif _held(item, ctx):
            continue
        else:
            rows.append(_e(_fill(item, ctx)))
    return rows


def _actions(rows, fid, extra=''):
    """Numbered actions, one each, with a tick box. Every tick has its own saved field id, so ticks are kept like notes."""
    return (f'<ol class="steps{extra}">' + ''.join(f'<li><label><input type="checkbox" data-f="{fid}-{i}" value="yes"> <span>{r}</span></label></li>'
                                                for i, r in enumerate(rows, 1)) + '</ol>')


def _result(check, fix):
    return (f'<div class="result"><p><strong>Check:</strong> {check}</p>'
            f'<p><strong>Not right?</strong> {fix}</p></div>')


def _copybox(name, text):
    # The hidden prompt name makes each button's spoken name different ("Copy running-late-text"); the visible word stays "Copy".
    # The status line sits outside the button so screen readers announce it (modern-web-guidance copy-button).
    return (f'<div class="copy"><p class="cmd"><code>{_e(name)}</code></p>'
            f'<p class="prompt">{_e(text)}</p><button type="button" class="copybtn">Copy<span class="vh"> {_e(name)}</span></button>'
            '<span class="tip" role="status"></span></div>')


def _step(number, title, body, open_=False):
    return (f'<details class="step"{" open" if open_ else ""}><summary><span class="no">Step {number} of 4</span> {_e(title)}</summary>'
            f'<div class="inner">{body}</div></details>')


def _practice_file(lesson, card):
    """The three made-up lines to copy into a new note, and the card's steps for saving it on a Mac and on Windows.
    Their tick lists carry class "alt": a person uses one computer, so they do not count towards Done on the step bar."""
    html = ['<p class="label">Your made-up file: copy these three lines</p><ul>' + ''.join(f'<li>{_e(x)}</li>' for x in lesson['made_up']) + '</ul>']
    sets = card.get('practice_file', {})
    if not sets:
        return html[0] + '<p>Not sure how to save them as a file? Ask at the next check-in and we will show you.</p>'
    for key, heading in (('Mac', 'On a Mac'), ('Windows', 'On a Windows computer')):
        item = sets.get(key)
        if not item:
            continue
        rows = [_card_line(s, f'practice_file.{key}', i) for i, s in enumerate(item['steps'])]
        rows.insert(1 if key == 'Windows' else 2, 'Paste the three lines into the note.')
        src = card['sources'][item['sources'][0]]
        html.append(f'<p class="label">{heading}</p>' + _actions(rows, f'{lesson["key"]}-s1-{key.lower()}', ' alt')
                    + f'<p class="source">Source: <a href="{_e(src["url"])}">{_e(src["title"])}</a></p>')
        if item.get('not_checked'):
            html.append(f'<p class="state check">{_e(item["not_checked"])}</p>')
    return ''.join(html)


def _stays_out(record, inputs, contact):
    named = '' if contact == POLICY_FALLBACK_CONTACT else ', the person named in your AI policy'
    items = policy_items(record, inputs['policy'])
    return ('<h3 class="sec" id="stays-out">What stays out of the AI</h3><p class="sub">From your AI policy, section 3.</p><ul class="out">'
            + ''.join(f'<li>{_e(t if not mine or t.endswith((".", "!", "?")) else t + ".")}{" <em>(your business)</em>" if mine else ""}</li>' for t, mine in items)
            + f'</ul><p>{_e(CUSTOMER_LINE)}</p><p><strong>Not sure?</strong> Leave it out and ask {_e(contact)}{named}.</p>')


SAVE_LINE = ('<div class="savebox"><p><strong>Keep a copy.</strong> Save my notes makes a copy of this plan with your ticks and notes in it. '
             'Open it on any computer, or bring it to your check-in.</p>'
             '<button type="button" class="copybtn savebtn">Save my notes</button><span class="tip" role="status"></span></div>')
NEXT_STEP = 'Open the next step only when the one before worked.'
POLICY_NEED = 'Your AI policy, open or printed, for its What stays out list.'
PROMPT_WORD = 'A prompt is the message you send to the AI. Each one below has a name, so you can find it again.'


def render_lesson(lesson, number, previous, card, record, inputs):
    """One filled lesson in the signed-off layout (DESIGN_BRIEF.md): goal, a closed "Read this before you begin", a short finished example,
    four steps shown one at a time (step 1 open), a closed stuck path, and the finish block with Save my notes."""
    use = lesson.get('card')
    feature = card['features'][use['feature']] if use else {}
    ctx = dict(ai=card['provider'].split()[0], card=feature, project_name=inputs.get('project_name', ''),
               shared=lessons.HOLD_UNTIL in inputs['setup_checked'], voice='voice' in inputs['setup_checked'])
    key = lesson['key']
    contact = inputs['policy']['contact'] or POLICY_FALLBACK_CONTACT
    html = [f'<p class="lessonno" id="lesson-{lesson['key']}">Lesson {number}</p><p class="goal">{_e(_fill(lesson["goal"], ctx))}</p>']
    # Read this before you begin (closed): what you need, the recap (check 2), the skip, the help page, time.
    need = ['Your work account, signed in.'] + ([] if key == 'starter' else [POLICY_NEED]) + [_fill(n, ctx) for n in lesson['you_need']]
    if previous is None:
        recap = '<p>This is your first lesson.</p>'
    elif _held(previous['answer'], ctx):
        recap = '<p>Nothing to look back on yet.</p>'
    else:
        recap = f'<p><strong>Quick recap:</strong> {_e(previous["come_back"])}<br>Answer: {_e(previous["answer"])}</p>'
    before = ('<p><strong>You need:</strong></p><ul>' + ''.join(f'<li>{_e(n)}</li>' for n in need) + '</ul>'
              + ('<p>Not sure which project to use? Ask at your next check-in.</p>' if '{named}' in lesson.get('open_line', '') and not ctx['project_name'] else '')
              + recap
              + f'<p><strong>{_e(lesson.get("skip", "Done this before? Go straight to step 3.")).replace("Done this before?", "Done this before?</strong>", 1)}</p>'
              + (_help_note(card, use['feature']) if use else '')
              + (f'<p>{_e(lesson["before_note"])}</p>' if lesson.get('before_note') else '')
              + '<p><strong>Time:</strong> about 20 minutes, with a break between steps if you like.</p>')
    html.append(f'<details class="before"><summary>Read this before you begin</summary><div class="inner">{before}</div></details>')
    # Finished example, visible, before any doing (check 10).
    tags = lesson.get('tags')
    quote = (lambda t: f'“{t}”') if not tags else (lambda t: t)
    tag_a, tag_b = tags or ('Before', 'After')
    notes = lesson['example_note'] if isinstance(lesson['example_note'], list) else [lesson['example_note']]
    html.append('<h3 class="sec">See a finished example</h3>'
                f'<div class="ex bad"><p class="tag">{_e(tag_a)}</p><p>{quote(_e(_fill(lesson["example_before"], ctx)))}</p></div>'
                f'<div class="ex good"><p class="tag">{_e(tag_b)}</p><p>{quote(_e(_fill(lesson["example_after"], ctx)))}</p></div>'
                + ''.join(f'<p>{_e(_fill(n, ctx))}</p>' for n in notes if not _held(n, ctx)))
    if lesson.get('stays_out'):
        html.append(_stays_out(record, inputs, contact))
    html.append(f'<h3 class="sec">Do it, one step at a time</h3><p class="sub">{NEXT_STEP}<br>{_e(lessons.REAL_JOB)}</p>')
    card_check = _card_line(feature['steps'][use['index']], use['feature'], use['index']) + ' ' if use and use['use'] == 'line' else ''
    explain = _fill(lesson['explain'], ctx).replace('{plain}', (feature.get('plain', '') or ' ')[0].lower() + feature.get('plain', '')[1:])
    steps = []
    for n, step in enumerate(lesson['steps'], 1):
        body = ''
        if n == 1:
            body += f'<p>{_e(explain)}{" " if explain else ""}{_e(PROMPT_WORD)}</p>' + ''.join(_copybox(name, text) for name, text in lesson['ready'])
        if step.get('note'):
            body += f'<p>{_e(step["note"])}</p>'
        if n == 1 and lesson.get('made_up'):
            body += _practice_file(lesson, card)
        if n == lesson.get('blanks_step', 3):
            body += _copybox('fill-in-the-blanks', lesson['blanks'])
        if n == lesson.get('needs_step', 4):
            body += ('<div class="copy"><p class="cmd">Your prompt needs</p><ul>' + ''.join(f'<li>{_e(x)}</li>' for x in lesson['prompt_needs']) + '</ul></div>')
        body += _actions(_lines(lesson, step.get('do', lessons.DEFAULT_DO[n - 1]), ctx), f'{key}-s{n}')
        check = (card_check if step.get('check_card') else '') + _e(_fill(step['check'], ctx))
        if step.get('voice') and ctx['voice']:
            check += '<br>' + _e(lessons.VOICE_CHECK)
        body += _result(check, _e(_fill(step['fix'], ctx)))
        steps.append(_step(n, step.get('title', lessons.STEP_TITLES[n - 1]), body, open_=n == 1))
    html.append(''.join(steps))
    # Stuck path, once (check 19).
    html.append('<details class="stuck"><summary>Stuck? What to do</summary><div class="inner"><ol class="plain">'
                + ('<li>Do the step again, with the What stays out list beside you.</li>' if lesson.get('stays_out') else
                   '<li>Do the step again, with the ready prompts showing.</li>')
                + f'<li>Do a shorter check: {_e(lessons.SHORT[key])}</li>'
                '<li>Still stuck? Tick Stuck below, write what happened, and bring it to your next check-in.</li></ol>'
                '<p>If a check fails twice, that counts as stuck too.</p></div></details>')
    # Finish (check 20): the recall question, step reached, Done and Stuck, notes, Save my notes.
    html.append('<h3 class="sec">Finish the lesson</h3>'
                + ('' if _held(lesson['answer'], ctx) else f'<p class="q"><strong>For your next check-in:</strong> {_e(lesson["come_back"])} Answer it without looking.</p>')
                + '<fieldset class="field"><legend>Step you reached</legend><div class="picks">'
                + ''.join(f'<label class="pick"><input type="radio" name="{key}-step" data-f="{key}-step" value="{n}"> {n}</label>' for n in range(1, 5)) + '</div></fieldset>'
                f'<div class="field picks"><label class="pick"><input type="checkbox" data-f="{key}-done" value="yes"> Done</label>'
                f'<label class="pick"><input type="checkbox" data-f="{key}-stuck" value="yes"> Stuck</label></div>'
                f'<p class="field"><label for="{key}-box">What happened</label><textarea id="{key}-box" rows="3" data-f="{key}-box"></textarea></p>'
                + SAVE_LINE)
    return ''.join(html)


# Saves every [data-f] field in this browser. Each change re-reads what is saved before writing, so a second tab does not wipe the first
# tab's notes (audit 2). A stored value only replaces what the page shows when that field was touched in this browser, so a saved copy
# (Save my notes) keeps its ticks and notes when opened in a browser that has none stored. When storage is blocked, the "nosave" line shows.
STORE = """<script>
(function(){var key='ce-training-CODE';
function load(){try{return JSON.parse(localStorage.getItem(key)||'{}')||{}}catch(e){return {}}}
function nosave(){var n=document.getElementById('nosave'),k=document.getElementById('saveok');if(n)n.hidden=false;if(k)k.hidden=true}
var data=load();
try{localStorage.setItem(key+'-test','1');localStorage.removeItem(key+'-test')}catch(e){nosave()}
document.querySelectorAll('[data-f]').forEach(function(el){var id=el.dataset.f;
if(Object.prototype.hasOwnProperty.call(data,id)){if(el.type==='radio'){el.checked=data[id]===el.value}else if(el.type==='checkbox'){el.checked=data[id]==='yes'}else{el.value=data[id]}}
el.addEventListener('input',function(){var v;if(el.type==='radio'){if(!el.checked)return;v=el.value}else if(el.type==='checkbox'){v=el.checked?'yes':''}else{v=el.value.trim()}
var now=load();now[id]=v;try{localStorage.setItem(key,JSON.stringify(now))}catch(e){nosave()}})});
})();
</script>"""

# Copy buttons, and every closed section opens before printing so paper shows the whole lesson (RESEARCH_NOTE section 6).
# Copy: the status line next to each button says Copied, or why not, for sighted and screen reader users alike.
# Plain click listeners rather than invoker commands, which older Safari on client computers does not have.
# The page is opened from a file, so the old copy command is the fallback; selecting the words is the last resort.
# Save my notes: writes the ticks and notes into a copy of the page and downloads it.
SCRIPT = """<script>
(function(){
var timers=new WeakMap(),last='';
function say(tip,msg,keep){clearTimeout(timers.get(tip));if(msg===last)msg+='\\u00A0';last=msg;tip.textContent='';
requestAnimationFrame(function(){tip.textContent=msg});if(!keep)timers.set(tip,setTimeout(function(){tip.textContent=''},2500))}
function legacy(t){var f=document.createElement('textarea');f.value=t;f.setAttribute('readonly','');f.style.cssText='position:fixed;top:0;opacity:0';
document.body.append(f);f.select();try{return document.execCommand('copy')}catch(e){return false}finally{f.remove()}}
function pick(p){var r=document.createRange();r.selectNodeContents(p);var s=getSelection();s.removeAllRanges();s.addRange(r)}
document.querySelectorAll('.copy .copybtn').forEach(function(b){b.addEventListener('click',function(){
var p=b.parentNode.querySelector('.prompt'),tip=b.nextElementSibling,t=p.innerText.trim();
function fail(){if(legacy(t)){say(tip,'Copied')}else{pick(p);say(tip,'Copy did not work. The words are selected: copy them yourself.',true)}}
if(navigator.clipboard&&window.isSecureContext){navigator.clipboard.writeText(t).then(function(){say(tip,'Copied')},fail)}else{fail()}})});
document.querySelectorAll('.savebtn').forEach(function(b){b.addEventListener('click',function(){
var tip=b.nextElementSibling,copy=document.documentElement.cloneNode(true),mine=document.querySelectorAll('[data-f]'),theirs=copy.querySelectorAll('[data-f]');
for(var i=0;i<mine.length;i++){var a=mine[i],c=theirs[i];
if(a.type==='checkbox'||a.type==='radio'){if(a.checked){c.setAttribute('checked','')}else{c.removeAttribute('checked')}}else{c.textContent=a.value}}
[].forEach.call(copy.querySelectorAll('.tip'),function(x){x.textContent=''});var ns=copy.querySelector('#nosave');if(ns)ns.setAttribute('hidden','');var ok=copy.querySelector('#saveok');if(ok)ok.removeAttribute('hidden');
var day=new Date().toLocaleDateString('en-NZ',{day:'numeric',month:'short',year:'numeric'});
var who=(document.querySelector('h1.client')||{}).textContent||'My';
var name=who.trim()+' AI training plan, my notes '+day+'.html';
try{var url=URL.createObjectURL(new Blob(['<!doctype html>\\n'+copy.outerHTML],{type:'text/html'}));
var a=document.createElement('a');a.href=url;a.download=name;document.body.append(a);a.click();a.remove();setTimeout(function(){URL.revokeObjectURL(url)},4000);
say(tip,'Saved. Look in your Downloads folder for "'+name+'".',true)}catch(e){say(tip,'Saving did not work. Print this page instead, and keep the paper.',true)}})});
var shut=[];
window.addEventListener('beforeprint',function(){shut=[].filter.call(document.querySelectorAll('details:not([open])'),function(d){d.open=true;return true})});
window.addEventListener('afterprint',function(){shut.forEach(function(d){d.open=false})});
})();
</script>"""

EXTRA_STYLE = """.cardline{border-left:4px solid #ffd64e;padding-left:.4rem}.lessonno{font-weight:600;margin:0;color:var(--slate)}
.steps li label span{display:block}@media print{textarea{border:1px solid var(--ink)}}"""

# Colours: only the brand tokens and the approved guide colours (lilac #cec8f4, mint #c5e5cb, yellow #ffd64e, light grey #ebe9ef).
STYLE = """
.goal{font-size:1.15rem;margin:.25rem 0 1.25rem}
.page h3.sec{display:block;font-size:1.35rem;margin:2.25rem 0 .5rem;padding:0;border:0}
.page h3.sec::before{content:none}
.sub{color:var(--slate);margin:0 0 .75rem}
details{border:1px solid var(--rule);margin:1rem 0}
details>summary{cursor:pointer;padding:.85rem 1rem;font-weight:600;list-style:none;display:flex;gap:.5rem;align-items:baseline}
details>summary::-webkit-details-marker{display:none}
details>summary::before{content:'+';font-weight:600;width:1rem;flex-shrink:0}
details[open]>summary::before{content:'\\2013'}
details>summary:focus-visible{outline:3px solid var(--ink);outline-offset:2px}
details.before>summary{background:#ffd64e}
details.step>summary{background:#c5e5cb}
details.stuck>summary{background:#ebe9ef}
details .inner{padding:.5rem 1rem 1rem}
.no{font-weight:400;white-space:nowrap}
.ex{border:1px solid var(--rule);padding:0;margin:.75rem 0}
.ex .tag{padding:.3rem .9rem}.ex p:not(.tag){padding:0 .9rem .5rem}
.ex.bad .tag{background:#ebe9ef}.ex.good .tag{background:#c5e5cb}
.steps li:has(input:checked) span{color:var(--ink)}
.steps li:has(input:checked) span::after{content:none}
.ex .tag{font-weight:600;margin:0}.ex p{margin:.25rem 0}
ul.out{padding-left:1.5rem}ul.out li{margin:.3rem 0}
.copy{background:var(--white);border:1px solid var(--rule);border-left:4px solid #cec8f4;padding:.75rem 1rem;margin:.75rem 0}
.copy .cmd{margin:0 0 .35rem;font-weight:600}
.copy code{font:600 .95rem ui-monospace,Menlo,Consolas,monospace;background:#cec8f4;padding:.1rem .4rem}
.copy .prompt{margin:0 0 .5rem;user-select:all}
.copy ul{margin:.25rem 0 0;padding-left:1.25rem}
.copybtn{font:inherit;font-weight:600;padding:.35rem .9rem;border:2px solid var(--ink);background:var(--white);color:var(--ink);cursor:pointer;min-height:2.5rem}
.result{border-top:1px solid var(--rule);margin-top:1rem;padding-top:.5rem}
.result p{margin:.4rem 0}
ol.plain{padding-left:1.5rem}ol.plain li{margin:.4rem 0}
.wish{border-left:4px solid #cec8f4;padding:.25rem .75rem;margin:1.25rem 0}
.q{font-size:1.05rem}
.field{margin:.75rem 0}.field label[for]{display:block;font-weight:600;margin-bottom:.25rem}
.field textarea{width:100%;box-sizing:border-box;font:inherit}
.pick{display:inline-flex;align-items:center;gap:.35rem;min-height:2.75rem}
.picks{display:flex;flex-wrap:wrap;gap:0 .75rem}.picks .pick{margin-right:0}
fieldset.field{border:0;padding:0}fieldset.field legend{font-weight:600;padding:0}
.vh{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%);white-space:nowrap}
.tip{display:inline-block;margin-left:.75rem;font-weight:600}
.copy .copybtn+.tip:empty,.savebox .tip:empty{margin:0}
details.step:has(ol.steps:not(.alt) input:checked):not(:has(ol.steps:not(.alt) input:not(:checked)))>summary::after{content:'Done';margin-left:auto;padding:0 .5rem;background:var(--white);font-weight:600}
.warn{border:0;border-left:6px solid #ffd64e;background:var(--white);padding:.5rem .75rem}
.savebox{border:1px solid var(--rule);border-left:4px solid #cec8f4;padding:.75rem 1rem;margin:1.5rem 0}
.savebox p{margin:0 0 .5rem}
@media print{.copybtn,.tip,.savebox{display:none}details>summary::before{content:none}}
"""

# Retired colours (Brad, 15 Nov 2026: guide colours only, no red, leaf green or teal). pack.STYLE still holds them because the setup plan
# uses it; the training page drops the tokens and every rule that uses them. Changing pack.STYLE itself is a separate item.
RETIRED = ('tide', 'red', 'leaf')


def training_style(code, out_dir):
    """The shared page style without the retired colours, plus the training page's own rules."""
    base = pack.page_style(code, out_dir)
    names = '|'.join(RETIRED)
    base = re.sub(rf'--(?:{names}):#[0-9A-Fa-f]{{3,8}};?', '', base)
    base = re.sub(rf'[^{{}}]+\{{[^{{}}]*var\(--(?:{names})\)[^{{}}]*\}}', '', base)
    return base + EXTRA_STYLE + STYLE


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
    ready = set(lessons.SETUP) <= set(inputs['setup_checked'])
    start = f'<p class="goal">This plan teaches you to use {_e(ai)} at work, one short lesson at a time.</p>'
    if shown:
        start += ('<h3 class="sec">Your lessons</h3><ol class="plain">' + ''.join(f'<li><a href="#lesson-{l["key"]}">{_e(l["title"])}</a></li>' for l in shown) + '</ol>'
                  + ('<p>You said you have not used AI before, so the first lesson is a short starter.</p>' if starter_needed(record) else '')
                  + (f'<p class="wish">You asked in your form: “{_e(str(wish).strip().rstrip("."))}.” We will go over it at your first check-in.</p>' if wish else '')
                  + '<h3 class="sec">How it works</h3><ol class="plain">'
                  '<li>Do one lesson at a time, in order.</li>'
                  '<li>Do each step in order. Move on when its check works.</li>'
                  '<li>At the end, tick Done or Stuck and write what happened.</li></ol>'
                  # Words every lesson uses, explained once here (Brad, 15 Nov 2026).
                  f'<p><strong>Your work account</strong> is the {_e(ai)} login your setup made for work. Use it, not a personal login. '
                  'Not sure which one you are in? Ask at your next check-in.</p>'
                  '<p><strong>A chat</strong> is one conversation with the AI. A new chat starts fresh, with nothing from the old one.</p>'
                  '<p><strong>A check-in</strong> is a short catch-up with Clarity Engine. You show what you did and get help with anything you were stuck on.</p>')
    else:
        start += '<p>No lesson is ready for you yet. See the last page for what each one waits on.</p>'
    if no_card:
        start += '<p>' + _e(', '.join(no_card)) + ': no training plan yet. Clarity Engine has no checked card for ' + ('it' if len(no_card) == 1 else 'them') + '.</p>'
    start += ('<details class="before"><summary>Read this before you begin</summary><div class="inner">'
              '<p id="saveok"><strong>Your ticks and notes are kept for you.</strong> They stay in this web browser on this computer, ready for your check-in. '
              'To keep a copy you can open anywhere, press Save my notes at the end of a lesson.</p>'
              '<p class="warn" id="nosave" hidden>This web browser keeps your ticks and notes only while this page is open. '
              'Before you close it, press Save my notes at the end of the lesson.</p>'
              '<p><strong>There is no deadline.</strong> Take a break between steps if you need one.</p>'
              '<p><strong>Done</strong> means the step worked once, today. <strong>Can do it alone</strong> means that at your next check-in you answer the lesson\'s question and do the task without the lesson in front of you. We record that with you.</p>'
              + ('<p>Clarity Engine setup has already done the settings.</p>' if ready else '<p>Some settings are still being set up. Lessons that need them are listed at the end.</p>')
              + '</div></details>')
    pages = [pack._page(code, [card], 'Start here', start)]
    previous = None
    for number, lesson in enumerate(shown, 1):
        pages.append(pack._page(code, [card], lesson['title'], render_lesson(lesson, number, previous, card, record, inputs)))
        previous = lesson
    waiting = ('<p>These lessons are not in your plan yet. Each says what it waits on.</p><ul>' + ''.join(f'<li>{_e(o)}</li>' for o in out) + '</ul>') if out else \
              '<p>Every lesson is in your plan.</p>'
    pages.append(pack._page(code, [card], 'Not in your plan yet', waiting))
    body = _head(name) + warn + ''.join(pages)
    doc = (f'<!doctype html><html lang="en-NZ"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
           f'<title>{_e(code)} AI training plan</title><style>{training_style(code, out_dir)}</style></head><body><main>{body}</main>'
           f'{STORE.replace("CODE", code + "-" + card["card"])}{SCRIPT}</body></html>')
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

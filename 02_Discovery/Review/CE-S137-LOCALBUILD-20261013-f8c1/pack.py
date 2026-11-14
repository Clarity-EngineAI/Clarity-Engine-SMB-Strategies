"""Setup plan builder, output 1 of the outputs plan (CE-FORM-SETUPPLAN, D-OUTPUTSPLAN-20261103). Replaces the CE-FORM-PLATFORMS-CHATGPT pack.
Joins one client record with the platform card for each AI service it uses (CE-SETUPPLAN-STEP1), and lists the setup items in a fixed safe order: protection first, apps last.
No model calls, no network, no account changes. A feature marked Not on this plan or Not checked never prints as steps."""
import base64
import datetime
import html
import json
import os
import re
from pathlib import Path

import model

ROOT = Path(__file__).resolve().parent
CARDS = ROOT / 'platform_cards'
# Font files are never saved to git, so a separate worktree uses the main copy's fonts.
FONTS = next((p / '01_Brand_System/Current/fonts/web' for p in ROOT.parents if (p / '01_Brand_System/Current/fonts/web').is_dir()),
             ROOT.parents[2] / '01_Brand_System/Current/fonts/web')
KIT = ROOT.parents[2] / '01_Brand_System/Current/LOGO_BRAND_KIT'
FEATURES = ['custom_instructions', 'projects', 'memory', 'files', 'data_use', 'sharing', 'desktop_app', 'phone_app',
            'connected_apps', 'folders', 'permission_mode']
STATES = ['Available', 'Not on this plan', 'Not checked']
CODE = re.compile(r'^CE-[A-Z0-9]{2,12}-[0-9]{2}$')
DEMO_CODE = re.compile(r'^CE-DEMO-[0-9]{2}$')
# R-17 (D-R17-20261115): the AI policy template is v0.1 and not cleared for a paying client. Set True only when Brad clears it.
POLICY_TEMPLATE_CLEARED = False
PLAN_FIELDS = {'ChatGPT (OpenAI)': 'platform.plan_chatgpt', 'Claude (Anthropic)': 'platform.plan_claude'}
COMPUTERS = ['Mac app', 'Windows app']
APPS = {'ChatGPT (OpenAI)': model.WORK_APPS[:2], 'Claude (Anthropic)': model.WORK_APPS[2:]}
GLANCE = [('glance-0', 'Who uses it, and on which computer (for example a Mac laptop or a Windows PC)', []), ('glance-1', 'Plan name shown in your AI Settings', []), ('glance-2', 'Date you checked', 'date')]
PLAN_CHECK = '<p>First, open Settings in your chosen AI account and check the plan name matches the plan above. If it does not match, stop: these steps are for that plan only.</p>'
RULES = [('AI policy (staff agreement)', "This business's own copy of the Clarity Engine AI policy. Section 1 lists the work accounts below.",
          ['Version and date signed:', 'Signed by the team: yes / no']),
         ('Writing voice', 'How the business sounds in writing. Its own document, tested with the owner.',
          ['Version or date:', 'Where it is kept in the AI (such as a project file or a skill):', 'The owner has agreed it: yes / no']),
         ('Design style rules', "How the business's documents look: colours, fonts and layout. Its own document.",
          ['Version or date:', 'Where it is kept in the AI (such as a project file or a skill):', 'The owner has agreed it: yes / no'])]
SETUP_ORDER = [('Protect first', ['data_use', 'sharing', 'memory', 'connected_apps', 'folders', 'permission_mode']),
               ('Then set up how it works', ['custom_instructions', 'projects', 'files']),
               ('Apps last', ['desktop_app', 'phone_app'])]
ORDER = [f for _, group in SETUP_ORDER for f in group]
assert sorted(ORDER) == sorted(FEATURES), 'SETUP_ORDER must list every feature once.'
# Part 2 (D-SETUPPLAN-FORMFIRST-20261110): the protection page reads the rewritten tick and choice answers, never the retired typed ones.
PROTECTION_FIELDS = ['protection.kinds', 'protection.kinds_other', 'protection.backup_by', 'protection.signin_by', 'work.people_private_kinds',
                     'work.people_private_other', 'work.people_private_who', 'people.outside']
# Wording from the AI policy template, section 3 "What stays out" (CE-AIPOLICY-20261106-b1e4).
CUSTOMER_RULE = ('Customer details: use only what the task needs. A first name, or "the customer", is often enough. '
                 'Leave out addresses, phone numbers and emails unless the task cannot be done without them. This is the rule for what goes into a project or an uploaded file.')
NOBODY = 'Nobody does this yet'
DECLINED = 'The owner chose not to answer'
CONSENT_FIELDS = ['consent.terms', 'consent.notes', 'consent.recording', 'consent.ai', 'consent.sharing']
OUT = 'outputs'


def page_style(code, out_dir, extra=''):
    """R-03: a demo or review page links the brand fonts. A client copy (any code that is not CE-DEMO-xx) carries the three fonts inside the page, so it looks right on any computer."""
    if not DEMO_CODE.match(code):
        def inline(m):
            try:
                data = base64.b64encode((FONTS / m.group(1)).read_bytes()).decode('ascii')
            except OSError:
                raise PackRefused(f'The brand font {m.group(1)} was not found, so it cannot go into a client copy. Nothing was built.') from None
            return f"url('data:font/woff2;base64,{data}')"
        return re.sub(r"url\('FONTS/([^']+)'\)", inline, STYLE) + extra
    return STYLE.replace('FONTS', os.path.relpath(FONTS, out_dir)) + extra


class PackRefused(Exception):
    """The builder stops rather than print a pack that could hold the wrong platform's steps or another client's details."""


def load_card(path):
    card = json.loads(Path(path).read_text(encoding='utf-8'))
    for key in ['card', 'provider', 'version', 'checked_on', 'recheck_by', 'sources', 'features', 'plans']:
        if key not in card:
            raise PackRefused(f'The platform card {Path(path).name} is missing {key}.')
    for key in ['checked_on', 'recheck_by']:
        datetime.date.fromisoformat(card[key])
    for name in FEATURES:
        if name not in card['features']:
            raise PackRefused(f'The platform card {card["card"]} does not describe {name}.')
        _check_write(card, name, card['features'][name])
        _check_write(card, name, card['features'][name], 'record')
    for plan, entry in card['plans'].items():
        for name in FEATURES:
            item = entry['features'].get(name)
            if not item or item['state'] not in STATES:
                raise PackRefused(f'{card["card"]} {plan}: {name} needs one of {", ".join(STATES)}.')
            _check_write(card, f'{plan} {name}', item)
            for code in item.get('sources', []) + card['features'][name].get('sources', []):
                if code not in card['sources']:
                    raise PackRefused(f'{card["card"]} {plan}: source {code} is not listed.')
        backup = entry.get('backup')
        if backup is not None:
            if not backup.get('steps') or not backup.get('write'):
                raise PackRefused(f'{card["card"]} {plan}: backup and export needs steps and things to write down.')
            _check_write(card, f'{plan} backup', backup)
            for code in backup.get('sources', []):
                if code not in card['sources']:
                    raise PackRefused(f'{card["card"]} {plan} backup: source {code} is not listed.')
        admin = entry.get('admin')
        if admin is not None:
            if not admin.get('name') or not admin.get('steps'):
                raise PackRefused(f'{card["card"]} {plan}: workspace admin needs a name and steps.')
            _check_write(card, f'{plan} admin', admin)
            for code in admin.get('sources', []):
                if code not in card['sources']:
                    raise PackRefused(f'{card["card"]} {plan} admin: source {code} is not listed.')
    for computer, entry in card.get('computers', {}).items():
        if computer not in COMPUTERS:
            raise PackRefused(f'{card["card"]}: "{computer}" is not one of {", ".join(COMPUTERS)}.')
        for name, item in entry['features'].items():
            if name not in FEATURES:
                raise PackRefused(f'{card["card"]} {computer}: {name} is not a feature.')
            for code in item.get('sources', []):
                if code not in card['sources']:
                    raise PackRefused(f'{card["card"]} {computer}: source {code} is not listed.')
    for computer, item in card.get('practice_file', {}).items():
        if not item.get('steps'):
            raise PackRefused(f'{card["card"]} practice file, {computer}: needs steps.')
        for code in item.get('sources', []):
            if code not in card['sources']:
                raise PackRefused(f'{card["card"]} practice file, {computer}: source {code} is not listed.')
    return card


def _check_write(card, where, entry, key='write'):
    """write: what to note for a topic that is set up. record: what to note while a topic is still Not checked."""
    write = entry.get(key, [])
    if not isinstance(write, list) or not all(isinstance(s, str) and s.strip() for s in write):
        raise PackRefused(f'{card["card"]} {where}: each thing to write down needs a label.')


def card_for(provider):
    """The one card whose provider matches, or None. Never a near match."""
    for path in sorted(CARDS.glob('*.json')):
        card = load_card(path)
        if card['provider'] == provider:
            return path
    return None


def _value(record, key):
    a = record['answers'].get(key, {})
    return a.get('value') if a.get('state') == 'answered' and a.get('value') not in ('', [], None) else None


def _label(key):
    return next(d['label'] for d in model.FIELDS if d['id'] == key)


def profile(record):
    """Business-level answers, and one entry in services for each AI service ticked in the form."""
    services = []
    for provider in [s for s in _value(record, 'platform.services') or [] if s not in ('None yet', model.UNKNOWN)]:
        k = model.SERVICE_KEYS.get(provider)
        fields = dict(plan=PLAN_FIELDS.get(provider, 'platform.plan_other'),
                      account_type=f'platform.account_{k}' if k else None, settings_control=f'platform.control_{k}' if k else None)
        services.append(dict(provider=provider, plan_field=fields['plan'], **{n: _value(record, f) if f else None for n, f in fields.items()}))
    return dict(services=services, devices=_value(record, 'platform.devices'), work_apps=_value(record, 'platform.work_apps'))


def cards_for(providers):
    """The card for each service that has one, in the form's order. Never a near match."""
    return [path for path in (card_for(p) for p in model.PROVIDERS if p in providers) if path]


def app_lines(prof, providers):
    """One line per app that works on the computer or writes code, for the services in use only. Coding tools are recorded, never set up here."""
    known = prof['work_apps'] not in (None, [model.UNKNOWN])
    out = []
    for app in [a for p in providers for a in APPS.get(p, [])]:
        if not known:
            line = f'{DECLINED}. Ask about it before setting up.'
        elif app not in prof['work_apps']:
            line = 'Not used. Ask before anyone starts using it.'
        elif '(writes code)' in app:
            line = 'Used. Coding work is set up as its own project, scoped separately.'
        else:
            line = 'Used. See Connected apps, Folders the AI can open and How much it may do without asking, under Protect first.'
        out.append((app, line))
    return out


def check_match(prof, cards):
    """Pairs each card with its ticked service. Refuses a card for a service the record does not use,
    a used service whose card was left out, and a plan that is not on its card."""
    ticked = {s['provider']: s for s in prof['services']}
    given = [c['provider'] for c in cards]
    if len(set(given)) != len(given):
        raise PackRefused('The same card was given twice. Nothing was built.')
    for provider in given:
        if provider not in ticked:
            raise PackRefused(f'The record says {", ".join(ticked) or "no AI service"}, but the card is for {provider}. Nothing was built.')
    for provider in ticked:
        if provider not in given and card_for(provider):
            raise PackRefused(f'The record also uses {provider.split()[0]}, but its card was not given. Nothing was built.')
    for card in cards:
        plan = ticked[card['provider']]['plan']
        if plan not in card['plans']:
            raise PackRefused(f'The record plan "{plan or "not answered"}" is not on the {card["provider"]} card. Nothing was built.')
    return [(card, ticked[card['provider']]) for card in cards]


def _e(value):
    return html.escape(str(value), quote=True)


def _date(iso):
    d = datetime.date.fromisoformat(iso)
    return f'{d.day} {d.strftime("%B %Y")}'


def _links(card, codes):
    return ', '.join(f'<a href="{_e(card["sources"][c]["url"])}">{_e(card["sources"][c]["title"])}</a>' for c in codes)


def computers_for(prof, card):
    """The card's Mac and Windows entries this client needs. Every entry when nobody knows yet which computers are used."""
    devices = prof['devices'] or []
    if not devices or model.UNKNOWN in devices:
        return list(card.get('computers', {}))
    return [c for c in card.get('computers', {}) if c in devices]


def who_agrees(prof):
    control = prof['settings_control']
    if control in ('The owner', None, model.UNKNOWN):
        return 'The owner.'
    return f'The owner, and {control[0].lower() + control[1:]}, who can change the settings.'


def _fields(prefix, write, shared=None):
    """The things the facilitator writes down, as (id, label, choices). Choices is empty for a typed answer.
    A label already in shared keeps that id, so the same finding is typed once and listed once under What we found."""
    out = []
    for i, s in enumerate(write or []):
        m = re.match(r'^(.*?):? (\w+) / (\w+)$', s)
        label = m.group(1) if m else s.rstrip(':')
        out.append(((shared or {}).get(label, f'{prefix}-{i}'), label, [m.group(2), m.group(3)] if m else []))
    return out


def _admin_fields(admin, pre=''):
    return _fields(pre + 'admin', admin.get('write'))


def _feature_fields(card, plan, name, pre=''):
    """pre is the card name when one plan covers several services, so the same topic on two services is never linked."""
    item = card['plans'][plan]['features'][name]
    if item['state'] == 'Not checked':
        record = card['features'][name].get('record', [])
        return _fields(pre + name, record) + [(f'{pre}{name}-{len(record)}', 'What you found in the account and on the help page', [])]
    if item['state'] != 'Available':
        return []
    admin = card['plans'][plan].get('admin')
    shared = {label: fid for fid, label, _ in _admin_fields(admin, pre)} if admin else {}
    return _fields(pre + name, item.get('write') or card['features'][name].get('write'), shared)


def _write_box(prefix, fields):
    rows = []
    for n, (fid, label, choices) in enumerate(fields):
        if choices == 'date':
            box = f'<input type="date" id="{prefix}-{n}" data-f="{fid}" aria-label="{_e(label)}">'
        elif choices:
            box = (f'<span role="radiogroup" aria-label="{_e(label)}">'
                   + ''.join(f'<label class="pick"><input type="radio" name="{prefix}-{n}" value="{_e(c)}" data-f="{fid}"> {_e(c)}</label>' for c in choices) + '</span>')
        else:
            box = f'<textarea id="{prefix}-{n}" rows="2" data-f="{fid}" aria-label="{_e(label)}"></textarea>'
        rows.append(f'<li><span class="q">{_e(label)}</span>{box}</li>')
    return '<p class="label">Write down this</p><ul class="write">' + ''.join(rows) + '</ul>'


def _feature_block(card, plan, name, computers=(), agree='The owner.', pre=''):
    feature, item = card['features'][name], card['plans'][plan]['features'][name]
    fields = _feature_fields(card, plan, name, pre)
    extra = [card['computers'][c] for c in computers if name in card['computers'][c]['features']]
    codes = list(dict.fromkeys(item.get('sources', []) + feature.get('sources', []) + [s for e in extra for s in e['features'][name].get('sources', [])]))
    parts = [f'<h3>{_e(feature["name"])}</h3>', f'<p>{_e(feature["plain"])}</p>']
    note = f' {_e(item["note"])}' if item.get('note') else ''
    if item['state'] == 'Not on this plan':
        parts.append(f'<p class="state off"><strong>Not available on this plan.</strong>{note} Do not set this up. Tell the owner what this plan does not include.</p>')
    elif item['state'] == 'Not checked':
        parts.append(f'<p class="state check"><strong>Check before setting up.</strong>{note} Clarity Engine has not confirmed this for the {_e(plan)} plan. Look in the account and on the help page first, and write down what you find.</p>')
        parts.append(f'<p class="label">Who must agree before it is set up</p><p>{_e(agree)}</p>')
        parts.append(_write_box(pre + name, fields))
    else:
        steps = item.get('steps') or feature['steps']
        parts.append(f'<p class="state on"><strong>Available on this plan.</strong>{note}</p>')
        parts.append(f'<p class="label">Who must agree</p><p>{_e(agree)}</p>')
        parts.append('<p class="label">Ask this</p><p>Does the owner agree to set this up now? Who may change it later?</p>')
        parts.append('<p class="label">Do this</p><ol class="steps">' + ''.join(f'<li><label><input type="checkbox"> <span>{_e(s)}</span></label></li>' for s in steps) + '</ol>')
        for e in extra:
            parts.append(f'<p class="label">On a {_e(e["name"])}</p><ol class="steps">' + ''.join(f'<li>{_e(s)}</li>' for s in e['features'][name]['steps']) + '</ol>')
        if fields:
            parts.append(_write_box(pre + name, fields))
        else:
            parts.append('<p class="label">Write down this</p><p>What it was before, what it is now, who agreed and the date. Use the change record at the end.</p>')
    if codes:
        parts.append(f'<p class="source">Help: {_links(card, codes)}</p>')
    return '<section class="feature">' + ''.join(parts) + '</section>'


def _admin_block(card, admin, agree, pre=''):
    """Workspace admin for shared-workspace plans such as Claude Team. Comes first because its settings apply to everyone."""
    parts = [f'<h3>{_e(admin["name"])}</h3>', f'<p>{_e(admin["plain"])}</p>',
             f'<p class="label">Who must agree before anything changes</p><p>{_e(agree)}</p>',
             '<p class="label">Ask this</p><p>Who runs the workspace? Who else can change its settings?</p>',
             '<p class="label">Do this</p><ol class="steps">' + ''.join(f'<li><label><input type="checkbox"> <span>{_e(s)}</span></label></li>' for s in admin['steps']) + '</ol>']
    if admin.get('know'):
        parts.append('<p class="label">Good to know</p><ul class="know">' + ''.join(f'<li>{_e(s)}</li>' for s in admin['know']) + '</ul>')
    if admin.get('write'):
        parts.append(_write_box(pre + 'admin', _admin_fields(admin, pre)))
    else:
        parts.append('<p class="label">Write down this</p><p>Who runs the workspace, each person\'s role, and what each workspace setting is now. Use the change record at the end for anything changed later.</p>')
    if admin.get('sources'):
        parts.append(f'<p class="source">Help: {_links(card, admin["sources"])}</p>')
    return '<section class="feature">' + ''.join(parts) + '</section>'


def _kind(text):
    for key, kind in [('Ask', 'ask'), ('Do this', 'do'), ('On a', 'do'), ('Good to know', 'know'), ('Write down', 'write'), ('Who must agree', 'agree'), ('Still to find', 'gap')]:
        if text.startswith(key):
            return kind
    return 'other'


def _svg(path, attrs):
    return path.read_text(encoding='utf-8').replace('<svg ', f'<svg {attrs} ', 1)


def _doc_head(name):
    logo = _svg(KIT / 'MASTER_FILES/svg/ce-lockup-black.svg', 'role="img" aria-label="Clarity Engine"')
    icon = _svg(KIT / 'ICONS/svg/ce-icon-setup.svg', 'aria-hidden="true" focusable="false"')
    return (f'<header class="doc-head"><span class="logo">{logo}</span><p class="doc-type setup">{icon}<span>AI Setup Plan</span></p></header>'
            f'<h1 class="client" style="--n:{len(name)}">{_e(name)}</h1>')


def _page(code, cards, title, body):
    stamp = f'{_e(code)} · ' + '; '.join(f'{_e(c["provider"])} card {_e(c["version"])}, checked {_date(c["checked_on"])}' for c in cards)
    return f'<section class="page"><p class="stamp">Clarity Engine · {stamp}</p><h2>{_e(title)}</h2>{body}</section>'


SCRIPT = """<script>
(function(){var key='ce-plan-CODE',data={};
try{data=JSON.parse(localStorage.getItem(key)||'{}')}catch(e){}
function show(){var all=document.querySelectorAll('[data-for]'),typed=0;
all.forEach(function(td){var v=data[td.dataset.for]||'';var dm=/^(\\d{4})-(\\d\\d)-(\\d\\d)$/.exec(v);var dv=dm?new Date(+dm[1],+dm[2]-1,+dm[3]).toLocaleDateString('en-NZ',{day:'numeric',month:'long',year:'numeric'}):v;td.textContent=dv;td.parentNode.hidden=!v;if(v)typed++});
document.querySelectorAll('table.found').forEach(function(t){var any=t.querySelector('tr:not([hidden])')!==null;t.hidden=!any;if(t.previousElementSibling&&t.previousElementSibling.tagName==='H3')t.previousElementSibling.hidden=!any});
var none=document.querySelector('[data-none]'),left=document.querySelector('[data-left]'),n=all.length-typed;
if(none)none.hidden=typed>0;
if(left){left.hidden=typed===0||n===0;left.textContent=n+(n===1?' box was':' boxes were')+' left empty. They are in the steps.'}}
document.querySelectorAll('[data-f]').forEach(function(el){var id=el.dataset.f;
if(el.type==='radio'){el.checked=data[id]===el.value}else if(data[id]){el.value=data[id]}
el.addEventListener('input',function(){if(el.type==='radio'){if(!el.checked)return;data[id]=el.value}else{data[id]=el.value.trim()}
document.querySelectorAll('[data-f="'+id+'"]').forEach(function(o){if(o===el)return;if(o.type==='radio'){o.checked=o.value===data[id]}else{o.value=data[id]}});
try{localStorage.setItem(key,JSON.stringify(data))}catch(e){}show()})});
show()})();
</script>"""


STYLE = """@font-face{font-family:'PP Frama';src:url('FONTS/PPFrama-Regular.woff2') format('woff2')}
@font-face{font-family:'PP Neue Montreal';src:url('FONTS/PPNeueMontreal-Regular.woff2') format('woff2');font-weight:400}
@font-face{font-family:'PP Neue Montreal';src:url('FONTS/PPNeueMontreal-Medium.woff2') format('woff2');font-weight:500}
:root{--ink:#051C1F;--slate:#445D60;--kowhai:#FCBB20;--tide:#005860;--red:#8D1B19;--leaf:#276438;--rule:#D0D9DD;--white:#FFFFFF}
body{margin:0;background:var(--white);color:var(--ink);font:16px/1.55 'PP Neue Montreal',sans-serif}
main{max-width:46rem;margin:0 auto;padding:2rem 1rem}
h1,h2,h3{font-family:'PP Frama','PP Neue Montreal',sans-serif;font-weight:400;line-height:1.1}
h1{font-size:2.4rem;margin:.5rem 0 1rem}h2{font-size:1.8rem;margin:.25rem 0 1rem}h3{font-size:1.25rem;margin:1.5rem 0 .25rem}
.page{border-top:2px solid var(--ink);padding-top:1rem;margin-top:3rem}
.stamp{font-size:.8rem;color:var(--slate);margin:0}
.label{font-weight:500;margin:.75rem 0 0}
.group{font-family:'PP Frama','PP Neue Montreal',sans-serif;font-size:1.5rem;margin:2rem 0 0}
.state{border-left:4px solid var(--rule);padding-left:.75rem}
.on{border-color:var(--leaf)}.check{border-color:var(--kowhai)}.off{border-color:var(--red)}
.warn{border:2px solid var(--red);padding:.75rem}
.source{font-size:.85rem;color:var(--slate)}a{color:var(--ink)}
table{border-collapse:collapse;width:100%;font-size:.9rem}td,th{border:1px solid var(--rule);padding:.4rem;text-align:left;vertical-align:top}
.group{background:#cec8f4;color:var(--ink);padding:.7rem 1rem;margin:2.5rem 0 0;border-left:10px solid var(--ink)}
.feature{counter-increment:f;border:1px solid var(--rule);margin:1.25rem 0;padding:0 0 1rem}
.page{counter-reset:f}
.feature>h3{display:flex;align-items:center;gap:.75rem;margin:0;padding:.9rem 1rem;border-bottom:4px solid #ffd64e;font-size:1.5rem}
.feature>h3::before{content:counter(f);display:inline-flex;align-items:center;justify-content:center;width:2.2rem;height:2.2rem;background:#c5e5cb;color:var(--ink);font:600 1.1rem 'PP Neue Montreal',sans-serif;flex-shrink:0}
.feature:nth-of-type(even)>h3::before{background:#cec8f4}
.feature>*:not(h3){margin-left:1rem;margin-right:1rem}
.feature>h3+p{margin-top:.75rem;color:var(--slate)}
.label{font-weight:600;font-size:.95rem;letter-spacing:.07em;text-transform:uppercase;padding:.4rem .75rem;margin:1.25rem 0 0;background:#cec8f4;color:var(--ink)}
.label.do{background:#c5e5cb}.label.agree,.label.gap{background:#ebe9ef}.label.know{background:#ffd64e}.label.write{background:#cec8f4}
.label+p,.label+ol,.label+ul,.label+table{border:1px solid var(--rule);border-top:0;padding:.75rem;margin-top:0;margin-bottom:0}
.label+ul{padding-left:2rem}
.doc-head{display:flex;align-items:center;justify-content:space-between;gap:1.5rem;flex-wrap:wrap}
.logo svg{display:block;height:44px;width:auto}
.doc-type{display:flex;align-items:center;gap:.6rem;height:44px;margin:0;padding:0 1rem;font-weight:500;font-size:.9rem;letter-spacing:.08em;text-transform:uppercase;color:var(--ink)}
.doc-type svg{width:24px;height:24px;flex-shrink:0}
.doc-type.setup{background:#c5e5cb}.doc-type.training{background:#cec8f4}
.client{font-size:max(1.5rem,min(2.75rem,calc(min(100vw - 2rem,44rem)/(var(--n)*.5))));margin:1.5rem 0 1rem}
@media (max-width:30rem){.doc-head{gap:1rem}.logo svg,.doc-type{height:32px}.doc-type{padding:0 .6rem;font-size:.75rem}.doc-type svg{width:20px;height:20px}}

.label.ask+p{font-size:1.1rem;border-left:4px solid #cec8f4}
.label.know+ul{border-color:#ffd64e;padding:.75rem .75rem .75rem 2rem}.know li{margin:.35rem 0}
.steps{list-style:none;counter-reset:s;padding:0!important}
.steps li{counter-increment:s;position:relative;padding:.7rem .5rem .7rem 6.2rem;border-bottom:1px solid var(--rule);min-height:2.2rem}
.steps li:last-child{border-bottom:0}
.steps li::before{content:counter(s);position:absolute;left:.5rem;top:.6rem;width:2rem;height:2rem;background:#c5e5cb;color:var(--ink);text-align:center;line-height:2rem;font-weight:600}
.steps label{cursor:pointer;display:block}
.steps input{position:absolute;left:3rem;top:.85rem;width:1.5rem;height:1.5rem;accent-color:var(--ink)}
.steps li:has(input:checked) span{color:var(--leaf)}
.steps li:has(input:checked) span::after{content:" Done";font-weight:500}
.write{list-style:none;padding:0 .75rem!important;margin:0}.write li{border-bottom:2px solid #cec8f4;padding:1rem 0 .2rem;min-height:2.4rem}
.feature>.source{margin-top:1rem}
textarea,input[type=date]{width:100%;font:inherit;padding:.5rem;border:2px solid #cec8f4;background:var(--white);resize:vertical;box-sizing:border-box}
textarea:focus,input[type=date]:focus{outline:3px solid var(--ink);border-color:var(--ink)}
.write li{border-bottom:0;padding:.8rem 0}.q{display:block;font-weight:500;margin-bottom:.35rem}
.pick{display:inline-flex;align-items:center;gap:.4rem;margin-right:1.5rem;padding:.4rem .9rem;border:2px solid #cec8f4;cursor:pointer}
.pick:has(input:checked){background:#c5e5cb;border-color:var(--ink)}
.pick input{width:1.2rem;height:1.2rem;accent-color:var(--ink)}
.saved{font-size:.85rem;color:var(--slate)}
.page [hidden]{display:none!important}.found th{width:45%;background:#cec8f4;color:var(--ink)}.found td:empty,.found td{min-height:2rem}
button{font:500 1rem 'PP Neue Montreal',sans-serif;background:var(--kowhai);border:0;padding:.7rem 1.4rem;min-height:44px;cursor:pointer}
@media print{button{display:none}}
@media print{.steps li{break-inside:avoid}.feature{break-inside:auto}}
@media print{.page{break-before:page;margin-top:0}}"""


def _backup_fields(card, plan, pre=''):
    backup = card['plans'][plan].get('backup')
    return _fields(pre + 'backup', backup['write']) if backup else []


def _backup(card, plan, pre, multi):
    """The export steps for a plan, or '' when the card has none for it."""
    backup = card['plans'][plan].get('backup')
    if not backup:
        return ''
    head = f'<h3>{_e(card["provider"])}, {_e(plan)} plan</h3>' if multi else ''
    return (head + f'<p>{_e(backup["note"])}</p><p class="label">Do this</p><ol class="steps">'
            + ''.join(f'<li><label><input type="checkbox"> <span>{_e(s)}</span></label></li>' for s in backup['steps']) + '</ol>'
            + _write_box(pre + 'backup', _backup_fields(card, plan, pre))
            + f'<p class="saved">Help pages: {_links(card, backup.get("sources", []))}.</p>')


def _protection(record, pairs=(), pre=lambda card: ''):
    """What must stay safe, from the owner's ticks and choices, then what each answer changes in the setup.
    Prefer not to answer takes the safe default. Backup and export steps print for the plans whose card has them, and as Check before setting up for the rest."""
    answers = record['answers']
    declined = lambda k: answers.get(k, {}).get('state') == 'declined'
    said = lambda k: DECLINED if declined(k) else _value(record, k)
    who = {'Me (the owner)': 'The owner', 'Someone else in the business': 'Someone in the business'}
    low = lambda k: k if k.startswith('IRD') else k[0].lower() + k[1:]

    def ticked(kinds_key, other_key):
        kinds = _value(record, kinds_key) or []
        return [k for k in kinds if k not in ('Something else', 'None of these')], _value(record, other_key), kinds == ['None of these']

    kinds, other, none = ticked('protection.kinds', 'protection.kinds_other')
    people, people_other, people_none = ticked('work.people_private_kinds', 'work.people_private_other')
    know = [('Kinds of information the business keeps', 'None of these' if none else ', '.join(kinds + [other] if other else kinds) or said('protection.kinds')),
            ('Who looks after backups', said('protection.backup_by')), ('Who helps when someone cannot sign in', said('protection.signin_by'))]
    if 'work.people_private_kinds' in answers:
        know.append(('People matters kept private', 'None of these' if people_none else ', '.join(people + [people_other] if people_other else people) or said('work.people_private_kinds')))
    if 'work.people_private_who' in answers:
        know.append(('Who may see them', said('work.people_private_who')))
    know.append(('Outside helpers', said('people.outside')))

    change = []
    if declined('protection.kinds'):
        change.append('The owner chose not to say which kinds of information the business keeps. Treat every kind on the AI policy\'s "What stays out" list as kept here.')
    elif none:
        change.append('The owner says the business keeps none of these kinds. The AI policy\'s "What stays out" list still applies to everyone.')
    if 'Customer contact details' in kinds:
        change.append(CUSTOMER_RULE)
    never = [k for k in kinds if k != 'Customer contact details']
    if never:
        change.append('Never put these into the AI: ' + '; '.join(low(k) for k in never) + '. They are on the AI policy\'s "What stays out" list.')
    if other:
        change.append(f'Also keep this out of the AI: {other.rstrip(". ")}. Add it to this business\'s own line in the AI policy\'s "What stays out" list.')
    if people or people_other or declined('work.people_private_kinds'):
        what = '; '.join([low(k) for k in people] + ([people_other] if people_other else [])) or 'all staff and people matters'
        seen_by = (_value(record, 'work.people_private_who') or '').rstrip('. ')
        change.append(f'Keep these out of anything shared in the AI, such as a shared project: {what}.' + (f' Who may see them: {seen_by}.' if seen_by else ''))
    backup, signin = said('protection.backup_by'), said('protection.signin_by')
    backup_step = backup in (NOBODY, DECLINED)
    if backup_step:
        change.append('Nobody looks after backups yet. Agree who will, and add a backup step, before the business keeps files or chats in the AI.')
    elif backup:
        change.append(f'{who.get(backup, backup)} looks after backups. Ask them before chats or files are exported, moved or deleted.')
    if signin in (NOBODY, DECLINED):
        change.append('Nobody helps with signing in yet. Agree who will before the setup day, in case someone is locked out.')
    elif signin:
        change.append(f'{who.get(signin, signin)} helps when someone cannot sign in. Make sure they can be reached on the setup day.')
    if _value(record, 'people.outside'):
        change.append('Outside helpers change settings only when the owner agrees.')
    out = ('<p>Read this before changing anything. It says what must stay safe, who helps, and what that changes in the setup.</p>'
           '<p class="label">What we know</p>' + _rows(know)
           + '<p class="label">What this changes in the setup</p><ul>' + ''.join(f'<li>{_e(c)}</li>' for c in change) + '</ul>')
    steps = [_backup(card, svc['plan'], pre(card), len(pairs) > 1) for card, svc in pairs]
    if any(steps):
        out += '<p class="label">Backing up and exporting</p>' + ''.join(steps)
    open_ = [f'{card["provider"]} on the {svc["plan"]} plan' for (card, svc), st in zip(pairs, steps) if not st]
    if backup_step and (open_ or not pairs):
        which = 'each AI service' if not pairs else '; '.join(open_)
        out += (f'<p class="state check"><strong>Check before setting up.</strong> The backup and export steps for {_e(which)} '
                'are not yet checked against the provider\'s help pages, so none are written here.</p>')
    return out


def _rows(rows):
    """Only a finished form reaches here, so an empty value means the owner chose not to answer."""
    return '<table>' + ''.join(f'<tr><th>{_e(k)}</th><td>{_e(v) if v else DECLINED}</td></tr>' for k, v in rows) + '</table>'


def _apps(prof, provider):
    apps = app_lines(prof, [provider])
    if not apps:
        return ''
    return ('<p class="label">Apps that work on the computer or write code</p><table>'
            + ''.join(f'<tr><th>{_e(a)}</th><td>{_e(line)}</td></tr>' for a, line in apps) + '</table>')


def _guide(card, svc, computers, pre, multi):
    """One service's setup steps page."""
    plan, entry, agree = svc['plan'], card['plans'][svc['plan']], who_agrees(svc)
    guide = f'<p><strong>These steps are for {_e(card["provider"])}, on the {_e(plan)} plan.</strong></p>' if multi else ''
    guide += ('<p>Work through each part with the owner, in this order. Protection comes first and the apps come last. Setting something up needs agreement first. Reviewing this plan does not give permission to change the account.</p>'
              '<p class="saved">Type what you find into the boxes. They stay in this browser only and are gathered under What we found, after the steps. Write any change in the change record at the end.</p>')
    guide += ''.join(f'<p class="state check"><strong>{_e(card["computers"][c]["name"])}.</strong> {_e(card["computers"][c]["not_checked"])}</p>' for c in computers)
    for n, (heading, group) in enumerate(SETUP_ORDER, 1):
        guide += f'<p class="group">{n}. {_e(heading)}</p>'
        if n == 1 and entry.get('admin'):
            guide += _admin_block(card, entry['admin'], agree, pre)
        guide += ''.join(_feature_block(card, plan, f, computers, agree, pre) for f in group)
    return guide


def _topics(card, plan, pre):
    entry = card['plans'][plan]
    return (([(entry['admin']['name'], _admin_fields(entry['admin'], pre))] if entry.get('admin') else [])
            + [(card['features'][f]['name'], _feature_fields(card, plan, f, pre)) for f in ORDER])


def render(code, record, cards, today, out_dir):
    """One setup plan for the business. With one card the box ids carry no card name; with several, every id does."""
    cards = cards if isinstance(cards, list) else [cards]
    prof = profile(record)
    pairs = check_match(prof, cards)
    multi = len(pairs) > 1
    short = lambda card: card['provider'].split()[0]
    pre = lambda card: f'{card["card"]}-' if multi else ''
    name = _value(record, 'business.name') or 'Business name not recorded'
    warnings = []
    for card, svc in pairs:
        plan, entry, lead = svc['plan'], card['plans'][svc['plan']], f'{short(card)}: ' if multi else ''
        if today > datetime.date.fromisoformat(card['recheck_by']):
            warnings.append(f'{f"The {short(card)} card" if multi else "This card"} was due for a recheck on {_date(card["recheck_by"])}. Check the provider\'s help pages before using these steps.')
        if svc['account_type'] and entry.get('account_types') and svc['account_type'] not in entry['account_types']:
            warnings.append(f'{lead}The record says the account is {svc["account_type"]}, but the {plan} plan is for {" or ".join(entry["account_types"])} accounts. Check the account before setting anything up.')
        if not entry.get('account_types'):
            warnings.append(f'{lead}Which account types the {plan} plan covers has not been checked.')
    warn = ''.join(f'<p class="warn">{_e(w)}</p>' for w in warnings)

    shown = lambda v: ', '.join(v) if isinstance(v, list) else v
    loose = [s['provider'] for s in prof['services'] if s['provider'] not in [c['provider'] for c in cards]]
    if multi:
        glance = _rows([('AI services', ', '.join(s['provider'] for s in prof['services'])), ('Where it is used', shown(prof['devices']))])
        glance_fields = []
        for card, svc in pairs:
            box = [(f'{pre(card)}glance-0', f'Who uses {short(card)}, and on which computer (for example a Mac laptop or a Windows PC)', []),
                   (f'{pre(card)}glance-1', f'{short(card)} plan name shown in your AI Settings', []),
                   (f'{pre(card)}glance-2', f'{short(card)} date you checked', 'date')]
            glance_fields += box
            glance += (f'<h3>{_e(card["provider"])}</h3>'
                       + _rows([('Plan', svc['plan']), ('Whose account', svc['account_type']), ('Who can change settings', svc['settings_control'])])
                       + PLAN_CHECK + _write_box(f'{pre(card)}glance', box) + _apps(prof, card['provider']))
    else:
        card, svc = pairs[0]
        glance = _rows([('AI service', card['provider']), ('Plan', svc['plan']), ('Whose account', svc['account_type']), ('Where it is used', shown(prof['devices'])),
                        ('Who can change settings', svc['settings_control'])])
        glance += PLAN_CHECK + _write_box('glance', GLANCE) + _apps(prof, card['provider'])
        glance_fields = GLANCE
    if loose:
        glance += ('<p class="label">Other AI services</p><table>'
                   + ''.join(f'<tr><th>{_e(p)}</th><td>No Clarity Engine card yet. Nothing in this plan sets it up.</td></tr>' for p in loose) + '</table>')

    protect = _protection(record, pairs, pre)
    protect += ('<p class="label">Permissions the owner gave Clarity Engine</p><table>'
                + ''.join(f'<tr><th>{_e(_label(k))}</th><td>{_e(_value(record, k) or "Not answered")}</td></tr>' for k in CONSENT_FIELDS) + '</table>'
                '<p>A blank answer or Discuss first means that use waits.</p>')

    steps = ''.join(_page(code, cards, 'Setup steps for the facilitator', _guide(card, svc, computers_for(prof, card), pre(card), multi)) for card, svc in pairs)

    rule_fields = _fields('rules', [w for _, _, write in RULES for w in write])
    titles = [title for title, _, write in RULES for _ in write]
    found, listed = '', set()
    for card, svc in pairs:
        if multi:
            found += f'<p class="group">{_e(card["provider"])}</p>'
        for n, (topic, fields) in enumerate(_topics(card, svc['plan'], pre(card)), 1):
            rows = ''.join(f'<tr><th>{_e(l)}</th><td data-for="{fid}"></td></tr>' for fid, l, _ in fields if fid not in listed)
            listed.update(fid for fid, _, _ in fields)
            if rows:
                found += f'<h3>{n}. {_e(topic)}</h3><table class="found">{rows}</table>'
    backup_found = [f for card, svc in pairs for f in _backup_fields(card, svc['plan'], pre(card))]
    for topic, fields in [('At a glance', glance_fields)] + ([('Backup and export', backup_found)] if backup_found else []) + [('Business rules', [(fid, f'{t}: {l}', c) for t, (fid, l, c) in zip(titles, rule_fields)])]:
        found += f'<h3>{topic}</h3><table class="found">' + ''.join(f'<tr><th>{_e(l)}</th><td data-for="{fid}"></td></tr>' for fid, l, _ in fields) + '</table>'
    found = ('<p>Only what was typed in is listed here, numbered as in the steps. Print or save this page as a PDF for the owner.</p>'
             '<p data-none>Nothing has been typed in yet. The boxes are in the steps.</p><p data-left hidden></p>'
             + found + '<p><button type="button" onclick="window.print()">Print this page</button></p>')

    rules, start = '', 0
    for r, (title, plain, write) in enumerate(RULES):
        rules += f'<h3>{_e(title)}</h3><p>{_e(plain)}</p>' + _write_box(f'rules{r}', rule_fields[start:start + len(write)])
        start += len(write)
        if r == 0:
            accounts = [f'{short(c)} {s["plan"]}' for c, s in pairs] + [p.split()[0] for p in loose]
            rules += ('<p class="label">Work accounts for the AI policy</p><ul>' + ''.join(f'<li>{_e(a)}</li>' for a in accounts) + '</ul>'
                      '<p>List only accounts that are set up and checked.</p>')
    style = _value(record, 'reply.style')
    rules += '<h3>Account instructions</h3><p>The account instruction text is prepared on the Instruction setup screen of the form. It is not printed here until it has been reviewed.</p>'
    for card, svc in pairs:
        ci = card['plans'][svc['plan']]['features']['custom_instructions']
        rules += f'<p class="label">Fit check{f", {short(card)}" if multi else ""}</p><p>{_e(ci.get("note") or "Limit not recorded.")} Count the whole final text before pasting.</p>'
    rules += f'<p class="label">Reply style chosen</p><p>{_e(style or "Not chosen yet")}</p>'
    for card, svc in pairs:
        if card['plans'][svc['plan']]['features']['custom_instructions']['state'] != 'Available':
            which = f'the {short(card)} {svc["plan"]} plan' if multi else 'this plan'
            rules += f'<p class="state check"><strong>Check before setting up.</strong> Account instructions are not confirmed for {_e(which)}.</p>'
    rules += '<p>Until a line is filled in, treat it as not ready. Anything that depends on it waits.</p>'

    client = '<p>This is what your AI setup covers. Brad goes through each part with you.</p>'
    changes = '<p>One line for each change. A change is only done once someone has checked it worked.</p><table><tr><th>Change</th><th>Proposed</th><th>Approved by and date</th><th>Done</th><th>Checked</th></tr>'
    for card, svc in pairs:
        entry = card['plans'][svc['plan']]
        available = [f for f in ORDER if entry['features'][f]['state'] == 'Available']
        waiting = [f for f in ORDER if f not in available]
        if multi:
            client += f'<h3>{_e(card["provider"])}</h3>'
            changes += f'<tr><th colspan="5">{_e(card["provider"])}</th></tr>'
        client += '<ul>' + ''.join(f'<li><strong>{_e(card["features"][f]["name"])}.</strong> {_e(card["features"][f]["plain"])}</li>' for f in available) + '</ul>'
        if waiting:
            client += '<p>These parts are still being checked for your plan: ' + _e(', '.join(card['features'][f]['name'] for f in waiting)) + '.</p>'
        changes += ''.join(f'<tr><td>{_e(card["features"][f]["name"])}</td><td>Proposed</td><td></td><td></td><td></td></tr>' for f in available)
    client += '<p>Never type passwords, sign-in codes or bank details into the AI.</p>'
    changes += '</table>'

    style = page_style(code, out_dir)
    body = (_doc_head(name) + warn
            + _page(code, cards, 'Your AI at a glance', glance)
            + _page(code, cards, 'What needs protecting', protect)
            + steps
            + _page(code, cards, 'What we found', found)
            + _page(code, cards, 'Business rules this setup uses', rules)
            + _page(code, cards, 'Your setup in short', client)
            + _page(code, cards, 'Change record', changes))
    doc = re.sub(r'<p class="label">([^<]*)</p>', lambda m: f'<p class="label {_kind(m.group(1))}">{m.group(1)}</p>', f'{body}')
    body = doc
    doc = (f'<!doctype html><html lang="en-NZ"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
           f'<title>{_e(code)} AI setup plan</title><style>{style}</style></head><body><main>{body}</main>{SCRIPT.replace("CODE", code)}</body></html>')
    return doc, warnings


def completeness_refusal(record):
    """The refusal text for an unfinished form, listing every open question, or None when documents may be made."""
    c = model.completeness(record)
    if c['stage'] == 'ready':
        return None
    items = c['owner_open'] + c['review_open']
    head = ('The owner has not finished the form' if c['stage'] == 'owner' else "The owner's part is finished but Brad's review is not")
    return (f'{head}, so no setup plan was made. {len(items)} still open:\n'
            + '\n'.join(f'- {i["label"]} ({i["reason"]})' for i in items))


def visible_text(doc):
    """What a reader sees: no style or script blocks, no tags, no attribute text, and Clarity Engine's own name taken out. Used to look for another client's name."""
    text = re.sub(r'(?is)<(style|script)\b.*?</\1>', ' ', doc)
    text = re.sub(r'(?s)<[^>]*>', ' ', text)
    return re.sub(r'(?i)clarity\s+engine', ' ', html.unescape(text))


def build(client_dir, card_path=None, today=None, other_clients=()):
    """Build one client's setup plan into client_dir/outputs/. client_dir is named by the client code and holds record.json.
    other_clients: business names of every other client, which must not appear anywhere in this plan."""
    client_dir = Path(client_dir)
    code = client_dir.name
    if not CODE.match(code):
        raise PackRefused(f'"{code}" is not a client code like CE-DEMO-01. Nothing was built.')
    record = model.validate(json.loads((client_dir / 'record.json').read_text(encoding='utf-8')))
    # Part 2 (D-SETUPPLAN-FORMFIRST-20261110): the discovery report's permission check, then the one completeness rule.
    try:
        record = model.permitted(record)
    except PermissionError as e:
        raise PackRefused(f'{e} Nothing was built.') from None
    still = completeness_refusal(record)
    if still:
        raise PackRefused(still)
    prof = profile(record)
    if card_path is None:
        paths = cards_for([s['provider'] for s in prof['services']])
    else:
        paths = [Path(p) for p in (card_path if isinstance(card_path, (list, tuple)) else [card_path])]
    if not paths:
        first = prof['services'][0]['provider'] if prof['services'] else None
        raise PackRefused(f'There is no platform card for {first or "an unanswered AI service"} yet. Nothing was built.')
    rank = lambda c: model.PROVIDERS.index(c['provider']) if c['provider'] in model.PROVIDERS else len(model.PROVIDERS)
    cards = sorted((load_card(p) for p in paths), key=rank)
    out_dir = client_dir / OUT
    doc, warnings = render(code, record, cards, today or datetime.date.today(), out_dir)
    seen = visible_text(doc).casefold()
    for other in other_clients:
        if other and other.casefold() in seen:
            raise PackRefused('Another client\'s name was found in this setup plan. Nothing was saved.')
    out_dir.mkdir(exist_ok=True)
    path = out_dir / (f'{code}_' + '_'.join(f'{c["card"]}-{c["version"]}' for c in cards) + '_setup-plan.html')
    path.write_text(doc, encoding='utf-8')
    return path, warnings

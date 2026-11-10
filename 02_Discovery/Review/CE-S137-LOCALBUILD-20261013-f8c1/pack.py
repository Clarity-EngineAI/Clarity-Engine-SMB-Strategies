"""Setup plan builder, output 1 of the outputs plan (CE-FORM-SETUPPLAN, D-OUTPUTSPLAN-20261103). Replaces the CE-FORM-PLATFORMS-CHATGPT pack.
Joins one client record with the one platform card that matches its profile, and lists the setup items in a fixed safe order: protection first, apps last.
No model calls, no network, no account changes. A feature marked Not on this plan or Not checked never prints as steps."""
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
PLAN_FIELDS = {'ChatGPT (OpenAI)': 'platform.plan_chatgpt', 'Claude (Anthropic)': 'platform.plan_claude'}
COMPUTERS = ['Mac app', 'Windows app']
APPS = {'ChatGPT (OpenAI)': model.WORK_APPS[:2], 'Claude (Anthropic)': model.WORK_APPS[2:]}
GLANCE = [('glance-0', 'Who uses it, and on which computer', [])]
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
PROTECTION_FIELDS = ['protection.information', 'protection.backup_help', 'protection.signin_help', 'protection.setup', 'people.outside']
CONSENT_FIELDS = ['consent.terms', 'consent.notes', 'consent.recording', 'consent.ai', 'consent.sharing']
OUT = 'outputs'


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
    services = [s for s in _value(record, 'platform.services') or [] if s not in ('None yet', model.UNKNOWN)]
    carded = [s for s in services if s in PLAN_FIELDS]
    if len(carded) > 1:
        raise PackRefused('This record uses more than one AI service. The builder cannot join them yet. Nothing was built.')
    provider = (carded or services or [None])[0]
    plan_field = PLAN_FIELDS.get(provider, 'platform.plan_other')
    k = model.SERVICE_KEYS.get(provider)
    fields = dict(account_type=f'platform.account_{k}' if k else None, devices='platform.devices',
                  settings_control=f'platform.control_{k}' if k else None, seen_date='platform.seen_date')
    out = dict(provider=provider, plan=_value(record, plan_field), plan_field=plan_field)
    for name, key in fields.items():
        out[name] = _value(record, key) if key else None
    out['gaps'] = [_label(key) for key in ['platform.services', plan_field, *filter(None, fields.values())] if _value(record, key) is None]
    out['work_apps'] = _value(record, 'platform.work_apps')
    return out


def app_lines(prof, providers):
    """One line per app that works on the computer or writes code, for the services in use only. Coding tools are recorded, never set up here."""
    known = prof['work_apps'] not in (None, [model.UNKNOWN])
    out = []
    for app in [a for p in providers for a in APPS.get(p, [])]:
        if not known:
            line = 'Not known yet. Find out before setting up.'
        elif app not in prof['work_apps']:
            line = 'Not used. Ask before anyone starts using it.'
        elif '(writes code)' in app:
            line = 'Used. Coding work is set up as its own project, scoped separately.'
        else:
            line = 'Used. See Connected apps, Folders the AI can open and How much it may do without asking, under Protect first.'
        out.append((app, line))
    return out


def check_match(prof, card):
    if prof['provider'] != card['provider']:
        raise PackRefused(f'The record says {prof["provider"] or "no AI service"}, but the card is for {card["provider"]}. Nothing was built.')
    if prof['plan'] not in card['plans']:
        raise PackRefused(f'The record plan "{prof["plan"] or "not answered"}" is not on the {card["provider"]} card. Nothing was built.')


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
    if control == 'The owner':
        return 'The owner.'
    if control in (None, model.UNKNOWN):
        return 'The owner. Who else can change the settings is still to find out.'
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


def _admin_fields(admin):
    return _fields('admin', admin.get('write'))


def _feature_fields(card, plan, name):
    item = card['plans'][plan]['features'][name]
    if item['state'] == 'Not checked':
        record = card['features'][name].get('record', [])
        return _fields(name, record) + [(f'{name}-{len(record)}', 'What you found in the account and on the help page', [])]
    if item['state'] != 'Available':
        return []
    admin = card['plans'][plan].get('admin')
    shared = {label: fid for fid, label, _ in _admin_fields(admin)} if admin else {}
    return _fields(name, item.get('write') or card['features'][name].get('write'), shared)


def _write_box(prefix, fields):
    rows = []
    for n, (fid, label, choices) in enumerate(fields):
        if choices:
            box = (f'<span role="radiogroup" aria-label="{_e(label)}">'
                   + ''.join(f'<label class="pick"><input type="radio" name="{prefix}-{n}" value="{_e(c)}" data-f="{fid}"> {_e(c)}</label>' for c in choices) + '</span>')
        else:
            box = f'<textarea id="{prefix}-{n}" rows="2" data-f="{fid}" aria-label="{_e(label)}"></textarea>'
        rows.append(f'<li><span class="q">{_e(label)}</span>{box}</li>')
    return '<p class="label">Write down this</p><ul class="write">' + ''.join(rows) + '</ul>'


def _feature_block(card, plan, name, computers=(), agree='The owner.'):
    feature, item = card['features'][name], card['plans'][plan]['features'][name]
    fields = _feature_fields(card, plan, name)
    extra = [card['computers'][c] for c in computers if name in card['computers'][c]['features']]
    codes = list(dict.fromkeys(item.get('sources', []) + feature.get('sources', []) + [s for e in extra for s in e['features'][name].get('sources', [])]))
    parts = [f'<h3>{_e(feature["name"])}</h3>', f'<p>{_e(feature["plain"])}</p>']
    note = f' {_e(item["note"])}' if item.get('note') else ''
    if item['state'] == 'Not on this plan':
        parts.append(f'<p class="state off"><strong>Not available on this plan.</strong>{note} Do not set this up. Tell the owner what this plan does not include.</p>')
    elif item['state'] == 'Not checked':
        parts.append(f'<p class="state check"><strong>Check before setting up.</strong>{note} Clarity Engine has not confirmed this for the {_e(plan)} plan. Look in the account and on the help page first, and write down what you find.</p>')
        parts.append(f'<p class="label">Who must agree before it is set up</p><p>{_e(agree)}</p>')
        parts.append(_write_box(name, fields))
    else:
        steps = item.get('steps') or feature['steps']
        parts.append(f'<p class="state on"><strong>Available on this plan.</strong>{note}</p>')
        parts.append(f'<p class="label">Who must agree</p><p>{_e(agree)}</p>')
        parts.append('<p class="label">Ask this</p><p>Does the owner agree to set this up now? Who may change it later?</p>')
        parts.append('<p class="label">Do this</p><ol class="steps">' + ''.join(f'<li><label><input type="checkbox"> <span>{_e(s)}</span></label></li>' for s in steps) + '</ol>')
        for e in extra:
            parts.append(f'<p class="label">On a {_e(e["name"])}</p><ol class="steps">' + ''.join(f'<li>{_e(s)}</li>' for s in e['features'][name]['steps']) + '</ol>')
        if fields:
            parts.append(_write_box(name, fields))
        else:
            parts.append('<p class="label">Write down this</p><p>What it was before, what it is now, who agreed and the date. Use the change record at the end.</p>')
    if codes:
        parts.append(f'<p class="source">Help: {_links(card, codes)}</p>')
    return '<section class="feature">' + ''.join(parts) + '</section>'


def _admin_block(card, admin, agree):
    """Workspace admin for shared-workspace plans such as Claude Team. Comes first because its settings apply to everyone."""
    parts = [f'<h3>{_e(admin["name"])}</h3>', f'<p>{_e(admin["plain"])}</p>',
             f'<p class="label">Who must agree before anything changes</p><p>{_e(agree)}</p>',
             '<p class="label">Ask this</p><p>Who runs the workspace? Who else can change its settings?</p>',
             '<p class="label">Do this</p><ol class="steps">' + ''.join(f'<li><label><input type="checkbox"> <span>{_e(s)}</span></label></li>' for s in admin['steps']) + '</ol>']
    if admin.get('know'):
        parts.append('<p class="label">Good to know</p><ul class="know">' + ''.join(f'<li>{_e(s)}</li>' for s in admin['know']) + '</ul>')
    if admin.get('write'):
        parts.append(_write_box('admin', _admin_fields(admin)))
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


def _page(code, card, title, body):
    stamp = f'{_e(code)} · {_e(card["provider"])} card {_e(card["version"])}, checked {_date(card["checked_on"])}'
    return f'<section class="page"><p class="stamp">Clarity Engine · {stamp}</p><h2>{_e(title)}</h2>{body}</section>'


SCRIPT = """<script>
(function(){var key='ce-plan-CODE',data={};
try{data=JSON.parse(localStorage.getItem(key)||'{}')}catch(e){}
function show(){document.querySelectorAll('[data-for]').forEach(function(td){td.textContent=data[td.dataset.for]||'Not found out yet'})}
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
.source{font-size:.85rem;color:var(--slate)}a{color:var(--tide)}
table{border-collapse:collapse;width:100%;font-size:.9rem}td,th{border:1px solid var(--rule);padding:.4rem;text-align:left;vertical-align:top}
.group{background:#cec8f4;color:var(--ink);padding:.7rem 1rem;margin:2.5rem 0 0;border-left:10px solid var(--ink)}
.feature{counter-increment:f;border:1px solid var(--rule);margin:1.25rem 0;padding:0 0 1rem}
.page{counter-reset:f}
.feature>h3{display:flex;align-items:center;gap:.75rem;margin:0;padding:.9rem 1rem;border-bottom:4px solid #ffd64e;font-size:1.5rem}
.feature>h3::before{content:counter(f);display:inline-flex;align-items:center;justify-content:center;width:2.2rem;height:2.2rem;background:#c5e5cb;color:var(--ink);font:600 1.1rem 'PP Neue Montreal',sans-serif;flex-shrink:0}
.feature:nth-of-type(even)>h3::before{background:#cec8f4}
.feature>*:not(h3){margin-left:1rem;margin-right:1rem}
.feature>h3+p{margin-top:.75rem;color:var(--slate)}
.label{font-weight:600;font-size:.78rem;letter-spacing:.07em;text-transform:uppercase;padding:.4rem .75rem;margin:1.25rem 0 0;background:#cec8f4;color:var(--ink)}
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
textarea{width:100%;font:inherit;padding:.5rem;border:2px solid #cec8f4;background:var(--white);resize:vertical;box-sizing:border-box}
textarea:focus{outline:3px solid var(--ink);border-color:var(--ink)}
.write li{border-bottom:0;padding:.8rem 0}.q{display:block;font-weight:500;margin-bottom:.35rem}
.pick{display:inline-flex;align-items:center;gap:.4rem;margin-right:1.5rem;padding:.4rem .9rem;border:2px solid #cec8f4;cursor:pointer}
.pick:has(input:checked){background:#c5e5cb;border-color:var(--ink)}
.pick input{width:1.2rem;height:1.2rem;accent-color:var(--ink)}
.saved{font-size:.85rem;color:var(--slate)}
.found th{width:45%;background:#cec8f4;color:var(--ink)}.found td:empty,.found td{min-height:2rem}
button{font:500 1rem 'PP Neue Montreal',sans-serif;background:var(--kowhai);border:0;padding:.7rem 1.4rem;min-height:44px;cursor:pointer}
@media print{button{display:none}}
@media print{.steps li{break-inside:avoid}.feature{break-inside:auto}}
@media print{.page{break-before:page;margin-top:0}}"""


def render(code, record, card, today, out_dir):
    prof = profile(record)
    check_match(prof, card)
    plan = prof['plan']
    name = _value(record, 'business.name') or 'Business name not recorded'
    entry = card['plans'][plan]
    warnings = []
    if today > datetime.date.fromisoformat(card['recheck_by']):
        warnings.append(f'This card was due for a recheck on {_date(card["recheck_by"])}. Check the provider\'s help pages before using these steps.')
    if prof['account_type'] and entry.get('account_types') and prof['account_type'] not in entry['account_types']:
        warnings.append(f'The record says the account is {prof["account_type"]}, but the {plan} plan is for {" or ".join(entry["account_types"])} accounts. Check the account before setting anything up.')
    if not entry.get('account_types'):
        warnings.append(f'Which account types the {plan} plan covers has not been checked.')
    if _value(record, 'consent.terms') != 'Yes' or _value(record, 'consent.notes') != 'Yes':
        warnings.append('The owner has not yet agreed the privacy terms and saved notes. Do not act on these answers until they have.')
    warn = ''.join(f'<p class="warn">{_e(w)}</p>' for w in warnings)

    shown = lambda v: ', '.join(v) if isinstance(v, list) else v
    rows = [('AI service', prof['provider']), ('Plan', plan), ('Whose account', prof['account_type']), ('Where it is used', shown(prof['devices'])),
            ('Who can change settings', prof['settings_control']), ('Plan last seen in the account', prof['seen_date'])]
    glance = '<table>' + ''.join(f'<tr><th>{_e(k)}</th><td>{_e(v) if v else "I don\'t know yet"}</td></tr>' for k, v in rows) + '</table>'
    glance += _write_box('glance', GLANCE)
    apps = app_lines(prof, [prof['provider']])
    if apps:
        glance += ('<p class="label">Apps that work on the computer or write code</p><table>'
                   + ''.join(f'<tr><th>{_e(a)}</th><td>{_e(line)}</td></tr>' for a, line in apps) + '</table>')
    if prof['gaps']:
        glance += '<p class="label">Still to find out</p><ul>' + ''.join(f'<li>{_e(g)}</li>' for g in prof['gaps']) + '</ul>'

    protect_rows = [(_label(k), _value(record, k)) for k in PROTECTION_FIELDS]
    protect = ('<p>Read this before changing anything. It says what must stay safe and who can help.</p><table>'
               + ''.join(f'<tr><th>{_e(k)}</th><td>{_e(v) if v else "I don\'t know yet"}</td></tr>' for k, v in protect_rows) + '</table>')
    if any(v is None for _, v in protect_rows):
        protect += '<p class="label">Still to find out</p><ul>' + ''.join(f'<li>{_e(k)}</li>' for k, v in protect_rows if v is None) + '</ul>'
    if _value(record, 'people.outside'):
        protect += '<p>Outside helpers change settings only when the owner agrees.</p>'
    protect += ('<p class="label">Permissions the owner gave Clarity Engine</p><table>'
                + ''.join(f'<tr><th>{_e(_label(k))}</th><td>{_e(_value(record, k) or "Not answered")}</td></tr>' for k in CONSENT_FIELDS) + '</table>'
                '<p>A blank answer or Discuss first means that use waits.</p>')

    agree = who_agrees(prof)
    guide = ('<p>Work through each part with the owner, in this order. Protection comes first and the apps come last. Setting something up needs agreement first. Reviewing this plan does not give permission to change the account.</p>'
             '<p class="saved">Type what you find into the boxes. They stay in this browser only and are gathered under What we found, after the steps. Write any change in the change record at the end.</p>')
    computers = computers_for(prof, card)
    guide += ''.join(f'<p class="state check"><strong>{_e(card["computers"][c]["name"])}.</strong> {_e(card["computers"][c]["not_checked"])}</p>' for c in computers)
    for n, (heading, group) in enumerate(SETUP_ORDER, 1):
        guide += f'<p class="group">{n}. {_e(heading)}</p>'
        if n == 1 and entry.get('admin'):
            guide += _admin_block(card, entry['admin'], agree)
        guide += ''.join(_feature_block(card, plan, f, computers, agree) for f in group)

    topics = ([(entry['admin']['name'], _admin_fields(entry['admin']))] if entry.get('admin') else []) + [(card['features'][f]['name'], _feature_fields(card, plan, f)) for f in ORDER]
    rule_fields = _fields('rules', [w for _, _, write in RULES for w in write])
    titles = [title for title, _, write in RULES for _ in write]
    found, listed = '', set()
    for n, (topic, fields) in enumerate(topics, 1):
        rows = ''.join(f'<tr><th>{_e(l)}</th><td data-for="{fid}">Not found out yet</td></tr>' for fid, l, _ in fields if fid not in listed)
        listed.update(fid for fid, _, _ in fields)
        if rows:
            found += f'<h3>{n}. {_e(topic)}</h3><table class="found">{rows}</table>'
    for topic, fields in [('At a glance', GLANCE), ('Business rules', [(fid, f'{t}: {l}', c) for t, (fid, l, c) in zip(titles, rule_fields)])]:
        found += f'<h3>{topic}</h3><table class="found">' + ''.join(f'<tr><th>{_e(l)}</th><td data-for="{fid}">Not found out yet</td></tr>' for fid, l, _ in fields) + '</table>'
    found = ('<p>Everything written down in the steps and on the at a glance and business rules pages appears here, numbered as in the steps. Print or save this page as a PDF for the owner. A line that says Not found out yet still needs an answer.</p>'
             + found + '<p><button type="button" onclick="window.print()">Print this page</button></p>')

    rules, start = '', 0
    for r, (title, plain, write) in enumerate(RULES):
        rules += f'<h3>{_e(title)}</h3><p>{_e(plain)}</p>' + _write_box(f'rules{r}', rule_fields[start:start + len(write)])
        start += len(write)
        if r == 0:
            account = f'{prof["provider"].split()[0]} {plan}'
            rules += f'<p class="label">Work accounts for the AI policy</p><ul><li>{_e(account)}</li></ul><p>List only accounts that are set up and checked.</p>'
    ci = entry['features']['custom_instructions']
    style = _value(record, 'reply.style')
    rules += ('<h3>Account instructions</h3><p>The account instruction text is prepared on the Instruction setup screen of the form. It is not printed here until it has been reviewed.</p>'
              f'<p class="label">Fit check</p><p>{_e(ci.get("note") or "Limit not recorded.")} Count the whole final text before pasting.</p>'
              f'<p class="label">Reply style chosen</p><p>{_e(style or "Not chosen yet")}</p>')
    if ci['state'] != 'Available':
        rules += '<p class="state check"><strong>Check before setting up.</strong> Account instructions are not confirmed for this plan.</p>'
    rules += '<p>Until a line is filled in, treat it as not ready. Anything that depends on it waits.</p>'

    available = [f for f in ORDER if entry['features'][f]['state'] == 'Available']
    waiting = [f for f in ORDER if f not in available]
    client = '<p>This is what your AI setup covers. Brad goes through each part with you.</p><ul>'
    client += ''.join(f'<li><strong>{_e(card["features"][f]["name"])}.</strong> {_e(card["features"][f]["plain"])}</li>' for f in available) + '</ul>'
    if waiting:
        client += '<p>These parts are still being checked for your plan: ' + _e(', '.join(card['features'][f]['name'] for f in waiting)) + '.</p>'
    client += '<p>Never type passwords, sign-in codes or bank details into the AI.</p>'

    changes = '<p>One line for each change. A change is only done once someone has checked it worked.</p><table><tr><th>Change</th><th>Proposed</th><th>Approved by and date</th><th>Done</th><th>Checked</th></tr>'
    changes += ''.join(f'<tr><td>{_e(card["features"][f]["name"])}</td><td>Proposed</td><td></td><td></td><td></td></tr>' for f in available) + '</table>'

    fonts = os.path.relpath(FONTS, out_dir)
    body = (_doc_head(name) + warn
            + _page(code, card, 'Your AI at a glance', glance)
            + _page(code, card, 'What needs protecting', protect)
            + _page(code, card, 'Setup steps for the facilitator', guide)
            + _page(code, card, 'What we found', found)
            + _page(code, card, 'Business rules this setup uses', rules)
            + _page(code, card, 'Your setup in short', client)
            + _page(code, card, 'Change record', changes))
    doc = re.sub(r'<p class="label">([^<]*)</p>', lambda m: f'<p class="label {_kind(m.group(1))}">{m.group(1)}</p>', f'{body}')
    body = doc
    doc = (f'<!doctype html><html lang="en-NZ"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
           f'<title>{_e(code)} AI setup plan</title><style>{STYLE.replace("FONTS", fonts)}</style></head><body><main>{body}</main>{SCRIPT.replace("CODE", code)}</body></html>')
    return doc, warnings


def build(client_dir, card_path=None, today=None, other_clients=()):
    """Build one client's setup plan into client_dir/outputs/. client_dir is named by the client code and holds record.json.
    other_clients: business names of every other client, which must not appear anywhere in this plan."""
    client_dir = Path(client_dir)
    code = client_dir.name
    if not CODE.match(code):
        raise PackRefused(f'"{code}" is not a client code like CE-DEMO-01. Nothing was built.')
    record = model.validate(json.loads((client_dir / 'record.json').read_text(encoding='utf-8')))
    prof = profile(record)
    card_path = Path(card_path) if card_path else card_for(prof['provider'])
    if card_path is None:
        raise PackRefused(f'There is no platform card for {prof["provider"] or "an unanswered AI service"} yet. Nothing was built.')
    card = load_card(card_path)
    out_dir = client_dir / OUT
    doc, warnings = render(code, record, card, today or datetime.date.today(), out_dir)
    for other in other_clients:
        if other and other.casefold() in doc.casefold():
            raise PackRefused('Another client\'s name was found in this setup plan. Nothing was saved.')
    out_dir.mkdir(exist_ok=True)
    path = out_dir / f'{code}_{card["card"]}-{card["version"]}_setup-plan.html'
    path.write_text(doc, encoding='utf-8')
    return path, warnings

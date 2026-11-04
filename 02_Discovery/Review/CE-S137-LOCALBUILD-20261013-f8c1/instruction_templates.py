"""Bounded local instruction text assembly. No model calls or expression evaluation."""
import copy
import hashlib
import json
from pathlib import Path
import re

LIBRARY = Path(__file__).resolve().parents[3]
TEMPLATE_DIR = LIBRARY / '05_Instruction_Generators/Review/CE-S232-TEMPLATES-20261023-c9e5'
TEMPLATES = {
    'overall': ('OVERALL_INSTRUCTIONS_v0.1_Review.txt', '120f4f48b14a0f9227c563f56cbd2b9545f7658fa861efc93b3da3b5b44e3899'),
    'project': ('PROJECT_INSTRUCTIONS_v0.1_Review.txt', 'b0dfe35cdc659d1312b491f46b289e8ac36103b0b204b368775f7b21dbd83287'),
}
MAP_PATH = LIBRARY / '00_Governance/Reviews/CE-S232-INSTRUCTION-TEMPLATES-20261023-c9e5/FORM_FIELD_MAP_v0.1_Review.json'
MAP_HASH = 'dde213d8b9362597d89e52a0785f591d2d4f5e7c7d22aeecf8988804a377cd69'
STATES = ['unanswered', 'answered', 'unknown', 'declined', 'deferred', 'conflict']
TOKEN = re.compile(r'\{\{([a-z_]+\.[a-z_]+)\}\}')
LABELS = ['Business name', 'What the business does', 'Existing tools', 'Language', 'Units', 'Tone', 'Presentation', 'Explanation level', 'Project name', 'Project purpose', 'Included work', 'Excluded work', 'Readers and users', 'Regular tasks', 'Output and checks', 'Accepted voice', 'Permitted sources', 'Protected information', 'People and authority', 'Knowledge record and saving', 'Progress and upkeep']


def checked_bytes(path, expected):
    data = path.read_bytes()
    if hashlib.sha256(data).hexdigest() != expected:
        raise PermissionError('The accepted instruction files have changed. Ask Clarity Engine to check the version before continuing.')
    return data


def specs():
    rows = json.loads(checked_bytes(MAP_PATH, MAP_HASH))['fields']
    return {row['placeholder'][2:-2]: dict(row, label=label) for row, label in zip(rows, LABELS)}


def fingerprint(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, ensure_ascii=False, separators=(',', ':')).encode()).hexdigest()


def blank():
    return dict(version=1, target=dict(tool_id='', account_id='', account_label='', user='', project=''),
                bindings={}, preparation={}, review={})


def _text(value, limit=12000):
    if not isinstance(value, str) or len(value) > limit:
        raise ValueError('An instruction detail is missing or too long.')
    return value


def _object(value, keys):
    if not isinstance(value, dict) or set(value) - set(keys):
        raise ValueError('The instruction setup contains unsupported details.')
    return value


def _stamp(value, review=False):
    _object(value, ['fingerprint', 'keys', 'checks'] if review else ['fingerprint', 'by', 'evidence'])
    if not value:
        return {}
    stamp = _text(value.get('fingerprint', ''), 64)
    if not re.fullmatch('[a-f0-9]{64}', stamp):
        raise ValueError('The instruction check reference is invalid.')
    if review:
        keys = value.get('keys')
        if not isinstance(keys, list) or len(keys) > 21 or any(not isinstance(k, str) or k not in specs() for k in keys) or len(set(keys)) != len(keys):
            raise ValueError('Choose listed instruction details for review.')
        checks=value.get('checks',{})
        if not isinstance(checks,dict) or set(checks)-set(keys) or any(not isinstance(h,str) or not re.fullmatch('[a-f0-9]{64}',h) for h in checks.values()):
            raise ValueError('An instruction detail check is invalid.')
        return dict(fingerprint=stamp, keys=keys, checks=checks)
    return dict(fingerprint=stamp, by=_text(value.get('by', ''), 160), evidence=_text(value.get('evidence', ''), 2000))


def validate(value, record):
    _object(value, ['version', 'target', 'bindings', 'preparation', 'review'])
    if type(value.get('version')) is not int or value['version'] != 1:
        raise ValueError('This instruction setup version is unsupported.')
    out = blank(); target = _object(value.get('target'), out['target'])
    out['target'] = {k: _text(target.get(k, ''), 160) for k in out['target']}
    selected = next((t for t in record['tools'] if t['id'] == target.get('tool_id')), None)
    if target.get('tool_id') and not selected:
        raise ValueError('Choose a tool in this business record.')
    if target.get('account_id') and (not selected or not any(a['id'] == target['account_id'] for a in selected.get('accounts', []))):
        raise ValueError('Choose an account for the selected tool in this business record.')
    bindings = value.get('bindings', {})
    if not isinstance(bindings, dict) or set(bindings) - set(specs()):
        raise ValueError('Choose listed instruction details.')
    allowed = catalog(record)
    for key, item in bindings.items():
        _object(item, ['state', 'value', 'sources'])
        state = item.get('state', 'unanswered')
        if state not in STATES:
            raise ValueError('An instruction answer state is invalid.')
        refs = item.get('sources', [])
        if not isinstance(refs, list) or len(refs) > 20 or any(not isinstance(r, str) or r not in allowed[key] for r in refs) or len(set(refs)) != len(refs):
            raise ValueError('An instruction source is outside this detail or business record.')
        out['bindings'][key] = dict(state=state, value=_text(item.get('value', '')), sources=refs)
    out['preparation'] = _stamp(value.get('preparation', {}))
    out['review'] = _stamp(value.get('review', {}), review=True)
    return out


def catalog(record):
    """Only fixed source candidates in this record; no file/URL dereferencing."""
    result = {}
    labels = record.get('field_labels', {})
    for key, spec in specs().items():
        candidates = {}
        if spec['status'] != 'direct_existing_field':
            candidates['setup'] = dict(label='Confirmed for this account or project', state='answered', value='')
        for source in spec['source_candidates']:
            if source.startswith('answers.'):
                aid = source[len('answers.'):]
                a = record['answers'].get(aid, {})
                v = a.get('value', '')
                if isinstance(v, list): v = ', '.join(v)
                candidates['answer:' + aid] = dict(label=labels.get(aid, aid), state=a.get('state', 'unanswered'), value=v)
            else:
                collection = source.split('[')[0]
                if collection not in ['tools', 'people', 'materials', 'workflows', 'improvements']:
                    continue
                for item in record[collection]:
                    # Tools here are names only. Listing one does not grant access.
                    v = item['name'] if source == 'tools[].name' else json.dumps(item, ensure_ascii=False, sort_keys=True)
                    candidates[collection + ':' + item['id']] = dict(label=item.get('name') or item.get('title') or item['id'], state='answered', value=v)
        result[key] = candidates
    return result


def source_snapshot(record, setup, terms):
    return fingerprint(dict(target=setup['target'], bindings=setup['bindings'], sources=catalog(record),
                            templates={k: h for k, (_, h) in TEMPLATES.items()}, terms=terms))


def preparation_snapshot(record, setup, terms):
    return fingerprint(dict(target=setup['target'], terms=terms,
                            choices={k: v for k, v in record['answers'].items() if k.startswith('consent.')},
                            purpose='local_instruction_preparation'))


def binding_snapshot(key, setup, sources, terms):
    binding=setup['bindings'].get(key,{})
    selected={ref:sources[key].get(ref) for ref in binding.get('sources',[])}
    return fingerprint(dict(target=setup['target'],binding=binding,sources=selected,terms=terms,
                            templates={k:h for k,(_,h) in TEMPLATES.items()}))


def target_gaps(record, setup):
    target = setup['target']; gaps = []
    for key, label in [('user', 'Account user'), ('project', 'Project name')]:
        if not target[key].strip(): gaps.append(label)
    if not target['tool_id'] and not target['account_label'].strip(): gaps.append('Tool or account label')
    tool = next((t for t in record['tools'] if t['id'] == target['tool_id']), None)
    if tool and tool.get('accounts') and not target['account_id']: gaps.append('Account selection')
    if not target['account_id'] and not target['account_label'].strip(): gaps.append('Account label')
    return list(dict.fromkeys(gaps))


def eligible(key, binding, candidates, setup):
    if not binding: return 'Missing answer'
    if binding['state'] != 'answered': return dict(unknown="I don't know yet", declined='Prefer not to answer', deferred='Left for later', conflict='Conflicting answers', unanswered='Unanswered')[binding['state']]
    if not binding['value'].strip(): return 'Blank answer'
    if not binding['sources']: return 'Choose or confirm a source'
    for ref in binding['sources']:
        source = candidates.get(ref)
        if not source or source['state'] != 'answered' or ref != 'setup' and not source['value'].strip():
            return 'Source needs checking'
    if key in ['business.name', 'business.work']:
        expected = candidates.get('answer:' + key, {})
        if binding['value'] != expected.get('value'): return 'Use the current checked business answer'
    if key == 'project.name' and binding['value'] != setup['target']['project']:
        return 'Project name differs from the selected target'
    return ''


def inspect(record, setup, terms):
    sources = catalog(record); snap = source_snapshot(record, setup, terms)
    review = setup['review']; current = review.get('fingerprint') == snap
    rows = []
    for key, spec in specs().items():
        binding = setup['bindings'].get(key)
        reason = eligible(key, binding, sources[key], setup)
        checked=review.get('checks',{}).get(key)==binding_snapshot(key,setup,sources,terms) if review.get('checks') else current
        if not reason and (not checked or key not in review.get('keys', [])):
            reason = 'Needs current review' if not review else 'Review has changed or is incomplete'
        rows.append(dict(key=key, label=spec['label'], rule=spec['binding_rule'], sources=sources[key], reason=reason))
    return dict(snapshot=snap, rows=rows, target_gaps=target_gaps(record, setup), review_current=current)


def assemble(record, setup, terms):
    status = inspect(record, setup, terms)
    values = {r['key']: setup['bindings'][r['key']]['value'] for r in status['rows'] if not r['reason']}
    unresolved = [dict(key=r['key'], label=r['label'], reason=r['reason']) for r in status['rows'] if r['reason']]
    texts = {}
    for kind, (filename, expected) in TEMPLATES.items():
        original = checked_bytes(TEMPLATE_DIR / filename, expected).decode('utf-8')
        texts[kind] = TOKEN.sub(lambda match: values.get(match[1], match[0]), original)
    extra_markers = any('{{' in v or '}}' in v for v in values.values())
    return dict(**status, texts=texts, unresolved=unresolved, extra_markers=extra_markers,
                complete=not unresolved and not status['target_gaps'] and not extra_markers,
                client_use='Held pending account checks and client acceptance',
                template_hashes={k: h for k, (_, h) in TEMPLATES.items()})

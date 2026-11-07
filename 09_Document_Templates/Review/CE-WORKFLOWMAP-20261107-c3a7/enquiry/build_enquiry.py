"""Draw three workflow diagram options for Sam's enquiry to booking workflow.

7 November 2026, 1:55 PM NZDT. Review mock-up only, not a form feature.
Reads record_enquiry.json (form format ce-managed-1, checked with the form's own
model.validate) and ai_fit_enquiry.json (ratings; the form has no rating field).
Every word inside the diagrams comes from those two files, except the fixed
structural words in WORDS.
Style: Clarity Engine document style (D-DOCSTYLE-MASTER-20261107), values copied
from the AI policy benchmark.
Run from this folder: python3 build_enquiry.py
"""
import json
import math
import sys
from html import escape
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
sys.path.insert(0, str(ROOT / '02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1'))
import model  # noqa: E402

RECORD = model.validate(json.loads((HERE / 'record_enquiry.json').read_text()))
FIT = json.loads((HERE / 'ai_fit_enquiry.json').read_text())

INK, SLATE, RULE, WHITE = '#051C1F', '#445D60', '#D0D9DD', '#FFFFFF'
MINT, LILAC, YELLOW, GREY = '#c5e5cb', '#cec8f4', '#ffd64e', '#ebe9ef'
TIDE, LEAF = '#005860', '#276438'
RATINGS = {
    'good': ('Good fit', 'AI drafts, a person checks quickly.'),
    'checks': ('Fit with checks', 'AI drafts, a named person checks facts, money and promises.'),
    'human': ('Keep it human', 'Judgement, money and promises stay with people.'),
    'software': ('Use your software', 'Software you already pay for does this.'),
}
CHIP_COLOURS = {'good': LEAF, 'checks': TIDE, 'human': INK, 'software': SLATE}
WORDS = {'outside': 'Outside the business', 'finish': 'Finish', 'who': 'Who', 'uses': 'Uses',
         'gives': 'Gives', 'only_if': 'Only if', 'next': 'Next step', 'message': 'Something passes on'}
LOGO = '../../../../01_Brand_System/Current/LOGO_BRAND_KIT/MASTER_FILES/svg/ce-lockup-black.svg'

wf = RECORD['workflows'][0]
business = RECORD['answers']['business.name']['value']
people = {p['id']: p for p in RECORD['people']}
tools = {t['id']: t for t in RECORD['tools']}
mats = {m['id']: m for m in RECORD['materials']}
tasks = wf['tasks']
task = {t['id']: t for t in tasks}
order = {t['id']: i for i, t in enumerate(tasks)}
number = {t['id']: i + 2 for i, t in enumerate(tasks)}
assert not any(c['to'] == tasks[0]['id'] for c in wf['connections']), 'tasks must be listed in flow order'

gate = next(t for t in tasks if t['approval']['who'])
approval = gate['approval']
outside = next(h['recipient'] for t in tasks for h in t['handovers'] if h['recipient'] not in people)
outside_gets = next(h['receives'] for h in gate['handovers'] if h['recipient'] == outside)
created = {m['material'] for t in tasks for m in t['material_links'] if m['action'] == 'creates'}
first_uses = [m for m in tasks[0]['material_links'] if m['action'] == 'uses' and m['material'] not in created]
external, inside_rule = first_uses[0], first_uses[1]


def performer(t):
    c = t['contributions'][0]
    return people[c['person']]['name'] if c['person'] else tools[c['tool']]['name']


def partners(t):
    lead = t['contributions'][0]
    skip = '' if lead['person'] else lead['tool']
    return list(dict.fromkeys(tools[c['tool']]['name'] for c in t['contributions'] if c['tool'] and c['tool'] != skip))


def made(t):
    return next((mats[m['material']]['name'] for m in t['material_links'] if m['action'] == 'creates'), '')


def sentence(text):
    text = text.strip()
    return text if text.endswith('.') else text + '.'


def lower_first(text):
    names = {p['name'] for p in people.values()} | {outside}
    return text if text.split()[0].rstrip("'s") in names or text.split()[0] in names else text[:1].lower() + text[1:]


channel = tools[gate['contributions'][0]['tool']]['name']
send_words = f"{approval['who']} {approval['action'].lower()}"
agree_words = f"{approval['who']} must agree"

# One list of flows feeds all three options: (from, to, label, style).
FLOWS = [('start', tasks[0]['id'], mats[external['material']]['name'], 'next')]
for c in wf['connections']:
    if c['kind'] == 'finished':
        FLOWS.append((c['from'], 'end', send_words, 'gate'))
    elif c['kind'] == 'conditional':
        FLOWS.append((c['from'], c['to'], c['condition'], 'only'))
    else:
        FLOWS.append((c['from'], c['to'], made(task[c['from']]), 'next'))


def g4(value):
    return int(math.ceil(value / 4) * 4)


def text_w(s, size):
    return len(s) * size * 0.53


def caps_w(s, size=11):
    return len(s) * size * 0.74


def wrap(text, size, width):
    limit = max(1, int(width / (size * 0.53)))
    lines, line = [], ''
    for word in text.split():
        if line and len(line) + 1 + len(word) > limit:
            lines.append(line)
            line = word
        else:
            line = f'{line} {word}'.strip()
    return lines + [line] if line else lines


def tx(x, y, s, cls, anchor='start', fill=''):
    a = '' if anchor == 'start' else f' text-anchor="{anchor}"'
    f = f' fill="{fill}"' if fill else ''
    return f'<text x="{x:g}" y="{y:g}" class="{cls}"{a}{f}>{escape(s)}</text>'


def rect(x, y, w, h, fill=WHITE, stroke='', sw=1, dash=''):
    s = f' stroke="{stroke}" stroke-width="{sw}"' if stroke else ''
    d = f' stroke-dasharray="{dash}"' if dash else ''
    return f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" fill="{fill}"{s}{d}/>'


def defs(p):
    return (f'<defs><marker id="{p}-arr" viewBox="0 0 10 8" markerWidth="10" markerHeight="8" refX="10" refY="4" orient="auto" markerUnits="userSpaceOnUse">'
            f'<path d="M0 0 L10 4 L0 8 Z" fill="{INK}"/></marker>'
            f'<marker id="{p}-arr-gate" viewBox="0 0 12 10" markerWidth="12" markerHeight="10" refX="12" refY="5" orient="auto" markerUnits="userSpaceOnUse">'
            f'<path d="M0 0 L12 5 L0 10 Z" fill="{INK}"/></marker></defs>')


def arrow(d, p, style):
    if style == 'gate':
        return f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="2" marker-end="url(#{p}-arr-gate)"/>'
    dash = ' stroke-dasharray="5 4"' if style == 'only' else ''
    return f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="1.2"{dash} marker-end="url(#{p}-arr)"/>'


def label(s, x, y, anchor='middle'):
    """Masked caps label; y is the text baseline. The mask runs from y - 13 to y + 5."""
    s = s.upper()
    w = g4(caps_w(s) + 12)
    left = {'middle': x - w / 2, 'start': x - 6, 'end': x - w + 6}[anchor]
    return rect(left, y - 13, w, 18) + tx(x, y, s, 'arrow-label', anchor)


def tile(n, x, y):
    return rect(x, y, 28, 28, MINT if n % 2 else LILAC) + tx(x + 14, y + 19, str(n), 'tile-no', 'middle')


def shape(kind, cx, cy):
    r, colour = 4.5, CHIP_COLOURS.get(kind, SLATE)
    if kind == 'good':
        return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{colour}" stroke="{colour}" stroke-width="1.2"/>'
    if kind == 'checks':
        return (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{WHITE}" stroke="{colour}" stroke-width="1.2"/>'
                f'<path d="M{cx} {cy - r} A{r} {r} 0 0 0 {cx} {cy + r} Z" fill="{colour}"/>')
    if kind == 'human':
        return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{WHITE}" stroke="{colour}" stroke-width="1.2"/>'
    if kind == 'software':
        return f'<rect x="{cx - 4.5}" y="{cy - 4.5}" width="9" height="9" fill="{WHITE}" stroke="{colour}" stroke-width="1.2"/>'
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{colour}" stroke-dasharray="2 2"/>'


def rating(tid):
    return FIT['ratings'].get(tid, {}).get('rating', '')


def chip(kind, x, y):
    name = RATINGS[kind][0] if kind in RATINGS else 'Not rated yet'
    colour = CHIP_COLOURS.get(kind, SLATE)
    w = g4(text_w(name, 11) * 1.05 + 30)
    return rect(x, y, w, 22, WHITE, colour, 1.5) + shape(kind, x + 11, y + 11) + tx(x + 21, y + 15, name, 'chip', fill=colour)


def band(x, y, w, extra=''):
    out = rect(x, y, w, 30, GREY) + tx(x + 10, y + 20, agree_words.upper(), 'band')
    if extra:
        out += tx(x + 10 + caps_w(agree_words) + 10, y + 20, extra, 'band-sub')
    return out


def gate_box(x, y, w, h):
    return rect(x + 1, y + 1, w - 2, h - 2, WHITE, INK, 2)


def legend(p, y, width, items):
    parts = [f'<line x1="16" y1="{y}" x2="{width - 16}" y2="{y}" stroke="{RULE}"/>']
    x = 16
    for kind, words in items:
        ly = y + 28
        if kind == 'box':
            parts.append(rect(x + 1, ly - 9, 34, 18, GREY, INK, 2))
        elif kind == 'frame':
            parts.append(rect(x, ly - 9, 36, 18, WHITE, RULE, 1))
        else:
            parts.append(arrow(f'M{x} {ly} H{x + 36}', p, kind))
        parts.append(tx(x + 46, ly + 4, words, 'legend'))
        x += 46 + g4(text_w(words, 12)) + 40
    return parts


# Option 1: swimlane. Rows are who does the step; columns run left to right in time.
def swimlane(p):
    LABEL_W, COL_W, NODE_W, TOP, BOT, NODE_H, BAND, PAD = 168, 216, 176, 48, 32, 152, 30, 16
    lanes = [outside]
    for t in tasks:
        if performer(t) not in lanes:
            lanes.append(performer(t))
    items = ['start'] + [t['id'] for t in tasks] + ['end']
    lane = {'start': 0, 'end': 0, **{t['id']: lanes.index(performer(t)) for t in tasks}}
    col, occupied, prev = {}, {}, None
    for it in items:
        ln = lane[it]
        if prev is None:
            c = 0
        else:
            pc, pl = col[prev], lane[prev]
            here = occupied.get(pc, set())
            between = set(range(min(pl, ln) + 1, max(pl, ln)))
            c = pc if ln != pl and ln not in here and not (between & here) else pc + 1
        col[it] = c
        occupied.setdefault(c, set()).add(ln)
        prev = it
    width = LABEL_W + (max(col.values()) + 1) * COL_W + 24
    h_of = lambda it: NODE_H + (BAND if it == gate['id'] else 0)
    lane_h = [TOP + max(h_of(it) for it in items if lane[it] == ln) + BOT for ln in range(len(lanes))]
    lane_top = [PAD + sum(lane_h[:ln]) for ln in range(len(lanes))]
    bottom = lane_top[-1] + lane_h[-1]
    box = {it: (LABEL_W + col[it] * COL_W + (COL_W - NODE_W) // 2, lane_top[lane[it]] + TOP, NODE_W, h_of(it)) for it in items}

    routes = []
    for a, b, words, style in FLOWS:
        if lane[a] == lane[b] and col[b] == col[a] + 1:
            routes.append((a, b, words, style, 'flat', 'right', 'left'))
        elif lane[a] == lane[b]:
            routes.append((a, b, words, style, 'skip', 'top', 'top'))
        elif col[a] == col[b]:
            down = lane[b] > lane[a]
            routes.append((a, b, words, style, 'drop', 'bottom' if down else 'top', 'top' if down else 'bottom'))
        else:
            routes.append((a, b, words, style, 'elbow', 'right', 'top' if lane[b] > lane[a] else 'bottom'))
    ends = {}
    for k, (a, b, *_rest, sa, sb) in enumerate(routes):
        ends.setdefault((a, sa), []).append((box[b][0], k, 'a'))
        ends.setdefault((b, sb), []).append((box[a][0], k, 'b'))
    port = {}
    for (it, side), group in ends.items():
        x, y, w, h = box[it]
        group.sort()
        for n, (_, k, end) in enumerate(group, 1):
            if side in ('top', 'bottom'):
                port[k, end] = (round((x + w * n / (len(group) + 1)) / 4) * 4, y if side == 'top' else y + h)
            else:
                port[k, end] = (x if side == 'left' else x + w, y + NODE_H // 2)
    parts = [defs(p), rect(0, 0, width, bottom + 72)]
    for ln, name in enumerate(lanes):
        y0 = lane_top[ln]
        parts.append(f'<line x1="0" y1="{y0}" x2="{width}" y2="{y0}" stroke="{RULE}"/>')
        if name == outside:
            sub = WORDS['outside']
        elif any(p_['name'] == name for p_ in people.values()):
            sub = next(p_['role'] for p_ in people.values() if p_['name'] == name)
        else:
            sub = next(t['business_use'] for t in tools.values() if t['name'] == name)
        lines = wrap(sub, 12, LABEL_W - 40)
        ty = y0 + lane_h[ln] / 2 - 8 * len(lines)
        parts.append(tx(16, ty, name.upper(), 'lane'))
        for k, line in enumerate(lines):
            parts.append(tx(16, ty + 20 + k * 16, line, 'sub'))
    parts.append(f'<line x1="0" y1="{bottom}" x2="{width}" y2="{bottom}" stroke="{RULE}"/>')
    parts.append(f'<line x1="{LABEL_W - 12}" y1="{PAD}" x2="{LABEL_W - 12}" y2="{bottom}" stroke="{RULE}"/>')

    labels = []
    for k, (a, b, words, style, kind, sa, sb) in enumerate(routes):
        (x1, y1), (x2, y2) = port[k, 'a'], port[k, 'b']
        if kind == 'flat':
            parts.append(arrow(f'M{x1} {y1} H{x2}', p, style))
        elif kind == 'skip':
            yt = lane_top[lane[a]] + 24
            parts.append(arrow(f'M{x1} {y1} V{yt + 8} Q{x1} {yt} {x1 + 8} {yt} H{x2 - 8} Q{x2} {yt} {x2} {yt + 8} V{y2}', p, style))
            labels.append(label(words, (x1 + x2) / 2, yt - 13))
        elif kind == 'drop':
            parts.append(arrow(f'M{x2} {y1} V{y2}', p, style))
            labels.append(label(words, x2 + 14, (y1 + y2) / 2 + 4, 'start'))
        else:
            turn = 8 if y2 > y1 else -8
            parts.append(arrow(f'M{x1} {y1} H{x2 - 8} Q{x2} {y1} {x2} {y1 + turn} V{y2}', p, style))
            labels.append(label(words, x2 - 14, (y1 + y2) / 2 + 4, 'end'))

    for it in items:
        x, y, w, h = box[it]
        if it == gate['id']:
            parts.append(gate_box(x, y, w, h))
            parts.append(band(x + 2, y + 2, w - 4))
            y += BAND
        else:
            parts.append(rect(x, y, w, h, WHITE, RULE))
        if it == 'end':
            parts.append(tx(x + 12, y + 28, WORDS['finish'].upper(), 'field'))
            for k, line in enumerate(wrap(wf['finish'], 16, w - 24)):
                parts.append(tx(x + 12, y + 56 + k * 20, line, 'name'))
            continue
        name = wf['start'] if it == 'start' else task[it]['name']
        sub = [external['purpose']] if it == 'start' else ([f"{WORDS['uses']} {', '.join(partners(task[it]))}"] if partners(task[it]) else [])
        names = wrap(name, 16, w - 24)
        subs = [line for s in sub for line in wrap(s, 12, w - 24)]
        assert len(names) <= 2, name
        parts.append(tile(1 if it == 'start' else number[it], x + 12, y + 12))
        for k, line in enumerate(names):
            parts.append(tx(x + 12, y + 66 + k * 20, line, 'name'))
        sy = y + 66 + 20 * (len(names) - 1) + 22
        for k, line in enumerate(subs):
            parts.append(tx(x + 12, sy + k * 16, line, 'sub'))
        if it != 'start':
            assert sy + 16 * (len(subs) - 1) < y + NODE_H - 34 - 6, name
            parts.append(chip(rating(it), x + 12, y + NODE_H - 34))
    parts += labels
    parts += legend(p, bottom + 20, width, [('next', WORDS['next']), ('only', WORDS['only_if']), ('gate', send_words), ('box', agree_words)])
    return width, bottom + 72, parts


# Option 2: step cards. What one step hands to the next rides on the arc above.
def cards(p):
    PAD, CARD_W, GAP, ARC, BAND, END_W, END_H = 16, 160, 24, 88, 30, 136, 152
    items = ['start'] + [t['id'] for t in tasks]
    idx = {it: i for i, it in enumerate(items)}
    x_of = lambda i: PAD + i * (CARD_W + GAP)
    end_x = x_of(len(items))
    width = end_x + END_W + PAD

    def fields(it):
        if it == 'start':
            return [(WORDS['who'], outside), (WORDS['gives'], f"{mats[external['material']]['name']}. {sentence(external['purpose'])}")]
        t = task[it]
        out = [(WORDS['who'], performer(t))]
        if partners(t):
            out.append((WORDS['uses'], ', '.join(partners(t))))
        return out + [(WORDS['gives'], sentence(t['outputs']))]

    def layout(it):
        name = wf['start'] if it == 'start' else task[it]['name']
        names = wrap(name, 16, CARD_W - 24)
        rows, fy = [], 66 + 20 * (len(names) - 1) + 32
        for head, value in fields(it):
            lines = wrap(value, 12, CARD_W - 24)
            rows.append((fy, head, lines))
            fy += 18 + 16 * len(lines) + 14
        return names, rows, fy

    card_h = g4(max(layout(it)[2] for it in items) + 34)
    track = ARC + card_h + 28
    parts = [defs(p), rect(0, 0, width, track + 100)]
    labels = []
    for a, b, words, style in FLOWS:
        if b == 'end':
            x1, x2 = x_of(idx[a]) + CARD_W / 2, end_x + END_W / 2
        elif idx[b] - idx[a] == 1:
            x1, x2 = x_of(idx[a]) + CARD_W / 2, x_of(idx[b]) + CARD_W / 2
        else:
            assert gate['id'] not in (a, b)
            x1, x2, yb = x_of(idx[a]) + CARD_W / 2, x_of(idx[b]) + CARD_W / 2, ARC + card_h
            parts.append(arrow(f'M{x1} {yb} V{track - 8} Q{x1} {track} {x1 + 8} {track} H{x2 - 8} Q{x2} {track} {x2} {track - 8} V{yb}', p, style))
            labels.append(label(words, (x1 + x2) / 2, track + 21))
            continue
        parts.append(arrow(f'M{x1} {ARC} C{x1} 0 {x2} 0 {x2} {ARC}', p, style))
        parts.append(tx((x1 + x2) / 2, 62, words.upper(), 'arrow-label', 'middle'))

    for it in items:
        x, y = x_of(idx[it]), ARC
        h = card_h + (BAND if it == gate['id'] else 0)
        if it == gate['id']:
            parts.append(gate_box(x, y, CARD_W, h))
            parts.append(band(x + 2, y + 2, CARD_W - 4))
            y += BAND
        else:
            parts.append(rect(x, y, CARD_W, h, WHITE, RULE))
        names, rows, fy = layout(it)
        parts.append(tile(1 if it == 'start' else number[it], x + 12, y + 12))
        for k, line in enumerate(names):
            parts.append(tx(x + 12, y + 66 + k * 20, line, 'name'))
        for ry, head, lines in rows:
            parts.append(tx(x + 12, y + ry, head.upper(), 'field'))
            for k, line in enumerate(lines):
                parts.append(tx(x + 12, y + ry + 18 + k * 16, line, 'value'))
        if it != 'start':
            parts.append(chip(rating(it), x + 12, y + card_h - 34))
    parts.append(rect(end_x, ARC, END_W, END_H, WHITE, RULE))
    parts.append(tx(end_x + 12, ARC + 28, WORDS['finish'].upper(), 'field'))
    for k, line in enumerate(wrap(wf['finish'], 16, END_W - 24)):
        parts.append(tx(end_x + 12, ARC + 56 + k * 20, line, 'name'))
    parts += labels
    parts += legend(p, track + 44, width, [('next', WORDS['next']), ('only', WORDS['only_if']), ('gate', send_words), ('box', agree_words)])
    return width, track + 100, parts


# Option 3: sequence. Time runs down the page; each arrow is something passing between two parties.
def sequence(p):
    LEFT, TOP, BOX_W, BOX_H, STEP, ROW = 236, 16, 168, 100, 216, 84
    ai = [performer(t) for t in tasks if not t['contributions'][0]['person']]
    actors = list(dict.fromkeys([outside, channel] + [x['name'] for x in people.values()] + ai
                                + [n for t in tasks for n in partners(t)]))
    xs = {a: LEFT + 80 + i * STEP for i, a in enumerate(actors)}
    width = xs[actors[-1]] + BOX_W // 2 + 8

    fits = next(c for c in wf['connections'] if c['kind'] == 'conditional' and order[c['to']] == order[c['from']] + 1)
    skip = next(c for c in wf['connections'] if c['kind'] == 'conditional' and c is not fits)
    only_rows = [t['id'] for t in tasks if order[fits['to']] <= order[t['id']] < order[skip['to']]]

    rows = [('start', 1, wf['start'], '', [(outside, channel, mats[external['material']]['name'], 'next')])]
    for t in tasks:
        who = performer(t)
        if t is tasks[0]:
            msgs = [(channel, who, '', 'next'), (who, who, mats[inside_rule['material']]['name'], 'self')]
        elif t is gate:
            msgs = [(who, channel, send_words, 'gate')]
        elif t['handovers'] and t['handovers'][0]['recipient'] in people:
            msgs = [(who, people[t['handovers'][0]['recipient']]['name'], made(t), 'next')]
        else:
            msgs = [(who, partners(t)[0], made(t), 'next')]
        rows.append((t['id'], number[t['id']], t['name'], rating(t['id']), msgs))
    rows.append(('end', None, wf['finish'], '', [(channel, outside, outside_gets, 'next')]))

    y = TOP + BOX_H + 64
    placed, frames = [], {}
    for rid, n, name, kind, msgs in rows:
        if rid == only_rows[0]:
            frames['only'] = [y - 4]
            y += 56
        if rid == gate['id']:
            frames['gate'] = [y - 4]
            y += 64
        if rid == 'end':
            y += 16
        placed.append((rid, n, name, kind, msgs, y))
        if rid == only_rows[-1]:
            frames['only'].append(y + 28)
            y += 28
        y += ROW + (40 if any(m[3] == 'self' for m in msgs) else 0)
    frames['gate'].append(placed[-1][5] + 28)
    bottom = frames['gate'][1] + 32

    workers = set(ai) | {x['name'] for x in people.values()}
    busy = {}
    for rid, n, name, kind, msgs, ry in placed:
        for a, b, words, style in msgs:
            for actor in {a, b} & workers:
                lo, hi = busy.get(actor, (ry, ry))
                busy[actor] = (min(lo, ry), max(hi, ry + 46 if style == 'self' else ry))
    bars = {a: (lo - 10, hi + 10) for a, (lo, hi) in busy.items()}

    def edge(actor, y_, toward):
        lo, hi = bars.get(actor, (0, -1))
        return xs[actor] + (5 if toward > xs[actor] else -5) if lo <= y_ <= hi else xs[actor]

    parts = [defs(p), rect(0, 0, width, bottom + 72)]
    for name in actors:
        x = xs[name] - BOX_W / 2
        parts.append(rect(x, TOP, BOX_W, BOX_H, WHITE, RULE))
        parts.append(tx(xs[name], TOP + 32, name, 'name', 'middle'))
        if name == outside:
            sub = WORDS['outside']
        elif any(x_['name'] == name for x_ in people.values()):
            sub = next(x_['role'] for x_ in people.values() if x_['name'] == name)
        else:
            sub = next(t['business_use'] for t in tools.values() if t['name'] == name)
        for k, line in enumerate(wrap(sub, 12, BOX_W - 24)):
            parts.append(tx(xs[name], TOP + 54 + k * 16, line, 'sub', 'middle'))
        parts.append(f'<line x1="{xs[name]}" y1="{TOP + BOX_H}" x2="{xs[name]}" y2="{bottom}" stroke="{SLATE}" stroke-width="1" stroke-dasharray="3 4"/>')

    fy0, fy1 = frames['only']
    inside = {a for rid, *_rest, msgs, ry in placed if rid in only_rows for m in msgs for a in m[:2]}
    fx0, fx1 = min(xs[a] for a in inside) - 40, max(xs[a] for a in inside) + 40
    tab = WORDS['only_if'].upper()
    tab_w = g4(caps_w(tab) + 20)
    parts.append(rect(fx0, fy0, fx1 - fx0, fy1 - fy0, 'none', RULE))
    parts.append(rect(fx0, fy0, tab_w, 24, WHITE, RULE) + tx(fx0 + 10, fy0 + 16, tab, 'band'))
    parts.append(tx(fx0 + tab_w + 12, fy0 + 17, fits['condition'], 'guard'))

    gy0, gy1 = frames['gate']
    inside = {a for rid, *_rest, msgs, ry in placed if rid in (gate['id'], 'end') for m in msgs for a in m[:2]}
    gx0, gx1 = min(xs[a] for a in inside) - 40, max(xs[a] for a in inside) + 40
    parts.append(rect(gx0 + 1, gy0 + 1, gx1 - gx0 - 2, gy1 - gy0 - 2, 'none', INK, 2))
    for a, (lo, hi) in bars.items():
        parts.append(rect(xs[a] - 5, lo, 10, hi - lo, WHITE, SLATE, 1))
    parts.append(band(gx0 + 2, gy0 + 2, gx1 - gx0 - 4, approval['wait'] + '.'))

    labels = []
    for rid, n, name, kind, msgs, ry in placed:
        names = wrap(name, 16, LEFT - 72)
        if n:
            parts.append(tile(n, 16, ry - 30))
        else:
            parts.append(tx(56, ry - 30, WORDS['finish'].upper(), 'field'))
        for k, line in enumerate(names):
            parts.append(tx(56, ry - 10 + k * 20, line, 'name'))
        if kind:
            parts.append(chip(kind, 56, ry - 10 + 20 * (len(names) - 1) + 12))
        my = ry
        for a, b, words, style in msgs:
            if style == 'self':
                x = xs[a] + 5
                y1, y2 = my + 14, my + 46
                parts.append(arrow(f'M{x} {y1} H{x + 28} Q{x + 36} {y1} {x + 36} {y1 + 8} V{y2 - 8} Q{x + 36} {y2} {x + 28} {y2} H{x}', p, 'next'))
                labels.append(label(words, x + 50, (y1 + y2) / 2 + 4, 'start'))
                continue
            x1, x2 = edge(a, my, xs[b]), edge(b, my, xs[a])
            parts.append(arrow(f'M{x1} {my} H{x2}', p, style))
            if words:
                lines_between = sorted(v for v in xs.values() if min(xs[a], xs[b]) <= v <= max(xs[a], xs[b]))
                gaps = list(zip(lines_between, lines_between[1:]))
                gap = gaps[-1] if xs[a] > xs[b] else gaps[0]
                assert caps_w(words.upper()) + 12 < gap[1] - gap[0] - 16, words
                labels.append(label(words, (gap[0] + gap[1]) / 2, my - 13))
    parts += labels
    parts += legend(p, bottom + 20, width, [('next', WORDS['message']), ('frame', WORDS['only_if']), ('gate', send_words), ('box', agree_words)])
    return width, bottom + 72, parts


CSS = """
:root{--ink:#051C1F;--slate:#445D60;--tide:#005860;--rule:#D0D9DD;--white:#FFFFFF;--lilac:#cec8f4;--mint:#c5e5cb;--yellow:#ffd64e;--grey:#ebe9ef}
body{margin:0;background:var(--white);color:var(--ink);font:16px/1.5 'PP Neue Montreal',sans-serif}
main{max-width:86rem;margin:0 auto;padding:2rem 1rem;counter-reset:t}
h1,h2{font-family:'PP Frama','PP Neue Montreal',sans-serif;font-weight:400;line-height:1.1}
h1{font-size:2.4rem;margin:1.5rem 0 .5rem}
.stamp{font-size:.85rem;color:var(--slate);margin:0 0 1rem}
.intro{font-size:1.1rem;margin:0 0 1.5rem;max-width:46rem}
a{color:var(--tide)}
.logo{display:block;height:32px;width:auto}
.topic{counter-increment:t;border:1px solid var(--rule);margin:1.25rem 0;padding:0 0 1rem}
.topic>h2{display:flex;align-items:center;gap:.75rem;margin:0;padding:.8rem 1rem;border-bottom:4px solid var(--yellow);font-size:1.45rem}
.topic>h2::before{content:counter(t);display:inline-flex;align-items:center;justify-content:center;width:2.1rem;height:2.1rem;background:var(--mint);font:500 1.05rem 'PP Neue Montreal',sans-serif;flex-shrink:0}
.topic:nth-of-type(even)>h2::before{background:var(--lilac)}
.topic>*:not(h2):not(.diagram-container){margin-left:1rem;margin-right:1rem;max-width:46rem}
.topic>h2+p{margin-top:.75rem}
.label{font-weight:500;font-size:.78rem;letter-spacing:.07em;text-transform:uppercase;padding:.4rem .75rem;margin:1rem 1rem 0;background:var(--mint)}
.label.know{background:var(--yellow)}.label.agree{background:var(--grey)}
.label+ul,.label+p{border:1px solid var(--rule);border-top:0;margin-top:0;margin-bottom:0;padding:.6rem .75rem .6rem 2rem}
.label.know+ul,.label.know+p{border-color:var(--yellow)}
.label+p{padding-left:.75rem}
li{margin:.3rem 0}
.key{list-style:none;padding-left:.75rem!important}
.key li{display:flex;gap:.6rem;align-items:baseline}
.key svg{width:12px;height:12px;flex-shrink:0;align-self:center}
.diagram-container{overflow-x:auto;margin:.75rem 0 0}
.diagram-container>svg{display:block;width:100%;height:auto}
svg text{font-family:'PP Neue Montreal',sans-serif}
.tile-no{fill:var(--ink);font-size:14px;font-weight:500}
.name{fill:var(--ink);font-size:16px;font-weight:500}
.sub{fill:var(--slate);font-size:12px}
.value{fill:var(--ink);font-size:12px}
.guard{fill:var(--ink);font-size:12px}
.field,.lane,.band,.arrow-label{fill:var(--ink);font-size:11px;font-weight:500;letter-spacing:.07em}
.field{fill:var(--slate)}
.lane{font-size:12px}
.band-sub{fill:var(--ink);font-size:12px}
.chip{font-size:11px;font-weight:500}
.legend{fill:var(--slate);font-size:12px}
footer{margin-top:2rem;padding-top:1rem;border-top:1px solid var(--rule);font-size:.85rem;color:var(--slate)}
@media print{.diagram-container{overflow-x:visible}.diagram-container>svg{min-width:0!important}footer{display:none}}
"""


def key_list():
    used = list(dict.fromkeys(r['rating'] for r in FIT['ratings'].values()))
    items = []
    for kind in [k for k in RATINGS if k in used]:
        name, meaning = RATINGS[kind]
        items.append(f'<li><svg viewBox="-6 -6 12 12" aria-hidden="true">{shape(kind, 0, 0)}</svg><span><b>{name}.</b> {meaning}</span></li>')
    return '<ul class="key">' + ''.join(items) + '</ul>'


def page(n, slug, kind, heading, how, diagram):
    width, height, parts = diagram
    imp = RECORD['improvements'][0]
    gaps = [q.strip() + '?' for q in RECORD['review']['next'].split('?') if q.strip()]
    title = f"{business}: {wf['name'][:1].lower() + wf['name'][1:]}"
    desc = (f"{len(tasks) + 1} steps from \"{wf['start']}\" to \"{wf['finish']}\". "
            f"{approval['wait']}.")
    svg = (f'<svg viewBox="0 0 {width} {height}" style="min-width:{width}px" xmlns="http://www.w3.org/2000/svg" role="img" aria-labelledby="{slug}-title {slug}-desc">'
           f'<title id="{slug}-title">{escape(title)}</title><desc id="{slug}-desc">{escape(desc)}</desc>' + ''.join(parts) + '</svg>')
    work = gate['contributions'][0]['work']
    return f"""<!DOCTYPE html>
<html lang="en-NZ">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(title)}. Option {n} of 3</title>
<link rel="stylesheet" href="fonts.css">
<style>{CSS}</style>
</head>
<body>
<main>
<img class="logo" src="{LOGO}" alt="Clarity Engine">
<h1>{escape(title)}</h1>
<p class="stamp">Workflow map. Option {n} of 3: {escape(kind)}.</p>
<p class="intro">{escape(sentence(wf['purpose']))} It starts when {escape(lower_first(wf['start']))} and finishes when {escape(lower_first(wf['finish']))}.</p>

<section class="topic" aria-labelledby="{slug}-t1">
<h2 id="{slug}-t1">{escape(heading)}</h2>
<p>{escape(how)}</p>
<div class="diagram-container">{svg}</div>
<p class="label agree">{escape(agree_words)}</p>
<p>{escape(approval['who'])} {escape(lower_first(work))}. {escape(sentence(approval['wait']))}</p>
<p class="label know">Good to know</p>
<ul>
<li>{escape(imp['safeguards'])}</li>
<li>{escape(imp['excluded'])}</li>
<li>This is a larger project we set up once the basics work. It is quoted on its own.</li>
</ul>
</section>

<section class="topic" aria-labelledby="{slug}-t2">
<h2 id="{slug}-t2">What the shapes mean</h2>
<p class="label know">Good to know</p>
{key_list()}
</section>

<section class="topic" aria-labelledby="{slug}-t3">
<h2 id="{slug}-t3">Still to find out</h2>
<p class="label agree">Not found out yet</p>
<ul>{''.join(f'<li>{escape(g)}</li>' for g in gaps)}</ul>
</section>

<footer>Prepared with Clarity Engine</footer>
</main>
</body>
</html>
"""


def contrast(a, b):
    def lum(h):
        c = [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]
        c = [v / 12.92 if v <= 0.03928 else ((v + 0.055) / 1.055) ** 2.4 for v in c]
        return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]
    hi, lo = sorted((lum(a), lum(b)), reverse=True)
    return (hi + 0.05) / (lo + 0.05)


PAIRS = [(INK, f) for f in (WHITE, MINT, LILAC, YELLOW, GREY)] + [(SLATE, WHITE)] + [(c, WHITE) for c in CHIP_COLOURS.values()]

OPTIONS = [
    ('option-1-swimlane.html', 'enq-swimlane', 'who does each step', 'Who does each step',
     'Each row is someone. Read left to right.', swimlane),
    ('NOT-THIS_option-2-handovers.html', 'enq-handovers', 'what passes between steps', 'What passes from step to step',
     'Each card is a step. The words over each arrow say what passes to the next step.', cards),
    ('NOT-THIS_option-3-sequence.html', 'enq-sequence', 'what happens, in order', 'What happens, in order',
     'Read from top to bottom. Each arrow is something passing between Sarah, Sam and the software.', sequence),
]

if __name__ == '__main__':
    for n, (name, slug, kind, heading, how, draw) in enumerate(OPTIONS, 1):
        (HERE / name).write_text(page(n, slug, kind, heading, how, draw(slug)))
        print('wrote', name)
    print('lowest text contrast %.1f to 1' % min(contrast(a, b) for a, b in PAIRS))

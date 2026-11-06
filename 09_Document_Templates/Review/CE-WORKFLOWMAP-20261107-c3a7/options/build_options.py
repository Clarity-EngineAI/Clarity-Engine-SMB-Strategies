"""Draw three workflow diagram options from one assessment form record.

7 November 2026. Review mock-up only, not a form feature.
Run from this folder: python3 build_options.py
"""
import json
import sys
from html import escape
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
sys.path.insert(0, str(ROOT / '02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1'))
import model  # noqa: E402

RECORD = model.validate(json.loads((HERE / 'record_builder.json').read_text()))
FIT = json.loads((HERE / 'ai_fit_builder.json').read_text())

PAPER, PAPER2, INK, MUTED, SOFT = '#FAFAF7', '#F1F3F1', '#051C1F', '#445D60', '#4F676A'
RULE, RULE_SOLID, ACCENT, ACCENT_TINT = 'rgba(5,28,31,0.14)', '#D0D9DD', '#005860', 'rgba(0,88,96,0.08)'
RATINGS = {
    'good': ('Good fit', 'AI drafts, a person checks quickly.'),
    'checks': ('Fit with checks', 'AI drafts, a named person checks facts, money and promises.'),
    'human': ('Keep it human', 'Judgement, money and promises stay with people.'),
    'software': ('Use your software', 'Software you already pay for does this.'),
}
CHIP_COLOURS = {'good': '#276438', 'checks': '#005860', 'human': INK, 'software': MUTED}
LOGO = '../../../../01_Brand_System/Current/LOGO_BRAND_KIT/MASTER_FILES/svg/ce-lockup-black.svg'

wf = RECORD['workflows'][0]
business = RECORD['answers']['business.name']['value']
people = {p['id']: p for p in RECORD['people']}
tools = {t['id']: t for t in RECORD['tools']}
stages = [t for t in wf['tasks'] if not t['parent']]
steps = [t for t in wf['tasks'] if t['parent']]
index = {t['id']: i for i, t in enumerate(steps)}
lanes = []
for t in steps:
    for c in t['contributions']:
        if c['person'] and c['person'] not in lanes:
            lanes.append(c['person'])


def lane_of(t):
    return lanes.index(t['contributions'][0]['person'])


def who(t):
    names = []
    for c in t['contributions']:
        if c['person'] and people[c['person']]['name'] not in names:
            names.append(people[c['person']]['name'])
    return ' and '.join(names)


def tool_names(t):
    return ', '.join(dict.fromkeys(tools[c['tool']]['name'] for c in t['contributions'] if c['tool']))


def rating(t):
    return FIT['ratings'].get(t['id'], {}).get('rating', '')


def wrap(text, limit):
    lines, line = [], ''
    for word in text.split():
        if line and len(line) + 1 + len(word) > limit:
            lines.append(line)
            line = word
        else:
            line = f'{line} {word}'.strip()
    return lines + [line] if line else lines


def sentence_case(text):
    first = text.split()[0] if text else ''
    if first in {p['name'] for p in people.values()}:
        return text
    return text[:1].lower() + text[1:]


def text_width(text, size):
    return len(text) * size * 0.52


def shape(kind, cx, cy):
    r, colour = 4, CHIP_COLOURS.get(kind, SOFT)
    if kind == 'good':
        return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{colour}" stroke="{colour}" stroke-width="1.2"/>'
    if kind == 'checks':
        return (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#fff" stroke="{colour}" stroke-width="1.2"/>'
                f'<path d="M{cx} {cy - r} A{r} {r} 0 0 0 {cx} {cy + r} Z" fill="{colour}"/>')
    if kind == 'human':
        return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#fff" stroke="{colour}" stroke-width="1.2"/>'
    if kind == 'software':
        return f'<rect x="{cx - 4}" y="{cy - 4}" width="8" height="8" rx="1" fill="#fff" stroke="{colour}" stroke-width="1.2"/>'
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{colour}" stroke-dasharray="2 2"/>'


def chip(kind, x, y):
    label = RATINGS[kind][0] if kind in RATINGS else 'Not rated yet'
    colour = CHIP_COLOURS.get(kind, SOFT)
    w = len(label) * 9 * 0.44 + 28
    return (f'<rect x="{x}" y="{y - 8}" width="{w:.0f}" height="16" rx="2" fill="#fff" stroke="{colour}" stroke-width="1.5"/>'
            + shape(kind, x + 10, y) + f'<text x="{x + 19}" y="{y + 3.5}" class="chip" fill="{colour}">{escape(label)}</text>')


def markers(p):
    out = []
    for name, colour in [('next', MUTED), ('back', SOFT)]:
        out.append(f'<marker id="{p}-arr-{name}" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto">'
                   f'<path d="M0 0 L8 4 L0 8 Z" fill="{colour}"/></marker>')
    return '<defs>' + ''.join(out) + '</defs>'


def arrow(d, p, kind):
    dash = {'conditional': ' stroke-dasharray="5 4"', 'return': ' stroke-dasharray="1.5 3.5"'}.get(kind, '')
    colour, mark = (SOFT, 'back') if kind == 'return' else (MUTED, 'next')
    return f'<path d="{d}" fill="none" stroke="{colour}" stroke-width="1.2"{dash} marker-end="url(#{p}-arr-{mark})"/>'


def label(text, x, y, size=8, cls='arrow-label'):
    w = text_width(text, size) + 8
    return (f'<rect x="{x - w / 2:.0f}" y="{y - size}" width="{w:.0f}" height="{size + 5}" rx="2" fill="{PAPER}"/>'
            f'<text x="{x}" y="{y + 1}" class="{cls}">{escape(text)}</text>')


def lanes_diagram(p, detailed):
    """Swimlane (option 1) and handover flow (option 2) share one layout: columns are steps, rows are people."""
    left, col, node_w = 128, 136, 116
    node_h = 104 if detailed else 76
    lane_h = node_h + 40
    top = 76 if detailed else 48
    width = left + col * len(steps) + 64
    height = top + lane_h * len(lanes) + 8
    x_of = lambda i: left + i * col + (col - node_w) // 2
    y_of = lambda ln: top + ln * lane_h + 20
    parts = [markers(p), f'<rect width="{width}" height="{height}" fill="{PAPER}"/>']
    for ln, pid in enumerate(lanes):
        y0 = top + ln * lane_h
        if ln % 2 == 0:
            parts.append(f'<rect x="0" y="{y0}" width="{width}" height="{lane_h}" fill="rgba(5,28,31,0.025)"/>')
        parts.append(f'<line x1="0" y1="{y0}" x2="{width}" y2="{y0}" stroke="{RULE}"/>')
        name, role = people[pid]['name'], people[pid]['role']
        parts.append(f'<text x="20" y="{y0 + lane_h / 2 - 2}" class="lane">{escape(name.upper())}</text>')
        parts.append(f'<text x="20" y="{y0 + lane_h / 2 + 12}" class="lane-sub">{escape(role)}</text>')
    parts.append(f'<line x1="0" y1="{top + lane_h * len(lanes)}" x2="{width}" y2="{top + lane_h * len(lanes)}" stroke="{RULE}"/>')
    parts.append(f'<line x1="{left - 8}" y1="{top}" x2="{left - 8}" y2="{top + lane_h * len(lanes)}" stroke="{RULE}"/>')

    for s in stages:
        cols = [index[t['id']] for t in steps if t['parent'] == s['id']]
        x1, x2 = left + min(cols) * col + 6, left + (max(cols) + 1) * col - 6
        rule_y = top - 36 if detailed else top - 14
        parts.append(f'<line x1="{x1}" y1="{rule_y}" x2="{x2}" y2="{rule_y}" stroke="{RULE_SOLID}" stroke-width="1.5"/>')
        parts.append(f'<text x="{x1}" y="{rule_y - 8}" class="stage">{escape(s["name"].upper())}</text>')
    if detailed:
        for t in steps:
            i = index[t['id']]
            parts.append(f'<text x="{x_of(i) + node_w / 2}" y="{top - 12}" class="step-no">{i + 1:02d}</text>')

    labels = []
    for c in wf['connections']:
        a = steps[index[c['from']]]
        i, la = index[a['id']], lane_of(a)
        ax, ay = x_of(i), y_of(la)
        if c['kind'] == 'finished':
            ex, ey = ax + node_w + 22, ay + node_h / 2
            parts.append(arrow(f'M{ax + node_w} {ey} H{ex - 6}', p, 'next'))
            parts.append(f'<circle cx="{ex}" cy="{ey}" r="5" fill="{INK}"/>')
            parts.append(f'<text x="{ex}" y="{ey + 20}" class="end">PAID</text>')
            continue
        b = steps[index[c['to']]]
        j, lb = index[b['id']], lane_of(b)
        bx, by = x_of(j), y_of(lb)
        text = c['condition']
        if detailed and not text:
            hand = [h['receives'] for h in a['handovers'] if h['recipient'] == b['contributions'][0]['person']]
            text = hand[0] if hand else ''
        if c['kind'] == 'return':
            sx, sy, ty = bx + node_w + 2, ay + node_h, by + node_h / 2
            cx = ax + node_w / 2
            d = f'M{cx} {sy} V{ty - 8} Q{cx} {ty} {cx - 8} {ty} H{sx}'
            parts.append(arrow(d, p, 'return'))
            mid = (sy + ty) / 2
            labels.append(f'<text x="{cx + 8}" y="{mid}" class="arrow-label start">{escape(text)}</text>')
            labels.append(f'<text x="{cx + 8}" y="{mid + 12}" class="arrow-label start">and it goes back</text>')
        elif la == lb and j == i + 1 and c['kind'] != 'conditional':
            parts.append(arrow(f'M{ax + node_w} {ay + node_h / 2} H{bx - 2}', p, c['kind']))
        elif la == lb:
            y = ay - 10
            d = f'M{ax + node_w / 2} {ay} V{y + 8} Q{ax + node_w / 2} {y} {ax + node_w / 2 + 8} {y} H{bx + node_w / 2 - 8} Q{bx + node_w / 2} {y} {bx + node_w / 2} {y + 8} V{by - 2}'
            parts.append(arrow(d, p, c['kind']))
            if text:
                labels.append(label(text, (ax + bx + node_w) / 2, y + 3))
        else:
            sx = ax + node_w / 2
            down = lb > la
            sy = ay + node_h if down else ay
            ty = by + node_h / 2
            turn = ty - 8 if down else ty + 8
            d = f'M{sx} {sy} V{turn} Q{sx} {ty} {sx + 8} {ty} H{bx - 2}'
            parts.append(arrow(d, p, c['kind']))
            if text:
                labels.append(label(text, (sx + 8 + bx) / 2 + 2, ty + 3, 7.5))

    for t in steps:
        i, ln = index[t['id']], lane_of(t)
        x, y = x_of(i), y_of(ln)
        focal = t['id'] in FIT['start_here']
        fill, stroke, sw = (ACCENT_TINT, ACCENT, 1.5) if focal else (PAPER, 'rgba(5,28,31,0.28)', 1)
        parts.append(f'<rect x="{x}" y="{y}" width="{node_w}" height="{node_h}" rx="6" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')
        tag = 'START HERE' if focal else ('' if detailed else f'{i + 1:02d}')
        if tag:
            parts.append(f'<text x="{x + 10}" y="{y + 16}" class="{"tag focal" if focal else "tag"}">{tag}</text>')
        ty = y + (34 if tag else 22)
        for k, line in enumerate(wrap(t['name'], 15)):
            parts.append(f'<text x="{x + 10}" y="{ty + k * 13}" class="node-title">{escape(line)}</text>')
        if detailed:
            extra = [w for w in wrap(tool_names(t) or 'No tool', 20)][:2]
            if len(t['contributions']) > 1:
                extra = [f'With {who(t).split(" and ")[-1]}'] + extra[:1]
            for k, line in enumerate(extra):
                parts.append(f'<text x="{x + 10}" y="{y + 66 + k * 11}" class="node-sub">{escape(line)}</text>')
        parts.append(chip(rating(t), x + 6, y + node_h - 14))
    parts += labels
    return width, height, parts


def stages_diagram(p):
    col_w, gap, pad = 344, 48, 24
    row_h, row_gap, head = 70, 10, 72
    width = pad * 2 + col_w * len(stages) + gap * (len(stages) - 1)
    rows = max(sum(1 for t in steps if t['parent'] == s['id']) for s in stages)
    height = pad + head + rows * (row_h + row_gap) + 12 + pad
    parts = [markers(p), f'<rect width="{width}" height="{height}" fill="{PAPER}"/>']
    incoming = {c['to']: c for c in wf['connections'] if c['kind'] == 'conditional'}
    returns = {c['from']: c for c in wf['connections'] if c['kind'] == 'return'}
    for j, s in enumerate(stages):
        x = pad + j * (col_w + gap)
        col_h = height - pad * 2
        parts.append(f'<rect x="{x}" y="{pad}" width="{col_w}" height="{col_h}" rx="8" fill="{PAPER2}" stroke="{RULE}"/>')
        parts.append(f'<text x="{x + 20}" y="{pad + 26}" class="stage">STAGE {j + 1}</text>')
        parts.append(f'<text x="{x + 20}" y="{pad + 52}" class="stage-title">{escape(s["name"])}</text>')
        if j < len(stages) - 1:
            ay = pad + 44
            parts.append(arrow(f'M{x + col_w + 2} {ay} H{x + col_w + gap - 4}', p, 'next'))
        y = pad + head
        for t in [t for t in steps if t['parent'] == s['id']]:
            i = index[t['id']]
            focal = t['id'] in FIT['start_here']
            fill, stroke, sw = (ACCENT_TINT, ACCENT, 1.5) if focal else (PAPER, 'rgba(5,28,31,0.22)', 1)
            rx = x + 12
            rw = col_w - 24
            parts.append(f'<rect x="{rx}" y="{y}" width="{rw}" height="{row_h}" rx="6" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')
            parts.append(f'<text x="{rx + 14}" y="{y + 24}" class="{"step-no focal" if focal else "step-no"}" text-anchor="start">{i + 1:02d}</text>')
            parts.append(f'<text x="{rx + 40}" y="{y + 24}" class="node-title">{escape(t["name"])}</text>')
            parts.append(f'<text x="{rx + 40}" y="{y + 40}" class="node-sub">{escape(who(t))}{" · " + escape(tool_names(t)) if tool_names(t) else ""}</text>')
            notes = ['Start here.'] if focal else []
            if t['id'] in incoming:
                notes.append(f'Only if {sentence_case(incoming[t["id"]]["condition"])}.')
            if t['id'] in returns:
                c = returns[t['id']]
                notes.append(f'Goes back to {steps[index[c["to"]]]["name"].lower()} if {sentence_case(c["condition"])}.')
            note = ' '.join(notes)
            if note:
                parts.append(f'<text x="{rx + 40}" y="{y + 56}" class="{"note focal" if focal else "note"}">{escape(note)}</text>')
            parts.append(chip(rating(t), rx + rw - 118, y + 21))
            y += row_h + row_gap
    return width, height, parts


CSS = """
*, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }
:root { --paper: #FAFAF7; --paper-2: #F1F3F1; --ink: #051C1F; --muted: #445D60; --soft: #4F676A; --rule: rgba(5,28,31,0.14); --accent: #005860;
  --serif: 'PP Frama', Georgia, serif; --sans: 'PP Neue Montreal', system-ui, sans-serif; }
body { min-height: 100vh; padding: 3rem 2rem; background: var(--paper); color: var(--ink); font-family: var(--sans); }
.container { width: 100%; max-width: 1240px; margin: 0 auto; }
.eyebrow { margin-bottom: 0.75rem; color: var(--muted); font: 500 0.72rem var(--sans); letter-spacing: 0.16em; text-transform: uppercase; }
h1 { margin-bottom: 0.5rem; font: 400 clamp(1.75rem, 2.4vw + 0.9rem, 2.5rem)/1.1 var(--serif); letter-spacing: -0.01em; }
.subtitle { max-width: 62ch; margin-bottom: 2rem; color: var(--muted); font-size: 1.05rem; line-height: 1.55; }
.diagram-container { overflow-x: auto; padding: 1.25rem; background: var(--paper-2); border: 1px solid var(--rule); border-radius: 8px; }
.diagram-container > svg { display: block; width: 100%; min-width: 960px; height: auto; }
svg text { font-family: var(--sans); }
.lane { fill: var(--ink); font-size: 10px; font-weight: 500; letter-spacing: 0.14em; }
.lane-sub { fill: var(--soft); font-size: 9.5px; }
.stage { fill: var(--muted); font-size: 9px; font-weight: 500; letter-spacing: 0.16em; }
.stage-title { fill: var(--ink); font-family: var(--serif) !important; font-size: 20px; }
.step-no { fill: var(--muted); font-size: 10px; font-weight: 500; letter-spacing: 0.08em; text-anchor: middle; }
.tag { fill: var(--soft); font-size: 8.5px; font-weight: 500; letter-spacing: 0.14em; }
.focal { fill: var(--accent); }
.node-title { fill: var(--ink); font-size: 12px; font-weight: 500; }
.node-sub { fill: var(--soft); font-size: 9.5px; }
.note { fill: var(--muted); font-size: 9.5px; font-style: italic; }
.chip { font-size: 9px; font-weight: 500; }
.arrow-label { fill: var(--muted); font-size: 8.5px; text-anchor: middle; }
.arrow-label.start { text-anchor: start; }
.end { fill: var(--ink); font-size: 8.5px; font-weight: 500; letter-spacing: 0.14em; text-anchor: middle; }
.cards { display: grid; grid-template-columns: repeat(3, 1fr); gap: 1rem; margin-top: 1.5rem; }
.card { padding: 1.25rem; background: #fff; border: 1px solid var(--rule); border-radius: 6px; }
.card h2 { margin-bottom: 0.75rem; font-size: 0.95rem; font-weight: 500; }
.card p, .card li { color: var(--muted); font-size: 0.9rem; line-height: 1.5; }
.card ul { list-style: none; display: grid; gap: 0.5rem; }
.key li { display: grid; grid-template-columns: 14px 1fr; gap: 0.6rem; align-items: start; }
.key svg { width: 12px; height: 12px; margin-top: 0.25rem; }
.key b { color: var(--ink); font-weight: 500; }
.focal-dot { display: inline-block; width: 10px; height: 10px; margin-right: 0.4rem; border: 1.5px solid var(--accent); border-radius: 3px; background: rgba(0,88,96,0.08); vertical-align: -1px; }
.footer { display: flex; flex-wrap: wrap; justify-content: space-between; align-items: center; gap: 1rem; margin-top: 2rem; padding-top: 1.25rem; color: var(--soft); border-top: 1px solid var(--rule); font-size: 0.8rem; }
.footer img { height: 22px; width: auto; }
@media (max-width: 860px) { .cards { grid-template-columns: 1fr; } body { padding: 2rem 1rem; } }
"""


def key_card():
    items = []
    for kind, (name, meaning) in RATINGS.items():
        items.append(f'<li><svg viewBox="-6 -6 12 12" aria-hidden="true">{shape(kind, 0, 0)}</svg><span><b>{name}.</b> {meaning}</span></li>')
    return '<article class="card key"><h2>What the shapes mean</h2><ul>' + ''.join(items) + '</ul></article>'


def page(n, slug, kind_label, intro, diagram):
    width, height, parts = diagram
    starts = [steps[index[i]]['name'] for i in FIT['start_here']]
    gaps = [q.strip() + '?' for q in RECORD['review']['next'].split('?') if q.strip()]
    title = f'{business}: {wf["name"].lower()}'
    desc = (f'{len(steps)} steps across {len(lanes)} people, from "{wf["start"]}" to "{wf["finish"]}". '
            f'Suggested starting steps: {" and ".join(starts)}.')
    svg = (f'<svg viewBox="0 0 {width} {height}" xmlns="http://www.w3.org/2000/svg" role="img" aria-labelledby="{slug}-title {slug}-desc">'
           f'<title id="{slug}-title">{escape(title)}</title><desc id="{slug}-desc">{escape(desc)}</desc>' + ''.join(parts) + '</svg>')
    return f"""<!DOCTYPE html>
<html lang="en-NZ">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{escape(title)} · Option {n}</title>
  <link rel="stylesheet" href="fonts.css">
  <style>{CSS}</style>
</head>
<body>
  <main class="container">
    <p class="eyebrow">Workflow map · Option {n} of 3 · {kind_label}</p>
    <h1>{escape(business)}: {escape(wf['name'].lower())}</h1>
    <p class="subtitle">{escape(intro)} It starts when {escape(wf['start'].lower())} and finishes when {escape(wf['finish'].lower())}.</p>
    <div class="diagram-container">{svg}</div>
    <section class="cards" aria-label="About this map">
      <article class="card"><h2><span class="focal-dot"></span>Where we suggest starting</h2><p>{escape(' and '.join(starts))}. Both happen often and are quick to check.</p></article>
      {key_card()}
      <article class="card"><h2>Still to find out</h2><ul>{''.join(f'<li>{escape(g)}</li>' for g in gaps)}</ul></article>
    </section>
    <footer class="footer"><img src="{LOGO}" alt="Clarity Engine"><span>Nothing changes until you agree.</span></footer>
  </main>
</body>
</html>
"""


OPTIONS = [
    ('option-1-swimlane.html', 'o1', 'Swimlane', 'Each row is a person. Read left to right to follow the job.', lanes_diagram('o1', False)),
    ('option-2-handovers.html', 'o2', 'Handovers', 'Each row is a person. The labels show what passes from one person to the next.', lanes_diagram('o2', True)),
    ('option-3-stages.html', 'o3', 'Stages', 'The job in three stages. Read each stage from top to bottom.', stages_diagram('o3')),
]

if __name__ == '__main__':
    for n, (name, slug, kind, intro, diagram) in enumerate(OPTIONS, 1):
        (HERE / name).write_text(page(n, slug, kind, intro, diagram))
        print('wrote', name)

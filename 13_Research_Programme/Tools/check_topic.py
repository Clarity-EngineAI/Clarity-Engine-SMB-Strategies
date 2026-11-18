#!/usr/bin/env python3
"""Read-only research layout checker. Not checked: factual truth or PNG contents."""
import argparse
from collections import Counter
from dataclasses import dataclass
from datetime import date
from pathlib import Path
import re
import sys

sys.dont_write_bytecode = True
FORMAT = 'FORMAT EXAMPLE ONLY. Not facts. Do not cite.'
FIELDS = ('Topic', 'Provider', 'Labels used', 'Researched on', 'Re-check by', 'Author model', 'Used by')
LABELS = ('Verified live', 'Documented', 'Reported', 'Unconfirmed')
SOURCE = re.compile(r'\[S([0-9]+)\]')
LABEL = re.compile(r'\[(Documented|Reported|Unconfirmed|Verified live:[^\]\n]+)\]')
END_LABEL = re.compile(r'\[(Documented|Reported|Unconfirmed|Verified live:[^\]\n]+)\]((?:\s+\[S[0-9]+\])*)\s*$')
SKIP = {'INDEX.md', 'GLOSSARY.md', 'PROJECT_INSTRUCTIONS.md'}


def cells(line):
    """Split table cells, retaining escaped pipes inside a cell."""
    if not line.strip().startswith('|'):
        return None
    content = line.strip()[1:]
    if content.endswith('|') and not content.endswith(r'\|'):
        content = content[:-1]
    return [c.strip().replace(r'\|', '|') for c in re.split(r'(?<!\\)\|', content)]


def table_rows(lines, start, end):
    for index in range(start, end):
        row = cells(lines[index])
        if row and not all(re.fullmatch(r':?-+:?', c) for c in row):
            yield index + 1, row


def collect_paths(paths, parser):
    found = {}
    for value in paths:
        path = Path(value)
        if not path.exists() or not (path.is_file() or path.is_dir()):
            parser.error(f'not a file or folder: {path}')
        candidates = sorted(path.rglob('*.md')) if path.is_dir() else [path]
        for item in candidates:
            if item.name not in SKIP and '_Inbox' not in item.parts:
                found.setdefault(item.resolve(), item)
    return list(found.values())


@dataclass
class Document:
    path: Path
    text: str

    def __post_init__(self):
        self.lines = self.text.splitlines()
        self.example = bool(self.lines and self.lines[0] == FORMAT)
        self.title = next((i for i, s in enumerate(self.lines) if s.startswith('# ')), -1)
        first_section = next((i for i, s in enumerate(self.lines) if s.startswith('## ')), len(self.lines))
        self.header_rows = list(table_rows(self.lines, max(0, self.title + 1), first_section))
        self.fields = {r[0]: r[1] for _, r in self.header_rows if len(r) == 2 and r[0] in FIELDS}
        self.credits_start, self.credits_end = self.section('## Research credits')
        self.credits = [(n, r) for n, r in table_rows(self.lines, self.credits_start, self.credits_end) if r[0] != 'No.']
        self.source_ids = {r[0] for _, r in self.credits if re.fullmatch(r'S[0-9]+', r[0])}
        start, end = self.section('## Claims')
        self.claims = [(i + 1, m) for i in range(start, end) if (m := re.match(r'^([0-9]+)\.\s+(.+)$', self.lines[i]))]
        self.counts = Counter()
        for _, match in self.claims:
            label = END_LABEL.search(match[2])
            if label:
                self.counts[label[1].split(':', 1)[0]] += 1

    def section(self, heading):
        try:
            start = self.lines.index(heading) + 1
        except ValueError:
            return len(self.lines), len(self.lines)
        end = next((i for i in range(start, len(self.lines)) if self.lines[i].startswith('## ')), len(self.lines))
        return start, end

    def programme(self):
        return next((p for p in self.path.resolve().parents if p.name == '13_Research_Programme'), Path(__file__).resolve().parent.parent)


def T01(d):
    nonblank = [(i + 1, s) for i, s in enumerate(d.lines) if s.strip()]
    if nonblank and nonblank[0][1] == FORMAT:
        nonblank = nonblank[1:]
    if not nonblank or not re.match(r'^# \S', nonblank[0][1]):
        yield (nonblank[0][0] if nonblank else 1), 'first text must be a # title'


def T02(d):
    after = next(((i + 1, s) for i, s in enumerate(d.lines) if i > d.title and s.strip()), (max(1, d.title + 2), ''))
    if not after[1].startswith('In plain words:'):
        yield after[0], 'first text after the title must start In plain words:'


def T03(d):
    rows = [(n, r) for n, r in d.header_rows if r != ['Field', 'Value']]
    if [r[0] for _, r in rows] != list(FIELDS) or any(len(r) != 2 or not r[1] for _, r in rows):
        yield (rows[0][0] if rows else max(1, d.title + 2)), 'header needs seven non-empty fields in the specified order'


def T04(d):
    values = []
    for field in ('Researched on', 'Re-check by'):
        value = d.fields.get(field, '')
        try:
            if not re.fullmatch(r'\d{4}-\d{2}-\d{2}', value):
                raise ValueError()
            values.append(date.fromisoformat(value))
        except ValueError:
            yield next((n for n, r in d.header_rows if r[0] == field), 1), f'{field} must be a valid YYYY-MM-DD date'
    if len(values) == 2 and values[1] <= values[0]:
        yield next(n for n, r in d.header_rows if r[0] == 'Re-check by'), 'Re-check by must be later than Researched on'


def T05(d, report=False):
    required = ([] if report else ['## Claims', '## What it means for CE', '## Needs live test']) + ['## Not checked', '[Back to index](', '## Research credits']
    previous = -1
    for heading in required:
        positions = [i for i, s in enumerate(d.lines) if (s.startswith(heading) if heading.startswith('[') else s == heading)]
        if len(positions) != 1 or positions[0] <= previous:
            yield positions[0] + 1 if positions else 1, f'missing, repeated or out-of-order part: {heading}'
        if positions:
            previous = positions[0]


def T06(d):
    if not d.claims:
        yield 1, 'Claims has no numbered claims'
    for expected, (n, claim) in enumerate(d.claims, 1):
        if int(claim[1]) != expected:
            yield n, f'claim number must be {expected}'
        if len(LABEL.findall(claim[2])) != 1 or not END_LABEL.search(claim[2]):
            yield n, 'claim must end with exactly one label followed only by source numbers'


def T07(d, report=False):
    if report:
        start = d.credits_start - 1
        candidates = [(i + 1, s, False) for i, s in enumerate(d.lines[:max(0, start)])]
    else:
        candidates = [(n, m[2], bool(re.search(r'\[(Documented|Reported)\]', m[2]))) for n, m in d.claims]
    for n, text, required in candidates:
        refs = SOURCE.findall(text)
        if required and not refs:
            yield n, 'Documented or Reported claim needs a source number'
        for ref in refs:
            if 'S' + ref not in d.source_ids:
                yield n, f'S{ref} has no Research credits row'


def T08(d):
    for n, claim in d.claims:
        if '[Unconfirmed]' in claim[2] and (n >= len(d.lines) or not re.match(r'^\s+Would settle it:', d.lines[n])):
            yield n, 'Unconfirmed claim needs an indented Would settle it: line immediately after it'


def T09(d):
    for n, claim in d.claims:
        for label in LABEL.findall(claim[2]):
            if not label.startswith('Verified live:'):
                continue
            parts = [p.strip() for p in label.partition(':')[2].split(',')]
            valid = len(parts) == 4
            if valid:
                machine, app, dated, shot = parts
                try:
                    valid = (machine in ('Mac', 'Windows') and bool(re.search(r'[A-Za-z].*\d+(?:\.\d+)*', app)) and bool(re.fullmatch(r'\d{4}-\d{2}-\d{2}', dated)) and bool(date.fromisoformat(dated)) and shot.endswith('.png'))
                except ValueError:
                    valid = False
            if not valid:
                yield n, 'Verified live needs Mac or Windows, app version, YYYY-MM-DD date and .png file'
                continue
            if not d.example:
                root = (d.programme() / 'Live_Tests').resolve()
                reference = Path(shot)
                possibilities = [d.path.parent / reference, d.programme().parent / reference, root / reference]
                if reference.name == shot and root.is_dir():
                    possibilities.extend(root.rglob(shot))
                if not any(p.is_file() and p.resolve().is_relative_to(root) for p in possibilities):
                    yield n, 'screenshot must exist under 13_Research_Programme/Live_Tests/'


def T10(d):
    expected = ', '.join(f'{name} {d.counts[name]}' for name in LABELS)
    if d.fields.get('Labels used') != expected:
        yield next((n for n, r in d.header_rows if r[0] == 'Labels used'), 1), f'Labels used must be {expected}'


def T11(d):
    seen = set()
    for n, row in d.credits:
        if len(row) != 7 or any(not c for c in row):
            yield n, 'Research credits row needs seven non-empty cells'
            continue
        source, _, _, url, _, _, quote = row
        if not re.fullmatch(r'S[0-9]+', source) or source in seen:
            yield n, 'source number must be S followed by digits and unique'
        seen.add(source)
        if not url.startswith('https://'):
            yield n, 'source URL must start https://'
        if not (quote.startswith('"') and quote.endswith('"') and 3 <= len(quote[1:-1].split()) <= 40) or '...' in quote or '\u2026' in quote:
            yield n, 'quote needs double quotes, 3 to 40 words and no ellipsis'


def T12(d):
    if not d.example and 'Knowledge' in d.path.resolve().parts and '_Inbox' not in d.path.parts and not re.fullmatch(r'[a-gtx]([0-9]{2})?-[a-z0-9-]+(_[0-9]{4}-[0-9]{2}-[0-9]{2})?\.md', d.path.name):
        yield 1, 'Knowledge filename does not match the topic naming rule'


def T13(d):
    # Emoji blocks, common symbol emoji, flags, selectors and combining keycaps.
    forbidden = re.compile(
        '[\u2014\U0001F000-\U0001FAFF\u2600-\u2604\u260E\u2611\u2614-\u2615\u2618\u261D\u2620\u2622-\u2623'
        '\u2626\u262A\u262E-\u262F\u2638-\u263A\u2640\u2642\u2648-\u2653\u265F-\u2660\u2663\u2665-\u2666'
        '\u2668\u267B\u267E-\u267F\u2692-\u2697\u2699\u269B-\u269C\u26A0-\u26A1\u26A7\u26AA-\u26AB\u26B0-'
        '\u26B1\u26BD-\u26BE\u26C4-\u26C5\u26C8\u26CE-\u26CF\u26D1\u26D3-\u26D4\u26E9-\u26EA\u26F0-\u26F5'
        '\u26F7-\u26FA\u26FD\u2702\u2705\u2708-\u270D\u270F\u2712\u2714\u2716\u271D\u2721\u2728\u2733-'
        '\u2734\u2744\u2747\u274C\u274E\u2753-\u2755\u2757\u2763-\u2764\u2795-\u2797\u27A1\u27B0\u27BF'
        '\u231A-\u231B\u2328\u23CF\u23E9-\u23F3\u23F8-\u23FA\uFE0F\u20E3\u00A9\u00AE\u203C\u2049\u2122'
        '\u2139\u2194-\u2199\u21A9-\u21AA\u2B05-\u2B07\u2B1B-\u2B1C\u2B50\u2B55\u3030\u303D\u3297\u3299]'
    )
    credit_rows = {n: r for n, r in d.credits}
    for n, line in enumerate(d.lines, 1):
        row = credit_rows.get(n)
        outside = ' | '.join(row[:6] + row[7:]) if row and len(row) >= 7 else line
        if forbidden.search(outside):
            yield n, 'em dash or emoji outside Quoted words'


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--report', action='store_true', help='check a report without claims rules')
    parser.add_argument('paths', nargs='+')
    args = parser.parse_args(argv)
    paths = collect_paths(args.paths, parser)
    failed = 0
    for path in paths:
        try:
            d = Document(path, path.read_text(encoding='utf-8'))
        except (OSError, UnicodeError) as error:
            parser.error(f'cannot read {path}: {error}')
        rules = [(T01, {}), (T02, {}), (T03, {}), (T04, {}), (T05, {'report': args.report}), (T07, {'report': args.report}), (T11, {}), (T13, {})]
        if not args.report:
            rules += [(T06, {}), (T08, {}), (T09, {}), (T10, {}), (T12, {})]
        errors = [(n, rule.__name__, message) for rule, kwargs in rules for n, message in rule(d, **kwargs)]
        for n, rule, message in sorted(errors, key=lambda x: (x[0], x[1])):
            print(f'FAIL {path}:{n}: {rule} {message}')
        body = '\n'.join(d.lines[:max(0, d.credits_start - 1)]) if args.report else '\n'.join(m[2] for _, m in d.claims)
        cited = {'S' + number for number in SOURCE.findall(body)}
        for n, row in d.credits:
            if row[0] not in cited:
                print(f'WARN {path}:{n}: {row[0]} is not cited')
        if errors:
            failed += 1
        else:
            detail = 'report' if args.report else f'claims {len(d.claims)} (' + ', '.join(f'{name} {d.counts[name]}' for name in LABELS) + ')'
            print(f'OK   {path}: {detail}, sources {len(d.credits)}')
    print(f'Files {len(paths)}, failed {failed}')
    return int(bool(failed))


if __name__ == '__main__':
    sys.exit(main())

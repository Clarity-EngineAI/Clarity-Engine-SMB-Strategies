#!/usr/bin/env python3
"""Sentence wrap tool. CE-S307-LOGOKIT-20261028-9d2c, Stage 5 Part A1. Proposal, not approved.

Applies the brand kit sentence wrap rule to HTML pages, in place:
  1. In any text block with two or more sentences, each sentence goes inside
     <span class="sent">. kit.css styles it inline-block, so a sentence that will
     not fit on the rest of a line moves down whole instead of leaving its first
     words at the end of the line.
  2. A number and its unit, and other pairs that belong together (10 mm, 48 px,
     Step 2, Kia ora), are joined with a non-breaking space.
  3. The last two words of every sentence are joined, so no word sits alone on the
     last line.

Usage:  python3 wrap_sentences.py page.html [more.html ...]
        python3 wrap_sentences.py --strip page.html   (undo, then run again)
Safe to run twice: blocks that already hold class="sent" are left alone, and joins
that already exist are not doubled. Blocks marked data-wrapcheck="skip" (deliberate
bad examples) are left exactly as written; put the mark on each such block.
Then run wrap_check.html, which measures the result. This script does the work;
the checker proves it.
"""
import re
import sys

NB = '&nbsp;'
BLOCKS = r'p|li|dd|dt|td|th|h1|h2|h3|h4|figcaption|blockquote|label|button|a'
UNITS = (r'mm|cm|px|pt|em|H|kB|KB|MB|GB|percent|per\s+cent|%|x|'
         r'months?|weeks?|days?|hours?|minutes?|mins|seconds?|years?|'
         r'people|staff|pages?|steps?|slides?|colours?|frames?|sessions?|times|am|pm|'
         r'January|February|March|April|May|June|July|August|September|October|November|December')
PREFIX = (r'Step|step|Steps|Part|part|Stage|stage|Section|section|Rule|rule|rules|Page|page|'
          r'Option|option|Chapter|chapter|Figure|Level|Week|week|Month|month|Day|day|No\.')
PHRASES = ['Kia ora', 'Ngā mihi', 'New Zealand', 'Clarity Engine', 'Tidal ink', 'Kōwhai pressed',
           'Deep red']
VOID = {'br', 'img', 'wbr', 'input', 'hr', 'meta', 'link', 'source'}

# Pairs inside a run of plain text (no tags). Order matters.
PAIR_RES = [
    (re.compile(r'(\d)\s+x\s+(?=\d)'), lambda m: m.group(1) + NB + 'x' + NB),          # 1920 x 1080
    (re.compile(r'(\d)\s+to\s+1\b'), lambda m: m.group(1) + NB + 'to' + NB + '1'),      # 4.5 to 1
    (re.compile(r'(\d[\d.,]*)\s+(?=(?:' + UNITS + r')\b)'), lambda m: m.group(1) + NB),  # 10 mm, 6 months, 28 October
    (re.compile(r'\b(' + PREFIX + r')\s+(?=(?:\d+|[A-Z])\b)'), lambda m: m.group(1) + NB),  # Step 2, Part A
    (re.compile(r'(\$\d[\d,]*)\s+(?=(?:a|per|each)\b)'), lambda m: m.group(1) + NB),     # $95 a month
]
MONTH_YEAR = re.compile(r'\b(January|February|March|April|May|June|July|August|September|October|November|December)\s+(?=\d{4}\b)')
SENT_END = re.compile(r'(?<=[.!?])(["”’)]?)(\s+)(?=["“‘(]?[A-Z0-9ĀĒĪŌŪ])')
ABBREV = re.compile(r'(?:\b(?:e\.g|i\.e|etc|No|vs|Mr|Mrs|Ms|Dr|St)\.)$')


def join_pairs(text, heading=False):
    for rx, rep in PAIR_RES:
        text = rx.sub(rep, text)
    text = MONTH_YEAR.sub(lambda m: m.group(1) + NB, text)
    for ph in ([] if heading else PHRASES):   # in a large heading a joined name can be too wide
        text = re.sub(r'\s+'.join(re.escape(w) for w in ph.split(' ')), ph.replace(' ', NB), text)
    return text


TOKEN = re.compile(r'(<[^>]+>)')


def tokens(html):
    return [t for t in TOKEN.split(html) if t != '']


def tag_info(t):
    m = re.match(r'<\s*(/)?\s*([a-zA-Z0-9]+)', t)
    if not m:
        return None, None
    return (m.group(1) == '/'), m.group(2).lower()


def split_sentences(inner):
    """Return the inner HTML cut into sentences, cutting only where no inline tag is open."""
    parts, cur, depth = [], '', 0
    for t in tokens(inner):
        if t.startswith('<'):
            closing, name = tag_info(t)
            if name and name not in VOID and not t.endswith('/>'):
                depth += -1 if closing else 1
            cur += t
            continue
        if depth > 0:
            cur += t
            continue
        pos = 0
        for m in SENT_END.finditer(t):
            head = cur + t[pos:m.start()] + m.group(1)
            if ABBREV.search(head.rstrip('"”’)')):
                continue
            if re.fullmatch(r'\s*(?:\d+|[A-Za-z]|[ivx]+)\.', TOKEN.sub('', head)):
                continue    # a list number such as "6." or "b." is not a sentence
            parts.append(head)
            cur = ''
            pos = m.end()
        cur += t[pos:]
    if cur.strip():
        parts.append(cur)
    return parts


def join_last_two(piece, limit=28):
    """Join the last two words with a non-breaking space when both sit in plain text."""
    toks = tokens(piece)
    for i in range(len(toks) - 1, -1, -1):
        t = toks[i]
        if t.startswith('<'):
            closing, name = tag_info(t)
            if name in ('br',):
                return piece
            continue
        if not t.strip():
            continue
        if re.search(r'&nbsp;[^\s&]*\s*$', t):
            return piece    # last two words already joined (or a pair rule did it): leave alone
        m = re.search(r'(\S+)[ \t\n]+(\S+)(\s*)$', t)
        if m and '&nbsp;' not in m.group(1) and len(m.group(1)) + len(m.group(2)) <= limit:
            toks[i] = t[:m.start()] + m.group(1) + NB + m.group(2) + m.group(3)
        return ''.join(toks)
    return piece


def process_inner(inner, heading=False):
    if 'class="sent"' in inner:
        return inner, False
    toks = tokens(inner)
    toks = [t if t.startswith('<') else join_pairs(t, heading) for t in toks]
    limit = 16 if heading else 28     # 16 characters still fit a 40 px heading on a 375 px phone; 28 fit a 280 px column at 17 px
    inner2 = ''.join(toks)
    parts = split_sentences(inner2)
    if len(parts) >= 2:
        out = []
        for p in parts:
            lead = re.match(r'\s*', p).group(0)
            out.append(lead + '<span class="sent">' + join_last_two(p.strip(), limit) + '</span>')
        inner2 = ' '.join(x.strip() for x in out)
    elif parts:
        inner2 = join_last_two(inner2, limit)
    return inner2, inner2 != inner


BLOCK_RE = re.compile(r'<(' + BLOCKS + r')(\s[^>]*)?>(.*?)</\1>', re.S)


def process(html):
    changed = 0
    # Leave <style>, <script> and <title> alone.
    keep = re.compile(r'(<style.*?</style>|<script.*?</script>|<title>.*?</title>|<head>.*?</head>)', re.S)
    chunks = keep.split(html)

    def fix(m):
        nonlocal changed
        tag, attrs, inner = m.group(1), m.group(2) or '', m.group(3)
        if 'data-wrapcheck="skip"' in attrs:
            return m.group(0)
        if re.search(r'<(p|div|ul|ol|table|li|h[1-4]|figure|section)[\s>]', inner):
            # A container holding other blocks: work on the blocks inside it.
            return '<' + tag + attrs + '>' + BLOCK_RE.sub(fix, inner) + '</' + tag + '>'
        new, did = process_inner(inner, heading=tag in ('h1', 'h2', 'h3', 'h4'))
        changed += did
        return '<' + tag + attrs + '>' + new + '</' + tag + '>'

    out = []
    for c in chunks:
        out.append(c if keep.fullmatch(c) else BLOCK_RE.sub(fix, c))
    return ''.join(out), changed


def strip(html):
    """Undo the tool: remove sentence spans and every &nbsp; in the body text."""
    keep = re.compile(r'(<style.*?</style>|<script.*?</script>|<head>.*?</head>|<pre.*?</pre>)', re.S)
    out = []
    for c in keep.split(html):
        if keep.fullmatch(c):
            out.append(c)
            continue
        res, stack = [], []
        for t in tokens(c):
            if t.startswith('<'):
                closing, name = tag_info(t)
                if name == 'span' and not closing:
                    stack.append('class="sent"' in t)
                    if stack[-1]:
                        continue
                elif name == 'span' and closing and stack:
                    if stack.pop():
                        continue
                res.append(t)
            else:
                res.append(t.replace('&nbsp;', ' '))
        out.append(''.join(res))
    return ''.join(out)


if __name__ == '__main__':
    if sys.argv[1:2] == ['--strip']:
        for path in sys.argv[2:]:
            with open(path, encoding='utf-8') as f:
                src = f.read()
            with open(path, 'w', encoding='utf-8') as f:
                f.write(strip(src))
            print(f'{path}: stripped')
        sys.exit()
    for path in sys.argv[1:]:
        with open(path, encoding='utf-8') as f:
            src = f.read()
        new, n = process(src)
        if new != src:
            with open(path, 'w', encoding='utf-8') as f:
                f.write(new)
        print(f'{path}: {n} blocks changed')

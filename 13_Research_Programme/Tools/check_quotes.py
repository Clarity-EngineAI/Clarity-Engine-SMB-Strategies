#!/usr/bin/env python3
"""Read-only quote checker. Not checked: source reliability or factual truth."""
import argparse
from collections import Counter
from html.parser import HTMLParser
import math
from pathlib import Path
import random
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

# Prevent local imports from creating __pycache__ files.
sys.dont_write_bytecode = True
from check_topic import Document, collect_paths, table_rows


class TextParser(HTMLParser):
    """Keep visible text and ignore script/style contents."""
    BLOCKS = {'address', 'article', 'aside', 'blockquote', 'br', 'dd', 'div', 'dl',
              'dt', 'footer', 'h1', 'h2', 'h3', 'h4', 'h5', 'h6', 'header', 'hr',
              'li', 'main', 'nav', 'ol', 'p', 'pre', 'section', 'table', 'td', 'th',
              'tr', 'ul'}

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.hidden = []
        self.chunks = []

    def handle_starttag(self, tag, attrs):
        if tag in ('script', 'style'):
            self.hidden.append(tag)
        elif not self.hidden and tag in self.BLOCKS:
            self.chunks.append(' ')

    def handle_endtag(self, tag):
        if self.hidden:
            if tag == self.hidden[-1]:
                self.hidden.pop()
        elif tag in self.BLOCKS:
            self.chunks.append(' ')

    def handle_data(self, data):
        if not self.hidden:
            self.chunks.append(data)


def page_text(html):
    parser = TextParser()
    parser.feed(html)
    parser.close()
    return ''.join(parser.chunks)


def normalise(text):
    return ' '.join(text.translate(str.maketrans({'\u201c': '"', '\u201d': '"', '\u2018': "'", '\u2019': "'", '\u00a0': ' '})).split()).casefold()


class PoliteRedirect(urllib.request.HTTPRedirectHandler):
    def __init__(self, fetcher):
        self.fetcher = fetcher

    def redirect_request(self, req, fp, code, msg, headers, newurl):
        redirected = super().redirect_request(req, fp, code, msg, headers, newurl)
        if redirected is not None:
            self.fetcher.wait(urllib.parse.urlsplit(redirected.full_url).hostname)
        return redirected


class Fetcher:
    def __init__(self, timeout):
        self.timeout = timeout
        self.cache = {}
        self.last_request = {}

    def wait(self, host):
        now = time.monotonic()
        if host in self.last_request:
            delay = 1.0 - (now - self.last_request[host])
            if delay > 0:
                time.sleep(delay)
        self.last_request[host] = time.monotonic()

    def fetch(self, url):
        if url in self.cache:
            return self.cache[url]
        result = None
        try:
            self.wait(urllib.parse.urlsplit(url).hostname)
            request = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0 (compatible; Python urllib)'})
            # Use an opener for redirects so each redirected request is also paced.
            opener = urllib.request.build_opener(PoliteRedirect(self))
            with opener.open(request, timeout=self.timeout) as response:
                if response.status == 200:
                    raw = response.read()
                    html = raw.decode(response.headers.get_content_charset() or 'utf-8', errors='replace')
                    text = normalise(page_text(html))
                    if len(text.split()) >= 200:
                        result = text
                self.cache[response.geturl()] = result
        except urllib.error.HTTPError as error:
            error.close()
        except (OSError, ValueError, LookupError, urllib.error.URLError):
            pass
        self.cache[url] = result
        return result


def read_hand_checks(path, parser):
    if path is None:
        return []
    try:
        lines = Path(path).read_text(encoding='utf-8').splitlines()
    except (OSError, UnicodeError) as error:
        parser.error(f'cannot read hand checks: {error}')
    entries = []
    for i, line in enumerate(lines):
        if not re.fullmatch(r'#{1,6}\s+(?:[0-9]+\.\s+)?Quotes checked by hand\s*', line):
            continue
        level = len(line) - len(line.lstrip('#'))
        end = next((j for j in range(i + 1, len(lines)) if re.match(r'#{1,' + str(level) + r'}\s', lines[j])), len(lines))
        for _, row in table_rows(lines, i + 1, end):
            if len(row) == 5 and re.fullmatch(r'S[0-9]+', row[1]):
                entries.append((row[0].strip('`'), row[1], normalise(row[4])))
    return entries


def hand_matches(entries, path, source, quote, all_paths):
    """Full paths must match; bare names are accepted only when unambiguous."""
    for filename, number, sentence in entries:
        if number != source or quote not in sentence:
            continue
        candidate = Path(filename)
        if candidate.is_absolute():
            match = candidate.resolve() == path.resolve()
        elif len(candidate.parts) == 1:
            match = path.name == filename and sum(p.name == filename for p in all_paths) == 1
        else:
            # Hand-off files normally use paths from the worktree root.
            match = candidate.resolve() == path.resolve()
        if match:
            return True
    return False


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('paths', nargs='+')
    parser.add_argument('--timeout', type=float, default=20)
    parser.add_argument('--hand-checks')
    parser.add_argument('--list-sample', type=int, metavar='N')
    parser.add_argument('--seed', type=int, default=0, metavar='K')
    args = parser.parse_args(argv)
    if not math.isfinite(args.timeout) or args.timeout <= 0:
        parser.error('--timeout must be a finite positive number')
    if args.list_sample is not None and args.list_sample < 1:
        parser.error('--list-sample must be positive')
    paths = collect_paths(args.paths, parser)
    hand = read_hand_checks(args.hand_checks, parser)
    documents = []
    for path in paths:
        try:
            doc = Document(path, path.read_text(encoding='utf-8'))
        except (OSError, UnicodeError) as error:
            parser.error(f'cannot read {path}: {error}')
        for n, row in doc.credits:
            if len(row) != 7 or not re.fullmatch(r'S[0-9]+', row[0]) or not row[6].startswith('"') or not row[6].endswith('"') or not row[6][1:-1].strip():
                parser.error(f'{path}:{n}: malformed Research credits row; run check_topic.py first')
        documents.append(doc)
    if args.list_sample is not None:
        rng = random.Random(args.seed)
        for doc in documents:
            rows = doc.credits
            chosen = set(range(len(rows))) if len(rows) <= 20 else set(rng.sample(range(len(rows)), min(args.list_sample, len(rows))))
            chosen.update(i for i, (_, row) in enumerate(rows) if re.search(r'\$|\b(?:NZD|AUD|USD)\b', row[6], re.I))
            for i in sorted(chosen):
                row = rows[i][1]
                print(f'SAMPLE {doc.path} {row[0]} {row[3]}')
        return 0
    fetcher = Fetcher(args.timeout)
    totals = Counter()
    for doc in documents:
        for _, row in doc.credits:
            source, _, _, url, _, _, quoted = row
            quote = normalise(quoted[1:-1])
            try:
                host = urllib.parse.urlsplit(url).hostname or ''
            except ValueError:
                host = ''
            if host == 'example.com' or host.endswith('.example.com'):
                result = 'SKIPPED (format example)'
            else:
                page = fetcher.fetch(url)
                result = 'UNREACHABLE' if page is None else ('FOUND' if quote in page else 'NOT FOUND')
                if result in ('NOT FOUND', 'UNREACHABLE') and hand_matches(hand, doc.path, source, quote, paths):
                    result = 'FOUND BY HAND'
            totals[result] += 1
            print(f'{result} {doc.path} {source} {url}')
    summary = f"Quotes {sum(totals.values())}: found {totals['FOUND']}, found by hand {totals['FOUND BY HAND']}, not found {totals['NOT FOUND']}, unreachable {totals['UNREACHABLE']}"
    if totals['SKIPPED (format example)']:
        summary += f", skipped {totals['SKIPPED (format example)']}"
    print(summary)
    return int(bool(totals['NOT FOUND'] or totals['UNREACHABLE']))


if __name__ == '__main__':
    sys.exit(main())

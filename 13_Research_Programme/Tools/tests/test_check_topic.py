"""Layout checks use temporary copies, never edited reference files."""
import contextlib
import io
from pathlib import Path
import sys
import tempfile
import unittest

TOOLS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(TOOLS))
import check_topic as topic

EXAMPLE = TOOLS.parent / 'Format_Reference_Pack/01_topic-file-example.md'


class TopicTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name) / '13_Research_Programme'
        self.path = self.root / 'Knowledge/Example/a02-desktop-app.md'
        self.path.parent.mkdir(parents=True)
        self.good = EXAMPLE.read_text().split('\n', 2)[2]
        shots = self.root / 'Live_Tests/Example'
        shots.mkdir(parents=True)
        (shots / 'a02-step-03.png').write_bytes(b'fixture')

    def check(self, text=None, report=False):
        self.path.write_text(self.good if text is None else text)
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            result = topic.main((['--report'] if report else []) + [str(self.path)])
        return result, out.getvalue()

    def broken(self, rule, old, new):
        result, output = self.check(self.good.replace(old, new, 1))
        self.assertEqual(result, 1, output)
        self.assertRegex(output, rf'FAIL .*:\d+: {rule} ')

    def test_good_topic(self):
        result, output = self.check()
        self.assertEqual(result, 0, output)
        self.assertIn('claims 7 (Verified live 1, Documented 4, Reported 1, Unconfirmed 1), sources 5', output)

    def test_reference_pack(self):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            result = topic.main([str(EXAMPLE)])
        self.assertEqual(result, 0, out.getvalue())
        self.assertIn('claims 7 (Verified live 1, Documented 4, Reported 1, Unconfirmed 1), sources 5', out.getvalue())

    def test_T01_title(self):
        self.broken('T01', '# a02', 'a02')

    def test_T02_plain_words(self):
        self.broken('T02', 'In plain words:', 'Summary:')

    def test_T03_header(self):
        self.broken('T03', '| Provider |', '| Supplier |')
        self.broken('T03', '| Used by | none yet |', '| Used by | |')
        self.broken('T03', '| Topic | a02 Desktop app |\n| Provider | Examplo (made up) |', '| Provider | Examplo (made up) |\n| Topic | a02 Desktop app |')

    def test_T04_dates(self):
        self.broken('T04', '| Re-check by | 2026-12-20 |', '| Re-check by | 2026-11-20 |')
        self.broken('T04', '| Researched on | 2026-11-20 |', '| Researched on | 2026-02-30 |')

    def test_T05_parts(self):
        self.broken('T05', '## Needs live test', '## Missing')
        self.broken('T05', '## Needs live test', '## Not checked')

    def test_T06_claims(self):
        self.broken('T06', '3. The app', '4. The app')
        self.broken('T06', '[Documented] [S1]', '[Documented] [Reported] [S1]')
        self.broken('T06', '[Documented] [S1]', '[Documented] [S1] trailing text')
        a = self.good.index('## Claims') + len('## Claims')
        b = self.good.index('## What it means')
        result, output = self.check(self.good[:a] + '\n\n' + self.good[b:])
        self.assertEqual(result, 1)
        self.assertIn('T06', output)

    def test_T07_sources(self):
        self.broken('T07', '[Documented] [S1]', '[Documented]')
        self.broken('T07', '[Reported] [S5]', '[Reported] [S99]')

    def test_T08_settle(self):
        self.broken('T08', '   Would settle it:', 'Would settle it:')

    def test_T09_live(self):
        for old, new in [('Mac, Examplo', 'Linux, Examplo'), ('4.2.1,', 'unknown,'), ('2026-11-22,', 'yesterday,'), ('a02-step-03.png]', 'absent.png]')]:
            self.broken('T09', old, new)
        (self.root / 'Live_Tests/Example/a02-step-03.png').unlink()
        result, output = self.check()
        self.assertEqual(result, 1)
        self.assertIn('T09', output)

    def test_T10_counts(self):
        self.broken('T10', 'Documented 4,', 'Documented 5,')

    def test_T11_credits(self):
        for old, new in [('| S1 | Examplo Help |', '| S1 | |'), ('https://example.com/help/install', 'http://example.com/help/install'), ('"Examplo Desk runs on macOS 15 or later and on Windows 11."', '"Too short"'), ('"Examplo Desk runs on macOS 15 or later and on Windows 11."', '"Words omitted... from this quote"'), ('| S1 | Examplo Help |', '| S1 | Extra | Examplo Help |'), ('Windows 11.\" |', 'Windows 11.\" ||')]:
            self.broken('T11', old, new)

    def test_T12_filename(self):
        self.path = self.path.with_name('wrong.md')
        result, output = self.check()
        self.assertEqual(result, 1)
        self.assertIn('T12', output)
        self.path = self.path.with_name('e-adoption.md')
        self.assertEqual(self.check()[0], 0)

    def test_T13_punctuation(self):
        for char in ('\u2014', '\U0001f600', '\u2764\ufe0f'):
            self.broken('T13', 'In plain words:', 'In plain words: ' + char)
        result, output = self.check(self.good.replace('"Examplo Desk runs', '"Examplo \u2014 \U0001f600 Desk runs'))
        self.assertEqual(result, 0, output)
        self.broken('T13', '| S1 | Examplo Help |', '| S1 | Examplo \u2014 Help |')
        result, output = self.check(self.good.replace('In plain words:', 'In plain words: \u2192 \u2713'))
        self.assertEqual(result, 0, output)

    def test_uncited_warning(self):
        result, output = self.check(self.good.replace('[S1]', '[S2]', 1))
        self.assertEqual(result, 0, output)
        self.assertIn('WARN', output)

    def test_report(self):
        a, b = self.good.index('## Claims'), self.good.index('## Not checked')
        report = self.good[:a] + '## Findings\n\nA finding. [S1]\n\n' + self.good[b:]
        result, output = self.check(report, report=True)
        self.assertEqual(result, 0, output)
        self.assertIn('report, sources 5', output)
        result, output = self.check(report.replace('[S1]', '[S99]'), report=True)
        self.assertEqual(result, 1)
        self.assertIn('T07', output)

    def test_empty_credits(self):
        text = self.good[:self.good.index('## Claims')] + '''## Claims

1. It is unknown. [Unconfirmed]
   Would settle it: a test.

## What it means for CE

None.

## Needs live test

A test.

## Not checked

Everything.

[Back to index](INDEX.md)

## Research credits
'''
        text = text.replace('Verified live 1, Documented 4, Reported 1, Unconfirmed 1', 'Verified live 0, Documented 0, Reported 0, Unconfirmed 1')
        self.assertEqual(self.check(text)[0], 0)

    def test_folder_skips_and_deduplication(self):
        self.check()
        for name in ('INDEX.md', 'GLOSSARY.md', 'PROJECT_INSTRUCTIONS.md', '_Inbox/broken.md'):
            p = self.path.parent / name
            p.parent.mkdir(exist_ok=True)
            p.write_text('not a topic')
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = topic.main([str(self.path.parent), str(self.path)])
        self.assertEqual(code, 0, out.getvalue())
        self.assertIn('Files 1, failed 0', out.getvalue())

    def test_usage_errors(self):
        with contextlib.redirect_stderr(io.StringIO()):
            with self.assertRaises(SystemExit) as error:
                topic.main([str(self.path.parent / 'absent.md')])
        self.assertEqual(error.exception.code, 2)

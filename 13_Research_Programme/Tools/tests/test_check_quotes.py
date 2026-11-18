"""All HTTP traffic stays on a local test server."""
import contextlib
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import io
from pathlib import Path
import socket
import sys
import tempfile
import threading
import unittest
from unittest.mock import patch

TOOLS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(TOOLS))
import check_quotes as quotes


class Handler(BaseHTTPRequestHandler):
    requests = []

    def do_GET(self):
        type(self).requests.append(self.path)
        if self.path == '/redirect':
            self.send_response(302)
            self.send_header('Location', '/found')
            self.end_headers()
            return
        self.send_response(404 if self.path == '/missing' else 200)
        self.send_header('Content-Type', 'text/html; charset=utf-8')
        self.end_headers()
        text = {
            '/found': 'The clear words are here.',
            '/split': 'The <b>clear</b> words are here.',
            '/curly': 'The \u201cclear words\u201d aren\u2019t hidden.',
            '/script': '<script>The clear words are here.</script><style>The clear words are here.</style>',
            '/different': 'The cloudy words are here.',
            '/short': 'The clear words are here.',
        }.get(self.path, 'Missing')
        if self.path != '/short':
            text += ' filler' * 220
        self.wfile.write(('<html><body>' + text + '</body></html>').encode())

    def log_message(self, *args):
        pass


class QuoteTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = ThreadingHTTPServer(('127.0.0.1', 0), Handler)
        cls.thread = threading.Thread(target=cls.server.serve_forever, daemon=True)
        cls.thread.start()
        cls.url = f'http://127.0.0.1:{cls.server.server_port}'

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.server.server_close()
        cls.thread.join()

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.file = Path(self.temp.name) / 'a01-test.md'
        self.hand = Path(self.temp.name) / 'hand.md'
        Handler.requests.clear()
        # Keep the suite quick; rate limiting itself has a separate clock test.
        self.sleep = patch.object(quotes.time, 'sleep')
        self.sleep.start()
        self.addCleanup(self.sleep.stop)

    def document(self, rows):
        self.file.write_text('## Research credits\n\n| No. | Publisher or author | Title | URL | Page dated | Date read | Quoted words |\n|---|---|---|---|---|---|---|\n' + '\n'.join(f'| S{i} | Local | Page | {url} | not shown | 2026-11-20 | "{quote}" |' for i, (url, quote) in enumerate(rows, 1)))

    def run_check(self, endpoint, quoted='The clear words are here.', extra=()):
        self.document([(endpoint if '://' in endpoint else self.url + endpoint, quoted)])
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            result = quotes.main([str(self.file), *extra])
        return result, out.getvalue()

    def test_found(self):
        result, output = self.run_check('/found')
        self.assertEqual(result, 0, output)
        self.assertIn(f'FOUND {self.file} S1 ', output)

    def test_tag_split(self):
        self.assertEqual(self.run_check('/split')[0], 0)

    def test_curly_quotes(self):
        self.assertEqual(self.run_check('/curly', 'the "clear words" aren\'t hidden.')[0], 0)

    def test_script_and_style_do_not_match(self):
        result, output = self.run_check('/script')
        self.assertEqual(result, 1)
        self.assertIn('NOT FOUND ', output)

    def test_one_word_difference(self):
        result, output = self.run_check('/different')
        self.assertEqual(result, 1)
        self.assertIn('NOT FOUND ', output)

    def test_404(self):
        result, output = self.run_check('/missing')
        self.assertEqual(result, 1)
        self.assertIn('UNREACHABLE ', output)

    def test_short_page_even_if_quote_matches(self):
        result, output = self.run_check('/short')
        self.assertEqual(result, 1)
        self.assertIn('UNREACHABLE ', output)

    def test_closed_port(self):
        with socket.socket() as sock:
            sock.bind(('127.0.0.1', 0))
            port = sock.getsockname()[1]
        result, output = self.run_check(f'http://127.0.0.1:{port}/', extra=('--timeout', '0.1'))
        self.assertEqual(result, 1)
        self.assertIn('UNREACHABLE ', output)

    def hand_file(self, sentence, heading='## 6. Quotes checked by hand', filename='a01-test.md'):
        self.hand.write_text(f'{heading}\n\n| Topic file | Source | Opened with | Date | Sentence around the quote, pasted from the page |\n|---|---|---|---|---|\n| `{filename}` | S1 | Browser | 2026-11-20 | "{sentence}" |\n\n## 7. Open items\n')

    def test_hand_check_accepted(self):
        self.hand_file('The clear words are here. More context.')
        for endpoint in ('/different', '/missing'):
            result, output = self.run_check(endpoint, extra=('--hand-checks', str(self.hand)))
            self.assertEqual(result, 0, output)
            self.assertIn('FOUND BY HAND ', output)

    def test_hand_check_refused(self):
        for sentence, heading, filename in [('The cloudy words are here.', '## 6. Quotes checked by hand', self.file.name), ('The clear words are here.', '## Other section', self.file.name), ('The clear words are here.', '## 6. Quotes checked by hand', 'other.md')]:
            self.hand_file(sentence, heading, filename)
            result, output = self.run_check('/different', extra=('--hand-checks', str(self.hand)))
            self.assertEqual(result, 1, output)
            self.assertNotIn('FOUND BY HAND ', output)

    def test_example_never_fetched(self):
        with patch.object(quotes.urllib.request.OpenerDirector, 'open', side_effect=AssertionError('external fetch')):
            result, output = self.run_check('https://example.com/fake')
        self.assertEqual(result, 0)
        self.assertIn('SKIPPED (format example)', output)
        self.assertIn(', skipped 1', output)

    def test_url_cache_and_redirect(self):
        self.document([(self.url + '/redirect', 'The clear words are here.')] * 2 + [(self.url + '/found', 'The clear words are here.')])
        with contextlib.redirect_stdout(io.StringIO()):
            result = quotes.main([str(self.file)])
        self.assertEqual(result, 0)
        self.assertEqual(Handler.requests, ['/redirect', '/found'])

    def test_normalisation(self):
        self.assertEqual(quotes.normalise('A\u00a0 B\n\u201cC\u201d\u2019'), 'a b "c"\'')
        self.assertEqual(quotes.normalise(quotes.page_text('<p>one</p><p>two</p>')), 'one two')
        self.assertEqual(quotes.page_text('The cl<b>ear</b> words are here.'), 'The clear words are here.')
        self.assertEqual(quotes.page_text('A &amp; B &amp;lt;'), 'A & B &lt;')

    def test_sample(self):
        self.document([('https://example.com/' + str(i), 'A price NZD 20' if i == 29 else 'Some clear words') for i in range(30)])
        results = []
        with patch.object(quotes.urllib.request.OpenerDirector, 'open', side_effect=AssertionError('sampling fetched')):
            for _ in range(2):
                out = io.StringIO()
                with contextlib.redirect_stdout(out):
                    self.assertEqual(quotes.main([str(self.file), '--list-sample', '3', '--seed', '42']), 0)
                results.append(out.getvalue())
        self.assertEqual(results[0], results[1])
        self.assertIn(' S30 ', results[0])
        self.document([('https://example.com/' + str(i), 'Some clear words') for i in range(20)])
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            quotes.main([str(self.file), '--list-sample', '3', '--seed', '42'])
        self.assertEqual(len(out.getvalue().splitlines()), 20)

    def test_rate_limit(self):
        fetcher = quotes.Fetcher(20)
        with patch.object(quotes.time, 'monotonic', side_effect=[10.0, 10.0, 10.2, 11.0]), patch.object(quotes.time, 'sleep') as sleep:
            fetcher.wait('example.com')
            fetcher.wait('example.com')
        sleep.assert_called_once()
        self.assertAlmostEqual(sleep.call_args.args[0], 0.8)

    def test_timeout_and_user_agent(self):
        with patch.object(quotes.urllib.request.OpenerDirector, 'open', side_effect=OSError('offline')) as opened:
            result, output = self.run_check('/found', extra=('--timeout', '3.5'))
        self.assertEqual(result, 1)
        self.assertEqual(opened.call_args.kwargs['timeout'], 3.5)
        self.assertTrue(opened.call_args.args[0].get_header('User-agent').startswith('Mozilla/'))

    def test_usage_errors(self):
        self.document([])
        for flags in (['--timeout', '0'], ['--list-sample', '-1'], ['--hand-checks', str(self.hand)]):
            with contextlib.redirect_stderr(io.StringIO()):
                with self.assertRaises(SystemExit) as error:
                    quotes.main([str(self.file), *flags])
            self.assertEqual(error.exception.code, 2)

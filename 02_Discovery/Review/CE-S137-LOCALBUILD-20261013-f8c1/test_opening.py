"""Opening and recovery checks using isolated neutral records."""
from pathlib import Path
import tempfile
import threading
import unittest
import urllib.error
import urllib.request

import launch
import server


class OpeningTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.data = Path(self.temp.name) / 'record.sqlite3'
        self.http = server.make_server(self.data, 0)
        self.thread = threading.Thread(target=self.http.serve_forever, daemon=True)
        self.thread.start()
        self.port = self.http.server_port
        self.opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))

    def tearDown(self):
        self.http.shutdown()
        self.thread.join()
        self.http.server_close()
        self.http.app.store.db.close()
        self.temp.cleanup()

    def request(self, path):
        return self.opener.open(f'http://127.0.0.1:{self.port}{path}')

    def test_reopen_health_has_no_keys_or_answers_and_checks_record(self):
        self.assertTrue(launch.health(self.port, self.data))
        self.assertFalse(launch.health(self.port, self.data.with_name('other.sqlite3')))
        with self.request('/health') as response:
            body = response.read().decode()
        self.assertNotIn(self.http.app.admin_key, body)
        self.assertNotIn(str(self.data), body)
        self.assertNotIn('answers', body)
        with self.assertRaises(urllib.error.HTTPError) as blocked:
            self.request('/api/record')
        self.assertEqual(blocked.exception.code, 403)
        blocked.exception.close()

    def test_duplicate_start_preserves_existing_key_and_record(self):
        before = self.data.with_suffix('.admin-key').read_bytes()
        with self.assertRaises(OSError):
            server.make_server(self.data, self.port)
        self.assertEqual(before, self.data.with_suffix('.admin-key').read_bytes())
        self.assertEqual(self.http.app.store.record()['revision'], 0)

    def test_invalid_link_shows_readable_help_without_authenticating(self):
        with self.assertRaises(urllib.error.HTTPError) as blocked:
            self.request('/access?key=invalid-neutral-value')
        error = blocked.exception
        try:
            self.assertEqual(error.code, 403)
            self.assertIn('text/html', error.headers['Content-Type'])
            text = error.read().decode()
            self.assertIn('This access link is invalid or has been withdrawn.', text)
            self.assertIn('Ask Brad for a new link', text)
            self.assertIn('brad@clarityengine.co.nz', text)
            # F5 3.3: an owner with a bad link never sees Brad's private setup steps.
            for private in ['For Brad', 'OPEN_FORM.command', 'Getting started', 'Set up once', 'Open form']:
                self.assertNotIn(private, text)
            self.assertNotIn('Set-Cookie', error.headers)
            self.assertEqual(len(self.http.app.sessions), 0)
        finally:
            error.close()

    def test_logo_exact_bytes_and_static_allowlist(self):
        with self.request('/assets/clarity-engine-logo.png') as response:
            self.assertEqual(response.headers['Content-Type'], 'image/png')
            self.assertEqual(response.read(), (server.ROOT / 'web/assets/clarity-engine-logo.png').read_bytes())
        for path in ['/.local/record.sqlite3', '/assets/../server.py']:
            with self.assertRaises(urllib.error.HTTPError) as blocked:
                self.request(path)
            self.assertEqual(blocked.exception.code, 403)
            blocked.exception.close()

    def test_reopen_script_does_not_grant_a_session(self):
        with self.request('/reopen.js') as response:
            self.assertIn('text/javascript', response.headers['Content-Type'])
            text=response.read().decode()
        self.assertIn("fetch('/api/session'",text)
        self.assertNotIn(self.http.app.admin_key,text)
        self.assertEqual(len(self.http.app.sessions),0)
        with self.assertRaises(urllib.error.HTTPError) as blocked:
            self.request('/api/session')
        self.assertEqual(blocked.exception.code,403)
        blocked.exception.close()

    def test_help_escapes_untrusted_text(self):
        html = server.opening_help('<script>bad</script>')
        self.assertNotIn('<script>', html)
        self.assertIn('&lt;script&gt;', html)


if __name__ == '__main__':
    unittest.main()

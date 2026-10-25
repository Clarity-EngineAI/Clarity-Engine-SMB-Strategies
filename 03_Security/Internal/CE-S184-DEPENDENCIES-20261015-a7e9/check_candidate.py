"""Neutral checks only. Never point this at client records or a recovery archive."""
import argparse
import hashlib
import importlib.util
import io
import json
import os
from pathlib import Path
import select
import signal
import socket
import sqlite3
import subprocess
import sys
import urllib.request
import zipfile


def run(candidate, fonts, fixture, evidence):
    os.umask(0o077)
    evidence.mkdir(mode=0o700)
    sys.path.insert(0, str(candidate.resolve()))
    import outputs
    import recovery_open
    from server import App
    checks = {}

    def check(name, condition):
        if not condition:
            raise AssertionError(name)
        checks[name] = True

    record = json.loads(fixture.read_text())
    record['answers']['business.name']['value'] = 'Te Kāinga Workshop'
    record['workflows'] = record['workflows'][:1]
    os.environ.pop('CE_RECOVERY_FONT_DIR', None)
    try:
        outputs._fonts()
    except outputs.ExportUnavailable:
        check('missing_explicit_fonts_refused', True)
    else:
        check('missing_explicit_fonts_refused', False)
    os.environ['CE_RECOVERY_FONT_DIR'] = str(fonts.resolve())
    font = outputs._fonts()
    check('all_ten_maori_macrons', all(ord(c) in font['glyphs'] for c in 'āēīōūĀĒĪŌŪ'))
    for format in ('html', 'json', 'pdf'):
        data, mime, name = outputs.report_export(record, format)
        check('report_' + format, bool(data) and name.endswith('.' + format))
        (evidence / name).write_bytes(data)
        if format == 'pdf':
            from pypdf import PdfReader
            text = '\n'.join(p.extract_text() for p in PdfReader(io.BytesIO(data)).pages)
            check('pdf_macron_text_preserved', 'Te Kāinga Workshop' in text)
    for format in ('text', 'svg', 'png', 'pdf', 'zip'):
        data, mime, name = outputs.diagram_bundle(record, format=format)
        with zipfile.ZipFile(io.BytesIO(data)) as archive:
            check('diagram_' + format, archive.testzip() is None and 'index.json' in archive.namelist())
            if format in ('png', 'pdf'):
                check(format + '_licence_carried', 'SIL OPEN FONT LICENSE' in archive.read('font-licence.txt').decode())
        (evidence / name).write_bytes(data)
    try:
        outputs._check_glyphs(['\U0001f680'], font, 'PDF')
    except outputs.ExportUnavailable:
        check('unsupported_glyph_refused_without_text_loss', True)
    else:
        check('unsupported_glyph_refused_without_text_loss', False)

    folder = evidence / 'neutral-working'
    folder.mkdir(mode=0o700)
    database = folder / 'neutral.sqlite3'
    app = App(database, 0)
    app.store.db.close()
    digest = hashlib.sha256(database.read_bytes()).hexdigest()
    check('explicit_protected_record_accepted', recovery_open.validate(database.resolve(), digest, candidate) == database.resolve())
    def refuses(name, path, fingerprint=digest):
        try:
            recovery_open.validate(path, fingerprint, candidate)
        except (ValueError, OSError, sqlite3.Error):
            check(name, True)
        else:
            check(name, False)
    refuses('relative_path_refused', Path('neutral.sqlite3'))
    refuses('missing_record_not_created', folder.resolve() / 'missing.sqlite3')
    check('missing_record_remains_absent', not (folder / 'missing.sqlite3').exists())
    refuses('wrong_fingerprint_refused', database.resolve(), '0' * 64)
    database.chmod(0o644)
    refuses('readable_by_others_refused', database.resolve())
    database.chmod(0o600)
    link = folder / 'linked.sqlite3'
    link.symlink_to(database.name)
    refuses('symlink_refused', link.resolve().parent / link.name)
    journal = Path(str(database) + '-wal')
    journal.write_bytes(b'neutral pending journal')
    refuses('pending_journal_refused', database.resolve())
    # This is disposable neutral test data created here, never an earlier copy.
    journal.unlink()
    before = database.read_bytes()
    sock = socket.socket()
    sock.bind(('127.0.0.1', 0))
    sock.listen()
    try:
        command = [sys.executable, str(candidate.resolve() / 'recovery_open.py'),
                   '--data', str(database.resolve()), '--expected-sha256', digest,
                   '--fonts', str(fonts.resolve()), '--no-open', '--port', str(sock.getsockname()[1])]
        completed = subprocess.run(command, capture_output=True, timeout=10)
        check('occupied_port_refused', completed.returncode != 0)
        check('occupied_port_no_record_change', database.read_bytes() == before)
    finally:
        sock.close()
    command[-1] = '0'
    process = subprocess.Popen(command, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    try:
        ready, _, _ = select.select([process.stdout], [], [], 10)
        check('neutral_service_ready', bool(ready))
        line = process.stdout.readline()
        import re
        match = re.search(r'http://127\.0\.0\.1:(\d+)/', line)
        check('loopback_only_address', bool(match))
        port = int(match.group(1))
        opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))
        with opener.open(f'http://127.0.0.1:{port}/health', timeout=3) as response:
            status = json.load(response)
        check('health_selects_exact_neutral_record', status['record_id'] == hashlib.sha256(str(database.resolve()).encode()).hexdigest())
        with opener.open(f'http://127.0.0.1:{port}/', timeout=3) as response:
            page = response.read().decode()
        check('opening_help_no_artwork_or_ordinary_shortcut', 'clarity-engine-logo' not in page and 'OPEN_FORM.command' not in page and 'Clarity Engine' in page)
        again = subprocess.run(command, capture_output=True, timeout=10)
        check('second_opener_same_record_refused', again.returncode != 0)
        process.send_signal(signal.SIGINT)
        stdout, stderr = process.communicate(timeout=5)
        check('safe_shutdown', process.returncode == 0)
        check('no_access_key_in_logs', 'key=' not in line + stdout + stderr)
        with socket.socket() as probe:
            check('service_closed', probe.connect_ex(('127.0.0.1', port)) != 0)
    finally:
        if process.poll() is None:
            process.terminate()
            process.wait(timeout=5)
    results = {'task': 'CE-S184-DEPENDENCIES-20261015-a7e9', 'scope': 'neutral candidate only on current Mac',
               'checks': checks, 'python': sys.version.split()[0],
               'limitations': ['No target-Mac test', 'No private records/archive', 'No Python/package installation test',
                               'No participant trial', 'Visual checks recorded separately']}
    return results


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    for name in ('candidate', 'fonts', 'fixture', 'evidence', 'result'):
        parser.add_argument('--' + name, required=True, type=Path)
    args = parser.parse_args()
    results = run(args.candidate, args.fonts, args.fixture, args.evidence)
    args.result.write_text(json.dumps(results, indent=2) + '\n')
    print(str(len(results['checks'])) + ' neutral checks passed.')

"""Clarity Engine: open an explicitly selected protected recovery working copy.

Operator checks source, copy authority, unsynced location and contents first.
This helper never extracts, copies, seeds, migrates or chooses a default record.
"""
import argparse
import fcntl
import hashlib
import os
from pathlib import Path
import re
import sqlite3
import stat
import sys
import webbrowser


def protected(path, directory=False):
    info = path.lstat()
    expected = stat.S_ISDIR if directory else stat.S_ISREG
    if not expected(info.st_mode) or info.st_uid != os.getuid() or info.st_mode & 0o077:
        raise ValueError('The selected record and its folder must belong only to your Mac account.')
    if not directory and info.st_nlink != 1:
        raise ValueError('Use a separate working copy, without linked files.')


def validate(data, fingerprint, app_root):
    if not data.is_absolute() or not re.fullmatch(r'[0-9a-f]{64}', fingerprint):
        raise ValueError('Select an absolute record path and its checked SHA-256 fingerprint.')
    if any(p.is_symlink() for p in (data, *data.parents)):
        raise ValueError('Use a direct record path, without symbolic links.')
    data = data.resolve(strict=True)
    if data.is_relative_to(app_root.resolve()):
        raise ValueError('Keep the recovery working record outside the app folder.')
    protected(data.parent, directory=True)
    protected(data)
    for suffix in ('-wal', '-shm', '-journal'):
        if Path(str(data) + suffix).exists():
            raise ValueError('Close the record first and check the complete saved copy.')
    key = data.with_suffix('.admin-key')
    if key.exists() or key.is_symlink():
        protected(key)
    if hashlib.sha256(data.read_bytes()).hexdigest() != fingerprint:
        raise ValueError('The working copy differs from the checked record. Stop and review it.')
    with sqlite3.connect(data.as_uri() + '?mode=ro', uri=True) as database:
        if database.execute('PRAGMA quick_check').fetchall() != [('ok',)]:
            raise ValueError('The working record did not pass the database check.')
        tables = {r[0] for r in database.execute("SELECT name FROM sqlite_master WHERE type='table'")}
        expected = {'revisions', 'settings', 'assignments', 'returns', 'conflicts', 'acceptances',
                    'collaboration_business', 'collaboration_responses', 'field_versions',
                    'field_locks', 'answer_changes', 'field_operations', 'sqlite_sequence'}
        if tables != expected:
            raise ValueError('This is not a complete Clarity Engine record. Stop and review it.')
    return data


def main(argv=None):
    os.umask(0o077)
    parser = argparse.ArgumentParser(description='Open a checked Clarity Engine recovery working copy')
    parser.add_argument('--data', required=True, type=Path)
    parser.add_argument('--expected-sha256', required=True)
    parser.add_argument('--fonts', required=True, type=Path)
    parser.add_argument('--port', type=int, default=0)
    parser.add_argument('--no-open', action='store_true')
    args = parser.parse_args(argv)
    if not 0 <= args.port <= 65535:
        raise ValueError('Choose a local port from 0 to 65535; 0 selects an unused address.')
    data = validate(args.data, args.expected_sha256, Path(__file__).parent)
    if not args.fonts.is_absolute():
        raise ValueError('Select the checked font folder using its absolute path.')
    os.environ['CE_RECOVERY_FONT_DIR'] = str(args.fonts)
    import outputs
    font = outputs._fonts()
    outputs._check_glyphs(['āēīōūĀĒĪŌŪ'], font, 'PDF/PNG')
    lock_path = data.with_suffix('.recovery-lock')
    descriptor = os.open(lock_path, os.O_RDWR | os.O_CREAT | os.O_NOFOLLOW, 0o600)
    try:
        protected(lock_path)
        fcntl.flock(descriptor, fcntl.LOCK_EX | fcntl.LOCK_NB)
        # Validate again after acquiring the per-record lock, before any app write.
        data = validate(data, args.expected_sha256, Path(__file__).parent)
        from server import make_server
        server = make_server(data, args.port)
        try:
            if not args.no_open:
                webbrowser.open(f'http://127.0.0.1:{server.server_port}/access?key={server.app.admin_key}')
            print(f'Clarity Engine ready at http://127.0.0.1:{server.server_port}/', flush=True)
            print('Keep this window open. Press Control-C here to stop.', flush=True)
            try:
                server.serve_forever()
            except KeyboardInterrupt:
                pass
        finally:
            server.server_close()
            server.app.store.db.close()
            print('Clarity Engine stopped.', flush=True)
    finally:
        os.close(descriptor)


if __name__ == '__main__':
    try:
        main()
    except (OSError, ValueError, sqlite3.Error):
        # Do not print paths, database contents, keys or exception tracebacks.
        print('Clarity Engine could not open this checked copy. Keep your files and ask Brad to review the recovery checks.', file=sys.stderr)
        sys.exit(1)

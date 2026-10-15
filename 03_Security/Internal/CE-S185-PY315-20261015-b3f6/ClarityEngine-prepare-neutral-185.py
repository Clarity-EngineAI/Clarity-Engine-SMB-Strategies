"""Clarity Engine neutral preparation. Run only after its exact scope is agreed.

Uses public checked source and new neutral records only. No private archive,
existing record, global package, shell setting or broad folder grant is used.
"""
import argparse
import hashlib
import json
import os
from pathlib import Path
import platform
import stat
import subprocess
import sys
import sysconfig
import zipfile


def checked_source(source, fingerprint):
    if hashlib.sha256(source.read_bytes()).hexdigest() != fingerprint:
        raise ValueError('The source ZIP fingerprint differs. Stop and review it.')
    with zipfile.ZipFile(source) as archive:
        if archive.testzip() is not None or len(archive.namelist()) != 20:
            raise ValueError('The source ZIP contents differ.')
        contents = json.loads(archive.read('ClarityEngineRecovery/PACKAGE_CONTENTS.json'))
        expected = {'ClarityEngineRecovery/' + name for name in contents}
        expected.add('ClarityEngineRecovery/PACKAGE_CONTENTS.json')
        if len(contents) != 19 or set(archive.namelist()) != expected:
            raise ValueError('The source ZIP has unexpected entries.')
        files = {}
        for name in sorted(expected):
            path = Path(name)
            if path.is_absolute() or '..' in path.parts or stat.S_ISLNK(archive.getinfo(name).external_attr >> 16):
                raise ValueError('The source ZIP contains an unsafe entry.')
            files[name] = archive.read(name)
        for name, digest in contents.items():
            if hashlib.sha256(files['ClarityEngineRecovery/' + name]).hexdigest() != digest:
                raise ValueError('A source payload fingerprint differs.')
        return files


def fresh_root(root, files):
    os.umask(0o077)
    if os.geteuid() == 0 or root != Path.home() / 'ClarityEngineRecovery/CE-S185-b3f6':
        raise ValueError('Use the agreed ordinary account and home-folder location.')
    if root.exists() or root.is_symlink() or any(p.is_symlink() for p in root.parents):
        raise ValueError('The new root must be absent and its path must not contain links.')
    parent = root.parent
    while not parent.exists():
        parent = parent.parent
    if parent.stat().st_uid != os.getuid():
        raise ValueError('The existing parent must belong to this account.')
    root.mkdir(parents=True, mode=0o700)
    for name in ('App', 'Evidence', 'Outputs'):
        (root / name).mkdir(mode=0o700)
    for name, data in files.items():
        destination = root / 'App' / name
        destination.parent.mkdir(parents=True, exist_ok=True, mode=0o700)
        with destination.open('xb') as stream:
            stream.write(data)


def main(argv=None):
    os.umask(0o077)
    parser = argparse.ArgumentParser(description='Prepare a new Clarity Engine neutral software check')
    parser.add_argument('--source', type=Path, required=True)
    parser.add_argument('--expected-sha256', required=True)
    parser.add_argument('--root', type=Path, required=True)
    parser.add_argument('--execute', action='store_true', help='Execute only after the concrete preparation scope is agreed')
    args = parser.parse_args(argv)
    if sys.version_info[:2] != (3, 15) or platform.machine() != 'arm64' or sysconfig.get_config_var('Py_GIL_DISABLED'):
        raise ValueError('Use standard Python 3.15 on native Apple silicon.')
    files = checked_source(args.source, args.expected_sha256)
    if not args.execute:
        print('Source checked. No folders created or packages installed. Review the preparation scope before execution.')
        return
    fresh_root(args.root, files)
    environment = args.root / 'Environment'
    app = args.root / 'App/ClarityEngineRecovery'
    subprocess.run([sys.executable, '-I', '-m', 'venv', str(environment)], check=True, timeout=120)
    python = environment / 'bin/python'
    with (args.root / 'Evidence/software-install.txt').open('x') as log:
        subprocess.run([str(python), '-I', '-m', 'pip', '--isolated', 'install',
                        '--index-url', 'https://pypi.org/simple/', '--only-binary=:all:',
                        '--no-deps', '--require-hashes', '--no-cache-dir', '--disable-pip-version-check',
                        '-r', str(app / 'requirements-macos-arm64-py315.txt')],
                       check=True, timeout=900, stdout=log, stderr=subprocess.STDOUT)
    subprocess.run([str(python), '-I', str(app / 'neutral_check.py'),
                    '--evidence', str(args.root / 'Evidence/neutral-01')], check=True)
    print('Neutral preparation finished. Keep all results and inspect the generated PDF and PNG.')


if __name__ == '__main__':
    try:
        main()
    except (OSError, ValueError, KeyError, zipfile.BadZipFile, subprocess.SubprocessError):
        print('Preparation stopped. Keep the source and any new preparation folder for review; do not delete or silently retry.', file=sys.stderr)
        sys.exit(1)

"""Read-only Clarity Engine target preflight. Creates no files or folders."""
import argparse
import json
import os
from pathlib import Path
import platform
import plistlib
import shutil
import ssl
import sys
import sysconfig
import urllib.request


def inspect(root, network=True):
    if not root.is_absolute() or any(p.is_symlink() for p in (root, *root.parents)):
        raise ValueError('Use an absolute proposed recovery folder without symbolic links.')
    root = root.resolve()
    home = Path.home().resolve()
    if not root.is_relative_to(home) or root == home:
        raise ValueError('Select a new folder inside your home folder.')
    existing = root
    while not existing.exists():
        existing = existing.parent
    free = shutil.disk_usage(existing).free
    checks = {'python_315': sys.version_info[:2] == (3, 15),
              'standard_python_build': not bool(sysconfig.get_config_var('Py_GIL_DISABLED')),
              'apple_silicon_native': platform.machine() == 'arm64',
              'ordinary_account': os.geteuid() != 0,
              'new_root_absent': not root.exists(),
              'existing_parent_owned_by_account': existing.stat().st_uid == os.getuid(),
              'at_least_5_gb_free': free >= 5_000_000_000}
    keka_version = None
    for app in (Path('/Applications/Keka.app'), home / 'Applications/Keka.app'):
        info = app / 'Contents/Info.plist'
        if info.is_file():
            with info.open('rb') as stream:
                keka_version = plistlib.load(stream).get('CFBundleShortVersionString')
            break
    checks['keka_present'] = bool(keka_version)
    if network:
        try:
            with urllib.request.urlopen('https://pypi.org/simple/', timeout=10,
                                        context=ssl.create_default_context()) as response:
                checks['verified_https_to_pypi'] = response.status == 200
        except (OSError, urllib.error.URLError):
            checks['verified_https_to_pypi'] = False
    return {'python': platform.python_version(), 'architecture': platform.machine(),
            'macos': platform.mac_ver()[0], 'keka_version': keka_version,
            'free_gb': round(free / 1_000_000_000, 1),
            'proposed_root': str(root), 'checks': checks,
            'still_requires_operator_check': ['Correct MacBook Air M2', 'Keka opens normally',
                                             'Root outside sharing and automatic syncing'],
            'permission': 'Read-only result. Does not authorise preparation or rehearsal.'}


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Check the Mac before Clarity Engine recovery preparation')
    parser.add_argument('--root', type=Path, required=True)
    args = parser.parse_args()
    try:
        result = inspect(args.root)
        print(json.dumps(result, indent=2))
        sys.exit(0 if all(result['checks'].values()) else 1)
    except (OSError, ValueError):
        print('The read-only target check could not finish. Keep the result for review.', file=sys.stderr)
        sys.exit(1)

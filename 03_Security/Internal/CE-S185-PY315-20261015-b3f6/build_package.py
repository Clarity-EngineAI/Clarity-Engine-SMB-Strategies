"""Make the Python 3.15 recovery package without changing S184 or the live app."""
import argparse
import hashlib
import json
from pathlib import Path
import zipfile

HERE = Path(__file__).resolve().parent
OLD = HERE.parent / 'CE-S184-DEPENDENCIES-20261015-a7e9'


def build(destination):
    old = json.loads((OLD / 'PACKAGE.json').read_text())
    raw = (OLD / old['filename']).read_bytes()
    if hashlib.sha256(raw).hexdigest() != old['sha256']:
        raise ValueError('The preserved S184 package changed.')
    files = {}
    with zipfile.ZipFile(OLD / old['filename']) as archive:
        if archive.testzip() is not None or len(archive.namelist()) != 17:
            raise ValueError('The preserved S184 archive did not pass its contents check.')
        for name, digest in old['contents'].items():
            data = archive.read('ClarityEngineRecovery/' + name)
            if hashlib.sha256(data).hexdigest() != digest:
                raise ValueError('The preserved source entry changed: ' + name)
            if not name.startswith('requirements-'):
                files[name] = data
    for name in ('requirements-macos-arm64-py315.txt', 'check_target.py', 'neutral_check.py', 'neutral-record.json'):
        files[name] = (HERE / name).read_bytes()
    contents = {name: hashlib.sha256(data).hexdigest() for name, data in files.items()}
    manifest = (json.dumps(contents, indent=2) + '\n').encode()
    files['PACKAGE_CONTENTS.json'] = manifest
    with zipfile.ZipFile(destination, 'x', zipfile.ZIP_DEFLATED) as archive:
        for name, data in sorted(files.items()):
            info = zipfile.ZipInfo('ClarityEngineRecovery/' + name, date_time=(2026, 10, 15, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o100600 << 16
            archive.writestr(info, data)
    result = {'filename': destination.name, 'sha256': hashlib.sha256(destination.read_bytes()).hexdigest(),
              'size': destination.stat().st_size, 'contents': contents,
              'contents_list_sha256': hashlib.sha256(manifest).hexdigest(),
              'base_package_sha256': old['sha256'],
              'target': 'Standard CPython 3.15 on Apple silicon; operator-reported 3.15.0',
              'state': 'Review; target execution unverified'}
    (HERE / 'PACKAGE.json').write_text(json.dumps(result, indent=2) + '\n')
    return result


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--destination', type=Path, required=True)
    args = parser.parse_args()
    build(args.destination)
    print('Separate Python 3.15 recovery package prepared. Earlier files preserved.')

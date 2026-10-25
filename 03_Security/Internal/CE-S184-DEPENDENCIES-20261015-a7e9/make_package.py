"""Package only the checked neutral recovery source and licensed fonts."""
import argparse
import hashlib
import json
from pathlib import Path
import zipfile

HERE = Path(__file__).resolve().parent


def package(candidate, destination):
    expected = json.loads((HERE / 'CANDIDATE_FINGERPRINTS.json').read_text())
    files = {}
    for name, digest in expected.items():
        raw = (candidate / name).read_bytes()
        if hashlib.sha256(raw).hexdigest() != digest:
            raise ValueError('Candidate source changed: ' + name)
        files[name] = raw
    fonts = json.loads((HERE / 'SOFTWARE_SOURCES.json').read_text())['fonts']['files']
    for name, metadata in fonts.items():
        raw = (HERE / 'resources/fonts' / name).read_bytes()
        if hashlib.sha256(raw).hexdigest() != metadata['sha256']:
            raise ValueError('Font source changed: ' + name)
        files['resources/fonts/' + name] = raw
    files['requirements-macos-arm64-py314.txt'] = (HERE / 'requirements-macos-arm64-py314.txt').read_bytes()
    manifest = {name: hashlib.sha256(raw).hexdigest() for name, raw in files.items()}
    files['PACKAGE_CONTENTS.json'] = (json.dumps(manifest, indent=2) + '\n').encode()
    with zipfile.ZipFile(destination, 'x', zipfile.ZIP_DEFLATED) as archive:
        for name, raw in sorted(files.items()):
            info = zipfile.ZipInfo('ClarityEngineRecovery/' + name, date_time=(2026, 10, 15, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o100600 << 16
            archive.writestr(info, raw)
    return {'sha256': hashlib.sha256(destination.read_bytes()).hexdigest(),
            'size': destination.stat().st_size, 'contents': manifest,
            'contents_list_sha256': hashlib.sha256(files['PACKAGE_CONTENTS.json']).hexdigest()}


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--candidate', type=Path, required=True)
    parser.add_argument('--destination', type=Path, required=True)
    args = parser.parse_args()
    metadata = package(args.candidate, args.destination)
    (HERE / 'PACKAGE.json').write_text(json.dumps(metadata, indent=2) + '\n')
    print('Checked neutral recovery package prepared; no private records or installers included.')

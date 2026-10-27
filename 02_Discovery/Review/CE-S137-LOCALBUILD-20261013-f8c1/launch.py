"""Start or reopen the isolated design review, without logging access keys."""
import argparse
import fcntl
import hashlib
import json
import os
from pathlib import Path
import sqlite3
import subprocess
import sys
import time
import urllib.error
import urllib.request
import webbrowser

ROOT = Path(__file__).resolve().parent
CONTACT = 'support@clarityengine.co.nz'


HANDLING_TERMS = dict(information='General descriptions of your business, tools and everyday work',
    purpose='Understand how your business works and prepare a record, findings and diagrams for you to check', readers='Clarity Engine local reviewer',
    storage='Saved on this computer. This form does not send answers to an online service.',
    retention='Kept for this review. Agree a deletion date with Brad before confidential information is supplied.', restrictions='None',
    help=f'Brad Friis · {CONTACT}', alternatives='Discuss a question with Brad before answering',
    proposed=['notes', 'sharing'])


def record_path(mode):
    return ROOT / '.local' / ('privacy-review.sqlite3' if mode == 'walkthrough' else 'privacy-blank.sqlite3')


def health(port, data):
    # Ignore proxy configuration: local access and its key must stay on loopback.
    opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))
    try:
        with opener.open(f'http://127.0.0.1:{port}/health', timeout=1) as response:
            status = json.load(response)
        return status == {'application': 'clarity-discovery', 'version': '1.1',
                          'record_id': hashlib.sha256(str(data.resolve()).encode()).hexdigest()}
    except (OSError, ValueError, urllib.error.URLError):
        return False


def seed(store):
    """Populate a separate neutral record once; never replace existing answers."""
    if store.record()['revision'] != 0 or store.record()['answers']:
        return
    import model
    record = json.loads((ROOT / 'Tests/neutral-record.json').read_text())
    record['answers']['business.name'] = {'state': 'answered', 'value': 'Harbour Workshop'}
    record['answers'].pop('ai.tried', None)
    record['answers']['summary.limits'] = {'state': 'unanswered', 'value': ''}
    record['review']['limits'] = ''
    store.set('terms', dict(HANDLING_TERMS))
    store.save(model.validate(record), 0)


def apply_blank_terms(store, terms):
    """D-STEP3-APPROVED-300-b7e2: a new blank record starts with the sample record's handling terms; filled terms are never replaced."""
    if any(str(v).strip() for k, v in terms.items() if k != 'proposed'):
        return False
    store.set('terms', dict(HANDLING_TERMS))
    return True


def serve(mode, port):
    from server import make_server
    destination=record_path(mode)
    original=ROOT/'.local'/('design-review.sqlite3' if mode=='walkthrough' else 'design-blank.sqlite3')
    if not destination.exists() and original.exists():
        with sqlite3.connect('file:'+str(original)+'?mode=ro',uri=True) as source, sqlite3.connect(destination) as target:
            source.backup(target)
        os.chmod(destination,0o600)
    server = make_server(destination, port)
    if mode == 'blank':
        apply_blank_terms(server.app.store, server.app.terms())
    if original.exists() and server.app.store.setting('privacy_opening_revision') is None:
        terms=server.app.terms()
        replacements={
            'information':(['General business and workflow descriptions','general business and workflow descriptions'],'General descriptions of your business, tools and everyday work'),
            'purpose':(['Reviewing the discovery record, findings and diagrams','reviewing the discovery record, findings and diagrams'],'Understand how your business works and prepare a record, findings and diagrams for you to check'),
            'storage':(['This computer in the separate walkthrough record'],'Saved on this computer. This form does not send answers to an online service.'),
            'retention':(['Until this local review is complete; agree retention before real use'],'Kept for this review. Agree a deletion date with Brad before confidential information is supplied.')}
        changed=False
        for key,(old,new) in replacements.items():
            if terms.get(key) in old:terms[key]=new;changed=True
        if changed:server.app.store.set('terms',terms)
        server.app.store.set('privacy_opening_revision','CE-S139')
    if mode == 'walkthrough':
        seed(server.app.store)
    print(f'Clarity Engine is ready at http://127.0.0.1:{port}/', flush=True)
    try:
        server.serve_forever()
    finally:
        server.server_close()


def launch(mode, port, open_browser=True):
    data = record_path(mode)
    data.parent.mkdir(parents=True, exist_ok=True, mode=0o700)
    with (data.parent / f'{mode}.launch-lock').open('a') as lock:
        os.chmod(lock.name, 0o600)
        # Serialise simultaneous double-clicks before checking or starting a service.
        fcntl.flock(lock, fcntl.LOCK_EX)
        if not health(port, data):
            log_path = data.parent / f'{mode}.launch.log'
            with log_path.open('ab') as log:
                os.chmod(log_path, 0o600)
                child = subprocess.Popen([sys.executable, str(Path(__file__).resolve()),
                    '--serve', '--mode', mode, '--port', str(port)], cwd=ROOT,
                    stdin=subprocess.DEVNULL, stdout=log, stderr=log, start_new_session=True)
            for _ in range(40):
                if health(port, data):
                    break
                if child.poll() is not None:
                    raise RuntimeError(f'The form could not start. Another service may be using address {port}. '
                        f'Your saved answers were kept. Email {CONTACT} for help.')
                time.sleep(.1)
            else:
                raise RuntimeError(f'The form did not become ready. Keep your files and email {CONTACT}.')
        key = data.with_suffix('.admin-key').read_text().strip()
        if open_browser:
            webbrowser.open(f'http://127.0.0.1:{port}/access?key={key}')
    print(f'Clarity Engine form ready: http://127.0.0.1:{port}/')
    print('Reopen OPEN_FORM.command to return. Your saved answers are kept.')
    return port


if __name__ == '__main__':
    os.umask(0o077)
    parser = argparse.ArgumentParser(description='Open Clarity Engine business discovery')
    parser.add_argument('--mode', choices=['walkthrough', 'blank'], default='walkthrough')
    parser.add_argument('--port', type=int)
    parser.add_argument('--serve', action='store_true')
    parser.add_argument('--no-open', action='store_true')
    args = parser.parse_args()
    port = args.port if args.port is not None else (8772 if args.mode == 'walkthrough' else 8773)
    try:
        if args.serve:
            serve(args.mode, port)
        else:
            launch(args.mode, port, not args.no_open)
    except (OSError, RuntimeError) as error:
        print(f'Clarity Engine: {error}', file=sys.stderr)
        print(f'Help: Brad Friis · {CONTACT}', file=sys.stderr)
        sys.exit(1)

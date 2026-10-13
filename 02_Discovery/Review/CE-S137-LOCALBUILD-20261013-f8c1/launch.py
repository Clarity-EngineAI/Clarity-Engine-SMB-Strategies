"""Start or reopen the isolated design review, without logging access keys."""
import argparse
import fcntl
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import time
import urllib.error
import urllib.request
import webbrowser

ROOT = Path(__file__).resolve().parent
CONTACT = 'brad@clarityengine.co.nz'


def record_path(mode):
    return ROOT / '.local' / ('design-review.sqlite3' if mode == 'walkthrough' else 'design-blank.sqlite3')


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
    store.set('terms', dict(information='general business and workflow descriptions',
        purpose='reviewing the discovery record, findings and diagrams', readers='Clarity Engine local reviewer',
        storage='This computer in the separate walkthrough record',
        retention='Until this local review is complete; agree retention before real use', restrictions='None',
        help=f'Brad Friis · {CONTACT}', alternatives='Discuss a question with Brad before answering',
        proposed=['notes', 'sharing']))
    store.save(model.validate(record), 0)


def serve(mode, port):
    from server import make_server
    server = make_server(record_path(mode), port)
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
    port = args.port if args.port is not None else (8770 if args.mode == 'walkthrough' else 8771)
    try:
        if args.serve:
            serve(args.mode, port)
        else:
            launch(args.mode, port, not args.no_open)
    except (OSError, RuntimeError) as error:
        print(f'Clarity Engine: {error}', file=sys.stderr)
        print(f'Help: Brad Friis · {CONTACT}', file=sys.stderr)
        sys.exit(1)

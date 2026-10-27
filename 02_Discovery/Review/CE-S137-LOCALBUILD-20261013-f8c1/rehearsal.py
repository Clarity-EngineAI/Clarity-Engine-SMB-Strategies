"""Opt-in, disposable two-address TLS rehearsal. No existing database is reopened."""
import argparse
import datetime as dt
import ipaddress
import json
import os
from pathlib import Path
import secrets
import socket
import ssl
import subprocess
import tempfile
import threading
import time
from http.server import ThreadingHTTPServer
import server
from test_app import TERMS, fixture, answer


def ipv4(value):
    address=ipaddress.IPv4Address(value)
    if address.is_unspecified or address.is_multicast or address.is_reserved or address.is_link_local:
        raise ValueError('Choose one reachable private IPv4 address.')
    if not address.is_private:
        raise ValueError('Public addresses are outside this rehearsal.')
    return str(address)


class RehearsalServer(ThreadingHTTPServer):
    """Check raw peers before a TLS handshake; bound every connection by the deadline."""
    daemon_threads=False
    block_on_close=True
    allow_reuse_address=False
    def __init__(self,host,client,port,context,seconds,check_network=None):
        host,client=ipv4(host),ipv4(client)
        if host==client:raise ValueError('The two computers need different addresses.')
        if type(port) is not int or not 0<=port<=65535 or 0<port<1024:raise ValueError('Use an unprivileged port.')
        if not 0<seconds<=3600:raise ValueError('The run must end within 60 minutes.')
        self.allowed=frozenset([host,client]);self.context=context
        self.deadline=time.monotonic()+seconds;self.stopped=False
        self.connections=set();self.guard=threading.Lock();self.stop_guard=threading.Lock()
        self.check_network=check_network
        super().__init__((host,port),server.Handler)
    def get_request(self):
        connection,address=self.socket.accept()
        with self.guard:
            if self.stopped or address[0] not in self.allowed or time.monotonic()>=self.deadline:
                connection.close();raise OSError('Connection outside rehearsal boundary')
            connection.settimeout(min(5,max(.01,self.deadline-time.monotonic())))
            self.connections.add(connection)
        return connection,address
    def process_request_thread(self,connection,address):
        tls=None
        try:
            # No handshake in the accept thread: an idle peer cannot block other peers.
            with self.guard:
                if self.stopped:return
                tls=self.context.wrap_socket(connection,server_side=True,do_handshake_on_connect=False)
                self.connections.discard(connection);self.connections.add(tls)
            tls.do_handshake()
            super().process_request_thread(tls,address)
        except (OSError,ssl.SSLError):pass
        finally:
            with self.guard:
                self.connections.discard(connection)
                if tls:self.connections.discard(tls)
            if tls:tls.close()
            connection.close()
    def service_actions(self):
        changed=self.check_network and not self.check_network()
        if not self.stopped and (time.monotonic()>=self.deadline or changed):
            threading.Thread(target=self.stop,daemon=True).start()
    def arm(self):
        self.timer=threading.Timer(max(0,self.deadline-time.monotonic()),self.stop)
        self.timer.daemon=True;self.timer.start()
    def stop(self):
        with self.stop_guard:
            if self.stopped:return
            with self.guard:
                self.stopped=True
                for connection in list(self.connections):
                    try:connection.shutdown(socket.SHUT_RDWR)
                    except OSError:pass
            # Close listener at the deadline, even while a request is in progress.
            self.socket.close();self.shutdown()
            # Wait for request threads before touching SQLite or withdrawing credentials.
            self.server_close()
            with self.app.store.lock:
                for (data,) in self.app.store.db.execute('SELECT data FROM assignments').fetchall():
                    assignment=json.loads(data);assignment['active']=False
                    self.app.store.update_assignment(assignment)
                self.app.sessions.clear()
            self.app.store.db.close()


def certificate(folder,host):
    cert,key=folder/'rehearsal-cert.pem',folder/'rehearsal-key.pem'
    subprocess.run(['openssl','req','-x509','-newkey','rsa:2048','-noenc','-days','1',
        '-subj','/CN=Clarity Engine rehearsal '+host,'-keyout',str(key),'-out',str(cert),
        '-addext','basicConstraints=critical,CA:FALSE',
        '-addext','keyUsage=critical,digitalSignature,keyEncipherment',
        '-addext','extendedKeyUsage=serverAuth','-addext','subjectAltName=IP:'+host],
        check=True,stdout=subprocess.DEVNULL,stderr=subprocess.PIPE)
    os.chmod(key,0o600);os.chmod(cert,0o600)
    return cert,key


def context_for(cert,key):
    context=ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
    context.minimum_version=ssl.TLSVersion.TLSv1_2
    context.load_cert_chain(cert,key)
    return context


def seed(app):
    """Invented fixture, not a real participant consent procedure."""
    store=app.store;store.set('terms',TERMS);store.save(fixture(),0)
    key=secrets.token_urlsafe(32);identity=secrets.token_hex(12)
    fields=['business.name','business.work','business.areas','work.sales','ai.business','ai.business.detail']
    a=dict(id=identity,name='Meeting client',role='owner',active=True,fields=fields,
        terms=TERMS,shared={},source_revision=1,workflow_ids=['workflow-main'],downloads=False,
        download_workflows=[],workflow_record=app.workflow_subset(app.permitted(store.record()),['workflow-main']),created=time.time())
    store.db.execute('INSERT INTO assignments VALUES (?,?,?)',(identity,server.tokenhash(key),server.dumps(a)));store.db.commit()
    # Preserve the permitted workflow graph before the response's first save.
    record=app.collaboration.clean(a)
    record['answers'].update({'consent.notes':answer('Yes'),'consent.sharing':answer('Yes'),'consent.no_limits':answer('Yes'),
        'consent.terms':answer('Yes'),'consent.terms_version':answer(server.policies.fingerprint(TERMS)),
        'business.name':answer('Meeting workshop'),'business.work':answer('Repair equipment'),
        'ai.business':answer('Yes'),'ai.business.detail':answer('Original conditional detail')})
    store.save(record,0,a)
    app.collaboration.handle('/api/collab/enable',True,dict(role='admin',id=''),None,{},dict(response=identity))
    return identity,key


def create(host,client,port,cert,key,folder,seconds=3600,check_network=None):
    database=folder/'meeting.sqlite3'
    if database.exists() or database.with_suffix('.admin-key').exists():
        raise ValueError('Each rehearsal requires a new database and credentials.')
    http=RehearsalServer(host,client,port,context_for(cert,key),seconds,check_network)
    try:
        http.app=server.App(database,http.server_port)
        app=http.app;app.origin=f'https://{host}:{http.server_port}';app.secure=True
        app.cookie_name='__Host-ce_rehearsal_'+secrets.token_hex(8)
        identity,credential=seed(app)
    except Exception:
        http.server_close();raise
    return http,dict(base=app.origin,admin=app.origin+'/access?key='+app.admin_key+'&response='+identity,
        client=app.origin+'/access?key='+credential,response=identity,folder=str(folder))


def network_identity(interface):
    address=subprocess.run(['/usr/sbin/ipconfig','getifaddr',interface],capture_output=True,text=True,check=True,timeout=3).stdout.strip()
    router=subprocess.run(['/usr/sbin/ipconfig','getoption',interface,'router'],capture_output=True,text=True,check=True,timeout=3).stdout.strip()
    route=subprocess.run(['/sbin/route','-n','get','default'],capture_output=True,text=True,check=True,timeout=3).stdout
    active=next((line.split(':',1)[1].strip() for line in route.splitlines() if line.strip().startswith('interface:')),None)
    return address,router,active


def main():
    os.umask(0o077)
    parser=argparse.ArgumentParser(description='Clarity Engine two MacBook rehearsal')
    parser.add_argument('--host',required=True);parser.add_argument('--client',required=True)
    parser.add_argument('--interface',default='en0');parser.add_argument('--port',type=int,default=0)
    parser.add_argument('--minutes',type=float,default=60)
    parser.add_argument('--prepare',action='store_true',help='Create private certificate and setup record without listening')
    parser.add_argument('--prepared',type=Path,help='Use the private preparation folder once')
    args=parser.parse_args();host,client=ipv4(args.host),ipv4(args.client)
    if host==client or ipaddress.ip_address(host).is_loopback or ipaddress.ip_address(client).is_loopback:
        parser.error('Choose two different LAN addresses.')
    if not 0<args.minutes<=60:parser.error('Choose at most 60 minutes.')
    identity=network_identity(args.interface)
    if identity[0]!=host or identity[2]!=args.interface:parser.error('The selected host is not on the active interface.')
    if args.prepared:
        folder=args.prepared.resolve();plan=json.loads((folder/'preflight.json').read_text())
        if plan['host']!=host or plan['client']!=client or tuple(plan['network'])!=identity:
            parser.error('Network or address changed. Prepare a fresh rehearsal.')
        cert,key=folder/'rehearsal-cert.pem',folder/'rehearsal-key.pem'
        if args.port!=plan['port']:parser.error('Use the exact prepared port.')
        actual=subprocess.run(['openssl','x509','-in',str(cert),'-noout','-fingerprint','-sha256'],capture_output=True,text=True,check=True,timeout=3).stdout.strip()
        if actual!=plan['certificate_fingerprint']:parser.error('The prepared certificate changed.')
    else:
        folder=Path(tempfile.mkdtemp(prefix='clarity-two-macs-'));os.chmod(folder,0o700)
        cert,key=certificate(folder,host)
        with socket.socket() as probe:probe.bind((host,args.port));port=probe.getsockname()[1]
        fingerprint=subprocess.run(['openssl','x509','-in',str(cert),'-noout','-fingerprint','-sha256'],capture_output=True,text=True,check=True,timeout=3).stdout.strip()
        plan=dict(host=host,client=client,port=port,network=identity,certificate_fingerprint=fingerprint,
            prepared=dt.datetime.now(dt.timezone.utc).isoformat(),maximum_minutes=60)
        (folder/'preflight.json').write_text(json.dumps(plan,indent=2))
        args.port=port
    print('Private setup folder: '+str(folder),flush=True)
    if args.prepare:
        print('Prepared only. No listener or certificate trust changed.',flush=True);return
    # Require trust verification by the host OS before any listener is exposed.
    subprocess.run(['/usr/bin/security','verify-cert','-L','-p','ssl','-n',host,'-c',str(cert)],check=True,capture_output=True)
    def unchanged():
        try:return network_identity(args.interface)==identity
        except (OSError,subprocess.SubprocessError):return False
    http,links=create(host,client,args.port,cert,key,folder,args.minutes*60,unchanged)
    links['deadline']=dt.datetime.now(dt.timezone.utc).timestamp()+max(0,http.deadline-time.monotonic())
    (folder/'access.json').write_text(json.dumps(links,indent=2))
    thread=threading.Thread(target=http.serve_forever,kwargs={'poll_interval':.2},daemon=True);thread.start();http.arm()
    print('Clarity Engine rehearsal started. Private role links: '+str(folder/'access.json')+'\nStop with Ctrl+C. Fixed maximum: '+str(args.minutes)+' minutes.',flush=True)
    try:thread.join()
    except KeyboardInterrupt:http.stop();thread.join()
    finally:
        http.stop()
        result=subprocess.run(['/usr/bin/security','remove-trusted-cert',str(cert)],check=False,capture_output=True)
        checked=subprocess.run(['/usr/bin/security','verify-cert','-L','-p','ssl','-n',host,'-c',str(cert)],capture_output=True)
        (folder/'closure.json').write_text(json.dumps(dict(stopped=True,assignments_withdrawn=True,trust_removal_returncode=result.returncode,trust_verification_returncode=checked.returncode,second_mac_removal='Needs operator verification'),indent=2))
        print('Rehearsal stopped; assignments withdrawn. Host trust removal '+('verified.' if result.returncode==0 and checked.returncode!=0 else 'needs manual help.')+' Check removal on the second Mac.',flush=True)

if __name__=='__main__':main()

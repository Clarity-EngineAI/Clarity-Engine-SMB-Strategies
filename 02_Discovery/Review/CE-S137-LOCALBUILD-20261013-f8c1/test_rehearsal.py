"""TLS checks with isolated synthetic loopback peers; no third physical device."""
import http.client, json, socket, sqlite3, ssl, tempfile, threading, time, unittest
from pathlib import Path
import rehearsal

class RehearsalTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.folder=Path(tempfile.mkdtemp(prefix='ce-tls-tests-'))
        cls.cert,cls.key=rehearsal.certificate(cls.folder,'127.0.0.1')
        cls.context=ssl.create_default_context(cafile=str(cls.cert))
    def start(self,seconds=30,check=None):
        folder=Path(tempfile.mkdtemp(prefix='ce-tls-case-'))
        http,links=rehearsal.create('127.0.0.1','127.0.0.2',0,self.cert,self.key,folder,seconds,check)
        thread=threading.Thread(target=http.serve_forever,kwargs={'poll_interval':.02},daemon=True);thread.start();http.arm()
        self.addCleanup(lambda:(http.stop(),thread.join(3)))
        return http,links
    def request(self,http,path='/health',headers=None,body=None,peer='127.0.0.1'):
        con=__import__('http.client',fromlist=['HTTPSConnection']).HTTPSConnection('127.0.0.1',http.server_port,context=self.context,source_address=(peer,0),timeout=2)
        try:
            con.request('POST' if body is not None else 'GET',path,body=body,headers=headers or {})
            result=con.getresponse();return result.status,dict(result.getheaders()),result.read()
        finally:con.close()
    def test_tls_cookie_canonical_and_session_expiry(self):
        http,links=self.start();status,h,_=self.request(http,links['admin'].split(links['base'])[1]);self.assertEqual(status,303)
        cookie=h['Set-Cookie']
        for flag in ['__Host-ce_rehearsal_','; Secure','HttpOnly','SameSite=Strict','Path=/']:self.assertIn(flag,cookie)
        self.assertNotIn('Domain=',cookie)
        status,_,body=self.request(http,'/api/session',{'Cookie':cookie.split(';')[0]});self.assertEqual(status,200);self.assertTrue(json.loads(body)['secure_rehearsal'])
        for session in http.app.sessions.values():session['expires']=0
        self.assertEqual(self.request(http,'/api/session',{'Cookie':cookie.split(';')[0]})[0],403)
        self.assertEqual(self.request(http,links['admin'].split(links['base'])[1])[0],303)
    def test_host_origin_forwarding_csrf(self):
        http,links=self.start()
        for headers in [{'Host':'wrong'},{'Origin':'https://wrong.example'},{'X-Forwarded-For':'127.0.0.1'},{'Forwarded':'for=127.0.0.1'},{'X-Forwarded-Host':'safe'},{'X-Forwarded-Proto':'https'}]:self.assertEqual(self.request(http,headers=headers)[0],403)
        _,h,_=self.request(http,links['admin'].split(links['base'])[1])
        self.assertEqual(self.request(http,'/api/record',{'Cookie':h['Set-Cookie'].split(';')[0],'Content-Type':'application/json'},'{}')[0],403)
    def test_seeded_response_saves_from_both_roles_over_tls(self):
        http,links=self.start()
        sessions={}
        for role in ['admin','client']:
            status,headers,_=self.request(http,links[role].split(links['base'])[1])
            self.assertEqual(status,303)
            headers={'Cookie':headers['Set-Cookie'].split(';')[0]}
            status,_,body=self.request(http,'/api/session',headers)
            self.assertEqual(status,200)
            headers.update({'Content-Type':'application/json','X-CSRF-Token':json.loads(body)['csrf'],'Origin':links['base']})
            status,_,body=self.request(http,'/api/collab/join',headers,json.dumps({'response':links['response']}))
            self.assertEqual(status,200)
            sessions[role]=(headers,json.loads(body)['editor'])
        for role,field,value in [('client','business.name','Second Mac workshop'),('admin','business.work','Repair garden equipment on site')]:
            headers,editor=sessions[role]
            data=dict(response=links['response'],editor=editor,field='answers/'+field)
            status,_,body=self.request(http,'/api/collab/lock',headers,json.dumps(data))
            self.assertEqual(status,200,body)
            data=dict(response=links['response'],editor=editor,operation=role+'-seed-check',changes=[dict(field='answers/'+field,version=json.loads(body)['version'],value=rehearsal.answer(value))])
            status,_,body=self.request(http,'/api/collab/patch',headers,json.dumps(data))
            self.assertEqual(status,200,body)
        status,_,body=self.request(http,'/api/collab/state?response='+links['response'],sessions['client'][0])
        self.assertEqual(status,200)
        record=json.loads(body)['record']
        self.assertEqual(record['answers']['business.name']['value'],'Second Mac workshop')
        self.assertEqual(record['answers']['business.work']['value'],'Repair garden equipment on site')
        self.assertEqual([w['id'] for w in record['workflows']],['workflow-main'])
        self.assertEqual(http.app.store.record()['answers']['business.name']['value'],'Sample Service Workshop')
    def test_duplicates_and_framing(self):
        http,_=self.start()
        for extra in ['Host: wrong','Origin: '+http.app.origin+'\r\nOrigin: '+http.app.origin,'Content-Length: 0\r\nContent-Length: 0','Transfer-Encoding: chunked']:
            with self.context.wrap_socket(socket.create_connection(('127.0.0.1',http.server_port)),server_hostname='127.0.0.1') as con:
                con.sendall(('GET /health HTTP/1.1\r\nHost: 127.0.0.1:'+str(http.server_port)+'\r\n'+extra+'\r\nConnection: close\r\n\r\n').encode());self.assertNotIn(b' 200 ',con.recv(200).split(b'\r\n')[0])
    def test_two_peers_and_third_denial(self):
        from unittest.mock import MagicMock, patch
        http,_=self.start();self.assertEqual(self.request(http)[0],200)
        # macOS does not bind arbitrary loopback aliases. Inject raw accept results,
        # without changing interfaces or introducing another physical device.
        for peer in ['127.0.0.2','127.0.0.3']:
            raw=MagicMock();listener=MagicMock();listener.accept.return_value=(raw,(peer,12345))
            with patch.object(http,'socket',listener):
                if peer in http.allowed:
                    self.assertEqual(http.get_request()[1][0],peer);http.connections.discard(raw)
                else:
                    with self.assertRaises(OSError):http.get_request()
                    raw.close.assert_called_once()
        http.allowed=frozenset(['127.0.0.2'])
        with self.assertRaises((OSError,ssl.SSLError)):self.request(http)
    def test_plain_http_rejected(self):
        http,_=self.start()
        with socket.create_connection(('127.0.0.1',http.server_port)) as con:
            con.sendall(b'GET /health HTTP/1.0\r\n\r\n')
            try:self.assertNotIn(b'200',con.recv(100))
            except ConnectionResetError:pass
    def test_hard_stop_idle_partial_and_revocation(self):
        http,links=self.start(.4);idle=socket.create_connection(('127.0.0.1',http.server_port));self.addCleanup(idle.close)
        slow=self.context.wrap_socket(socket.create_connection(('127.0.0.1',http.server_port)),server_hostname='127.0.0.1');self.addCleanup(slow.close)
        slow.sendall(b'POST /api/record HTTP/1.1\r\nHost: 127.0.0.1:');started=time.monotonic()
        while not http.stopped and time.monotonic()-started<2:time.sleep(.02)
        http.stop();self.assertLess(time.monotonic()-started,2)
        with self.assertRaises(OSError):socket.create_connection(('127.0.0.1',http.server_port),timeout=.5)
        with sqlite3.connect(Path(links['folder'])/'meeting.sqlite3') as db:self.assertTrue(all(not json.loads(r[0])['active'] for r in db.execute('SELECT data FROM assignments')))
        self.assertFalse(http.app.sessions)
    def test_network_change_stops(self):
        valid=[True];http,_=self.start(check=lambda:valid[0]);valid[0]=False
        for _ in range(50):
            if http.stopped:break
            time.sleep(.02)
        self.assertTrue(http.stopped)
    def test_withdrawn_link_and_session(self):
        http,links=self.start();_,h,_=self.request(http,links['client'].split(links['base'])[1],peer='127.0.0.1')
        a=http.app.store.assignment(links['response']);a['active']=False;http.app.store.update_assignment(a)
        self.assertEqual(self.request(http,'/api/session',{'Cookie':h['Set-Cookie'].split(';')[0]},peer='127.0.0.1')[0],403)
        self.assertEqual(self.request(http,links['client'].split(links['base'])[1],peer='127.0.0.1')[0],403)
    def test_invalid_config_and_database(self):
        for host in ['0.0.0.0','8.8.8.8','::1','224.0.0.1']:
            with self.assertRaises(ValueError):rehearsal.ipv4(host)
        with self.assertRaises(ValueError):rehearsal.RehearsalServer('127.0.0.1','127.0.0.1',0,self.context,3600)
        with self.assertRaises(ValueError):rehearsal.RehearsalServer('127.0.0.1','127.0.0.2',0,self.context,3601)
        folder=Path(tempfile.mkdtemp());(folder/'meeting.sqlite3').touch()
        with self.assertRaises(ValueError):rehearsal.create('127.0.0.1','127.0.0.2',0,self.cert,self.key,folder)
    def test_default_loopback_preserved(self):
        http=rehearsal.server.make_server(Path(tempfile.mkdtemp())/'local.sqlite3',0)
        self.assertEqual(http.server_address[0],'127.0.0.1');self.assertFalse(http.app.secure);http.server_close();http.app.store.db.close()

if __name__=='__main__':unittest.main()

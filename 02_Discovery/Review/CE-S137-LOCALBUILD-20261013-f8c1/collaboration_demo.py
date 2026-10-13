"""Create a separate synthetic meeting. Existing databases are never opened."""
import argparse
import json
import os
from pathlib import Path
import tempfile
import threading
import webbrowser
import server
from test_app import Client, TERMS, fixture, answer


def make_demo(port=0):
    folder=Path(tempfile.mkdtemp(prefix='clarity-meeting-'))
    http=server.make_server(folder/'meeting.sqlite3',port)
    thread=threading.Thread(target=http.serve_forever,daemon=True);thread.start()
    base='http://127.0.0.1:'+str(http.server_port)
    admin=Client(base,http.app.admin_key)
    assert admin.request('/api/terms',{'terms':TERMS})[0]==200
    assert admin.save(fixture())[0]==200
    code,created,_=admin.request('/api/assign',dict(name='Meeting client',role='owner',fields=['business.name','business.work','business.areas','work.sales','ai.business','ai.business.detail'],workflow_ids=['workflow-main'],shared_fields=[],sharing='Yes',terms=TERMS))
    assert code==200,created
    client=Client(base,created['url'].split('key=')[1]);rec=client.record()
    rec['answers'].update({'consent.notes':answer('Yes'),'consent.sharing':answer('Yes'),'consent.terms':answer('Yes'),'consent.terms_version':answer(server.policies.fingerprint(TERMS)),'business.name':answer('Meeting workshop'),'business.work':answer('Repair equipment'),'ai.business':answer('Yes'),'ai.business.detail':answer('Original conditional detail')})
    assert client.save(rec)[0]==200
    assert admin.request('/api/collab/enable',{'response':created['id']})[0]==200
    return http,thread,dict(base=base,admin=base+'/access?key='+http.app.admin_key,client=created['url'],response=created['id'],folder=str(folder))


if __name__=='__main__':
    parser=argparse.ArgumentParser(description='Clarity Engine separate synthetic meeting; no real records')
    parser.add_argument('--port',type=int,default=0);parser.add_argument('--open',action='store_true');parser.add_argument('--browser-check',action='store_true');args=parser.parse_args()
    http,thread,config=make_demo(args.port)
    try:
        if args.browser_check:
            import subprocess
            path=Path(config['folder'])/'browser-access.json';path.write_text(json.dumps(config));os.chmod(path,0o600)
            result=subprocess.run(['node',str(server.ROOT/'test_collaboration_browser.cjs')],cwd=server.ROOT,env=os.environ|{'CE_COLLAB_TEST_CONFIG':str(path)})
            raise SystemExit(result.returncode)
        print('Clarity Engine local meeting. Invented records only. Keep these access links private.\n')
        print('Brad: '+config['admin']+'\nThen open: '+config['base']+'/?response='+config['response'])
        print('\nClient, in a separate browser profile: '+config['client'])
        print('\nSaved synthetic database: '+config['folder']+'\nStop with Ctrl+C. The service accepts this computer only.')
        if args.open:webbrowser.open(config['admin'])
        threading.Event().wait()
    except KeyboardInterrupt:pass
    finally:
        http.shutdown();thread.join();http.server_close();http.app.store.db.close()

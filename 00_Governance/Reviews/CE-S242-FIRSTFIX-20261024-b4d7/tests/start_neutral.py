from pathlib import Path
import sys,json,threading,time
ROOT=Path(__file__).resolve().parents[4]
SRC=ROOT/'02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1'
sys.path.insert(0,str(SRC))
import server,test_app,model
HERE=Path(__file__).resolve().parents[1]; private=HERE/'local-evidence'
class NeutralDelayHandler(server.Handler):
    def dispatch(self,write=False):
        gate=private/'delay-next-save'
        if write and self.path=='/api/save' and gate.exists():
            gate.unlink();(private/'save-request-waiting').write_text('Neutral test request received')
            time.sleep(4)
        return super().dispatch(write)
http=server.make_server(private/'neutral.sqlite3',0);http.RequestHandlerClass=NeutralDelayHandler;app=http.app
app.store.set('terms',test_app.TERMS)
rec=test_app.fixture();rec['answers']['business.name']=test_app.answer('Harbour Correction Check')
app.store.save(rec,0)
base=app.origin
threading.Thread(target=http.serve_forever,daemon=True).start()
a=test_app.Client(base,app.admin_key)
routes={'managed':base+'/access?key='+app.admin_key,'base':base}
for role,fields in [('owner',[x['id'] for x in model.FIELDS if not x['id'].startswith(('staff.','consent.'))]),('staff',[x['id'] for x in model.FIELDS if x['id'].startswith('staff.')])]:
 code,response,_=a.request('/api/assign',{'role':role,'name':'Neutral '+role,'fields':fields,'shared_fields':['business.name'],'sharing':'Yes','workflow_ids':['workflow-main'] if role=='owner' else [],'terms':test_app.TERMS})
 assert code==200,response
 client=test_app.Client(base,response['url'].split('key=')[1]);r=client.record()
 r['answers']={k:test_app.answer(v) for k,v in [('consent.terms','Yes'),('consent.terms_version',server.policies.fingerprint(test_app.TERMS)),('consent.notes','Yes'),('consent.sharing','Yes')]}
 assert client.save(r)[0]==200
 if role=='owner': assert a.request('/api/download-control',{'id':response['id'],'enabled':True,'workflows':['workflow-main']})[0]==200
 routes[role]=response['url'];routes[role+'_id']=response['id']
(private/'ROUTES.json').write_text(json.dumps(routes,indent=2))
print('Isolated neutral managed/owner/staff records ready.',flush=True)
threading.Event().wait()

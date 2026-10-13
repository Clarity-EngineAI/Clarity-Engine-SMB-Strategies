"""Open a separate neutral walkthrough; never changes the blank managed record."""
import json, os, webbrowser
from pathlib import Path
from server import ROOT, make_server
import model

def walkthrough(port=8767,open_browser=True):
    os.umask(0o077)
    server=make_server(ROOT/'.local/walkthrough.sqlite3',port)
    store=server.app.store
    if store.record()['revision']==0 and not store.record()['answers']:
        record=json.loads((ROOT/'Tests/neutral-record.json').read_text())
        record['answers']['business.name']={'state':'answered','value':'Harbour Workshop'}
        record['answers'].pop('ai.tried',None)
        record['answers']['summary.limits']={'state':'unanswered','value':''}
        record['review']['limits']=''
        # Neutral facts and simulated choices only; provenance is held in Background/APPROVALS.md.
        record=model.validate(record)
        store.set('terms',dict(information='general business and workflow descriptions',purpose='reviewing the discovery record, findings and diagrams',readers='Clarity Engine local reviewer',storage='This computer in the separate walkthrough record',retention='Until this local review is complete; agree retention before real use',restrictions='None',help='Clarity Engine',alternatives='Use the blank record or discuss a question first',proposed=['notes','sharing']))
        store.save(record,0)
    if open_browser:webbrowser.open(f'http://127.0.0.1:{server.server_port}/access?key={server.app.admin_key}')
    print(f'Clarity Engine walkthrough ready on 127.0.0.1:{server.server_port}. Blank managed record unchanged.',flush=True)
    try:server.serve_forever()
    except KeyboardInterrupt:server.server_close()
if __name__=='__main__':
    import sys
    walkthrough(open_browser='--no-open' not in sys.argv)

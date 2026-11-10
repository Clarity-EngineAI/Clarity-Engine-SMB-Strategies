"""Clarity Engine isolated loopback application. Run with Python 3, no installs."""
import argparse, copy, hashlib, html, hmac, http.cookies, json, os, secrets, sqlite3, threading, time, webbrowser
from http.server import ThreadingHTTPServer, BaseHTTPRequestHandler
from pathlib import Path
from urllib.parse import parse_qs, urlparse, urlencode
import model, policies
import instruction_templates as instructions
from collaboration import Collaboration, Rejected
ROOT=Path(__file__).resolve().parent
model.add_full_questions(ROOT/'full-questions.json')
TERMS_KEYS=['information','purpose','readers','storage','retention','restrictions','help','alternatives']

def dumps(v): return json.dumps(v,ensure_ascii=False,separators=(',',':'))
def tokenhash(v): return hashlib.sha256(v.encode()).hexdigest()

class Store:
    def __init__(self,path):
        self.path=path;path.parent.mkdir(parents=True,exist_ok=True,mode=0o700);self.lock=threading.RLock()
        self.db=sqlite3.connect(path,check_same_thread=False)
        self.db.executescript('''CREATE TABLE IF NOT EXISTS revisions (rev INTEGER PRIMARY KEY,created REAL,data TEXT);
        CREATE TABLE IF NOT EXISTS acceptances (assignment TEXT,rev INTEGER,accepted REAL,version TEXT,terms TEXT,PRIMARY KEY(assignment,rev));
        CREATE TABLE IF NOT EXISTS settings (key TEXT PRIMARY KEY,value TEXT);
        CREATE TABLE IF NOT EXISTS assignments (id TEXT PRIMARY KEY, token TEXT UNIQUE, data TEXT);
        CREATE TABLE IF NOT EXISTS returns (assignment TEXT,rev INTEGER,created REAL,data TEXT,PRIMARY KEY(assignment,rev));
        CREATE TABLE IF NOT EXISTS conflicts (id TEXT PRIMARY KEY,assignment TEXT,created REAL,base INTEGER,current INTEGER,data TEXT);''')
        if not self.db.execute('SELECT 1 FROM revisions').fetchone():self.db.execute('INSERT INTO revisions VALUES (0,?,?)',(time.time(),dumps(model.new_record())))
        self.db.commit();os.chmod(path,0o600)
    def record(self):return json.loads(self.db.execute('SELECT data FROM revisions ORDER BY rev DESC LIMIT 1').fetchone()[0])
    def setting(self,k,default=None):
        row=self.db.execute('SELECT value FROM settings WHERE key=?',(k,)).fetchone();return json.loads(row[0]) if row else default
    def set(self,k,v):self.db.execute('INSERT OR REPLACE INTO settings VALUES (?,?)',(k,dumps(v)));self.db.commit()
    def assignment(self,id):
        row=self.db.execute('SELECT data FROM assignments WHERE id=?',(id,)).fetchone();return json.loads(row[0]) if row else None
    def update_assignment(self,a):self.db.execute('UPDATE assignments SET data=? WHERE id=?',(dumps(a),a['id']));self.db.commit()
    def own(self,a):
        row=self.db.execute('SELECT data FROM returns WHERE assignment=? ORDER BY rev DESC LIMIT 1',(a['id'],)).fetchone()
        return json.loads(row[0]) if row else model.new_record()
    def save(self,incoming,revision,a=None):
        with self.lock:
            current=self.own(a) if a else self.record()
            if type(revision) is not int:raise ValueError('The save needs an answer version.')
            if revision!=current['revision']:
                cid=secrets.token_hex(12);self.db.execute('INSERT INTO conflicts VALUES (?,?,?,?,?,?)',(cid,a['id'] if a else '',time.time(),revision,current['revision'],dumps(incoming)));self.db.commit()
                raise Conflict('Another copy has been saved. Your incoming answers were kept separately for review; reopen the current version before applying specific corrections.')
            # Build the next version in a copy and roll back on any failure, so reads stay at the last confirmed version.
            saved=copy.deepcopy(incoming);saved['revision']=current['revision']+1
            try:
                if a:self.db.execute('INSERT INTO returns VALUES (?,?,?,?)',(a['id'],saved['revision'],time.time(),dumps(saved)))
                else:self.db.execute('INSERT INTO revisions VALUES (?,?,?)',(saved['revision'],time.time(),dumps(saved)))
                self.db.commit()
            except BaseException:
                self.db.rollback();raise
            return saved

class Conflict(Exception):pass
class App:
    def __init__(self,path,port):
        self.store=Store(path);self.port=port;self.origin=f'http://127.0.0.1:{port}';self.secure=False;self.cookie_name='ce_session_'+str(port);self.sessions={};self.admin_key=secrets.token_urlsafe(32);self.admin_hash=tokenhash(self.admin_key);self.collaboration=Collaboration(self)
        path.with_suffix('.admin-key').write_text(self.admin_key);os.chmod(path.with_suffix('.admin-key'),0o600)
    def login(self,key):
        if hmac.compare_digest(tokenhash(key),self.admin_hash):role,id='admin',''
        else:
            row=self.store.db.execute('SELECT id,data FROM assignments WHERE token=?',(tokenhash(key),)).fetchone()
            if not row:return None
            a=json.loads(row[1])
            if not a['active']:return None
            role,id=a['role'],a['id']
        sid=secrets.token_urlsafe(32);self.sessions[sid]=dict(role=role,id=id,csrf=secrets.token_urlsafe(24),expires=time.time()+8*3600);return sid
    def terms(self,a=None):return a['terms'] if a else self.store.setting('terms',dict.fromkeys(TERMS_KEYS,''))
    def check_terms(self,terms):
        if not isinstance(terms,dict) or set(terms)-set(TERMS_KEYS)-{'proposed'}:raise ValueError('Information terms are invalid.')
        out={k:model.text(terms.get(k,''),2000) for k in TERMS_KEYS}
        if not all(out[k].strip() for k in TERMS_KEYS):raise ValueError('Fill the information, purpose, readers, storage, keeping period, restrictions, support contact and alternatives first. Use None only if checked.')
        proposed=terms.get('proposed',['notes','sharing'])
        if not isinstance(proposed,list) or set(proposed)-{'notes','sharing','recording','ai'}:raise ValueError('The proposed uses are invalid.')
        if 'notes' not in proposed:raise ValueError('This saved-answer application needs notes as a proposed use.')
        out['proposed']=proposed;return out
    def accepted(self,record,a=None):
        return model.choice(record,'terms')=='Yes' and model.choice(record,'terms_version')==policies.fingerprint(self.terms(a))
    def check_sharing(self,record,a=None):
        """Check the record owner's current agreement, choices and handling limits."""
        terms=self.check_terms(self.terms(a))
        if not self.accepted(record,a):
            raise PermissionError('Sharing is on hold until the current privacy and security terms are agreed. Private saved answers are kept.')
        if model.choice(record,'notes')!='Yes' or model.choice(record,'sharing')!='Yes':
            raise PermissionError('Sharing is on hold. In section 1, the record owner needs to tick the agreement box, choose Yes to sharing and tick No extra limits. Private saved answers are kept.')
        model.check_restrictions(record)
        if terms['restrictions'].strip().lower() not in ['none','no additional restrictions','none recorded']:
            raise PermissionError('Sharing is on hold while the recorded limits are reviewed. Private saved answers are kept.')
    def permitted(self,record):
        if not self.accepted(record):raise PermissionError('Accept the current privacy and security terms before preparing outputs.')
        self.check_terms(self.terms())
        if self.terms().get('restrictions','').strip().lower() not in ['none','no additional restrictions','none recorded']:
            raise PermissionError('The proposed terms contain restrictions. Review the specific permitted subset before preparing outputs or shared copies. Reports are paused until you check the extra limits.')
        return model.permitted(record)
    def visible_fields(self,a=None):
        terms=self.terms(a);proposed=terms.get('proposed',['notes','sharing'])
        allowed=set(a['fields']) if a else {d['id'] for d in model.FIELDS if not d['id'].startswith('staff.')}
        # A link made before a question was rewritten also asks the new question.
        allowed|={r for d in model.FIELDS if d['id'] in allowed for r in d.get('replaced_by',[])}
        return [d for d in model.FIELDS if (d['id'] in allowed or d['id'] in ['consent.restrictions','consent.no_limits','consent.terms','consent.terms_version'] or d['id'].startswith('consent.') and d['id'].split('.')[1] in proposed) and (not d['id'].startswith('consent.') or d['id'] in ['consent.restrictions','consent.no_limits','consent.terms','consent.terms_version'] or d['id'].split('.')[1] in proposed)]
    def workflow_subset(self,master,ids):
        result=model.new_record();result['revision']=master['revision'];ids=set(ids)
        result['workflows']=copy.deepcopy([w for w in master['workflows'] if w['id'] in ids])
        people=set();tools=set();materials=set()
        for w in result['workflows']:
            for t in w['tasks']:
                for c in t['contributions']:
                    people.update([c['person'],c['continues']]);tools.add(c['tool'])
                people.update(h['recipient'] for h in t['handovers']);materials.update(m['material'] for m in t['material_links'])
            for c in w['connections']:
                if c['workflow'] and c['workflow'] not in ids:
                    c.update(workflow='',to='',kind='unknown',condition='Related work is outside this assigned scope. Ask Clarity Engine for the next detail.')
        for key,used in [('people',people),('tools',tools),('materials',materials)]:result[key]=copy.deepcopy([x for x in master[key] if x['id'] in used])
        # Workflows link products, never individual accounts. Source account entries stay private.
        for tool in result['tools']:tool['accounts']=[]
        return result
    def visible(self,a=None):
        if not a:return self.store.record()
        own=self.store.own(a);allowed={d['id'] for d in self.visible_fields(a)}
        own.pop('instruction_setup',None)
        if a.get('workflow_record') and own['revision']==0:
            snapshot=self.workflow_subset(a['workflow_record'],a['workflow_ids'])
            for key in ['people','tools','materials','workflows']:own[key]=snapshot[key]
        own['answers']={k:v for k,v in own['answers'].items() if k in allowed}
        master=self.store.record()
        # One source decision covers initial loads, refreshes and save responses.
        try:
            self.check_sharing(master)
            current_answers=self.permitted(master)['answers']
            sharing_current=True
        except (PermissionError,ValueError):
            sharing_current=False
        # Filter the saved snapshot for current eligibility without rewriting it or adding new fields.
        own['context']={k:v for k,v in a['shared'].items() if k in current_answers} if sharing_current else {}
        if a.get('workflow_record') and not sharing_current:
            for key in ['people','tools','materials','workflows','improvements']:own[key]=[]
        own['source_revision']=a['source_revision'] if own['context'] or a.get('workflow_record') and sharing_current else None
        return own
    def completeness(self,a=None,record=None):
        """What is still open in this view, by the one rule in model.completeness. Labels only, never answers."""
        return model.completeness(record if record is not None else self.visible(a),[d['id'] for d in self.visible_fields(a)])
    def filtered_diagram(self,a,workflow):
        if a['role']!='owner' or not a['downloads'] or not set(workflow if isinstance(workflow,list) else [workflow])<=set(a['download_workflows']):raise PermissionError('Diagram downloads are not enabled for this assigned view.')
        master=self.store.record()
        recipient=self.store.own(a);terms=self.check_terms(self.terms(a))
        if not self.accepted(master) or not self.accepted(recipient,a):raise PermissionError('Current privacy and security terms must be accepted before downloads.')
        # Receiving permitted source material is separate from sharing one's own answers.
        model.check_restrictions(recipient)
        if terms['restrictions'].strip().lower() not in ['none','no additional restrictions','none recorded']:
            raise PermissionError('Downloads are on hold while the recipient limits are reviewed. Private saved answers are kept.')
        if model.choice(master,'sharing')!='Yes':raise PermissionError('Sharing permission is missing or has changed.')
        return self.workflow_subset(self.permitted(master),workflow if isinstance(workflow,list) else [workflow])

    def instruction_view(self,record,require_preparation=True):
        import instruction_templates as instructions
        # Existing source/current-terms gates run before reading setup or producing candidates.
        permitted=self.permitted(record)
        setup=record.get('instruction_setup',instructions.blank())
        stamp=instructions.fingerprint([str(self.store.path.resolve()),instructions.preparation_snapshot(record,setup,self.terms())])
        if require_preparation and setup['preparation'].get('fingerprint')!=stamp:
            raise PermissionError('Confirm that the current handling details permit preparing these instructions locally. Ask the person with authority; discovery agreement alone is not enough.')
        return permitted,setup,stamp

def opening_help(message):
    page=(ROOT/'START_HERE.html').read_text()
    page=page.replace('href="web/style.css"','href="/style.css"').replace('src="web/assets/ce-lockup-black.svg"','src="/assets/ce-lockup-black.svg"').replace('href="START_HERE.html"','href="/"').replace('src="web/reopen.js"','src="/reopen.js"')
    return page.replace('<!-- opening-status -->','<p class="opening-status" role="status">'+html.escape(message)+'</p>')

def bad_link_page(message):
    # An owner with a wrong or withdrawn link sees only this. Brad's setup steps stay on his own page.
    return ('<!doctype html><html lang="en-NZ"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Link problem | Clarity Engine</title><link rel="stylesheet" href="/style.css"></head>'
        '<body class="getting-started"><header class="masthead"><a class="brand" href="/"><img src="/assets/ce-lockup-black.svg" width="132" height="32" alt="Clarity Engine home"></a></header>'
        '<main class="welcome error-view"><h1 class="section-title">This link will not open</h1><p class="lead bad-link-message" role="alert">'+html.escape(message)+'</p>'
        '<p class="lead"><strong>Ask Brad for a new link.</strong> Your answers are safe.</p>'
        '<p class="lead">Brad: +64 22 854 9696 or <a class="help-link" href="mailto:brad@clarityengine.co.nz">brad@clarityengine.co.nz</a></p></main></body></html>')

STATIC_ASSETS={'/assets/clarity-engine-logo.png':('web/assets/clarity-engine-logo.png','image/png'),'/assets/ce-lockup-black.svg':('web/assets/ce-lockup-black.svg','image/svg+xml')}
BRAND_FONTS={'PPFrama-Regular.woff2','PPNeueMontreal-Regular.woff2','PPNeueMontreal-Medium.woff2','PPNeueMontreal-Italic.woff2'}
FONT_DIR=ROOT.parents[2]/'01_Brand_System/Current/fonts/web'

class Handler(BaseHTTPRequestHandler):
    server_version='ClarityEngineLocal/1'
    def log_message(self,*args):pass # Never write answer or access-link data to logs.
    def send(self,status,body,mime='application/json',headers=None):
        if not isinstance(body,bytes):body=dumps(body).encode() if mime=='application/json' else body.encode()
        self.send_response(status);self.send_header('Content-Type',mime);self.send_header('Content-Length',str(len(body)));self.send_header('Cache-Control','no-store');self.send_header('Referrer-Policy','no-referrer');self.send_header('X-Content-Type-Options','nosniff');self.send_header('X-Frame-Options','DENY');self.send_header('Content-Security-Policy',"default-src 'self'; script-src 'self'; style-src 'self'; img-src 'self' data: blob:; connect-src 'self'; object-src 'none'; base-uri 'none'; frame-ancestors 'none'; form-action 'self'")
        for k,v in (headers or {}).items():self.send_header(k,v)
        self.end_headers();self.wfile.write(body)
    def session(self):
        jar=http.cookies.SimpleCookie();jar.load(self.headers.get('Cookie',''));name=self.server.app.cookie_name;sid=jar[name].value if name in jar else '';s=self.server.app.sessions.get(sid)
        if not s or s['expires']<time.time():raise PermissionError('Open your current Clarity Engine access link to continue.')
        if s['id']:
            a=self.server.app.store.assignment(s['id'])
            if not a or not a['active']:raise PermissionError('This access link has been withdrawn. Email brad@clarityengine.co.nz for help.')
        else:a=None
        return s,a
    def body(self):
        if self.headers.get('Content-Type','').split(';')[0]!='application/json':raise ValueError('Send a JSON record.')
        n=int(self.headers.get('Content-Length','0'))
        if n<1 or n>8_000_000:raise ValueError('The saved record is empty or too large.')
        try:
            value=json.loads(self.rfile.read(n))
            if not isinstance(value,dict):raise ValueError('The request must contain a record object.')
            return value
        except (ValueError,UnicodeError):raise ValueError('This record could not be read. The previous saved version is unchanged.')
    def dispatch(self,write=False):
        app=self.server.app;store=app.store;url=urlparse(self.path);path=url.path;q=parse_qs(url.query)
        hosts=self.headers.get_all('Host',[]);origins=self.headers.get_all('Origin',[])
        if hosts!=[urlparse(app.origin).netloc]:raise PermissionError('Use the Clarity Engine address supplied for this session.')
        if len(origins)>1 or origins and origins[0]!=app.origin:raise PermissionError('This request came from another website.')
        if any(self.headers.get_all(k) for k in ['Forwarded','X-Forwarded-For','X-Forwarded-Host','X-Forwarded-Proto']):raise PermissionError('Forwarded requests are unavailable.')
        if self.headers.get_all('Transfer-Encoding') or len(self.headers.get_all('Content-Length',[]))>1:raise ValueError('The request length is invalid.')
        if app.secure and (getattr(self.server,'stopped',False) or time.monotonic()>=self.server.deadline):raise PermissionError('This rehearsal has ended.')
        if path=='/access' and not write:
            sid=app.login(q.get('key',[''])[0])
            if not sid:return self.send(403,bad_link_page('This access link is invalid or has been withdrawn.'),'text/html; charset=utf-8')
            response=q.get('response',[''])[0];destination='/'
            if response:
                selected=store.assignment(response);signed_in=app.sessions[sid]
                if not selected or not selected['active'] or not app.collaboration.enabled(response) or (signed_in['id'] and signed_in['id']!=response):
                    return self.send(403,bad_link_page('This shared response is unavailable for this access link.'),'text/html; charset=utf-8')
                # Selection is a local route only. The collaboration API still checks permission.
                destination='/?'+urlencode({'response':response})
            return self.send(303,b'','text/plain',{'Location':destination,'Set-Cookie':f'{app.cookie_name}={sid}; HttpOnly; SameSite=Strict; Path=/'+('; Secure' if app.secure else '')})
        if path=='/health' and not write:
            return self.send(200,{'application':'clarity-discovery','version':'1.1','record_id':tokenhash(str(store.path.resolve()))})
        if path in STATIC_ASSETS and not write:
            name,mime=STATIC_ASSETS[path];logo=ROOT/name
            if not logo.is_file():return self.send(404,{'error':'Logo unavailable. Email brad@clarityengine.co.nz.'})
            return self.send(200,logo.read_bytes(),mime)
        if path.startswith('/fonts/') and path[7:] in BRAND_FONTS and not write:
            font=FONT_DIR/path[7:]
            if not font.is_file():return self.send(404,{'error':'Font unavailable.'})
            return self.send(200,font.read_bytes(),'font/woff2')
        if path in ['/','/app.js','/style.css','/reopen.js'] and not write:
            name={'/':'index.html','/app.js':'app.js','/style.css':'style.css','/reopen.js':'reopen.js'}[path];mime={'/':'text/html; charset=utf-8','/app.js':'text/javascript; charset=utf-8','/style.css':'text/css; charset=utf-8','/reopen.js':'text/javascript; charset=utf-8'}[path]
            return self.send(200,(ROOT/'web'/name).read_bytes(),mime)
        s,a=self.session()
        if write and not hmac.compare_digest(self.headers.get('X-CSRF-Token',''),s['csrf']):raise PermissionError('The form session changed. Reopen the page before saving.')
        if path.startswith('/api/collab/'):
            return self.send(200,app.collaboration.handle(path,write,s,a,q,self.body() if write else None))
        if path=='/api/session' and not write:
            return self.send(200,dict(instruction_fields=[dict(key=k,label=v['label'],rule=v['binding_rule']) for k,v in instructions.specs().items()] if not a else [],secure_rehearsal=app.secure,collaborative=bool(a and app.collaboration.enabled(a['id'])),role=s['role'],csrf=s['csrf'],fields=app.visible_fields(a),editable_workflows=bool(a and a.get('workflow_record') and app.visible(a)['workflows']),assignment_fields=model.FIELDS if not a else [],context_labels={k:next((d['label'] for d in model.FIELDS if d['id']==k),k) for k in app.visible(a).get('context',{})},record=app.visible(a),completeness=app.completeness(a),terms=app.terms(a),policies=policies.bundle(),terms_version=policies.fingerprint(app.terms(a)),accepted=app.accepted(app.visible(a),a),assignment={k:v for k,v in a.items() if k in ['id','name','role','fields','terms','downloads','download_workflows','workflow_ids']} if a else None))
        if path=='/api/record' and not write:return self.send(200,app.visible(a))
        data=self.body() if write else None
        if path=='/api/save' and write:
            if a and app.collaboration.enabled(a['id']):
                allowed=[d['id'] for d in app.visible_fields(a)]
                incoming=model.validate(data.get('record'),allowed,assigned=not bool(a.get('workflow_record') and a['role']=='owner'),baseline=store.own(a))
                app.collaboration.retain_conflict(a['id'],dict(legacy_record=incoming),store.own(a)['revision'])
                raise Rejected('This response uses shared field saves. Your incoming answers were kept separately for review. Preserve your screen draft, then reopen the shared response.',status=409)
            allowed=[d['id'] for d in app.visible_fields(a)]
            graph_allowed=bool(a and a['role']=='owner' and a.get('workflow_record'))
            baseline=store.own(a) if a else store.record()
            incoming=model.validate(data.get('record'),allowed,assigned=bool(a) and not graph_allowed,baseline=baseline);current=app.visible(a) if graph_allowed else baseline
            if a and 'instruction_setup' in incoming:raise PermissionError('Instruction setup is available only in the managed record.')
            if not a:
                old_setup=current.get('instruction_setup')
                if 'instruction_setup' not in incoming and old_setup:incoming['instruction_setup']=copy.deepcopy(old_setup)
                if 'instruction_setup' in incoming:
                    setup=incoming['instruction_setup']
                    changed_target=bool(old_setup and any(old_setup['target'].values()) and old_setup['target']!=setup['target'])
                    if changed_target and data.get('replace_instruction_setup') is not True:
                        raise ValueError('Use Replace account or project before changing the instruction target. Earlier versions will be kept.')
                    # Submitted stamps never grant permission or review. Only the narrow actions below create them.
                    for key in ['preparation','review']:
                        setup[key]=copy.deepcopy(old_setup.get(key,{})) if old_setup and not changed_target else {}
            if graph_allowed:
                app.permitted(store.record())
                if model.choice(store.record(),'sharing')!='Yes':raise PermissionError('Workflow sharing has changed. Ask Clarity Engine before continuing.')
                if {w['id'] for w in incoming['workflows']}!=set(a['workflow_ids']):raise PermissionError('This view may edit only its explicitly assigned workflows.')
                if incoming['improvements'] or any(incoming['review'].values()):raise PermissionError('This assigned view may return workflow corrections only.')

            if model.has_content(incoming):
                app.check_terms(app.terms(a))
                if not app.accepted(incoming,a) or model.choice(incoming,'notes')!='Yes':
                    before=copy.deepcopy(current);after=copy.deepcopy(incoming)
                    for rec in [before,after]:
                        rec.pop('context',None);rec.pop('source_revision',None)
                        rec['answers']={k:v for k,v in rec['answers'].items() if not k.startswith('consent.')};rec['revision']=0
                    if before!=after:raise PermissionError('Accept the current privacy and security terms before adding or changing discovery answers. You can still update your choices.')
            saved=store.save(incoming,data.get('revision'),a)
            if app.accepted(incoming,a) and not app.accepted(current,a):
                store.db.execute('INSERT INTO acceptances VALUES (?,?,?,?,?)',(a['id'] if a else '',saved['revision'],time.time(),policies.fingerprint(app.terms(a)),dumps(dict(policies=policies.bundle(),terms=app.terms(a)))))
                store.db.commit()
            visible=app.visible(a)
            return self.send(200,dict(record=visible,completeness=app.completeness(a,visible),message='Saved.'))
        if path=='/api/diagram' and not write:
            from outputs import diagram_bundle
            workflow=q.get('workflow',['all'])[0];fmt=q.get('format',['svg'])[0]
            permitted=app.filtered_diagram(a,a['download_workflows'] if workflow=='all' else workflow) if a else app.permitted(store.record())
            payload,mime,name=diagram_bundle(permitted,workflow,fmt)
            return self.send(200,payload,mime,{'Content-Disposition':f'attachment; filename="{name}"'})
        if s['role']!='admin':raise PermissionError('This action is available only in the Clarity Engine managed record.')
        if path in ['/api/instructions/preview','/api/instructions/review'] and write:
            current=store.record()
            if type(data.get('revision')) is not int or data['revision']!=current['revision']:
                raise Conflict('The saved answers changed. Reopen and check the current version before preparing instructions.')
            permission_action=path.endswith('/review') and data.get('action')=='preparation'
            view,setup,stamp=app.instruction_view(current,require_preparation=not permission_action)
            if path.endswith('/review'):
                incoming=copy.deepcopy(current);setup=copy.deepcopy(setup)
                if permission_action:
                    by=model.text(data.get('by',''),160);evidence=model.text(data.get('evidence',''),2000)
                    if data.get('confirmed') is not True or not by.strip() or not evidence.strip():
                        raise ValueError('Record who has authority and how they confirmed that the current purpose and handling details cover local instruction preparation.')
                    setup['preparation']=dict(fingerprint=stamp,by=by,evidence=evidence)
                elif data.get('action')=='bindings':
                    status=instructions.inspect(view,setup,app.terms());keys=data.get('keys')
                    if data.get('snapshot')!=status['snapshot']:raise Conflict('The selected sources changed. Check the current answers again.')
                    if not isinstance(keys,list) or len(keys)>21 or any(not isinstance(k,str) or k not in instructions.specs() for k in keys) or len(set(keys))!=len(keys):
                        raise ValueError('Choose the instruction details you have checked.')
                    sources=instructions.catalog(view)
                    if any(instructions.eligible(k,setup['bindings'].get(k),sources[k],setup) for k in keys):
                        raise ValueError('Check the missing, conflicting or changed source details before confirming them.')
                    setup['review']=dict(fingerprint=status['snapshot'],keys=keys,checks={k:instructions.binding_snapshot(k,setup,sources,app.terms()) for k in keys})
                else:raise ValueError('Choose a supported instruction check.')
                incoming['instruction_setup']=setup;saved=store.save(incoming,data['revision'])
                return self.send(200,dict(record=saved,message='Instruction check saved. This permits local preparation only; account changes and client use still wait.'))
            mode=data.get('mode','preview')
            if mode not in ['sources','preview']:raise ValueError('Choose a supported instruction view.')
            result=instructions.inspect(view,setup,app.terms()) if mode=='sources' else instructions.assemble(view,setup,app.terms())
            return self.send(200,dict(result,revision=current['revision'],target=setup['target'],preparation_by=setup['preparation']['by']))
        if path=='/api/terms' and write:
            if 'terms_version' in data and data['terms_version']!=policies.fingerprint(app.terms()):raise Conflict('Handling details changed. Review the saved settings before retrying.')
            store.set('terms',app.check_terms(data.get('terms')));return self.send(200,{'terms':app.terms(),'terms_version':policies.fingerprint(app.terms()),'message':'Information terms saved. Permission choices remain separate.'})
        if path=='/api/history' and not write:
            return self.send(200,{'revisions':[dict(revision=x[0],saved=x[1]) for x in store.db.execute('SELECT rev,created FROM revisions ORDER BY rev DESC')], 'conflicts':[dict(id=x[0],assignment=x[1],base=x[2],current=x[3]) for x in store.db.execute('SELECT id,assignment,base,current FROM conflicts')]})
        if path=='/api/conflict' and not write:
            cid=q.get('id',[''])[0];row=store.db.execute('SELECT assignment,data FROM conflicts WHERE id=?',(cid,)).fetchone()
            if not row:raise ValueError('This conflict was not found.')
            if row[0]:raise PermissionError('Staff conflicts stay within the assigned respondent record. They cannot overwrite owner answers.')
            return self.send(200,{'record':json.loads(row[1]),'message':'Compare these answers with the saved version. Apply specific corrections, then save; this does not auto-merge.'})
        if path=='/api/restore' and write:
            row=store.db.execute('SELECT data FROM revisions WHERE rev=?',(data.get('target'),)).fetchone()
            if not row:raise ValueError('The earlier version was not found.')
            incoming=json.loads(row[0]);incoming['answers']={k:v for k,v in incoming['answers'].items() if not k.startswith('consent.')}
            if 'instruction_setup' in incoming:incoming['instruction_setup'].update(preparation={},review={})
            saved=store.save(incoming,data.get('revision'));return self.send(200,{'record':saved,'message':'Earlier answers restored as a new version. Current permission and instruction checks must be agreed again.'})
        if path=='/api/import' and write:
            incoming=model.validate(data.get('record'));incoming['answers']={k:v for k,v in incoming['answers'].items() if not k.startswith('consent.')}
            if 'instruction_setup' in incoming:incoming['instruction_setup'].update(preparation={},review={})
            saved=store.save(incoming,data.get('revision'));return self.send(200,{'record':saved,'message':'Supported local record restored; permission and instruction checks reset. Legacy HTML is not supported.'})
        if path=='/api/backup' and not write:
            return self.send(200,dumps(store.record()).encode(),'application/json',{'Content-Disposition':'attachment; filename="Clarity-Engine-managed-record.json"'})
        if path=='/api/assign' and write:
            operation=data.get('operation');receipt_key=None
            if operation is not None:
                if not isinstance(operation,str) or len(operation)!=36 or any(c not in '0123456789abcdef-' for c in operation):raise ValueError('The creation request needs a valid identifier.')
                receipt_key='assignment-request:'+operation;receipt=store.setting(receipt_key)
                signature=tokenhash(dumps(data))
                if receipt:
                    if receipt['signature']!=signature:raise Conflict('This creation request changed. Keep the entries and review the existing assigned view.')
                    return self.send(200,receipt['result'])
            if 'terms_version' in data and data['terms_version']!=policies.fingerprint(app.terms()):raise Conflict('Handling details changed. Review the saved settings before creating this view.')
            if 'source_revision' in data and data['source_revision']!=store.record()['revision']:raise Conflict('Saved answers changed. Review the current version before creating this view.')
            fields=model.strings(data.get('fields',[]));shared=model.strings(data.get('shared_fields',[]));workflow_ids=model.strings(data.get('workflow_ids',[]));available={d['id'] for d in model.FIELDS};master=store.record();role=data.get('role','staff')
            if role not in ['staff','owner'] or not (fields or workflow_ids) or not set(fields)<=available or any(k.startswith('consent.') for k in shared):raise ValueError('Choose a role and valid assigned questions. Sharing choices cannot be copied.')
            if role=='staff' and any(not k.startswith('staff.') and not k.startswith('consent.') for k in fields):raise ValueError('Use the shorter staff question set for a staff assignment.')
            if workflow_ids and (role!='owner' or not set(workflow_ids)<={w['id'] for w in master['workflows']}):raise ValueError('Choose existing workflows for an assigned owner view.')
            current_answers={}
            if shared or workflow_ids:
                permitted=app.permitted(master)
                current_answers=permitted['answers']
                app.check_sharing(master)
                if data.get('sharing')!='Yes' or model.choice(master,'sharing')!='Yes':raise PermissionError('Sharing needs a matching explicit Yes before preparing the assigned context.')
                if not set(shared)<=available:raise ValueError('An approved shared section is unknown.')
                unavailable=[next(d['label'] for d in model.FIELDS if d['id']==k) for k in shared if k not in current_answers]
                if unavailable:raise ValueError('These selected background answers are inactive or unavailable: '+', '.join(unavailable)+'. Review the selection before creating this view. Earlier answers are kept privately.')
            terms=app.check_terms(data.get('terms'));id='a_'+secrets.token_hex(12);key=secrets.token_urlsafe(32)
            a=dict(id=id,name=model.text(data.get('name',''),160),role=role,fields=fields,shared={k:copy.deepcopy(current_answers[k]) for k in shared if k in master['answers']},source_revision=master['revision'],terms=terms,active=True,downloads=False,download_workflows=[],workflow_ids=workflow_ids,workflow_record=app.workflow_subset(app.permitted(master),workflow_ids) if workflow_ids else None)
            if not a['name'].strip():raise ValueError('Give this assignment a recipient label. A role is enough.')
            result={'url':f'{app.origin}/access?key={key}','id':id,'message':('Assigned view created. Keep this link private; it works only during this rehearsal on the two agreed computers.' if app.secure else 'Local assigned view created. A named participant receives no automatic access. This link works only on this computer.')}
            # A receipt makes retries safe after a lost reply. It stores no unfinished draft.
            with store.db:
                store.db.execute('INSERT INTO assignments VALUES (?,?,?)',(id,tokenhash(key),dumps(a)))
                if receipt_key:store.db.execute('INSERT INTO settings VALUES (?,?)',(receipt_key,dumps({'signature':signature,'result':result})))
            return self.send(200,result)
        if path=='/api/assignments' and not write:
            rows=[]
            for raw, in store.db.execute('SELECT data FROM assignments'):
                a=json.loads(raw);rows.append({k:a[k] for k in ['id','name','role','fields','active','downloads','download_workflows','workflow_ids']}|{'revision':store.own(a)['revision']})
            return self.send(200,{'assignments':rows})
        if path=='/api/returns' and not write:
            a=store.assignment(q.get('id',[''])[0])
            if not a:raise ValueError('Assignment not found.')
            own=store.own(a)
            app.check_sharing(own,a)
            return self.send(200,{'record':own,'message':'Respondent statement only. Review alongside owner answers; never replaces them.'})
        if path=='/api/revoke' and write:
            a=store.assignment(data.get('id'))
            if not a:raise ValueError('Assignment not found.')
            a['active']=False;store.update_assignment(a);return self.send(200,{'message':'Assigned access withdrawn. Existing copies and screenshots are not erased.'})
        if path=='/api/download-control' and write:
            a=store.assignment(data.get('id'));master=store.record();ids=model.strings(data.get('workflows',[]));enabled=data.get('enabled')
            if not a or a['role']!='owner' or type(enabled) is not bool:raise ValueError('Only a selected owner/client view can receive workflow diagrams.')
            if not set(ids)<={w['id'] for w in master['workflows']}:raise ValueError('Choose existing workflows.')
            if enabled and (not ids or model.choice(master,'sharing')!='Yes'):raise PermissionError('Choose explicitly permitted workflows and agree sharing first.')
            if enabled:app.permitted(master)
            a['downloads']=enabled;a['download_workflows']=ids if enabled else [];store.update_assignment(a);return self.send(200,{'message':'Selected workflow diagram access updated. Browser saving and screenshots cannot be prevented.'})
        if path in ['/api/report','/api/findings'] and not write:
            from outputs import build_report, report_export
            record=app.permitted(store.record());fmt=q.get('format',[None])[0]
            if fmt:
                payload,mime,name=report_export(record,fmt);return self.send(200,payload,mime,{'Content-Disposition':f'attachment; filename="{name}"'})
            return self.send(200,build_report(record))
        return self.send(404,{'error':'This page or action was not found.'})
    def run_dispatch(self,write=False):
        try:
            with self.server.app.store.lock:self.dispatch(write)
        except model.ValidationError as e:self.send(400,{'error':str(e),'issues':e.issues})
        except Rejected as e:self.send(e.status,e.payload)
        except PermissionError as e:self.send(403,{'error':str(e)})
        except Conflict as e:self.send(409,{'error':str(e)})
        except (ValueError,TypeError,KeyError,OverflowError) as e:self.send(400,{'error':str(e) if isinstance(e,ValueError) else 'The submitted record is incomplete or invalid. The previous save remains available.'})
        except (ImportError,RuntimeError) as e:self.send(503,{'error':'This output is unavailable: '+str(e)+'. Previous saved answers are unchanged.'})
        except Exception:self.send(500,{'error':'This action could not finish. Saved answers remain available. Email brad@clarityengine.co.nz for help.'})
    def do_GET(self):self.run_dispatch()
    def do_POST(self):self.run_dispatch(True)

def make_server(path,port):
    server=ThreadingHTTPServer(('127.0.0.1',port),Handler)
    try:server.app=App(path,server.server_port)
    except Exception:
        server.server_close();raise
    return server
if __name__=='__main__':
    os.umask(0o077);parser=argparse.ArgumentParser(description='Clarity Engine local managed discovery');parser.add_argument('--port',type=int,default=8765);parser.add_argument('--data',type=Path,default=ROOT/'.local/record.sqlite3');parser.add_argument('--open',action='store_true');args=parser.parse_args();server=make_server(args.data,args.port)
    if args.open:webbrowser.open(f'http://127.0.0.1:{server.server_port}/access?key={server.app.admin_key}')
    print(f'Clarity Engine local form ready on 127.0.0.1:{server.server_port}. Use --open to open the managed view. No remote access.',flush=True)
    try:server.serve_forever()
    except KeyboardInterrupt:server.server_close()

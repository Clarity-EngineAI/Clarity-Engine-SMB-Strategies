"""Clarity Engine local managed-record schema. No external services."""
import copy, json, re, uuid, ipaddress
from contextvars import ContextVar
from urllib.parse import urlparse
STATES = ['unanswered','answered','unknown','declined','deferred','conflict']
UNKNOWN = "I don't know yet"
AREAS = ['Sales and customer relationships','Marketing and promotion','People and HR','Finance and administration','Operations, jobs and service delivery','Purchasing, suppliers and stock','Customer support','IT, information and security','Management and planning','Something else']
FIELDS=[]
def field(id, section, label, hint='', type='text', options=None, when=None, followup=False, alone=None):
    d=dict(id=id,section=section,label=label,hint=hint,type=type,followup=followup)
    if options: d['options']=options
    if when: d['when']=when
    if alone: d['alone']=alone
    FIELDS.append(d)
def yes(id,section,label,detail=None):
    field(id,section,label,type='select',options=['Yes','No',UNKNOWN])
    if detail: field(id+'.detail',section,detail,when={'id':id,'values':['Yes']})
field('consent.terms','agreement','Accept the privacy and security terms',type='select',options=['Yes','No'])
field('consent.terms_version','agreement','Accepted handling version')
for name,label in [('notes','Notes and saved answers'),('recording','Recording'),('ai','AI processing'),('sharing','Sharing')]:
    field('consent.'+name,'agreement',label,type='select',options=['Yes','No','Discuss first'])
field('consent.restrictions','agreement','Are there any limits on these uses?','You can change your choice. A blank answer or Discuss first means the affected use waits.')
field('consent.no_limits','agreement','No extra limits',type='select',options=['Yes'])
field('business.name','business','What is the business called?')
field('business.work','business','What does the business do?','For example: we repair garden equipment.')
# Ranking replaces the old tick list (CE-FORMQUESTIONS-20261113). All area follow-on questions still show once 1st priority is set.
field('business.areas','business','Which parts of the business should we understand?','Choose the whole business or select particular parts.',type='multi',options=['The whole business',*AREAS,UNKNOWN])
field('business.priority_1','business','Which part matters most right now? (1st)','We still ask about every part. Your ranking only sets what we tackle first.',type='select',options=[*AREAS,UNKNOWN])
field('business.priority_2','business','Which part is second?',type='select',options=[*AREAS,UNKNOWN])
field('business.priority_3','business','Which part is third?','The parts you did not pick show as not a priority yet.',type='select',options=[*AREAS,UNKNOWN])
field('business.other_area','business','Which other part?',when={'ids':['business.priority_1','business.priority_2','business.priority_3'],'values':['Something else']})
field('business.arrangements','business','How is work arranged?','Hybrid means a mix of work at business premises and elsewhere.',type='multi',options=['Office based','Remote','Hybrid','Varying',UNKNOWN])
field('business.locations','business','Where does the work happen?','Choose types of places. Do not give home addresses.',type='multi',options=['Business premises','Home','Customer sites','Travelling','Somewhere else',UNKNOWN])
field('business.location_other','business','Where else?','No private addresses.',when={'id':'business.locations','values':['Somewhere else']})
field('business.location_relevant','business','Earlier location choice',type='select',options=['Yes','No',UNKNOWN],followup=True)
FIELDS[-1]['legacy_hidden']=True
field('business.base','business','Where is the business based?','Town, city or region is enough. Leave out private addresses.')
field('business.service_areas','business','Which towns, regions or countries do you serve?','For example: Wellington region, all of New Zealand, or online worldwide. You can choose I don’t know yet below.')
field('ai.personal','ai','Have you used AI before?','AI means artificial intelligence: software that can help with writing or summarising. It can make mistakes.',type='select',options=['Yes','A little','No',UNKNOWN])
field('ai.tried','ai','What have you tried?',when={'id':'ai.personal','values':['Yes','A little']})
yes('ai.business','ai','Does anyone use AI for this business?','What do staff or outside helpers use it for?')
field('ai.help','ai','What would you like help understanding?','For example: how to keep customer details out of it.')
REPLY_STYLES=['Quick update','Plain explanation','Step by step','Help me decide']
field('reply.style','ai','Which everyday reply style would you like?','This sets how the AI answers you. Quick update: "Quote sent. Waiting to hear back." Plain explanation: "The quote is late because the supplier has not replied yet." Step by step: "1. Open the quote. 2. Check the total. 3. Send it." Help me decide: "Option A costs less. Option B is quicker." Plain explanation is a good start. You can change it later.',type='select',options=[*REPLY_STYLES,UNKNOWN])
field('reply.tried','ai','Which styles did you try before choosing?','For example: Plain explanation and Quick update.',when={'id':'reply.style','values':REPLY_STYLES})
field('people.roles','people','Who does the work?','Roles or teams are enough. Add shared people below if you need to link them to tasks.')
field('people.outside','people','Who helps from outside the business?','A role or support company is enough.')
field('tools.overview','tools','Which accounts and tools do you already use?','List names only. Never enter passwords, sign-in codes or private account links. Add shared software below for task links.')
# Platform profile (CE-FORM-PLATFORMS-CHATGPT). Plan choices match the plan names in platform_cards/; a provider without a card keeps a written answer.
PROVIDERS=['ChatGPT (OpenAI)','Claude (Anthropic)','Gemini (Google)','Copilot (Microsoft)','Grok (xAI)','Something else','None yet']
PLANS={'ChatGPT (OpenAI)':['Free','Go','Plus','Pro','Business','Enterprise'],'Claude (Anthropic)':['Pro','Max','Ultra','Team']}
SERVICE_KEYS={p:p.split()[0].lower() for p in PLANS}
ACCOUNT_TYPES=['Personal','Business','Managed by work or school',UNKNOWN]
SETTINGS_CONTROL=['The owner','Someone else in the business','An outside IT helper','A workplace administrator',UNKNOWN]
WORK_APPS=['ChatGPT Work (in the ChatGPT desktop app)','Codex (writes code)','Claude Cowork (Claude doing tasks)','Claude Code (writes code)']
# One service per setup until CE-SETUPPLAN-STEP1. Kept so old records still read; _validate copies them into the per-service questions.
field('platform.provider','tools','Which AI service will this setup use?','Pick the one the business uses most. You can add others later.',type='select',options=[*PROVIDERS,UNKNOWN])
field('platform.account_type','tools','Whose account is it?','Personal means someone pays for it themselves. Managed means a workplace or school controls it.',type='select',options=ACCOUNT_TYPES)
field('platform.settings_control','tools','Who can change the account settings?','A role or support company is enough.',type='select',options=SETTINGS_CONTROL)
for f in FIELDS[-3:]: f['legacy_hidden']=True
field('platform.services','tools','Which AI services does the business use?','Tick every one anyone uses for work, even a free plan. Names only, never passwords.',type='multi',options=[*PROVIDERS,UNKNOWN],alone=['None yet'])
field('platform.provider_other','tools','Which other AI service?',when={'id':'platform.services','values':['Something else']})
for p,k in SERVICE_KEYS.items():
    name=p.split()[0];shown={'id':'platform.services','values':[p]}
    field('platform.plan_'+k,'tools',f'Which {name} plan is it?',f'The plan name shows in {name} under Settings. No sign-in needed now.',type='select',options=[*PLANS[p],*(['Another plan'] if k=='claude' else []),UNKNOWN],when=shown)
    field('platform.account_'+k,'tools',f'Whose {name} account is it?','Personal means someone pays for it themselves. Managed means a workplace or school controls it.',type='select',options=ACCOUNT_TYPES,when=shown)
    field('platform.control_'+k,'tools',f'Who can change the {name} settings?','A role or support company is enough.',type='select',options=SETTINGS_CONTROL,when=shown)
field('platform.plan_other','tools','Write the plan name for each service you ticked.','Use the plan name as it shows in the account. If you are not sure, choose I don\'t know yet.',when={'id':'platform.services','values':['Gemini (Google)','Copilot (Microsoft)','Grok (xAI)','Something else']})
field('platform.work_apps','tools','Do you currently have any AI tools that open your files or run tasks by themselves?','These need extra care because they can change things without asking. Tick any you know about.',type='multi',options=[*WORK_APPS,'None of these',UNKNOWN],when={'id':'platform.services','values':list(PLANS)},alone=['None of these'])
field('platform.devices','tools','Where will people use it?','Tick every place anyone would use it.',type='multi',options=['Web browser','Mac app','Windows app','iPhone or iPad app','Android app',UNKNOWN])
field('platform.seen_date','tools','When was the plan last seen in the account?','For example: 30 October 2026. Leave it blank if nobody has looked yet.')
field('protection.information','protection','What information needs protecting?','Name types of information, not private contents.')
field('protection.backup_help','protection','Who checks your backups or can help confirm how files would be recovered?','A role or support company is enough.')
field('protection.signin_help','protection','Who can help with signing in?','Keep this separate from backup and recovery help. Do not enter credentials.')
field('protection.setup','protection','What setup checks are still needed?','For example: confirm access, file keeping periods, backup scope or recovery. An interview answer does not prove a check worked.')
# Rewritten 10 November 2026 (D-SETUPPLAN-FORMFIRST-20261110) so an owner can answer them. Old answers stay in the record and are shown to Brad; nothing is copied from them.
# Checking the plan in the account and working out setup checks move to the setup plan. The tick list follows the AI policy's "Never put these into AI" list.
NEVER_IN_AI=['Customer contact details','Passwords, login codes and security answers','Bank account, card and payment details','IRD, driver licence and passport numbers','Health information','Staff pay, performance or personal matters','Anything a customer or contract says is confidential','Something else']
LOOKS_AFTER=['Me (the owner)','Someone else in the business','An outside IT company','Nobody does this yet',UNKNOWN]
field('protection.kinds','protection','Which of these kinds of information does the business keep?','Tick every kind the business keeps, on a computer or on paper. Tick the kind only. Never type the information itself.',type='multi',options=[*NEVER_IN_AI,'None of these',UNKNOWN],alone=['None of these'])
field('protection.kinds_other','protection','What else needs keeping private?','Name the kind of information, not the information itself.',when={'id':'protection.kinds','values':['Something else']})
field('protection.backup_by','protection',"Who looks after backups of the business's files?",'A backup is a second copy of your files, kept somewhere safe in case something goes wrong. Nobody does this yet is a fine answer.',type='select',options=LOOKS_AFTER)
field('protection.signin_by','protection','Who helps when someone cannot sign in?','For example, after a forgotten password or a lost phone. Never type passwords here.',type='select',options=LOOKS_AFTER)
# Area follow-ons show once 1st priority is set (any named area), so every area is understood. Ranking is order only.
RANKED_AREAS=list(AREAS)
field('work.ordinary','work','Follow one ordinary piece of work. What happens?','Start to finish, using general labels rather than customer names. For example: a customer asks for a price, we measure the job, write the quote and send it. Add the steps below.')
field('work.sales','work','How do you record and follow up a new enquiry?',when={'id':'business.priority_1','values':RANKED_AREAS})
field('work.sales_gaps','work','Where do enquiries or follow-ups get missed, delayed or repeated?','For example: emails left unread over a weekend.',when={'id':'business.priority_1','values':RANKED_AREAS})
field('work.marketing','work','What do you do now to promote the business?','For example: referrals, a website or social posts.',when={'id':'business.priority_1','values':RANKED_AREAS})
field('work.marketing_checks','work','How is that work planned, checked and approved?',when={'id':'business.priority_1','values':RANKED_AREAS})
field('work.marketing_planned','work','How is that promotional work planned?','For example: we plan posts each Monday.',when={'id':'business.priority_1','values':RANKED_AREAS})
field('work.marketing_checked','work','Who checks it before it goes out?','For example: I read every post before it goes out.',when={'id':'business.priority_1','values':RANKED_AREAS})
field('work.marketing_approved','work','Who gives the final say?','For example: only I approve paid ads.',when={'id':'business.priority_1','values':RANKED_AREAS})
field('work.marketing_results','work','How do you tell whether it helped?','Record the source and period. Keep estimates separate from measured results.',when={'id':'business.priority_1','values':RANKED_AREAS})
field('work.people','work','Which work involving people should we understand?','For example: hiring, starting work, leave, rosters, training or leaving. Do not give private employment case details.',when={'id':'business.priority_1','values':RANKED_AREAS})
field('work.people_privacy','work','Which parts need to stay private, and who may use them?',when={'id':'business.priority_1','values':RANKED_AREAS})
PEOPLE_PRIVATE=['Pay and wages','Performance or warnings','Leave and sick leave','Hiring and job applications','Health or injury notes','Something else']
field('work.people_private_kinds','work','Which people-related parts need to stay private?','Tick every kind. Never type the private details themselves.',type='multi',options=[*PEOPLE_PRIVATE,'None of these',UNKNOWN],alone=['None of these'],when={'id':'business.priority_1','values':RANKED_AREAS})
field('work.people_private_other','work','What else needs to stay private?','Name the kind only.',when={'id':'work.people_private_kinds','values':['Something else']})
field('work.people_private_who','work','Who may see each kind you ticked?','For example: pay stays with me and the bookkeeper.',when={'id':'work.people_private_kinds','values':PEOPLE_PRIVATE})
field('exceptions.case','exceptions','What changes when the usual steps do not work?','For example: the glass breaks, so we remake it. Include work that comes back or has to wait.')
field('frustrations.work','frustrations','What work feels slow, repeated or frustrating?')
FRUSTRATION_KINDS=['Replying to the same questions','Chasing quotes or unpaid invoices','Reworking jobs that come back','Finding the latest file or price','Booking or changing appointments','Writing the same kind of message again','Something else']
field('frustrations.kinds','frustrations','What work feels slow, repeated or frustrating?','Tick every one that fits. You can add more in the next boxes.',type='multi',options=[*FRUSTRATION_KINDS,'None of these',UNKNOWN],alone=['None of these'])
field('frustrations.kinds_other','frustrations','What else feels slow or frustrating?',when={'id':'frustrations.kinds','values':['Something else']})
field('frustrations.extra','frustrations','Anything else to add?','Optional. Leave blank if the ticks cover it.')
FIELDS[-1]['optional']=True
field('frustrations.frequency','frustrations','How often does it happen, and how long does it take?','Include checking and correction. Say whether this is an estimate or a measurement.')
field('summary.review','summary','Does this describe how your work really happens?','Say what is missing or wrong. For example: "We also take orders by text message, and that is not here." If you are not sure, choose I don\'t know yet. To fix an answer, go back to that section and change it there.')
field('summary.limits','summary','What could we not check?','Everything here is what you told us. For example: "Nobody has looked at the account settings yet" or "We did not see how the backups work."')
field('summary.next','summary','What happens next, and who follows it up?','For example: "Brad sends the setup plan by Friday." Looking over your answers does not give anyone permission to change your accounts or systems.')
for key,label in [('role','What is your role?'),('work','What work do you usually do?'),('tools','Which tools or AI do you use for this work?'),('frustrations','What feels slow, repeated or frustrating?'),('checks','How do you check the result?'),('handovers','Who do you pass work to, what do they receive and what do they do next?'),('support','What support or training would help?')]:
    field('staff.'+key,'work' if key in ['work','checks','handovers'] else 'people' if key=='role' else 'tools' if key=='tools' else 'frustrations',label)
# Retire rewritten questions after every replacement id exists. Old answers stay in the record for Brad.
for d in FIELDS:
    replaced={'protection.information':['protection.kinds','protection.kinds_other'],'protection.backup_help':['protection.backup_by'],'protection.signin_help':['protection.signin_by'],'platform.seen_date':[],'protection.setup':[],
              'business.areas':['business.priority_1','business.priority_2','business.priority_3'],
              'work.marketing_checks':['work.marketing_planned','work.marketing_checked','work.marketing_approved'],
              'work.people_privacy':['work.people_private_kinds','work.people_private_other','work.people_private_who'],
              'frustrations.work':['frustrations.kinds','frustrations.kinds_other','frustrations.extra']}.get(d['id'])
    if replaced is not None: d.update(legacy_hidden=True,retired=True,replaced_by=replaced)
# Full historical questionnaire is retained as explicit follow-up, not an automatic migration.
def add_full_questions(path):
    source=json.loads(path.read_text())
    for s in source['sections']:
        for q in s['questions']:
            if q['id'] in [f['id'] for f in FIELDS]: continue
            field(q['id'],'followup',q['title'],q.get('hint',''),followup=True)
            exact_reuse={'CE-Q01-01':'business.work','CE-Q01-06':'ai.personal','CE-Q01-07':'ai.tried','CE-Q01-11':'ai.help','CE-Q02-07':'protection.signin_by','CE-Q03-01':'tools.overview','CE-Q04-01':'protection.kinds','CE-Q10-01':'frustrations.kinds'}
            if q['id'] in exact_reuse:FIELDS[-1]['reuse_of']=exact_reuse[q['id']]
            if q['id']=='CE-Q01-03':
                FIELDS[-1].update(label='Do the work arrangement and location answers need more detail?',hint='Reopen Your business to change the work arrangements or types of locations. Do not give home addresses.')


def new_record():
    return dict(schema='ce-managed-1',revision=0,answers={},people=[],tools=[],materials=[],workflows=[],improvements=[],review=dict(corrections='',limits='',next=''))

_historic_long_text = ContextVar('historic_long_text', default=frozenset())

def text(value,limit=12000):
    if not isinstance(value,str) or (len(value)>limit and not (limit==12000 and value in _historic_long_text.get())): raise ValueError('A text answer is missing or too long. Keep it to '+format(limit,',')+' characters or fewer.')
    return value

def ident(value,empty=False):
    if empty and value=='': return value
    if not isinstance(value,str) or not re.fullmatch(r'[A-Za-z0-9_-]{1,80}',value): raise ValueError('A record reference is invalid.')
    return value

def objects(value,limit=200):
    if not isinstance(value,list) or len(value)>limit or not all(isinstance(x,dict) for x in value): raise ValueError('A repeated list is invalid or too long.')
    return value

def clean_obj(x,keys,arrays=None,bools=()):
    arrays=arrays or {}
    if set(x)-set(keys)-set(arrays)-set(bools): raise ValueError('An item contains unsupported fields.')
    o={k:ident(x.get(k,'')) if k=='id' else text(x.get(k,'')) for k in keys}
    for k,fn in arrays.items(): o[k]=fn(x.get(k,[]))
    for k in bools:
        v=x.get(k,False)
        if not isinstance(v,bool): raise ValueError('A confirmation must be true or false.')
        o[k]=v
    return o

def strings(value):
    if not isinstance(value,list) or len(value)>200 or not all(isinstance(x,str) and len(x)<=160 for x in value): raise ValueError('A selection list is invalid.')
    return list(dict.fromkeys(value))

class ValidationError(ValueError):
    """Located, role-scoped feedback; the original error string remains available."""
    def __init__(self, issues):
        self.issues = issues
        super().__init__(issues[0]['message'])


def meaningful(value):
    return bool(value) if isinstance(value, list) else isinstance(value, str) and bool(value.strip())


def scoped_issues(record, allowed_fields=None, baseline=None, include_historic=False):
    """Only caller-visible paths; no answer contents are echoed in messages.

    Baseline is supplied by the server from this same persisted record, never HTTP.
    Historic exceptions cover exact blank answer objects and exact long strings only.
    """
    if not isinstance(record, dict): return []
    issues = []
    allowed = set(allowed_fields) if allowed_fields is not None else {d['id'] for d in FIELDS}
    baseline = baseline if isinstance(baseline, dict) else {}
    def add(code, path, message, historic=False):
        if not historic or include_historic:
            issues.append(dict(code=code, path=path, message=message, **({'historic':True} if historic else {})))
    def rows(value):
        return [x for x in value if isinstance(x,dict) and isinstance(x.get('id'),str) and re.fullmatch(r'[A-Za-z0-9_-]{1,80}',x['id'])] if isinstance(value,list) else []
    answers = record.get('answers',{})
    if isinstance(answers,dict):
        for key,a in answers.items():
            if key not in allowed or not isinstance(a,dict): continue
            if a.get('state')=='answered' and not meaningful(a.get('value','')):
                historic = a == baseline.get('answers',{}).get(key)
                add('blank_answer',['answers',key], 'No answer is recorded here. Add an answer or choose another status.',historic)
            value=a.get('value')
            if isinstance(value,str) and len(value)>12000:
                historic=value == baseline.get('answers',{}).get(key,{}).get('value')
                add('text_too_long',['answers',key], f'This answer has {len(value):,} characters. Keep it to 12,000 characters or fewer. All your words are kept.',historic)
    collections={'people','tools','materials','workflows','improvements','accounts','tasks','connections','contributions','material_links','handovers'}
    def walk(value, old, path):
        if isinstance(value,dict):
            for key,child in value.items():
                if key!='id': walk(child,old.get(key) if isinstance(old,dict) else None,path+[key])
        elif isinstance(value,list) and path[-1] in collections:
            old_ids={x['id']:x for x in rows(old)}
            for item in rows(value):walk(item,old_ids.get(item['id']),path+['@'+item['id']])
        elif isinstance(value,str) and len(value)>12000:
            add('text_too_long',path,f'This answer has {len(value):,} characters. Keep it to 12,000 characters or fewer. All your words are kept.',value==old)
    for key in ['people','tools','materials','workflows','improvements','review']:
        walk(record.get(key),baseline.get(key),[key])
    workflows=rows(record.get('workflows'))
    tasksets={w['id']:{t['id'] for t in rows(w.get('tasks'))} for w in workflows}
    def reference(value, choices, path, label):
        if value and value not in choices:
            add('invalid_reference',path,label+' no longer matches this workflow. Choose the intended item. The recorded choice is kept until you change it.')
    for w in workflows:
        wp=['workflows','@'+w['id']];ids=tasksets[w['id']]
        for t in rows(w.get('tasks')):
            tp=wp+['tasks','@'+t['id']]
            reference(t.get('parent'),ids,tp+['parent'],'The parent task')
            for item in t.get('join_required',[]) if isinstance(t.get('join_required',[]),list) else []:
                reference(item,ids,tp+['join_required'],'A required task')
        for c in rows(w.get('connections')):
            cp=wp+['connections','@'+c['id']]
            reference(c.get('from'),ids,cp+['from'],'The starting task')
            reference(c.get('workflow'),tasksets,cp+['workflow'],'The destination workflow')
            reference(c.get('to'),tasksets.get(c.get('workflow'),set()) if c.get('workflow') else ids,cp+['to'],'The destination task')
            for item in c.get('required',[]) if isinstance(c.get('required',[]),list) else []:
                reference(item,ids,cp+['required'],'A required task')
            if c.get('kind') in ['finished','unknown'] and (c.get('to') or c.get('workflow')):
                add('invalid_reference',cp+['kind'],'An end or unknown path still has a destination. Choose the intended connection type or deliberately clear the destination.')
    for i in rows(record.get('improvements')):
        ip=['improvements','@'+i['id']]
        reference(i.get('workflow'),tasksets,ip+['workflow'],'The related workflow')
        reference(i.get('task'),tasksets.get(i.get('workflow'),set()),ip+['task'],'The related task')
    # Several missing required links share one control. Keep one useful message per path/code.
    return list({(tuple(i['path']),i['code']):i for i in issues}.values())


def validate(input,allowed_fields=None,assigned=False,*,baseline=None):
    issues=scoped_issues(input,allowed_fields,baseline)
    if issues:raise ValidationError(issues)
    # The preflight checked every default-limit leaf against its exact stable path.
    # ContextVar keeps the narrow legacy exception isolated across request threads.
    historic=set()
    def collect(value):
        if isinstance(value,str) and len(value)>12000:historic.add(value)
        elif isinstance(value,dict):
            for k,v in value.items():
                if k!='instruction_setup':collect(v)
        elif isinstance(value,list):
            for v in value:collect(v)
    if baseline is not None:collect(input)
    token=_historic_long_text.set(frozenset(historic))
    try:return _validate(input,allowed_fields,assigned)
    finally:_historic_long_text.reset(token)


def carry_platform(answers,allowed):
    """A record saved before services could be ticked keeps its one-service answers and gains the new questions from them."""
    old=answers.get('platform.provider')
    if not old or 'platform.services' in answers or 'platform.services' not in allowed: return
    answers['platform.services']=dict(state=old['state'],value=[old['value']] if old['value'] else [])
    k=SERVICE_KEYS.get(old['value'])
    if not k: return
    for legacy,new in [('platform.account_type','platform.account_'+k),('platform.settings_control','platform.control_'+k)]:
        if legacy in answers and new not in answers and new in allowed: answers[new]=dict(answers[legacy])


def _validate(input,allowed_fields=None,assigned=False):
    if not isinstance(input,dict) or input.get('schema')!='ce-managed-1': raise ValueError('This saved format is not supported. Keep the original and ask Clarity Engine for help.')
    if set(input)-{'schema','revision','answers','people','tools','materials','workflows','improvements','review','instruction_setup'}: raise ValueError('The record contains unsupported fields.')
    if type(input.get('revision')) is not int or input['revision']<0: raise ValueError('The answer version is invalid.')
    out=new_record();out['revision']=input['revision'];descs={x['id']:x for x in FIELDS};allowed=set(allowed_fields) if allowed_fields is not None else set(descs)
    answers=input.get('answers',{})
    if not isinstance(answers,dict) or len(answers)>500: raise ValueError('The answer list is invalid.')
    for k,a in answers.items():
        if k not in allowed or k not in descs or not isinstance(a,dict) or set(a)-{'state','value'}: raise ValueError('This question is outside the assigned form.')
        state=a.get('state','unanswered')
        if state not in STATES: raise ValueError('An answer state is invalid.')
        d=descs[k];value=a.get('value',[] if d['type']=='multi' else '')
        if d['type']=='multi':
            value=strings(value)
            if any(v not in d['options'] for v in value): raise ValueError('Choose a listed answer.')
            if k=='business.areas' and 'The whole business' in value and len(value)>1: raise ValueError('Choose the whole business on its own, or select particular parts.')
            if UNKNOWN in value and len(value)>1: raise ValueError('Choose unknown on its own, or choose the known answers.')
            for x in d.get('alone',[]):
                if x in value and len(value)>1: raise ValueError(f'Choose {x} on its own, or choose the others.')
        else:
            value=text(value)
            if d['type']=='select' and value and value not in d['options']: raise ValueError('Choose a listed answer.')
        if k.startswith('consent.') and k!='consent.restrictions' and state!='answered' and value: raise ValueError('A permission choice must be explicitly answered.')
        out['answers'][k]=dict(state=state,value=value)
    prios=[out['answers'].get('business.priority_'+str(i),{}).get('value') for i in (1,2,3)]
    picked=[p for p in prios if p and p!=UNKNOWN]
    if len(picked)!=len(set(picked)): raise ValueError('Choose a different part for each place in the ranking.')
    carry_platform(out['answers'],allowed)
    if assigned:
        if 'instruction_setup' in input: raise ValueError('Instruction setup is available only in the managed record.')
        if any(input.get(k) for k in ['people','tools','materials','workflows','improvements']) or any(input.get('review',{}).values()): raise ValueError('An assigned form cannot change the managed workflows.')
        return out
    out['people']=[clean_obj(x,['id','name','role']) for x in objects(input.get('people',[]))]
    toolkeys=['id','name','business_use','website','help_link','limitations','account_use','controller','settings','users','connected_ai','connected_ai_detail','automatic_ai','automatic_ai_detail','incoming_ai','incoming_ai_detail']
    out['tools']=[clean_obj(x,toolkeys,{'accounts':lambda value:[clean_obj(a,['id','label','use','controller','settings','users']) for a in objects(value)]}) for x in objects(input.get('tools',[]))]
    for t in out['tools']:
        for k in ['website','help_link']:
            if t[k] and (not re.fullmatch(r'https://[^\s/?#]+(?:/[^\s?#]*)?',t[k]) or '@' in t[k]): raise ValueError('Use a public official HTTPS website or help link, with no private account or query details.')
            if t[k]:
                url=urlparse(t[k]);host=url.hostname or ''
                if url.port is not None or '.' not in host or host.lower()=='localhost' or host.lower().endswith(('.local','.localhost','.internal')):
                    raise ValueError('Use a public official website, not a local or private account link.')
                try:
                    if not ipaddress.ip_address(host).is_global:raise ValueError('Use a public official website, not a private address.')
                except ValueError as error:
                    if 'public official' in str(error):raise

    out['materials']=[clean_obj(x,['id','name','kind','version','location']) for x in objects(input.get('materials',[]))]
    global_ids=set()
    def unique(items):
        for x in items:
            if x['id'] in global_ids: raise ValueError('Two records have the same reference.')
            global_ids.add(x['id'])
    for name in ['people','tools','materials']: unique(out[name])
    for tool in out['tools']: unique(tool['accounts'])
    people={x['id'] for x in out['people']};tools={x['id'] for x in out['tools']};mats={x['id'] for x in out['materials']}
    def ref(v,choices):
        if v and v not in choices: raise ValueError('A linked item is missing. Keep its record or correct the link.')
    workflows=objects(input.get('workflows',[]),100);wfids={ident(w.get('id')) for w in workflows}
    for w in workflows:
        tasks=[]
        for t in objects(w.get('tasks',[]),500):
            cs=[clean_obj(c,['id','person','tool','kind','work','continues']) for c in objects(t.get('contributions',[]))]
            for c in cs:
                ref(c['person'],people);ref(c['tool'],tools)
                if c['kind'] not in ['','human','software','mixed','unknown']: raise ValueError('Choose a contribution type.')
            ms=[clean_obj(m,['id','material','action','purpose','version']) for m in objects(t.get('material_links',[]))]
            for m in ms:
                ref(m['material'],mats)
                if m['action'] not in ['','uses','creates','updates']: raise ValueError('Choose uses, creates or updates.')
            hs=[clean_obj(h,['id','recipient','receives','next']) for h in objects(t.get('handovers',[]))]
            checks=t.get('checks',{});approval=t.get('approval',{})
            ct=clean_obj({k:v for k,v in t.items() if k not in ['checks','approval']},['id','name','parent','completion_rule','combination','inputs','outputs','join_rule'],{'contributions':lambda _:cs,'material_links':lambda _:ms,'handovers':lambda _:hs,'join_required':strings},['finished'])
            ct['checks']=clean_obj(checks,['who','other','what','when','wrong'],{'methods':strings})
            ct['approval']=clean_obj(approval,['who','action','wait','evidence'])
            for group in [cs,ms,hs]: unique(group)
            tasks.append(ct)
        unique(tasks);ids={t['id'] for t in tasks};lookup={t['id']:t for t in tasks}
        for t in tasks:
            ref(t['parent'],ids)
            if t['parent'] and (t['parent']==t['id'] or lookup[t['parent']]['parent']): raise ValueError('Use only one level of subtasks.')
            if t['completion_rule'] not in ['', 'All subtasks','Any one','A particular combination',UNKNOWN]: raise ValueError('Choose a completion rule.')
            for v in t['join_required']:ref(v,ids)
        links=[clean_obj(c,['id','from','to','workflow','kind','condition'],{'required':strings}) for c in objects(w.get('connections',[]),1000)]
        unique(links)
        for c in links:
            ref(c['from'],ids);ref(c['workflow'],wfids)
            target_ids={t.get('id') for z in workflows if z.get('id')==c['workflow'] for t in z.get('tasks',[])} if c['workflow'] else ids
            ref(c['to'],target_ids)
            for v in c['required']:ref(v,ids)
            if c['kind'] not in ['next','parallel','conditional','related','return','finished','unknown']:raise ValueError('Choose a connection type.')
            if c['kind'] in ['finished','unknown'] and (c['to'] or c['workflow']):raise ValueError('An end or unknown path cannot also point to a task.')
        cw=clean_obj({k:v for k,v in w.items() if k not in ['tasks','connections']},['id','name','purpose','start','finish','performer_mode','review'],{'areas':strings})
        if cw['performer_mode'] not in ['','One person','More than one person','Software only',UNKNOWN]:raise ValueError('Choose who normally carries out the work.')
        cw.update(tasks=tasks,connections=links);out['workflows'].append(cw)
    unique(out['workflows'])
    impkeys=['id','title','workflow','task','type','dependency','effort','complexity','value','uncertainty','risk','exposure','access','incorrect','external','cost','failure','safeguards','human_checks','fallback','approvals','included','excluded','state']
    out['improvements']=[clean_obj(x,impkeys) for x in objects(input.get('improvements',[]))]
    unique(out['improvements'])
    for i in out['improvements']:
        ref(i['workflow'],wfids)
        linked_tasks={t['id'] for w in out['workflows'] if w['id']==i['workflow'] for t in w['tasks']}
        ref(i['task'],linked_tasks)
        if i['state'] not in ['','proposed']:raise ValueError('Recommendations cannot authorise implementation.')
        i['state']='proposed'
    out['review']=clean_obj(input.get('review',{}),['corrections','limits','next'])
    if 'instruction_setup' in input:
        from instruction_templates import validate as validate_setup
        out['instruction_setup']=validate_setup(input['instruction_setup'],out)
    return out

def choice(record,name):
    a=record.get('answers',{}).get('consent.'+name,{})
    return a.get('value') if a.get('state')=='answered' else ''

def has_content(record):
    return any(not k.startswith('consent.') and (a.get('value') or a.get('state')!='unanswered') for k,a in record['answers'].items()) or any(record[k] for k in ['people','tools','materials','workflows','improvements']) or any(record.get('review',{}).values()) or bool(record.get('instruction_setup'))

def check_restrictions(record):
    """An unresolved limit never grants output or sharing permission. Only the separate No extra limits tick, with no written limit, lets it go ahead."""
    limit=record.get('answers',{}).get('consent.restrictions',{})
    if limit.get('state','unanswered') not in ['answered','unanswered'] or limit.get('value',''):
        raise PermissionError('Recorded information limits need clarification before outputs or shared copies can be prepared. Private saved answers are kept.')
    if choice(record,'no_limits')!='Yes':
        raise PermissionError('Outputs and shared copies wait until No extra limits is ticked or the limits are discussed. Private saved answers are kept.')

def permitted(record):
    if choice(record,'terms')!='Yes': raise PermissionError('Accept the privacy and security terms before using discovery answers.')
    if choice(record,'notes')!='Yes': raise PermissionError('Notes and saved answers are waiting for permission. Choose Yes only after the terms are agreed.')
    check_restrictions(record)
    out=copy.deepcopy(record)
    out.pop('instruction_setup',None) # Setup belongs only to managed instruction preparation and private recovery.
    out['field_labels']={d['id']:d['label'] for d in FIELDS}
    for a in out['answers'].values():
        if a.get('state')=='answered' and not meaningful(a.get('value')):a['state']='unanswered'
    for tool in out['tools']:
        for flag in ['connected_ai','automatic_ai','incoming_ai']:
            if tool.get(flag)!='Yes':tool[flag+'_detail']=''
    # Only active short-route gaps are required. Optional follow-ups remain available separately.
    for d in FIELDS:
        if not d.get('followup') and not d['id'].startswith(('staff.','consent.')):
            out['answers'].setdefault(d['id'],dict(state='unanswered',value=[] if d['type']=='multi' else ''))
    # Inactive follow-ups remain in history, never used in derived outputs.
    for d in FIELDS:
        if not shown(d,out['answers']):out['answers'].pop(d['id'],None)
    return out

def shown(d,answers):
    """Whether the form shows this question. A retired question never shows; one that follows a choice shows only while that choice is made."""
    if d.get('legacy_hidden'): return False
    when=d.get('when')
    if not when: return True
    ids=when.get('ids') or [when['id']]
    for fid in ids:
        a=answers.get(fid,{});v=a.get('value');values=v if isinstance(v,list) else [v]
        if fid=='business.areas' and 'The whole business' in values: values=[x for x in AREAS if x!='Something else']
        if a.get('state')=='answered' and bool(set(values)&set(when['values'])): return True
    return False

# Brad, 10 November 2026 (D-SETUPPLAN-FORMFIRST-20261110): documents are made only from a complete form.
OPEN_REASONS={'unanswered':'Not answered yet','unknown':UNKNOWN,'deferred':'Leave for later','conflict':'Conflicting answers'}

def open_reason(a):
    """Why an answer is still open, or None. Prefer not to answer is an answer: the owner may say no."""
    a=a if isinstance(a,dict) else {}
    state=a.get('state','unanswered');value=a.get('value')
    if state=='declined': return None
    if state in ('unknown','deferred','conflict'): return OPEN_REASONS[state]
    if value in (UNKNOWN,[UNKNOWN]): return OPEN_REASONS['unknown']
    return None if state=='answered' and meaningful(value) else OPEN_REASONS['unanswered']

def completeness(record,fields=None):
    """The one completeness rule for the form, Brad's screen and every document builder.
    Counts main questions only, and only while they show. fields limits it to an assigned view's questions.
    stage is owner (questions still open), review (waiting for Brad: the Summary questions and one workflow) or ready (documents may be made)."""
    allowed=set(fields) if fields is not None else None
    answers=record.get('answers') or {}
    lookup={**(record.get('context') or {}),**answers}
    owner,review=[],[]
    for d in FIELDS:
        if d.get('followup') or d['id'].startswith(('staff.','consent.')) or allowed is not None and d['id'] not in allowed or not shown(d,lookup): continue
        reason=open_reason(answers.get(d['id']))
        if reason and d.get('optional') and reason==OPEN_REASONS['unanswered']: reason=None
        if reason:(review if d['section']=='summary' else owner).append(dict(id=d['id'],label=d['label'],section=d['section'],reason=reason))
    if not any(meaningful(w.get('name')) and any(meaningful(t.get('name')) for t in w.get('tasks') or []) for w in record.get('workflows') or []):
        review.append(dict(id='workflow',label='Walk through at least one piece of work: a workflow with a name and at least one task',section='work',reason='Not done yet'))
    return dict(stage='owner' if owner else 'review' if review else 'ready',owner_open=owner,review_open=review)

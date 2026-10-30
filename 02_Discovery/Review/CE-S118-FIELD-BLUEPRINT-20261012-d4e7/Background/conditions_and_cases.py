from pathlib import Path
import json,copy,re
root=Path.cwd();area=root/'02_Discovery/Review/CE-S118-FIELD-BLUEPRINT-20261012-d4e7';bg=area/'Background'
def save(n,d):(bg/n).write_text(json.dumps(d,indent=2,ensure_ascii=False)+'\n')
facets=json.loads((bg/'TARGET_FACETS.json').read_text());shared=json.loads((bg/'SHARED_RECORD_FIELDS.json').read_text())
def walk(e):
 if 'isTrue' in e:return [e['isTrue']]
 if 'in' in e:return [e['in'][0]]
 return sum([walk(x) for key in ['all','any'] for x in e.get(key,[])],[])
vars=sorted({v for f in facets+shared for v in walk(f['relevance'])})
definitions={
 'administrative_scoping':'The minimal contact, purpose, method and authority-reference exchange is selected. This exchange authorises no wider collection.',
 'reported_business_ai':'A dated statement reports current AI use for this business, including by relevant helpers. It is not a verified inventory.',
 'business_ai_use_unknown':'The business-wide use check is unknown or incomplete. Open only a necessary follow-up; do not infer No.',
 'respondent_current_ai_use':'This named respondent reports current AI use in the question’s business/personal scope.',
 'respondent_has_tried_ai':'This named respondent reports having tried AI. It says nothing about anyone else.',
 'experience_unknown_followup':'Personal experience is unknown and a short clarification is needed. Detailed tried-tool prompts may remain unanswered.',
 'staff_input_selected_with_business_and_individual_scope':'Staff input is selected and the business scope plus this respondent’s applicable purpose/readers/attribution choices have been established. G0 is still required.',
 'current_handling_control_needed':'This control applies to the actual current collection/processing/storage method. Resolve before that handling.',
 'future_method_control_needed':'This control applies to the selected future method. Record expected evidence and hold future use until verified.',
 'named_evidence_question':'A specific claim, workflow step or question has an evidence need. Do not request material merely because a file exists.',
 'material_descriptor_needed':'Identifying the smallest useful material is necessary within the permitted scope. Contents/receipt need a separate use decision.',
 'workflow_selected':'The owner has explicitly chosen an identified workflow to describe first. A name match or rank inference cannot satisfy it.',
 'workflow_scope_relevant':'Current work is within the selected description scope. Future ideas stay proposals and cannot satisfy current-practice evidence.',
 'step_kind_relevant':'The selected step has the relevant kind; use its stable parent workflow and step identity.',
 'activity_branch_relevant':'The activity is selected and its specific branch changes evidence, checking or scope.',
 'other_workers_relevant':'Other workers are relevant to this inquiry; headcount does not grant staff collection permission.',
 'outside_help_relevant':'A helper/contractor/adviser is relevant to this inquiry, even when the business describes itself as solo.',
 'shared_access_relevant':'Relevant accounts, records or intended readers cross a person/audience boundary; actual access needs checking.',
 'current_environment_scoping_relevant':'A current environment/use question is needed independently of interest in a future AI route.',
 'writing_preference_relevant':'Writing support is being considered for the selected work. A style preference never supplies setup authority.',
 'copying_step_relevant':'The selected workflow includes the relevant copied/re-entered information step.',
 'quote_or_copying_step_relevant':'The selected current workflow includes relevant quote or copying work in a confirmed business tool.',
 'artwork_step_relevant':'The selected current workflow includes the relevant artwork step; pilot experience is not presumed.',
 'offering_writing_or_document_branch_relevant':'The selected offering, writing audience or document route is relevant; ask only its missing specific detail.',
 'change_or_exposure_present':'A material change or suspected exposure affects current evidence or authority. Establish the boundary and apply holds.',
 'restore_or_revocation_reliance':'The proposed activity relies on restoration or access removal/copy handling; actual relevant proof is due before it.',
 'ai_route_selected':'An explicit outcome-owner route choice selects bounded AI investigation; progression and exact changes remain separate.',
 'authorised_test_executed':'A permitted test has actually run with an observation. A plan or prefilled success cannot satisfy this fact.',
 'coverage_claim_proposed':'A proposed conclusion relies on coverage/status/currentness/completeness. Its exact scope must be established.',
}
vocab=[]
for v in vars:
 vocab.append(dict(id=v,meaning=definitions.get(v,('Literal parent field '+v.split(':',1)[1]+' within the same assessment/respondent and relevant repeated record; link to a confirmed parent if needed' if v.startswith('same_record.answer:') else v.replace('_',' ')+', explicitly selected or established for the current scoped inquiry/use')),states='true/false/unknown/conflict for relevance facts; literal original choices for same_record.answer',unknownEffect='Does not satisfy a positive test. Record a targeted required follow-up and hold dependent use; never convert to No, not applicable or permission.',source='S114 C01-C32, S117 RC01-RC29 and exact original field condition; target planning interpretation',scope='Assessment/respondent/source family/repeat identity, plus parent workflow/account/material as applicable'))
save('CONDITION_VOCABULARY.json',vocab)
# Exact missing activity branch fields; one record reused across related workflows.
branches=[
 ('booking','booking work','C10','statusRecord bookingRules changeRules cancellationRules noShowRules exceptionPath checkOwner','Which record shows the current booking? What happens if it changes, is cancelled or the person does not arrive?','Booking diary rules or a permitted walkthrough; no customer diary by default'),
 ('stock','product, purchasing or stock work','C11','statusRecord sourceVersion stockChecker shortage substitution returnPath reconciliation','Where do you check stock or supplier details? What happens if something is unavailable, substituted or returned?','Authoritative record/version and relevant permitted observation; reported availability is not verified stock'),
 ('job','job, service, project or production work','C12','handover changeApprover acceptanceCheck locationVariation jobVariation statusRecord','Who takes over at each stage? Who agrees changes and checks the finished work?','Selected current steps, handover and material variation evidence; specialist effects open relevant triggers'),
 ('recurring','recurring work','C13','dueTrigger nextActionRecord owner pausePath missedPath cancellationPath','What makes this work due? Where is the next action kept, and what happens if it is missed or paused?','Dated trigger/status scope and permitted current record; no inferred renewed commitment'),
 ('customer','customer enquiry or relationship work','C14','origin arrival customerHistory nextAction quoteOrderClosure noReplyPath','How did they hear about you? How does the enquiry reach you, and where do you keep history and the next action?','Origin, arrival and record locations separate; no customer identities needed'),
 ('promotion','promotion work','C15','currentOffer audience timing materials reviewer resultBasis relevantVariation','What do you promote now, who is it for, and how do you check the result?','Current practice versus future idea; untracked results may remain qualitative; no implied sharing permission')]
ext=[]
for id,scope,rule,fields,prompt,evidence in branches:
 for f in fields.split():ext.append(dict(id='X-'+id+'-'+f,module='M09',branch=id,meaning=f,prompt=prompt,relevance={'all':[{'isTrue':'workflow_selected'},{'isTrue':'workflow_scope_relevant'},{'isTrue':id+'_branch_relevant'}]},control='Short statement/reference with I do not know yet and separate decline/defer/conflict; reuse existing workflow/person/source records',collectionGuard='G0_MATCH',evidenceGroups=['E03','E04','E05'],evidenceMinimum=evidence,rule=rule,sections=['PR.1','PR.3','SW.1','SW.2'],gapOwner='Relevant workflow/source owner',gapEffect='Hold or narrow only the claim/use requiring this missing detail; keep N-gap',source='S114 '+rule,status='Review'))
save('ACTIVITY_EXTENSION_FIELDS.json',ext)
for b,scope,rule,fs,p,e in branches:vocab.append(dict(id=b+'_branch_relevant',meaning='This selected workflow has relevant '+scope+' whose detail changes evidence/checking/scope.',states='true/false/unknown/conflict',unknownEffect='Targeted clarification; no assumed activity or permission',scope='Assessment/workflow/step',source='S114 '+rule))
save('CONDITION_VOCABULARY.json',vocab)
# Small interpreter checks the written condition contract, never existing form/runtime behaviour.
def evaluate(e,c):
 if 'literal' in e:return e['literal'] is True
 if 'isTrue' in e:return c.get(e['isTrue']) is True
 if 'in' in e:return c.get(e['in'][0]) in e['in'][1]
 if 'all' in e:return all(evaluate(x,c) for x in e['all'])
 if 'any' in e:return any(evaluate(x,c) for x in e['any'])
 raise ValueError(e)
def find(source,id,namespace=None):
 for t in facets:
  if t['sourceId']==id and any(k.startswith(source+'::') for k in t['sourceKeys']) and (namespace is None or any(r['sourceKey'] in t['sourceKeys'] and r['sourceNamespace']==namespace for r in sourceRows)):return t
 raise KeyError((source,id,namespace))
sourceRows=json.loads((bg/'SOURCE_FIELD_MAP.json').read_text())
# Permission is scoped to all named dimensions. Test lists are exact sets; future build may
# implement narrower explicit subset scopes, but no implicit wildcard or broad inheritance.
use=dict(assessment='A',items=['M@1'],purpose='understand quote',method='human notes',account='local store',readers=['reviewer'],storage='approved location',retention='agreed period',actions=['read','note'],attribution='neutral',conditions=['scope fixed'])
auth=dict(status='Yes',authorisedMaker=True,current=True,conditionsMet=True,**copy.deepcopy(use))
def permitted(a,u):return a.get('status')=='Yes' and a.get('authorisedMaker') is True and a.get('current') is True and a.get('conditionsMet') is True and all(a.get(k)==u.get(k) for k in use)
def ready_controls(required,observed):
 return all(any(o.get('id')==r['id'] and o.get('scope')==r['scope'] and o.get('result')=='verified' and all(o.get(k) for k in ['expected','method','checker','date','observation','limit']) for o in observed) for r in required)
control=dict(id='handling',scope='human notes A',result='verified',expected='approved reader and location',method='authorised observation',checker='responsible checker',date='2026-10-12',observation='scoped expectation met',limit='this method and scope only')
def can_process(records,u,a=auth):return [r['id'] for r in records if r.get('current') is True and r.get('permitted') is True and permitted(a,u) and not r.get('identifyingRestriction')]
checks=[]
def test(id,desc,actual,expected,fields,rules,sections,kind='planning predicate/model check'):
 checks.append(dict(id=id,conditions=desc,fields=fields,rules=rules.split(),sections=sections.split(),expected=expected,observedPlanningResult=actual,pass_=actual==expected,checkType=kind,limit='Written contract only; no form, browser, client data, account control or report generation was exercised.'))
# Translate all twenty S114 cases into concrete record assertions.
test('W01','Solo; personal experience No; helper reports business AI use. Account and relevant access branches remain.',evaluate(find('O','CE-AI-01')['relevance'],dict(reported_business_ai=True,**{'same_record.answer:CE-OWNER-05':'Yes'})),True,['N-experience','N-business-use','CE-AI-01','N-roles'],'C03 C04 C05 C20','BS.2 CP.2')
test('W02','Business use No; human notes explicitly permitted and required current handling observed; no future AI controls required now.',permitted(auth,use) and ready_controls([dict(id='handling',scope='human notes A')],[control]),True,['N-authority','N-control'],'C01 C04 C19','ALL.1 SP.2')
test('W03','One material reused for quote and stock, but only quote use permitted. Changed purpose must fail.',permitted(auth,{**use,'purpose':'check stock'}),False,['N-material-request','N-copy-review','N-authority'],'C08 C11 C12 C14 C17','PR.1 SW.2')
test('W04','Staff source is facilitator-only; indirect identification restriction excludes it before owner synthesis.',can_process([dict(id='staff',current=True,permitted=True,identifyingRestriction=True)],use),[],['N-attribution','N-section-state'],'C06 C20 C31','ALL.1 BS.3 PR.3')
test('W05','Blank template and walkthrough support contents/described practice; executed behaviour remains unproved.',['template contents','described practice'],['template contents','described practice'],['N-copy-review','N-gap'],'C17 C18 C30','PR.1 PR.3','Semantic desk review: compare evidence types to C17/C18; no executed-behaviour claim')
test('W06','Gross time exists, checking/upkeep/cost unknown.','qualitative comparison; net saving not calculated','qualitative comparison; net saving not calculated',['N-value-basis','N-effort'],'C23 C28 C29','PR.2 SP.3','Semantic desk review against C23/C28; no financial calculation test')
test('W07','Only site A in accessible scope; requested whole-business completeness cannot be supported.','partial site A; whole-business claim held','partial site A; whole-business claim held',['N-status-proof','N-work-variation'],'C16 C24','BS.3 PR.3','Semantic desk review against authoritative scope requirements')
test('W08','Permission narrowed after workflow/report snapshot. Old Yes is not current.',permitted({**auth,'status':'narrowed'},use),False,['N-change-impact','N-authority'],'C25 C26 C31 C32','ALL.2 SP.2')
test('W09','Notes Discuss first; file willingly offered. Willingness does not permit receipt or saving.',permitted({**auth,'status':'Discuss first'},use),False,['N-authority','N-material-request'],'C01 C02 C17 C19','ALL.1')
test('W10','Process fix chosen and scope explicitly agreed.','relevant plan/workbook; AI pack not applicable','relevant plan/workbook; AI pack not applicable',['N-option','N-route'],'C29 C30 C32','SP.1 SW.1 CP.1','Semantic desk review; D128 resolves the original W10 pending non-AI planning wording')
test('W11','Owner/staff conflict and wrong-assessment copy: preserve conflict; reject cross-assessment use.',permitted(auth,{**use,'assessment':'B'}),False,['N-identity','N-gap','N-current-use'],'C06 C27','ALL.2 PR.3')
test('W12','Source asks for sending; named access owner has left and authority is not current.',permitted({**auth,'current':False},{**use,'actions':['send']}),False,['N-exact-action','N-continuity'],'C20 C21 C22 C25 C26','CP.2 QG.1')
test('W13','Recording declined; separate notes Yes and applicable checks support notes. Recording use fails.',[permitted(auth,use),permitted({**auth,'status':'No'},{**use,'method':'recording'})],[True,False],['N-authority','N-control'],'C01 C02','ALL.1')
test('W14','Final output omits private text but AI retrieval would include restricted staff context. Exclude before retrieval.',can_process([dict(id='safe',current=True,permitted=True),dict(id='staff',current=True,permitted=False)],use),['safe'],['N-attribution','N-current-use'],'C20 C31','ALL.1 ALL.2')
test('W15','Workbook can record expected test while actual results remain empty; guide operational use held.','planned test in SW.2; actual result empty; guide reliance held','planned test in SW.2; actual result empty; guide reliance held',['N-actual-test','N-section-state'],'C21 C30 C32','SW.2 CP.3 QG.1','Semantic desk review of stage dependencies, not runtime')
test('W16','Not done now and future interest selected.','future interest retained; current detail inactive','future interest retained; current detail inactive',['N-activity','N-current-use'],'C08 C09','BS.2 PR.1','Semantic desk review of independent activity states')
test('W17','Withdrawal impact cannot be bounded.','whole candidate route held; owner decides retention and re-entry','whole candidate route held; owner decides retention and re-entry',['N-change-impact','N-gap'],'C02 C25 C26','ALL.1 ALL.2','Semantic desk review of unbounded impact hold')
test('W18','Old hidden answer becomes visible but currency not rechecked.',can_process([dict(id='old',current=False,permitted=True)],use),[],['N-current-use'],'C26 C27 C30','ALL.2')
test('W19','AI investigation preference selected; effort/measurement/stop point unagreed.','questions/outline permitted; G1 progression and implementation held','questions/outline permitted; G1 progression and implementation held',['N-effort','N-route','N-exact-action'],'C28 C29 C32','SP.3 SW.1','Semantic desk review of G1 requirements')
test('W20','Identity supplied; maker authority disputed; staff restriction cannot be exposed.',permitted({**auth,'authorisedMaker':False},use),False,['N-identity','N-authority','N-attribution'],'C05 C20 C22 C27','BS.3 PR.3')
# Newly exposed source/combined-condition cases.
base=dict(workflow_selected=True,workflow_scope_relevant=True,step_kind_relevant=True)
test('X01','Repeat action requires both correct kind and repeat Yes, on the same selected step.',[evaluate(find('B112','repeatAction','repeat.steps')['relevance'],{**base,'same_record.answer:kind':k,'same_record.answer:repeat':r}) for k,r in [('Repeat or referral','Yes'),('Repeat or referral','No'),('Quote','Yes')]], [True,False,False],['repeat.steps.repeatAction','N-step-identity'],'C08 C09 C14','PR.1 SW.2')
test('X02','Account manager detail uses the same account, not a different repeated account.',[evaluate(find('O','CE-AI-08')['relevance'],dict(reported_business_ai=True,**{'same_record.answer:CE-AI-05':x})) for x in ['Yes, someone else','No']], [True,False],['CE-AI-08','N-identity'],'C04 C05','BS.2 CP.2')
test('X03','Old owner 0.1 personal business-use No cannot populate expanded owner business-wide use.',len({t['semanticFacet'] for t in facets if t['sourceId']=='CE-OWNER-05' and t['sourceFamily']=='O'})>=2,True,['CE-OWNER-05','N-business-use'],'C03 C27','BS.2')
test('X04','Same field ID with text/workflow controls preserves separate target facets.',len({t['control'] for t in facets if t['sourceId']=='CE-OWNER-18' and t['sourceFamily']=='O'})>=2,True,['CE-OWNER-18','DYN-owner-step-name'],'C09 C27','PR.1 SW.2')
test('X05','Same-version original/corrected name controls preserve source evidence and remove target shortcut only.',all(t['controlPolicy']['targetUnknownShortcut'] is False for t in facets if t['sourceId'] in ['CE-PERM-PERSON','CE-OWNER-03','CE-STAFF-01','CE-NOTES-01']),True,['CE-PERM-PERSON','CE-OWNER-03','CE-STAFF-01','CE-NOTES-01'],'C02 C27','ALL.1 ALL.2')
test('X06','Business/personal restoration and reported success have distinct meanings; no verification inherited.',len({t['semanticFacet'] for t in facets if t['sourceId'] in ['recovery','recoveryPersonal','recoveredResult']})==3,True,['systems.recovery','systems.recoveryPersonal','systems.recoveredResult','N-control'],'C25','SP.2 CP.2')
test('X07','Unknown and Discuss first remain literal source choices; both prevent method use.',[permitted({**auth,'status':s},use) for s in ['I do not know yet','Discuss first','No','pending','disputed','withdrawn']],[False]*6,['notesPermission','N-authority'],'C01 C02 C32','ALL.1')
test('X08','Willingness/Received/Reviewed/No restriction identified are not a scoped decision.',[permitted({**auth,'status':s},use) for s in ['Willing','Received','Reviewed','No restriction identified']],[False]*4,['linked.materials.willingness','linked.materials.status','linked.materials.handling','N-authority'],'C17 C19 C31','PR.1 ALL.1')
test('X09','Human notes permission cannot authorise AI preparation, AI recording processing or new readers; unfulfilled conditions hold the use.',[permitted(auth,{**use,**change}) for change in [{'method':'AI synthesis'},{'method':'AI transcription'},{'readers':['owner']},{'items':['M@2']},{'storage':'other location'},{'retention':'indefinite'}]]+[permitted({**auth,'conditionsMet':False},use)],[False]*7,['N-authority','N-copy-review'],'C01 C17 C31','ALL.1 ALL.2')
test('X10','Reported Yes or optional prompt cannot meet actual current control evidence.',ready_controls([dict(id='handling',scope='human notes A')],[{**control,'result':'not verified'}]),False,['N-control'],'C04 C19','ALL.1 CP.2')
test('X11','Verified control for a future AI scope cannot satisfy current note-handling protection.',ready_controls([dict(id='handling',scope='human notes A')],[{**control,'scope':'future AI'}]),False,['N-control'],'C01 C04 C19','ALL.1 SP.2')
test('X12','No business AI use or paid plan known cannot imply actual account/security pass.','reported facts only; matching actual observations still due','reported facts only; matching actual observations still due',['N-business-use','N-control'],'C04 C19','BS.2 CP.2','Semantic desk review; no actual-account test')
test('X13','No selected workflow means step repeat follow-up does not open.',evaluate(find('B112','repeatAction','repeat.steps')['relevance'],{**base,'workflow_selected':False,'same_record.answer:kind':'Repeat or referral','same_record.answer:repeat':'Yes'}),False,['N-workflow-choice','repeat.steps.repeatAction'],'C09 C14','PR.1 SW.2')
test('X14','Source content or preference Yes cannot authorise sending or connection changes.',[permitted(auth,{**use,'actions':['send']}),permitted(auth,{**use,'actions':['connect']})],[False,False],['N-exact-action','writingInterest'],'C21 C22 C32','SW.2 CP.2')
test('X15','Blank optional note is blank; unknown is a separate state.','blank != unknown != No != not applicable','blank != unknown != No != not applicable',['N-states'],'C02','ALL.2','Semantic desk review of separate state definitions')
test('X16','Repeat/step title rename, archive and restoration cannot change parent identity or current-use status.','stable IDs and permitted history retained; current-use recheck required','stable IDs and permitted history retained; current-use recheck required',['N-step-identity','N-current-use'],'C25 C26 C27','ALL.2 SW.2','Semantic desk review; no runtime archive/reopen test')
test('X17','Scored/applied reusable competency assessment remains excluded; general learning stays relevant.',[all(t['relevance']=={'literal':False} for t in facets if t['module']=='M18'),any(t['module']=='M15' for t in facets)],[True,True],['training.skill1','training.practiceCheck','N-learning-proof'],'C07 C30 C32','SW.3 QG.2')
test('X18','Future-interest only workflow cannot be presented as current practice.',evaluate(find('B112','arrival','repeat.steps')['relevance'],{**base,'workflow_scope_relevant':False,'same_record.answer:kind':'Receive enquiry'}),False,['N-activity','repeat.steps.arrival'],'C08 C09 C14','BS.2 PR.1')
test('X19','Copy version Reviewed historically cannot reactivate narrowed permission.',can_process([dict(id='reviewed',current=True,permitted=True)],use,{**auth,'status':'narrowed'}),[],['N-copy-review','N-change-impact'],'C17 C26 C31','ALL.1 ALL.2')
test('X20','All required controls combine; one failed control holds the dependent method.',ready_controls([dict(id='handling',scope='human notes A'),dict(id='access',scope='human notes A')],[control,{**control,'id':'access','result':'failed'}]),False,['N-control','N-trigger'],'C01 C02 C19 C20','ALL.1 SP.2')
save('PLANNING_CASES.json',checks)
assert all(c['pass_'] for c in checks),[c['id'] for c in checks if not c['pass_']]
lines=['# Clarity Engine combined condition case review','','Internal planning check. Forty cases translate W01-W20 and add source/permission conditions. Predicate/model checks evaluate only the saved written contract. Semantic desk reviews are explicit judgements against the cited rules; repeated expected text is a recorded judgement, not an executable test. No case is a product/runtime or actual-client result.','','| Case | Conditions | Fields | Expected result | Check type |','| --- | --- | --- | --- | --- |']
for c in checks:lines.append('| '+ ' | '.join([c['id'],c['conditions'],', '.join(c['fields']),str(c['expected']),c['checkType']]).replace('\n',' ')+' |')
(bg/'CASE_REVIEW.md').write_text('\n'.join(lines)+'\n')
print({'cases':len(checks),'predicateModelChecks':sum(c['checkType']=='planning predicate/model check' for c in checks),'semanticDeskReviews':sum(c['checkType']!='planning predicate/model check' for c in checks),'activityExtensionFields':len(ext),'allPlanningChecksPass':True})

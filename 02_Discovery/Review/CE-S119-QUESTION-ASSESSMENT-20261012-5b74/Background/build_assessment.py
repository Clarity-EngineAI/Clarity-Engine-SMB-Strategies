"""Build an isolated editorial assessment, with exhaustive unmatched-record checks."""
from pathlib import Path
import hashlib, json, re
import editorial_content as content

ROOT = Path(__file__).resolve().parents[4]
AREA = Path(__file__).resolve().parents[1]
SOURCE = ROOT / '02_Discovery/Review/CE-S118-FIELD-BLUEPRINT-20261012-d4e7/Background'

def read(name): return json.loads((SOURCE/name).read_text())
def save(name, value):
    (AREA/'Background'/name).write_text(json.dumps(value, ensure_ascii=False, indent=2)+'\n')
def parse(block):
    result={}
    for row in block.strip().splitlines():
        parts=row.split('|')
        assert len(parts) in (4,5), row
        key,question,purpose,example,*notes=parts
        assert key not in result,key
        result[key]=dict(question=question,purpose=purpose,example=None if example=='NONE' else example,
                        note=notes[0] if notes else '')
    return result

full=parse(content.FULL)
common={**parse(content.COMMON),**parse(content.EXTRA)}
basic={**parse(content.BASIC),**parse(content.TRAINING)}
basic['backupManage']=basic['backup']
repeat=parse(content.REPEATS)
sources=read('SOURCE_FIELD_MAP.json')
source_index={x['sourceKey']:x for x in sources}
facets=read('TARGET_FACETS.json')

def treatment(x):
    family=x['sourceFamily']; key=x['sourceId']
    ns=source_index[x['sourceKeys'][0]]['sourceNamespace']
    norm=ns.removeprefix('retired.')
    if family=='F': return 'F/'+key,dict(full[key])
    if family in ('O','T'):
        links=content.OWNER_LINKS if family=='O' else content.STAFF_LINKS
        k=content.NOTES_FIELDS.get(key,links.get(key))
        if key.startswith('CE-MAT-'): k='MAT-'+key.split('-')[-1]
        if key.startswith('CE-TOOLS-'):
            categories={1:('accounting and finance','Our accounting software.'),2:('invoicing','Our accounting software also creates invoices.'),3:('paying staff','Payroll software.'),4:('customer and sales records','Our job system.'),5:('marketing','An email newsletter tool.'),6:('staff records','Restricted staff folders.'),7:('jobs or projects','Our job system.'),8:('documents or file storage','A shared drive and paper files.'),9:('communication','Business email and phone.'),10:('other work','A paper booking diary.')}
            label,ex=categories[int(key.split('-')[-1])]
            return family+'/'+key,dict(question='Which tools do you use for '+label+'?',purpose='Identify relevant tools for '+label+'.',example=ex,note='Reuse a tool already listed. No new tool recommendation or account access; I do not know yet is valid.')
        row=dict(full[k] if k in full else common[k])
        # Preserve different source meanings even when editorial guidance is shared.
        if family=='O' and key=='CE-OWNER-05' and x['sourceQuestion']=='Do you use AI for business work?':
            row.update(question='Do you personally use AI for business work?',purpose='Record respondent-only business use.',note='Keep this original scope separate. Ask whether anyone else or a helper uses AI for the business as a separate question; no copied No or permission.')
        if family=='O' and key=='CE-OWNER-14':
            row.update(question='Who helps with AI account problems? Who helps with computer problems?',note='Two separate answers. The same person may help with both, but confirm rather than copy. Reuse relevant contacts.')
        if family=='T':
            row['note']+=' Ask only about this staff member\'s knowledge and work. Business scope and the individual\'s collection/readers/attribution choices apply before answers or synthesis.'
        return family+'/'+key+'/'+str(k),row
    lookup=norm+'/'+key
    if lookup in repeat: return 'B/'+lookup,dict(repeat[lookup])
    return 'B/'+key,dict(basic[key])

reviews=[]
for i,x in enumerate(facets):
    key,row=treatment(x)
    original=x['sourceDefinition']
    flags=[]
    q=x['sourceQuestion']; hint=original.get('hint',original.get('help',''))
    if q=='Where do you work?': flags+=['Ambiguous location versus employer meaning; acceptance needed before changing scope.']
    if x['sourceFamily']=='B' and any(a in q+' '+hint for a in ('Kyle','CSM','Upwork','Xebra')):
        flags+=['Pilot name, tool or reported fact needs neutralisation and discovery; a placeholder alone is insufficient.']
    if x['sourceId'] in ('aiMcp','aiHooks','aiApi'):
        flags+=['Technical identification belongs in optional support follow-up, after a plain current-behaviour question.']
    if len(re.findall(r'\?',q))>1 or any(s in q for s in ('where, and how often','who can access','Version, plan, support','what worked or','and why','and how often','and who checks')):
        flags+=['Several answers are bundled; present the proposed topics as separate short prompts.']
    if x['sourceId'] in ('practicePrompt','practiceCheck','practicePrivacy'):
        flags+=['Keep practice answer empty before observation; teach afterwards.']
    if x['sourceId']=='requestedForm': flags+=['Source hint incorrectly implies blank means no customer details; check actual contents and other business sensitivity.']
    if x['sourceId'] in ('coverage','permission','status','approval','actions','notesPermission','recordPermission','writingInterest'):
        flags+=['Preserve separate progress, actual observation, preference and scoped permission; no default or inherited authority.']
    contexts=[source_index[k] for k in x['sourceKeys']]
    assert all(c['originalDefinition']==original for c in contexts),x['id']
    excluded=x['part']=='Internal background only'
    if excluded:
        row['note']+=' D52/RC24: preservation-only editorial assessment. Excluded from the reusable scored/applied questionnaire; this review does not restart competency work.'
    reviews.append(dict(id=x['id'],ordinal=i+1,sourceFamily=x['sourceFamily'],sourceId=x['sourceId'],module=x['module'],part=x['part'],audience=x['audience'],
        originalQuestion=q,blueprintQuestion=x['neutralQuestion'],originalDefinition=original,
        originalContexts=[dict(sourceKey=c['sourceKey'],sourcePath=c['sourcePath'],sourceLocator=c['sourceLocator'],namespace=c['sourceNamespace'],context=c['sourceContext'],archivedSource=c['archivedSource']) for c in contexts],
        treatmentId=key,**row,
        exampleDecision='Show one separate, non-saving example beside the answer area.' if row['example'] else 'No model answer. Explain the decision, activity or familiar field; keep the actual response empty.',
        findings=flags,existingRelevance=x['relevance'],collectionGuard=x['collectionGuard'],currentEvidenceGuard=x['currentEvidenceGuard'],originalControlPolicy=x['controlPolicy'],
        sourceKeys=x['sourceKeys'],sourceDisposition=x['disposition'],meaningLimits=x['meaningLimits'],eligibleForQuestionCopy=not excluded,authority='Editorial proposal for Review only. No source equivalence, answer conversion, permission, verification or build approval.',
        state='Review'))

shared=[]
shared_text=parse(content.SHARED)
for x in read('SHARED_RECORD_FIELDS.json'):
    shared.append(dict(id=x['id'],sourceContract=x,**shared_text[x['id']],
        presentation='Use staged client questions for the stated facts or decisions; Clarity Engine/checker maintains IDs, links, scope/evidence and event records in background. Do not turn every contract component into a client question.',state='Review'))
extensions=[]
extension_text=parse(content.EXTENSIONS)
for x in read('ACTIVITY_EXTENSION_FIELDS.json'):
    k=x['branch']+'/'+x['meaning'];extensions.append(dict(id=x['id'],sourceContract=x,**extension_text[k],
        presentation='Ask only the missing detail for the relevant selected task/step. Replace the repeated umbrella prompt with this specific question; reuse a matching existing answer only after scope/meaning/authority checks.',state='Review'))

dynamic=[]
dyn_question_map={'name':'repeat.steps/name','owner':'repeat.steps/person','starts':'repeat.workflows/trigger','complete':'repeat.workflows/finished','tools':'repeat.steps/tool','saved':'CE-Q10-11','output':'repeat.steps/output','requirements':'REQUIREMENTS','confirm':'CONFIRM'}
for x in read('DYNAMIC_FIELD_MAP.json'):
    d=dict(id=x['id'],sourceContract=x,clientQuestion=False,example=None,decision='Internal metadata or preserved state, not an extra client question.',note=x['meaning']+' remains scoped and historical; no permission, verification, successful return or current-evidence activation is inferred.',state='Review')
    if x['id'].startswith('DYN-owner-step-'):
        suffix=x['id'].removeprefix('DYN-owner-step-');k=dyn_question_map[suffix]
        if k=='REQUIREMENTS': row=dict(question='What requirements, dates or checks apply at this step?',purpose='Record reported obligations.',example='The customer must confirm the quantity before we finish the quote.',note='Separate current requirements, proposed dates, checks and authority. No obligation is invented or agreed by example.')
        elif k=='CONFIRM':row=dict(question='Who can help confirm what is missing?',purpose='Find a relevant fact source.',example='The administrator or the software provider.',note='Reuse contacts; no commitment or new access.')
        else:row=dict(full[k] if k in full else repeat[k])
        d.update(row,clientQuestion=True,decision='Use the linked step question only if this detail is still missing. No duplicate question.')
    elif 'reviewer' in x['id'].lower():
        d.update(clientQuestion=True,question='Who is reviewing these answers?',purpose='Identify the actual reviewer.',decision='A familiar own-identity field needs no example answer.',note='Keep empty until the actual reviewer supplies identity. No unknown shortcut, sample name or implied acknowledgement.')
    elif 'notes' in x['id'].lower() and ('review' in x['id'].lower()):
        d.update(clientQuestion=True,question='What needs correcting in these answers?',purpose='Record a correction for the exact version.',example='The booking steps are right, but the support contact needs changing.',decision='Use one separate correction example; never create a correction automatically.',note='Link the correction to the exact question/answer snapshot. A correction or acknowledgement does not authorise actions.')
    elif x['id']=='DYN-linked-linked.history[*].note':
        d.update(clientQuestion=True,question='Why was this answer or status changed?',purpose='Record the actual reason for a change.',example='The old template is no longer used.',decision='A short separate example helps explain the change note.',note='Record an actual reason only; current-use and retention decisions remain separate.')
    dynamic.append(d)

assert len(reviews)==722 and len({r['id'] for r in reviews})==722
assert len(shared)==32 and len(extensions)==39 and len(dynamic)==64
assert {k for r in reviews for k in r['sourceKeys']}==set(source_index)
for r in [*reviews,*shared,*extensions]:
    assert r['question'] and r['purpose']
    assert '\u2014' not in r['question']+r['purpose']+(r['example'] or '')
save('QUESTION_ASSESSMENT.json',reviews)
save('SHARED_RECORD_ASSESSMENT.json',shared)
save('ACTIVITY_EXTENSION_ASSESSMENT.json',extensions)
save('DYNAMIC_RECORD_ASSESSMENT.json',dynamic)

def esc(s): return str(s or '').replace('|','\\|').replace('\n',' ')
family_names={'F':'Full discovery','O':'Owner discovery','T':'Staff discovery','B':'Pilot-derived questions and linked records'}
for fam,label in family_names.items():
    lines=['# Clarity Engine '+label.lower()+' question assessment','',
      'Internal Review record. Each row covers one preserved definition/control variant. It is not a live questionnaire. Examples are proposals beside empty answers, never client facts or default responses. See [review](../REVIEW.md) and [example rules](../EXAMPLE_RULES.md).','',
      '| Source and target | Existing question | Proposed question and purpose | Example decision | Checks and presentation |',
      '| --- | --- | --- | --- | --- |']
    for r in reviews:
        if r['sourceFamily']!=fam:continue
        ex='Example: '+r['example'] if r['example'] else r['exampleDecision']
        note=' '.join([r['note'],*r['findings']]).strip() or 'Ask only if relevant. Preserve original scope and current handling/authority guards; reuse a matching answer rather than repeat it.'
        cells=[r['sourceId']+' / '+r['id'],r['originalQuestion'],r['question']+' Purpose: '+r['purpose'],ex,note]
        lines.append('| '+' | '.join(esc(c) for c in cells)+' |')
    (AREA/'Background'/('QUESTION_REVIEW_'+fam+'.md')).write_text('\n'.join(lines)+'\n')

lines=['# Clarity Engine additional question assessment','',
       'Internal Review. Shared record contracts include internal evidence and decision metadata, so each component is not automatically a client question. These treatments cover every contract and all 39 activity extensions. Original full contracts remain in the paired JSON records.','',]
for label,records in [('Shared records',shared),('Relevant activity details',extensions)]:
    lines+=['## '+label,'','| Record | Question and purpose | Example or decision help | Presentation and limits |','| --- | --- | --- | --- |']
    for r in records:
        lines.append('| '+' | '.join(esc(c) for c in [r['id'],r['question']+' Purpose: '+r['purpose'],'Example: '+r['example'] if r['example'] else 'No model answer. Leave the actual choice or observation empty.',r['note']+' '+r['presentation']])+' |')
    lines+=['']
(AREA/'Background/ADDITIONAL_QUESTION_REVIEW.md').write_text('\n'.join(lines)+'\n')

# Copy catalogue groups editorial wording only. Source and control variants remain separate above.
seen={};groups={}
for r in reviews:
    signature=tuple(r[k] for k in ['question','purpose','example','note'])
    if signature not in seen:
        cid='COPY-'+str(len(seen)+1).zfill(3);seen[signature]=cid
        groups[cid]=dict(id=cid,question=r['question'],purpose=r['purpose'],example=r['example'],note=r['note'],facetIds=[])
    groups[seen[signature]]['facetIds'].append(r['id'])
save('COPY_CATALOGUE_INDEX.json',list(groups.values()))
lines=['# Clarity Engine discovery question wording','',
       'Use the relevant questions for the agreed work, one topic at a time. This is a wording library, not a list for one person to complete. Short examples show the kind of answer that would help. Give your own answer; you can say I don\'t know yet, leave something for later or decline. Questions about permissions need a separate clear agreement.','',
       'Choose a topic: [business and full discovery](#business-and-full-discovery), [owner questions](#owner-questions), [staff questions](#staff-questions), [tools-tasks-and-support](#tools-tasks-and-support).','']
labels={'F':'Business and full discovery','O':'Owner questions','T':'Staff questions','B':'Tools tasks and support'}
emitted=set()
for fam,title in labels.items():
    lines+=['## '+title,'']
    for r in reviews:
        if r['sourceFamily']!=fam or not r['eligibleForQuestionCopy']:continue
        cid=seen[tuple(r[k] for k in ['question','purpose','example','note'])]
        if cid in emitted:continue
        emitted.add(cid)
        lines+=['### '+r['question'],'']
        if r['sourceId']=='CE-Q01-03':
            lines+=['This helps us understand your location and service area. A town or region is enough; no street address is needed.','']
        elif r['sourceId'] in ('emailHost','emailProvider'):
            lines+=['The app you open and the service that holds your email can be different. I don\'t know yet is fine.','']
        elif r['sourceId'] in ('aiMcp','aiApi','aiHooks'):
            lines+=['Describe only what you notice happening. Your support person can help with technical details.','']
        elif r['sourceId'] in ('notesPermission','recordPermission','CE-PERM-NOTES','CE-PERM-RECORD'):
            lines+=['Choose only after the purpose, method, readers, storage, keeping period and limits have been explained and agreed. You can decline.','']
        if 'repeat.' in r['treatmentId'] or 'linked.' in r['treatmentId']:
            lines+=['For the specific tool, task, step, person or item being discussed. Reuse an answer already given if it still applies.','']
        if r['example']:
            lines+=['Example: '+r['example'],'','Your answer: ____________________','']
        else:
            lines+=['Your answer or choice: ____________________','']
lines+=['## Relevant activity details','']
for r in extensions:
    lines+=['### '+r['question'],'','Why we ask: '+r['purpose'],'']
    if r['example']:lines+=['Example: '+r['example'],'']
    lines+=['Your answer: ____________________','']
(AREA/'QUESTION_WORDING.md').write_text('\n'.join(lines)+'\n')

fingerprints=[]
for filename in ['SOURCE_FINGERPRINTS.json','SUPPORTING_SOURCE_FINGERPRINTS.json']:
    for key,entry in read(filename).items():
        path=ROOT/entry['path']
        actual=hashlib.sha256(path.read_bytes()).hexdigest() if path.is_file() else None
        fingerprints.append(dict(key=key,path=entry['path'],expected=entry['sha256'],actual=actual,match=actual==entry['sha256']))
assert all(x['match'] for x in fingerprints), 'Registered source drift; review affected content before delivery.'
save('SOURCE_READBACK.json',fingerprints)
summary=dict(sourceOccurrences=len(sources),sourceFacets=len(reviews),sourceQuestionsWithExamplesOrSelectionHelp=sum(bool(r['example']) for r in reviews),sourceQuestionsWithoutModelAnswers=sum(not r['example'] for r in reviews),editorialCopyGroups=len(groups),excludedCompetencyVariants=sum(not r['eligibleForQuestionCopy'] for r in reviews),sharedRecords=len(shared),activityExtensions=len(extensions),dynamicPaths=len(dynamic),sourceFilesChecked=len(fingerprints),unmatchedRecords=0,
    limits='Structural coverage and editorial desk assessment. Not a participant, runtime, rendered-form, control-effectiveness, financial, import or migration test. Grouping copy does not merge meanings, controls or answers.')
save('COVERAGE.json',summary)
print(json.dumps(summary,indent=2))

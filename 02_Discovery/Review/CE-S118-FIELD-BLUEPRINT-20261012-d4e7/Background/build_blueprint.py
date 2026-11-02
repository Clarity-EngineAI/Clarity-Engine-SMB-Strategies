from pathlib import Path
import json,hashlib,re,collections
root=Path.cwd();area=root/'02_Discovery/Review/CE-S118-FIELD-BLUEPRINT-20261012-d4e7';bg=area/'Background'
src=root/'02_Discovery/Review/CE-S117-SOURCE-RECONCILE-20261012-f2a8/Background';D=json.loads((src/'SOURCE_DEFINITIONS.json').read_text())
trace=json.loads((root/'02_Discovery/Review/CE-S114-DISCOVERY-RESOLVE-20261012-72fa/Background/TRACEABILITY.json').read_text())
def save(n,v): (bg/n).write_text(json.dumps(v,indent=2,ensure_ascii=False)+'\n')
def atom(s):return {'isTrue':s}
def allof(*args):return {'all':[atom(x) if isinstance(x,str) else x for x in args]}
def anyof(*args):return {'any':[atom(x) if isinstance(x,str) else x for x in args]}
def eq(k,v):return {'in':[k,v if isinstance(v,list) else [v]]}
# A condition expression is a planning requirement, not form code.
modules={}
def mod(id,title,part,when,rules,evidence,sections,owner,record):
 modules[id]=dict(id=id,title=title,part=part,relevance=when,rules=rules.split(),evidence=evidence.split(),possibleSections=sections.split(),gapOwner=owner,record=record)
mod('M00','Agree the purpose and handling','Before Part 1',atom('administrative_scoping'),'C01 C02 C19 C32','E01 E03 E06 E10','ALL.1 BS.1','Information owner; system owner for handling','Minimal contact, authority reference, purpose and proposed method; separate per-use decisions before detail')
mod('M01','Describe the business','Part 1',atom('business_overview_selected'),'C01 C03 C08 C30','E02 E05','BS.1 BS.2','Business respondent','Business, offerings, customers, location, goals and dated statements')
mod('M02','Identify people and responsibilities','Part 1 and before each decision',anyof('people_overview_selected','handover_relevant','shared_access_relevant','staff_input_proposed','decision_owner_needed'),'C05 C06 C20 C22 C32','E03 E05 E09','BS.1 BS.2 BS.3 SP.3 SW.1','Relevant outcome, information, system or action owner','One person reference with separate responsibility assignments and evidence of authority/ability')
mod('M03','Understand personal AI experience','Part 1',atom('respondent_experience_selected'),'C03 C07','E02','BS.2 SP.3 SW.3','Respondent','Experience of the named person; tools tried, uses, successes, difficulties and questions')
mod('M04','Check business AI use','Part 1',atom('business_use_scoping_selected'),'C03 C04 C06 C20','E02 E03 E06','BS.2 CP.2','Business respondent; system owner confirms environment','Separate reported respondent use, other-person use, business-wide use and unknown follow-up')
mod('M05','Describe tools and accounts','Part 1 overview and Part 2 detail',anyof('relevant_existing_tool','reported_business_ai','proposed_ai_environment','shared_access_relevant'),'C04 C05 C20 C21','E02 E03 E04 E06 E11','BS.2 SP.2 CP.2','System owner','Software, device, account, owner, manager, users, sign-in method, plan, storage and capabilities, each separate')
mod('M06','Check information and handling','Before each applicable method',anyof('current_handling_control_needed','future_method_control_needed','restricted_information_proposed'),'C01 C02 C04 C19 C20 C21 C26','E01 E06 E09 E10 E11','ALL.1 SP.2 CP.2','Information/system owner; adviser for unclear restrictions','Data types, exclusions, readers, storage/retention and method-specific control observations')
mod('M07','Choose work to understand','Part 1',atom('work_overview_selected'),'C08 C09 C29','E02 E03 E08','BS.2 PR.1 SP.1','Outcome owner','Activity current state and future interest separately; chosen workflow reference and reason')
mod('M08','Describe current work','Part 2',allof('workflow_selected','workflow_scope_relevant'),'C09 C12 C16 C17 C22 C24','E03 E04 E05','PR.1 PR.3 SW.1 SW.2','Workflow/source owner','Trigger, finish, stable step references, sequence, roles, inputs, outputs, tools, checks and exceptions')
mod('M09','Add relevant work detail','Part 2',allof('workflow_selected','workflow_scope_relevant',anyof('step_kind_relevant','activity_branch_relevant')),'C10 C11 C12 C13 C14 C15 C16 C22','E03 E04 E05 E09','PR.1 PR.3 SW.1 SW.2','Workflow/source owner; capable reviewer','Booking, purchasing/stock, jobs/services, recurring work, customer journey, promotion, artwork or copying at relevant steps')
mod('M10','Link the smallest useful material','Part 2',allof('named_evidence_question','material_descriptor_needed'),'C17 C18 C19 C20 C25 C31','E01 E04 E05 E06 E10','PR.1 PR.3 SW.2 CP.1','Material/information owner; copy reviewer','Material, request, availability, willingness, versions, observations and per-use permission remain separate')
mod('M11','Check coverage and conflicts','Part 2 and before each claim',anyof('coverage_claim_proposed','variation_relevant','gap_or_conflict_present'),'C16 C18 C24 C27 C30','E04 E05 E10','BS.3 PR.1 PR.3 ALL.2','Source/outcome owner','Normal/exception/role/site/time scope, authoritative status, missing sources and conflicts')
mod('M12','Compare effort and options','Part 2 and Part 3',anyof('workflow_selected',allof('outcome_defined','options_comparison_selected')),'C23 C28 C29','E03 E07 E08','PR.2 SP.3','Outcome owner; financial reviewer when needed','Current method, process fix, existing tool, bounded AI, defer/no change; comparable effort/cost/benefit basis')
mod('M13','Choose the route and boundaries','Part 3',anyof('route_decision_proposed','scope_review_proposed','action_decision_needed'),'C21 C22 C28 C29 C32','E03 E08 E09','SP.1 SW.1 SW.2 CP.1','Outcome owner; separate system/action authority','Content review, route, progression, exact action and operational acceptance are distinct decisions')
mod('M14','Plan continuity and changed use','Before current handling and before dependent change or reliance',anyof('basic_continuity_needed','restore_or_revocation_reliance','change_or_exposure_present'),'C25 C26 C27','E03 E06 E10','SP.2 CP.2 QG.1 ALL.2','Information/system/incident owner','Originals, permitted history, fallback/help, recovery scope, affected copies and re-entry decisions')
mod('M15','Plan learning and support','Part 1 support and Part 3 plan',atom('learning_support_relevant'),'C07 C28 C30','E02 E03 E08 E12','SP.3 SW.3 QG.2','Intended user and help owner','Preferences, access/language needs, help, time and later actual safe-use demonstration')
mod('M16','Describe a possible AI setup','Part 3 requirements',anyof('ai_option_exploration','ai_route_selected'),'C04 C20 C21 C22 C29 C30 C32','E06 E08 E09 E10 E11 E12','SP.2 CP.1 CP.2 CP.3','System/source/outcome owners; Brad for master design','Future environment, boundaries, instructions, intended access and expected tests; no operational setup authority inferred')
mod('M17','Review answers and keep versions','Across parts and return/review',anyof('answer_review_proposed','save_return_proposed','change_or_exposure_present'),'C25 C26 C27 C30 C31 C32','E01 E05 E09 E10 E12','ALL.1 ALL.2 BS.3 PR.3 QG.2','Fact reviewer; information owner for copies','Versioned corrections, acceptance type, delivery scope, saved copies, conflicts and impact links')
mod('M18','Preserve pilot competency inputs','Internal background only',{'literal':False},'C07 C30 C32','E02','SW.3','Brad for any separate reusable assessment scope','Pilot skill self-ratings and practice answers kept as source evidence; reusable scored/applied assessment excluded under D52')
# Explicit routing by full-form question code. Subquestions keep separate facets.
fmap={}
def fassign(group,nums,m):
 for n in nums:fmap[f'CE-{group}-{n:02d}']=m
fassign('Q01',range(1,6),'M01');fassign('Q01',range(6,12),'M03');fassign('Q02',range(1,11),'M02');fassign('Q03',range(1,7),'M05');fassign('Q04',range(1,7),'M06');fassign('SETUP',range(1,15),'M06');fassign('Q05',range(1,12),'M09');fassign('Q06',range(1,6),'M09');fassign('Q07',range(1,6),'M09');fassign('Q08',range(1,19),'M10');fassign('Q09',range(1,7),'M11');fassign('Q10',range(1,4),'M07');fassign('Q10',range(4,16),'M08');fassign('Q11',range(1,19),'M12');fassign('Q12',range(1,11),'M13');fassign('Q13',range(1,5),'M15');fassign('Q14',range(1,10),'M13')
fassign('Q15',range(1,4),'M13')
fmap.update({'CE-Q11-01':'M07','CE-Q10-03':'M02','CE-Q11-07':'M02','CE-Q11-08':'M13','CE-Q11-09':'M14','CE-Q14-01':'M17','CE-Q14-05':'M02','CE-Q14-06':'M02','CE-Q14-07':'M15','CE-Q14-08':'M14'})
omap={}
for m,nums in [('M01',[1,2]),('M02',[3,4,14,15,40,47,48]),('M04',[5,6,7,41,42,43]),('M05',[8,9,44]),('M11',[10,19]),('M06',[11,12,13,46]),('M14',[27,45]),('M07',[16,17,49]),('M08',[18,20,25]),('M12',[21,22,23,24,30]),('M13',[26,31,32]),('M15',[28,29,50])]:
 for n in nums:omap[f'CE-OWNER-{n:02d}']=m
bmap={}
def bassign(m,ids):
 for id in ids.split():bmap[id]=m
bassign('M00','permissionPerson permissionScope permissionDate notesPermission recordPermission')
bassign('M01','business businessWork goals')
bassign('M02','owner people helpers outsideHelp hasHelp authority humanChecks')
bassign('M03','aiExperience aiUse')
bassign('M05','aiAccounts devices emailApp emailHost emailLocal emailVolume emailManage emailProvider aiPrimary aiPrimaryPlan')
bassign('M06','protect access setupChecks aiSecurityApplied aiSecurityDetails aiSecurityCheck')
bassign('M04','aiTools aiLinksCurrent linksCurrent automaticWork')
bassign('M11','recordTruth workflowGaps caseGaps visibility')
bassign('M14','backup backupManage recovery recoveryDetails recoveryPersonal recoveredResult ownerMemory continuity')
bassign('M07','workflowList priority priorityWorkflow priorityReason prioritySteps')
bassign('M13','constraints success usefulResult aiWritingInterest writingInterest')
bassign('M17','evidenceNext nextSession returnMethod reviewer reviewNotes')
bassign('M15','trainingFirst learningStyle learningTime learningTopics learningWays')
bassign('M16','aiProjectsUse aiProjectsDetails aiSavedGuidance projectsUse savedUse aiWritingStyle writingStyle writingComment aiLinksAccess aiEmailInterest aiCalendarInterest aiDriveInterest aiMcp aiHooks aiCommands aiAutomations aiApi aiOtherSetup aiConnectionChecks')
bassign('M09','websiteEntry emailHabits customerHistory supplierKnowledge orderStart orderTracking financeFlow taxRecords reorders xebraUse quoteStart quoteContents xebraTrigger xebraMatch xebraRepeats xebraBurden xebraErrors xebraOptions xebraSupport quoteFollowup brandGoal brandInputs brandRights brandTool brandSteps brandKyleWorkflow brandKyleExample brandKylePrompt brandKeep brandChecks brandFailures brandCostMeaning brandUsage brandReuse brandDemo artStep artExact artCost artAttempts')
for n in range(1,13):bmap['skill'+str(n)]='M18'
for id in ['practicePrompt','practiceCheck','practicePrivacy']:bmap[id]='M18'
linkedmap={'contacts':'M02','devices':'M05','accounts':'M05','spaces':'M16','instructions':'M16','checks':'M06','connections':'M16','channels':'M09','activities':'M07','materials':'M10','versions':'M10','permissions':'M00','followups':'M17','backups':'M14'}
tmap={1:'M02',2:'M01',3:'M03',4:'M03',5:'M03',6:'M05',7:'M06',8:'M02',9:'M07',10:'M07',11:'M08',12:'M08',13:'M15',14:'M15'}
family={'OH':'O','N106O':'O','TH':'T','N106T':'T','N106B':'B','B108':'B','B108H':'B','B112':'B','B112H':'B','L112':'B','N106P':'B','O':'O','T':'T','F':'F'}
# Original target facets are conservative: exact definition variants are not silently merged.
def get_module(f):
 fam=family[f['source']];id=f['id'];ns=f['namespace']
 if fam=='F':return fmap[id]
 if fam=='O':
  if id in omap:return omap[id]
  for prefix,m in [('CE-NOTES','M00'),('CE-PERM','M00'),('CE-AI','M05'),('CE-TOOLS','M05'),('CE-BACKUP','M14'),('CE-RECORD','M11'),('CE-PRIVATE','M06'),('CE-SUPPORT','M02'),('CE-AUTH','M02'),('CE-WORK','M12'),('CE-LEARN','M15'),('CE-MAT','M10')]:
   if id.startswith(prefix):return m
 if fam=='T':
  if id.startswith('CE-STAFF'):return tmap[int(id.split('-')[-1])]
  if id.startswith('CE-AI'):return 'M05'
  if id.startswith('CE-NOTES'):return 'M00'
 if fam=='B':
  if ns.startswith('linked.'):return linkedmap[ns.split('.')[-1]]
  if ns.startswith(('repeat.','retired.repeat.')):
   part=ns.split('.')[-1]
   if part=='systems':return 'M05'
   if part=='workflows':return 'M12' if id in ['frequency','frequencyValue','frequencyPeriod','frequencyBasis','working','waiting','timeBasis','resultMethod','resultPlace','resultValue'] else 'M08'
   if part=='steps':return 'M09' if id in ['kind','approval','arrival','origin','fit','notFit','followup','noReply','relationship','repeat','repeatAction','customerRecord','offer','audience','timing','approvedNext','nextWorkflow','products','quoteChange'] else 'M12' if id in ['time','workMinutes','waitMinutes','estimateBasis'] else 'M08'
   if part=='mappings':return 'M09'
   if part=='cases':return 'M11'
  if id in bmap:return bmap[id]
 raise ValueError(('Unmapped source',f['key'],ns,id))
# Source conditional references stay qualified by person/account/workflow and literal choice.
def condition(f):
 q=f['definition'];raw=q.get('when') or q.get('showWhen');extra=[];fam=family[f['source']];id=f['id'];ns=f['namespace']
 m=get_module(f);base=modules[m]['relevance']
 if fam=='O' and id=='CE-OWNER-05' and ns=='older.0.1':base=atom('respondent_business_use_scoping_selected')
 if (fam in ['O','T'] and id.startswith('CE-AI-')):
  extra.append(anyof('respondent_current_ai_use','reported_business_ai','business_ai_use_unknown') if fam=='O' else atom('respondent_current_ai_use'))
 if fam=='O' and id in ['CE-OWNER-06','CE-OWNER-07']:extra.append(anyof('respondent_current_ai_use','reported_business_ai','business_ai_use_unknown'))
 if fam=='T' and id in ['CE-STAFF-04','CE-STAFF-05']:extra.append(atom('respondent_current_ai_use'))
 if fam=='F' and id.startswith('CE-Q12'):base=atom('support_option_exploration')
 if fam=='F' and id in [f'CE-Q01-{n:02d}' for n in range(7,11)]:extra.append(anyof('respondent_has_tried_ai','experience_unknown_followup'))
 if fam=='B' and id=='aiUse':extra.append(anyof('respondent_has_tried_ai','experience_unknown_followup'))
 if fam=='B' and id in ['aiProjectsUse','aiProjectsDetails','aiSavedGuidance','projectsUse','savedUse','aiLinksCurrent','linksCurrent','automaticWork','aiMcp','aiHooks','aiCommands','aiAutomations','aiApi']:
  base=atom('current_environment_scoping_relevant')
 if fam=='B' and id in ['aiSecurityApplied','aiSecurityDetails','aiSecurityCheck']:base=anyof('current_handling_control_needed','future_method_control_needed')
 if fam=='B' and id in ['writingStyle','writingComment','aiWritingStyle']:base=atom('writing_preference_relevant')
 if fam=='B' and ns=='linked.spaces':base=anyof('reported_current_space','proposed_ai_space')
 if fam=='B' and ns=='linked.instructions':base=anyof('reported_current_instructions','proposed_ai_instructions')
 if fam=='B' and ns=='linked.connections':base=anyof('reported_current_connection','proposed_connection')
 if fam=='B' and id=='aiProjectsDetails':extra.append(atom('reported_current_space'))
 if fam=='B' and id=='aiLinksAccess':extra.append(anyof('reported_current_connection','proposed_connection'))
 if fam=='O' and id in ['CE-OWNER-40','CE-OWNER-41','CE-OWNER-42','CE-OWNER-43']:
  # Recorded team/other-people restrictions are widened only for inquiry relevance, never authority.
  extra.append(anyof('other_workers_relevant','outside_help_relevant','business_ai_use_unknown'))
  raw=None
 if raw:
  for k,v in raw.items():
   if k=='id':continue
   if k=='values':extra.append(eq('same_record.answer:'+raw['id'],v))
   elif k=='task':extra.append(atom('workflow_selected'))
   elif k=='team':extra.append(anyof('other_workers_relevant','outside_help_relevant'))
   elif isinstance(v,list):extra.append(eq('same_record.answer:'+k,v))
   else:raise ValueError(('Unknown condition',f['key'],raw))
 if fam=='F' and id.startswith(('CE-Q05','CE-Q06','CE-Q07')):extra.append(atom('offering_writing_or_document_branch_relevant'))
 if fam=='B' and (ns=='branding' or id.startswith('brand')):extra.append(atom('artwork_step_relevant'))
 if fam=='B' and (ns=='xebra' or id.startswith('xebra') or id in ['quoteStart','quoteContents','quoteFollowup']):extra.append(atom('quote_or_copying_step_relevant'))
 if fam=='B' and ns.endswith('mappings'):extra.append(atom('copying_step_relevant'))
 if fam=='B' and id=='recoveredResult' and not raw:extra.append(eq('same_record.answer:recoveryPersonal','Yes'))
 if fam=='T':extra.append(atom('staff_input_selected_with_business_and_individual_scope'))
 return allof(base,*extra) if extra else base

def semantic(f):
 q=f['definition'];label=q.get('title',q.get('label',''));id=f['id'];ns=f['namespace'];fam=family[f['source']]
 meaning=label
 notes=[]
 if fam=='O' and id=='CE-OWNER-05':
  meaning='Respondent business AI use only' if ns=='older.0.1' else 'Reported use of AI for work by respondent or others in this business'
  notes.append('RC01: expanded business-use scope requires confirmation; personal experience and business-wide absence remain separate.')
 if fam=='T' and id.startswith('CE-AI'):notes.append('RC25: the staff respondent and this account only; owner IDs cannot supply this answer.')
 if id in ['recovery','recoveryPersonal','recoveredResult']:
  meaning={'recovery':'Reported restoration experience by someone in the business','recoveryPersonal':'Reported restoration experience of this respondent','recoveredResult':'Reported success of the respondent restoration attempt'}[id];notes.append('RC19: neither a reported attempt nor success verifies recovery for the selected system/version.')
 if fam=='B' and ns=='linked.backups' and id=='tested':notes.append('RC19/RC20: reported checked result only; actual control observation is separate.')
 if id=='check' and ns.endswith('steps'):notes.append('RC17: preserve checking and any approval named in old combined prose; explicit exact-action authority remains separate.')
 if fam=='B' and ns=='linked.materials' and id in ['willingness','status','handling']:notes.append('RC09: willingness, progress and restriction screening supply no per-use permission.')
 if fam=='O' and re.match(r'CE-MAT-\d+-USE',id):notes.append('RC09: historical agreed-setup use is limited to the actual decision; AI, export and new scope need a matching explicit decision.')
 if id in ['notesPermission','CE-PERM-NOTES','CE-NOTES-03','recordPermission','CE-PERM-RECORD']:notes.append('RC06-RC08: keep original wording, method, scope and literal value; notes, recording, storage, AI processing and sharing are distinct uses.')
 if fam=='B' and id in ['aiWritingInterest','writingInterest','aiEmailInterest','aiCalendarInterest','aiDriveInterest']:notes.append('RC22: interest or a preference cannot authorise setup, connection, memory change or sending.')
 if id in ['skill'+str(n) for n in range(1,13)]+['practicePrompt','practiceCheck','practicePrivacy']:notes.append('RC24: preserve pilot input; reusable scored/applied assessment excluded by D52; self-rating never proves competence.')
 if id in ['authority','CE-OWNER-15','CE-OWNER-03','owner','approval']:notes.append('RC03/RC17: reported responsibility or approval practice cannot populate exact authority.')
 if id in ['frequency','time','working','waiting','workMinutes','waitMinutes','cost','brandUsage','brandCostMeaning','artAttempts']:notes.append('RC18/C23/C28: retain raw value; confirm units/period/basis and avoid double counting; unknown is not zero.')
 return meaning,notes
facets={};rows=[]
for f in D['fields']:
 m=get_module(f);q=f['definition'];fam=family[f['source']];meaning,notes=semantic(f)
 ns=f['namespace'];nskey=ns if ns.startswith(('repeat','retired.repeat','linked')) else 'field'
 signature=json.dumps([fam,nskey,f['id'],q,meaning],sort_keys=True,ensure_ascii=False)
 target='Q-'+hashlib.sha256(signature.encode()).hexdigest()[:12]
 if target not in facets:
  modrec=modules[m]
  facets[target]=dict(id=target,module=m,semanticFacet=meaning,sourceQuestion=q.get('title',q.get('label','')),sourceFamily=fam,sourceId=f['id'],sourceDefinition=q,neutralQuestion=q.get('title',q.get('label','')).replace('Xebra','{{business.systems}}').replace('Kyle','{{business.owner_name}}'),part=modrec['part'],audience='Staff respondent within their own agreed readers' if fam=='T' else 'Owner or relevant role within agreed readers',relevance=condition(f),collectionGuard='G0_MATCH',currentEvidenceGuard='CURRENT_USE_MATCH',control=q.get('type','text or source static control'),controlPolicy='TARGET_CHOICE_POLICY',reuse='Reuse once only after semantic/person/record/current-use match; similar labels are links for review, never an automatic merge.',evidence=modrec['evidence'],possibleSections=modrec['possibleSections'],rules=modrec['rules'],meaningLimits=notes,disposition='preserved pilot evidence; excluded from reusable scored/applied assessment' if m=='M18' else 'retained source meaning as a separate facet; use a confirmed shared answer or ask only the missing part',sourceKeys=[])
 facets[target]['sourceKeys'].append(f['key'])
 archived=f['namespace'].startswith(('older','legacy','retired'))
 rows.append(dict(sourceKey=f['key'],sourcePath=f['path'],sourceSha256=D['sources'][f['source']]['sha256'],sourceLocator=f['locator'],sourceNamespace=f['namespace'],sourceId=f['id'],target=target,module=m,originalDefinition=q,sourceContext=f['context'],archivedSource=archived,preservation='Keep literal answer, label, source/package/data version, respondent, assessment and repeat identity; hidden/archived is inactive for current evidence until rechecked. Retention must be permitted.',replacementRule='Confirm each new structured selection/link and any broadened meaning; original remains a separately dated statement. Never transfer permission or verification.',meaningLimits=notes))
# All supporting S111 proposals and separate name audits link to individual source occurrences where possible.
proposals=[]
for a in D['proposalAudit']:
 origin=next(x for x in json.loads((src/'ORIGINAL_160_ROUTES.json').read_text()) if x['route']==a['id'])
 key=origin['originalKey'];r=next((r for r in rows if r['sourceKey']==key),None)
 proposals.append(dict(**a,sourceKey=key,target=r['target'] if r else 'DYN-reviewer' if a['id']=='control.reviewer' else 'DYN-reviewNotes',treatment='S111 proposal is evidence; accepted S114 conditions and RC01-RC29 constrain target behaviour. No proposal grants permission.'))
nameaudit=[]
for a in D['nameAudit']:
 matches=[r for r in rows if r['sourceId']==a['id'] or r['sourceNamespace']+'.'+r['sourceId']==a['id']]
 nameaudit.append(dict(**a,targetCandidates=sorted({r['target'] for r in matches}),treatment='Narrow identity/reviewer/title shortcut policy only. Preserve genuine uncertainty elsewhere and all earlier literal answers. Unresolved identity/authority holds dependent use.'))
save('MODULES.json',list(modules.values()));save('SOURCE_FIELD_MAP.json',rows);save('TARGET_FACETS.json',list(facets.values()));save('PROPOSAL_AND_NAME_MAP.json',dict(proposals=proposals,nameAudit=nameaudit))
# Preserve the source register by reference; check exact bytes before use.
save('SOURCE_FINGERPRINTS.json',D['sources'])
# Human-readable map of unique facets, with all exact source controls in JSON.
lines=['# Clarity Engine original question map','','A facet is one exact source question and meaning. Similar questions may reuse a confirmed answer, but this map does not merge versions, people or permissions. The full occurrence map retains every original definition and locator. These are background records, not a sequence of questions for a client.','','| Target | Part and module | Source question | Evidence | Possible output sections | Sources |','| --- | --- | --- | --- | --- | --- |']
for t in facets.values():
 question=t['neutralQuestion'].replace('|','\\|').replace('\n',' ')
 lines.append(f"| {t['id']} | {t['part']}; {t['module']} | {question} | {', '.join(t['evidence'])} | {', '.join(t['possibleSections'])} | {'; '.join(t['sourceKeys'])} |")
(bg/'FIELD_MAP.md').write_text('\n'.join(lines)+'\n')
# Evidence minimums and baseline links are retained exactly, then linked back to actual field modules.
coverage={}
for id,c in trace['baselineCoverage'].items():
 ms=[m for m,v in modules.items() if m!='M18' and set(v['rules'])&set(c['rules'])]
 coverage[id]=dict(**c,modules=ms,sourceTargets=[t['id'] for t in facets.values() if t['module'] in ms],meaningStatus='planning coverage only; actual evidence remains due for each applicable use')
save('BASELINE_COVERAGE.json',coverage)
save('EVIDENCE_MINIMUMS.json',trace['evidenceGroups'])
# Output input references are potential suppliers, never automatic proof.
sections=[]
egroup={'ALL.1':'E01 E06','ALL.2':'E05 E10','BS.1':'E02 E03','BS.2':'E02 E03 E05','BS.3':'E03 E05 E10','PR.1':'E02 E03 E04 E05','PR.2':'E03 E07 E08 E09','PR.3':'E03 E05 E06 E09 E10','SP.1':'E02 E03 E04 E07 E08 E09','SP.2':'E05 E06 E09 E10 E11','SP.3':'E02 E03 E07 E08','SW.1':'E03 E04 E08 E09','SW.2':'E04 E05 E06 E07 E08 E09 E10 E11 E12','SW.3':'E02 E03 E08 E12','CP.1':'E04 E05 E06 E08 E11','CP.2':'E01 E06 E09 E10 E11','CP.3':'E03 E05 E08 E10 E11 E12','QG.1':'E03 E06 E08 E09 E10 E11 E12','QG.2':'E01 E02 E03 E12'}
for s in trace['requirements']:
 id=s['id'];es=egroup[id].split();ts=[t['id'] for t in facets.values() if t['module']!='M18' and set(t['evidence'])&set(es)]
 sections.append(dict(**s,evidenceGroups=es,candidateSourceFacets=ts,inputSelection='Select exact claim-to-record references after CURRENT_USE_MATCH, G0_MATCH and reader/attribution filtering. ALL.1 and ALL.2 apply. Candidate suppliers do not establish sufficiency.',preparationState=['supported','partial','held'],stateRule='Supported only for the exact supported claim/use; partial includes only independent supported permitted claims with limits; otherwise held. Store reason, held activity, responsible owner, next check and agreed review point. No report-level pass.',responsibleOwner='Information owner for handling/readers; outcome/source owner for claims; system/action owner or capable reviewer as required',nextCheck='Resolve only the missing evidence/decision for this section and intended use; do not infer a deadline.',nonAiRule='not applicable with selected non-AI route reason' if id.startswith('CP.') else 'adapt plan/workbook/guide to selected process or existing tool; retain applicable controls'))
save('OUTPUT_SECTION_MAP.json',sections)
print(json.dumps(dict(sourceOccurrences=len(rows),targetFacets=len(facets),modules=len(modules),proposals=len(proposals),nameAuditRows=len(nameaudit),baselineHeadings=len(coverage),outputSections=len(sections),moduleCounts=dict(collections.Counter(x['module'] for x in facets.values()))),indent=2))

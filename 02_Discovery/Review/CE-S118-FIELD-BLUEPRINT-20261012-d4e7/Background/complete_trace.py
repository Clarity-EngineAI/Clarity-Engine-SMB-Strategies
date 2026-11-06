from pathlib import Path
import json,re,hashlib
root=Path.cwd();bg=root/'02_Discovery/Review/CE-S118-FIELD-BLUEPRINT-20261012-d4e7/Background'
def load(n):return json.loads((bg/n).read_text())
def save(n,d):(bg/n).write_text(json.dumps(d,indent=2,ensure_ascii=False)+'\n')
# Every reconciliation row has an explicit treatment, shared record destination and a review/check route.
entries=[
('RC01','Personal experience, respondent business use, reported business-wide use and future use stay separate','N-experience N-business-use','W01 X03'),
('RC02','Apply only exact respondent/current account skip conditions; unknown keeps a bounded follow-up','N-current-use N-business-use','W01 W02 X02'),
('RC03','One person can hold several confirmed roles; identity never fills authority','N-roles N-authority N-exact-action','W20 X14'),
('RC04','Preserve static source shortcut differences and literal answers; no own-identity/reviewer/title automatic shortcut','N-identity N-review-decision','X05'),
('RC05','Genuine unknown, declined/deferred/conflicting and optional blank remain distinct; pilot broad removal not adopted','N-states','X07 X15'),
('RC06','All handling meanings retained despite shorter owner/full forms; missing full agreement supplied as required shared records','N-purpose N-authority N-continuity','W02 W09 W13'),
('RC07','Old notes unknown and new Discuss first keep their literal values; each prevents method use; changed scope rechecked','N-authority N-current-use','X07 X09'),
('RC08','Recording, retention, transcription/AI processing and sharing require distinct matching decisions','N-authority N-save-return','W13 X09'),
('RC09','Availability, willingness, request, receipt, review and per-use permission remain independent','N-material-request N-copy-review N-authority','W03 W09 X08'),
('RC10','Choose smallest material for claim; Both justified per copy; evidence type limits conclusion','N-material-request N-copy-review','W05'),
('RC11','Retain old text and control version; new choices/links/workflow structures unanswered until confirmed','N-states N-current-use N-step-identity','X04 X15'),
('RC12','Historical sources/exceptions/options/checks/fallback/effort/exclusions/next-step needs retained, including disappeared owner IDs','N-copy-review N-work-variation N-option N-roles N-continuity N-effort N-route','W05 W06 W07 W10 W19'),
('RC13','Workers/helpers/handovers/access/staff triggers independent; helper-only contact list not complete people inventory','N-roles N-attribution N-business-use','W01 W04'),
('RC14','Goals preserved across location move; workflow choice/reason and desired result remain separate; no inferred rank','N-workflow-choice N-route','W19 X13'),
('RC15','Current activity and future interest separate; untouched unrecorded; no silent contradiction resolution','N-activity N-current-use','W16 X18'),
('RC16','Customer origin, arrival, history, next action and future outreach separate; prose split only after confirmation','N-step-identity N-current-use','W03 X01'),
('RC17','Preserve old combined check/approval prose; completion checking and exact authority separate','N-roles N-exact-action N-copy-review','W12 X14'),
('RC18','Raw combined numbers retained; confirm units/period/basis; working/waiting and overlap separate; unknown not zero','N-value-basis N-effort','W06'),
('RC19','Business restoration experience, personal experience, success and actual scoped recovery proof separate','N-control N-continuity','X06'),
('RC20','Optional prompt depth cannot waive actual applicable controls; current and future evidence timing separate','N-control N-trigger','W02 X10 X11 X20'),
('RC21','Current/proposed account identity, ownership, manager, users/access, sign-in and environment distinct; no created link implies change authority','N-identity N-roles N-ai-requirements N-exact-action','W01 W12 X02 X14'),
('RC22','Interest/style/exploration preference cannot authorise settings, memory, connection, samples or sending','N-option N-route N-exact-action','X14'),
('RC23','Pilot software/artwork/customer/supplier detail retained as evidence; neutral relevant branches preserve rights/checks/retries/costs','N-step-identity N-copy-review N-value-basis N-exact-action','W03 W05 W06'),
('RC24','Pilot self-ratings/practice preserved internally; reusable scored/applied assessment excluded under D52; learning support retained','N-learning-proof','X17'),
('RC25','Staff IDs/person/scope/readers separate; filter raw and identifying derivatives before manual or AI processing','N-identity N-attribution N-authority','W04 W11 W14 W20'),
('RC26','Four state records and change impact separate; historical Yes/Reviewed/visibility cannot reactivate current authority','N-states N-current-use N-change-impact','W08 W17 W18 X19'),
('RC27','Package/path/asset/data versions/fingerprints and static/runtime controls distinguished; no import support inferred','N-identity N-save-return','X04 X05 X16'),
('RC28','All registered occurrences, dynamic metadata, historical fields and linked lists mapped; original 160 preserved as scoped audit only','N-identity N-step-identity N-review-decision','X04 X16'),
('RC29','D128 accepted discovery views and non-AI routes for planning; no AI pack without AI selection; D124/D52 scopes retained','N-route N-section-state','W10 X17')]
rows=load('SOURCE_FIELD_MAP.json');facets=load('TARGET_FACETS.json');sections=load('OUTPUT_SECTION_MAP.json');extension=load('ACTIVITY_EXTENSION_FIELDS.json')
save('RECONCILIATION_TRACE.json',[dict(id=id,treatment=t,sharedFields=n.split(),cases=c.split(),authority='D128 planning only; S117 source treatment remains Review; no client authority inferred') for id,t,n,c in entries])
for s in sections:s['activityExtensionFields']=[e['id'] for e in extension if s['id'] in e['sections']]
save('OUTPUT_SECTION_MAP.json',sections)
# Exact 160 original routes, including the dynamic review controls, to current targets.
source=Path('02_Discovery/Review/CE-S117-SOURCE-RECONCILE-20261012-f2a8/Background/ORIGINAL_160_ROUTES.json')
route=[]
for x in json.loads(source.read_text()):
 r=next((r for r in rows if r['sourceKey']==x['originalKey']),None)
 route.append(dict(**x,target=r['target'] if r else 'DYN-reviewer' if x['route']=='control.reviewer' else 'DYN-reviewNotes',outputGuard='ALL.1/ALL.2 and section-specific requirements; no source destination implies permission or semantic equivalence'))
save('ORIGINAL_160_TARGETS.json',route)
support=json.loads(Path('02_Discovery/Review/CE-S117-SOURCE-RECONCILE-20261012-f2a8/Background/SUPPORTING_SOURCE_HASHES.json').read_text());assert all(hashlib.sha256((root/v['path']).read_bytes()).hexdigest()==v['sha256'] for v in support.values());save('SUPPORTING_SOURCE_FINGERPRINTS.json',support)
# A compact exact baseline link table rather than treating question counts as coverage proof.
coverage=load('BASELINE_COVERAGE.json');lines=['# Clarity Engine discovery and security coverage','','Internal planning coverage. Original source candidates are indexed in BASELINE_COVERAGE.json. The fields below state the additional minimum record that must be completed with actual permitted evidence for the intended use. No heading is a passed business check. N-authority, N-states, N-current-use and N-gap apply throughout.','','| Heading | Meaning | Exact shared record fields | Rules |','| --- | --- | --- | --- |']
for id,c in coverage.items():lines.append(f"| {id} | {c['meaning']} | {', '.join(c['minimumSharedFields'])} | {', '.join(c['rules'])} |")
lines+=['','All relevant risk triggers combine. Unknown applicability remains deferred/open with a reason and affected use held. A not-applicable entry requires scope and a reason; it cannot waive a control needed for the current method. The S114 evidence minimums govern timing and responsible owner.']
(bg/'BASELINE_REVIEW.md').write_text('\n'.join(lines)+'\n')
print({'reconciliationRows':len(entries),'originalRoutes':len(route),'supportingFingerprintsVerified':len(support)})

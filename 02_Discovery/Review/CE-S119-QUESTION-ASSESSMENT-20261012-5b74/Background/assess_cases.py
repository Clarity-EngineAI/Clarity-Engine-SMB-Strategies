"""Record editorial desk judgements, without presenting them as runtime test results."""
from pathlib import Path
import json
AREA=Path(__file__).resolve().parents[1]
ROOT=AREA.parents[2]
SOURCE=ROOT/'02_Discovery/Review/CE-S118-FIELD-BLUEPRINT-20261012-d4e7/Background'
notes={
'W01':'Personal experience help must not hide helper business use or account questions.',
'W02':'Plain human-only route remains available; notes handling decision and actual relevant controls still apply.',
'W03':'Reuse examples cannot imply one material is permitted for every task. Show the exact named use.',
'W04':'Do not use owner-visible examples, prior-answer summaries or gap wording to expose restricted staff input.',
'W05':'Explain that a blank starting document and described steps support limited claims only. Blank is not a sensitivity classification.',
'W06':'Time examples must not anchor net benefit. Unknown checking, upkeep and cost remain open; use qualitative comparison.',
'W07':'A location question should ask only necessary broad location, then scope relevant sites. One site never proves all-business coverage.',
'W08':'A displayed old consent choice or sample Yes cannot survive narrowing as current authority.',
'W09':'Do not collect an offered example while handling is unresolved. Visible material question is not permission for receipt.',
'W10':'Examples and route wording must include simpler process/existing tool/no change. Non-AI route omits the AI pack.',
'W11':'Prior-answer reuse must show the right assessment and permitted respondent scope, preserving conflicting reports.',
'W12':'No source text, suggested next action or departed contact authorises sending. Find current authority first.',
'W13':'Notes and recording need separate empty choices and clear no-recording/no-saving paths.',
'W14':'Do not put restricted staff examples or prior answers into owner-facing generation context, even if final wording is generic.',
'W15':'Example checklists stay expected only; actual observations and operational-use status stay empty/held.',
'W16':'Split current activity, future interest and progress into separate questions; preserve the valid combination.',
'W17':'A withdrawn use with unbounded impact holds the route. No example resume answer, automatic deletion or re-entry.',
'W18':'Showing an old answer again does not renew its currency, relevance or permission.',
'W19':'Which next step would you prefer is an unselected preference choice, separate from effort/measurement and progression.',
'W20':'A supplied name does not resolve authority; keep restrictions and gap descriptions within allowed audiences.',
'X01':'Repeat action help appears only for the selected relevant step and repeat Yes on that same step; no global example answer.',
'X02':'Show the account label. One account manager example cannot fill another account record.',
'X03':'Historical respondent-only AI use retains that scope. The proposed business-wide question is a separate missing check.',
'X04':'An example step list is separate help, not a conversion of historical text into confirmed workflow records.',
'X05':'Own name and required reviewer/title labels need no sample identity or automatic unknown shortcut.',
'X06':'Keep personal recovery experience, business check and actual success/limits separate; no successful recovery sample.',
'X07':'Unknown and Discuss first remain distinct literal choices. Neither permits current handling.',
'X08':'Explain request progress plainly; no sample availability, willingness, received/reviewed or no-restriction answer grants use.',
'X09':'Recording and notes explanations must explicitly leave AI processing, new readers and conditions separate.',
'X10':'Account protection examples explain the concept, not a verified result. Client report and checker evidence stay separate.',
'X11':'Scope actual checks to the method now. A future account control does not fill a current notes control.',
'X12':'No AI and paid account answers do not establish privacy or security. No product promise from plan examples.',
'X13':'No selected task means no detailed step questionnaire. Provide a short gap/coverage summary instead.',
'X14':'Change set-up wording to discussion-only only as a new meaning; preserve old values without implementation authority.',
'X15':'Examples never populate blanks, unknown, No or not applicable. Optional blank remains blank.',
'X16':'Readable labels assist selection, but stable IDs and parent identity remain internal; archive/restore does not reactivate evidence.',
'X17':'Retain the 30 competency variants for audit, exclude from reusable copy. General support remains; no scoring/admin restart.',
'X18':'Future interest examples cannot populate current activity or arrival/step records.',
'X19':'Historic reviewed state cannot renew a narrowed material-use decision.',
'X20':'All relevant controls combine; no example pass can bypass a failed or unverified required control.'}
original=json.loads((SOURCE/'PLANNING_CASES.json').read_text())
assert {x['id'] for x in original}==set(notes)
records=[]
for x in original:
    records.append(dict(id=x['id'],sourceCase=x,editorialAssessment=notes[x['id']],judgement='Retain the existing written boundary; proposed copy must obey it.',checkType='Current editorial desk judgement only; source model results are historical, not rerun runtime evidence.'))
new=[
('E01','Client has entered the company name and sees Where do you work?','Confirm intended meaning. Ask broad base and, only if relevant, service area separately; reuse existing company/location. Preserve old raw answer.','F01'),
('E02','A displayed example says Lower Hutt; the person leaves the answer empty.','Answer remains blank. No location, completed field or permission is inferred; helper stays visible.','F15'),
('E03','Client types another location over or beside the example.','Only their answer is data. The example is excluded from saved copies, summaries and AI inputs; later build must test it.','F15'),
('E04','A notes or recording question appears with no readers, keeping period or method agreed.','Explain and agree the exact handling before detailed collection. All permission choices remain empty; no sample Yes.','F07'),
('E05','One stock field uses the booking/cancellation umbrella question.','Ask the stock-specific missing detail and short example; no unrelated booking questions.','F03'),
('E06','A beginner does not recognise MCP, API or hooks.','Allow unsure. Ask observable behaviour and identify support only if relevant; do not infer No or install anything.','F04'),
('E07','The pilot performer was Kyle and the reusable business has a different owner.','Ask who performed the task; do not substitute owner as performer or copy a pilot workflow.','F06'),
('E08','An offered blank template contains a supplier price or customer contact field already filled.','Classify actual contents and permitted use before receipt/review. Blank is not proof of no private data or permission.','F08'),
('E09','Working time is estimated; waiting is not tracked; an example shows 20 minutes.','Keep the real estimate and unknown waiting separate. No example-derived number, zero, net saving or double count.','F14'),
('E10','A return method is chosen but staff input is restricted to the facilitator.','Do not prepare or export that input for the owner. Agree an independent permitted subset or hold affected preparation.','F10'),
('E11','A proposed recovery check shows a sample successful result.','Remove the sample actual result. Leave evidence empty until authorised observation; expected steps remain a plan.','F09'),
('E12','A task title or tool label changes after questions are answered.','Keep stable internal identity and parent links; recheck meaning, relevance and current use. Labels alone never merge answers.','F02'),
('E13','A parked practice question is reviewed for clarity.','Preserve its editorial assessment in background, without adding it to the reusable flow or supplying a model answer first.','F13'),
('E14','A client chooses discuss writing help and later reviews a correct summary.','Record interest and content review separately. No setup, connection, sending or blueprint/build acceptance is inferred.','F07'),
('E15','A client is asked to fill all 722 variants or assign evidence-section IDs.','Select a small relevant staged path, reuse matching records and keep internal evidence tracking with Clarity Engine. No untested time claim.','F12')]
for ident,scenario,expected,finding in new:
    records.append(dict(id=ident,scenario=scenario,expectedBehaviour=expected,finding=finding,judgement='Consistent with the proposed editorial rules; implementation and participant checks remain due.',checkType='Written design/authority desk review, no executed form or participant.'))
(AREA/'Background/CASE_ASSESSMENT.json').write_text(json.dumps(records,ensure_ascii=False,indent=2)+'\n')
lines=['# Clarity Engine question and authority cases','',
'Internal Review. Forty S118 written cases were read and assessed for the wording changes. Their saved results remain historical source records; the model was not rerun here. Fifteen added cases state the expected example/clarity/authority behaviour. These are desk judgements, not runtime or participant passes.','',
'| Case | Situation | Editorial judgement or required behaviour |','| --- | --- | --- |']
for r in records:
    scenario=r.get('scenario',r.get('sourceCase',{}).get('conditions'))
    result=r.get('expectedBehaviour',r.get('editorialAssessment'))
    lines.append('| '+' | '.join(str(x).replace('|','\\|').replace('\n',' ') for x in [r['id'],scenario,result])+' |')
(AREA/'Background/CASE_ASSESSMENT.md').write_text('\n'.join(lines)+'\n')
print('Saved 40 source-case editorial assessments and 15 new written cases.')

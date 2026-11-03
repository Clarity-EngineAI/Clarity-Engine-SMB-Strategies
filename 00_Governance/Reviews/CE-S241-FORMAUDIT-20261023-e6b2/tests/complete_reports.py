from pathlib import Path
import json,re,collections,hashlib
P=Path(__file__).resolve().parents[1];ROOT=P.parents[2];SRC=ROOT/'02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1'
F=json.loads((P/'FIELD_INVENTORY.json').read_text());A=json.loads((P/'AUDIT_CHECKS.json').read_text());C=json.loads((P/'FIELD_CHECKS.json').read_text());counts=collections.Counter(x['section'] for x in F)
app=(SRC/'web/app.js').read_text(); controls=[];fun=''
for n,line in enumerate(app.splitlines(),1):
 m=re.search(r'function (render\w+|objectFields|collection)\(',line)
 if m:fun=m[1]
 for m in re.finditer(r"\{key:'([^']+)',label:('(?:[^'\\]|\\.)*'|\"(?:[^\"\\]|\\.)*\")",line):controls.append({'function':fun,'key':m[1],'label_literal':m[2],'line':n})
(P/'CONTROL_INVENTORY.json').write_text(json.dumps(controls,indent=2)+'\n')
coverage='''# Clarity Engine | Review coverage

23 October 2026. Internal coverage record for CE-FORMAUDIT-241 v0.1 Review. PASS describes the named check only. A section rendered successfully is not proof that every question was manually typed or every combination works.

The whole implemented form was inventoried and all available sections inspected across managed, assigned-owner and short staff views. Shared-owner editing was also exercised. Neutral records only. Application/source identity: [SOURCE_IDENTITY.json](SOURCE_IDENTITY.json). Results and limits: [CHECKS.json](CHECKS.json). Reproducible faults: [FINDINGS.md](FINDINGS.md).

## Evidence levels

- Existing suite: 106 executions PASS with bundled Python. Includes HTTP permissions, outputs, collaboration, opening, synthetic recovery, instruction assembly and download restrictions. Full log stays in protected local-evidence/suite-bundled.log.
- Field validation: all 201 schema entries, 1,422 state/option cases PASS. See FIELD_INVENTORY.json and FIELD_CHECKS.json.
- Exact HTTP save/reopen: 187 managed non-consent fields and seven staff fields across all six states, 1,164 exact value/state comparisons PASS. Consent/acceptance uses separate targeted tests, never blanket prefilling.
- Conditional use: 83 cases across all 11 question predicates PASS for active/inactive derived outputs while retaining stored answers. New assignment-context probe FAILS, F03. Whole-business expansion also covered by existing tests.
- Production answer handlers: eight existing retention checks PASS. New deterministic save-completion probe FAILS, F01. A test reproducing a bug is successful evidence of a product failure, not a product pass.
- Browser: managed 13 sections, assigned owner 12 sections, short staff five sections; shared owner opening/edit/save/reopen. Viewports 1280×720, 390×844 and 320×740. No page overflow in measured section samples. Values and source revisions checked separately from screenshots.

## Sections

| Section | Questions in schema | Roles / check | Result and limitation |
| --- | ---: | --- | --- |
'''
for section in ['agreement','business','ai','people','tools','protection','work','exceptions','frustrations','summary','followup']:
 note={'agreement':'Policies and Escape/focus return PASS; acceptance/server gates PASS; handling draft FAIL F06. Staff/owner beginning rendered.', 'business':'S239 text/status/save/reopen PASS; checkbox focus FAIL F08; mobile feedback FAIL F07; blank status FAIL F05.', 'ai':'Question predicates PASS; inactive assignment copy FAIL F03. All six states round-trip.', 'people':'New person/edit/save/reopen PASS. Short staff role typed/saved. Repeated removal unavailable, F14.', 'tools':'New software/account/material and conditional detail entered/saved PASS. All staff tool text typed/saved. Dependency lists inspected.', 'protection':'Rendered in managed/owner; exact field/state API round-trips PASS. No actual account or device checks.', 'work':'Both workflows, 13 main tasks, four contribution kinds, subtasks/joins/connections, handovers and checks inventoried. Existing graph/collaboration tests PASS; stale destination FAIL F10.', 'exceptions':'Rendered and exact six-state API round-trip PASS. Distinct real-world business cases not participant-tested.', 'frustrations':'Managed improvements/source conditionals inspected; both staff questions typed/saved. Hidden improvement-branch combinations not exhaustively tested.', 'summary':'Report/current revision and stale-source rules exercised. Export dependency FAIL F04; record history/import/restore covered by synthetic suite.', 'followup':'151 rendered controls in one list; all schema values/statuses round-trip PASS. Flat structure/role reuse F09. Not all 151 manually typed in browser.'}[section]
 coverage+=f'| {section} | {counts[section]} | Managed; owner where assigned; staff only its fields | {note} |\n'
coverage+='''| instructions | 21 bindings plus target/permission | Managed only | All 21 source/detail checks and two complete previews exercised. Both downloads match; edited project copy matches and survives section change. Existing gap/held/template/ref/invalidation tests PASS. |
| access | Assignment/return/download controls | Managed only | Creation/revocation/return access/owner versus staff server suite PASS; full administrative UI inventoried. F03 context leak; assignment-draft navigation loss source-only. |
| downloads | Workflow formats | Assigned owner only | All formats permission paths covered by suite, focused text mismatch F04. No staff or unauthorised setup/download access in server checks. |

## Repeated controls, states and recovery

| Family | Executed check | Result / gap |
| --- | --- | --- |
| Text, multiline, select, checkbox group, answer status | All schema options/states; exact API save/reopen; real multiline status/reopen; staff seven fields | PASS retention; F01/F05/F08 still fail. Ordinary fields not each manually typed. |
| People / software / accounts / materials | Add/edit conditional detail/save/readback in neutral UI; existing reference/URL/privacy validation | PASS; archive/remove unavailable, F14. |
| Workflows / tasks / subtasks | Existing graph suite covers one-level nesting, completion All/Any/combination/unknown, joins and finished markers | PASS tested graphs. No new UI add/edit for every nested task field. |
| Contributions / material links / handovers | Four contribution kinds and uses/creates/updates in fixture and suite; exact saved graphs | PASS content retention; assigned export person closure fails F04. |
| Connections | next, parallel, conditional, related, return, finished and unknown in fixture; missing/stale references rejected | PASS validation; location/recovery wording fails F10. |
| Improvements | process/existing tool/AI/automation selectors and extra AI/automation fields source/DOM inventory; fixture process result in outputs | Partial PASS. Exhaustive change-away/back tests for every improvement subtype NOT TESTED. |
| Instructions | target lock/replacement, authority/preparation distinct from consent, 21 bindings, source/check invalidation and exact templates | Existing suite PASS plus real neutral complete/download UI PASS. No live account application or clipboard trial. |
| Administrative drafts | Handling Purpose change/navigation/back | FAIL F06. Assignment and download-selection draft persistence source-inspected, not separately exercised. |
| Conflicting saves/two editors | Existing server suite contention/locks/expiry/history/conflict preservation/reviewed restore | PASS tested API combinations. New shared-owner browser edit/reopen PASS; new simultaneous browser conflict NOT TESTED. |
| Rejected/late/interrupted saves | API oversized/broken-ref rejection; managed repeated submission =>409; handler delayed response | Draft/error correctness mixed; F01/F10/F11. Managed retries are not idempotent. Native offline/timeouts NOT TESTED; no network/security setting changed. |
| Import/export/restore/history | Exact current synthetic backup; existing current/legacy/unsupported import and history tests; additive collaboration tables | PASS within synthetic schema. No private archive, lost-device or independent account recovery. |
| Unsaved section/refresh/close | Normal navigation retains ordinary answers; terms draft loss reproduced; beforeunload code inspected | Native leave warning, crash/power-loss and tab-close recovery NOT TESTED. |
| Empty/loading/failed/long input | Empty setup/source markers and failed requests in suite; 12,001-char rejection; saved/saving states in handler | PASS safety where asserted; located feedback F11, race F01. No disk-full or browser-storage-quota test. |
| Keyboard/accessibility | Labels on business controls; policy Escape/focus return; checkbox focus; rendered input colours; mobile overflow | Mixed: F07/F08/F12. No screen-reader, complete tab-order, true zoom, all-control contrast or accessibility certification. |

## Roles and authority

| Role | Observed boundary | Coverage |
| --- | --- | --- |
| Brad managed record | Main source/history/recovery/assignments/instructions | Browser all 13 sections; all 187 non-consent field API round-trips. Brad's actual record untouched. |
| Assigned owner | Chosen questions/workflows/context only; own answers separate; downloads explicitly enabled | Browser all 12 sections in all-fields test assignment; server scope/forgery/revocation tests. Exact output dependency fails F04. |
| Assigned staff | Seven shorter questions; no managed graph/setup/history | Browser all five sections, seven fields entered/saved. Server read/write denials checked. |
| Shared owner respondent | Lock/edit/done/autosave and shared history with Brad | New browser edit/save/reopen PASS. Existing server different-field and same-field conflict tests PASS. |
| Brad editing shared response | Remains separate from managed record; cannot consent for client | Existing server attribution/consent tests PASS. New full browser walkthrough NOT TESTED. |
| Shared staff respondent | Same assigned scope and consent restrictions | Existing server paths PASS where included; new full browser walkthrough NOT TESTED. |
| Unauthenticated/revoked/forged/wrong-origin | Deny before protected access | Existing suite PASS. Not an independent penetration test. |

## Outputs

| Output | Content/access check | Presentation check |
| --- | --- | --- |
| Summary JSON / findings / suggested plan | Current revision, stale indication, no setup in ordinary report; suite + focused API | Current browser preview inspected. Reader trial unavailable. |
| Report HTML | HTTP generation, source/content/escaping in suite | Standalone HTML export NOT independently rendered. |
| Report PDF | HTTP 200, 39 pages; all 39 text pages checked for characters outside page bounds | First two pages visually inspected; F13 reader-effort issue. Remaining pages not all visually inspected. |
| Workflow SVG | All-workflow ZIP members/text; permissions and source in suite | Nine SVG panels present in current preview; initial viewport visually inspected. Not every long label visually inspected. |
| Workflow PNG | ZIP generation/content/access; converter tests | First PNG visually inspected; rest NOT individually inspected. |
| Workflow PDF | ZIP includes two PDFs, 26 and three pages; first PDF all 26 pages text bounds checked | First two pages of main workflow inspected. Other pages NOT all inspected. |
| Matching workflow text | Exact sources/scope in suite; handover-only dependency probe | F04 missing name/raw reference confirmed in assigned text. |
| Managed recovery JSON | Exact current record match, private-only access; import/restore suite | No cosmetic rendering needed; private real archives untouched. |
| Overall/project instruction text | Exact accepted surrounding wording in suite; both visible/downloaded values match; edited project copy matches | Browser textarea previews inspected; no native-account field fit or AI response test. |

## Field-level matrix

Every schema ID follows. Validation PASS means each listed option and all six states were checked. HTTP PASS means exact aggregate round-trip, without invoking that control manually. Fields with reuse aliases remain separate stored IDs; their meaning is not silently migrated.

| Field | Section / type | Validation cases | HTTP | Browser coverage |
| --- | --- | ---: | --- | --- |
'''
typed={'business.service_areas','business.base','business.areas'}|{f['id'] for f in F if f['id'].startswith('staff.')}
for f,c in zip(F,C):
 api='Targeted consent tests' if f['id'].startswith('consent.') else 'PASS six states'
 ui='Intentionally hidden legacy field' if f.get('legacy_hidden') else 'Typed/selected and saved' if f['id'] in typed else 'Section rendered; not individually entered'
 coverage+=f"| {f['id']} | {f['section']} / {f['type']} | {c['state_option_validation_cases']} | {api} | {ui} |\n"
coverage+='''
## Combination and performance limits

Risk-based combinations cover every schema state/option, every question predicate, each implemented role/output boundary and representative repeated graphs. They do not cover the Cartesian product of all choices, all browsers, all sizes or all maximum-capacity records. None of the unverified cases is marked passed.

Single-sample local API times are in AUDIT_CHECKS.json: JSON report 7.17 ms, report PDF 173.24 ms, report HTML 6.55 ms, workflow SVG ZIP 7.98 ms, PDF ZIP 71.38 ms, PNG ZIP 440.95 ms, text ZIP 7.57 ms, backup 1.00 ms. These are observations on one neutral fixture, not promises or a benchmark. All section navigation completed through CUA; no persistent visible lag was established. No separate input latency, cold-launch distribution, large-record load or peak-memory measurement was completed. Eager rendering of 520 workflow controls is a maintainability/performance risk to measure later, not a reproduced speed fault.
'''
(P/'COVERAGE.md').write_text(coverage)
reuse='''# Clarity Engine | Saved-answer reuse and conditional questions

23 October 2026. Internal proposal, CE-FORMAUDIT-241 v0.1 Review. This does not authorise changes or silently replace accepted wording.

## Recommended structure

Keep the opening order: business, AI experience, people, existing tools/accounts, protected information/setup, then ordinary work and frustrations. Keep agreement before collection. The short staff route remains separate. Keep Brad's sharing, permission evidence and recovery controls out of the client's ordinary question flow.

After the essentials, show a short list of relevant follow-up topics from the original questionnaire groups. Each topic should say what it helps decide and show answered, needs checking and left-for-later counts separately. Do not make 151 questions one implied compulsory section. Keep a route to every preserved question and old answer. A section number is position, not completion.

Use recorded answers as visible sources. Reopening the same field is direct reuse, not a newly inferred answer. A derived summary, a chosen current account user or an updated version needs explicit confirmation. Never turn an earlier answer into consent, preparation authority, acceptance, a completed check or today's facts.

## Shared rules for every candidate

- Scope first: use only this record and the recipient's permitted source view. Conditional inactive answers, private fields and withdrawn sources are unavailable for reuse, even if present in history.
- State: reuse only a nonblank answered value. Show unknown, declined, deferred and conflicting states with their actual meaning. Preserve explanations; do not convert them to a settled fact.
- Freshness/provenance: record source ID, source revision and the wording/state used. Most fields have no fact-specific checked date. A recent save is not proof that a business fact is current. Ask for confirmation when current use matters.
- Trigger: suggest only when the destination is blank/unanswered or when the person explicitly asks to replace it. Existing saved destination answers reopen as they are. Never overwrite a user's draft because a source changed.
- Changes: mark dependent answers/checks Needs checking when their selected source, target or relevant handling details change. Keep the previous value and source for comparison. Do not clear unrelated checks or automatically copy fresh text over user edits.
- Override/fallback: allow a separate answer and a brief reason. If no eligible source exists, show the real missing question, with I don't know yet or later options as appropriate. No invented town, person, tool, benefit, date or responsibility.
- Confirmation: never prefill permissions, authority evidence, acceptance, checked-detail boxes or task-finished confirmation. A recorded person is not the current signed-in person or an approver by default.
- Baseline tests for every candidate: answered/blank/all special states; old/new differing answers; stale/withdrawn/restricted/unassigned source; custom draft preserved; explicit replace/undo; saved/reopen; downstream source/version traceability.

## Useful additional candidates

| Destination | Exact recorded source | Meaning / trigger / confirmation | Invalidation, override and fallback | Specific tests |
| --- | --- | --- | --- | --- |
| people.roles | people[].name + people[].role | A suggested list of recorded people and roles, not proof these are all workers. Offer only on request; confirm. | Source additions/role edits mark suggestion stale. Preserve free wording. Missing roles remain a question. | Teams, outside helpers, duplicate names and unnamed roles. |
| tools.overview | tools[].name and selected accounts[].label | Offer a readable list of existing products/accounts, not access or licence proof; confirm completeness. | Preserve personal/business distinction, override and current destination. | Two accounts for one product, unknown use and unlisted tools. |
| Instruction account display | instruction_setup.target.account_id -> selected tools[].accounts[].label | Direct display of explicitly selected account; do not ask for a second account label unless genuinely missing. | Retargeting keeps previous versions and reopens relevant permission/checks. | Selected account renamed/deleted/unavailable; custom account label retained. |
| Instruction Account user | selected tools[].accounts[].users | Suggest eligible recorded user/role only after account selection. With multiple users ask which one; confirmation required. | No inference from owner, controller or person picker. User override wins. | Shared account, multiple users, no account, old free-text user. |
| Instruction Project name | instruction_setup.target.project | Direct reuse of the explicitly chosen name; existing action already supports it. | Do not replace a customised binding silently; report mismatch for review. | New target/name change, blank/long names and edited destination. |
| Task material-link version | material_links[].material -> materials[].version | Suggest the recorded version as a starting value, not proof of the version used at this task. Confirm. | Keep a confirmed historical used-version unchanged when current master version changes. | Old task/new template, blank version, conflicting copies. |
| New recipient handling details | current terms purpose/readers/storage/retention/restrictions/help/alternatives | Offer a separate proposed copy only where genuinely the same; Brad reviews every detail. No acceptance/proposed-use Yes carried over. | Recipient-specific readers/storage/limits take precedence; display differences. | Different recipient purpose, keeping period and restrictions; no silent widening. |
| Shared business heading | eligible record.context['business.name'] when no respondent answer | Read-only background, explicitly labelled source version; do not write it into the respondent answer. | Withdraw when sharing changes. A conflicting respondent name is visible for review. | Source revoked/blank/declined; different respondent answer; ordinary and shared views. |
| Workflow/person/tool/material references | Existing stable IDs in the current permitted record | Reuse linked records directly; avoid retyping labels. Human selection establishes a reference, never access. | Renaming updates display; changed/missing reference prompts review without erasure. | Handover-only and continuation-only people; out-of-scope workflows; same-name distinct entries. |
| Instruction collection sources | catalog people/workflows/materials candidate records | Present a short readable sourced summary instead of asking a beginner to reuse raw JSON. A derived summary needs checking. | Keep original source and user-edited summary separately; changed source marks stale. | Long record, internal IDs, multiple candidates, restricted source and braces/markup. |

## Conditional-question rules

Retain hidden answers privately and show a short notice when an earlier answer is inactive. Exclude it from new outputs and shared context. If the parent becomes relevant again, show the retained answer as needing confirmation rather than silently asserting freshness. The current output filtering largely does this; F03 shows the assignment exception.

| Destination | Parent/source | Show when | Hidden policy and extra checks |
| --- | --- | --- | --- |
'''
for f in F:
 if f.get('when'):
  w=f['when'];reuse+=f"| {f['id']} | answers['{w['id']}'] | state answered and value includes {', '.join(w['values'])}; business.areas whole-business expands to all recorded areas | Preserve original; exclude from new output/context while inactive; show retained wording for review when restored. All states/match/nonmatch tested in CONDITIONAL_CHECKS.json. |\n"
reuse+='''| Software connected/automatic/incoming detail | Same tool connected_ai / automatic_ai / incoming_ai | Explicit Yes | Keep original detail; permitted outputs already clear inactive copies. Do not imply every business tool is an AI tool. |
| Subtask completion/combination | Same task's child references/completion_rule | Children exist; show combination only when explicitly selected | Retain old wording in history; explain why no longer applied. Never infer completion. |
| Join detail | Incoming connections, join_rule/join_required | Multiple incoming connections or an existing recorded join | Preserve uncertain joins; never infer All or Any from layout. |
| Connection destination | Connection kind | Not finished or unknown | Preserve earlier destination in history with explicit review. Changing workflow must invalidate incompatible task, F10. |
| AI/automation safeguards | Improvement type | AI or automation | Keep earlier safeguards available as background. Decide and test output treatment before changing the current behaviour; not tested exhaustively here. |
| Follow-up AI experience/use questions | ai.personal / ai.business plus the question's actual purpose | Relevant reported experience/use, or explicit request to explain | Proposal only. No experience does not make questions about future help irrelevant. Preserve earlier answers and offer topic access. |
| Existing account selection | Selected tool.accounts | Tool has accounts | Ask to select an existing account; only show missing-account questions when necessary. Never default to the first account. |
| Extra authority/permission questions | Selected use, target and actual recorded authority | Genuine gap or changed handling/target requires clarification | These are purposeful gates. No prefilling or automatic Yes. Keep discovery review distinct from permission to change. |

## Field-by-field disposition

The following covers every schema ID. **Reopen** means reuse its own saved answer exactly, with the shared state/freshness/override rules above. It does not mean fill an empty answer from guesswork. **Missing** means ask the actual question when relevant. All proposals inherit the baseline tests; rows below add exact candidate sources where a meaningful overlap exists.

| Destination | Source and proposed action | Class / confirmation |
| --- | --- | --- |
'''
manual={'CE-Q01-05':('people[].name/role','Derived role list; confirm, do not assume worker count'), 'CE-Q03-02':('selected tools[].business_use','Derived suggestion for an explicitly selected tool; confirm'), 'CE-Q03-03':('selected tools[].accounts[].use','Selected account only; confirm actual account'), 'CE-Q03-04':('selected tools[].accounts[].controller','Meaning may differ from settings manager; confirm'), 'CE-Q03-05':('selected tools[].accounts[].users','Selected account only; confirm users'), 'CE-Q08-02':('selected materials[].name','Selected material name; confirm actual document'), 'CE-Q08-03':('selected materials[].kind and linked purpose','Derived suggestion only; confirm'), 'CE-Q08-15':('selected materials[].version/location','Candidate current-copy location; confirm meaning and freshness')}
# Remove any candidate whose label does not support that precise meaning. Avoid invented index mappings.
manual={k:v for k,v in manual.items() if k in {f['id'] for f in F} and ((k=='CE-Q01-05') or (k.startswith('CE-Q03-') and any(x in next(f['label'].lower() for f in F if f['id']==k) for x in ['tool','account','use'])))}
for f in F:
 id=f['id'];own=f"answers['{id}']"
 if id.startswith('consent.'):
  action='Display own recorded choice/version; ask a fresh explicit choice where current handling requires it. Never prefill from another source.';kind='Protected permission or limit; no inferred confirmation'
 elif f.get('legacy_hidden'):
  action='Preserve '+own+' in history; never use as a substitute for current location questions.';kind='Historical only'
 elif f.get('reuse_of'):
  action=f"Current mapping: answers['{f['reuse_of']}']; managed UI reopens it. Propose a permitted read-only source/link for assigned roles, then explicit replacement only after checking meaning/scope and differing old {own}.";kind='Direct candidate; confirm conflict/scope before canonical mapping'
 elif id in ['business.name','business.work','business.base','business.service_areas']:
  action='Reopen '+own+' exactly; ask if missing. Base and service area are separate facts.';kind='Own saved answer; no geographic inference'
 elif id in manual:
  action='Reopen '+own+'. Optional candidate: '+manual[id][0]+'.';kind=manual[id][1]
 elif id=='people.roles':action='Reopen '+own+'; optional readable people[].name/role list as described above.';kind='Derived suggestion; confirm completeness'
 elif id=='tools.overview':action='Reopen '+own+'; optional tools[].name/accounts[].label list as described above.';kind='Derived suggestion; confirm completeness'
 elif id.startswith('staff.'):
  action='Reopen this respondent’s '+own+'; do not infer identity, role or experience from the managed owner.';kind='Missing if not answered; respondent confirms'
 else:
  action='Reopen '+own+'; ask only if relevant and genuinely missing. No sufficiently precise alternative source established in this review.';kind='Own saved answer / genuine missing answer'
 reuse+=f'| {id} | {action} | {kind} |\n'
reuse+='''
## Approval and maintenance

Recommend the three correctness fixes in FIRST_IMPROVEMENT_GROUP.md first. This reuse/structure proposal is a later review, not permission to rebuild. Preserve accepted wording and differing answers. The smallest maintainable approach is one explicit source/visibility mapping and a shared reference collector inside the current application. No framework or new dependency is justified by this review. Cost: mappings must be checked when a question, role scope or output changes. Benefit: less double entry with a visible explanation of where each suggestion came from; time saved has not been measured.
'''
(P/'REUSE_AND_CONDITIONS.md').write_text(reuse)
print('Coverage, control inventory and field-by-field reuse proposal written.')

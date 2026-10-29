from pathlib import Path
import re,json,hashlib,os
root=Path.cwd();out=root/'00_Governance/Sessions/Checkpoints/2026-10-10-084-LIVE_CHECKS'
paths=['00_Governance/PROJECT_MANIFEST.md','04_Memory_and_Knowledge/PROJECT_CONTEXT.md','00_Governance/NEXT_SESSION_MANIFEST.md','00_Governance/NEXT_SESSION.md']
old={p:(root/p).read_text() for p in paths}
assert '**Version:** 1.77 REVIEW' in old[paths[0]],'Manifest changed; stop and rebase edits'
assert 'Version: 0.78.' in old[paths[1]],'Context changed; stop and rebase edits'
assert '| D90 |' not in old[paths[0]],'Decision collision'
for p,s in old.items():
 q=out/'pre-closeout'/p;q.parent.mkdir(parents=True,exist_ok=True);q.write_text(s)
check='00_Governance/Sessions/Checkpoints/2026-10-10-084_ENVIRONMENT_DOCUMENT_TEST.md'
prompt='00_Governance/Sessions/Prompts/2026-10-10-084_CE-R084-LIVE.md'
base='00_Governance/Sessions/Checkpoints/2026-10-10-084-LIVE_CHECKS'
font='00_Governance/Sessions/Prompts/2026-10-10-84_CE-R084-TYPE500.md'
brief='''**Completed, CE-S084-LIVE:** Two new fictional five-document packs drafted in the current Codex environment and passed through existing local validation/rendering. Case A preserves all 225 full-mock answers, 74 repeated fields and three practice sources. Case B has three library volunteers, different tools, no reported AI account and an event-notice task. Packs Draft; assessment v0.1 Review in `Sessions/Checkpoints/2026-10-10-084-LIVE_CHECKS/ASSESSMENT.md`.

**Current/next:** Brad reviews the generated packs and assessment, then agrees content changes for a client-ready candidate. Current-environment content test complete. CE-005-PACK-001 automatic OpenAI API stage remains BLOCKED; no form/HTTP/provider end-to-end generation established. Do not request an API key just for content review.

**Findings/checks:** 63 entries self-reviewed against sources; no material invented fact, unsupported approval, conflicting task instruction or case carry-over found. Garden arithmetic/estimate basis retained; no library timing invented. Both guides include working background/practice-source links. Shorten guides/labels, improve direct source navigation and split one mixed library label before later readiness checks. Existing structural checks pass; all 12 HTML files checked at 1360/390 px without overflow/page errors/external browser requests; four screenshots manually inspected. Print/page count, participant, independent/blind/repeat generation and real controls unverified.

**Authority/limits:** Current request plus question about using this environment supported the disclosed chat-generation/local-rendering route, recorded in D90. No new API charge/connection, fabricated notes/API confirmation, real client data, settings/installations, agents, publication or commit/push. Exact chat runtime/per-pack usage not exposed. This is a plan change, not API-spending or master/client-use approval. Tool/original sources unchanged; earlier CE-S082 findings remain historical evidence.

**Separate work:** Typography chat completed CE-S084-TYPE500 review and left shared indexing pending. Read `Sessions/Prompts/2026-10-10-84_CE-R084-TYPE500.md` and CE-S081-FONT/CE-S083-OUTFIT/CE-S084-TYPE500 pending notes before using old font questions. No font/website decision or change here. D87 BOOST handling, monthly/document-style and deferred competency gates preserved.
'''
m=old[paths[0]].replace('**Version:** 1.77 REVIEW','**Version:** 1.78 REVIEW',1)
m=re.sub(r'^\*\*Status:\*\*.*$', '**Status:** REVIEW - two Codex-environment fictional packs and assessment ready for review; automatic OpenAI API stage remains BLOCKED. Other approvals preserved',m,count=1,flags=re.M)
routing='''- Current CE-005-PACK-001/D89/D90/CE-R084-LIVE: two fictional packs newly drafted in Codex and locally checked. Read header/2.1/D89/D90/task/Q17/7.1 and `Sessions/Checkpoints/2026-10-10-084-LIVE_CHECKS/ASSESSMENT.md`.
- One next task: Brad reviews the generated Draft packs and agrees content changes. API/form end-to-end generation remains incomplete; no separate API key is needed for this content review. Self-review and valid sources do not prove independent reliability.
- Separate font route: CE-S084-TYPE500 prompt and CE-S081-FONT/083-OUTFIT/084-TYPE500 pending notes. Shared typography reconciliation pending; do not apply obsolete companion/purchase questions. D87/BOOST, monthly/document-style and deferred competency gates preserved. No automatic continuation.
'''
m=re.sub(r'- Current CE-005-PACK-001/D89/CE-R082:.*?- Check relevant existing approvals',routing+'- Check relevant existing approvals',m,count=1,flags=re.S)
m=re.sub(r'(### 2\.1 Current task and approval briefing\n\n).*?(?=### 2\.2)',lambda x:x.group(1)+brief+'\n',m,count=1,flags=re.S)
decision='''| D90 | Complete fictional document content test in current Codex environment and assess outputs | USER-REQUESTED test; environment route used after clarification, 2026-10-10; outputs Draft, assessment Review | Exact request/clarification and route disclosure: CE-S084-LIVE checkpoint. Brad requested completion/assessment and conflict avoidance, then asked “is it not possible to run it through this environment?” Assistant disclosed chat drafting plus existing local validation/rendering, with automatic API route untested, and proceeded. Two packs drafted; 63 entries self-reviewed. Does not select/authorise API model, spending, credential acquisition, settings/integration, real client use or master adoption. No original notes/processing permission fabricated. D89/API stage remains incomplete; one next task is content review. Separate typography records and D87 preserved. |

'''
m=m.replace('## 4. Ordered build tasks',decision+'## 4. Ordered build tasks',1)
m=re.sub(r'^\| CE-005-PACK-001 \|.*$', '| CE-005-PACK-001 | Local tool `08_Workflows_and_Prompts/Discovery_Pack_Tool/`; tool/outputs Draft; CE-S084-LIVE assessment Review | BLOCKED | D89/D90: two new Codex-environment packs generated and locally validated/rendered, ready for Brad’s content review. One next task: review packs/assessment and agree client-ready content changes. Automatic form/HTTP/API stage remains incomplete and separately gated for connection/model/spend, supported input and named confirmation. No real use or master adoption. |',m,count=1,flags=re.M)
m=re.sub(r'^\| Q17 \|.*$', '| Q17 | Discovery-pack content review and separate automatic-generation route | Brad | CE-S084-LIVE/D90: review two generated Draft packs and assessment, then agree content changes. Current environment can draft/review without a separate API key; no automatic chat integration established. API/form route still needs scoped connection/model/spending/secret supply, supported input and named confirmation if selected later. No real use or adoption. |',m,count=1,flags=re.M)
# Preserve Q14 and add current task-owned routes without adjudicating another chat's approvals.
m=re.sub(r'^(\| Q14 \|.*?) \|$',lambda x:x.group(1)+' Later task-owned CE-S081-FONT/CE-S083-OUTFIT/CE-S084-TYPE500 pending records must be read before relying on this older question set; shared font reconciliation remains pending. |',m,count=1,flags=re.M)
latest='''### 7.1 Latest close-out | CE-S084-LIVE / CE-R084-LIVE

**Date/outcome:** 10 October 2026. Two current-Codex-environment fictional packs Draft; content assessment v0.1 Review. Automatic API route not run.
**Completed/current/blocked/next:** Environment content test complete. One next task: Brad reviews packs and agrees content changes. CE-005-PACK-001 API/form stage remains BLOCKED, not counted as complete by this route change.
**Changed files:** New unique CE-S084-LIVE checks folder: two packs/inputs/worksheets, six HTML/five text files per pack, two ZIPs, index, assessment, rules, scripts, checks, screenshots and preservation records; checkpoint/prompt/index/pointer; manifest v1.78/context v0.79. Existing tool/source/typography/website unchanged.
**Checks:** 225/225 exact original answers, 74 repeat fields, three practice refs; 63 entry self-review; structural/negative/source-anchor checks; arithmetic/case difference; 24 Chrome page-width checks and basic guide keyboard/source links. Four screenshots manually inspected. 48 original/tool files unchanged at scoped check; 129 separate font/website files fingerprinted before close-out. Final results: `Sessions/Checkpoints/2026-10-10-084-LIVE_CHECKS/CLOSEOUT_VERIFICATION.json`.
**Limits:** No automatic API/form route, independent/blind/repeat generation, print/page-count or participant check; no exact chat model/usage/cost evidence. No paid API calls, real data, settings/installations, agents, publication, commit/push or backup claim. Earlier core-test passes historical; implementation unchanged. Font shared reconciliation remains pending and separately linked.
**Checkpoint:** `Sessions/Checkpoints/2026-10-10-084_ENVIRONMENT_DOCUMENT_TEST.md`.
**Full prompt:** `Sessions/Prompts/2026-10-10-084_CE-R084-LIVE.md`.
**Review index:** `Sessions/Checkpoints/2026-10-10-084-LIVE_CHECKS/START_HERE.html`.
**Recommended next-session model:** gpt-6.1-sol.
**Reasoning level:** high.
**Reason:** Review the generated packs against their sources and settle content changes without confusing fictional evidence with operational approval.
**Model evidence:** Current tool metadata; recommendation only, no switch.

'''
m=m.replace('### 7.1 Latest close-out | CE-S082 / CE-R082','### 7.1n Preserved previous close-out | CE-S082 / CE-R082',1)
m=m.replace('## 7. Session close-out and audit pointers\n\n','## 7. Session close-out and audit pointers\n\n'+latest,1)
c=old[paths[1]].replace('Version: 0.78.','Version: 0.79.',1)
context='''CE-S084-LIVE/D90: two new fictional packs drafted in the current Codex environment, then passed directly through existing local document validation/rendering. Read manifest header/2.1/D89/D90/CE-005-PACK-001/Q17/7.1 and `00_Governance/Sessions/Checkpoints/2026-10-10-084-LIVE_CHECKS/ASSESSMENT.md`. Full prompt: `00_Governance/Sessions/Prompts/2026-10-10-084_CE-R084-LIVE.md`. Open START_HERE.html in that checks folder for both packs.

One next task: Brad reviews the generated Draft packs and agrees content changes. All 225 garden mock answers preserved, with 74 repeat fields and three practice references. Different library case: three volunteers, different tools, no reported AI account. 63 entries self-reviewed, no material source/task conflict found. Structural, source-link, arithmetic/difference and 24 Chrome page-width checks pass; four screenshots manually inspected. Shorter guides/direct source navigation and one mixed label need review. Participant/one-page-print/independent/repeat reliability unverified.

Current-environment content test complete; original automatic OpenAI API/form stage remains BLOCKED. No API key needed for document review. No fake notes/processing confirmation, provider response, exact runtime model/usage or cost claim. Full-form importer unchanged. Real use/master adoption, API connection/model/spending/secret/input/named-confirmation and any integration remain separate gates. Sources/tool unchanged; earlier CE-S082 findings remain historical evidence.

Separate typography route: `00_Governance/Sessions/Prompts/2026-10-10-84_CE-R084-TYPE500.md` and pending notes in CE-S081-FONT/CE-S083-OUTFIT/CE-S084-TYPE500. Shared font reconciliation pending; read newer evidence before asking older companion/purchase questions. Typography/website untouched here. D87/BOOST, monthly/document-style and deferred competency gates preserved. No agents, real data, new API charges, settings/installations, external actions, commit/push or backup claim.

'''
c=re.sub(r'(### Read for the current task\n\n).*?(?=### Historical files)',lambda x:x.group(1)+context,c,count=1,flags=re.S)
c=c.replace('| Continue connection review and real fictional generation checks; not approved real client use |','| Two Codex-environment packs assessed under D90; content review next. Automatic API route incomplete; not approved real client use |')
entry=f'\n| CE-R084-LIVE / CE-S084-LIVE | 2026-10-10 | Two new fictional packs generated in Codex and locally assessed; content review next. Automatic API route remains incomplete; concurrent font files preserved and separately routed | `{prompt}` | `{check}` | Resume Clarity Engine from 00_Governance/NEXT_SESSION.md. |\n'
idx=old[paths[2]]+entry
pointer=f'''# Next session

Updated: 10 October 2026, Pacific/Auckland. Latest: CE-R084-LIVE / CE-S084-LIVE. Manifest v1.78; context v0.79.

**Completed:** Two new fictional packs generated in the current Codex environment, then checked/rendered with existing tool functions. Five documents plus background each; text copies and ZIPs. All content Draft; assessment v0.1 Review.
**One next task:** Brad reviews the generated packs and assessment, then agrees content changes for a client-ready candidate. Current-environment content test complete. **Automatic form/HTTP/OpenAI API generation remains incomplete**, separately gated; no API key needed for this review.
**Read:** AGENTS; manifest header/2.1/D89/D90/CE-005-PACK-001/Q17/7.1; context startup; outputs/prompt below.
- Review both packs: {base}/START_HERE.html.
- Assessment: {base}/ASSESSMENT.md.
- Source/route limits: {base}/INPUT_ROUTE.md and CLAIM_REVIEW.json.
- Full prompt: {prompt}.
- Checkpoint: {check}.
- Final verification: {base}/CLOSEOUT_VERIFICATION.json.

**Findings:** All 225 garden answers exact, including 74 repeat fields, plus three invented practice references. Library case has three volunteers/different tools/no reported AI account. All 63 entries self-reviewed; no material unsupported fact/approval, conflicting task or case carry-over found. Garden estimate arithmetic correct; library savings not invented. Practice sources/link present. Shorten guides/labels, improve direct source navigation and split one mixed Unknown/Proposal paragraph. Print/page count and participant usability unverified.

**Checks:** Both packs pass existing structural checks and negative controls; working source anchors; 24 Chrome page-width checks at 1360/390 px with no overflow/page errors/external browser request; basic guide keyboard/source-link check; four screenshots manually inspected. Self-review by generating assistant with expected outcomes visible, not independent/blind/repeat reliability evidence. Tool unchanged; earlier 12 core tests not rerun.

**Authority/gates:** Brad requested fictional testing/assessment and asked about this environment; assistant disclosed chat drafting/local validation-rendering with API route untested (D90). No fake notes/API confirmation, key/credential acquisition, model selection/new API charge, settings/installations, agents, real client use, external action, publication or commit/push. Exact chat runtime/per-pack usage not exposed; no zero-cost claim. API route still needs separate scope and supported input/named confirmation if selected. Master/client adoption separate.

**Other chat preserved:** Typography work is in CE-S084-TYPE500; current separate font prompt: {font}. Read CE-S081-FONT/CE-S083-OUTFIT/CE-S084-TYPE500 pending notes before old companion/PP Frama questions. Shared typography reconciliation still pending; no font/website edit or choice here. D87/BOOST handling, monthly/document-style and deferred competency tasks remain separate.

Recommended next-session model: gpt-6.1-sol.
Reasoning level: high.
Reason: Review the generated packs against their sources and settle content changes without confusing fictional evidence with operational approval.
Exact name/level supported by current tool metadata. Recommendation only; no switch.

Resume Clarity Engine from 00_Governance/NEXT_SESSION.md.
'''
new=dict(zip(paths,[m,c,idx,pointer]))
assert '### 7.1n Preserved previous close-out | CE-S082 / CE-R082' in m
assert m.count('| D90 |')==1 and m.count('| Q17 |')==1
# Compare before any shared write; stop rather than overwrite a concurrent change.
for p,s in old.items():assert (root/p).read_text()==s,'Concurrent change: '+p
for p,s in new.items():
 assert (root/p).read_text()==old[p],'Concurrent change at write: '+p
 temp=root/(p+'.CE-S084-LIVE.tmp');temp.write_text(s);os.replace(temp,root/p)
for p,s in new.items():assert (root/p).read_text()==s
print(json.dumps({'updated':paths,'manifest':'1.78','context':'0.79','next':'Review generated packs; agree content changes','typography':'task-owned files untouched; pending records linked only'}))

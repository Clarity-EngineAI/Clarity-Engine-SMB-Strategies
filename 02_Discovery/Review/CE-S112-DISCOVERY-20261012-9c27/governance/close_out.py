from pathlib import Path
import datetime
import hashlib
import json
import os
import re

root = Path(__file__).resolve().parents[4]
area = Path(__file__).resolve().parent.parent
rel = area.relative_to(root).as_posix()
tid = 'CE-S112-DISCOVERY-20261012-9c27'
rid = 'CE-R112-DISCOVERY-9c27'
checkpoint = '00_Governance/Sessions/Checkpoints/2026-10-12-112-9c27_DISCOVERY_STRATEGY.md'
prompt = '00_Governance/Sessions/Prompts/2026-10-12-112-9c27_CE-R112-DISCOVERY.md'
paths = [root / p for p in ['00_Governance/PROJECT_MANIFEST.md', '00_Governance/NEXT_SESSION.md', '00_Governance/NEXT_SESSION_MANIFEST.md', '04_Memory_and_Knowledge/PROJECT_CONTEXT.md']]
lock = root / '00_Governance/.WRITE_LOCK'
token = tid + '-' + str(os.getpid())
now = datetime.datetime.now(datetime.timezone.utc)
lockdata = {'owner': token, 'createdUTC': now.isoformat(), 'expiresUTC': (now + datetime.timedelta(seconds=120)).isoformat(), 'scope': [str(p.relative_to(root)) for p in paths]}
fd = os.open(lock, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
with os.fdopen(fd, 'w') as f:
    json.dump(lockdata, f, indent=2)
log = {'lock': lockdata, 'writes': [], 'status': 'INCOMPLETE'}
digest = lambda b: hashlib.sha256(b).hexdigest()
try:
    before = {p: p.read_bytes() for p in paths}
    text = {p: b.decode() for p, b in before.items()}
    m = text[paths[0]]
    assert tid not in m, 'Session already recorded; do not duplicate.'
    oldver = re.search(r'\*\*Version:\*\* (\d+\.\d+)', m)[1]
    a, b = map(int, oldver.split('.'))
    version = f'{a}.{b + 1:02}'
    oldcontext = re.search(r'Version: (\d+\.\d+)', text[paths[3]])[1]
    a, b = map(int, oldcontext.split('.'))
    context = f'{a}.{b + 1:02}'
    decision = 'D' + str(max(map(int, re.findall(r'\| D(\d+) \|', m))) + 1)
    model = 'Recommended next-session model: gpt-6.1-sol.\nReasoning level: high.\nReason: Resolve the strategy review and map conditional questions to evidence and document requirements across both versions.'
    summary = f'''**Completed, {tid} / {decision}:** Initial reusable discovery strategy and diagram saved. Two versions share one structure; three parts support early planning, selected workflow detail and route confirmation. Includes conditional logic, team/staff privacy, output/evidence requirements and a proposed three-session planning sequence. CE-DISCOVERY-112 v1.0 Review.

**Current/next:** One next task: Brad reviews `{rel}/STRATEGY_REVIEW.md` and records acceptance or corrections to the structure, Part 1 boundaries and initial outputs. No blocker to review. Detailed blueprint follows review; no form or generation build is authorised. Current request changes planning scope without accepting S111 or adopting BOOST as a master.

**Checks/limits:** Saved-file readback, local links, editorial consistency and 1,027 scoped protected fingerprints pass. No complete field migration audit, participant trial, form/report implementation, browser/rendered-diagram check or actual handling/account verification. Initial output set is a recommendation; optional preference question has no recorded reply. No agents, external processing/distribution, connection, installation, settings, automation, spending or Git mutation.

Strategy: `{rel}/STRATEGY_REVIEW.md`. Design basis/authority/checks: `{rel}/Background/`. Checkpoint: `{checkpoint}`. Full prompt: `{prompt}`.

{model}
'''
    route = f'Current reusable discovery strategy route: header/2.1/{decision}/CE-DISCOVERY-112/7.1; `{rel}/STRATEGY_REVIEW.md`. Brad reviews the two versions, three parts and initial outputs before the detailed blueprint. Planning only; no form/report generation build or master adoption. Earlier BOOST and independent gates remain preserved.\n\n'
    m = m.replace(f'**Version:** {oldver} REVIEW', f'**Version:** {version} REVIEW', 1)
    m = re.sub(r'^\*\*Status:\*\*.*$', '**Status:** REVIEW - reusable solo/team discovery strategy complete; Brad strategy review next; no form or automation build; prior gates preserved', m, count=1, flags=re.M)
    m = m.replace('## Read for current task\n\n', '## Read for current task\n\n' + route, 1)
    m = m.replace('### 2.1 Current task and approval briefing\n\n', '### 2.1 Current task and approval briefing\n\n' + summary + '\n### Preserved S111 BOOST proposal briefing\n\n', 1)
    row = f'| {decision} | Plan reusable solo/team discovery, segmentation, conditional logic and future template generation | AUTHORISED planning by Brad, 2026-10-12; outputs REVIEW | Direct request at `{rel}/Background/REQUEST.md` explicitly says plan before building and keep initial explanation concise with a diagram across 1-3 sessions. Initial strategy complete; no implementation, prior proposal acceptance, client processing or master adoption. Earlier automation deferral is expanded for design discussion only. |\n\n'
    m = m.replace('## 4. Ordered build tasks', row + '## 4. Ordered build tasks', 1)
    task = f'| CE-DISCOVERY-112 | Reusable solo/team discovery strategy and diagram; `{rel}/STRATEGY_REVIEW.md` | 02_Discovery/Review | {decision}; S108/S111/reusable staff sources and approved baseline | REVIEW | Brad reviews structure, Part 1 boundaries and initial outputs next; detailed blueprint follows review; build authority separate. |\n'
    marker = '| CE-BOOST-GROWTH-111 |'
    assert marker in m
    m = m.replace(marker, task + marker, 1)
    question = '| Q-DISCOVERY-112 | Discovery output priority, format and conditional blueprint | Brad | Recommended first outputs: business summary, priorities report and staged setup plan, feeding the retained D04 package. Preference unanswered at close-out. Exact format/platform, specialist module ownership and measured burden remain blueprint questions. Part 1 supports bounded planning, not final configuration/readiness. |\n\n'
    m = m.replace('## 7. Session close-out and audit pointers', question + '## 7. Session close-out and audit pointers', 1)
    oldheading = '### 7.1 Latest close-out |'
    assert oldheading in m
    m = m.replace(oldheading, f'### 7.1 Latest close-out | {tid} / {rid}\n\nManifest v{version} Review; context v{context}. Date 12 October 2026, Pacific/Auckland.\n\n{summary}\nChanged files: isolated strategy/background/checks/governance record, unique checkpoint/prompt, shared manifest/context/pointer/index. Older forms, proposals, templates and decisions preserved.\n\n### Preserved previous close-out |', 1)
    pointer = f'# Next session\n\nUpdated: 12 October 2026, Pacific/Auckland. {tid} / {rid}. Manifest v{version}; context v{context}.\n\n{summary}\nResume Clarity Engine from 00_Governance/NEXT_SESSION.md.\n\n## Preserved independent session pointers\n\nEarlier BOOST reviews and other decisions keep their separate gates. This planning request does not accept or rebuild them.\n\n' + text[paths[1]]
    index = text[paths[2]] + f'\n\n## {tid} / {rid} | 12 October 2026 | Reusable solo and team discovery strategy\n\n- Manifest v{version} Review; context v{context}; {decision}; CE-DISCOVERY-112 REVIEW.\n- Checkpoint: `{checkpoint}`.\n- Full prompt: `{prompt}`.\n- Strategy: `{rel}/STRATEGY_REVIEW.md`.\n- Next task: Brad reviews structure, Part 1 boundaries and initial outputs. No build authority.\n- Snippet: Resume Clarity Engine from 00_Governance/NEXT_SESSION.md. Review the S112 reusable discovery strategy before expanding the question and output blueprint.\n- {model.replace(chr(10), chr(10) + "- ")}\n'
    ctx = text[paths[3]].replace(f'Version: {oldcontext}.', f'Version: {context}.', 1)
    ctx = ctx.replace('### Read for the current task\n\n', '### Read for the current task\n\n' + route + f'Checkpoint: `{checkpoint}`. Full prompt: `{prompt}`. Initial strategy only. Supporting record: `{rel}/Background/DESIGN_BASIS_REVIEW.md`; checks/authority alongside. Detailed question mapping remains future work.\n\n', 1)
    out = {paths[0]: m, paths[1]: pointer, paths[2]: index, paths[3]: ctx}
    checks = json.loads((area / 'Background/CHECKS.json').read_text())
    cp = f'''# Clarity Engine reusable discovery strategy checkpoint

Date: 12 October 2026, Pacific/Auckland. Session {tid}. Restart {rid}. Manifest v{version} Review; context v{context}; {decision}. Asset CE-DISCOVERY-112 v1.0 Review. Approval authority Brad Friis; strategy acceptance NOT CONFIRMED.

{summary}
## Scope and evidence

Direct request authorises initial planning and concise explanation/diagram, explicitly before building. Two audience versions share one core, with early outputs after Part 1 and relevant detail/confirmation later. Future automatic report/template generation is now an explicit design objective, superseding S111's design deferral only for discussion. No previous acceptance, implementation or operational authority follows.

Sources: root instructions, current manifest/context/pointer routes; S108 schema overview and selected fields; S111 proposal/questions/linked record model/design record and sample-report excerpts; existing reusable staff question source; approved CE-004 discovery/security baseline passages. Source reading scope and recovered truncations recorded in Background/DESIGN_BASIS_REVIEW.md. No memory-derived facts or actual private client records used.

Checks: {json.dumps(checks['checks'], ensure_ascii=False)}. Diagram source inspected; no rendered diagram or interface check. Future forms, exports, report pipeline, migration, participant burden and actual account/handling controls remain untested. Protected sources preserved. Governance uses bounded exclusive lock, comparison and readback; this is not an absolute concurrency guarantee or backup.

Changed files: all new files in `{rel}/`, this unique checkpoint, full prompt and the four shared records named in governance/LOCK_AND_READBACK.json. Status: all strategy assets Review; no master adoption. Earlier decisions/gates unchanged.

One next task: Brad reviews strategy structure, early-output limits and output priority. Optional preference question unanswered at close-out. Exact document format/platform, specialist extensions and measured burden remain future blueprint questions; no blocker to strategy review.

{model}

Resume Clarity Engine from 00_Governance/NEXT_SESSION.md.
'''
    pr = f'''# Resume Clarity Engine discovery strategy review

Manifest version: {version} Review. Context version: {context}. Task ID/status: CE-DISCOVERY-112 REVIEW. Session {tid}; restart {rid}; authority record {decision}.

Objective: review the initial strategy for reusable solo and team discovery, three-part collection, relevant conditional logic and future automatic reports/plans in presentation templates. Keep the chat concise and retain detail in linked files.

Sources: first read `00_Governance/NEXT_SESSION.md`, manifest header/current route/2.1/{decision}/CE-DISCOVERY-112/7.1, context startup routing, then `{rel}/STRATEGY_REVIEW.md` and Background/DESIGN_BASIS_REVIEW.md, REQUEST.md and CHECKS.json. Use the background's source routes for S108/S111, reusable staff questions and approved CE-004 baselines. Do not load unrelated historical chat dumps or all archived pointers.

Approvals: current direct request permits planning only and says not to start building. Strategy acceptance NOT CONFIRMED. D04 package direction and D05 assessment specification retained within recorded limits. Earlier BOOST/master/handling/platform/implementation/API/P2-P7/distribution gates remain independent. No delegation authority.

Questions/blockers: no blocker to review. Confirm/amend structure, Part 1 limits and first outputs; recommended first outputs are business summary, priorities report and staged setup plan. Optional preference question unanswered at prior close-out. Format/platform, specialist extension responsibility and measured burden await blueprint design. Do not treat silence as acceptance.

Constraints: one main task, planning before build; plain beginner NZ English, no em dashes/emojis; minimal front-facing copy; keep internal metadata separate; preserve forms, old answers, labels, permissions and evidence; reusable placeholders and client/master boundary; no new framework, connections, installation, account/settings/permission changes, spending, external processing/distribution, Git mutation or unrequested subagents.

Output/location: record Brad's review or specific corrections in a unique revision under `02_Discovery/Review/`; preserve S112 v1.0. After review authorises further planning, the proposed Session 2 is one question/output blueprint mapping core/solo/team/conditional/later/internal/archive, specifying Part 1 and document minimum fields. Session 3 would walk through contrasting cases and finalise build/test requirements. Neither stage implies form or automation implementation authority.

Checks: reread actual state before writes; keep each question tied to a decision/check/output; preserve DIS01-DIS10 and S01-S10/R01-R08 coverage and stage-dependent controls; differentiate early planning from final configuration and verified readiness; keep reported/observed/unresolved evidence and permission separate; staff access restrictions and contradictions survive generation; check paths, source preservation and saved readback. No prior test validates an unbuilt form. Later participant/rendering/migration/generation tests require the applicable authorised scope.

Next action: Brad reviews STRATEGY_REVIEW.md and records acceptance or corrections. Pending review means do not begin dependent blueprint/build automatically.

Approval gate: strategy review before detailed blueprint; exact implementation scope separately before forms/report generation; actual client handling, external AI processing, sending, system changes and master adoption retain their own gates.

{model}

Resume Clarity Engine from 00_Governance/NEXT_SESSION.md.
'''
    for name, content in [(checkpoint, cp), (prompt, pr)]:
        p = root / name
        with p.open('x') as f:
            f.write(content)
        assert p.read_text() == content
    for p, data in before.items():
        dest = area / 'governance/pre-write' / p.relative_to(root)
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_bytes(data)
    assert all(p.read_bytes() == b for p, b in before.items()), 'Shared source changed before writes.'
    for p, content in out.items():
        assert p.read_bytes() == before[p], 'Concurrent change: ' + str(p)
        temporary = p.with_name(p.name + '.' + token + '.tmp')
        temporary.write_text(content)
        assert p.read_bytes() == before[p], 'Concurrent change during temporary write.'
        os.replace(temporary, p)
        assert p.read_text() == content
        log['writes'].append({'path': str(p.relative_to(root)), 'beforeSHA256': digest(before[p]), 'afterSHA256': digest(p.read_bytes()), 'readback': True})
    for target in [checkpoint, prompt, rel + '/STRATEGY_REVIEW.md', rel + '/Background/DESIGN_BASIS_REVIEW.md']:
        assert (root / target).exists()
    assert all(checkpoint in out[p] and prompt in out[p] for p in paths)
    log.update(status='COMPLETE', manifestVersion=version, contextVersion=context, decision=decision, pathsVerified=True, checkpoint=checkpoint, prompt=prompt)
finally:
    if lock.exists() and json.loads(lock.read_text()).get('owner') == token:
        lock.unlink()
        log['ownerLockRemoved'] = True
    (area / 'governance/LOCK_AND_READBACK.json').write_text(json.dumps(log, indent=2) + '\n')
print(json.dumps({k: log.get(k) for k in ['status', 'manifestVersion', 'contextVersion', 'decision', 'pathsVerified', 'ownerLockRemoved']}, indent=2))

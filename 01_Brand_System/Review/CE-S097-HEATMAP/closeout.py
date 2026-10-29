from pathlib import Path
import hashlib,json,re,shutil
root=Path.cwd(); rev=root/'01_Brand_System/Review/CE-S097-HEATMAP'
manifest=root/'00_Governance/PROJECT_MANIFEST.md';context=root/'04_Memory_and_Knowledge/PROJECT_CONTEXT.md';pointer=root/'00_Governance/NEXT_SESSION.md';index=root/'00_Governance/NEXT_SESSION_MANIFEST.md'
paths=[manifest,context,pointer,index]; source={p:p.read_text() for p in paths};fingerprints={str(p.relative_to(root)):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths}
assert '**Version:** 1.95 REVIEW' in source[manifest], 'Governance changed: reread before reconciliation'
assert 'Version: 0.96.' in source[context], 'Context changed: reread before reconciliation'
assert '| D107 |' not in source[manifest]
for p in paths:
 target=rev/'pre-closeout'/p.relative_to(root);target.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(p,target)
checkpoint='00_Governance/Sessions/Checkpoints/2026-10-12-097_HOMEPAGE_VISUAL_STORY.md'
prompt='00_Governance/Sessions/Prompts/2026-10-12-097_CE-R097-HEATMAP.md'
report='01_Brand_System/Review/CE-S097-HEATMAP/BUILD_REVIEW.md'
strategy='01_Brand_System/Review/CE-S097-HEATMAP/DESIGN_STRATEGY.md'
site='01_Brand_System/Website_Mockup_v8/index.html'
model='Recommended next-session model: gpt-6.1-sol.\nReasoning level: medium.\nReason: Review the rendered design and make precise, bounded corrections if requested.\nRecommendation only; no model switch. Exact name and level are available in current host tool metadata.'
brief=f'''**Completed, CE-S097-HEATMAP / D107:** Separate homepage v8 built for Brad review. Header/main heading unchanged; original v7 and supporting pages preserved. New generated abstract thermal people anchor one story: useful work, business brief, human check, practical handover. Task explorer, revealable unsupported promise and selectable guide covers join the visual sections. Strategy: `{strategy}`. Build/evidence: `{report}`.

**One next task:** Brad visually reviews `{site}` and records acceptance or specific corrections. No local-review blocker or repeat scope question. Finished acceptance NOT CONFIRMED; website/evidence Review. D107 authorises this new local artwork/story implementation, superseding D103 inspection-only limits for this v8 task only. Brand/master/wider site/use/publication acceptance remains separate. BOOST v1.1 review, P2-P7 wait/API BLOCKED and actual handling/participant checks preserved.

**Checks/limits:** Chrome at 14 widths from 320 to 1920 px; no final overflow/unloaded images. Task/keyboard/menu/reveal/cover controls, 15 selected cover states, no-JavaScript/reduced-motion/direct-file, 21-route references/fragments/structure and seven sampled contrast pairs pass. Selected desktop/mobile renders inspected; 65 v7 fingerprints and copied support bytes match. No other-engine/device/participant/screen-reader/full-accessibility/speed/award/conversion claim. Supporting pages retain prior styling and limitations. Browser-open request queued, visible tab unconfirmed. No agents, installation, Git mutation, external action, publication or backup claim.
'''
m=source[manifest].replace('**Version:** 1.95 REVIEW','**Version:** 1.96 REVIEW',1)
m=re.sub(r'^\*\*Status:\*\*.*$', '**Status:** REVIEW - homepage v8 visual story built/checked under D107; Brad visual review next; BOOST and separate gates preserved; API BLOCKED',m,count=1,flags=re.M)
m=m.replace('## Read for current task\n\n',f'## Read for current task\n\nCurrent HEATMAP route: header/2.1/D107/CE-WEB-001/CE-WEB-DIRECTION-097/7.1; `{report}` and `{strategy}`. Local v8 built/checked; one next task: Brad reviews the rendered result. Visual acceptance NOT CONFIRMED. No repeated scope approval; no dependent publication or wider brand work.\n\n',1)
m=m.replace('Current BOOST AI route:', 'Preserved BOOST AI route:',1)
m=m.replace('### 2.1 Current task and approval briefing\n\n','### 2.1 Current task and approval briefing\n\n'+brief+'\n#### Preserved BOOST v1.1 briefing | CE-S096-BOOST-AI\n\n',1)
decision='| D107 | Strengthen the local homepage with a connected visual story and thermal people | AUTHORISED local design/build/checking by Brad, 2026-10-12; finished result Review | Current request praises the header/space/main heading, rejects disconnected imagery and text-led sections, proposes heatmap people, and says “Go for it”. Authorises a separate v8 with new artwork and substantive homepage design, superseding D103 inspection-only limits for this task. CE-S097 builds/checks the direction; Brad reviews next. No guaranteed award, final visual/master-brand acceptance, publication, real AI/client processing, installation, agents or external action inferred. |\n\n'
m=m.replace('## 4. Ordered build tasks',decision+'## 4. Ordered build tasks',1)
m=re.sub(r'^\| CE-WEB-001 \|.*$',f'| CE-WEB-001 | Local homepage v8.0 `../01_Brand_System/Website_Mockup_v8/`; original v7 retained | REVIEW | D107: connected visual story, new thermal artwork and interactive examples built/checked. Brad visual review next; final website/brand/use/publication acceptance NOT CONFIRMED. Supporting pages unchanged; BOOST/P2-P7/API gates preserved. |',m,count=1,flags=re.M)
row=f'| CE-WEB-DIRECTION-097 | Homepage story/design strategy and evidence v1.0 `../{report}` | 01_Brand_System | D107 / current user request | REVIEW | Brad reviews rendered v8; no dependent brand/publication work before an explicit bounded decision |\n'
m=m.replace('| CE-005-BOOST-SYSTEMS-001 |',row+'| CE-005-BOOST-SYSTEMS-001 |',1)
m=re.sub(r'^\| Q14 \|.*$', '| Q14 | Homepage visual acceptance and later release | Brad | CE-S097/D107: local v8 story, thermal imagery and interactions built/checked. Brad visual review next; no repeat scope gate. Finished design/master-brand/publication NOT CONFIRMED. Supporting-page styling and prior email/privacy/delivery/redistribution checks remain separate. |',m,count=1,flags=re.M)
close=f'''### 7.1 Latest close-out | CE-S097-HEATMAP / CE-R097-HEATMAP

**Date/outcome:** 12 October 2026. Local homepage v8 and connected visual strategy complete for Brad review under D107.
**Completed/current/blocked/next:** CE-WEB-001 v8.0 / CE-WEB-DIRECTION-097 v1.0 Review. One next task: Brad reviews v8 and records acceptance or precise corrections. No review blocker. Final website/brand/use/publication acceptance NOT CONFIRMED; BOOST and P2-P7/API gates retained.
**Changed files:** New `Website_Mockup_v8` sibling, homepage/README, `experience.css`, `experience.js`, two generated WebP files; strategy/image prompts/check records/screenshots under `01_Brand_System/Review/CE-S097-HEATMAP/`; manifest v1.96, context v0.97, pointer/index and matching checkpoint/prompt. Original v7/support bytes preserved. No external BOOST edits.
**Checks/limits:** 14-width Chrome geometry/images, interactive controls/keyboard/menu, 15 selected covers, no-JavaScript/reduced-motion/direct-file, 21-route static references and seven sample contrast pairs pass; selected renders inspected. Not a complete accessibility, cross-browser/device, participant, speed or whole-site design check. App open request queued; visibility unconfirmed. Temporary server stopped at teardown; saved file remains reviewable. No agents, installation, Git mutation, sending/spending, publication or backup claim.
**Concurrency:** CE-S096 governance v1.95/context v0.96 reread and snapshotted before shared writes. Its review task/evidence/approvals remain intact in preserved sections. Byte guards used; no exclusive-lock claim.
**Checkpoint:** `{checkpoint}`.
**Full prompt:** `{prompt}`.
**Strategy/report:** `{strategy}`; `{report}`.
**Verification:** `01_Brand_System/Review/CE-S097-HEATMAP/CLOSEOUT_VERIFICATION.json`.
{model}

'''
m=m.replace('### 7.1 Latest close-out | CE-S096-BOOST-AI / CE-R096-BOOST-AI',close+'### Preserved BOOST close-out | CE-S096-BOOST-AI / CE-R096-BOOST-AI',1)
c=source[context].replace('Version: 0.96.', 'Version: 0.97.',1)
c=c.replace('### Read for the current task\n\n',f'''### Read for the current task

Current HEATMAP route: manifest header/2.1/D107/CE-WEB-001/CE-WEB-DIRECTION-097/7.1. Read `{report}` and `{strategy}`. Local result `{site}`. One next task: Brad visually reviews v8 and records acceptance or specific corrections. No repeated scope gate; finished website/master-brand/use/publication acceptance NOT CONFIRMED. Task examples and guide covers are local illustrations, not client results or live AI. v7/supporting pages retained. BOOST review and other gates remain separate.

Current checkpoint: `{checkpoint}`. Full prompt: `{prompt}`. Verification: `01_Brand_System/Review/CE-S097-HEATMAP/CLOSEOUT_VERIFICATION.json`.

Preserved BOOST AI route below belongs to its separate form review.

''',1).replace('Current BOOST AI route:', 'Preserved BOOST AI route:',1)
p=f'''# Next session

Updated: 12 October 2026, Pacific/Auckland. CE-S097-HEATMAP / CE-R097-HEATMAP. Manifest v1.96; context v0.97.

**Completed:** Local homepage v8 with a connected story, newly generated abstract thermal people, task explorer, human-check exercise and selectable guide covers. Header/main heading and 65 v7 files preserved. Strategy and checks saved.
**One next task:** Brad visually reviews v8 and records acceptance or specific corrections. No review blocker or repeat scope question. Finished visual acceptance NOT CONFIRMED; website/evidence Review. Brand/master/wider site/use/publication remain separate.
**Open:** `{site}`. Saved file works without a server or installation.
**Read:** AGENTS; manifest header/2.1/D107/CE-WEB-001/CE-WEB-DIRECTION-097/7.1; context startup; strategy/report below.
- Strategy: `{strategy}`.
- Report: `{report}`.
- Image prompts/provenance: `01_Brand_System/Review/CE-S097-HEATMAP/IMAGE_PROMPTS.json`.
- Checkpoint: `{checkpoint}`.
- Full prompt: `{prompt}`.
- Verification: `01_Brand_System/Review/CE-S097-HEATMAP/CLOSEOUT_VERIFICATION.json`.

**Checks:** Chrome at 14 widths, task/keyboard/menu/reveal/cover controls, 15 selected covers, fallback/reduced-motion/direct-file, 21-route local references and seven sampled contrast pairs pass. Desktop/mobile views inspected. No final overflow or broken images. No other-browser/device/participant/screen-reader/full-accessibility/speed/award/conversion claim. Supporting pages retain prior styling/limitations. Browser-open request queued; visibility unconfirmed. Checking server stopped at close-out.
**Preserved:** CE-S096 BOOST v1.1 review remains separate; checkpoint `00_Governance/Sessions/Checkpoints/2026-10-12-096_BOOST_AI_CORRECTIONS.md`. No BOOST edits by CE-S097. P2-P7 wait/API BLOCKED; handling/participant requirements remain. No publication, agents, installation, external action, Git mutation or backup claim.

{model}

Resume Clarity Engine from 00_Governance/NEXT_SESSION.md.
'''
checkpoint_text=f'''# Clarity Engine checkpoint: homepage visual story

Session: CE-S097-HEATMAP. Date: 12 October 2026, Pacific/Auckland.
Task: CE-WEB-001 / CE-WEB-DIRECTION-097. Manifest: v1.96 Review. Context: v0.97.
Status: local build/checks complete; assets Review. Approval authority: Brad Friis.

## Authority and scope

Current user feedback says the header, space and main heading are good; imagery lacks an anchored story/value proposition and identifiable people lack permission. Brad proposes heatmap people, asks for a clear main-page design strategy and more varied connected media, and explicitly says “Go for it”. D107 records this as authority to implement/check a separate local v8 including new artwork. It overrides earlier D103 artwork-inspection-only scope for this task. It does not approve the finished design, master brand or publication, and no award is promised.

## Outcome and evidence

{brief}
Full strategy: `{strategy}`. Full report: `{report}`. Prompt set/original generation paths: `01_Brand_System/Review/CE-S097-HEATMAP/IMAGE_PROMPTS.json`. Built-in imagegen used for two new scenes, without old portraits or client sources. WebP delivery encoding only; original generated PNGs retained. The thermal colour represents human involvement, not measurement.

Changed files: `01_Brand_System/Website_Mockup_v8/` sibling with homepage/README/experience CSS/JS and two generated assets; new strategy, prompts, test records and renders under `01_Brand_System/Review/CE-S097-HEATMAP/`; governance manifest/context/pointer/index and this checkpoint/full prompt. Existing shared styles/scripts/configuration/fonts/mark/supporting pages retained byte for byte. Older websites untouched.

Concurrent CE-S096 updated governance to v1.95/context v0.96 during the build. Those latest records were reread and copied to `01_Brand_System/Review/CE-S097-HEATMAP/pre-closeout/` before updates. CE-S096 source/output and review gates remain preserved. No exclusive-lock or backup claim.

## One next task and gate

Brad reviews `{site}` and records visual acceptance or concrete corrections. No review blocker or repeat scope request. Do not implement dependent brand/publication work from this checkpoint. BOOST and P2-P7/API/actual-controls gates remain separate.

Full prompt: `{prompt}`. Close-out verification: `01_Brand_System/Review/CE-S097-HEATMAP/CLOSEOUT_VERIFICATION.json`.

{model}

Resume Clarity Engine from 00_Governance/NEXT_SESSION.md.
'''
prompt_text=f'''# Resume Clarity Engine: homepage v8 visual review

Manifest version: v1.96 Review. Context version: v0.97.
Task ID/status: CE-WEB-001 v8.0 / CE-WEB-DIRECTION-097 v1.0, Review. Session CE-S097-HEATMAP; continuation CE-R097-HEATMAP.

## Objective

Review the saved rendered v8 homepage against Brad's request for a connected story, purposeful media and heatmap people. Obtain a bounded design response; make corrections only when authorised by that response. Do not restart typography selection or ask for already-recorded local scope authority.

## Sources

1. AGENTS.md and `00_Governance/NEXT_SESSION.md`.
2. Manifest header, task route, section 2.1, D107, CE-WEB-001, CE-WEB-DIRECTION-097 and section 7.1.
3. `04_Memory_and_Knowledge/PROJECT_CONTEXT.md` startup routes.
4. `{site}`; its `experience.css`, `experience.js`, retained `home.css` and README.
5. `{strategy}`; `{report}`; `01_Brand_System/Review/CE-S097-HEATMAP/IMAGE_PROMPTS.json` and JSON check evidence.
6. `{checkpoint}` and `01_Brand_System/Review/CE-S097-HEATMAP/CLOSEOUT_VERIFICATION.json`.
7. Prior v7/CE-S094 evidence only if comparison is needed. Use narrow reads; do not load all historical governance.

## Approvals

D107 authorises the completed separate local v8 design/artwork/build/check task. D103 typography/header sources remain valid within their recorded scope. Current request accepted the header, space and main heading as elements to retain; exact header/h1 bytes are preserved. Finished visual/design/master-brand/use/publication acceptance NOT CONFIRMED. New images are generated anonymous thermal figures, not filtered old portraits. No award or real outcome claim.

## Questions and blockers

No blocker to visual review. Brad's visual response is pending. Review whether the thermal people feel human and credible, the story is clear, examples are useful and the page has enough visual life. Cross-browser/device/participant/screen-reader/full-accessibility and speed checks remain unrun. Browser-open request was queued; actual visible panel was not confirmed. The temporary checking server has stopped; direct-file opening works. Supporting pages retain prior styling and limitations.

## Constraints

Preserve originals and v7. Keep authoritative local records, client data boundaries, NZ English, natural concise copy and existing font/mark sources. No visible Draft/test/approval provenance labels in reader-facing content. No invented testimonials/statistics/capabilities. No live AI, upload, storage, external client edits, publication, installation, agents, settings, spending, sending, commitments or Git mutation inferred. BOOST v1.1/CE-S096 remains a separate review; P2-P7/API BLOCKED and actual-controls gates remain intact. Recheck shared governance before writes and preserve concurrent changes. No automatic ChatGPT sync or backup claim.

## Output and location

Record Brad's bounded decision or authorised corrections in `01_Brand_System/Review/` under a new unique session ID. Website corrections belong to the explicitly agreed local version. Complete manifest, checkpoint, full prompt, NEXT_SESSION_MANIFEST and NEXT_SESSION close-out with saved-path/readback checks. Do not overwrite CE-S097 evidence.

## Checks already completed

Chrome 14 widths 320-1920 px; no final overflow/unloaded images. Three task choices, keyboard/Menu/Escape, promise reveal/collapse, cover selectors and 15 selected-cover width states; no-JavaScript/reduced-motion/direct-file. 21-route local references/fragments/IDs/h1; 65 v7 fingerprints/copied support bytes. Seven sample contrast pairs pass. Selected desktop/mobile renders inspected. Full limitations are in the build review. Screenshot-only frame/scroll overrides are not part of the delivered page.

## Next action and approval gate

One next task: Brad visually reviews the saved homepage and records acceptance or specific corrections. Pending approval means review is the next action. No dependent publishing, master-brand or wider-site build without explicit authority.

{model}

Resume Clarity Engine from 00_Governance/NEXT_SESSION.md.
'''
entry=f'''\n\n## CE-S097-HEATMAP / CE-R097-HEATMAP | 12 October 2026

Task: CE-WEB-001 / CE-WEB-DIRECTION-097, Review. Local homepage v8 visual story, generated thermal people and interactive examples built/checked under D107. Next: Brad visually reviews v8; final acceptance NOT CONFIRMED. BOOST and separate gates preserved.
Checkpoint: `{checkpoint}`.
Full prompt: `{prompt}`.
Result: `{site}`.
Snippet: Resume Clarity Engine from 00_Governance/NEXT_SESSION.md. Review v8's connected visual story and record acceptance or specific corrections; preserve v7 and wait for a bounded decision before dependent work.
{model}
'''
# Guard every shared source immediately before writing. No lock is claimed.
for path,h in fingerprints.items():assert hashlib.sha256((root/path).read_bytes()).hexdigest()==h, f'Concurrent change: {path}'
outputs={manifest:m,context:c,pointer:p,index:source[index]+entry,root/checkpoint:checkpoint_text,root/prompt:prompt_text}
for path,data in outputs.items():path.parent.mkdir(parents=True,exist_ok=True);path.write_text(data)
for path,data in outputs.items():assert path.read_text()==data, f'Readback failed: {path}'
(rev/'SHARED_GUARD.json').write_text(json.dumps({'date':'2026-10-12','before':fingerprints,'manifestVersion':'1.96','contextVersion':'0.97','concurrentReconciliation':'CE-S096 v1.95/context0.96 preserved','exclusiveLock':False},indent=2)+'\n')
print('Shared records reconciled; manifest 1.96/context 0.97; checkpoint/prompt/index/pointer saved and read back.')

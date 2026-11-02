"""S221 bounded guide and continuation additions; preserve all prior records."""
from pathlib import Path
import hashlib,json,datetime
R=Path(__file__).resolve().parent;ROOT=R.parents[2]
hashes=json.loads((R/'BEFORE_HASHES.json').read_text())
for p,h in hashes.items():assert hashlib.sha256((ROOT/p).read_bytes()).hexdigest()==h,p
review='00_Governance/Reviews/CE-S221-CONTEXTTEMPLATES-20261022-b3f6'
prompt='00_Governance/Sessions/Prompts/2026-10-22-221-b3f6_CONTEXT_TEMPLATE_REVIEW.md'
checkpoint='00_Governance/Sessions/Checkpoints/2026-10-22-221-b3f6_CONTEXT_TEMPLATES.md'
first='Clarity Engine context and instruction template review: resume Clarity Engine from 00_Governance/NEXT_SESSION.md.'
model='Recommended next-session model: gpt-6.1-sol.\nReasoning level: high.\nReason: Review reusable source-selection and instruction boundaries while separating account behaviour, client permission and pending implementation.'
body=f'''## Current context and general instruction template review

Updated 22 October 2026, Pacific/Auckland. Manifest v3.39 REVIEW; context v2.36. CE-S221-CONTEXTTEMPLATES-20261022-b3f6: bounded local template preparation COMPLETE; exact wording/practice scope REVIEW. Assets CE-CONTEXT-221-b3f6 and CE-INSTRUCTIONS-221-b3f6 v0.1 Review. Brad's current method feedback/request supplies authority to prepare the two candidates; no real-memory access, account action, standard acceptance or generator/skill build inferred.

Done: two editable pieces, linked from `{review}/REVIEW.md`: `04_Memory_and_Knowledge/Review/CE-S221-CONTEXTTEMPLATES-20261022-b3f6/TOPIC_CONTEXT_PROMPT_v0.1_Review.txt` and `05_Instruction_Generators/Review/CE-S221-CONTEXTTEMPLATES-20261022-b3f6/GENERAL_AI_INSTRUCTIONS_v0.1_Review.txt`. Reuse existing source-placement guide and preserved S049 account example without promoting either to a master standard. Extractor requires a topic, purpose, permitted readable sources, exclusions and readers; declares partial/unavailable access; outputs a focused brief and separate owner/source review note. Keeps facts/preferences/proposals/decisions/gaps distinct. General baseline covers plain language, NZ English/metric defaults, no emojis/em dashes, uncertainty, minimum information and human control. Business/locale choices remain editable.

Method: account-wide preferences, project-specific source brief/instructions, then separate task chats. This is context preparation, not model fine-tuning. Current official OpenAI pages checked; ChatGPT and local Codex memories/controls differ. No universal project-level memory-off/project-only option or complete memory visibility verified. Actual product/plan/readers/control scope must be checked before any authorised placement or setting change; prompts do not enforce privacy or technical isolation. Keep original memory/current business records; maintain a versioned minimal copy, not an automatic sync.

One next action: Brad reads exact two templates and confirms whether they match his method or identifies wording changes before scoping an owner-operated neutral practice. Look for topic boundaries, useful defaults and realistic checking/maintenance. Recommend reviewing these small pieces before integration; main trade-off is review/update work and summary information loss. Exact standards, chosen-tool trial and client account application remain separate. No live practice performed here.

Checks: representative six-source neutral desk application, eight extraction boundary and five baseline wording cases, source/authority separation, full new-text readback, links/guide anchors and current handover paths. CHECKS.json distinguishes desk/structural inspection from missing provider/participant evidence. No client memory/account, actual settings, model API, software runtime change, learner trial, cross-provider/field-limit or isolation pass. General baseline 1,340 characters including title at preparation; no universal fit claim.

Practical guide adds focused-context/general-instruction preparation and main menu subtopic; does not present settings application as authorised. CE-136-02 gains this method evidence; templates/checklist sufficient, no skill, agents or monitoring. S220 assessment/correction pending and unimplemented, S219 exact example acceptance pending, website paused. S202/S203, brand/teaching/task/voice and recovery/client-release gates retained.

Checkpoint `{checkpoint}`. Full prompt `{prompt}`. Copy: {first}

Routine saving D-SAVE-130-3f82: original neutral templates/review/desk evidence/handovers, bounded guide/menu edits and today's shared additions only. Scope/proof `{review}/INCLUSION.json`, SAVE_RECEIPT.md and REMOTE_VERIFICATION.json. Full mixed local historical bodies, before/restore/helper evidence, all client memory/data, runtime/website/assets/private/uncertain-rights/unrelated backlog remain local. Scoped save is not full backup; independent recovery unresolved.

{model}

Resume Clarity Engine from 00_Governance/NEXT_SESSION.md.
'''
prepends={p:title+'\n\n'+body+'\n## Preserved earlier records\n\n' for p,title in [('00_Governance/PROJECT_MANIFEST.md','# CLARITY ENGINE - MASTER BUILD MANIFEST'),('04_Memory_and_Knowledge/PROJECT_CONTEXT.md','# Project context and source map'),('00_Governance/NEXT_SESSION.md','# Next session')]}
prepends['00_Governance/SAVING_STATUS.md']=f'''# Clarity Engine context-template saving | 22 October 2026

CE-S221-CONTEXTTEMPLATES-20261022-b3f6. Two v0.1 Review candidates prepared; no standard acceptance, real memory or settings action. Routine authority D-SAVE-130-3f82: neutral templates/review/desk checks/handovers, bounded guide/menu edits and current shared additions only. Sole root saver/shared writer, owned lock, isolated codex/context-templates-20261022-b3f6 from verified S220 final 1ab0abe99056546728b856ccbbde8b20133751ca. One content plus one receipt-record commit/private draft PR; no merge. Exact outcome `{review}/INCLUSION.json`, SAVE_RECEIPT.md, REMOTE_VERIFICATION.json.

Dated remainder: before/restore/helper evidence, full mixed local history, client memory/data, runtime/website/assets/private/recovery/uncertain-rights/unrelated work stay local. This is not full backup; independent recovery unresolved. Fresh named-group network restore/readback only; same-day wider checks not repeated. Full external connections unverified; no expansion. Do not assume success before receipt verification.

## Preserved earlier records

'''
index=f'''\n\n## S221 | 22 October 2026 | Context and general instruction templates

CE-S221-CONTEXTTEMPLATES-20261022-b3f6. Preparation complete; wording/practice scope review pending. Manifest v3.39; context v2.36.
Checkpoint: `{checkpoint}`.
Full prompt: `{prompt}`.
Snippet: {first}
Next: Brad reviews exact v0.1 topic-context extraction and general instruction baseline before a bounded chosen-tool practice. S220 correction/S219 acceptance stay pending; website paused.
{model}
'''
opp=f'''\n\n**22 October S221 refinement for CE-OPP-136-02:** Brad reports value in extracting one topic from permitted AI memory into focused project context, alongside an editable account-instruction baseline. [Review and desk evidence](Reviews/CE-S221-CONTEXTTEMPLATES-20261022-b3f6/BACKGROUND.md) separate memory availability, permitted source selection, owner review, destination readers and actual control checks. Two small templates are prepared as v0.1 Review; no chosen-tool effectiveness/isolation or learner pass. Reuse the existing source-placement checklist; add partial/unavailable-memory, stale/conflicting/proposed facts and source-embedded command cases. Benefit: reduce irrelevant context and repeated wording, unmeasured; maintenance: versioned briefs, named update owner, product/control changes. Template/checklist is sufficient now; no duplicate skill, build, agents or monitoring. Next: Brad's wording and practice-scope review.\n'''
# Targeted guide additions, recorded as exact replacements for remote-base saving.
guide='11_Training_and_Adoption/User_Guide/ai-setup-and-knowledge.md';s=(ROOT/guide).read_text()
old='2. Choose one useful first task. Example: prepare a customer reply from permitted service information, for a person to check and send.'
new='2. Record the different kinds of work the owner wants help with. Agree a focused project or practice task only after its account, sources and limits are clear. Keep the remaining work in the discovery record.'
assert old in s;s=s.replace(old,new,1)
heading='## Background and technical details'
section='''## Prepare general instructions and focused project context

1. Reuse the business, experience, people, accounts and protected-information answers. Ask which topic the project needs and who may read its context. “I don't know yet” means clarify before copying.
2. Review the [general instruction baseline](../../05_Instruction_Generators/Review/CE-S221-CONTEXTTEMPLATES-20261022-b3f6/GENERAL_AI_INSTRUCTIONS_v0.1_Review.txt). Keep useful shared rules; tailor language, units, tone and responsibilities. Keep private case details and temporary tasks out of account-wide instructions.
3. Review the [topic-context prompt](../../04_Memory_and_Knowledge/Review/CE-S221-CONTEXTTEMPLATES-20261022-b3f6/TOPIC_CONTEXT_PROMPT_v0.1_Review.txt). It prepares a short brief from only the named permitted sources. It must say what it could actually read; recalled fragments are not a complete memory export.
4. Check the proposed brief with the owner. Keep relevant facts, preferences, limits, source dates and missing answers. Resolve conflicts with the source owner. Keep the original and a current client-owned copy with an update owner.
5. Before any later placement or change, check the chosen tool/account, project readers, actual instruction limits and memory controls. Broader recall, earlier project chats and saving new memories are different things to check. Do not assume every product offers a project-level off switch.
6. Review the exact wording and practice scope with Brad before an owner-operated trial. Any client memory use, upload or settings change needs its own permission. Keep these preparation steps separate from completed setup.

**Check and expected result:** General preferences and focused project information are separate and readable. Unknowns stay visible. No claim of model training, complete memory access or technical isolation follows from the prompt.

**If memory cannot be read:** Ask for only a relevant permitted extract. Do not request the whole history or connect another service to get it. Account questions go to its owner or authorised IT helper; reusable wording questions go to Brad.

[Review and checking notes](../../00_Governance/Reviews/CE-S221-CONTEXTTEMPLATES-20261022-b3f6/REVIEW.md).

[Back to main menu](../../USER_GUIDE.md)

'''
assert heading in s;s=s.replace(heading,section+heading,1)
(ROOT/guide).write_text(s)
menu='USER_GUIDE.md';oldmenu="  - [Choose information and Projects](11_Training_and_Adoption/User_Guide/ai-setup-and-knowledge.md#choose-information-and-projects)";newmenu=oldmenu+'\n  - [Prepare general instructions and focused project context](11_Training_and_Adoption/User_Guide/ai-setup-and-knowledge.md#prepare-general-instructions-and-focused-project-context)'
s=(ROOT/menu).read_text();assert oldmenu in s;(ROOT/menu).write_text(s.replace(oldmenu,newmenu,1))
newfiles={checkpoint:'# Clarity Engine | Context-template checkpoint\n\n'+body,prompt:f'''{first}

## Metadata and objective

Manifest v3.39 REVIEW; context v2.36. CE-S221-CONTEXTTEMPLATES-20261022-b3f6 preparation complete; CE-CONTEXT-221-b3f6 and CE-INSTRUCTIONS-221-b3f6 v0.1 Review. Brad reviews exact two candidates and identifies corrections before agreeing a bounded neutral owner-operated practice.

## Sources

Follow AGENTS.md/current startup routes, CE-136 relevant entries and routine saving policy/status. Read `{review}/REVIEW.md`, BACKGROUND.md, NEUTRAL_CASE.md and CHECKS.json, then the two linked text candidates and the affected practical guide section. Original source-selection/S049 examples remain evidence, not automatically approved masters.

## Approvals and constraints

Brad's current request permits two local review candidates, not client-memory access or account/settings changes. No standard acceptance, real information, integration/API spend, skill build, polished lesson, software repair, sending, schedule or publication. S220 download correction and S219 example acceptance remain pending; website paused. S202/S203 and teaching/brand/task/voice/recovery gates preserved. No subagents or memory-store update.

## Questions and next action

Ask Brad whether the two exact templates capture his intended method and what needs changing. Look for source/topic boundaries, concise general defaults and realistic review/maintenance. Recommendation: review small pieces before integration. Trade-off: maintained summaries need owner checks and may lose detail. Do not treat review agreement as permission to change an account. A later practice needs chosen product/plan, permitted sources/readers and bounded scope. No tool selected here.

## Outputs and checks

Save corrections/decision under a unique continuation in `{review}/` with exact version/authority; preserve originals. Check unrelated information, partial/unavailable memory, conflicts/stale facts, unconfirmed decisions, protected categories and source-embedded commands. Actual memory/Project/instruction behaviour and field limits need current official guidance plus observed account checks, never guessed menus. Assistant desk cases are not a provider/participant/isolation pass. Update guide if use changes and complete routine handover/save.

## Model recommendation

{model}

Resume Clarity Engine from 00_Governance/NEXT_SESSION.md.
'''}
for p,text in newfiles.items():assert not (ROOT/p).exists();(ROOT/p).write_text(text)
for p,text in prepends.items():(ROOT/p).write_text(text+(ROOT/p).read_text())
for p,text in [('00_Governance/NEXT_SESSION_MANIFEST.md',index),('00_Governance/CE-136_WORKFLOW_SKILL_OPPORTUNITIES.md',opp)]:
 with (ROOT/p).open('a') as f:f.write(text)
record={'task':'CE-S221-CONTEXTTEMPLATES-20261022-b3f6','versions':{'manifest':'3.39','context':'2.36','templates':'0.1 Review'},'checkpoint':checkpoint,'prompt':prompt,'title_first':first,'shared_prepends':prepends,'shared_appends':{'00_Governance/NEXT_SESSION_MANIFEST.md':index,'00_Governance/CE-136_WORKFLOW_SKILL_OPPORTUNITIES.md':opp},'bounded_replacements':{guide:[[old,new],[heading,section+heading]],menu:[[oldmenu,newmenu]]},'next_action':'Brad reviews exact wording and practice scope; no account/repair authority','model':'gpt-6.1-sol','reasoning':'high'}
(R/'CURRENT_SESSION_RECORD.json').write_text(json.dumps(record,ensure_ascii=False,indent=2));print('Eight shared/guide files checked before bounded updates; handovers written')

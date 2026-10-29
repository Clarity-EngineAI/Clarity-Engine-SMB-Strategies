from pathlib import Path
import hashlib,re
r=Path.cwd();d=r/'01_Brand_System/Review/CE-S086-FONTMOCKUP'
shared=['00_Governance/PROJECT_MANIFEST.md','00_Governance/NEXT_SESSION.md','00_Governance/NEXT_SESSION_MANIFEST.md','04_Memory_and_Knowledge/PROJECT_CONTEXT.md']
for rel in shared:
 assert (r/rel).read_bytes()==(d/'pre-reconciliation'/rel).read_bytes(), 'New concurrent change: '+rel
# Preserve the pack chat's current task, next task, approvals and all its newly saved evidence.
p=r/shared[0];s=p.read_text().replace('**Version:** 1.79 REVIEW','**Version:** 1.80 REVIEW',1)
old='- Separate font route: CE-S084-TYPE500 prompt and CE-S081-FONT/083-OUTFIT/084-TYPE500 pending notes. Shared typography reconciliation pending; do not apply obsolete companion/purchase questions. D87/BOOST, monthly/document-style and deferred competency gates preserved. No automatic continuation.'
new='- Separate font route, CE-S086-FONTMOCKUP / D92/D93: three complete homepage comparisons in `../01_Brand_System/Review/CE-S086-FONTMOCKUP/START_HERE.html`. Font picker and type-size labels included. Brad chooses the heading before defining revision scope; Instrument Sans confirmed. CE-S081/083/084-TYPE500/085 records reconciled/indexed. See Q14 and 7.1p; no obsolete companion/purchase questions. D87 and other gates preserved; no automatic continuation.'
assert old in s;s=s.replace(old,new,1)
s=s.replace('**Separate work:** Existing font/website and CE-S081-FONT/CE-S083-OUTFIT/CE-S084-TYPE500 routes preserved; font shared reconciliation remains pending. D87 BOOST use/handling, monthly/document-style and D52 competency gates unchanged. No automatic continuation of those tasks.','**Separate work:** CE-S086-FONTMOCKUP real-page comparisons ready for Brad\'s heading choice before revision scope; font evidence reconciled/indexed under D92/D93. Existing v6 unchanged. Font next step belongs to its separate chat; this pack chat retains C01-C08 agreement as its one next task. D87 BOOST, monthly/document-style and D52 gates unchanged.',1)
assert '| D92 |' not in s and '| D93 |' not in s
s=s.replace('## 4. Ordered build tasks','''| D92 | Reconcile confirmed Instrument Sans and free-heading search after earlier pending font reviews | CONFIRMED companion / USER-REQUESTED no-purchase direction; heading NOT CONFIRMED | CE-S081 source records Brad's “I confirm both fonts PP Frama and Instrument Sans”, followed by no files/no purchase and an alternative request. Instrument Sans remains confirmed; PP Frama acquisition superseded. CE-S085 records rejection of Outfit/Syne/Bricolage and shortlist Clash Display/Cabinet Grotesk/Satoshi. CE-S081/083/084-TYPE500/085 prompts/checkpoints indexed in CE-S086-FONTMOCKUP. Earlier recommendations retained as history. Supersedes obsolete D86/D88 input questions, not production settings or revision scope. |
| D93 | Show three heading fonts on complete real pages; choose the heading before revision scope | AUTHORISED isolated local comparison by Brad, 2026-10-10; outputs Review; choice NOT CONFIRMED | Exact request CE-S086-FONTMOCKUP checkpoint. Three complete same-v6 homepage copies with actual official font files; candidate headings 500, confirmed Instrument Sans body/buttons 400; picker/type labels. Assistant recommends Clash Display 500, not recorded as Brad's choice. Existing v6 unchanged; no revision scope, font/brand adoption, installation/settings, agents, external action, publication or Git mutation. Pack chat's D91/C01-C08 task and next step preserved. |

## 4. Ordered build tasks''',1)
s=re.sub(r'^\| CE-WEB-001 \|.*$', '| CE-WEB-001 | Website v6.0; real-page font comparisons `../01_Brand_System/Review/CE-S086-FONTMOCKUP/` | REVIEW | D92/D93: Instrument Sans confirmed; free heading choice pending from Clash Display/Cabinet Grotesk/Satoshi at 500. One next font task: Brad chooses the heading before defining revision scope. Existing v6 unchanged; C01-C12/hierarchy evidence retained. Final visual/master/live gates separate. |',s,flags=re.M)
s=re.sub(r'^\| Q14 \|.*$', '| Q14 | Website heading choice, hierarchy, fidelity and email handling | Brad | CE-S086-FONTMOCKUP/D92/D93: review three complete page mock-ups and choose heading before revision scope. Instrument Sans confirmed; no PP Frama purchase or rejected alternatives. Compared 500 does not approve every role/weight. C01-C12/hierarchy retained for later scope. Public font redistribution review, email/privacy/delivery and final visual/master/live gates remain; forms preview-only. |',s,flags=re.M)
close='''### 7.1p Separate typography close-out | CE-S086-FONTMOCKUP / CE-R086-FONTMOCKUP

**Date/outcome:** 10 October 2026. Three complete heading-font homepage comparisons v1.0 Review; existing v6 unchanged.
**Completed/current/next:** Comparison and local checks complete. One next font task: Brad reviews/selects the heading before defining revision scope. Choice NOT CONFIRMED. The separate pack chat retains its D91/C01-C08 next task and latest main briefing.
**Files/statuses:** `../01_Brand_System/Review/CE-S086-FONTMOCKUP/` Review; real-page image carousel; checkpoint/prompt below; shared record reconciliation/indexing. Prior pending font sources preserved. Shared concurrent snapshot retained; no pack/tool/security change.
**Checks:** Fifteen font/width combinations; actual loaded 500/400 roles; no overflow/broken images/errors/external browser requests; picker/size labels/mobile menu and desktop/mobile visual inspection. VERIFICATION.json contains readback/preservation/path checks. No independent binary-metadata/axis, participant/physical-device/screen-reader/full-accessibility or final visual approval. No installation/settings, agents, external action, publication, Git mutation or backup claim.
**Checkpoint:** `Sessions/Checkpoints/2026-10-10-86_FONT_PAGE_MOCKUPS.md`.
**Full prompt:** `Sessions/Prompts/2026-10-10-86_CE-R086-FONTMOCKUP.md`.
**Recommended next-session model:** gpt-6.1-sol.
**Reasoning level:** medium.
**Reason:** Record the heading choice from the real-page comparison before defining the website revision.
**Model evidence:** Current tool metadata; recommendation only, no switch.

'''
assert '### 7.1p ' not in s;s=s.replace('### 7.1o Preserved previous close-out',close+'### 7.1o Preserved previous close-out',1);p.write_text(s)
p=r/shared[3];s=p.read_text().replace('Version: 0.80.','Version: 0.81.',1)
s=re.sub(r'^Separate typography route:.*$', 'Separate typography route: CE-S086-FONTMOCKUP / D92/D93. Open `01_Brand_System/Review/CE-S086-FONTMOCKUP/START_HERE.html` for three complete actual-font homepage copies, font picker and type-size labels. Read its REVIEW.md and prompt `00_Governance/Sessions/Prompts/2026-10-10-86_CE-R086-FONTMOCKUP.md`. One next font task: Brad chooses the heading before revision scope. Instrument Sans confirmed; Clash Display/Cabinet Grotesk/Satoshi compared at 500; choice NOT CONFIRMED. Prior CE-S081/083/084-TYPE500/085 records reconciled/indexed. Existing v6 unchanged; private official fonts unchanged; no production, installation or public distribution approval. D87/other gates and the pack chat\'s C01-C08 agreement task preserved.',s,count=1,flags=re.M)
# The current context uses alternate wording; add a distinct route if no match was found.
if 'Separate typography route: CE-S086-FONTMOCKUP' not in s:
 at=s.index('### Historical files');s=s[:at]+'''### Separate typography review

CE-S086-FONTMOCKUP / D92/D93: open `01_Brand_System/Review/CE-S086-FONTMOCKUP/START_HERE.html` and REVIEW.md. Full prompt `00_Governance/Sessions/Prompts/2026-10-10-86_CE-R086-FONTMOCKUP.md`. One next font task: Brad chooses Clash Display, Cabinet Grotesk or Satoshi Medium 500 before defining revision scope. Instrument Sans confirmed. Existing v6 unchanged; prior CE-S081/083/084-TYPE500/085 routes reconciled/indexed. Pack C01-C08 agreement and all other gates preserved. No automatic continuation.

''' +s[at:]
s=s.replace('Shared font reconciliation pending;','Font shared reconciliation completed in CE-S086-FONTMOCKUP;');p.write_text(s)
p=r/shared[2];s=p.read_text();entries=[('81','FONT','2026-10-10-81_FONT_ALTERNATIVE.md'),('83','OUTFIT','2026-10-10-83_OUTFIT_REVIEW.md'),('84','TYPE500','2026-10-10-84_TYPE500_COMPARISON.md'),('85','FONTSEARCH','2026-10-10-85_FONTSEARCH.md'),('86','FONTMOCKUP','2026-10-10-86_FONT_PAGE_MOCKUPS.md')]
for num,suffix,checkpoint in entries:
 prompt=f'00_Governance/Sessions/Prompts/2026-10-10-{num}_CE-R0{num}-{suffix}.md';cp='00_Governance/Sessions/Checkpoints/'+checkpoint
 assert (r/prompt).exists() and (r/cp).exists(), (prompt,cp)
 if f'CE-R0{num}-{suffix} / CE-S0{num}-{suffix}' not in s:
  desc='Prior font evidence reconciled/indexed under CE-S086-FONTMOCKUP; earlier heading recommendations historical' if num!='86' else 'D92/D93: three complete font page comparisons checked; choose heading before revision scope; concurrent pack next task preserved'
  s+=f'\n| CE-R0{num}-{suffix} / CE-S0{num}-{suffix} | 2026-10-10 | {desc} | `{prompt}` | `{cp}` | Resume Clarity Engine from 00_Governance/NEXT_SESSION.md. |\n'
p.write_text(s)
p=r/shared[1];s=p.read_text().replace('Manifest v1.79; context v0.80.','Manifest v1.80; context v0.81.',1)
a=s.index('**Separate work:**');b=s.index('\nRecommended next-session model:',a)
s=s[:a]+'''**Separate font chat, latest CE-R086-FONTMOCKUP / CE-S086-FONTMOCKUP:** Three complete same-page comparisons ready: Clash Display Medium 500, Cabinet Grotesk Medium 500 and Satoshi Medium 500. Instrument Sans confirmed. Existing v6 unchanged. Prior CE-S081/083/084-TYPE500/085 font records reconciled/indexed under D92/D93. One next font task: Brad chooses the heading before defining revision scope. Choice NOT CONFIRMED; assistant recommends Clash Display 500.
- Real pages/font picker/type-size labels: 01_Brand_System/Review/CE-S086-FONTMOCKUP/START_HERE.html.
- Review/checks: same folder REVIEW.md, BROWSER_CHECKS.json and VERIFICATION.json.
- Font full prompt: 00_Governance/Sessions/Prompts/2026-10-10-86_CE-R086-FONTMOCKUP.md.
- Font checkpoint: 00_Governance/Sessions/Checkpoints/2026-10-10-86_FONT_PAGE_MOCKUPS.md.
- Font recommended next-session model: gpt-6.1-sol. Reasoning level: medium. Reason: Record the heading choice from the real-page comparison before defining the website revision.

D87/BOOST, D52 competency, monthly/document-style and the pack chat's C01-C08 agreement next task are preserved. No automatic continuation between chats. The main pack recommendation below is retained for that separate chat.
''' +s[b:];p.write_text(s)
print('Saved manifest1.80/context0.81; preserved concurrent pack task; indexed five font records.')

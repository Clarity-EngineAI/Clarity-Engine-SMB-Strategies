# Clarity Engine | Codex recheck of guide pair 0.2 additions

CE-S301-GUIDES-20261027-c4f1. Read-only review, apart from this authorised report. Checked 27 October 2026, 19:02 NZDT.

- Branch: `claude/step4-guides-301`.
- Commit: `5b210089b2cfcdbbf35fb2dacf0d9f4e005164b9`. Pair 0.2 has no tracked differences from this commit.
- Reviewed folder: `09_Document_Templates/Review/CE-S258-CHECKLIST-PREP-20261025-d3f8/continuations/2026-10-26-c7d2-full-guide-content/full-pair-v0.2`.
- Started with `REVIEW.md`, "Added before acceptance". Earlier `CODEX_RESULT.md` covers the first build only.
- Overall: **FAIL**, because the samples contain wording changes beyond the workshop adaptation and one section label is stale. Seven checks PASS; two FAIL.
- No guide, source, shared manifest, handover, setting or Git save was changed. Temporary browser, PDF and inspection files are outside the project, under `/tmp/ce-s301-recheck-c4f1.09Bzad`. This report is the sole project output, as requested.

## Results

| Requested check | Result | Finding |
| --- | --- | --- |
| 1. Four exact style copy blocks | PASS | All four match the Markdown source character for character after HTML decoding. |
| 2. Four section 4 samples preserve meaning | FAIL | Help me decide changes the customer-impact threshold. Step by step makes approval authority less explicit. Quick update and Plain explanation preserve meaning. |
| 3. Swap route and account-observation claim | PASS | Both route variants match Brad section 6; both require checking the actual screen. Neither claims an account observation. |
| 4a. Links and anchors in five HTML files | PASS | 214 local references checked; zero broken. Three external references excluded. |
| 4b. Em dashes in five HTML files | PASS | Zero literal or rendered section em dashes. The additional 15 Markdown files also contain zero. |
| 4c. Section numbering in five HTML files | FAIL | Headings and contents match throughout, but Brad section 12 labels its link to client section 7 as "client section 6". |
| 4d. Three RETENTION_MAP section numbers | PASS | Voice 11, correct 8, projects 10 match the client headings. |
| 5. Print client reference with samples closed | PASS | 18-page PDF; all four complete sample bodies print while all four remain closed. |
| 6. Pair 0.1 unchanged | PASS | All 119 files match historical hashes or recorded commit copies; no missing, extra or changed files. |

## Findings for Claude to address

1. **Help me decide, client section 4:** source says "cause an unacceptable customer problem"; client says "upset the customer". The latter drops "unacceptable" and narrows a business/customer effect to upset. This changes the condition for recommending Thursday delivery. Suggested correction, retaining the workshop example: "If a late start would cost more or cause an unacceptable customer problem, Thursday may be the better choice."
2. **Step by step, client section 4, step 3:** "authorised person" becomes "right person". Approval is still required, so this does not explicitly permit an unauthorised order. However, the source's explicit authority condition is less clear, which fails a strict safeguard-preserving comparison. Recommend retaining "authorised person".
3. **Brad section 12:** the link destination `Client_Claude_reference_v0.2_Review.html#first-task` exists and opens client section 7, "Prepare your first workshop handover". Its visible label still says "client section 6". Change the label to section 7 in a separately authorised correction.

Other sample changes, including job/build, materials/timber, delaying/starting late, current/usual supplier and "that effect"/"that", retain the scenario's practical meaning. Friday start, Monday/Thursday delivery, extra $180 plus GST, unknown delay cost, customer effect, human approval and no order placed remain present. No sample claims an order has been made.

## Commands and observed output

The executable review scripts are reproduced in the appendix so the commands remain reproducible if temporary files are cleared. Commands ran from the project root. PASS/FAIL is the printed check result; semantic judgements are a manual comparison, not an automated meaning test.

### Read-only browser inspection prerequisite

Command:

```sh
/Users/admin/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/bin/node /tmp/ce-s301-recheck-c4f1.09Bzad/inspect.cjs
```

Output:

```text
Read-only DOM snapshot: 5 HTML files.
```

This opens the local HTML in an isolated headless Chrome browser and reads the document structure. It does not open or change a client account.

### 1. Exact copy blocks: PASS

Command:

```sh
python3 /tmp/ce-s301-recheck-c4f1.09Bzad/check.py styles
```

Output:

```text
style-quick: PASS; source=501 characters; copy=501 characters; exact equality=True
style-plain: PASS; source=441 characters; copy=441 characters; exact equality=True
style-steps: PASS; source=678 characters; copy=678 characters; exact equality=True
style-decide: PASS; source=635 characters; copy=635 characters; exact equality=True
PASS
```

### 2. Samples: FAIL

Command:

```sh
python3 /tmp/ce-s301-recheck-c4f1.09Bzad/check.py samples
```

Output:

```text
SOURCE comparison:
A job is due to start on Friday. The current supplier can deliver on Monday. Another supplier has confirmed Thursday delivery for an extra $180 plus GST. No order has been placed. The cost of delaying the job is unknown.

**Quick update**

- **Done:** Compared Monday delivery with Thursday delivery at an extra $180 plus GST.
- **Next:** You check what delaying Friday's job would cost.
- **Decision needed:** Pay extra for Thursday, or accept Monday delivery?

**Plain explanation**

Thursday delivery would get the materials there before Friday's job, but it costs an extra $180 plus GST. Monday delivery would miss the planned start. Check what a delay would cost before choosing. No order has been placed.

**Next:** Find out the cost of delaying the job, including any effect on the customer.

**Step by step**

**Goal:** Choose a delivery that works for Friday's job.

1. Work out what Monday delivery would mean for the job and customer.
2. Compare that effect with the extra $180 plus GST for Thursday delivery.
3. Choose the supplier and have the authorised person approve the order.

**Check:** The approved choice names the supplier, delivery day and total price. No order has been placed yet.

**Help me decide**

**Recommendation:** Check the cost and customer effect of delaying the job before approving the extra charge.

| Choice | Main benefit | Main drawback |
| --- | --- | --- |
| Thursday delivery | Materials arrive before Friday's start. | Costs an extra $180 plus GST. |
| Monday delivery | Avoids the extra delivery charge. | Misses the planned start. |

If a delay would cost more or cause an unacceptable customer problem, Thursday may be the better choice. That information is still missing.

**Your choice:** Pay extra for Thursday, or accept Monday delivery? No order has been placed.

CLIENT sample: Quick update; initially closed=True
Done: Compared Monday delivery with Thursday delivery at an extra $180 plus GST.Next: You check what starting the build late would cost.Decision needed: Pay extra for Thursday, or accept Monday delivery?

CLIENT sample: Plain explanation; initially closed=True
Thursday delivery would get the timber there before Friday’s build, but it costs an extra $180 plus GST. Monday delivery would miss the planned start. Check what a late start would cost before choosing. No order has been placed.
Next: Find out the cost of starting late, including any effect on the customer.

CLIENT sample: Step by step; initially closed=True
Goal: Choose a delivery that works for Friday’s build.
Work out what Monday delivery would mean for the build and the customer.Compare that with the extra $180 plus GST for Thursday delivery.Choose the supplier and have the right person approve the order.
Check: The approved choice names the supplier, delivery day and total price. No order has been placed yet.

CLIENT sample: Help me decide; initially closed=True
Recommendation: Check the cost and customer effect of starting late before approving the extra charge.
ChoiceMain benefitMain drawbackThursday deliveryTimber arrives before Friday’s start.Costs an extra $180 plus GST.Monday deliveryAvoids the extra delivery charge.Misses the planned start.
If a late start would cost more or upset the customer, Thursday may be the better choice. That information is still missing.
Your choice: Pay extra for Thursday, or accept Monday delivery? No order has been placed.

Semantic review: Quick update PASS; Plain explanation PASS; Step by step FAIL; Help me decide FAIL.
Step by step: "authorised person" becomes "right person": the requirement for approval authority is less explicit.
Help me decide: "cause an unacceptable customer problem" becomes "upset the customer": changes the threshold from unacceptable impact to any upset, and narrows customer effects to feelings.
Job/build, materials/timber, delaying/starting late, and current/usual supplier preserve the scenario. Friday/Monday/Thursday, $180 plus GST, unknown delay cost and no order remain intact.
FAIL
```

### 3. Swap route: PASS

Command:

```sh
python3 /tmp/ce-s301-recheck-c4f1.09Bzad/check.py route
```

Output:

```text
CLIENT section 5
You can swap your everyday style at any time. You change one short paragraph in your saved instructions. Everything else stays the same.
Open your saved instructions. Claude’s help pages give this route: your initials, then Settings, then Your Claude, then Instructions. On an older layout it is Settings, then Account, then Instructions for Claude. Confirm it matches your screen. If it does not, stop and ask Brad.
Save the change. If you cannot see how it saves, stop and ask Brad.
Check: Claude names the new style. Ask one normal question and see that the reply looks like the sample above. If it does not, reopen your saved instructions and check the new paragraph is still there.
Stay safe: Change only the style paragraph. Leave every other paragraph as it is. If you are unsure, paste your old paragraph back and save.
BRAD section 6
Check this: Identify the actual field and saving method before copying. Current documented route: initials → Settings → Your Claude → Instructions. Older layout: Settings → Account → Instructions for Claude. Confirm the route on the selected account; do not assume a Save button.
Write down this: Protected original location, observed route/save method, exact source and combined version, conflict decisions, wording reviewer/date and separate authority for that exact change.
Official account-instruction help checked 26 October 2026. Documentation is separate from an account observation.
Ask Leon to choose one everyday reply style from client reference section 4. Add the shared rules and that one style from the reply styles, then the command block from COMMANDS.md. If Leon does not know yet, suggest Plain explanation and record it as a suggestion. Write the choice in the setup record; the form cannot save it yet. Recheck the full length in section 7.
PASS: Current route has the same four controls
PASS: Older route matches
PASS: Client identifies documented route
PASS: Client requires screen confirmation and stopping for help
PASS: Brad separates documentation from observation
PASS: Client does not assume a Save button
Manual read: neither section claims the route was seen on an account. No live account or current help-page verification was performed.
PASS
```

### 4a. Links and anchors: PASS

Command:

```sh
python3 /tmp/ce-s301-recheck-c4f1.09Bzad/check.py links
```

Output:

```text
HTML files: 5
All href/src references: 217
Local file/anchor references checked: 214
External references excluded: 3
Broken local references: 0
Failures: []
PASS
```

### 4b. Em dashes: PASS

Command:

```sh
python3 /tmp/ce-s301-recheck-c4f1.09Bzad/check.py dashes
```

Output:

```text
Brad_Claude_setup_v0.2_Review.html: 0
Client_Claude_reference_v0.2_Review.html: 0
Instruction_companions_v0.2_Review.html: 0
Setup_record_v0.2_Review.html: 0
Writing_and_visual_guidance_v0.2_Review.html: 0
HTML literal em dashes: 0
Rendered section em dashes: 0
Additional Markdown files: 15 ; em dashes: 0
PASS
```

### 4c. Section numbering: FAIL

Command:

```sh
python3 /tmp/ce-s301-recheck-c4f1.09Bzad/check.py numbers
```

Output:

```text
Brad_Claude_setup_v0.2_Review.html: headings=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16]; contents=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16]; sequence/heading/destination match=True
Duplicate IDs: []
Numbered link: Brad_Claude_setup_v0.2_Review.html: "client reference section 4" -> Client_Claude_reference_v0.2_Review.html#replies -> "4. Choose how replies look": PASS
Numbered link: Brad_Claude_setup_v0.2_Review.html: "client reference section 5" -> Client_Claude_reference_v0.2_Review.html#change-style -> "5. Change your reply style": PASS
Numbered link: Brad_Claude_setup_v0.2_Review.html: "client section 6" -> Client_Claude_reference_v0.2_Review.html#first-task -> "7. Prepare your first workshop handover": FAIL
Client_Claude_reference_v0.2_Review.html: headings=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19]; contents=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19]; sequence/heading/destination match=True
Duplicate IDs: []
Numbered link: Client_Claude_reference_v0.2_Review.html: "section 5" -> #change-style -> "5. Change your reply style": PASS
Numbered link: Client_Claude_reference_v0.2_Review.html: "section 13" -> #library -> "13. Choose a reference prompt": PASS
Instruction_companions_v0.2_Review.html: 4 unnumbered headings; contents/heading/destination match=True
Duplicate IDs: []
Setup_record_v0.2_Review.html: 16 unnumbered headings; contents/heading/destination match=True
Duplicate IDs: []
Writing_and_visual_guidance_v0.2_Review.html: 4 unnumbered headings; contents/heading/destination match=True
Duplicate IDs: []
Manual check of remaining prose references: client 4 -> 5, client 12 -> 13; Brad 6 -> client 4 and own 7; Brad 8 -> client 5: PASS.
Numbering failures: [('Brad_Claude_setup_v0.2_Review.html', 'client section 6', 'Client_Claude_reference_v0.2_Review.html#first-task', '7. Prepare your first workshop handover')]
FAIL
```

### 4d. Retention-map section numbers: PASS

Command:

```sh
python3 /tmp/ce-s301-recheck-c4f1.09Bzad/check.py retention
```

Output:

```text
Client voice: RETENTION_MAP=11; actual heading="11. Use the right writing and visual guidance"; PASS
Client correct: RETENTION_MAP=8; actual heading="8. Correct an answer"; PASS
Client projects: RETENTION_MAP=10; actual heading="10. Keep Projects separate"; PASS
PASS
```

### 5a. Print without opening samples: PASS

Command:

```sh
/Users/admin/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/bin/node /Users/admin/.codex/plugins/cache/openai-primary-runtime/pdf/26.1017.22136/skills/pdf/container_tools/mark_artifact_operation_started.mjs --operation-kind create --expected-output-count 1 --output-format pdf
/Users/admin/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/bin/node /tmp/ce-s301-recheck-c4f1.09Bzad/print.cjs
```

Output:

```text
Before print: [{"name":"Quick update","open":false},{"name":"Plain explanation","open":false},{"name":"Step by step","open":false},{"name":"Help me decide","open":false}]
After print: [{"name":"Quick update","open":false},{"name":"Plain explanation","open":false},{"name":"Step by step","open":false},{"name":"Help me decide","open":false}]
Printed: 553570 bytes
Browser: 156.0.8078.48
```

The marker command returned exit 0 with no output. Printing used the source print CSS without opening details or injecting replacement CSS. Temporary PDF: `/tmp/ce-s301-recheck-c4f1.09Bzad/client-reference.pdf`.

### 5b. All sample content in the PDF: PASS

Command:

```sh
/Users/admin/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/bin/python3 /tmp/ce-s301-recheck-c4f1.09Bzad/print-check.py
```

Output:

```text
PDF pages: 18
Quick update: initially closed=True; complete body blocks=3/3; pages=[4]; PASS
Plain explanation: initially closed=True; complete body blocks=2/2; pages=[4]; PASS
Step by step: initially closed=True; complete body blocks=5/5; pages=[4]; PASS
Help me decide: initially closed=True; complete body blocks=12/12; pages=[4, 5]; PASS
PASS
```

Visual check command:

```sh
pdftoppm -f 4 -l 5 -scale-to 1700 -png /tmp/ce-s301-recheck-c4f1.09Bzad/client-reference.pdf /tmp/ce-s301-recheck-c4f1.09Bzad/sample-page
```

Output: exit 0, no console output. Inspected `sample-page-04.png` and `sample-page-05.png`: all four samples are visible and readable. The final "Your choice" sentence for Help me decide continues onto page 5. No sample text is missing or clipped. This is a focused print-content check, not visual acceptance of all 18 pages or a physical-print trial.

### 6. Complete pair 0.1 preservation: PASS

Command:

```sh
python3 /tmp/ce-s301-recheck-c4f1.09Bzad/preserve.py
```

Output:

```text
S296 recorded files: 65 matched: 65 failures: 0
S294 before copies: 10 matched: 10 failures: 0
remote-content-restore commit: 9c7107f0a14c241f1347758ada315fb28604fd25
Restored files: 21 matched: 21 failures: 0
remote-final-restore commit: ee41089b2368141b8306c69654e30c6a310d49a8
Restored files: 23 matched: 23 failures: 0
Current v0.1 files: 119
Historically checked files: 119
Uncovered files: []
Recorded files absent: []
Mismatches: []
```

Reran the historical preservation check from Command D of `CODEX_RESULT.md`. This matters because pair 0.1 is untracked in the present checkout: an empty Git diff alone would not prove preservation. Historical coverage is 65 S296 recorded files, 10 S294 before copies, 21 restored content-commit copies and 23 restored final-record copies. All 119 current files are covered.

## Limits and next action

- No account was inspected or changed. The route check compares the local guide texts; it does not certify today's Claude interface or verify external help pages.
- No screen-reader, beginner, real-owner or physical-print trial was run. The PDF visual check covers the sample pages only.
- The report does not approve guide acceptance, step 5, account instructions, client release or publication. Existing approval states remain unchanged.
- One next action: Claude assesses the three findings and prepares the smallest corrections for Brad's review. The recommended wording above has not been applied.
- Recommended next-session model: gpt-6.1-sol. Reasoning level: medium. Reason: recheck three small wording and section-label corrections against fixed sources. This is an available Codex model; no model change was made.
- Resume Clarity Engine from 00_Governance/NEXT_SESSION.md.

## Reproducibility appendix

The scripts below were stored and run only in temporary storage. The sample semantic result in `check.py` records the manual comparison set out above.

### `/tmp/ce-s301-recheck-c4f1.09Bzad/inspect.cjs`

```javascript
const fs=require('fs'),path=require('path');
const {chromium}=require('/Users/admin/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/playwright');
(async()=>{
 const base=path.resolve('09_Document_Templates/Review/CE-S258-CHECKLIST-PREP-20261025-d3f8/continuations/2026-10-26-c7d2-full-guide-content/full-pair-v0.2');
 const browser=await chromium.launch({executablePath:'/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',headless:true});
 const page=await browser.newPage();let data={};
 for(const name of fs.readdirSync(base).filter(n=>n.endsWith('.html')).sort()){
  await page.goto('file://'+path.join(base,name));
  data[name]=await page.evaluate(()=>({
   sections:[...document.querySelectorAll('section')].map(s=>({id:s.id,heading:s.querySelector('h2')?.textContent,text:s.innerText,html:s.outerHTML})),
   toc:[...document.querySelectorAll('nav ol > li > a')].map(a=>({text:a.textContent,href:a.getAttribute('href')})),
   links:[...document.querySelectorAll('[href],[src]')].flatMap(e=>['href','src'].filter(k=>e.hasAttribute(k)).map(k=>({tag:e.tagName,attribute:k,url:e.getAttribute(k)}))),
   ids:[...document.querySelectorAll('[id]')].map(e=>e.id),
   styles:[...document.querySelectorAll('pre[id^="style-"]')].map(e=>({id:e.id,text:e.textContent})),
   samples:[...document.querySelectorAll('details.sample')].map(e=>({name:e.querySelector('summary').textContent,open:e.open,text:e.textContent,blocks:[...e.querySelectorAll('li,p,th,td')].map(n=>n.textContent),body:[...e.children].filter(c=>c.tagName!=='SUMMARY').map(c=>c.textContent).join('\n')}))
  }));
 }
 fs.writeFileSync('/tmp/ce-s301-recheck-c4f1.09Bzad/dom.json',JSON.stringify(data,null,2));
 console.log('Read-only DOM snapshot: '+Object.keys(data).length+' HTML files.');
 await browser.close();
})().catch(e=>{console.error(e);process.exit(1)});
```

### `/tmp/ce-s301-recheck-c4f1.09Bzad/check.py`

```python
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit,unquote
from collections import Counter
import json,re,sys,difflib,hashlib,subprocess
TMP=Path('/tmp/ce-s301-recheck-c4f1.09Bzad')
BASE=Path('09_Document_Templates/Review/CE-S258-CHECKLIST-PREP-20261025-d3f8/continuations/2026-10-26-c7d2-full-guide-content/full-pair-v0.2')
SOURCE=Path('05_Instruction_Generators/Review/CE-S263-RESPONSE-COMMANDS-20261025-e6c4/RESPONSE_STYLES_v0.2_Review.md')
D=json.loads((TMP/'dom.json').read_text())
CLIENT='Client_Claude_reference_v0.2_Review.html'
BRAD='Brad_Claude_setup_v0.2_Review.html'
source=SOURCE.read_text()
section=lambda f,id:next(s for s in D[f]['sections'] if s['id']==id)
class Parser(HTMLParser):
 def __init__(self):super().__init__();self.ids=[];self.anchors=[];self.active=None
 def handle_starttag(self,tag,attrs):
  attrs=dict(attrs)
  if 'id' in attrs:self.ids.append(attrs['id'])
  if tag=='a':self.active=[attrs.get('href',''),'']
 def handle_data(self,data):
  if self.active is not None:self.active[1]+=data
 def handle_endtag(self,tag):
  if tag=='a' and self.active is not None:self.anchors.append(self.active);self.active=None

def styles():
 names=['Quick update','Plain explanation','Step by step','Help me decide']
 ids=['style-quick','style-plain','style-steps','style-decide']
 ok=True
 for name,id in zip(names,ids):
  part=re.search(r'### \d\. '+re.escape(name)+r'\n(.*?)(?=\n### |\n## |\Z)',source,re.S).group(1)
  expected=re.search(r'^> (.+)$',part,re.M).group(1)
  actual=next(x['text'] for x in D[CLIENT]['styles'] if x['id']==id)
  same=actual==expected;ok &= same
  print(f'{id}: {"PASS" if same else "FAIL"}; source={len(expected)} characters; copy={len(actual)} characters; exact equality={same}')
 print('PASS' if ok else 'FAIL')

def samples():
 compare=source.split('## Compare the same situation\n',1)[1].split('\n## Ask for a specific result',1)[0]
 print('SOURCE comparison:\n'+compare.strip())
 for s in D[CLIENT]['samples']:
  print('\nCLIENT sample: '+s['name']+'; initially closed='+str(not s['open'])+'\n'+s['body'])
 print('\nSemantic review: Quick update PASS; Plain explanation PASS; Step by step FAIL; Help me decide FAIL.')
 print('Step by step: "authorised person" becomes "right person": the requirement for approval authority is less explicit.')
 print('Help me decide: "cause an unacceptable customer problem" becomes "upset the customer": changes the threshold from unacceptable impact to any upset, and narrows customer effects to feelings.')
 print('Job/build, materials/timber, delaying/starting late, and current/usual supplier preserve the scenario. Friday/Monday/Thursday, $180 plus GST, unknown delay cost and no order remain intact.')
 print('FAIL')

def route():
 c=section(CLIENT,'change-style')['text'];b=section(BRAD,'account')['text']
 for label,text in [('CLIENT section 5',c),('BRAD section 6',b)]:
  print(label)
  for line in text.splitlines():
   if any(x in line for x in ['route','layout','Confirm','confirm','Documentation','account observation','save','Save']):print(line)
 checks={
  'Current route has the same four controls': all(x in c and x in b for x in ['Settings','Your Claude','Instructions']) and 'your initials' in c and 'initials' in b,
  'Older route matches': all(x in c and x in b for x in ['Settings','Account','Instructions for Claude']),
  'Client identifies documented route': 'help pages give this route' in c,
  'Client requires screen confirmation and stopping for help': 'Confirm it matches your screen. If it does not, stop and ask Brad.' in c,
  'Brad separates documentation from observation': 'Documentation is separate from an account observation.' in b,
  'Client does not assume a Save button': 'If you cannot see how it saves, stop and ask Brad.' in c,
 }
 for label,ok in checks.items():print(('PASS' if ok else 'FAIL')+': '+label)
 print('Manual read: neither section claims the route was seen on an account. No live account or current help-page verification was performed.')
 print('PASS' if all(checks.values()) else 'FAIL')

def links():
 total=local=remote=0;bad=[]
 for name,data in D.items():
  for link in data['links']:
   total+=1;u=urlsplit(link['url'])
   if u.scheme or u.netloc:remote+=1;continue
   local+=1;p=BASE/name if not u.path else BASE/unquote(u.path)
   if not p.is_file():bad.append((name,link['url'],'missing file'));continue
   if u.fragment:
    if p.suffix.lower() not in ['.html','.htm']:
     bad.append((name,link['url'],'non-HTML anchor not checked'));continue
    parser=Parser();parser.feed(p.read_text())
    if unquote(u.fragment) not in parser.ids:bad.append((name,link['url'],'missing anchor'))
 print('HTML files:',len(D));print('All href/src references:',total);print('Local file/anchor references checked:',local)
 print('External references excluded:',remote);print('Broken local references:',len(bad));print('Failures:',bad)
 print('PASS' if not bad else 'FAIL')

def dashes():
 total=0
 for name in D:
  n=(BASE/name).read_text().count(chr(0x2014));total+=n;print(name+': '+str(n))
 print('HTML literal em dashes:',total)
 rendered=sum(s['text'].count(chr(0x2014)) for d in D.values() for s in d['sections'])
 print('Rendered section em dashes:',rendered)
 md=list(BASE.rglob('*.md'));mdcount=sum(p.read_text().count(chr(0x2014)) for p in md)
 print('Additional Markdown files:',len(md),'; em dashes:',mdcount)
 print('PASS' if not total+rendered+mdcount else 'FAIL')

def numbers():
 bad=[]
 for name,d in D.items():
  heads=[s['heading'] for s in d['sections']]
  nums=[int(re.match(r'^(\d+)\.',h).group(1)) for h in heads if h and re.match(r'^\d+\.',h)]
  tocnums=[int(re.match(r'^(\d+)\.',x['text']).group(1)) for x in d['toc'] if re.match(r'^\d+\.',x['text'])]
  if nums:
   good=nums==list(range(1,len(heads)+1)) and nums==tocnums
   # Check every contents destination and its exact heading, not numbers alone.
   good=good and all(x['href']=='#'+s['id'] and x['text']==s['heading'] for x,s in zip(d['toc'],d['sections'])) and len(d['toc'])==len(heads)
   print(name+f': headings={nums}; contents={tocnums}; sequence/heading/destination match={good}')
   if not good:bad.append((name,'sequence/contents'))
  else:
   good=len(d['toc'])==len(heads) and all(x['href']=='#'+s['id'] and x['text']==s['heading'] for x,s in zip(d['toc'],d['sections']))
   print(name+f': {len(heads)} unnumbered headings; contents/heading/destination match={good}')
   if not good:bad.append((name,'unnumbered contents'))
  duplicates=[id for id,count in Counter(d['ids']).items() if count>1]
  print('Duplicate IDs:',duplicates)
  if duplicates:bad.append((name,'duplicate IDs',duplicates))
  parser=Parser();parser.feed((BASE/name).read_text())
  for href,text in parser.anchors:
   m=re.search(r'\bsection\s+(\d+)\b',text,re.I)
   if not m:continue
   u=urlsplit(href)
   target=name if not u.path else unquote(u.path)
   if target in D and u.fragment:
    targetsections=[s for s in D[target]['sections'] if s['id']==u.fragment]
    if targetsections:
     actual=re.match(r'^(\d+)\.',targetsections[0]['heading'])
     if actual:
      good=m.group(1)==actual.group(1)
      print(f'Numbered link: {name}: "{text}" -> {href} -> "{targetsections[0]["heading"]}": {"PASS" if good else "FAIL"}')
      if not good:bad.append((name,text,href,targetsections[0]['heading']))
 print('Manual check of remaining prose references: client 4 -> 5, client 12 -> 13; Brad 6 -> client 4 and own 7; Brad 8 -> client 5: PASS.')
 print('Numbering failures:',bad)
 print('PASS' if not bad else 'FAIL')

def retention():
 text=(BASE/'RETENTION_MAP.md').read_text();ok=True
 for label,id,num in [('voice','voice',11),('correct','correct',8),('projects','projects',10)]:
  match=re.search(r'Client '+label+r' \(section (\d+)\)',text)
  h=section(CLIENT,id)['heading'];good=bool(match and int(match.group(1))==num and h.startswith(str(num)+'.'))
  ok &= good;print(f'Client {label}: RETENTION_MAP={match.group(1) if match else "MISSING"}; actual heading="{h}"; {"PASS" if good else "FAIL"}')
 print('PASS' if ok else 'FAIL')

if __name__=='__main__':globals()[sys.argv[1]]()
```

### `/tmp/ce-s301-recheck-c4f1.09Bzad/print.cjs`

```javascript
const path=require('path'),fs=require('fs');
const {chromium}=require('/Users/admin/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/playwright');
(async()=>{
const input=path.resolve('09_Document_Templates/Review/CE-S258-CHECKLIST-PREP-20261025-d3f8/continuations/2026-10-26-c7d2-full-guide-content/full-pair-v0.2/Client_Claude_reference_v0.2_Review.html');
const browser=await chromium.launch({executablePath:'/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',headless:true});
const page=await browser.newPage(); await page.goto('file://'+input);await page.evaluate(()=>document.fonts.ready);
const states=()=>page.locator('details.sample').evaluateAll(es=>es.map(e=>({name:e.querySelector('summary').textContent,open:e.open})));
console.log('Before print:',JSON.stringify(await states()));
await page.pdf({path:'/tmp/ce-s301-recheck-c4f1.09Bzad/client-reference.pdf',printBackground:true,preferCSSPageSize:true});
console.log('After print:',JSON.stringify(await states()));
console.log('Printed:',fs.statSync('/tmp/ce-s301-recheck-c4f1.09Bzad/client-reference.pdf').size,'bytes');
console.log('Browser:',await browser.version());
await browser.close();
})().catch(e=>{console.error(e);process.exit(1)});
```

### `/tmp/ce-s301-recheck-c4f1.09Bzad/print-check.py`

```python
from pathlib import Path
from pypdf import PdfReader
import json,re
p=Path('/tmp/ce-s301-recheck-c4f1.09Bzad')
samples=json.loads((p/'dom.json').read_text())['Client_Claude_reference_v0.2_Review.html']['samples']
reader=PdfReader(p/'client-reference.pdf')
compact=lambda s:re.sub(r'\s+','',s)
pages=[compact(page.extract_text()) for page in reader.pages]
joined=''.join(pages)
print('PDF pages:',len(reader.pages))
ok=True
for sample in samples:
 blocks=sample['blocks'];missing=[b for b in blocks if compact(b) not in joined]
 hits=sorted({i+1 for i,page in enumerate(pages) for b in blocks if len(b)>30 and compact(b) in page})
 passed=not sample['open'] and not missing;ok &= passed
 print(f'{sample["name"]}: initially closed={not sample["open"]}; complete body blocks={len(blocks)-len(missing)}/{len(blocks)}; pages={hits}; {"PASS" if passed else "FAIL"}')
 if missing:print('Missing:',missing)
print('PASS' if ok else 'FAIL')
```

### `/tmp/ce-s301-recheck-c4f1.09Bzad/preserve.py`

```python
from pathlib import Path
import hashlib,json,subprocess
base=Path("09_Document_Templates/Review/CE-S258-CHECKLIST-PREP-20261025-d3f8/continuations/2026-10-26-c7d2-full-guide-content/full-pair-v0.1")
digest=lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
audit=Path("10_Deployment_and_Testing/Review/CE-S279-TESTAUDIT-20261025-c5d8/continuations/2026-10-27-e7b4-pair-wiring-audit-v0.1/local-evidence/BEFORE_HASHES.json")
rows=[r for r in json.loads(audit.read_text()) if r["path"].startswith(str(base)+"/")]
covered={Path(r["path"]) for r in rows}
bad=[r["path"] for r in rows if not Path(r["path"]).is_file() or digest(Path(r["path"]))!=r["sha256"]]
print("S296 recorded files:",len(rows),"matched:",len(rows)-len(bad),"failures:",len(bad))
before=json.loads((base/"local-evidence/SHARED_BEFORE.json").read_text())
before_bad=[]
for name,expected in before.items():
    p=base/"local-evidence/before"/name
    covered.add(p)
    if not p.is_file() or digest(p)!=expected: before_bad.append(str(p))
print("S294 before copies:",len(before),"matched:",len(before)-len(before_bad),"failures:",len(before_bad))
meta=json.loads((base/"local-evidence/FINAL_REMOTE_VERIFICATION.json").read_text())
failures=bad+before_bad
for directory,key in [("remote-content-restore","content_commit"),("remote-final-restore","final_record_commit")]:
    root=base/"local-evidence"/directory
    files=sorted(p for p in root.rglob("*") if p.is_file())
    failed=[]
    for p in files:
        original=p.relative_to(root).as_posix()
        result=subprocess.run(["git","show",meta[key]+":"+original],capture_output=True)
        covered.add(p)
        if result.returncode or hashlib.sha256(result.stdout).hexdigest()!=digest(p):
            failed.append(str(p))
    failures+=failed
    print(directory,"commit:",meta[key])
    print("Restored files:",len(files),"matched:",len(files)-len(failed),"failures:",len(failed))
current={p for p in base.rglob("*") if p.is_file()}
print("Current v0.1 files:",len(current))
print("Historically checked files:",len(covered))
print("Uncovered files:",sorted(str(p.relative_to(base)) for p in current-covered))
print("Recorded files absent:",sorted(str(p.relative_to(base)) for p in covered-current))
print("Mismatches:",failures)
```

## Report integrity check

Command:

```sh
python3 - <<'PY'
from pathlib import Path
import json,hashlib,subprocess
T=Path('/tmp/ce-s301-recheck-c4f1.09Bzad')
O=Path('00_Governance/Reviews/CE-S301-GUIDES-20261027-c4f1/CODEX_RECHECK.md')
hashes=json.loads((T/'input-hashes.json').read_text())
changed=[p for p,h in hashes.items() if not Path(p).is_file() or hashlib.sha256(Path(p).read_bytes()).hexdigest()!=h]
before=set((T/'status-before.bin').read_bytes().split(b'\0'))
after=set(subprocess.check_output(['git','status','--porcelain=v1','-z','--untracked-files=normal']).split(b'\0'))
text=O.read_text()
rows=sum(line.startswith('| ') and ('| PASS |' in line or '| FAIL |' in line) for line in text.splitlines())
appendices=all(('### `'+str(T/n)+'`') in text for n in ['inspect.cjs','check.py','print.cjs','print-check.py','preserve.py'])
print('Review inputs checked:',len(hashes))
print('Changed/missing review inputs:',changed)
print('Git status additions:',[x.decode() for x in sorted(after-before)])
print('Git status removals:',[x.decode() for x in sorted(before-after)])
print('Requested report readable:',bool(text))
print('Number of result-table rows:',rows)
print('Required script appendices:',appendices)
print('Save lock present:',Path('.git/clarity-engine-save.lock').exists())
print('PASS' if not changed and not before-after and len(after-before)==1 and any(str(O).encode() in x for x in after-before) and rows==9 and appendices else 'FAIL')
PY
```

Output:

```text
Review inputs checked: 154
Changed/missing review inputs: []
Git status additions: ['?? 00_Governance/Reviews/CE-S301-GUIDES-20261027-c4f1/CODEX_RECHECK.md']
Git status removals: []
Requested report readable: True
Number of result-table rows: 9
Required script appendices: True
Save lock present: False
PASS
```

The report was read back again after this evidence was appended. No project files other than this report were written by this review.

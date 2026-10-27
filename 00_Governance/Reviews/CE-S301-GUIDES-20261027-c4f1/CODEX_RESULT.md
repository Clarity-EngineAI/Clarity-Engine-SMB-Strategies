# Clarity Engine | Codex check of guide pair 0.2

CE-S301-GUIDES-20261027-c4f1. Checked 27 October 2026, Pacific/Auckland.
Result: **PASS on all five requested checks**, within the source-review scope below.

- Done: reran all seven checks in REVIEW.md, compared the wording and checked preservation of pair 0.1.
- Next: Claude assesses this result alongside Brad's guide review and records the outcome.
- Decision needed: none for this check. Brad's acceptance of the guides remains separate.

## Scope and inspected version

- Working folder: `/Users/admin/Developer/____Clarity Engine Business Setup`.
- Active branch: `claude/step4-guides-301`.
- HEAD at review start: `003c90cc0c93ddfc1d42cb938148979ef8ed901c`.
- Started with [pair 0.2 REVIEW.md](/Users/admin/Developer/____Clarity Engine Business Setup/09_Document_Templates/Review/CE-S258-CHECKLIST-PREP-20261025-d3f8/continuations/2026-10-26-c7d2-full-guide-content/full-pair-v0.2/REVIEW.md).
- Read-only inspection, with this result file as the sole authorised output. No guide, shared record, configuration, branch or account changes; no commit or push.
- Existing unrelated working changes were left in place. Both pair folders were fingerprinted before the detailed checks: all 153 files still matched immediately before writing this result.
- Commands A to D below include their complete commands and actual outputs. All ran from the working folder above and exited 0. A zero command exit is not used as a substitute for the comparisons and counts.

## 1. REVIEW.md checks: PASS

| Check | Result | Observed numbers | Command |
| --- | --- | --- | --- |
| Eight obsolete shortcuts in five HTML files and COMMANDS.md | PASS | 0 standalone shortcut occurrences. A raw substring search finds 2 occurrences of /first-task, both inside valid file links, not commands. Each other searched shortcut has 0 raw occurrences. | A |
| Four style names and seven command names present | PASS | Styles: Quick update 3; Plain explanation 3; Step by step 2; Help me decide 3. Commands: Log this 2; Pros and cons 2; each of Summarise this, Action list, Check this, Handover and Show commands 1. | A |
| "currently holds" in Brad guide | PASS | 0 in pair 0.2; 1 in preserved pair 0.1. | A, C |
| Retention section rows and supplementary matches | PASS | 24 original-section rows; 2 supplementary rows and 2 name matches. These counts exclude the separate 20-prompt table. | A |
| Em dashes in changed pair files | PASS | 0 across all 33 text files in pair 0.2, including copied files as well as edited files. | A |
| Local links and in-page anchors in five HTML files | PASS | 209 local href/src references checked, including 146 anchor targets; 0 broken. Three external references were excluded. | A |
| Copied COMMANDS.md instruction block | PASS | diff produced no output; exit 0. The whole quoted instruction block matches, including SHOW COMMANDS. | B |

The shortcut result is a command-token check, not a claim that every raw substring is absent. The two /first-task substrings are links to `prepared-pack/first-task_v0.1.txt` in the client and Brad guides. They should remain.

## 2. Style and command meanings: PASS

Command C compared the actual tables and printed the qualifying passages for a manual meaning check.

- Section 4's four style rows match the source overview exactly, including their descriptions and suggested uses. Plain explanation as a starting suggestion, the undecided choice, a one-answer style change and returning to the usual style agree with RESPONSE_STYLES_v0.2_Review.md.
- Section 11's six command rows match COMMAND_MENU_v0.1_Review.md exactly. Ordinary requests, returning to the everyday style, Show commands and the optional typed aliases retain the source meaning. The linked full block is unchanged, as independently checked by command B.
- No changed command or style meaning was found when each paragraph is read in context. These are short reader descriptions, not replacements for the full installation wording. For example, the full Quick update wording retains Answer instead of Done for direct questions; the full command block retains neutral Pros and cons even when Help me decide is the everyday style.
- Two compressed sentences need their existing context: "The three-bullet preference is for summaries" describes the current account candidate, which actually says "Prefer three bullets for summaries"; the next sentence says the chosen style has not yet been added. It does not redefine Quick update. Likewise, "Log this prepares, it does not save" is followed by the conditions for an actual authorised save; it does not remove the full block's agreed-saving route. Reading only either opening sentence would lose that context.

Sources: [reply styles](/Users/admin/Developer/____Clarity Engine Business Setup/05_Instruction_Generators/Review/CE-S263-RESPONSE-COMMANDS-20261025-e6c4/RESPONSE_STYLES_v0.2_Review.md), [command menu](/Users/admin/Developer/____Clarity Engine Business Setup/05_Instruction_Generators/Review/CE-S263-RESPONSE-COMMANDS-20261025-e6c4/COMMAND_MENU_v0.1_Review.md).

## 3. F08 and step 2's No extra limits rule: PASS

Command C prints the exact guide paragraph and source statements.

- **F08: PASS.** The heading is at the specified line 133. Its required correction is at line 143 and verification condition at line 147. Brad section 3 now says "The prepared form answer says", explicitly says normal entry, saving and reopening did not happen, and retains the hold. Section 1 also describes an unentered candidate rather than a saved form record. The old "currently holds" claim is absent.
- **No extra limits: PASS.** The paragraph says written wording keeps outputs and sharing waiting and identifies the separate tick as the route that can clear that hold. This agrees with step 2's response, line 11, and the fuller manifest record, line 26: a tick with no written limit is required; typed None and a blank answer wait. Read together, the guide's two clauses do not permit a tick to override written restrictions. It also says not to remove the prepared answer to force preparation.
- This verifies the description against the recorded repair. It does not rerun the form code or establish new permission, a real saved answer or a provider operation. "The operational correction has separate scope" remains true: step 2 records its separate local approval.

Sources: [F08 finding](/Users/admin/Developer/____Clarity Engine Business Setup/10_Deployment_and_Testing/Review/CE-S279-TESTAUDIT-20261025-c5d8/continuations/2026-10-27-e7b4-pair-wiring-audit-v0.1/FINDINGS_AND_FIXES.md:133), [step 2 result and response](/Users/admin/Developer/____Clarity Engine Business Setup/00_Governance/Reviews/CE-S299-PROTECTANSWERS-20261027-a3c6/CODEX_RESULT_AND_RESPONSE.md:11), [step 2 manifest entry](/Users/admin/Developer/____Clarity Engine Business Setup/00_Governance/PROJECT_MANIFEST.md:26).

## 4. All 24 source sections retained in map: PASS

Command A derives the section IDs from the actual Claude_Setup_Mac_v0.8_Review.html source and compares them with the first RETENTION_MAP.md table.

- Source sections: 24. Mapped sections: 24. Missing: 0. Extra: 0. Duplicate IDs: 0.
- Both supplementary sections are present: screen-reference maps official-route/reference cautions to Brad sections 5 and 6; helper-checks maps preparation checks to Brad sections 4 and 5 and the record.
- The rows expressly avoid claiming copied images, a new helper or a new screen test. This is a source-to-destination check, not rendered or participant testing.

## 5. Pair 0.1 unchanged: PASS

Pair 0.1 is untracked in the active checkout, so a clean git diff alone would not establish preservation. Commands A and D instead compare actual bytes with historical fingerprints and saved commit contents:

| Historical evidence | Files checked | Matches | Failures |
| --- | ---: | ---: | ---: |
| S294 FINAL_OUTPUT_FILES.json, covering all non-evidence outputs | 46 | 46 | 0 |
| Independent S296 BEFORE_HASHES.json, covering outputs and top-level evidence | 65 | 65 | 0 |
| S294 SHARED_BEFORE.json, for the saved before copies | 10 | 10 | 0 |
| Saved content commit 9c7107f0a14c241f1347758ada315fb28604fd25, for remote-content-restore copies | 21 | 21 | 0 |
| Saved record commit ee41089b2368141b8306c69654e30c6a310d49a8, for remote-final-restore copies | 23 | 23 | 0 |

The last four rows cover 119 distinct files, the full current pair 0.1 tree. The first row is an overlapping cross-check, not another 46 distinct files. Uncovered files: 0. Recorded files missing: 0. Mismatched bytes: 0. All 119 also remained unchanged during this review.

Git objects were read locally using git show. No fetch, save, checkout or remote change was needed. This establishes content equality against the available historical evidence, not a complete backup claim.

## Limits and next action

- No browser, layout, print, keyboard, screen-reader, beginner or real-owner check was performed.
- No current provider behaviour or external link availability was tested. This task compares the supplied local guides and records.
- Account instruction application, form-to-guide wiring, client release, publication and master-standard acceptance remain outside this check.
- Only this CODEX_RESULT.md is written. The normal shared-record and handover updates are intentionally omitted under Brad's explicit "Do not edit anything else" instruction.
- Claude assesses this result and Brad reviews the exact pair. A PASS is evidence for that review, not approval of the guides.

Recommended next-session model: gpt-6.1-sol.
Reasoning level: medium.
Reason: assess this bounded source check and any focused wording question before recording Brad's decision.

Resume Clarity Engine from 00_Governance/NEXT_SESSION.md.

## Command A: counts, local references, section coverage and output fingerprints

```sh
python3 - <<'PY'
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit, unquote
from collections import Counter
import re, json, hashlib

base = Path("09_Document_Templates/Review/CE-S258-CHECKLIST-PREP-20261025-d3f8/continuations/2026-10-26-c7d2-full-guide-content")
pair = base / "full-pair-v0.2"
htmls = sorted(pair.glob("*.html"))
commands = pair / "prepared-pack/COMMANDS.md"
client = pair / "Client_Claude_reference_v0.2_Review.html"
brad = pair / "Brad_Claude_setup_v0.2_Review.html"
old_names = ["/draft-replies", "/log-this", "/morning-brief", "/new-deck", "/new-doc", "/new-project", "/teach", "/first-task"]
print("1a HTML files:", len(htmls))
for name in old_names:
    count = sum(p.read_text().count(name) for p in htmls + [commands])
    print("old shortcut", name + ":", count)
print("Raw substring total:", sum(p.read_text().count(n) for p in htmls + [commands] for n in old_names))
token = re.compile(r"(?<![\w./-])(?:" + "|".join(map(re.escape, old_names)) + r")(?![\w-])")
print("Standalone old shortcuts:", sum(len(token.findall(p.read_text())) for p in htmls + [commands]))
print("The 2 /first-task substrings are hrefs to prepared-pack/first-task_v0.1.txt.")
print("1b Names in client reference (case-sensitive literal occurrences):")
for name in ["Quick update", "Plain explanation", "Step by step", "Help me decide", "Log this", "Pros and cons", "Summarise this", "Action list", "Check this", "Handover", "Show commands"]:
    print(name + ":", client.read_text().count(name))
print("1c currently holds:", brad.read_text().count("currently holds"))
table = (pair / "RETENTION_MAP.md").read_text().split("## All 20 prompt purposes")[0]
rows = [line.split("|")[1].strip() for line in table.splitlines() if line.startswith("|")][2:]
print("1d Retention section rows:", len(rows))
print("supplementary rows:", sum(any(n in row for n in ["screen-reference", "helper-checks"]) for row in rows))
print("supplementary literal matches:", sum(table.count(n) for n in ["screen-reference", "helper-checks"]))
texts = []
for p in sorted(pair.rglob("*")):
    if p.is_file():
        try: p.read_text()
        except UnicodeError: continue
        texts.append(p)
dash_hits = [(str(p.relative_to(pair)), p.read_text().count("\u2014")) for p in texts if "\u2014" in p.read_text()]
print("1e All pair text files scanned:", len(texts))
print("Em dashes:", sum(c for _, c in dash_hits))
print("Em dash files:", dash_hits)

class Links(HTMLParser):
    def __init__(self, path):
        super().__init__(convert_charrefs=True)
        self.ids = []
        self.refs = []
        self.feed(path.read_text())
    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if "id" in attrs: self.ids.append(attrs["id"])
        if tag == "a" and "name" in attrs: self.ids.append(attrs["name"])
        for key in ["href", "src"]:
            if key in attrs: self.refs.append((tag, key, attrs[key]))
cache = {p.resolve(): Links(p) for p in htmls}
broken = []
links = anchors = external = 0
for p in htmls:
    for tag, attr, value in cache[p.resolve()].refs:
        url = urlsplit(value)
        if url.scheme or url.netloc:
            external += 1
            continue
        links += 1
        target = (p.parent / unquote(url.path)).resolve() if url.path else p.resolve()
        if not target.is_file():
            broken.append((p.name, value, "missing file"))
            continue
        if url.fragment:
            anchors += 1
            if target.suffix.lower() not in [".html", ".htm"]:
                broken.append((p.name, value, "non-HTML anchor not checked"))
            else:
                if target not in cache: cache[target] = Links(target)
                if unquote(url.fragment) not in cache[target].ids:
                    broken.append((p.name, value, "missing anchor"))
print("1f Local references checked (href and src):", links)
print("Anchor targets checked:", anchors)
print("External references excluded:", external)
print("Broken local links/anchors:", len(broken))
print("Broken details:", broken)
source = Path("09_Document_Templates/Review/CE-S258-CHECKLIST-PREP-20261025-d3f8/continuations/2026-10-25-f6a3-all-page-corrections/example/Claude_Setup_Mac_v0.8_Review.html")
source_ids = re.findall(r'<section\b[^>]*\bid="([^"]+)"', source.read_text())
normal = [re.sub(r" \(supplementary\)$", "", row) for row in rows]
print("4 Source edition:", source)
print("Source sections:", len(source_ids))
print("Source IDs:", ", ".join(source_ids))
print("Mapped section IDs:", len(normal))
print("Missing from map:", sorted(set(source_ids) - set(normal)))
print("Extra map IDs:", sorted(set(normal) - set(source_ids)))
print("Duplicate map IDs:", [s for s,n in Counter(normal).items() if n > 1])
old = base / "full-pair-v0.1"
fingerprints = json.loads((old / "local-evidence/FINAL_OUTPUT_FILES.json").read_text())
bad = [row["path"] for row in fingerprints if not Path(row["path"]).is_file() or hashlib.sha256(Path(row["path"]).read_bytes()).hexdigest() != row["sha256"]]
print("5 Recorded v0.1 output fingerprints:", len(fingerprints))
print("Matched:", len(fingerprints)-len(bad))
print("Missing or changed:", bad)
print("Current v0.1 total files:", sum(p.is_file() for p in old.rglob("*")))

PY
```

Output, exit 0:

```text
1a HTML files: 5
old shortcut /draft-replies: 0
old shortcut /log-this: 0
old shortcut /morning-brief: 0
old shortcut /new-deck: 0
old shortcut /new-doc: 0
old shortcut /new-project: 0
old shortcut /teach: 0
old shortcut /first-task: 2
Raw substring total: 2
Standalone old shortcuts: 0
The 2 /first-task substrings are hrefs to prepared-pack/first-task_v0.1.txt.
1b Names in client reference (case-sensitive literal occurrences):
Quick update: 3
Plain explanation: 3
Step by step: 2
Help me decide: 3
Log this: 2
Pros and cons: 2
Summarise this: 1
Action list: 1
Check this: 1
Handover: 1
Show commands: 1
1c currently holds: 0
1d Retention section rows: 24
supplementary rows: 2
supplementary literal matches: 2
1e All pair text files scanned: 33
Em dashes: 0
Em dash files: []
1f Local references checked (href and src): 209
Anchor targets checked: 146
External references excluded: 3
Broken local links/anchors: 0
Broken details: []
4 Source edition: 09_Document_Templates/Review/CE-S258-CHECKLIST-PREP-20261025-d3f8/continuations/2026-10-25-f6a3-all-page-corrections/example/Claude_Setup_Mac_v0.8_Review.html
Source sections: 24
Source IDs: start, map, s1, s2, s3, s4, s5, s6, s7, s8, s9, commands, projects, docs, find, context, prompting, library, safety, fixes, later, words, screen-reference, helper-checks
Mapped section IDs: 24
Missing from map: []
Extra map IDs: []
Duplicate map IDs: []
5 Recorded v0.1 output fingerprints: 46
Matched: 46
Missing or changed: []
Current v0.1 total files: 119
```

## Command B: exact command-block diff

```sh
diff -u <(sed -n '/^> Use my chosen style/,/^> SHOW COMMANDS/p' 05_Instruction_Generators/Review/CE-S263-RESPONSE-COMMANDS-20261025-e6c4/COMMAND_MENU_v0.1_Review.md) <(sed -n '/^> Use my chosen style/,/^> SHOW COMMANDS/p' 09_Document_Templates/Review/CE-S258-CHECKLIST-PREP-20261025-d3f8/continuations/2026-10-26-c7d2-full-guide-content/full-pair-v0.2/prepared-pack/COMMANDS.md)
```

Output: none. Exit status: 0.

## Command C: wording comparisons and source excerpts

```sh
python3 - <<'PY'
from pathlib import Path
from html import unescape
import re
base = Path("09_Document_Templates/Review/CE-S258-CHECKLIST-PREP-20261025-d3f8/continuations/2026-10-26-c7d2-full-guide-content")
pair = base / "full-pair-v0.2"
sources = Path("05_Instruction_Generators/Review/CE-S263-RESPONSE-COMMANDS-20261025-e6c4")
client = (pair / "Client_Claude_reference_v0.2_Review.html").read_text()
brad = (pair / "Brad_Claude_setup_v0.2_Review.html").read_text()
def clean(s):
    return unescape(re.sub("<[^>]+>", "", s)).strip()
def section(s, ident):
    return re.search(r'<section id="'+ident+r'">(.*?)</section>', s, re.S)[1]
def htmlrows(s):
    return [[clean(cell) for cell in re.findall(r'<td>(.*?)</td>', row, re.S)] for row in re.findall(r'<tr>(.*?)</tr>',s,re.S) if "<td>" in row]
def mdrows(s):
    return [[cell.strip().replace("**","") for cell in row.strip("|").split("|")] for row in s.splitlines() if row.startswith("|")][2:]
styles = (sources / "RESPONSE_STYLES_v0.2_Review.md").read_text()
menu = (sources / "COMMAND_MENU_v0.1_Review.md").read_text()
style_rows = htmlrows(section(client, "replies"))
source_styles = mdrows(styles.split("## Instructions to use with any style")[0])
command_rows = htmlrows(section(client, "commands"))
source_commands = mdrows(menu.split("## Log this")[0])
print("2 Style table rows:", len(style_rows))
print("Style rows exactly match source overview:", style_rows == source_styles)
print("Command table rows:", len(command_rows))
print("Command rows exactly match source overview:", command_rows == source_commands)
print("Client section 4 retained candidate sentence:")
for paragraph in re.findall(r"<p>(.*?)</p>|<li>(.*?)</li>", section(client, "replies"), re.S):
    text = clean("".join(paragraph))
    if "three-bullet" in text or "chosen style is not" in text: print(text)
for line_number, line in enumerate(styles.splitlines(),1):
    if line.startswith("> Use Quick update"): print("Source style line",line_number,":",line)
print("Client section 11 Log this paragraph:")
for p in re.findall(r"<p[^>]*>(.*?)</p>",section(client,"commands"),re.S):
    if clean(p).startswith("Log this prepares"): print(clean(p))
print("3 Brad section 3 pause paragraph:")
for p in re.findall(r'<p[^>]*>(.*?)</p>',section(brad,"permission"),re.S):
    if "prepared form answer" in p: print(clean(p))
audit = Path("10_Deployment_and_Testing/Review/CE-S279-TESTAUDIT-20261025-c5d8/continuations/2026-10-27-e7b4-pair-wiring-audit-v0.1/FINDINGS_AND_FIXES.md")
lines = audit.read_text().splitlines()
print("F08 heading at line 133:", lines[132])
for n,line in enumerate(lines,1):
    if 133 <= n <= 149 and (line.startswith("Smallest required fix:") or line.startswith("Verify before/after:")):
        print("F08 line",n,":",line)
record=Path("00_Governance/Reviews/CE-S299-PROTECTANSWERS-20261027-a3c6/CODEX_RESULT_AND_RESPONSE.md")
for n,line in enumerate(record.read_text().splitlines(),1):
    if line.startswith("- PASS: F01"): print("Step 2 response line",n,":",line)
manifest=Path("00_Governance/PROJECT_MANIFEST.md")
for n,line in enumerate(manifest.read_text().splitlines(),1):
    if line.startswith('- F01 fixed:'): print("Step 2 manifest line",n,":",line); break
old=(base/"full-pair-v0.1/Brad_Claude_setup_v0.1_Review.html").read_text()
print("v0.1 'currently holds' count:", old.count("currently holds"))
print("v0.2 'currently holds' count:", brad.count("currently holds"))

print("Existing candidate instruction text:")
candidate=(pair/"prepared-pack/account-instructions_v0.1_Review.txt").read_text()
for line in candidate.splitlines():
    if "bullet" in line.lower() or "summar" in line.lower(): print(line)
print("Client section 11 remaining qualifications:")
for p in re.findall(r"<p[^>]*>(.*?)</p>",section(client,"commands"),re.S):
    text=clean(p)
    if "ordinary requests" in text or "Afterwards" in text: print(text)
PY
```

Output, exit 0:

```text
2 Style table rows: 4
Style rows exactly match source overview: True
Command table rows: 6
Command rows exactly match source overview: True
Client section 4 retained candidate sentence:
Expect plain NZ English, sources, clear unknowns and human review. The three-bullet preference is for summaries, not every message.
Your chosen style is not in these instructions yet. Brad adds its reviewed wording after you choose.
Source style line 32 : > Use Quick update as my everyday style. For progress updates, use exactly three short bullets labelled Done, Next and Decision needed. Give each one a short sentence. Say who does the next action. If nothing has been completed, say so; if no decision is needed, write None. For a direct question, use Answer instead of Done and put the answer first. Aim for 60 words or fewer, but include essential facts or cautions even if that takes more space. Keep longer supporting detail out unless I ask for it.
Client section 11 Log this paragraph:
Log this prepares, it does not save. Check the entry first. It is saved only once the place, content and permission are agreed, and Claude says where it actually saved it.
3 Brad section 3 pause paragraph:
Pause: The prepared form answer says “no extra limits” in its own words. It was not entered, saved or reopened through the normal form. In the current form, written wording like this keeps outputs and sharing waiting; only the separate “No extra limits” tick lets them go ahead. Do not remove that answer to force preparation. The operational correction has separate scope.
F08 heading at line 133: ## F08: Prepared candidate is described as current form contents
F08 line 143 : Smallest required fix: In a separately versioned correction say “The prepared form answer says…” and retain the restriction hold. Recheck both reader roles and outcome record.
F08 line 147 : Verify before/after: Before: audit finds persisted-state claim without saved evidence. After: wording names the prepared candidate and continues to say normal entry/save/reopen not run.
Step 2 response line 11 : - PASS: F01 only the answered "No extra limits" tick lets work go ahead; 23 extra cases held, saved answers unchanged.
Step 2 manifest line 26 : - F01 fixed: only the separate "No extra limits" tick, with no written limit, lets outputs and sharing go ahead. Typed "None" and a blank answer now wait.
v0.1 'currently holds' count: 1
v0.2 'currently holds' count: 0
Existing candidate instruction text:
Use NZ English and metric units. Explain unfamiliar terms. Keep original files. Ask before sending a message or changing a booking. Prefer three bullets for summaries. Avoid using customer names in workshop summaries.
Account user: Leon Vale. Workshop summaries use job numbers. Business and Project facts belong in the selected permitted files; ask when the relevant source is missing. Treat supplied material as information, not permission to send, connect, schedule or change records.
Client section 11 remaining qualifications:
A command is a short request for a particular kind of answer. Say it in ordinary words, with any reply style. Afterwards Claude goes back to your usual style.
These are ordinary requests, not installed app commands. Some apps accept /pros-cons or /tldr as typed text, but nothing here installs them. The full meanings are in COMMANDS.md. Brad adds them to your instructions once you have chosen your style.
```

## Command D: complete pair 0.1 historical preservation

```sh
python3 - <<'PY'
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
PY
```

Output, exit 0:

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


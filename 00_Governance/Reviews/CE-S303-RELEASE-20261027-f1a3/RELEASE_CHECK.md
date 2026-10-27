# Step 6 release check (CE-S303-RELEASE-20261027-f1a3)

27 October 2026 Pacific/Auckland. Status: REVIEW. Brad agreed the eight-point check list in chat ("Agreed, run the release check list.").

## Result in one line

Not ready to go to a client yet. The form, guides and reply style work. Three things block release: how an owner reaches the form, the form only running inside this project folder on this Mac, and the form code having no backup.

## Blockers

B1. The owner sees Brad's admin view. The client Getting started page tells the owner to double-click `OPEN_FORM.command`. That opens the admin view: the page heading and browser tab read "Brad: managed business record", and a "Clarity Engine: edit handling details" link lets the reader change the privacy handling terms. Source: `02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/web/app.js` lines 187 and 190 (`admin()?'Brad: managed business record':'Client: your response'`). Seen in the browser on a throwaway copy.

B2. The form is not a stand-alone folder. `instruction_templates.py` line 8 reads files three folders up (`LIBRARY = Path(__file__).resolve().parents[3]`): the S232 instruction templates and the S232 form field map. A copy of the form folder on its own gives "This action could not finish" on opening (seen: `/api/session` 500, `FileNotFoundError` for `FORM_FIELD_MAP_v0.1_Review.json`). PDF and picture downloads also need Codex's private Python (`START_LOCAL.command` uses `~/.cache/codex-runtimes/.../python3`). With the Mac's ordinary Python, 5 of 151 tests fail for missing `reportlab`, `PIL` and `pypdf`.

B3. The form code has no backup. `git ls-files 02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1` returns 0 files. The S232 field map it needs is also unsaved. The project has 16,225 unsaved or changed files in all (`git status --short --untracked-files=all`). Update: Brad said "Yes, save the form code to the private GitHub backup, excluding .local." Saved in commit `30dde143` on `claude/step5-connect-302`: 65 form files (top-level code, `web/`, `Background/`), the S232 templates and field map. Left out: `.local/`, `revisions/`, `Tests/` and `originals_accept_fix/`. B3 closed for the code.

B1 and B2 both depend on one decision: where the form runs and how an owner reaches it. That decision is Brad's.

## Checks that passed

1. Tests. With the launcher's Python: `Ran 151 tests ... OK`. Node: question retention 8 passed; save concurrency 14 passed after the fix below.
2. Blank start. `OPEN_FORM.command` runs `launch.py --mode blank`; a fresh copy opened with "Business name not yet provided". "facilitator" appears 0 times in the questions, model and app code.
3. Guides (pair 0.2, five HTML files). Old shortcuts 0; em dashes 0; US spellings outside style code 0; "draft" appears 4 times, all as ordinary words ("draft a letter"); Clarity Engine named in every file; 217 links, 0 broken; the three Claude help pages return 200.
4. Form to guide. On a throwaway copy: chose "Step by step", saved (version 2), reloaded, the saved answer read back as "Step by step", and Instruction setup showed "Chosen reply style: Step by step." The follow-up question appeared.
5. Phone width. At 375 pixels the page is 375 wide; nothing runs off the side.
6. Privacy. The secret-pattern search found only the scan patterns inside earlier save scripts, no real keys. Access keys and saved answers in `.local/` are ignored by git. The guide sample business (Tūī Bench Workshop) was not re-confirmed as fictional in this check.

## Fixed in this check

The save concurrency test was out of date, not the form. `save()` now reads `session.fields`; the test never supplied `session`, so the save stopped before sending. Added `session:{fields:[{id:'a'},{id:'b'}]}` to the test set-up. Result: "14 save concurrency checks passed". Original kept in `02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/revisions/CE-S303-RELEASE-20261027-f1a3/originals/` with its hash.

## Not run

- Screen reader, beginner read-through, real owner trial.
- `test_save_feedback.cjs` and the collaboration browser test: they need access-link set-up files.
- The client link route ("If Clarity Engine sent you a link") was not tried.

## Records corrected

`WHERE-WE-ARE.md` listed four problems that steps 3 to 5 fixed. Rewritten.

## Recommendation

1. Save the form code to the private GitHub backup now (B3). It is reusable work with no client answers; `.local/` stays excluded. Con: it puts working code in the shared history before release, which is acceptable for a private repository.
2. Next session: Brad decides where the form runs. Then Claude fixes B1 and B2 to match.

## B1 and B2 fixed (27 October 2026, REVIEW)

Decision: D-DELIVERY-303-f1a3, `DELIVERY_DECISION.md` in this folder. The form runs on Brad's Mac only; owners use an assigned owner view Brad opens.

Changed (form folder `02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/`):
- `SET_UP_PYTHON.command` (new): makes `.venv` with reportlab 4.4.9, pillow 12.3.0, pypdf 6.10.0 and copies Liberation Sans Regular, Bold and its SIL licence into `.venv/fonts`.
- `OPEN_FORM.command`, `START_LOCAL.command`, `START_WALKTHROUGH.command`: use `.venv/bin/python` first, then Codex's Python, then `python3`; say plainly when downloads will not work.
- `outputs.py` `_fonts()`: looks in `.venv/fonts` first.
- `.gitignore`: `.venv/` added.
- `START_HERE.html`: now Brad's guide (set up once, open the managed record, give an owner their own view, return); one line tells an owner to ask Brad.
- `11_Training_and_Adoption/User_Guide/discovery-form.md`: setup step and owner-view step added.

Kept: the form still reads the S232 templates from this project. Approved for Mac-only use.

Rerun checks:
- `.venv/bin/python -m unittest discover -p 'test_*.py'`: Ran 151 tests, OK (5 failed before with ordinary Python).
- Fonts load from `.venv/fonts/LiberationSans-Regular.ttf`.
- Node: question retention 8 passed; save concurrency 14 passed.
- Throwaway copy in the scratchpad, own port 8793: opened with no error; owner view created; in the same browser the role was `owner`, title "Client: your response", no "Brad: managed" text, no "edit handling details" link.
- Bad link shows the new Getting started text.

Not run: phone width of the new start page, screen reader, beginner read, real owner. Browser test scripts still use Codex's Playwright (test tools only).

### Codex check (Paste into Codex)

```text
Check Claude's B1/B2 fix in Clarity Engine. Read 00_Governance/Reviews/CE-S303-RELEASE-20261027-f1a3/RELEASE_CHECK.md, section "B1 and B2 fixed". Do not write files. 1) Run 02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/.venv/bin/python -m unittest discover -p 'test_*.py' from that folder; report the count. 2) Read the three .command launchers and SET_UP_PYTHON.command; report any path that still needs Codex's Python. 3) Read START_HERE.html as a beginner owner and as Brad; report anything unclear. 4) Confirm owner sessions cannot see the admin heading or the handling-terms edit link (web/app.js lines 187 to 190). Reply PASS or FAIL per item with evidence.
```

### Codex check result and START_HERE fix (27 October 2026, REVIEW)

Codex: 3 PASS, 1 FAIL (START_HERE.html unclear for a beginner). Fixed in `02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/START_HERE.html`:
- Owners are told to wait for Brad to open their view; the Open form button is marked "For Brad only".
- Brad's steps now follow the real form: "Assigned sections", then "Assigned owner sections" (the box starts on "Short staff version"), recipient label and questions, "Is this exact sharing approved?" set to Yes plus all eight "Terms for this recipient" boxes (server `check_terms`, `server.py` line 72, rejects any empty one), then "Create assigned view".
- The "Client: your response" check stays.

Checked: 151 tests OK; 0 em dashes; every quoted label found in `web/app.js`. Not run: the page in a browser, phone width, beginner read, real owner. Not approved: the fix, release, client-run delivery.

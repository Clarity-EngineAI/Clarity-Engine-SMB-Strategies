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

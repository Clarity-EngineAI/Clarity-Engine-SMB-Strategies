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

## Remaining release checks (27 October 2026, REVIEW)

Brad approved the start page fix earlier (D-BLOCKERFIX-APPROVED-303-f1a3). This section records the checks that were still open. Nothing here approves release.

### Result in one line

The start page reads clearly and fits a phone. Brad's steps match the form. Release to a client still waits on four human checks nobody has run.

### Run this session

1. Start page in a browser. Served on a spare local port (8797, since stopped) so the stylesheet loaded. The page shows the heading, the owner "please wait for Brad" line, the "For Brad only" Open form button and both step lists. The Open form button cannot connect on a plain file server; that is expected, because the real form server was not running.
2. Phone width, 375 px. `innerWidth` 375, `scrollWidth` 375, no element past the right edge, button 44 px high. A first reading (scrollWidth 1995) was wrong: the file-view snapshot did not load the stylesheet. It was discarded.
3. Steps match the form. Every label the page quotes was found in `web/app.js`: "Assigned sections", "Assigned owner sections", "Short staff version", "Recipient label", "Questions this person may answer", "Is this exact sharing approved", "Terms for this recipient", "Create assigned view", "Client: your response". This checks the words exist, not that the buttons work in that order.
4. Client link route. Not tried again this session. The earlier throwaway-copy run (B1 and B2 fix) created an owner view, opened it in the same browser and saw role `owner`, "Client: your response", and the new Getting started text for a bad link. The old "If Clarity Engine sent you a link" wording no longer exists on the page.

### Still not run

- Screen reader read of the start page and form.
- Beginner read-through by someone who is not Brad or Claude.
- Real owner trial on Brad's Mac with Brad opening their view.
- Sample business (Tūī Bench Workshop) not re-confirmed as fictional.
- `test_save_feedback.cjs` and the collaboration browser test, which need access-link set-up files.

### Recommendation

Do not release to a client yet. Run one real owner trial on Brad's Mac, with Brad following START_HERE.html step by step. It covers the beginner read, the owner link route and the Brad steps at once, and it costs about 30 minutes. Fix what it finds, then ask for release approval. Main reason: every other check passes, so the owner trial is the only way left to find a real problem. Trade-off: it needs a willing owner and Brad's time; a screen reader check can follow later without blocking the trial.

Decision for Brad: confirm the owner trial as the next step. Approval of this record does not approve release, client-run delivery, account instruction text or publication.

## Simulated client trial (helper agent playing an owner), 27 October 2026

This is a pretend run on a throwaway copy, not a real owner trial. The helper logged 20 findings (T1 to T20) in its scratchpad file. Claude checked what it could against the form source. Nothing was fixed in this pass.

### Confirmed in the source

- T1 (missing library files): `instruction_templates.py:8` finds the library three folders above the form. The 3 files it needs exist and are tracked in git here. Safe on Brad's Mac in place. Fails with a vague message if the form is moved or copied alone.
- T2 (START_HERE steps incomplete): `START_HERE.html` has no step for accepting the terms, ticking "No extra limits", saving the answers, or setting sharing to Yes in section 1. Brad would hit these as errors in the helper's run.
- T8 (no warning for IRD numbers or passwords): the form has only hint text (`web/app.js:216`, `model.py:43`). No pattern check found.
- T9 (hints that point at nothing): the wording is in `model.py` lines 41, 43, 48 and 59.
- T12 ("Optional permissions: recording, AI and sharing"): at `web/app.js:222`.
- T14 (two contact emails): `policies.py` gives brad@ and the rest of the form gives support@.

### Helper claims not yet reproduced by Claude

- T5 and T6: Brad cannot read an owner's answers until the owner says Yes to sharing and ticks "No extra limits". These sit in a collapsed block marked "Optional".
- T7: owner answers never reach Brad's report or Instruction setup. The source has the hint "Review returned answers before choosing what to add here" (`web/app.js:188`) but a search found no button that adds them. Not seen in a browser by Claude.
- T3, T10, T11, T13, T15 to T20: not reproduced.

### Held up well (helper's report, not reproduced)

No admin items shown to the owner. Odd characters saved safely. No sideways scroll at 375 px. No em dashes.

### Not tested

Download buttons, recovery copies, revoke access, real typing, screen reader, other browsers, Brad's own copy.

### Recommendation

Do not release. T6 and T7 mean an owner's answers may never reach Brad, which is the point of the form. Fix order: (1) START_HERE prerequisites (T2), (2) make the sharing question required and plain (T6), (3) decide how owner answers reach Brad's record (T7, a bigger change). The real owner trial would meet T2 and T6 straight away, so fix (1) and (2) first. Release, client-run delivery, account instruction text and publication stay unapproved.

### Fixes after the simulated trial (T2, T3 naming, T6), 27 October 2026

- `START_HERE.html`: new step "Get your own record ready first" (accept terms, sharing Yes, No extra limits, Save, use saved version). New step "Tell the owner about the sharing choice". The list to leave empty is now named.
- `web/app.js`: the permissions block is renamed "Your permission choices: recording, AI and sharing" (no longer "Optional"), opens by default, and the sharing question now says Brad cannot read the answers until the owner chooses Yes.
- `server.py`: the "Sharing is on hold" message now says what the record owner must do in section 1.
- Checked: 151 Python tests OK; Node retention 8 and concurrency 14 passed; block seen open with new title and hint in a browser on a throwaway copy.
- Not changed: sharing is still not forced (Discuss first is still allowed). T7 (owner answers reaching Brad's record) is untouched and needs Brad's decision. Not retried: the full START_HERE steps end to end.
- Next: the real owner trial on Brad's Mac (Brad's action).

## Real owner trial on Brad's Mac (27 October 2026, partly done)

Done: Brad ran the real steps with made-up details (OPEN_FORM.command, own record, owner view, owner answers). Claude noted each stumble. Stopped at the last check (Brad reading the owner's answers) when the session was closed. Nothing was fixed in the form during the trial. Not approved: release, client-run delivery, account instruction text, publication.

What worked: the form opened; own record set up; owner view created (after a restart of the setup, see F6); owner link showed "Client: your response" with only 2 sections and no admin parts; owner accepted terms, chose sharing Yes, ticked No extra limits and saved answers (saved version 2).

### Blocking findings (fix before any release)

- F1 (this is T6, now reproduced and explained). The owner typed text in "Are there any limits on these uses?" and ticked "No extra limits". The form saved both without a warning. Brad's "Review permitted returned answers" then did nothing visible. The error ("Recorded information limits need clarification...") appeared only at the top of the page, off screen. Cause: `model.py` `check_restrictions` (line 319) blocks sharing when any limit is written, even with the tick. Fix: warn the owner at the box, and show errors next to the button that caused them.
- F2 Owner dead end. After the last section is saved there is no "you are finished" message and no instruction to tell Brad. Brad: "i have no idea what to do."
- F3 Setup breaks if Brad saves his own record part-way (web/app.js about lines 426 and 456). "Create assigned view" then fails with three stacked warnings, and the recovery on the start page ("Review saved settings", then "Use this saved version for my setup") did not clear it. Only discard, reload and redo worked.

### Small fixes (wording and layout; not yet made)

- F4 Opens on section 2 with a "Saved." banner and "Saved version 1" before anything is saved.
- F5 "Assigned sections" is the last item (13) in the left list and off screen. START_HERE step does not say so.
- F6 "Terms for this recipient" boxes start blank although Brad's own terms are filled (`assignmentDefaults`, web/app.js about line 401). Prefill them.
- F7 "Help contact" and "Contact" should both read "Support contact" (Brad's request).
- F8 "Save the master answers..." (web/app.js line 453): say "your own answers".
- F9 Odd question names in the owner picker: "Earlier location choice", "Which other part?".
- F10 No "Back to top" link at the bottom of the form (Brad's request).
- F11 Red "Setup has unsaved or unconfirmed work." reads like an error; the red banner at the top stays after the problem is fixed.
- F12 After a view is created, the Create button stays and an empty heading "Explicitly permitted diagram downloads" shows.
- F13 Owner first screen shows "Business name not yet provided", "Saved version 0" and "Version 0 . Assigned record", which mean nothing to an owner. The "Question detail" box may not belong in an owner view.
- F14 "Have you used AI before?" was in the question list but did not show for the owner. Unchecked whether Brad ticked it.

### Bigger changes, for Brad to decide (one recommendation each)

- B1 Retention ("How long it is kept") should be a short list, not a blank box. The options are Brad's call because they set what a client is promised. Recommendation: offer 3 options, "Until the setup is finished", "For the months of support agreed", "Until the owner asks for deletion", and keep a free-text option.
- B2 A short start form for client name, business name and contact details that fills the other places. Recommendation: do it after F1 to F3, as its own task.
- T7 Owner answers do not reach Brad's report or Instruction setup. Read in the code: this is by design ("Client responses stay separate"). Brad sees them read-only through "Review permitted returned answers" and copies across by hand. Not tested end to end because of F1. Recommendation: keep the separation and add a "Copy into my record" step, as its own task after F1 to F3.

### Not tested

Brad reading the owner's answers (blocked by F1); T7 end to end; the owner path with the limits box left empty; screen reader; a real owner (Brad played one).

### Recommendation

Do not release. Fix F1, F2 and F3 first, then repeat only the owner part and the "Review permitted returned answers" check on Brad's Mac. The small fixes (F4 to F14) can go in the same pass.

## Fixes after the real owner trial (27 October 2026)

Status: REVIEW. Brad has not yet approved these fixes. Code: `02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/web/app.js`. Originals kept with hashes in `revisions/CE-S303-RELEASE-20261027-f1a3/originals_owner_trial_fix/` (app.js, model.py; model.py was not changed in the end).

- F1 fixed in the page, not the rule. The safety rule in `model.py` `check_restrictions` stays: a written limit still holds sharing. New: the owner sees a warning right under the limits box as soon as they type there, and a stronger one if they also tick No extra limits. Brad's buttons on each assigned view ("Review permitted returned answers", "Open shared response", "Revoke access", downloads) now show their error next to the button instead of only at the top of the page.
- F2 fixed. An owner or staff member on their last section sees "Finished?" and an "I have finished" button. It saves, then says "Thank you, you are finished", asks them to email Brad, gives the support email and says they can close the tab.
- F3 fixed. Cause: the new-view setup remembered the record version from when it was started, so Brad's own save made the server reject it as out of date (`server.py` line 335). Now a successful save in the same tab moves the unfinished setup to the new version. An unconfirmed earlier request keeps its own version.

Checks run: `node --check web/app.js` OK; Python `Ran 151 tests ... OK`; `16 save concurrency checks passed` (the test set-up gained `assignmentDraft:null`, plus 2 new F3 checks); `8 question retention checks passed`.

Not tested: none of the three fixes was seen in a browser. The "Thank you" message may reset to "Finished?" if the page redraws itself after a shared save. The earlier "Use this saved version" recovery was read but not reproduced. F4 to F14, B1, B2 and T7 are not done.

Next: Brad repeats the owner part on his Mac (leave the limits box empty, save, press I have finished, then read the answers with "Review permitted returned answers"), and tries one save part-way through a new view setup.

## Repeat owner trial (28 October 2026, stopped at step 2)

Brad on his Mac, made-up details. Claude guided in chat and read the code; nothing was changed.

- Step 1, open the form: worked.
- Step 2, save part-way then create an owner view (F3): partly checked. First try: after saving, the new view setup was empty ("New assigned view: Not created."). Cause not found; the setup is only lost if the tab reloads or closes (`web/app.js` keeps it in `assignmentDraft`, cleared only by discard or create). Second try, same tab: "Owner test 2" and the owner choice stayed after a save. Pressing "Create assigned view" then failed with the top banner "Setup was not confirmed saved. Fill the information, purpose, readers, storage, keeping period, restrictions, help contact and alternatives first." This is F6 (blank terms boxes), not F3. F3's server version check was not reached, so F3 is still not proven.
- Steps 3 to 5 (F1 warning, F2 "I have finished", reading returned answers): not run.

New findings:
- F15 The "Create assigned view" error shows only in the top banner, not next to the button. The F1 fix covered the buttons on existing views only.
- F16 The banner says "not confirmed saved" when nothing was sent; the real problem is empty boxes. Say which boxes are empty.
- F17 Brad: "the whole workflow here is a bit confusing and not very intuitive." The new view setup asks for eight terms boxes with no prefill and no sign of which are required.

Brad also expected F4 to F14 (including F7 "Support contact" and F10 "Back to top") in the reopened form. They were not made in S303; the section above says "F4 to F14 ... are not done". The S303 recommendation said they "can go in the same pass", and that pass did not include them.

Recommendation: stop the trial. Fix F4 to F17 in one pass, with F6 (prefill terms from Brad's own) first, then repeat the owner part from step 2.

## Small fixes made (28 October 2026, F4 to F17)

Status: REVIEW. Brad has not approved these fixes. Code: `02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/` (`web/app.js`, `web/index.html`, `web/style.css`, `server.py` one message, `START_HERE.html`, `test_save_feedback.cjs` one expected text). Originals kept with hashes in `revisions/CE-S303-RELEASE-20261027-f1a3/originals_small_fixes/`. `model.py` not changed; its safety rules stay.

- F6 fixed. A new view's terms start as a copy of Brad's own saved handling details. Seen in a browser: Purpose and Support contact were filled.
- F15 fixed. Errors from "Create assigned view" and "Save proposed terms" show right under that button, not in the top banner. Seen in a browser.
- F16 fixed. Before sending, the form names each empty needed box ("Nothing was sent. Fill these boxes first: Recipient label, Questions this person may answer."). A refused request no longer says "not confirmed saved". Seen in a browser.
- F17 fixed. Needed boxes say "(needed)". Terms sit in a folded box that says "copied from your own handling details" and opens itself if a box is empty. Sharing extras sit in a folded "Optional" box. START_HERE step updated.
- F7 fixed. "Help contact" and "Contact" now read "Support contact" (form, handling details, server message). Seen in the owner view.
- F10 fixed. "Back to top" link at the bottom of every page. Seen in a browser.
- F11 fixed. Header note now reads "Setup not finished yet." in grey. Error banners at the top have a Close button. Setup errors no longer go to the top banner.
- F12 fixed. After a view is created, the form shows the link and "Set up another view" instead of a second Create button. The diagram download box is hidden when there are no workflows, and renamed "Workflow diagrams this owner may download". Seen in a browser.
- F4 fixed. After "Accept and begin discovery" the banner says "Your agreement is saved. You can start answering the questions now." The header says "All changes saved" instead of "Saved version 1". Seen in a browser. Opening on section 2 after accepting is kept on purpose.
- F5 fixed in START_HERE: "It is the last item in the section list, so scroll down the list to find it." The list order is unchanged.
- F8 fixed. "Save the master answers..." now reads "Save your own answers first (Save answers, top right), then create the view."
- F9 fixed in the picker only. The retired "Earlier location choice" is no longer offered. "Which other part?" now says when it shows. Labels in `model.py` unchanged.
- F13 fixed. Owners and staff no longer see "Business name not yet provided", the version line or the "Question detail" switch. They now see every assigned question, including follow-up ones that the short route used to hide. Seen in a browser.
- F14 checked, nothing to fix. With "Have you used AI before?" ticked, the owner view showed "Experience with AI". The trial view most likely did not have it ticked.

Checks run: `node --check web/app.js` OK; private Python `Ran 151 tests ... OK`; `16 save concurrency checks passed`; `8 question retention checks passed`. Browser: a throwaway copy in the scratchpad with made-up details. Brad's .local records were not touched.

Not tested: `test_save_feedback.cjs` (needs access-link set-up files, as before); phone width; screen reader; F1 to F3 in a browser; the owner part on Brad's Mac. The prefilled terms copy Brad's details at the time the setup starts, so if he changes his own terms after that, the new view keeps the older copy.

Next: Brad repeats the owner part from step 2 on his Mac, then approves or rejects F1 to F17.

## Second repeat owner trial (28 October 2026, steps 2 to 5)

Brad on his Mac, made-up details (owner view "Owner test 3", owner typed "Doug's Haberdashery"). Claude guided in chat and read the code; nothing was changed.

- Step 2, save part-way then create an owner view (F3, F6, F15 to F17): worked. Brad saw "Assigned view created for Owner test 3. Its recipient makes their own information choices." and the new view in "Existing assigned views". Brad did not check whether the terms boxes started filled; the create succeeding means they were not blank (F6).
- Step 3, owner types a limit and sees the warning (F1): not run. Brad ticked "No extra limits" without typing a limit first, so the warning had no chance to show. F1 is still untested in a browser.
- Step 4, owner ticks No extra limits, saves, presses "I have finished" (F2): worked. Owner view showed "Thank you, you are finished", "Your answers are saved. Please email Brad to say you have finished, so he knows to read them." and "All changes saved" in the header.
- Step 5, Brad uses "Review permitted returned answers": failed first, then worked. First try: the Owner test 3 buttons were gone and the page said "This action is available only in the Clarity Engine managed record." Cause (from the code, `server.py` line 273 and the single cookie `ce_session_<port>` set at line 208): the owner link was opened in the same browser profile, which replaced Brad's sign-in with the owner's. Retry after reopening with OPEN_FORM.command: worked. Brad saw "Separate respondent answers", "Respondent version 2. These do not replace owner answers." and all five answers (Doug's Haberdashery, Seels knick-knacks, Business premises, Auck, South Auck).
- Support contact: seen. The owner view's left column shows "Support" with support@clarityengine.co.nz.
- Back to top: not seen in Brad's screenshot of the owner view. Not checked further.

New findings:
- F18 Brad filled in "Your business" in his own record and expected those answers to appear in the owner view. They did not: owner answer boxes always start blank, and Brad's answers only travel if he ticks them under "Owner answer sections explicitly approved for this recipient", where they show as read-only context. Working as built, but nothing tells Brad this. Choice for Brad: should owner boxes start with his answers filled in, for the owner to change?
- F19 Brad: "the difference between the client's version and my version is a bit confusing... I often don't know which one I'm looking at." The only clue is a small box at the top ("Client: your response" or "Business: Paul's Plumbing"). Recommended: a clear visual difference for Brad's view, such as a coloured band saying it is Brad's Clarity Engine view.
- F20 Opening an owner link in the same browser profile silently signs Brad out of his own view. His tab still looks like his view, but his actions fail with "This action is available only in the Clarity Engine managed record." The only warning is the small line "Use separate browser profiles for different people." Recommended: when the sign-in changes under an open tab, say so plainly and tell Brad how to get back (reopen OPEN_FORM.command).

Result: F2, F3, F6 and F15 to F17 worked in this trial. F1 untested. F18 to F20 are new and wait for Brad. Not approved: F1 to F20, release, client-run delivery, account instruction text, publication. B1, B2 and T7 still wait for Brad.

## View confusion fixes (28 October 2026, F18 to F20)

Brad confirmed the recommended path in chat ("Confirm the recommended path"). Files changed: `02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/web/app.js` and `web/style.css`. Originals with hashes: `02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/revisions/CE-S303-RELEASE-20261027-f1a3/originals_f18_f20/` (`SHA256.txt`).

- F19 fixed. Brad's view now has a dark band across the very top: "Brad: your Clarity Engine view. Your client does not see this screen." Owner and staff views have no band. Seen in a browser on a throwaway copy (band on Brad's view, absent on the owner view).
- F20 fixed. When Brad's tab and the browser's sign-in no longer match (for example an owner link was opened in the same browser), the tab now says: "This browser is now signed in to a different view, so this screen is out of date and your actions will fail. Close this tab and reopen your own view (Brad: use OPEN_FORM.command)." It checks when the tab is clicked back into. The one-sign-in-per-browser safety is unchanged. The failed-action message "available only in the Clarity Engine managed record" is replaced by the same sentence for Brad. After creating an assigned view, the advice "Open this link in a private window or a different browser profile. Opening it in this window signs you out of your own view." now shows in bold above the link. Seen in a browser: opened an owner link in a second tab, then the first tab showed the notice. Not seen: the replaced failed-action message (code path only).
- F18 explained, no behaviour change. Owner boxes stay blank. Under "Questions this person may answer" the setup now says: "The owner answers these in their own blank boxes. Your own answers do not appear there unless you tick them as shared context below, and then they are read-only." Seen in a browser.
- F1 now tested. In the owner view, typing "Keep our supplier prices private" in the limits box showed "You wrote a limit. Brad will talk it through with you before he reads or uses your answers. If there is nothing to leave out, clear the box and tick No extra limits."
- Back to top in the owner view: clicking it returned the page from 2134 px down to the top.

Checks run: `node --check web/app.js` OK; private Python `Ran 151 tests ... OK`; `16 save concurrency checks passed`; `8 question retention checks passed`. Browser: throwaway copy in the scratchpad on port 8795 with made-up details (since stopped). Brad's .local records were not touched.

Not tested: `test_save_feedback.cjs` (needs access-link set-up files, as before); phone width of the new band; screen reader; the check when the browser window regains focus on Brad's real Mac (here the focus event was triggered by script); the owner part on Brad's Mac. A tab left in the background will only notice a sign-in change when it is next clicked into.

Not approved: F1 to F20, release, client-run delivery, account instruction text, publication. B1, B2 and T7 wait for Brad.

Next: Brad opens the form on his Mac, checks the band, and approves or rejects F1 to F20.

## Approval walk-through, checks 1 and 2 (28 October 2026)

Brad on his Mac, made-up details. Nothing in the form was changed.

- Check 1, dark band (F19): passed. Brad saw "Clarity Engine view" at the top of his view.
- Check 2, advice above the owner link (F20): passed. After creating "Owner test 4", the bold advice showed above "Open Owner test 4", with "Set up another view" below it.

New findings from Brad (not fixed; for a later tidy-up pass):
- F21 The instruction at the top of the Assigned sections page is ambiguous. Brad wants something simple like "Select the questions the client will answer."
- F22 No quick way up and down the page. The "Back to top" link from F10 is a plain link at the very bottom of the page (`web/index.html` line 33), so Brad cannot see it while scrolling and had to scroll by hand. F10 does not meet what Brad wanted. He wants a way to jump up and down from anywhere on the page.
- F23 Layout and wording of the Assigned sections page are not intuitive (see Brad's screenshot of "Owner test 4"). Goal: a person who does not know what to do can follow it. Needs a tighten-up of instructions and layout, not just wording.

Not approved: F1 to F20, release, client-run delivery, account instruction text, publication. Check 3 (owner link in a private window) still to run.

### Check 3 (28 October 2026)

- Check 3, owner view has no band (F19): passed. Brad's screenshot of the owner view shows the Clarity Engine logo, "Business Discovery" and "Client: your response" with "Response: Owner test 4". No dark band.
- F24 (new, from Brad, not fixed): "Client: your response" reads like a single response. Wording should be familiar and obvious for non-technical people, without talking down. Brad's example: "Client form - your answers". Add to the F21 to F23 tidy-up pass.

Not approved: F1 to F20, release, client-run delivery, account instruction text, publication.

### Decision (28 October 2026)

Brad confirmed the recommended path in chat ("Confirm the recommended path", D-F1-F20-DECIDED-303-f1a3).
- Approved: F1 to F9 and F11 to F20, as seen on his Mac or on the throwaway copy. Scope: those fixes only.
- Rejected: F10 (Back to top). It does not give a quick way up and down; folded into F22.
- Open, for the style guide pass: F10, F21, F22, F23, F24, and Brad's point that the form lacks visual hierarchy ("really just words").
- Brad directed that the next task applies the current design guide to the form in one pass: `00_Governance/Sessions/Prompts/2026-10-28-303-f1a3_APPLY_STYLE_GUIDE_TO_FORM.md`.
- Not approved: release, client-run delivery, account instruction text, publication. B1, B2 and T7 wait for Brad.

Update (28 October 2026): Brad confirmed the brand basics are settled first, then the form pass. Prompts: `00_Governance/Sessions/Prompts/2026-10-28-304-9d2c_BRAND_BASICS.md`, then `00_Governance/Sessions/Prompts/2026-10-28-303-f1a3_APPLY_STYLE_GUIDE_TO_FORM.md`.

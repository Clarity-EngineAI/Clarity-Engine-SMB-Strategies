Clarity Engine full review, part 2: findings for Codex to check

Folder: /Users/admin/Developer/____Clarity Engine Business Setup/00_Governance/Reviews/CE-REVIEW-CLAUDE-FULL-P2-20261027-d8da
Review ID: CE-REVIEW-CLAUDE-FULL-P2-20261027-d8da (27 October 2026, Claude, read-only)
Merges part 1: CE-REVIEW-CLAUDE-FULL-20261027-k7m2

Important limit first: this part stopped early at the context limit (about 151k tokens). It read app.js in full (long lines read up to 260 to 400 characters each), the server save code and policies.py, and settled the three part 1 open points. It did NOT review the approval records (S251, S257, S278, S285, S293, S297, S263, S264), the wider scope documents, the guide pair and map, the skill, or most of outputs.py, full-questions.json, index.html, rehearsal.py, launch.py and the test lists. No tests were run. Nothing was changed outside this folder.

FORM below means 02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/

Labels: NEW (found in this review), RECORDED (already in S296 audit or handover), UNVERIFIED (reasoned from code, not tested).

1. A failed save can be made permanent by the user's own retry, and the user is told someone else saved (RECORDED F06, extended; UNVERIFIED, high)
- Code: FORM/server.py:38-48 Store.save. The insert runs, then "self.db.commit();return incoming". There is no rollback. One connection serves all writes (server.py:19 "self.db=sqlite3.connect(path,check_same_thread=False)").
- Browser: FORM/web/app.js:486 on failure sets "managedSaveError=e.network?'Offline':'Save failed'" and leaves record unchanged, so the retry at app.js:474 sends the old revision ("api('/api/save',{revision:payload.revision,...").
- Path: if the failed commit leaves the transaction open, server.py:42 compares the old revision with the uncommitted new one, the revisions differ, and server.py:43 inserts a conflict row and calls "self.db.commit()". That commit also makes the "failed" revision durable. The user then sees "Another copy has been saved". Any other write that commits (server.py:31 set, :34 update_assignment, collaboration writes) has the same effect.
- Caveat: an injected commit failure leaves the transaction open; some real SQLite failures roll back by themselves. So the exact real-world trigger is unconfirmed.
- Smallest fix: rollback on any exception inside Store.save (as F06 proposes).
- Trade-off: none beyond F06. Dependency: none.
- Authority: Brad, bounded F06 repair. The test below also needs Brad's authority to run.
- Check: extend the F06 test. Inject a commit failure, then call save again with the same old revision, then open the database with a new connection. Before repair: revision advanced and a conflict row exists. After repair: revision unchanged, no false conflict.

2. Revision and acceptance record are written in two commits (NEW in part 1, code-evident, medium)
- FORM/server.py:257-260: store.save commits, then a separate acceptance insert and commit. FORM/collaboration.py:224-238 does both in one transaction.
- Effect: a failure between them stores answers with no acceptance row.
- Fix: one transaction with rollback, inside the F06 repair. Authority: Brad, with F06. Check: inject failure on the acceptance insert; revision must not advance.

3. "No extra limits" depends on exact words in two places (RECORDED F01 plus NEW second gate, high for F01 scope)
- FORM/model.py:315-319 holds any non-empty restriction answer (F01).
- FORM/server.py:83, :88, :140 accept only "none", "no additional restrictions" or "none recorded" in the terms restrictions text. "None." with a full stop holds outputs, downloads and sharing.
- Part 1 open point settled: the contradictory hint at model.py:21 ("A blank answer or Discuss first means the affected use waits") does not reach any browser view I could find. Consent fields have section 'agreement'; generic sections render only "session.fields.filter(f=>f.section===current...)" (app.js:194); the agreement view overrides the hint (app.js:225); assignment pickers exclude consent fields (app.js:442, :444 "!f.id.startsWith('consent.')"). The hint is still sent to the browser via server.py:94. So it is latent wording, not a visible conflict. Severity lowered.
- Fix: one selectable "No extra limits" state; all three server call sites compare that state; correct model.py:21 wording to match.
- Trade-off: widens F01 slightly. Authority: Brad, with F01. Check: "None.", "No additional restrictions", blank, unknown and a real limit each give the specified result at all call sites, and the saved answer is kept.

4. Browser recovery copies of answers are not covered by the privacy and security wording (NEW, observed, medium)
- FORM/web/app.js:64-65 and :73 store unsaved answer values in the browser ("localStorage.setItem(this.key,JSON.stringify({pending:this.pending,retry:this.retry}))"), keyed by business, response and person. Shared-response mode only. Copies from other tabs remain until recovered (app.js:79).
- FORM/policies.py SECURITY says "This form saves answers and earlier versions on the computer running it" and PRIVACY says "Deletion is a managed process". Neither mentions copies kept in the person's browser, which the managed deletion process cannot reach.
- Fix: add one plain sentence to the policy about browser recovery copies and how to clear them, or clear them on a timer.
- Trade-off: policies.py fingerprint() hashes the policy text, so any wording change creates a new terms version and existing acceptances no longer match (app.js:141 compares terms_version). Needs a re-acceptance plan.
- Authority: Brad (policy text). Check: after change, acceptance flow asks for re-acceptance and the new sentence shows in the policy dialog.

5. Two different support contacts (NEW, observed, low)
- FORM/web/app.js:489 "support@clarityengine.co.nz"; FORM/policies.py "Contact Brad Friis at brad@clarityengine.co.nz". Whether both are intended is unknown.
- Fix: confirm which is current; use one. Authority: Brad. Check: grep both addresses across FORM.

6. Governance files too large to start from (part 1 NEW, observed, high for running cost)
- Sizes by wc -c in part 1: PROJECT_MANIFEST.md 1,243,995; PROJECT_CONTEXT.md 710,596; NEXT_SESSION.md 584,591. AGENTS.md says "Short manifest; link detail". NEXT_SESSION.md stacks "## Preserved earlier records" under each new entry.
- Fix: keep the current top entry; move earlier records to dated archive files with a pointer. Delete nothing. Trade-off: touches approval-bearing records. Authority: Brad. Check: archive equals removed text by hash.

7. Final instruction text has no length ceiling check (RECORDED F05). part 1 found no 8000 or 5000 limit in non-test .py files; instruction_templates.py:188-200 sets complete from gaps only. Follows items 1 and 3.

8. Received files, guide bridge, person/Project separation (RECORDED F02, F03, F04). Unchanged from part 1. Treat the guide bridge as a design question until Brad scopes it.

9. Collected permissions no gate reads (part 1 NEW, low now): consent.ai and consent.recording are collected (model.py:19) but not checked. Make a gate a prerequisite for any AI or analysis route.

10. Smaller items (low): instruction_templates.py:30 pairs rows and labels by position; server.py:54 writes the admin key beside the database and :403 puts it in a URL; app.js lines are very long (111,015 bytes in 504 lines); 183 uncommitted entries on main and many /private/tmp worktrees.

Observation, not a defect: FORM/outputs.py has no consent or sharing checks of its own. build_report says "Return current-version report and exports from the caller's permitted data" (outputs.py:577). Permission depends entirely on the server callers.

Not reviewed (all of B, C and D, and most of A): approval records; STAGE_ONE_PLAN_REVIEW.md; PROJECT_SCOPE_SUMMARY.md; CE-136; USER_GUIDE.md and User_Guide folder; full-pair-v0.1 REVIEW, FORM_TO_GUIDE_CONTENT_MAP, RETENTION_MAP, BACKGROUND_NOTES; clarity-guide-creator SKILL.md; Approved_Library README; 01_Brand_System; outputs.py bodies; full-questions.json; index.html; rehearsal.py; launch.py; test lists. Approval statements above are recorded claims, not checked against originals.

Questions Codex must check first
1. Does a real (not injected) commit failure in this setup leave the sqlite3 transaction open? This decides whether item 1 is a real-world risk or test-only.
2. Do the server export and download routes (server.py:83, :88, :140) gate every path into outputs.py, including ZIP and JSON?
3. Is the browser recovery store in item 4 reachable in the client's normal use, or only in the shared-response mode Brad uses?
4. Which support address is current?
5. Does the form-to-guide map in full-pair-v0.1 match the actual question ids in model.py and full-questions.json? Not checked here.
6. Do the original S278, S285 and S297 records permit exactly what the handover says? Not checked here.

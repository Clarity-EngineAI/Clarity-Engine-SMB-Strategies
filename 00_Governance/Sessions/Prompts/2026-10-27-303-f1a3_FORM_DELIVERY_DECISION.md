Form delivery decision, release blockers: resume Clarity Engine from 00_Governance/NEXT_SESSION.md.

**DONE (marked 14 Nov 2026 by audit 2 part 2, CE-AUDIT2-20261114; evidence: a3b20653; Checkpoints/2026-10-27-303-f1a3_BLOCKERS_FIXED.md). Do not resume from this file. The live handoff is `00_Governance/NEXT_SESSION.md`.**

Manifest version: v4.28. Task: settle release blockers B1 to B3 from step 6. Status: REVIEW. Follows CE-S303-RELEASE-20261027-f1a3.

Objective: record Brad's decision on where the discovery form runs and how an owner reaches it, then fix the admin view (B1) and the folder dependency (B2) to match, then rerun the failed release checks.

Sources: `00_Governance/Reviews/CE-S303-RELEASE-20261027-f1a3/RELEASE_CHECK.md`, `WHERE-WE-ARE.md`, `02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/launch.py`, `web/app.js` lines 187 and 190, `instruction_templates.py` line 8, `START_HERE.html`.

Approvals: steps 1 to 5 approved. Release check list agreed. Not approved: release check result, account instruction text, client release, publication.

Questions: does the form run only on Brad's Mac, with owners answering through a link, or on the owner's own computer? How does a link reach an owner if the form runs at 127.0.0.1?

Constraints: no sending, publishing or client contact. Test on throwaway copies, never the real .local records.

Checks: 151 Python tests with the launcher's Python; Node retention and concurrency; owner view shows no Brad heading or handling-terms edit link; the form opens from its delivered location.

Next action: Brad answers the delivery question; Claude proposes the fix plan; Brad agrees; Claude builds.

Approval gate: Brad approves the fix, then the rerun release check.

Model: Claude Opus 5.5, high. Reason: a delivery design choice with privacy effects across launcher, server and start page.

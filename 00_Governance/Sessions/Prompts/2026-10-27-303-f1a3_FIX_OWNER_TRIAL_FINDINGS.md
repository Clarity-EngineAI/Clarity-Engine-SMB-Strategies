Fix owner trial findings: resume Clarity Engine from 00_Governance/NEXT_SESSION.md.

**DONE (marked 14 Nov 2026 by audit 2 part 2, CE-AUDIT2-20261114; evidence: 1f457385; Checkpoints/2026-10-27-303-f1a3_OWNER_FIXES_MADE.md). Do not resume from this file. The live handoff is `00_Governance/NEXT_SESSION.md`.**

Manifest v4.32. Task CE-S303-RELEASE-20261027-f1a3, status REVIEW. Model: Claude Sonnet 5.5, medium.

Objective: fix F1, F2 and F3 in the discovery form, then ask Brad to repeat the owner part on his Mac. F4 to F14 are small wording and layout fixes; make them only if Brad agrees.
Sources: the section "Real owner trial" in `00_Governance/Reviews/CE-S303-RELEASE-20261027-f1a3/RELEASE_CHECK.md`; code in `02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/` (web/app.js, model.py line 319, server.py).
Approvals: Brad must approve the fix approach. Bigger changes B1, B2, T7 need his decision first. Release, client-run delivery, account instruction text and publication are not approved.
Constraints: one task; plain wording; test only with made-up details; never touch Brad's .local records except to read; run the 151 Python tests and the Node tests after the change.
Output: fixes plus a short "Fixes after the real owner trial" note in RELEASE_CHECK.md.
Next after that: Brad repeats the owner part (leave the limits box empty, save, read answers via "Review permitted returned answers").

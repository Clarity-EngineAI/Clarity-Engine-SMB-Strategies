Fix small owner trial findings F4 to F17: resume Clarity Engine from 00_Governance/NEXT_SESSION.md.

**DONE (marked 14 Nov 2026 by audit 2 part 2, CE-AUDIT2-20261114; evidence: 4e5adaf6, 7a9151e1; Checkpoints/2026-10-28-303-f1a3_SMALL_FIXES_MADE.md). Do not resume from this file. The live handoff is `00_Governance/NEXT_SESSION.md`.**

Manifest v4.34. Task CE-S303-RELEASE-20261027-f1a3, status REVIEW. Model: Claude Sonnet 5.5, medium.

Objective: fix F4 to F17 in the discovery form, F6 first, so Brad can repeat the owner part from step 2 without hitting known problems.
Sources: `00_Governance/Reviews/CE-S303-RELEASE-20261027-f1a3/RELEASE_CHECK.md`, sections "Small fixes" (F4 to F14) and "Repeat owner trial" (F15 to F17); code in `02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/web/app.js`.
Order: F6 (prefill the new view's terms from Brad's own saved terms, `assignmentDefaults`), F15 and F16 (show the Create error beside the button and name the empty boxes), F17 (mark which boxes are needed, cut the setup to what Brad must decide), then F7 ("Support contact"), F10 ("Back to top"), F11, F12, F4, F5, F8, F9, F13, F14.
Approvals: Brad confirmed this path in chat on 28 October 2026. Brad approves the fixes after a repeat trial. Release, client-run delivery, account instruction text and publication are not approved. B1, B2 and T7 wait for Brad.
Constraints: keep the `model.py` safety rules; made-up details only; never touch Brad's .local records; keep originals with hashes before editing, as in S303; plain wording.
Output: code fixes, a "Small fixes made" section in RELEASE_CHECK.md listing each F number as fixed or not, with the reason.
Checks: `node --check web/app.js`; Python tests; save concurrency and retention checks; open the form on a throwaway copy in a browser and see F6, F7, F10 and F15 on screen before telling Brad they are done.
Next action: Claude starts with F6. Approval gate: Brad repeats the owner part from step 2, then approves F1 to F17.
Recommended next-session model: Claude Sonnet 5.5. Reasoning level: medium. Reason: many small, well-described code and wording fixes with tests.

Simulated client trial of the discovery form: resume Clarity Engine from 00_Governance/NEXT_SESSION.md, then read this file.

**DONE (marked 14 Nov 2026 by audit 2 part 2, CE-AUDIT2-20261114; evidence: d2e851a3; RELEASE_CHECK.md:114 and :145). Do not resume from this file. The live handoff is `00_Governance/NEXT_SESSION.md`.**

In plain words: Brad asked (in chat, 27 October 2026) for a helper agent to fill in the whole form as a pretend client and hunt for holes. That is the recorded authority for the helper. It may take more than one session. Nothing from it is approved or saved to the repository yet.

Model: Claude Sonnet 5.5, medium.

## State when this session stopped
- Task CE-S303-RELEASE-20261027-f1a3, manifest v4.31, status REVIEW. The real owner trial (Brad following START_HERE.html) has not happened yet; this simulated run does not replace it.
- A throwaway copy of the form is in `/private/tmp/claude-502/-Users-admin-Developer-----Clarity-Engine-Business-Setup/57879641-65ac-48b6-94c2-e8176b76e273/scratchpad/trial/`. It was served on port 8791 with its own private data. It may no longer be running. Check with `curl -s http://127.0.0.1:8791/health`. If it is gone, make a fresh copy (rsync the form folder `02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1`, leaving out `.local`, `.venv`, `revisions`, `originals_accept_fix`, `__pycache__`) and run `launch.py --mode blank --port 8791 --no-open` using the folder's `.venv/bin/python`. Never use Brad's real `.local` record.
- A helper agent (id a8744f9f55d76d4e4) was restarted to play a non-technical owner: set up an owner view, answer every question (good, blank, "I don't know yet", very long, odd characters, a fake IRD number), then try to break it (reload, back, phone width, keyboard, console errors, admin items leaking, wording, NZ spelling, no em dashes).
- It was told to append findings after each section to `/private/tmp/claude-502/-Users-admin-Developer-----Clarity-Engine-Business-Setup/57879641-65ac-48b6-94c2-e8176b76e273/scratchpad/trial_findings.md`. Its first run stopped with no findings saved. Whether the second run finished is not known.

## Update: helper finished (owner pass only)
The helper finished sections 01 to 11 and logged 23 findings (T1 to T23) in `trial_findings.md`. These are the helper's claims, not yet reproduced by Claude. Main ones: START_HERE.html steps are incomplete (accept terms, tick "No extra limits", save and "Use this saved version", sharing Yes, tick only the first question list) (T2); Brad cannot read owner answers until the owner says Yes to sharing, and nothing says so (T5, T21); no warning when an owner types an IRD number, bank account or password (T6); dead-end pointers in section 10 and promised diagrams the owner never sees (T7 to T9); full questionnaire repeats questions without reusing answers (T11); privacy page uses brad@ not support@ (T15); sharing answer changed from "Discuss first" to "Yes" unexplained (T20); the form reads three library files outside its folder and fails with a vague message if missing (T1).
Not tested: copying owner answers into Brad's record and checking the report, diagrams, Instruction setup and downloads; revoke access; recovery copy buttons; screen reader. A second helper round should cover those.

## Correction: final helper report
The helper's final report (T1 to T20, 20 findings, not 23) replaces the count above. New points: T1 is a Blocker on the scratch copy only (instruction_templates.py reads 3 library files three folders up; the helper copied them to `/private/tmp/claude-502/-Users-admin-Developer-----Clarity-Engine-Business-Setup/`; check whether Brad's real copy has them). T7: owner answers never reach Brad's report or Instruction setup. Good results: no admin items leaked to the owner; odd characters saved safely; 375 px had no sideways scroll. Still unverified by Claude.

## Next steps
1. Check whether `trial_findings.md` exists and how complete it is. Its transcript is `/private/tmp/claude-502/-Users-admin-Developer-----Clarity-Engine-Business-Setup/57879641-65ac-48b6-94c2-e8176b76e273/tasks/a8744f9f55d76d4e4.output` (large; do not read it whole, search it).
2. If incomplete, start a new helper for the sections not covered, again saving after each section.
3. Check each reported hole yourself before believing it (reproduce it on the throwaway copy).
4. Add the confirmed findings as a new section in `00_Governance/Reviews/CE-S303-RELEASE-20261027-f1a3/RELEASE_CHECK.md`. Mark them as a simulated run, not a real owner.
5. Fix only small items. Anything bigger goes to Brad as one recommendation.
6. Brad still decides on release. Release, client-run delivery, account instruction text and publication are not approved.

Constraints: one task; plain NZ English; no real client data; no em dashes; findings stay in the scratchpad until verified.

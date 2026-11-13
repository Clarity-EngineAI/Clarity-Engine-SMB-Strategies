# Form name match and setup plan part 2: resume Clarity Engine from 00_Governance/NEXT_SESSION.md.

13 November 2026, 11:58 PM (NZDT).

- Task ID: CE-FORMNAME-PART2-20261113. Status: queued by Brad. Manifest version: check the header of `PROJECT_MANIFEST.md`.

## Objective
1. Make the form title match the website name.
2. Build finish-the-form-first part 2 (setup plan builder).

## First actions, in order
1. Read `00_Governance/NEXT_SESSION.md` and this prompt.
2. Confirm the shared name with Brad if still open. Checked facts: form = "Business Discovery" (`web/index.html`, `START_HERE.html`, `web/app.js`); website / `12_Business/Marketing/TERMS_TO_DECIDE.md` T01 = **Business assessment** (Decided 4 Nov 2026). Recommendation: rename the form to Business assessment. "AI Business Assessment" is not on the current v13 site.
3. Apply the chosen name on the form branch `claude/form-platforms-chatgpt-20261030` (worktree `.claude/worktrees/chatgpt-business`).
4. Build part 2 from `02_Discovery/Review/CE-SETUPPLAN-PURPOSE-20261110/CHANGE_PLAN.md` Part 2: refuse unfinished form and list open questions; same permission check as the discovery report; remove "I don't know yet" / "Still to find out" / "Plan last seen" from the plan; protection summary from the new tick answers; rebuild the three samples from finished records. Also fix the towns hint that mentions "I don't know yet" when owners have no such choice (noted 10 Nov).

## Approvals in force
- D-FORMQUESTIONS-BUILD-20261113 (four question shapes Accepted; name match required).
- D-SETUPPLAN-FORMFIRST-20261110 (part 2 after form review; Brad authorised part 2 for this next session).
- D-SETUPPLAN-CHANGEPLAN-20261110, D-SETUPPLAN-COVERAGE-20261110, D-DOCHEADER-20261110, D-NOTEAL-DOCS-20261110, D-FORMWORDING-20261113.

## Limits
Not approved: release, publication, client use, card rechecks, inventing backup/export steps (keep "Check before setting up" until researched), "What we found" tidy, training plan, workflow sequences, focus pages, the button. NZ English, no em dashes. One writer; form branch only for builder code.

## Checks
Whole suite on the form worktree; no new failures beyond known local-file ones. Samples rebuilt and opened at 375 px and 1000 px. Name string consistent on form screens Brad sees.

## Next action and gate
Start with the name confirmation (or apply Business assessment if Brad already chose it in chat). Then part 2 build. Brad reviews the rebuilt samples before client use.

Recommended next-session model: Claude Opus 5.5
Reasoning level: high
Reason: part 2 changes the setup plan builder, completeness refusals and sample rebuilds; the name fix is small and goes first.

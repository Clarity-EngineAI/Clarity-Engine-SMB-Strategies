# Checkpoint: repeat owner trial stopped at step 2 (CE-S303-RELEASE-20261027-f1a3)

28 October 2026 Pacific/Auckland. Manifest v4.34. Status REVIEW.

- Done: Brad repeated the owner part to step 2. Results in `00_Governance/Reviews/CE-S303-RELEASE-20261027-f1a3/RELEASE_CHECK.md`, section "Repeat owner trial".
- Found: the new view setup now survives a save in the same tab. "Create assigned view" still fails because the terms boxes start blank (F6). New findings F15 (Create error only at the top), F16 (misleading "not confirmed saved"), F17 (setup flow confusing).
- Not tested: F3 server check, F1, F2, reading returned answers.
- Decision: Brad confirmed in chat on 28 October 2026: "Confirm the recommended path: stop the trial, fix F4 to F17 in a new session (F6 first), then repeat the owner part from step 2."
- Not approved: F1 to F3, release, client-run delivery, account instruction text, publication. B1, B2, T7 wait for Brad.
- Next: Claude fixes F4 to F17. Prompt: `00_Governance/Sessions/Prompts/2026-10-28-303-f1a3_FIX_SMALL_FINDINGS.md`.

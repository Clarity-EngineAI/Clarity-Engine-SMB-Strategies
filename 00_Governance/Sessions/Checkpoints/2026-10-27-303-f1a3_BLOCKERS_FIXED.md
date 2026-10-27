# Checkpoint: release blockers B1 and B2 fixed

27 October 2026 Pacific/Auckland. CE-S303-RELEASE-20261027-f1a3. Manifest v4.29. Status REVIEW.

- Decision D-DELIVERY-303-f1a3: form runs on Brad's Mac only; owners use an assigned owner view; client-run use later. Record: `00_Governance/Reviews/CE-S303-RELEASE-20261027-f1a3/DELIVERY_DECISION.md`.
- B1 fixed: start page is Brad's guide; owner view checked on a throwaway copy (role owner, no admin heading, no handling-terms link).
- B2 fixed for Mac-only: private `.venv` with ReportLab, Pillow, pypdf and Liberation Sans; launchers use it first. 151 Python tests OK; Node 8 and 14 passed.
- B3 closed earlier (commit `30dde143`).
- IP protection plan: separate session, branch `claude/magical-wu-ae9b18`, Review, not merged.
- Not run: phone width of new start page, screen reader, beginner read, real owner.
- Not approved: the fix, release check result, account instruction text, client release, publication, client-run delivery.
- Next: Codex checks the fix (Paste into Codex block in `RELEASE_CHECK.md`), then Brad approves. Prompt: `00_Governance/Sessions/Prompts/2026-10-27-303-f1a3_FIX_CHECK.md`.

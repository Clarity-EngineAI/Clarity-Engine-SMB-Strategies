ChatGPT Business admin steps: resume Clarity Engine from 00_Governance/NEXT_SESSION.md.

Manifest version: PROJECT_MANIFEST.md, entry of 3 November 2026 (Claude Team card).
Task: CE-CARD-CHATGPT-BUSINESS. Status: Not started.
Objective: add a Workspace admin part to the ChatGPT Business plan in `platform_cards/chatgpt.json`, the same way the approved Claude Team entry does it: who runs the workspace, roles, workspace-wide settings written down, nothing changed.
Sources: approved pattern in `02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/revisions/CE-CARD-CLAUDE-TEAM-20261103/REVIEW.md` and `platform_cards/claude.json` (Team, `admin`); OpenAI's Business help pages (O10, O11, O12 already on the ChatGPT card). Work in the worktree for branch `claude/form-platforms-chatgpt-20261030` (at /private/tmp/ce-platforms-macwin-save).
Approvals: setup plan format (dd13c1be); Claude Team entry and admin steps (Brad, 3 November 2026, f7c67b11). ChatGPT Business admin not yet approved.
Constraints: facts only from OpenAI's own pages, read in the session; anything unconfirmed stays "Not checked"; no client use; no account changes.
Output/location: card version bump, a Business sample setup plan and REVIEW.md in `revisions/CE-CARD-CHATGPT-BUSINESS-<date>/`.
Checks: `python3 -m unittest test_pack test_setup_plan` all pass; add a test that Business prints the admin part first.
Next action: build, then Brad reviews the sample.
Approval gate: Brad's yes on the ChatGPT Business admin steps.
Model: Claude Sonnet 5.5, medium. Reason: same pattern as the approved Claude Team entry, plus desk research.

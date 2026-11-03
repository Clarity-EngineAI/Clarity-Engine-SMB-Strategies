# Checkpoint: ChatGPT Business admin steps built

4 November 2026. CE-CARD-CHATGPT-BUSINESS, Review. Branch `claude/form-platforms-chatgpt-20261030`, commit 379c0270 (pushed, remote verified).

- ChatGPT card 1.1 to 1.2: Business plan gets the same `admin` part as Claude Team, from OpenAI's help pages read 4 November 2026 (O11, new O18 roles page, new O19 Business memory FAQ).
- Admin steps: find who runs the workspace (Workspace settings, then Members), write down each role (Owner, Admin, Analytics Viewer, Member), note who can change what, write down pending invites (any Member can invite and this cannot be turned off), write down workspace discovery and auto-accept (on by default for Business, Owner only), change nothing. Warns that turning workspace Memory off deletes saved memories.
- Business Memory and Sharing notes extended (memory deletion; no switch to turn shared links off for everyone).
- No change to `pack.py` or `model.py`.
- Checks: 26 pack and setup plan tests pass, including a new test that Business prints the admin part first and Free, Plus and Enterprise do not. Sample built with no warnings.
- Not tried in a real Business account. Enterprise has no admin part.
- The old worktree at /private/tmp/ce-platforms-macwin-save was gone; a new one was made at `.claude/worktrees/chatgpt-business` (ignored by git). `git worktree prune` removed records of about 70 old worktrees whose folders no longer existed; no files were touched.
- Next: Brad reviews `02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/revisions/CE-CARD-CHATGPT-BUSINESS-20261104/REVIEW.md`.

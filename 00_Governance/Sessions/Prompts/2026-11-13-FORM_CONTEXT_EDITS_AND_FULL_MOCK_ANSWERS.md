# Form context edits and full mocked answers: resume Clarity Engine from 00_Governance/NEXT_SESSION.md.

13 November 2026, 10:25 PM (NZDT).

- Task ID: CE-FORMCONTEXT-20261113. Status: approved for wording changes; not started.
- Manifest version: check the header of `PROJECT_MANIFEST.md` first.

## Objective
1. Make the two approved edits (D-FORMCONTEXT-20261113):
   - Heading: clients see "Your response"; Brad sees "Brad's view", with the record explanation as a small note. No "managed business record" in the main heading or page title.
   - Summary (section 10): short lead-in; plain NZ wording for `summary.review`, `summary.limits`, `summary.next`; examples; "I don't know yet"; Ask/Check/Write down facilitator notes. Also change `outputs.py` line near 283, which repeats the old wording.
2. Read every section as an AI beginner and list questions that lack context. List them for Brad; do not fix them unseen.
3. Build a complete set of mocked-up answers so Brad can assess the form as a realistic version. Use a fictional business, keep it clearly separate from client data and master assets, and do not label it as fictional inside reader-facing form text (provenance goes in filenames and background notes).

## Sources
- `02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/` (`web/app.js`, `model.py`, `outputs.py`) and the active worktree `.claude/worktrees/chatgpt-business` on branch `claude/form-platforms-chatgpt-20261030`. Check which copy is current before editing.
- Earlier part 1 review: `02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/revisions/CE-FORMFIRST-20261110/`.
- Existing sample data under `CE-SETUPPLAN-STEP1-20261110/sample/` (check what already exists before creating more).

## Approvals and limits
- Approved: the two wording edits only. Not approved: release, publication, other edits found in the read-through, setup plan builder part 2.
- Keep originals; edit in place, no backup copies.

## Checks
Rerun the form's tests, retake screenshots for the changed sections, confirm the heading differs for client and Brad logins.

## Next action and gate
Claude makes the edits and mock answers, then Brad reviews the form with full answers. Brad approves the read-through list before further changes.

Recommended next-session model: Claude Sonnet 5.5
Reasoning level: medium
Reason: wording edits, a section-by-section read-through and sample answer writing in the existing form.

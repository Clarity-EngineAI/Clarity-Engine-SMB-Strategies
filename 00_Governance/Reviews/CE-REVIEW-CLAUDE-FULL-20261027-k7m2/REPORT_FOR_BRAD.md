# Clarity Engine | Full project and form review: report for Brad

- **Done:** Read-only review finished. I read the project rules, handover, audit findings and the five main form code files. I did not run the form or any tests.
- **Next:** Codex checks my recommendations against the files. I do nothing further.
- **Decision needed:** None yet. Codex checks first, then you decide.

## What I found, most important first

1. **The project's own records are too big to start from (new).** The task state file is 1.2 MB, the context file 0.7 MB and the "next session" file 0.58 MB. The project rules say the manifest should be short and that every session starts by reading the next-session file. A session cannot read these in full. Old entries are copied below each new one, so every close-out makes them bigger. Fix: move the old entries into an archive and leave a short current top.
2. **A failed save may be saved later by accident (extends a known problem).** The audit already found that a failed save leaves an unconfirmed answer visible. From the code, the same database connection is reused for every later write, so the next unrelated save could make that failed answer permanent. I have not run this. It needs one test before anyone relies on it.
3. **A save and its agreement record are written separately (new).** If the second write fails, an answer is stored with no record that the terms were accepted. Small fix, same area as the save repair.
4. **"No extra limits" is hard to express (known), with a second gate I think is missing from the plan (new).** A separate terms-level check only accepts the exact words "none", "no additional restrictions" or "none recorded". "None." with a full stop would hold outputs. The repair scope should cover both checks.
5. **Four known gaps stay open:** received files, the form-to-guide link, person/Project separation and the final text length check. I agree with the earlier ranking. The length check is the smallest of these.

## What I could not check

I did not open the form in a browser, run tests, read the answer database, or open the guides. Approvals were checked through Codex's verification, not each original approval record.

## Recommended first step

Approve the bounded save and no-limits repair already proposed, with two small additions: rollback on a failed save (point 2) and the terms-level check (point 4). Ask Codex separately to shrink the governance files (point 1), because that makes every later session cheaper and safer.

**Trade-off:** this slightly widens the repair you were already asked to approve. The guide link and received-file work still wait.

Technical detail: [FINDINGS_FOR_CODEX.md](FINDINGS_FOR_CODEX.md). What I did and did not look at: [REVIEW_COVERAGE.md](REVIEW_COVERAGE.md).

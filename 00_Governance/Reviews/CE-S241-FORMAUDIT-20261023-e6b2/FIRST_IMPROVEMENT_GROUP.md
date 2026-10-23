# Clarity Engine | Protect answers and permission choices

- **Done:** The three faults below are reproduced and their causes identified.
- **Next:** Brad decides whether the assistant should make this bounded correction in the local review source.
- **Decision needed:** Make these three corrections only?

## Proposed scope

1. **Keep newer typing when a save finishes.** A save may confirm its earlier snapshot, but must preserve anything typed afterwards and show that newer work as unsaved. Covers the ordinary managed/assigned save path, not a new saving system.
2. **Hold outputs when information limits are unresolved.** Apply the existing stricter instruction/download rule consistently to managed reports, diagrams and sharing checks. Keep the existing permitted blank/no-extra-limits case, private saved answers, history and recovery.
3. **Keep inactive answers out of new assigned context.** Use the current permitted answers when preparing a recipient's view. Retain older hidden answers privately and explain unavailable selections. Never silently copy the raw historical value.

Recommendation: make this group first. It addresses answer loss and information-use boundaries with small changes inside the current application. Trade-off: a little more save-state logic, and some outputs will correctly wait for clarification. The questionnaire layout and broader reuse proposals remain a later decision.

## Parts affected

Existing `web/app.js` save handling; existing `model.py` permitted-answer rule; existing `server.py` permission checks and assignment-context construction; focused tests beside the existing review source. Reuse current state and validation patterns. No new framework, dependency or installation.

Exact source baseline: [SOURCE_IDENTITY.json](SOURCE_IDENTITY.json). Findings: [F01](FINDINGS.md#f01), [F02](FINDINGS.md#f02), [F03](FINDINGS.md#f03).

## Checks before presenting the corrected result

- Delayed save response while typing/changing/clearing another answer or repeated row; newer draft survives, stays unsaved and persists on the next save. Include failures, conflicts, retries and stale previews.
- Unknown, declined, deferred and conflicting limits, with blank or retained text, hold all relevant preparation/sharing paths before extraction. Explicitly permitted blank/no-extra-limits cases still work. Private recovery/history stay available.
- Every conditional question, changed parent and all-business choice: inactive answers stay in history and do not enter new assigned context. Permitted active answers preserve wording, state and source version. No unassigned source becomes accessible.
- Existing affected tests plus the neutral managed/owner/staff browser paths, phone save feedback as a check of unchanged behaviour, and source/record/history comparisons. Report residual failures plainly.

## Preservation and rollback

Fingerprint and preserve the current source before editing. Use separate neutral records. Preserve Brad's real review record, drafts, every earlier saved version and accepted templates. Keep a source-only change package with exact before/after identity. Reverting code must not remove records or permission history. Do not automatically migrate or rewrite old assignments; old downloaded copies cannot be recalled.

## What agreement permits

Only these three local source corrections, focused neutral tests, evidence/guide updates where the operating steps change, and routine eligible private saving. Existing build approvals are not being repeated.

It does not permit the other findings to be implemented, a broader rebuild, client use, installed-copy changes, actual AI-account changes, new dependencies, wider access, merging or publication. Review acceptance alone does not approve the correction group. Master-standard and client-release approval remain separate.

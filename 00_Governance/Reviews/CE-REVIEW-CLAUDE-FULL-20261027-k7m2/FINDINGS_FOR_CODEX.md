# Findings for Codex

Review CE-REVIEW-CLAUDE-FULL-20261027-k7m2, 27 October 2026. Read-only. No tests run. Status labels: NEW, RECORDED (already in S296 or handover), UNVERIFIED. Form folder below is `02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/` (shortened to `FORM/`). Line numbers are as read this session.

## 1. Governance files are too large to use as designed (NEW, observed, high)

- Problem: AGENTS.md "START AND RUN A TASK" step 1 says read `00_Governance/NEXT_SESSION.md`, and "Short manifest; link detail". Sizes by `wc -c`: PROJECT_MANIFEST.md 1,243,995 bytes; PROJECT_CONTEXT.md 710,596; NEXT_SESSION.md 584,591 (3,613 lines, about 380 headings, each new entry stacked above a "Preserved earlier records" copy); PROJECT_SCOPE_SUMMARY.md 65,529. A read guard blocked a full read of NEXT_SESSION.md. A fresh session can read only the top; it cannot confirm "latest active header" without ranges.
- Effect: slower, costlier and riskier resumption; stale "Current" headings repeated in history (the handover itself warns of this at CLAUDE_HANDOVER.md line 21).
- Smallest recommendation: keep the top current entry in each file; move "Preserved earlier records" into dated archive files; leave a one-line pointer. Do not delete anything. Verify archive content equals the removed text by hash.
- Trade-off: touches approval-bearing records; any tool that parses these files by position needs checking. Dependency: Codex is sole shared writer.
- Authority: Brad, for editing governance records (AGENTS.md "Preserve originals ... until a recorded decision").
- Check: top entry matches before and after; archive byte-for-byte equals removed text; a fresh session can read the start files in under about 15k tokens.

## 2. Failed save can become durable through a later write on the shared connection (UNVERIFIED extension of RECORDED F06, high)

- Evidence: `FORM/server.py:38-48` Store.save inserts, then `self.db.commit()`, no rollback. One connection (`:19`) serves every later write: `store.set` (`:31`), `update_assignment` (`:34`), conflict insert (`:43`), assignment creation (`:349`), collaboration (`collaboration.py:88`). F06 reproduced that after an injected commit failure the same connection reads the unconfirmed revision.
- Inference: Python sqlite3 keeps the failed insert in the open transaction. The next successful `commit()` from any of those paths could persist it, though the user was told the save failed. A retry would then hit the revision check at `:42` and raise Conflict against a revision the user never confirmed.
- Not verified. F06's own text says reopening without commit keeps the original; it does not test a later commit.
- Recommendation: extend the F06 failure test with "commit failure, then an unrelated successful write, then reopen". Rollback in Save (as F06 proposes) resolves both.
- Trade-off: none beyond F06. Authority: same as F06 (Brad, bounded repair). Check: after repair, the extra case leaves durable revision unchanged.

## 3. Revision and acceptance record are separate commits (NEW, code-evident, medium)

- Evidence: `FORM/server.py:257-260`. `store.save(...)` commits, then the acceptance `INSERT` and a second `commit()` run. Collaboration does both in one transaction (`collaboration.py:224-238`), so the two routes differ.
- Effect: a failure between the two leaves a saved revision where terms are marked accepted in the record but no row in `acceptances`.
- Recommendation: do the insert inside the same transaction as the save, with rollback (fold into F06 repair).
- Trade-off: small. Authority: within F06 scope if Brad agrees to include it. Check: inject failure on the acceptance insert; the revision must not advance.

## 4. Limits: terms-level exact-string gate and contradictory hint (partly NEW, high for F01 scope)

- RECORDED F01: `FORM/model.py:315-319` holds any non-empty restriction value.
- NEW: a second gate. `FORM/server.py:83`, `:88`, `:140` accept only `none`, `no additional restrictions` or `none recorded` (after `.strip().lower()`) in the terms' `restrictions` text. A trailing full stop or different wording holds outputs, downloads and sharing. A repair to `check_restrictions` alone would leave this gate.
- NEW: contradictory wording. `FORM/model.py:21` hint says "A blank answer or Discuss first means the affected use waits", but `check_restrictions` passes a blank. The browser form overrides the wording at `FORM/web/app.js:225` ("Leave this blank if you have no extra limits"), so the visible text is consistent with the code, but the model hint can surface elsewhere. Blank therefore means both "no limits" and "not answered", which is F01's core problem.
- Recommendation: include these three locations in the F01 scope; use one selectable "No extra limits" state and make the terms check compare that state, not a phrase.
- Trade-off: widens F01 slightly. Authority: Brad, with F01. Check: "None.", "No additional restrictions", blank, unknown, and a real limit each give the specified outcome at all three call sites; the saved answer is not erased.

## 5. Final instruction text has no ceiling check in code (RECORDED F05, confirmed by search)

- Evidence: a search of the non-test `.py` files in `FORM/` for 8000, 8,000, 5000 and 5,000 found nothing. `FORM/instruction_templates.py:188-200` `assemble` sets `complete` from unresolved items, gaps and stray markers only.
- Comment: this is the smallest of F02 to F05 and independent of the receipt and bridge work. I agree it follows F06 and F01.
- Authority and check: as F05.

## 6. Received files, guide bridge, person/Project separation (RECORDED F02, F03, F04)

- Confirmed by reading: materials hold five reference fields only (`FORM/model.py:244`); no guide, voice or visual endpoint exists in `FORM/server.py` dispatch; target is free text (`FORM/instruction_templates.py:37-39`). I agree with the recorded order and with keeping F03 conditional on genuine guide acceptance.
- Challenge: F03 and F04 both lean on an "isolated adapter" that is conditional and unbuilt. Until Brad scopes it, treat guide wiring as a design question, not a repair.

## 7. Collected permissions that no gate reads (NEW, observed, low now, a dependency later)

- Evidence: a search of `choice(` in non-test code shows only `terms`, `terms_version`, `notes`, `sharing` are consulted (`FORM/model.py:322-323`, `FORM/server.py:74,80,142,245,251,340,372`, `FORM/collaboration.py:128,219`). `consent.ai` and `consent.recording` are collected (`FORM/model.py:19`) but never checked. `FORM/test_instruction_templates.py:81-86` shows local preparation completes with AI "No" by design.
- Effect: none today (local preparation only). Any later step that sends material to a provider or analyses supplied files would have no gate unless one is added.
- Recommendation: record this as a prerequisite for F02/F03, not a repair now.
- Authority: none now. Check: when a provider or analysis route is scoped, require a test that AI "No" holds it.

## 8. Smaller items (low)

- `FORM/instruction_templates.py:30` pairs map rows to labels by position (`zip(rows, LABELS)`). The map is hash-pinned, so it is safe today; reordering either list would mislabel silently. NEW, maintainability.
- `FORM/server.py:54` writes the admin key to a file beside the database; `:403` opens it in a URL query. Both are local only and policies already say keep links private. NEW, design preference, unverified risk.
- `FORM/web/app.js`: very long lines (504 lines) make review and testing hard. NEW, observed, maintainability.
- 183 uncommitted entries on `main` (`git status --short | wc -l`) and over 100 `git worktree list` entries, 13 or so marked prunable, many in `/private/tmp`. Branch content is in `.git`, but the working folders are disposable. RECORDED in part by SAVING_STATUS and the "scoped save is not complete backup" statements.

## Separation of facts

- Observed this session: sizes, line contents, grep results, git counts.
- Recorded claims relied on, not rechecked: 39 tests, 38 pass, one converter failure; approvals S251, S257, S278, S285, S293, S297; Codex PASS of the understanding test.
- Assumptions: SQLite transaction behaviour in finding 2; that the model hint at `FORM/model.py:21` can surface in views other than the one overridden at `FORM/web/app.js:225`.

## Suggested order

1. Findings 2, 3, 4 folded into the already-proposed F06 and F01 repair (one bounded scope).
2. Finding 1 (documentation archive) as a separate, low-risk governance task.
3. F05, then F02/F04/F03 only after guide acceptance and Brad's scoping.

Recommended model for Codex's check: a faster model is enough for findings 1, 3, 5, 7, 8 (reading and counting); use the stronger one for finding 2 and the F06/F01 scope.

# Findings for Codex, part 2: detail

Review CE-REVIEW-CLAUDE-FULL-P2-20261027-d8da, 27 October 2026. Read-only. No tests run. `FORM/` means `02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/`. Line numbers as read this session. The ranked list, fixes, authority and checks are in PASTE_INTO_CODEX.md; this file holds the reasoning and evidence behind items that changed in part 2. Part 1 items not changed here keep the detail in `00_Governance/Reviews/CE-REVIEW-CLAUDE-FULL-20261027-k7m2/FINDINGS_FOR_CODEX.md`.

## Item 1. Failed save made durable (part 1 finding 2, now code-supported)

Observed in code:
- `FORM/server.py:19` one connection: `self.db=sqlite3.connect(path,check_same_thread=False)`. Default isolation level, so the first INSERT opens a transaction implicitly.
- `FORM/server.py:38-48` Store.save, inside `with self.lock:`. Line 42 `if revision!=current['revision']:`; line 43 inserts into `conflicts` and calls `self.db.commit()`, then line 44 raises Conflict. Lines 45-47 insert the new revision; line 48 `self.db.commit();return incoming`. No `try`, no `rollback()`.
- `FORM/server.py:28` `record()` and `:35` `own()` read through the same connection, so they see uncommitted rows from that connection.
- `FORM/web/app.js:486` catch block sets `managedSaveError`, leaves `record` and `dirty` unchanged. `app.js:473-474` the next save sends `revision:payload.revision`, which is still the old number.

Reasoning: if the commit at line 48 raises and the transaction stays open, the next save from the same browser reads the uncommitted revision, sees a mismatch at line 42, and commits at line 43. That commit includes the earlier insert. Result: the revision the user was told failed becomes permanent, and the user is told "Another copy has been saved". The same happens with any other committing write first.

What is not settled by code alone: whether real commit failures (disk full, I/O error, locked database) leave the transaction open. SQLite rolls back automatically for some errors and not others. The F06 reproduction used an injected failure, which does leave it open.

Test needed (needs Brad's authority, not run): in the existing F06 failure test, after the injected commit failure, call `Store.save` again with the original revision number; expect Conflict; then open the database file with a fresh `sqlite3.connect` and read `SELECT max(rev) FROM revisions` and `SELECT count(*) FROM conflicts`. Before repair: max rev advanced by one and one conflict row. After a rollback repair: unchanged, and the retry succeeds.

Severity: high, because the user's own natural action (select Save again) triggers it.

## Item 3. model.py:21 hint reach (part 1 open point, settled)

Question: can the hint "You can change your choice. A blank answer or Discuss first means the affected use waits." reach a view not overridden at `app.js:225`?

Evidence:
- The field is in section `agreement` (`FORM/model.py:21`).
- Generic sections render `session.fields.filter(f=>f.section===current&&condition(f))` (`app.js:194`). The agreement section is not rendered that way; `render()` sends it to `renderAgreement` (`app.js:193`).
- `renderAgreement` renders `consent.restrictions` only with an overriding label and hint (`app.js:225`).
- The access setup excludes consent fields in both pickers (`app.js:442`, `app.js:444`).
- `issueLabel` uses labels, not hints (`app.js:160`).
- A grep for `hint` in `outputs.py` returned no matches, so reports do not print hints.
- `server.py:94` always includes `consent.restrictions` in the field list sent to the browser, so the hint text is delivered but not shown.

Conclusion: not visible in any browser view found. Latent inconsistency only. I did not check `walkthrough.py`, `rehearsal.py` or printed copies of the questions.

## Item 4. Browser recovery copies versus policy wording (NEW)

Evidence in `FORM/web/app.js`:
- Line 64: key built as `'ce-draft:'+this.business+':'+this.id+':'+this.principal+':'` plus a per-tab slot.
- Line 73 `persist()`: writes `{pending, retry}` to `localStorage`. `pending` holds answer values.
- Line 65 and 79: drafts from other tabs are listed and kept until recovered.
- Line 111: the recovered copy is removed after a successful save.
- Only in shared-response mode (`class SharedResponse`, line 59). The managed form keeps drafts in memory and warns on leave (line 502).

Policy wording in `FORM/policies.py`:
- SECURITY "How this form stores answers": "This form saves answers and earlier versions on the computer running it."
- PRIVACY "How long we keep it": "Deletion is a managed process, not an automatic feature of this form."

Gap: unsaved answers can sit in the browser of the person answering, possibly a different device, with no expiry and outside the managed deletion process. Not stated anywhere a client reads.

Dependency: `policies.fingerprint(terms)` hashes the policy bundle. Changing the wording changes the terms version, and `app.js:141` then treats earlier acceptance as not matching. Plan re-acceptance before editing.

Nothing else found in app.js that sends data to another host: all requests go through `api()` to relative `/api/` paths (`app.js:142`), and the only external link is the `mailto:` support link (`app.js:489`).

## Item 5. Support contacts (NEW)

`app.js:489` `support@clarityengine.co.nz`; `policies.py` twice `brad@clarityengine.co.nz`. Could be intentional. Unknown.

## outputs.py (partial)

Outline only (function list by grep). `build_report` docstring at line 577: "Return current-version report and exports from the caller's permitted data." No consent, sharing or restriction checks inside outputs.py. Export errors are explicit and do not drop text (lines 56, 71, 82, 618, 670). Function bodies not reviewed.

## Not changed from part 1

Items 2, 6, 7, 8, 9, 10 in the paste file carry part 1's evidence unchanged. I did not re-read those lines in part 2.

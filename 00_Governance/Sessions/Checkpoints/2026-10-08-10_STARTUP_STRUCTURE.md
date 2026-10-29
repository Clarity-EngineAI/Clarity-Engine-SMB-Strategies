# CE-S010 | Selective startup structure

Date: 8 October 2026, Pacific/Auckland.
Manifest: v1.6 REVIEW.
Task/status: Startup maintenance completed; main build task CE-003 REVIEW; CE-004 BACKLOG.
Asset ID/status: CE-S010, Review (audit record).
Owner/approval authority: Brad Friis.
Purpose/location: Record the authorised structure change at `00_Governance/Sessions/Checkpoints/2026-10-08-10_STARTUP_STRUCTURE.md`.
Source of truth: Current manifest and Brad's direct request.
Inputs/dependencies: AGENTS.md, manifest v1.5, NEXT_SESSION.md, context v0.6, CE-R009, CE-S009 and prompt index.
Approval evidence: D19 records authorisation for startup restructuring only.

## Request and inspected structure

Brad requested: “Update the Clarity Engine project startup structure to reduce unnecessary context loading while preserving governance and decision traceability.”

Read the six requested files before editing, then inspected handover index, architecture section headings and repository startup references. The old rules required the full manifest, source map, prompt and checkpoint at startup. The source map mixed startup instructions and dated “latest” claims. CE-R009 and CE-S009 already held the detailed objective, scope, evidence, limits and gate; neither needed rewriting.

No relevant memory registry entry was found or relied on. The optional writing-clearly-and-concisely skill was inaccessible; applied the user's wording/style rules directly. No product procedure or new capability claim was authored.

## What changed and why

- AGENTS.md now starts at NEXT_SESSION.md and verifies the manifest's named current sections/rows. Detailed handovers are conditional, resolving the old compulsory-reading rule.
- Manifest v1.6 REVIEW retains authority. Added “Read for current task”, a short §2.1 briefing and §7.1 close-out. Kept the complete former current-position and living close-out text within §§2.2/7.2, explicitly historical. All prior decision, task and risk rows are retained. D19 records the process edit, not build approval.
- NEXT_SESSION.md contains current task, approval state, next task, gate, required sections, limits, model recommendation and resume instruction. It links the new detailed audit pair rather than repeating it.
- Context v0.7 separates always-read routing, current-task evidence, history and sources excluded from default loading. Existing source references and dated CE-S006 to CE-S009 notes remain, explicitly historical.
- STARTUP_READING_GUIDE.md v0.1 Draft covers ordinary tasks, architecture/governance, security/integration, documents/spreadsheets and history. It adds no new approval.
- CE-R010/CE-S010 provide detailed audit fields and links to the untouched CE-R009/CE-S009 pair. The handover index has one appended CE-R010 row.

Tradeoff: Complete records are slightly longer because previous living sections remain in place. The saving comes from selective reading, not deleting evidence. A briefing may omit detail needed for real decision work; the routes require expansion for full approval scope, derivation or conflicting evidence.

## Estimated startup context

Method: decoded text characters divided by four, rounded to approximate tokens. The previous review's calculation was not found in local records, so matching its method is STATUS: NOT CONFIRMED. This basis produces about 11,800 tokens for the requested pre-edit startup set, consistent with the stated roughly 12,000-token baseline.

| Reading set | Characters | Approximate tokens |
|---|---:|---:|
| Before: six full requested startup files | 47,117 | 11,779 |
| After: compact briefing and selective authority/routing checks | 18,200 | 4,550 |
| After, plus current architecture §7.1 scope summary | 19,782 | 4,946 |
| Reduction using the latter, more conservative set | 27,335 | 6,834 |

Estimated reduction: about 58%. This is a reading-profile comparison, not exact model usage or file-size reduction.

Before includes complete AGENTS.md, manifest v1.5, old NEXT_SESSION.md, context v0.6, CE-R009 and CE-S009. After includes:
- AGENTS.md (full): 7,988 characters.
- NEXT_SESSION.md (full): 1,920 characters.
- Manifest header, routing, 2.1, named rows and table headings: 5,859 characters.
- PROJECT_CONTEXT.md Startup routing: 2,433 characters.
- Architecture section 7.1: 1,582 characters.

Manifest profile includes header and routing, §2.1, D16-D19, CE-003/CE-004, sequence rule and Q08 with table headings/separators. It excludes §1 duplicate operating rules, historical sections, other unrelated decision/task/risk rows and the detailed audit pair. Context profile includes “Startup routing” only. Architecture §7.1 adds a decision-scope summary that was not counted in the original six-file set, making the reduction conservative.

Excluded from both estimates: platform instructions, injected rules, chat history, tool output and tokenizer differences. The complete architecture candidate, broad governance review and detailed evidence add legitimate task-specific context beyond startup. Roughly 4,550 tokens for core startup and 4,950 including the scope summary meet the requested approximate range; no hard limit is imposed.

## Checks and integrity

- Read every changed file back and checked saved paths, content and status. Combined readback output was truncated; reread the manifest, source map, pointer and guide separately to complete the inspection.
- Compared every existing decision D01-D18, task CE-001 through CE-018, risk R01-R05 and question Q01-Q08 row with the pre-edit snapshot. They are unchanged, including dependencies and approval states. The D18 table separator was repaired; its row text is unchanged.
- Confirmed the entire previous manifest current-position and close-out bodies remain in the historical sections. Retained historical context event bodies unchanged.
- Compared existing prompt/checkpoint hashes and all unrelated local file hashes before/after. No previous record or ID overwritten; no unrelated content change, source rename, migration or deletion.
- Confirmed all nine prior index entries and their paths/snippets remain intact. Appended CE-R010 with matching CE-S010 paths. Pointer and manifest link the new pair; CE-R010/CE-S010 also link CE-R009/CE-S009.
- Confirmed manifest v1.6, context v0.7, pointer and new prompt/checkpoint agree: CE-003 REVIEW, CE-004 BACKLOG, architecture approval STATUS: NOT CONFIRMED, next task Brad's A1-A5 review and the same gate/model.
- Checked new local links resolve; rechecked profile character counts and no new em dashes. AGENTS.md remains below 8,000 characters.
- No workflow, client-setting, usability, visual-layout or security-control test performed. This is a governance/navigation document change.

## Saved outputs and limits

Changed files:
- `AGENTS.md`
- `00_Governance/PROJECT_MANIFEST.md`
- `00_Governance/NEXT_SESSION.md`
- `04_Memory_and_Knowledge/PROJECT_CONTEXT.md`
- `00_Governance/STARTUP_READING_GUIDE.md`
- `00_Governance/Sessions/Checkpoints/2026-10-08-10_STARTUP_STRUCTURE.md`
- `00_Governance/Sessions/Prompts/2026-10-08-10_CE-R010.md`
- `00_Governance/NEXT_SESSION_MANIFEST.md`

Workspace reads/writes succeeded. Git status failed due cache/config access in sandbox and after escalation. Existing remote-backup limitation remains; no commit or push. Local integrity snapshots are not inventory provenance verification or remote-backup proof. CE-002 historical provenance, DOCX layout, product/client-setting and unrun-test limits remain. No confidential client content added to master assets.

No installation, settings change, automation, integration, expanded permission, subagent, source migration/deletion, client action, architecture adoption or dependency change occurred.

## Next single task and approval gate

Brad reviews or corrects CE-003 v0.2 A1-A5. Record A1-A4 acceptance before applying assessment §4.1 amendments. A5 may then authorise CE-004 drafting only. D05 details, client actions and release remain later approvals. Existing candidate remains v0.2 REVIEW. This startup change needs no additional authorisation to save; it does not clear the architecture gate.

Full prompt: `00_Governance/Sessions/Prompts/2026-10-08-10_CE-R010.md`.
Previous architecture prompt: `00_Governance/Sessions/Prompts/2026-10-08-09_CE-R009.md`.
Previous scope checkpoint: `00_Governance/Sessions/Checkpoints/2026-10-08-09_CE-003_APPROVAL_SCOPE.md`.
Latest pointer: `00_Governance/NEXT_SESSION.md`.

Recommended next-session model: gpt-6.1-sol.
Reasoning level: high.
Reason: Interpret Brad's bounded architecture decision and check its dependencies before any authorised baseline drafting.
Name/level supported by the supplied host catalogue; no model switch performed.

Resume Clarity Engine from 00_Governance/NEXT_SESSION.md.

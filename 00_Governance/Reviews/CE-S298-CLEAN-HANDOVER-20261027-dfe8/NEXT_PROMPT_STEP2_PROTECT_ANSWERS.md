Protect saved answers (step 2 of 6): resume Clarity Engine from 00_Governance/Reviews/CE-S298-CLEAN-HANDOVER-20261027-dfe8/NEXT_PROMPT_STEP2_PROTECT_ANSWERS.md.

In plain words: step 1 is finished. The start files are small again and the roles are recorded. This step fixes two faults so the discovery form never loses or misreads an owner's saved answers.

Model: Opus on the Mac (Claude Opus 5.5, high reasoning).
Folder: /Users/admin/Developer/____Clarity Engine Business Setup
Manifest v4.18 REVIEW. Task ID for this session: pick a new CE-S299 ID.

# Read first, in this order

1. `WHERE-WE-ARE.md` (one page).
2. `00_Governance/NEXT_SESSION.md` (top entry only).
3. `10_Deployment_and_Testing/Review/CE-S279-TESTAUDIT-20261025-c5d8/continuations/2026-10-27-e7b4-pair-wiring-audit-v0.1/FINDINGS_AND_FIXES.md`, sections F06 (line 97) and F01 (line 7). Read the "Fix order" line near the top too.
4. `00_Governance/Reviews/CE-S298-CLEAN-HANDOVER-20261027-dfe8/ROLE_DECISION.md` for who does what.

# The two faults

- F06: when a save fails, the form can still show the unsaved version as if it was saved.
- F01: an owner who says "no extra limits" looks the same to the system as an owner who wrote any limit at all.

# Your job

1. Say: "About N files, about N minutes, helpers: yes/no. Go?" and wait for Brad's yes. His yes is the authority to make these two local repairs and nothing else.
2. Find the exact code that saves answers and reads the limits answer. Reproduce each fault first, using the steps in the findings file.
3. Fix F06 and F01 with the smallest change. Do not touch the guides, the form wording or F02 to F09.
4. Test the normal case and the failure case for each. Run the tests from the findings file before and after.
5. Write a short Codex check prompt in a new review folder, labelled "Paste into Codex".
6. Close out: manifest, checkpoint, prompt, NEXT_SESSION, WHERE-WE-ARE, save. Write the step 3 prompt (form fit for a solo owner, Sonnet). Then stop.

# Rules

- Claude writes shared records directly; no per-write review (D-ROLES-298-dfe8). Brad approves the finished step.
- Do not write while Codex holds `.git/clarity-engine-save.lock` or has unsaved changes in the same file. If you cannot read the lock, ask Brad once.
- Use a `claude/` branch for saving, per `00_Governance/CE-130_ROUTINE_SAVING_POLICY.md` v1.1. No direct save to main, no merge.
- Old records are in `00_Governance/Archive/2026-10-27_S298/`. Search them only when you need a specific fact.
- Do not open `.local`, databases, logs, recovery stores, secrets or client samples.
- Keep start files small: when you add a new top entry, keep only it and the one before it above the archive pointer.
- Plain NZ English. No em dashes or emojis. Start updates with Done / Next / Decision needed.

# Approval gate

The repairs stay Review until Codex checks them and Brad approves. That approval does not cover guide acceptance, form changes, client release or publication.

Recommended next-session model: Claude Opus 5.5.
Reasoning level: high.
Reason: save-integrity code must be changed without losing any answer.

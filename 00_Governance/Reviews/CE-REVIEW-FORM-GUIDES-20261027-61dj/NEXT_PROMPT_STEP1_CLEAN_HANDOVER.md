Clean handover (step 1 of 6): resume Clarity Engine from this file.

In plain words: Brad confirmed a new plan on 27 October 2026. Claude is lead architect and main builder, and Codex does simple tasks and checks Claude's work. This step makes the project cheap and clear to start from.

Model: Opus on the Mac.
Folder: /Users/admin/Developer/____Clarity Engine Business Setup

# Decision carried from the last session

- Brad's request: "I really need to polish this whole project now and get it A plus standard, ready to go out to clients ... I want to use Codex for simple tasks and for reviewing." He then answered the strategy with "confirmed".
- Roles:
  - Claude leads architecture and builds judgement work: form, guides, code and wording.
  - Codex does simple, repeatable jobs and independently checks Claude's finished steps.
  - Brad approves each finished step.
  - One writer of shared records at a time.
- The six steps:
  1. Clean handover (this step).
  2. Protect saved answers (S296 F06, F01).
  3. Form fit for a solo owner.
  4. Guides use the approved styles and commands, then Brad accepts them.
  5. Connect the form to the guides.
  6. Release check.
- Evidence for the plan: `00_Governance/Reviews/CE-REVIEW-FORM-GUIDES-20261027-61dj/FINDINGS_FOR_CODEX.md`. Check whether Codex has already responded to its PASTE_INTO_CODEX.md.

# Your job in this session

1. Before you start, say: "About N files, about N minutes, helpers: yes/no. Go?" Then wait for Brad's yes.
2. Draft the role change for Brad's approval. Show him the exact text before writing anything:
   - AGENTS.md: the lines naming Codex as sole shared writer or saver, and the "codex/" branch rule.
   - `00_Governance/CE-130_ROUTINE_SAVING_POLICY.md`: the saver role.
   - Record the decision with a new ID, in a new folder under `00_Governance/Reviews/`.
3. Shrink the start files without losing anything:
   - Files: `00_Governance/NEXT_SESSION.md`, `PROJECT_MANIFEST.md`, `04_Memory_and_Knowledge/PROJECT_CONTEXT.md` and `PROJECT_SCOPE_SUMMARY.md`.
   - Keep the current top entry in each.
   - Move everything below it, unchanged, into dated archive files, with a one-line pointer.
   - Prove the archive matches the removed text by hash.
   - Delete nothing.
4. Write a one-page `WHERE-WE-ARE.md`: what the project is, the six steps, what is finished, and the next three steps.
5. Check: a fresh session can read the start files in under about 15k tokens.
6. Write the step 2 handover prompt. Then stop.

# Rules

- Shared records: show Brad the exact text and wait for a yes before each write.
- Do not write while Codex holds `.git/clarity-engine-save.lock` or has uncommitted changes in the same file.
- Preserve every approval, original and history.
- Do not open `.local`, databases, logs, recovery stores, secrets or client samples.
- Commit and push only within the saving policy, as updated in task 2 above.
- Plain NZ English. No em dashes or emojis. Start updates with Done / Next / Decision needed.

Form and guides assessment: resume Clarity Engine from 00_Governance/NEXT_SESSION.md.

Model: Opus on the Mac. Judgement-heavy: whole-journey review plus improvement ideas.

# Your job

Understand the project first. Then assess the whole discovery form and how its answers feed into the guides. Find issues, holes, improvements and innovations. Return one report Brad can paste into Codex. Then stop.

This is a review. You do not fix, build or approve anything.

Project folder (must be your exact working folder, otherwise stop and say so):
/Users/admin/Developer/____Clarity Engine Business Setup

# Rules

- Read-only. Create only the new files named under Output. Do not edit, run the form or tests, start services, install anything, commit, push, merge or change settings.
- Read-only helpers (subagents) are allowed, within the limits in "Helper authority" below.
- Do not open `.local`, private databases, recovery stores, secrets, logs or genuine client samples.
- Use only this project's files as evidence. Not other projects, memories, earlier chats or connected services.
- No recursive scans of historical evidence copies. Use exact paths and narrow searches (`grep -n`, line ranges).
- The governance files are very large. Read the top entry only of `00_Governance/NEXT_SESSION.md`, `PROJECT_MANIFEST.md` and `04_Memory_and_Knowledge/PROJECT_CONTEXT.md`. For `00_Governance/PROJECT_SCOPE_SUMMARY.md` read the top entry and the "Strategies and decisions to retain" section only.
- `web/app.js` has lines thousands of characters long. Do not read it whole. Grep for what you need, then read only those lines.
- Plain NZ English. No em dashes or emojis. Start updates with Done / Next / Decision needed.
- Keep four things apart: what you observed, what a file claims, what you recommend, what you assume. Do not turn an unknown into a defect. Do not repeat old test results as fresh.
- Innovations are proposals only. Each one says what approval it would need. None is approved by being written down.

# Helper authority

Recorded authority: Brad Friis, 27 October 2026, in chat: "Allow read-only helpers in the form and guides prompt, and record that authority." Record file: `00_Governance/Reviews/CE-REVIEW-CLAUDE-FULL-P2-20261027-d8da/HELPER_AUTHORITY.md`.

What it permits:
- Up to four read-only helpers, for this review only.
- Helpers may read and search project files under the same rules as you: no `.local`, databases, recovery stores, secrets, logs or client samples; no running the form or tests; no other projects, memories or connected services.
- Good uses: the form-to-guide id table (stage 4), the approval records (stage 5), the test list (stage 3 step 7), outputs.py.

What it does not permit:
- Helpers write nothing. Only you create the output files.
- No edits, commits, saves, installs, settings changes or anything outward-facing.
- No helper starts another helper.
- It does not carry over to any later session or task.

How to use them:
- Give each helper one narrow job, exact paths, and ask it to return line-quoted evidence, not conclusions alone.
- Check any helper claim you put in the report: re-run its grep or read the quoted line yourself. Mark anything you did not re-check as UNVERIFIED.
- Do not hand a helper your suspected finding to confirm. Ask what the files say.
- In REVIEW_COVERAGE.md, list each helper, its job and what you re-checked.

# Context budget (the last review ran out at stage 2)

- The session's starting instructions already use a lot of room. Plan for about 100k tokens of reading.
- Keep a progress note in your scratchpad: one line per stage, what you checked and the command that proved it.
- At about 150k tokens, stop reading. Write the report from what you have, list what is left, and write a handoff prompt for the remainder in the same output folder.

# Stage 1. Understand the project (short)

Read, in this order:
1. `AGENTS.md`.
2. `CLAUDE_HANDOVER.md` (project root) in full. It is the curated project brief.
3. Top entry of `00_Governance/NEXT_SESSION.md`.
4. `00_Governance/PROJECT_SCOPE_SUMMARY.md`: top entry and "Strategies and decisions to retain".
5. `00_Governance/Planning/CE-S202-REVISION-20261017-d9e3/STAGE_ONE_PLAN_REVIEW.md`.

Then write five plain lines in your note: what the service is, who fills in the form, what the form produces, what the guides are for, and what is approved versus still waiting.

# Stage 2. Do not redo earlier reviews

Read these and treat their findings as already known. Challenge them only where your evidence differs.
- `00_Governance/Reviews/CE-REVIEW-CLAUDE-FULL-20261027-k7m2/FINDINGS_FOR_CODEX.md`
- `00_Governance/Reviews/CE-REVIEW-CLAUDE-FULL-P2-20261027-d8da/PASTE_INTO_CODEX.md`
- S296 audit: `10_Deployment_and_Testing/Review/CE-S279-TESTAUDIT-20261025-c5d8/continuations/2026-10-27-e7b4-pair-wiring-audit-v0.1/FINDINGS_AND_FIXES.md` (F01 to F10)

Already known, do not re-report as new: failed-save integrity (F06), "no extra limits" exact-word gates (F01), separate acceptance commit, browser recovery copies not in the policy, two support emails, no instruction length ceiling (F05), received files / guide bridge / person-and-Project separation (F02, F03, F04), unread AI and recording permissions, oversized governance files.

# Stage 3. The whole form, as a client meets it

Form folder: `02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/` (FORM below).

Walk the journey by reading code, not by running it:
1. Opening: `START_HERE.html`, `OPEN_FORM.command`, `launch.py`, `web/index.html`, and `showOpeningHelp` in `web/app.js`.
2. Agreement and permissions: `renderAgreement` in app.js, `policies.py`, consent fields in `model.py`.
3. Questions: the section list (app.js lines 4 to 19), `model.py` field definitions, and `full-questions.json`. Check the short and full routes.
4. Saving, drafts and conflicts: `save()` and `class SharedResponse` in app.js, `Store` in `server.py`, `collaboration.py`.
5. Outputs: `outputs.py` (report, gaps, plan, diagrams, exports) and the server routes that call it.
6. Instruction setup: `renderInstructions` in app.js and `instruction_templates.py`.
7. Tests: list the test names only (`grep -n "def test_\|test(" FORM/test_*.py FORM/test_*.cjs`). Say what each file covers and which parts of the journey have no test. Do not run them.

Assess against the project's own standard in AGENTS.md:
- Starts with business, AI experience, people, accounts and protected information before tasks. Does not open by asking for an AI job.
- A beginner can answer every question without AI knowledge. Each question has a clear purpose, plain words, an example where it helps, and "I don't know yet".
- Review is kept separate from permission to change.
- Works when one person fills it in alone, with no facilitator.
- Owner form and the shorter staff form are each fit for their reader.
- Accessibility: labels, focus, error messages, keyboard use (from the code).

# Stage 4. How the form feeds the guides

Guide pair folder:
`09_Document_Templates/Review/CE-S258-CHECKLIST-PREP-20261025-d3f8/continuations/2026-10-26-c7d2-full-guide-content/full-pair-v0.1/`

1. Read `REVIEW.md`, `FORM_TO_GUIDE_CONTENT_MAP.md`, `RETENTION_MAP.md`, `BACKGROUND_NOTES.md`. Open the HTML only as text, by grep and ranges.
2. Build a table in your findings file: every guide content slot, the form question id it claims to come from, and whether that id exists in `model.py` or `full-questions.json` (show the grep). Mark each MATCH, MISSING ID, WRONG MEANING or NO SOURCE.
3. Then go the other way: form answers the guides need but never use, and guide content with no form source.
4. Trace the actual route today. Name the actor at each step: who or what carries an answer from the saved record into a guide? If a step is described but nothing performs it, say so plainly.
5. Check the S296 note that the original source has 22 core plus two supplementary sections and the retention map leaves out the last two.
6. Read `11_Training_and_Adoption/Skills/Review/clarity-guide-creator/SKILL.md` (read only; do not load or edit). Does it match the map and the form?

# Stage 5. Approvals

Open the original records directly for S251, S257, S263, S264, S278, S285, S293, S297. Find them by searching `00_Governance/Sessions/Checkpoints/` and `00_Governance/Reviews/` for the session number. For each, one line: what it permits, what still waits, and the exact heading or line you relied on. Flag any work in the form or guides that goes beyond what was approved.

# Stage 6. Issues, holes, improvements, innovations

Sort everything into four groups:
- **Issues:** something that is wrong now.
- **Holes:** something the service journey needs that nothing provides, or work with no owner.
- **Improvements:** smaller, safer ways to do what already exists.
- **Innovations:** new ideas that would make the form and guides clearly more useful to a small NZ business owner with no AI knowledge. Ground each in a real gap you found. Give its benefit, cost to keep up, risk, and the approval it needs. Three to six strong ideas, not a long list.

For each item: problem and practical effect, exact file and line with the line quoted, NEW / RECORDED / UNVERIFIED, smallest recommendation, main trade-off and dependency, who must approve, how to check it once approved.

Rank them by harm to the client or to saved answers first, then by how much later work depends on them.

# Output

Create one new folder under `00_Governance/Reviews/` named `CE-REVIEW-FORM-GUIDES-<today's date as YYYYMMDD>-<4 random letters/digits>`. Check it does not exist first. Write only:

1. `PASTE_INTO_CODEX.md`: the single file Brad pastes into Codex. Self-contained, under about 1,800 words. Starts with folder path and review ID. Ranked items in the four groups. Then what was not reviewed, and up to six questions Codex must check first. Quote the evidence; do not rely on links alone.
2. `REPORT_FOR_BRAD.md`: plain English, under 300 words. Starts with Done / Next / Decision needed. The three most important points, and one recommended first step with its main trade-off.
3. `FINDINGS_FOR_CODEX.md`: full detail, including the form-to-guide table.
4. `REVIEW_COVERAGE.md`: environment, what you read (with line ranges), what you did not and why, anything truncated.
5. Only if you stopped early: `NEXT_PROMPT_REMAINDER.md` for the rest.

# Finish your chat reply with

- Confirmed working environment (folder, local or worktree, extra folders, conflicting inherited instructions; the AGENTS.md close-out conflicts with this read-only task, so follow this task).
- Links to the saved files, and say plainly: "Paste PASTE_INTO_CODEX.md into Codex."
- Main limitations.
- "Review complete. Waiting for Codex to check the recommendations. No implementation started."

Do not claim you sent anything to Codex. Stop after reporting.

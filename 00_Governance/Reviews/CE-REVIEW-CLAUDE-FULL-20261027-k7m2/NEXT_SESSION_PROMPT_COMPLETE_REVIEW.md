Clarity Engine full review, part 2: resume Clarity Engine from 00_Governance/NEXT_SESSION.md.

Model: Sonnet on the Mac. Use Opus only if asked to settle finding 2 or the repair scope.

## Your job

Finish the read-only review of this project and return one report Brad can paste into Codex. Part 1 covered the governance files, the handover, the S296 audit and five core form code files. Part 2 covers what part 1 did not reach. Then stop.

Project folder (must be your exact working folder, otherwise stop and say so):
/Users/admin/Developer/____Clarity Engine Business Setup

## Rules (same as part 1)

- Read-only. Create only the new files named below. Do not edit, run the form or tests, start services, install anything, commit, push, merge, change settings, or use subagents.
- Do not open .local, private databases, recovery stores, secrets, logs or genuine client samples.
- Use only this project's files as evidence. Not other Claude projects, memories, earlier chats or connected services.
- Do not scan historical evidence copies recursively. Use exact paths and narrow searches. Large files: read by line range (NEXT_SESSION.md, PROJECT_MANIFEST.md, PROJECT_CONTEXT.md, PROJECT_SCOPE_SUMMARY.md are very large; read the top entry only).
- Plain NZ English. No em dashes or emojis. Start updates with Done / Next / Decision needed.
- Keep observed facts, recorded claims, recommendations and assumptions separate. Do not turn unknowns into defects. Do not repeat old test results as fresh testing.
- Watch your context. At about 150k tokens, say so and write the report. Do not start another task.

## Environment check first

Report: your working folder, whether local or worktree, extra folders available, and any inherited instructions that conflict. The AGENTS.md close-out (manifest, commit, GitHub save) conflicts with this read-only task. Follow this task.

## Read first (short)

1. Part 1 report folder: 00_Governance/Reviews/CE-REVIEW-CLAUDE-FULL-20261027-k7m2/ (all three files). Do not redo its work. Challenge it where evidence warrants.
2. AGENTS.md. Top entry only of 00_Governance/NEXT_SESSION.md.

## Still to review

A. Form code not yet read, under 02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/:
   - web/app.js in full, in ranges (save flow, drafts, conflict handling, error display, access controls in the browser).
   - outputs.py (report and diagram builders, export permission checks).
   - full-questions.json and web/index.html: beginner clarity, answer states ("I don't know yet"), permission wording.
   - rehearsal.py, launch.py, and the list of tests in test_app.py and test_collaboration.py (what each covers, what is missing). Do not run them.
B. Original approval records, checked directly (not via Codex's summary): S251, S257, S278, S285, S293, S297, S263, S264. State for each what it permits and what still waits.
C. Wider scope: 00_Governance/Planning/CE-S202-REVISION-20261017-d9e3/STAGE_ONE_PLAN_REVIEW.md, 00_Governance/PROJECT_SCOPE_SUMMARY.md (top entry plus the "Strategies and decisions to retain" section), 00_Governance/CE-136_WORKFLOW_SKILL_OPPORTUNITIES.md, USER_GUIDE.md and 11_Training_and_Adoption/User_Guide/. Look for: gaps in the service journey, conflicts between documents, work with no owner, missing dependencies.
D. Guides and assets: 09_Document_Templates/Review/CE-S258-CHECKLIST-PREP-20261025-d3f8/continuations/2026-10-26-c7d2-full-guide-content/full-pair-v0.1/ (REVIEW.md, FORM_TO_GUIDE_CONTENT_MAP.md, RETENTION_MAP.md, BACKGROUND_NOTES.md; open the HTML only as text). Check that the form-to-guide map matches the actual form code and question ids. Then 11_Training_and_Adoption/Skills/Review/clarity-guide-creator/SKILL.md (read only; do not load or edit), Approved_Library/README.md, and 01_Brand_System at folder level.
E. Part 1 open points to settle by reading, not running:
   - Finding 2 (failed save made durable by a later commit): re-read server.py:38-48 and the sqlite3 usage and say whether the code alone supports it. If it needs a test, say exactly which test and that it needs Brad's authority. Do not run it.
   - Whether model.py:21 hint can reach any view that app.js:225 does not override.
   - Whether app.js sends, stores or displays anything that conflicts with the privacy wording in policies.py.

## Output

Create one new folder under 00_Governance/Reviews/ named CE-REVIEW-CLAUDE-FULL-P2-<today's date>-<4 random letters/digits>. Do not overwrite anything. Write only:

1. PASTE_INTO_CODEX.md : the single file Brad pastes into Codex. Plain text, self-contained, under about 1,500 words. Start with the folder path and review ID. Then: the ranked findings (part 1 and part 2 merged, duplicates removed), each with: problem and practical effect, exact file and line, NEW / RECORDED / UNVERIFIED, smallest recommendation, main trade-off and dependency, authority needed, how to check if approved. Then: what was not reviewed, and a short list of questions Codex must check first. Do not link to other files as the only evidence; quote the line or heading.
2. REPORT_FOR_BRAD.md : plain English, under 300 words, starts with Done / Next / Decision needed, one recommended first step with its main trade-off.
3. FINDINGS_FOR_CODEX.md : full detail behind the paste file.
4. REVIEW_COVERAGE.md : what you examined, what you did not and why, environment, any truncated or inaccessible source.

## Finish your chat reply with

- Confirmed working environment.
- Links to the four saved files, and say plainly: "Paste PASTE_INTO_CODEX.md into Codex."
- Main limitations.
- "Review complete. Waiting for Codex to check the recommendations. No implementation started."

Do not claim you sent anything to Codex. Stop after reporting.

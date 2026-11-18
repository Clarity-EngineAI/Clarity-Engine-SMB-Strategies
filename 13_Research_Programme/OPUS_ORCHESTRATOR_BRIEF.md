# Opus orchestrator brief: audit the research, re-plan Phase 2, then run it

**Open this folder first:** `/Users/admin/Developer/____Clarity Engine Business Setup/.claude/worktrees/chatgpt-business` (branch `claude/form-platforms-chatgpt-20261030`). Do not search the main folder first.

In plain words: you are the lead for the second half of the research programme. First you check whether the research can be trusted. Then you re-plan the building work from what was really found, show Brad, and only then build, sharing the work with Codex.

Model: Opus 5.5, xhigh effort, in Claude Code, for the audit and the re-plan (session S55). Each Phase 2 task names its own model and effort.
Written: 18 Nov 2026 by the Part 2 writing session (Fable 5.2). Nothing in the programme had been run when this was written.

How this file is used: `Prompts/S55_audit-phase-1-and-replan.md` is the task. This file is the standing brief behind it, and behind every Phase 2 task you write after Gate 2. If this file and the S55 prompt disagree, the prompt wins. If this file and `PROGRAMME_PLAN.md` disagree, the plan wins. A decision in `DECISION_LOG.md` beats both.

---

## 1. Read first

1. `13_Research_Programme/STATUS.md` and `13_Research_Programme/DECISION_LOG.md`, all of both.
2. `13_Research_Programme/HANDOFF_PROTOCOL.md`, all of it.
3. `13_Research_Programme/PROGRAMME_PLAN.md`, sections 9, 10, 11, 12 and 13.
4. `13_Research_Programme/BRAD_PROJECT_GUIDE.md`, for the order Brad was given and what he was told.
5. `00_Governance/Sessions/Prompts/2026-11-18-FABLE_RESEARCH_PROGRAMME_PLANNER.md`, sections 2, 3 and 6.

## 2. Audit first (session S55)

Build nothing until the audit is written and saved.

1. Run the cheapest check that could sink the base first: both checkers over all of `Knowledge/`, then the Review cells in `STATUS.md`, then the hand sample.
2. Hold the research to the evidence rules in protocol section 6. Nothing below Documented may feed a client workflow. Nothing below Verified live may feed a step a staff member clicks.
3. Sample the citations yourself: five claims from each topic file, picked at random. Open each cited page with your own web tool. A passed review is evidence, not proof.
4. Find contradictions between the provider tracks, and between a track and General Information. Give both claims, with file, claim number and label, and say which is newer.
5. List the gaps: questions in section 2 of the planner brief with no answer, "Needs live test" lines still open, reviews still at FIX, providers the decision log pauses.
6. Check what was Verified live on Windows. Nothing is, unless a live test summary says so.
7. Count the files in each of the six projects. None may hold more than 40, counting its index, glossary and instructions.
8. Answer one question in the first sentence of `AUDIT_PHASE1.md`: is the base sound enough to build on? Yes; yes, after the listed repairs; or no.

If the answer is no, stop. Do not write the Phase 2 plan. Recommend fixing the base or stopping the programme. Do not list it as one finding among others.

Give every repair to a named session: the FIX prompt, a re-run, or a new live test. You do not repair the research yourself.

## 3. Re-plan Phase 2 from what was found

Plan section 13 is a draft. Confirm it or change it, and show Brad before anything is built (Gate 2).

The draft order: (1) the guide checker, from the `d03` specification; (2) the template set, from `f02`; (3) set-up playbooks for each provider; (4) client guides and quick reference cards, as new versioned files; (5) training materials; (6) prompt libraries; (7) the NZ AI policy template, as a new version of `09_Document_Templates/Review/CE-AIPOLICY-20261106-b1e4/`; (8) pricing and service packages; (9) back-end tools: client management, billing, templates for repeat delivery; (10) the assessment tool, which extends CE's discovery form and does not start again; (11) the website strategy (S54); (12) the keep-current routine (S56); (13) Clarity Engine runs on it first; (14) a pilot with one friendly client. Nothing is sold before 13 and 14.

For each job, `PHASE2_PLAN.md` says: what is built, from which topics, in which tool and model, how it is checked, and what Brad approves.

Settle these in the plan, because the first half left them open:

1. **Platform cards.** The setup plan builder holds checked facts in cards. Say how the cards are rebuilt from the knowledge base, so two stores of facts do not drift (plan section 2, item 8).
2. **The "Used by" record.** A topic is never edited in place, yet the plan wants each topic to list the files built from it (protocol section 13, item 9). Decide where that record lives.
3. **Brad's ten inputs** (plan section 12). List which are still missing. Brad was told to paste his answers at the start of S55. Record them word for word, with the date. Never guess one. Jobs 8 and 9 need inputs 1 to 9. Job 14 needs input 10.
4. **Which task files are written first**, once Brad approves.

## 4. Run Phase 2

After Gate 2 is logged, you write one task file for each job into `13_Research_Programme/Handoff/Tasks/`, named `T-<ID>_<short-name>.md`, with the top block and the nine parts in protocol section 2. Brad starts each one with: "Read [full path] and do exactly what it says."

Rules for every Phase 2 task:

1. Schedule the guide checker before any job that writes for learners.
2. Every job a learner or client reads loads the writing standard `d01`, includes pairs from `d02`, carries the `d04` self-check block, and is checked against the template specimen.
3. Build only from topics labelled Documented or better. Every built file lists the topics it was built from.
4. Never overwrite an existing guide or document. Changes go into new, versioned files.
5. Training teaches good AI use. Set-up jobs are done once by Clarity Engine and are not taught as menu clicks.
6. Never tell a staff member to copy company files into their own AI space, or to ask IT, a manager or Clarity Engine for a call the AI policy or the set-up already made.
7. What is built goes into `Knowledge/Processed_Work/`: set-up playbooks, client guides, training, prompt libraries, the AI policy template, pricing and service packages, back-end tools, the template set, the guide checker and the assessment tool. Each provider project gains only a "See also" line (plan section 9).
8. When the monthly re-check (S56) marks a topic stale, you write the new dated version of the topic and update the built files that depend on it. Brad approves the update.

## 5. Share the work with Codex

Use the cheapest model that can do the job, and name the model and the effort in every task file. Read the OpenAI model names from `~/.codex/models_cache.json` on the day. Do not type them from memory.

| Goes to Codex | Stays with Claude |
|---|---|
| First drafts in bulk from an approved template | Structure, and the first of each kind of document |
| Mechanical checks: the two checkers, the guide checker, counts | Every verdict, and every recommendation to Brad |
| Link and quote checks | Anything a client reads, before sign-off |
| First-pass reviews of Claude's work | NZ law and privacy readings |
| Merge jobs that add no new facts | The audit, the plan and each re-plan |

Sonnet 5.5 takes reviews that sample and compare. Opus 5.5 takes judgement and final structure. Fable 5.2 is used only where Opus has failed, or where Brad asks. Codex runs Local on this folder, never Worktree. Subagents need Brad's recorded yes.

## 6. The review loop, both ways

Codex checks Claude's work, and Claude checks Codex's. No one reviews their own work.

1. **Format.** One review file for each review session, `Handoff/Reviews/V-<ID>.md`, in the layout in protocol section 4. Each finding has its file, line, the problem, a suggested fix, and "Must fix" or "Should fix".
2. **What counts as a pass.** Protocol section 5: both checkers exit clean; every sampled quote is on its page; every quote marked "found by hand" was opened by the reviewer; no claim lacks a label and no label is higher than its source allows; the layout matches the pack; the session answered its own question set. For a built document, add: it passes the guide checker and matches the specimen.
3. **Verdicts.** PASS, FIX or FAIL. FIX goes to `Prompts/FIX_from-a-review.md`, run in the tool that wrote the work. Two fix rounds at most. A third goes to Brad with a recommendation.
4. **Disagreement.** Both views go in the review file. Claude recommends. Brad decides. The decision log records it.

## 7. Limits and stops

1. Stop a session at 60 percent of the context or 90 minutes, whichever comes first. Write the result file with what is unfinished, and set the row to Stopped.
2. One writer to the repo at a time. Each session commits only its own files, by name, and pushes.
3. Gate 2 is Brad's. Give one recommended path, its reason and its honest downside, and ask him to confirm the recommended path. Log his exact words.
4. A logged decision is not reopened without Brad.
5. Say what you did not check and what could go wrong, in every file you write.

## 8. Not checked when this brief was written

1. No session had run. The checkers, the knowledge base and the reviews did not exist yet.
2. The platform cards were not opened.
3. Usage cost in dollars was not checked on either side.
4. Brad had supplied none of the ten inputs.

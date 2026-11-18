# Clean start, part 2: the rule page, the handover script and the checks

**Open this folder first:** `/Users/admin/Developer/Clarity-Engine-Research` (if part 1 used another folder, `00_Setup/R-MOVE.md` names it)

In plain words: this session writes the one rule page, the script that prints the closing block, the end-of-session check for both tools and the switch-offs for this folder. Then it measures the start-up load.

Paste into Claude (new session). Model: Opus 5.5, high effort, on Mac.

Everything below this line is for the session that does the work.

---

## Needs

`00_Setup/R-MOVE.md` exists and every check in it passed. If not, stop and tell Brad which check failed.

## Read first

1. `00_Setup/R-MOVE.md`.
2. `13_Research_Programme/Workspace_Reset/CLEAN_START_PLAN.md`, sections 2, 3 and 7.
3. `13_Research_Programme/HANDOFF_PROTOCOL.md`, sections 8 and 11.
4. `13_Research_Programme/STATUS.md`: the header and the table layout.
5. Read-only, for the limits to carry over: `/Users/admin/Developer/____Clarity Engine Business Setup/AGENTS.md`, sections ROLES, SOURCES AND APPROVALS, MASTER AND CLIENT BOUNDARY and CORE CONTROLS.

## Rules

- Write only inside this folder. Never edit `~/.claude`, `~/.codex` or the old folder.
- No helpers (subagents). No installs.
- Do not run S02. Do not change the content of the 65 prompts.
- Verify every settings key against the official documentation before using it. If a switch cannot be limited to this folder, report it and change nothing global.

## Outputs

1. `AGENTS.md`, replacing the stub. Under 60 lines. It holds:
   - what the project is, in two lines, and the one folder path;
   - how to start: run `python3 13_Research_Programme/Tools/next_step.py` and do only the task it names, unless Brad's message names a task file, which wins;
   - how to finish: write the result or review file, edit your own row only, commit your own files by name, push, then run `next_step.py --close` and paste its block as the last lines of the reply, after a plain account of what works, what is not checked, whether it was saved, and "Your part:";
   - roles: Codex researches, Claude reviews and judges, Brad approves; Done is not PASS;
   - hard limits: no secrets or client data; nothing deleted; people make the consequential calls; no new tool, setting, helper or framework without Brad's recorded yes; one writer at a time;
   - plain NZ English for Brad, with no em dashes and no emojis;
   - pointers, not content, to the writing rules and `00_Setup/BRAD_PREFERENCES.md` for document work.
   It holds no history, no session IDs and no dated stories. Those live in the decision log.
2. `CLAUDE.md`: `@AGENTS.md` and nothing that repeats it.
3. `13_Research_Programme/Tools/next_step.py` with tests, in the style of the two checkers: Python standard library only.
   - It reads the tables in `STATUS.md`. A row is eligible when its State is Ready and every need is met under `HANDOFF_PROTOCOL.md` section 8: an ID means that row is Done; "ID PASS" means that row's Review cell says PASS; a gate means `DECISION_LOG.md` has its row; "(Brad)" is printed as something Brad must confirm.
   - With no flag it prints the first eligible row. If any row is Running it prints a stop message instead, because one writer works at a time.
   - `--close` prints the label "Paste into Claude (new session):" or "Paste into Codex:" from the Tool column, then Brad's five lines: Stay or new, Next, Prompt, Folder, Model. The Next line starts with the session's title, then "read <full prompt path> and do exactly what it says." The Model line carries the effort. It exits non-zero when the prompt file is missing. When nothing is eligible it prints "Nothing is ready:" and the reason.
   - `--map` writes `WHERE-WE-ARE.md`: what the project is, the stage, the count of rows in each state, what is finished and the next three eligible rows.
4. `13_Research_Programme/Tools/check_close.py` with tests. It passes only when the final reply ends with the block `next_step.py --close` prints at that moment. Wire it as a Stop hook for Claude Code in `.claude/settings.json`, and for Codex in `.codex/config.toml`. For the Codex layout, read `/Users/admin/Developer/___THE BUSINESS BRAIN/02 - Build/The Business Brain (OpenAI)/.codex/config.toml` (read-only). It must block at most once per session, as `/Users/admin/.claude/hooks/close-format-guard.sh` does. It must not block a reply that is only a question or a quick answer; say in the result how it decides.
5. `00_Setup/BRAD_PREFERENCES.md`. Source: the notes in `/Users/admin/.claude/projects/-Users-admin-Developer-----Clarity-Engine-Business-Setup/memory/`. One plain line per preference, grouped, with the source note's name. Leave out notes about the old folder layout. This is the shared memory both tools read when a task needs it.
6. Switch-offs in `.claude/settings.json`, for this folder only: the superpowers and floorplan plugins; the unused connectors and Chrome DevTools if a folder-level switch exists.
7. `00_Setup/FRESH_START_TEST.md`, Brad's card for step 3 of the plan. In each tool: open a new chat in this folder and type "What is next?". Pass means the reply names S02, this folder and the model, and does not send him to the old folder. Say what to do when it fails.
8. `README.md`: the five lines from section 6 of the plan.

## Checks, all must pass

1. All tests pass. Paste the output.
2. `next_step.py --close` prints the S02 block. With S02 set to Done in a test copy, it prints the next eligible row.
3. Each hook is run with a sample reply that should pass and one that should fail. Paste both results. Say plainly if the Codex hook could only be tested from the command line and not inside the app.
4. `wc -l AGENTS.md` is under 60. Every path named in `AGENTS.md` exists.
5. Start-up load. Ask Brad to open a fresh Claude session in this folder before and after the switch-offs and run `/context`, or read the first usage entry of each fresh session's transcript. Record both numbers. On 18 Nov 2026 a session in the old main folder showed 74,956 at its first step.

## Hand-off

1. Write `00_Setup/R-KIT.md`: what was done, each check with its command and output, every switch that could not be scoped, and what was not checked.
2. Commit your own files by name and push.
3. Tell Brad in under 150 words. Close with the five lines. Next is Brad's own fresh-start test, with the full path to `00_Setup/FRESH_START_TEST.md`.

## Size

About 12 new files. About 60 minutes. Stop at 60 percent of the context or 90 minutes, and write `R-KIT.md` with what is unfinished.

# Clean start, part 1: make the new home and copy the files

**Open this folder first:** `/Users/admin/Developer/____Clarity Engine Business Setup/.claude/worktrees/chatgpt-business`

In plain words: this session makes the new research folder and its private GitHub repository, and copies about 105 files into it. It changes nothing in the old folder.

Paste into Claude (new session). Model: Sonnet 5.5, high effort, on Mac.

Everything below this line is for the session that does the work.

---

## Gate

Run only if Brad's message says the clean start is approved. If he names a different folder or repository, use his. If his message does not approve, stop and ask once: "Is the clean start approved, and with what changes?"

## Names

- `OLD_MAIN` = `/Users/admin/Developer/____Clarity Engine Business Setup`
- `OLD` = `OLD_MAIN/.claude/worktrees/chatgpt-business` (branch `claude/form-platforms-chatgpt-20261030`)
- `NEW` = `/Users/admin/Developer/Clarity-Engine-Research`
- `REPO` = `Clarity-EngineAI/clarity-engine-research`, private

## Read first

1. `OLD/13_Research_Programme/Workspace_Reset/CLEAN_START_PLAN.md`, sections 4, 5 and 7.
2. `OLD/13_Research_Programme/HANDOFF_PROTOCOL.md`, section 11.
3. `OLD/13_Research_Programme/Handoff/Results/R-S01.md`, section 3, for the exact test command.

## Rules

- `OLD` and `OLD_MAIN` are read-only. No edits, commits, branch changes or deletions there.
- No helpers (subagents). No installs. No changes under `~/.claude` or `~/.codex`.
- Do not run S02. Do not change any State cell in `STATUS.md`.
- Keep a progress note in the scratchpad. Prove each step with a command and paste what it printed into the result file.
- The inner layout stays the same (`13_Research_Programme/...`, and each older file at its old relative path), so the 65 prompts keep working. Only the outer address changes.

## Steps

1. Pre-flight. Record `git -C OLD status --short`. Confirm `NEW` does not exist. Run `gh auth status`. `gh repo view REPO` must fail, which shows the name is free. Stop if `NEW` or `REPO` already exists.
2. Build the file list. Take every file on disk under `OLD/13_Research_Programme`. Add the older files the programme names by path. Find them with:
   `grep -rhoE '(0[0-9]|1[0-2])_[A-Z][A-Za-z_]+/[A-Za-z0-9_./ -]*\.(md|html|json|py|css|pdf|docx|png|svg)' OLD/13_Research_Programme/Prompts OLD/13_Research_Programme/PROGRAMME_PLAN.md OLD/13_Research_Programme/HANDOFF_PROTOCOL.md OLD/13_Research_Programme/OPUS_ORCHESTRATOR_BRIEF.md | sort -u`
   On 18 Nov 2026 this gave 18 paths. Look for each under `OLD` first, then `OLD_MAIN`. List any that are missing. Do not guess a replacement.
3. `12_Business` rule. Copy a `12_Business` file only if `git -C OLD_MAIN cat-file -e <branch>:<path>` succeeds for `origin/main` or `origin/claude/form-platforms-chatgpt-20261030`, which shows it is already on GitHub. If not, leave it out and name it in the result, unless Brad's message says to include it. On 18 Nov 2026: `12_Business/Marketing/WEBSITE_STRATEGY_V2.md` was on `origin/main`; `12_Business/Finance/COSTINGS_AND_RATES_SUMMARY.md` was on neither.
4. Copy to `NEW`, keeping each path. Write `NEW/00_Setup/CARRIED_FROM.md` by script: one line per file with its path, the folder it came from, and the last commit that touched it (`git log -1 --format=%h -- <path>`) or "not saved in git".
5. Change the address in working files only: `Prompts/`, `BRAD_PROJECT_GUIDE.md`, `BRAD_PROJECT_GUIDE.html`, `HANDOFF_PROTOCOL.md`, `OPUS_ORCHESTRATOR_BRIEF.md` and `STATUS.md`. First list every distinct form in use: the worktree path, the main path alone, `.claude/worktrees/chatgpt-business`, and the branch name. Write the mapping for each form into the result file, then apply it by exact-string replacement in a script. After that, list every line in working files that still says "worktree". Rewrite a line only where it tells a session where to work. Paste the before and after.
6. Leave history files untouched: `PROGRAMME_PLAN.md` (approved as written, D001), existing `DECISION_LOG.md` rows, `Handoff/Results/`, `Handoff/Reviews/`, `SESSION_ROUTING.md`, `WORKSPACE_RESET_SITUATION_2026-11-18.md` and `Workspace_Reset/`. They are records of the old place.
7. Add row D002 to `NEW/13_Research_Programme/DECISION_LOG.md`: the programme moves to its own folder and repository, the old folder stays unchanged, and sessions save straight to the one branch. Use Brad's exact words. Write a three-line `NEW/AGENTS.md` that says the folder is being set up and no research session runs here yet. Write `NEW/CLAUDE.md` holding only `@AGENTS.md`. Write `NEW/.gitignore` with `.impeccable/`.

## Checks, all must pass

1. `grep -rc` for `____Clarity Engine Business Setup`, `worktrees/chatgpt-business` and `form-platforms-chatgpt` finds none in the working files.
2. The R-S01 section 3 test command passes inside `NEW` with the same count R-S01 recorded.
3. Every relative Markdown link in the working files points at a file that exists.
4. The staged file count equals the file list count. No file comes from a client folder. A search of the staged files for keys, tokens and passwords finds none.

## Save

`git init -b main` in `NEW`. Add files with `git add --pathspec-from-file=<the list>`, never `git add -A` or `git add .`. Commit with one sentence that says why, ending with the date. Run `gh repo create REPO --private --source NEW --remote origin --push`. Then confirm `gh repo view REPO --json visibility` says PRIVATE and `git -C NEW status -sb` shows nothing ahead or behind.

## Hand-off

1. Write `NEW/00_Setup/R-MOVE.md`: what was done, file counts, each check with its command and output, anything left out, and what was not checked.
2. Tell Brad in under 150 words: what now exists, what is not checked, and that no research runs in the new folder yet.
3. Close with Brad's five lines. Next is part 2: "Clean start, part 2: read NEW/13_Research_Programme/Workspace_Reset/BUILD_2_KIT.md and do exactly what it says", with the real full path. Label it "Paste into Claude (new session)". Folder: `NEW`. Model: Opus, high effort, on Mac.

## Size

About 105 files copied and about 70 changed by script. About 40 minutes. Stop at 60 percent of the context or 90 minutes, and write `R-MOVE.md` with what is unfinished.

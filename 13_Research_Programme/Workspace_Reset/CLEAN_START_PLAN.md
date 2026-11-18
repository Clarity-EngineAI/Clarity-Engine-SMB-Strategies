# Clean start plan for the research programme

In plain words: yes, make a fresh start. Give the research programme its own small folder and its own private GitHub repository (the online saved copy of a project). Leave the old folder exactly as it is. Then add three guards so the mess cannot grow back: one short rule page, one handover block made by a script, and one automatic check when a session ends.

Status: proposed by Fable 5.2 for Brad on 18 Nov 2026. Not approved. Nothing has been moved, deleted, merged, installed or switched off. It answers the situation note `13_Research_Programme/WORKSPACE_RESET_SITUATION_2026-11-18.md`.

A new folder alone will not fix this. The fix is having one of each thing, and a check that keeps it that way.

## 1. What I measured

1. The programme needs about 105 files. They sit in a folder of 20,765.
   The research folder held 85 files before this plan was added. Its prompts and plan name 18 older files by path.
2. The work is in a hidden side folder called a worktree (a second copy of the project, on a different branch). VS Code opens the main folder. That is why sessions and links keep landing in the wrong place.
3. The old main folder has 15 files whose names read like a starting point, such as NEXT_SESSION, STARTUP_READING_GUIDE, WHERE-WE-ARE, PROJECT_MAP, FIND_IT and README. Any of them can look like the front door. Your Developer folder also holds 12 items with Clarity in the name.
4. The old rule page, `AGENTS.md`, is 3,284 words. Both AIs read all of it before every job. Much of it is about October's brand and training work.
5. Four different "how to end a session" layouts are in force at once. A fifth, older one is still enforced by an automatic check. Claude and Codex each follow a different mix.
   They are: the old rule page (Done, Next, Decision needed, plus a ten-step close-out); your global Claude rules (five closing lines); an older TL:DR rule file that still loads; and each research task's own hand-off part.
6. None of them makes the AI finish with the next prompt, the tool, the folder and the model in one block. S01's task only asked for "which row runs next". The situation note says Codex then added the old "Resume Clarity Engine" line because the old rule page required it.
7. A Claude session here starts with about 75,000 tokens already used (a token is the unit AI reading is counted and billed in). This session had 74,956 at my first step. Your token tool estimated 41,490, so it misses about 45 percent of the load.
8. Today's routing fix did not reach this session. I started in the main folder 30 minutes after the fix. The project's two rule pages were not in my starting instructions. I could not find out why.
9. The old repository has 215 branches on this Mac. 197 of them are named `codex/`. The main folder has 2,496 changed or unsaved items.
10. 64 of the 65 rows in the queue are still to do. Fixing the ground once is cheaper than paying for the confusion on each one.

## 2. The clean setup: one of each

This is the part you can reuse on other projects.

1. One folder. An ordinary folder that VS Code and Codex both open directly. No worktree. One branch.
2. One rule page. A new `AGENTS.md` of under 60 lines. Codex reads it. Claude reads it through a one-line `CLAUDE.md`. It says what the project is, where the queue is, how to start, how to finish and the hard limits. Everything else is read only when a task needs it.
3. One queue. `STATUS.md`, as now. It already names the tool and the model for every session.
4. One decision record. `DECISION_LOG.md`, as now.
5. One handover block, printed by a script. The script reads the queue and prints the closing lines. The AI pastes them. It cannot forget the model or point at old work, because it does not write those lines.
6. One check at the end. A hook (a small program the AI tool runs by itself) stops a session from closing when the block is missing or names a file that is not there. Claude already runs a hook of this kind. Your Business Brain project has one set up for Codex.
7. One memory: the project's own files. Decisions go in the decision log. Your standing preferences go in one preferences page. Both AIs can read those. Claude cannot see Codex's private memory, and Codex cannot see Claude's, so neither is relied on.
8. One progress page, `WHERE-WE-ARE.md`, written by the same script from the queue. It cannot disagree with the queue.

The closing block is your own five lines, with the tool named above them. Codex's rule files do not contain them today. Both tools would get the same lines from the same script:

```text
Paste into Claude (new session):
Stay or new: Start a new session - S01 is done and S02 is a different job
Next: Review the research checkers: read <full path>/Prompts/S02_review-the-checkers.md and do exactly what it says.
Prompt: <full path>/Prompts/S02_review-the-checkers.md
Folder: <full path of the one folder>
Model: Sonnet, medium effort, on Mac
```

Above the block, each AI still says in plain words: what now works, what is not checked, whether it was saved, and "Your part:".

## 3. Add-ons: keep, switch off, remove

Keep:

1. The queue, the decision log, the 65 prompts and the two checkers with their tests.
2. Web search for Claude (Tavily), to check quotes.
3. Your token warnings at 200,000 and 300,000.
4. The stop-slop writing skill.

Switch off for the new folder only. They stay on in your other projects:

5. Superpowers. It tells every session to load extra instructions before it answers anything. The task files already carry the method.
6. Floorplan (code maps).
7. The connectors (links from Claude to outside services) this project never uses: Higgsfield video, Gmail, Calendar, Drive, Docs, Sheets, Slides, TypeUI and Composio.
8. Chrome DevTools.

Remove from your global Claude setup. This touches every project, so it needs its own yes later:

9. The CARL and RTK notes in your global rules. Neither helper is switched on in this project.
10. The TL:DR rule file. Your global rules say it is replaced, but it still loads every session.
11. The close check that enforces the older layout (`close-format-guard.sh`).
12. Twelve GSD hook files that no setting runs. Folders from five earlier frameworks (GSD, PAUL, BASE, AEGIS, Skillsmith) are also still there. That session checks each one and removes only what nothing uses.

Matt Pocock's skills:

13. They are already on your Mac. 38 of his 39 skills sit in your shared skills folder, which holds 83 skills in total.
14. They are made for software engineers writing code: tests, code reviews, tickets. This programme reads, quotes, checks and writes documents.
15. His main idea is right, and this plan uses it: small tools you call on purpose, not a framework that runs the show.
16. Three are worth using. `grill-me` asks you questions before a plan is written. `wait-what` re-explains a message you did not follow. `teach` walks you through a topic over several sessions, which suits learning this setup. His page says they run only when you type them.
17. His `handoff` skill does not fit. It saves the handover to a temporary folder and has no model or paste line.
18. So: use three, and do not build on it.

## 4. The steps

Each step is one session. No research session runs anywhere until step 3 passes.

1. Move. Make the folder and the private repository. Copy the files. Change the old folder address inside the copies with a script (about 240 places in about 70 files). Pass means: a search for the old address finds none in working files, the checker tests still pass, and every link opens.
   Claude Code, Sonnet 5.5, high effort. Prompt: `Workspace_Reset/BUILD_1_MOVE.md`.
2. Kit. Write the rule page, the script and its tests, the end-of-session check for both tools, the preferences page (from Claude's 27 saved notes) and the switch-offs. Measure the start-up tokens before and after.
   Claude Code, Opus 5.5, high effort. Prompt: `Workspace_Reset/BUILD_2_KIT.md`.
3. Fresh-start test. You open a new chat in each tool in the new folder and type only "What is next?". Both must name S02, the right folder and the right model. Then S02 runs as the first real job there.
4. Mark the old folder. Add a "research has moved" line to the top of its rule pages. Take one full backup copy of the old folder (4.3 GB). Needs its own yes.
5. Global tidy: section 3, items 9 to 12. Needs its own yes.
6. Starter kit. Copy the empty setup into a template you can reuse, with a one-page guide.

## 5. What your yes covers

Yes to step 1 means:

1. Make one new folder: `/Users/admin/Developer/Clarity-Engine-Research`.
2. Make one new private repository in your GitHub account: `Clarity-EngineAI/clarity-engine-research`.
3. Copy files into it. Nothing is moved or deleted.
4. In the new folder, both AIs save straight to the one branch, their own files only. The old saving rules stay in force in the old folder.
5. Two of the 18 older files are from `12_Business`. Your website strategy is already on GitHub, so it is copied. Your costings summary is not on GitHub, so it stays out unless you say to include it.

It does not cover: changing or deleting anything in the old folder, merging branches, global settings, making anything public, or starting S02.

To change the name or the place, say so with your yes.

## 6. What you do each session afterwards

1. Open the one folder.
2. Open the tool the last block named.
3. Pick the model it named.
4. Paste the Next line.
5. At the end the AI gives you the next block. Go back to line 2.

## 7. Not checked, and what could go wrong

1. I did not open every older file. The 18 are those named by path in the prompts, plan, protocol and Opus brief. Folders named without a file, such as the brand kit, are not counted. They get copied when a session needs them, each with its source noted.
2. The switch-offs are not tested. If one cannot be limited to one folder, step 2 reports it and changes nothing global.
3. I have not seen a Codex end-of-session hook run. Step 2 tests it.
4. The start-up saving is not measured. No number is promised until step 2 measures it.
5. S01 still has no independent review. Done is not PASS.
6. The old folder's 2,496 unsaved items stay as they are until the step 4 backup.
7. Why this session missed the project's rule pages is not known. The step 3 test exists to catch exactly that in the new folder.
8. The 15 start-here files were counted by name. I did not open them.
9. The rule pages in the research worktree are not saved on the research branch. They are saved on Codex's separate routing branch.

Session sweep: write one report for the mind map, then save your own unsaved work.

Model: any model that can read and write files on this computer (Codex or a ChatGPT session with folder access). Plain chat with no folder access cannot do this; use the copy-and-paste prompt instead.

## Paste this into each session

You are helping with Clarity Engine, a NZ business that sets up and trains small businesses on AI tools. Work only from this session. Do not guess. Use plain NZ English, no em dashes, no emojis.

Folder: /Users/admin/Developer/____Clarity Engine Business Setup

Part 1. Write one report.
1. Copy `00_Governance/Reviews/CE-MINDMAP-20261030-7b3e/Session_Reports/REPORT_TEMPLATE.md` to a new file in the same folder named `YYYY-MM-DD_short-session-title.md`.
2. Fill it in from this session only. One block per thing you made, changed, decided or left unfinished. Say "not sure" rather than filling a gap. Write "client, name held back" instead of client names or private details.
3. Do not edit any other file in that folder.

Part 2. Save your own unsaved work.
1. List the files this session changed. Save only those, with explicit paths. Never `git add -A` or `git add .`.
2. Follow `00_Governance/CE-130_ROUTINE_SAVING_POLICY.md`: use a branch starting `codex/` (or `claude/` if you are Claude), no merge, no force push, no reset, no stash, no deletion.
3. Never save secrets, private client material or files with unclear rights. List those in the report instead.
4. Include your report file in the same save. Push, then check the commit is on GitHub.
5. If anything fails or looks unsafe, stop, save nothing, and say so in the report.

Part 3. The save lock.
1. At the start, check `.git/clarity-engine-save.lock`. Write in the report whether it existed and what it said.
2. If it exists and you did not create it, another session may be saving. Do not touch it and do not save. Write its contents in the report and stop Part 2.
3. If you created it in this session, remove it only after the push is checked. Remove nothing else.

Finish with: what you saved, what you held back and why, and the path of your report.

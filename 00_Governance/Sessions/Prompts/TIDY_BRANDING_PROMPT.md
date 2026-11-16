# Prompt: tidy the brand folder (current only up front, old archived)

In plain words: this puts the current brand front and centre in `01_Brand_System/` and moves the old, unused versions into an archive. Nothing is deleted and nothing current is changed.

Paste into: Claude
Open this folder first: /Users/admin/Developer/____Clarity Engine Business Setup (the main folder, branch claude/website-rethink-20261104)
Model: Opus, high effort, on Mac (it moves many files and every link must keep working)

## The one rule above all others

The current versions must come out of this exactly as they went in. Do not edit, rename, move or re-export anything on the Keep list. If a step could touch a Keep item, stop and ask Brad.

## Links in your replies

Every file link in a reply is a full path starting `/Users/admin/Developer/____Clarity Engine Business Setup/`. Run `test -f` on each one in the same turn before sending. A .pptx opens in PowerPoint and an .html in Chrome, so say that and give the full path.

## Keep list (current: leave exactly where it is)

Read these first, in this order, and treat them as the truth:
1. `01_Brand_System/CURRENT_DESIGN_GUIDE.md` names what is current.
2. `01_Brand_System/Current/CONSUMERS.md` lists what still depends on older things.
3. `01_Brand_System/DESIGN_GUIDE_HISTORY.md` says how old versions are kept and restored.
4. `01_Brand_System/Current/GUIDE_AND_DOCUMENT_STYLE.md` is the document style (Brad: "the over ruling style guide").

Keep, per those files:
- `Current/` (all of it: colours, fonts, logo kit, icons, templates, assets).
- `Website_Mockup_v13_Document_Style/` (the current website look).
- `CURRENT_DESIGN_GUIDE.md`, `DESIGN_GUIDE_HISTORY.md`.
- Anything listed above as a link target, and anything a Keep file links to.
- `../DESIGN.md` and `../09_Document_Templates/Review/CE-AIPOLICY-20261106-b1e4/` (the document benchmark), outside this folder, not to be touched.

## Move candidates (probably old; each needs proof before it moves)

`Brand_Kit_v3/`, `Website_Mockup_v0.1` to `v12`, `v10a`, `v10b`, `v10c`, `Website_Mockup_v10_Compare`, `Website_Mockup_v11*`, `Website_Mockup_v13_Compare`, `TypeUI_v8_1_Design_Package_Review/`, `Clarity_Engine_v8_1_TypeUI_Import_Review.zip`, `CE-012_DOCUMENT_STYLE_GUIDE.md` and its preview, `Review/`, `Monthly_Series/`, `Website - screenshots/`, `Logo Files Schoolwide.zip`, `Website headling options.docx`, the loose `ChatGPT Image ...png`, and inside `Current/`: `BS1-draft-1`, `BS1-draft-2`, `COLOUR_REVIEW`, `REVIEW_SHEET.html`, `fonts-local` (a link to Downloads: do not follow it).

Caution: `Current/` items above are inside the Keep folder. Only move one if the design guide itself calls it a draft or history AND nothing live links to it. `BS1-draft-2` is linked from the design guide (type sizes), so it probably stays.

## Steps

1. Show a numbered plan of 5 to 7 steps and say: "About N files, about N minutes, helpers: yes/no. Go?" Wait for yes.
2. Safety copy. Confirm the working tree can be restored: run `git status` on `01_Brand_System/` and list untracked files (there are some, such as `Brand_Kit_v3/assets/*.ttf` and `Review/CE-BLUE-FOUR-20261030-b4e7/*.json`). Untracked files are not protected by git, so copy them to `/Users/admin/Developer/_brand_tidy_backup_20261116/` first and quote the file count.
3. Foundation check, per `~/.claude/rules/verify-before-build.md`. For every folder on the move list, search the whole repo (not only `01_Brand_System/`) for links and paths pointing into it: markdown links, HTML `src` and `href`, scripts, `AGENTS.md`, `FIND_IT.md`, manifests, `Website_v8_1_TypeUI_Working_Copy/`. Quote each search and what it excluded. Output a table: folder, who links to it, verdict (safe to move / stays / update links).
4. Show Brad the table and wait for yes. This is the last point before anything moves.
5. Move with `git mv` into `01_Brand_System/_Archive/` (or the name `DESIGN_GUIDE_HISTORY.md` already uses). Untracked files move with plain `mv`. Keep the folder names unchanged so old links are easy to repair. Update any link the check said would break, in the same step.
6. Write a one-page `01_Brand_System/README.md`: what is current, where it is, the archive in one line, links (full relative paths that exist) to the four files in the Keep list. Update `CONSUMERS.md` and `DESIGN_GUIDE_HISTORY.md` with the move, dated, noting Brad's approval.
7. Prove it. Run a link check over `01_Brand_System/` and every file that pointed into it. Compare the Keep list before and after with `git diff --stat` and a file hash list: Keep files must show zero changes. Quote the commands and results. Then one commit, specific paths only (the repo has many unrelated uncommitted files; never `git add -A`), and push to the tracked branch.

## Do not

- Delete anything. Rewrite history. Force-push.
- Change a colour, font, logo or any text in a Keep file.
- Touch `Website_v8_1_TypeUI_Working_Copy/`, `00_Governance/` or other worktrees, except to fix a path.
- Follow the `fonts-local` link into Downloads.
- Fix the teal finding below here. Report it only.

## Finding to report, not fix

Brad believes the v13 website uses no teal, and teal is banned in forms and documents. `Website_Mockup_v13_Document_Style/site.css` defines `--tide: #005860` (line 17) and uses it for link colour (lines 103 and 230) and `.rate-checks` (line 293). Run `grep -n "tide\|005860" site.css` and tell Brad plainly. The website is allowed Tide per `CURRENT_DESIGN_GUIDE.md`, but Brad may want it removed. His call, a separate task.

## Close

Report in plain words: what moved (count), what stayed and why, the backup location, the link-check and Keep-unchanged proof, the commit, and the teal finding. End with the five-line session close. One task only; stop after.

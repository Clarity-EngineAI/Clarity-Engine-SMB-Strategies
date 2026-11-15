# Prompt: professional brand filing, register and archive rule

In plain words: this files every old brand, website and media version into a type-sorted archive, leaves only current items at the top of `01_Brand_System/`, and adds a register so the current version of anything is one click away. Nothing is deleted in this session.

Paste into: Claude
Open this folder first: /Users/admin/Developer/____Clarity Engine Business Setup (main folder, branch claude/website-rethink-20261104)
Model: Opus 5.5, high effort, on Mac
Replaces: `01_Brand_System/TIDY_BRANDING_PROMPT.md` (its first run stopped at the approval table; nothing was moved).

## Brad's goal and authority (16 November 2026)

Brad: "I approve access and management of all files in this process regardless of any standing rules. I want you to run the most logical and stable solution for the brand and associated media file cleanup."

The end state Brad wants:
1. Open `01_Brand_System/` and see only the latest version of each item: colours, fonts, logo kit, media assets, templates, website.
2. A file register (index) of current versions, so Claude stops using retired things (for example teal in design assets).
3. A rule going forward: when a file is superseded, it moves to `_Archive/<type>/` and the register is updated.
4. Claude can trace the path from any current file back to what it replaced.
5. Quick access to the logo kit, for example to send to an event sponsor (that pack is the next task, not this one).

Brand content does not change. No colour, font, logo or wording in a current file changes. Only file locations, and the path text pointing at them, change.

## What the first run already found (re-check, do not trust)

- Backup: `/Users/admin/Developer/_brand_tidy_backup_20261116/` holds 22,448 files (1.5 GB), a full copy of the original move list. It does NOT cover the items added since: `Website_v8_1_TypeUI_Working_Copy`, `Website_v8_2_First_Screen_Copy`, `Website_Picture_v1`, `Website_Picture_v2`, `Website_Proof_v1`, `Website_Strategy`, `PHOTO_INDEX.md` and the Pangram font pack. Copy those in first (skip the 1.16 GB Pangram pack: the original is in `/Users/admin/Downloads/the-pangram-pangram-font`).
- Link checker: `00_Governance/Sessions/Prompts/2026-11-16-BRAND_FILING_TOOLS/linkcheck.py`. It reads every markdown link, `href`, `src` and `url()` in the repo and predicts which break after a move. On 16 November, 36,085 links were already broken before any move. Count new breaks only.
- 596 files point into `01_Brand_System/Current/`. Do not reorganise inside `Current/`; it is already sorted by type.
- `01_Brand_System/Review/` is 1.4 GB with 21,069 files, including 16 ignored nested git copies (`local-evidence/`). `git mv` of the folder moves those with it; check the file count before and after.
- Several old `Review/` pages show the v6, v7 and v8 mockups through relative links (for example `Review/CE-S086-FONTMOCKUP/START_HERE.html`, `Review/CE-S100-HERO/index.html`). Their `.json` proof files may record the old file state.

## Target layout

```
01_Brand_System/
  README.md               front door: "need X? open Y"
  BRAND_REGISTER.md       one row per current item
  CURRENT_DESIGN_GUIDE.md
  DESIGN_GUIDE_HISTORY.md
  Current/                unchanged inside, except the drafts below move out
  Website_Mockup_v13_Document_Style/
  _Archive/
    README.md             the filing rule and an old path -> new path table
    Website/  Brand_Rules/  Logo_Brand_Kit/  Images/  Document_Templates/
    Slides/  Video/  Fonts/  Colours/  Review_Records/
```

Moves (keep each folder's own name inside its type folder):
- Website: `Website_Mockup_v0.1`, `v2` to `v12`, `v9_Compare`, `v9a/b/c`, `v10_Compare`, `v10a/b/c`, `v11_References`, `v11_TypeUI_Exploration`, `v13_Compare`, `Website_v8_1_TypeUI_Working_Copy`, `Website_v8_2_First_Screen_Copy`, `Website_Picture_v1`, `Website_Picture_v2`, `Website_Proof_v1`, `Website_Strategy`, `TypeUI_v8_1_Design_Package_Review`, `Clarity_Engine_v8_1_TypeUI_Import_Review.zip`, `Website headling options.docx` and its Word lock file.
- Brand_Rules: `Brand_Kit_v3`, `CE-012_DOCUMENT_STYLE_GUIDE.md`, `CE-012_DOCUMENT_STYLE_PREVIEW.html`, `Current/BS1-draft-1`, `Current/REVIEW_SHEET.html`.
- Colours: `Current/COLOUR_REVIEW`.
- Logo_Brand_Kit: `Logo Files Schoolwide.zip`.
- Images: `ChatGPT Image 29 Oct 2026, 01_45_04a.png`, `Website - screenshots`.
- Document_Templates: `Monthly_Series`.
- Fonts: the Pangram folder and its zip (ignored by git; check `git check-ignore` still matches after the move, `.gitignore` line 30 is `*.zip`).
- Review_Records: `Review/`.
- `PHOTO_INDEX.md` moves next to the image register: `Current/LOGO_BRAND_KIT/IMAGES/PHOTO_INDEX.md`.
- `TIDY_BRANDING_PROMPT.md` moves to `00_Governance/Sessions/Prompts/`.
- Stays: `Current/BS1-draft-2` (the design guide uses it for type sizes) and `Current/fonts-local` (a link into Downloads: never follow it).
- Slides and Video start empty with a `.gitkeep` and a line in `_Archive/README.md`.

## Steps

1. Show this plan as 5 to 7 numbered steps with "About N files, about N minutes, helpers: no. Go?" Wait for yes.
2. Safety. Extend the backup (see above) and quote the file count. Hash every file in `Current/`, `Website_Mockup_v13_Document_Style/`, `CURRENT_DESIGN_GUIDE.md`, `DESIGN_GUIDE_HISTORY.md`, `../DESIGN.md` and `09_Document_Templates/Review/CE-AIPOLICY-20261106-b1e4/` into a "before" list (395 files on 16 November).
3. Move. Use `git mv` for tracked items and `mv` for untracked ones. Count files before and after for each item.
4. Fix links with a script, not by hand. Build an old-to-new path map. For every clickable link that worked before the move, rewrite it to the new relative path. Also rewrite path text (`01_Brand_System/<moved>/...` and the relative forms) in live files: `Current/`, the two guides, `AGENTS.md`, `FIND_IT.md`, `PROJECT_MAP.md`, `PRODUCT.md`, `DESIGN.md`, `04_Memory_and_Knowledge/PROJECT_CONTEXT.md`, `11_Training_and_Adoption/`, `12_Business/`, the build scripts in `09_Document_Templates/Review/CE-WORKFLOWMAP-20261107-c3a7/` that read v12, and the moved website folders' own `AGENTS.md` and `.agents/` notes. Leave history wording alone (`00_Governance/Reviews`, `Sessions`, `02_Discovery` snapshot copies and `.json` proof files); the path table in `_Archive/README.md` resolves them. For every file inside `Review_Records` whose links you rewrite, write `_Archive/Review_Records/RELINK_RECORD.json`: file, SHA-256 before, SHA-256 after, each exact text change. The unedited originals are in the backup. That keeps the old proofs checkable.
5. Files other sessions are editing. `00_Governance/NEXT_SESSION.md`, `NEXT_SESSION_MANIFEST.md`, `PROJECT_MANIFEST.md`, `PROJECT_SCOPE_SUMMARY.md` and `FIND_IT.md` had uncommitted changes before this work. Stage only your own changes. Apply the same rewrite to the HEAD copy, then stage it with `git hash-object -w` and `git update-index --cacheinfo`. Never commit someone else's edits.
6. Write the front door and the register.
   - `README.md`: one page, "need X? open Y" for logo files, logo rules, colours, fonts, icons, slides, Word templates, email signature, video background, images, website, document style.
   - `BRAND_REGISTER.md`: one row per current item, with item, current file (link), date, decision ID, status, and the earlier versions it replaced (archive link). Read each item's own record for the date and decision; do not guess. Add a "Never use" section: retired colours and fonts, the wrong-logo files, and teal in forms and documents. Put the teal finding below in it as an open question for Brad.
   - `_Archive/README.md`: the filing rule and the old-to-new path table.
   - Update `CONSUMERS.md` and `DESIGN_GUIDE_HISTORY.md` with the move, dated, citing Brad's approval above.
   - Add the filing rule to `AGENTS.md` (design section, three lines), and save it as a Claude memory.
7. Prove it. Re-run `linkcheck.py`: new breaks must be 0, or each one listed with a reason. Re-hash the Keep list: only path-text edits allowed; list each changed file with the line changed. Re-check `git status` so no unrelated file is staged. Commit with specific paths only, then push to the tracked branch.

## Finding to report, not fix

`Website_Mockup_v13_Document_Style/site.css` sets `--tide: #005860` (line 17) and uses it for text and link colour (lines 103 and 230) and `.rate-checks` (line 293). Checked on 16 November with `grep -n "tide\|005860" site.css`. `CURRENT_DESIGN_GUIDE.md` allows Tide on the website, but Brad believes v13 has no teal. Ask him whether it should go; that change is its own task.

## Do not

- Delete anything. Rewrite history. Force-push.
- Change brand content (colours, fonts, logos, wording) in any current file.
- Remove worktrees (that is Part 2).

## Close

Report: what moved (count per type), the backup location, link-check and Keep-hash proof, the commit, and the teal question. Then the five-line session close. Next task: Part 2 below, in a new session.

---

# Part 2 (separate new session): free up disk space

Paste into: Claude. Model: Sonnet 5.5, medium effort, on Mac. Run only after Part 1 is committed and pushed.

Measured on 16 November 2026. Re-measure before acting, show Brad the list with sizes, and delete each group only after he says yes to that group. Nothing in this list is needed for GitHub.

1. Worktree folders: 117 extra copies of the project (about 2.7 GB). 115 have their branch saved on GitHub and no unsaved changes. Remove those with `git worktree remove` (the branch stays on GitHub and can be reopened), then `git worktree prune`. Check these six by hand first and ask Brad:
   - Branches not on GitHub: `claude/magical-wu-ae9b18`, `codex/download-controls-review-20261025-c6f1`.
   - Folders with unsaved changes: `.claude/worktrees/chatgpt-business`, `/Users/admin/Developer/clarity-download-controls-20261025-e9a6`, `/Users/admin/Developer/clarity-download-review-20261025-c6f1`, `/Users/admin/Documents/Codex/2026-10-13/clarity-local-form-save`.
   Removing a worktree also removes the risk of it clashing with the Part 1 moves.
2. `local-evidence/` folders: 172 folders, about 4.0 GB. These are copies made to prove that saves reached GitHub. They are git-ignored (`.gitignore` line 55), so they exist only on this Mac. Before deleting, check that each clone's commit exists on GitHub, and tell Brad that the only thing lost is the local proof copy.
3. Pangram font pack inside the project (in `_Archive/Fonts/` after Part 1): 793 MB folder and 365 MB zip. The original stays in `/Users/admin/Downloads/the-pangram-pangram-font` (971 MB; the sizes differ, so compare file lists before deleting), and the working fonts stay in `Current/fonts/`.
4. The tidy backup `/Users/admin/Developer/_brand_tidy_backup_20261116/` (1.5 GB), once Part 1 is proven.
5. Small: `.DS_Store` files and Word lock files (`~$...docx`).

Do not delete: `Review_Records`, old website versions or brand rules. They are small, archived, and part of the decision trail.

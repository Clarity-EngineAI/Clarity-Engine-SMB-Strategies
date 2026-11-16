# Apply the writing rules and guide format to the training builder

In plain words: the rules for words and for layout are written. This session puts them into the training builder, once Brad has approved them.

Model: Opus 5.5, high effort, on Mac. Paste into Claude. Folder: `/Users/admin/Developer/____Clarity Engine Business Setup/.claude/worktrees/chatgpt-business` (branch `claude/form-platforms-chatgpt-20261030`).

## Paste this

Read first:
1. `00_Governance/WRITING_RULES.md`
2. `00_Governance/USER_GUIDE_FORMAT.md` and open `00_Governance/USER_GUIDE_FORMAT_SAMPLE.html` in Chrome
3. Brad's corrections to both, given in chat at the start of this session. Apply them to the two files first.

Then, one numbered step each, with a check between:
1. Add mechanical tests to `02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/test_training.py`: word limits, goal-line shape, banned words, banned headings, verb-first headings. Watch them fail on the current copy.
2. Rewrite `training_lessons.py` and the start page in `training.py` until they pass. Use the before and after pairs.
3. Restyle the training page to USER_GUIDE_FORMAT.md: three fonts with one job each, prompts in PP Neue Montreal Mono, menu paths as keys, You should see lines. Copy the two Mono web files into the build fonts folder.
4. Run the `stop-slop` skill on every lesson. Fix what it finds.
5. Rebuild the three samples. Open each in Chrome at 900 px and 320 px.

Do not weaken any `test_manual_style_*` test. Do not change other documents.

Open items outside this branch (main folder, branch `claude/website-rethink-20261104`):
- `00_Governance/PROJECT_SCOPE_SUMMARY.md` line 49 still names the retired web and print guide as the design guide. Fix the pointer.
- After approval, move USER_GUIDE_FORMAT.md into `01_Brand_System/Current/` and point to it from `GUIDE_AND_DOCUMENT_STYLE.md`.

Uncommitted builder edits from 16 November (explain paragraphs removed, two tests added) are still in the working tree. Check them with `git diff` and commit them before step 1.

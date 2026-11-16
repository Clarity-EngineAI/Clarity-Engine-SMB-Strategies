# Field guide: Brad's corrections, then decide what the training builder becomes

In plain words: a neutral, Clarity Engine version of Brad's Claude Workspace Field Guide is built. Brad reads it and gives corrections. Then we decide if the training builder makes guides like this.

Model: Opus 5.5, high effort, on Mac. Paste into Claude. Folder: `/Users/admin/Developer/____Clarity Engine Business Setup/.claude/worktrees/chatgpt-business` (branch `claude/form-platforms-chatgpt-20261030`).

## Status (17 Nov 2026)

- Built: `11_Training_and_Adoption/Field_Guide/Claude Workspace Field Guide.html` from `field_guide_source.html` by `build_field_guide.py` (fonts and logo go inside the file, so it works offline and can be sent).
- Content: Brad's Field Guide (`~/Downloads/Toia Claude Workspace Field Guide Checklist.html`), same order and steps. Changed only: legal and compliance work became general small-business work (`legal-and-compliance.md` became `rules-and-policies.md`); every Gmail and Google Calendar mention became "your email" and "your calendar"; Brad became Clarity Engine; NZ English spelling in the Rulebook.
- Added: a "Your email isn't in the list" note in Step 5. Claude's connectors may not cover every email provider. Not checked against the live connector list.
- Style: USER_GUIDE_FORMAT.md (approved 17 Nov). WRITING_RULES.md word limits not applied, because Brad asked for a copy of his guide's content.
- Checked: four brand fonts load; no sideways scroll at 1280 px and 500 px; 20 copy buttons; 9 Done ticks; progress line counts ticks. Not checked: 320 px, Safari, print.
- WRITING_RULES.md and USER_GUIDE_FORMAT.md: approved by Brad as written, 17 Nov 2026.
- Not started: the old plan in `2026-11-17-APPLY_GUIDE_RULES.md` steps 1 to 5 (tests and lesson rewrite in the training builder). Held, because the field guide may replace the ten-lesson format.

## Open decision for Brad

The guide teaches setup steps (install, settings, connectors). The 14 Nov rule says Clarity Engine does setup and training covers use only. Recommended: keep the guide as the client handbook, and mark Steps 1 to 6 as "Clarity Engine does this with you" rather than removing them.

## Paste this

Read `00_Governance/Sessions/Prompts/2026-11-18-FIELD_GUIDE_CORRECTIONS.md`. Open `11_Training_and_Adoption/Field_Guide/Claude Workspace Field Guide.html` in Chrome. Apply Brad's corrections given in chat to `field_guide_source.html`, rebuild, and check at 320 px. Then recommend whether the training builder should produce this guide format.

Open items outside this branch (main folder, branch `claude/website-rethink-20261104`):
- `00_Governance/PROJECT_SCOPE_SUMMARY.md` line 49 still names the retired web and print guide. Fix the pointer.
- Move USER_GUIDE_FORMAT.md into `01_Brand_System/Current/` and point to it from `GUIDE_AND_DOCUMENT_STYLE.md`.

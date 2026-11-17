# Gemini field guide: carry on with Brad's folder findings

In plain words: the Gemini facts are checked and a 7-step map is drafted. Brad is checking whether Gemini can work with a whole Drive folder, which decides how many folders the guide uses. This session takes his findings, fixes the map, gets his yes, then builds the guide.

Model: Opus 5.5, high effort, on Mac. Paste into Claude.
Folder: `/Users/admin/Developer/____Clarity Engine Business Setup/.claude/worktrees/chatgpt-business` (branch `claude/form-platforms-chatgpt-20261030`).

## Brad's findings

Paste the research summary and your six live test answers here, from `2026-11-18-GEMINI_FOLDER_RESEARCH.md`:

```
[paste here]
```

## Where it stands

1. Facts checked on official Google pages, 18 Nov 2026: `11_Training_and_Adoption/Field_Guide/GEMINI_FACTS_AND_STEP_MAP.md`. Read it first.
2. Main facts: work accounts have no personal instructions or memory in the Gemini app. Gems work and can be shared with the whole company. Gemini cannot make folders or move files. Export to Docs lands in My Drive with no folder choice. No folder agent like Cowork. Workspace Studio can save into a chosen folder.
3. The draft map has 7 steps. It drops Claude's Step 6, Build your folders, and keeps one folder.
4. Brad said no to "a small folder set made by Clarity Engine" (18 Nov). He wants the folder structure in Google Drive if Gemini can work with folders. His findings settle it.

## Decided already

1. The storage explainer is approved: company library in a shared drive (staff are viewers), own folder in My Drive, work folders in shared drives where they are now.
2. The Claude guide's format and direction stay. Gemini matches them.
3. Templates are optional.

## Still waiting on Brad (from the map file)

1. Business Standard or higher in What you need (Starter's context window is 32,000).
2. Each person makes one Gem that reads the single Rulebook Doc in the company library.
3. No daily schedule in the guide.

## Task

1. Read Brad's findings. Say in plain words what they change in the map: in particular, can the guide keep a Claude-style folder structure in Drive, and who makes it, Gemini, the reader or Clarity Engine?
2. Update `GEMINI_FACTS_AND_STEP_MAP.md` with the findings and a revised map. Show Brad. Get his yes on the map and the three open decisions. Do not build before that.
3. Then do Steps 3 to 5 of `00_Governance/Sessions/Prompts/2026-11-18-GEMINI_FIELD_GUIDE.md`: build `field_guide_source_gemini.html` from the Claude source, add it to `GUIDES` in `build_field_guide.py`, run the build, check at 320 px in a served iframe, `open` it, and propose (not make) the Gemini line for the storage explainer.

## Read first, in this order

1. This prompt, with Brad's findings.
2. `11_Training_and_Adoption/Field_Guide/GEMINI_FACTS_AND_STEP_MAP.md`
3. `00_Governance/Sessions/Prompts/2026-11-18-GEMINI_FIELD_GUIDE.md` (the rules and the build steps)
4. `11_Training_and_Adoption/Field_Guide/DIRECTION_NOTE.md`
5. `11_Training_and_Adoption/Field_Guide/field_guide_source.html` (the Claude guide)

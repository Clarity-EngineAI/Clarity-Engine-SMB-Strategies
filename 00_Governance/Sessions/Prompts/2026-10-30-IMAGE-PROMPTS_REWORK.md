Image prompts rework: paste into Claude. Prompt files and Codex save instructions only; no picture is generated here.

Model: Claude Sonnet 5.5, medium, on the Mac. Helpers: no. Size: about 16 files, about 25 minutes.

## Why

Brad approved the website wireframes version 2 as a starting point (D-WIREFRAMES-V2-30-c9e5, 30 October 2026, in chat) and said the image prompts may need reworking. The shapes and sizes now come from `12_Business/Marketing/Website/SLOT_MAP.md` (version 2) and `SIZES_SUMMARY.md`.

## Read first

1. `AGENTS.md` and `00_Governance/NEXT_SESSION.md` (top 40 lines).
2. `12_Business/Marketing/Website/SLOT_MAP.md`: the rows that name planned pictures, and the "13 planned pictures" table.
3. `12_Business/Marketing/Website/SIZES_SUMMARY.md`: the four sizes and the suggested prompt changes.
4. `01_Brand_System/Review/CE-IMAGE-PROMPTS-DAYLIGHT-20261030-a3f7/README.md`, the 13 files in `01_Brand_System/Review/CE-IMAGE-PROMPTS-DAYLIGHT-20261030-a3f7/prompts/`, and `01_Brand_System/Review/CE-IMAGE-PROMPTS-DAYLIGHT-20261030-a3f7/DAYLIGHT_IMAGE_PROMPTS_ALL.txt` (the collection Brad pastes from).

## What to change (from the approved slot map, Brad said yes to the proposed slots and no to picture 13)

- 11 cafe owner: portrait to **landscape 1536 x 1024** (Home screen 2, version 2).
- 01 van, 07 guided walk, 08 florist, 04 dentist: **square 1024 x 1024** (Who we help cards).
- 05, 12 (square) and 06 (square, email pages): keep.
- 03, 09, 10: keep landscape 1536 x 1024 (blog); 02 landscape (conditional home first screen alternative).
- 02, 03, 10: add one line: faces in the middle 60% of the height, and the bottom-left corner and outer edges calm (they may be cropped to a wide strip).
- 13 funky bar: Brad said no. Mark the file as "not used on the website" and leave it out of the collection, but do not delete it.
- After the change no planned picture is portrait. Portrait 1024 x 1536 is only for Brad's own photos.

Rewrite each prompt in the same structure as today's (Use case, Asset type, Primary request, shape and size, charcoal clothes, mustard notebook, same no-list). Change only shape, size and the lines above; keep the scenes. Rebuild `DAYLIGHT_IMAGE_PROMPTS_ALL.txt` from the prompt files. Keep the old versions: copy them to `01_Brand_System/Review/CE-IMAGE-PROMPTS-DAYLIGHT-20261030-a3f7/v1/` before editing.

## Where Codex saves the images (put this in the README and at the top of the collection file)

Save every generated image to `01_Brand_System/Review/CE-IMAGE-PROMPTS-DAYLIGHT-20261030-a3f7/made/` (create it if missing), one file per prompt, named exactly as its prompt file with the extension .png (for example `11-cafe-owner-at-counter.png`). Do not save into the live website folder, `Website_v8_1_TypeUI_Working_Copy/assets/`, and do not overwrite or delete any existing picture. After saving, check each file's pixel size matches the prompt (1536 x 1024 or 1024 x 1024) and write the sizes into `made/MADE_LOG.md`. Status of every image: Review until Brad approves it.

## Checks

- 12 active prompts, each with the right shape and size; 13 marked unused.
- Collection file has the same text as the prompt files (diff).
- `v1/` holds the 13 old files plus the old collection.
- State what was not tested: the generator may not match the style or size.

## Close-out

Follow AGENTS.md close-out. Start the reply with Done, Next, Decision needed. Approval gate: Brad reads the rewritten prompts. Approval permits generating pictures in Codex only.

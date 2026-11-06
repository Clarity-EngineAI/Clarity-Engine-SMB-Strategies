# CE-IMAGE-SLOTS-20261030-c9e5: website picture slot map

30 October 2026. Status: Approved for picture sizes only (D-IMAGESLOTS-30-c9e5). Nothing on the website, no stylesheet, no picture and none of the 13 prompt files was changed.

Files:
- `SLOT_MAP.md`: the table, where the 13 planned pictures go, mismatches, and what waits on Brad.
- `SIZES_SUMMARY.md`: slots per shape and the four sizes to generate.
- `slots.json`: the same table as data (33 rows).

## Sources read
- `12_Business/Marketing/WEBSITE_STRATEGY.md`, section 5 (lines 153 to 337) plus a word search of the whole file for picture, photo, quote and rating.
- `00_Governance/NEXT_SESSION.md`, top 50 lines.
- The working copy `01_Brand_System/Website_v8_1_TypeUI_Working_Copy/`: searched all 22 `.html` files for image tags, picture and source tags, and every style sheet (`--include='*.css'`) for background images, `aspect-ratio` and `object-fit`. Read `assets/PROVENANCE.json` for the two unused photos.
- Image sizes of the files in `assets/` and in `STEP3_PICTURES/new/`.
- `CE-IMAGE-PROMPTS-DAYLIGHT-20261030-a3f7/README.md` and all 13 prompt files (opening lines and a search for safe area, empty space, text).

## Checks run
- `grep -rho '<img[^>]*>' --include='*.html' .` in the working copy: 61 tags in 22 files. 44 are header or footer logo lockups, 17 are other images. All 61 are in the table (`slots.json` adds up to 61 in the "tags today" field).
- No `<picture>` or `<source>` tags. No CSS `background-image` or `url()` pictures (only fonts). Ratios found: `.service-people img` 2.8 then 1.4, `.human-scene>img` 2.4, 1.8, 1.16, `.process-art` 1 (not used by any page).
- Assets used on no page: `business-work.webp`, `team-learning.webp`, the two hero collage SVGs and the icon SVGs (counted by searching every `.html`, `.css` and `.js` file for each file name).
- All 13 planned pictures are matched or listed as unmatched in `SLOT_MAP.md`.

## Not checked
- Displayed sizes were worked out from style sheet rules, not measured in a browser.
- Tablet widths, dark mode and print.
- The two recoloured photos (`business-work`, `team-learning`) and the other step 3 pictures were not looked at. I assumed they keep the original shapes (the sizes match).
- The subject of the two unused photos was taken from the record, not seen.
- Whether the picture generator can make 1920 x 1280.
- I did not read the whole strategy file, only section 5 and word searches, nor the earlier image folders (`CE-IMAGES-20261029-b7e2`, `-f4c8`, `CE-IMAGE-PROMPTS-20261029-c6d4`).

# Clarity Engine image checks

Task CE-IMAGES-20261029-b7e2. 29 October 2026. Assets Review.

## Completed

- Inspected the saved original trades-office hero before work. Used it directly for the enlarged hero, preserving all scene content and the original people treatment.
- Generated two construction-window scenes and one parked-van scene with built-in image_gen. Inspected every generated image.
- Applied Brad's follow-up instructions through two targeted image_gen edits. Final man image has a mobile phone lying on the desk; final woman image has an open laptop on the desk. Both keep writing on paper.
- Inspected all four final exported PNGs. Construction framing/scaffolding is visible through both office windows. Van image has one person, one phone at the ear and a pen visibly touching the notepad on their lap; it shows a stationary right-hand-drive work van.
- All people retain the full purple/orange/yellow heatmap treatment across skin and clothing, with featureless faces. No obvious extra limbs, clear faces, readable business information or visible brand names found during visual inspection. Ear/hair/head contours remain consistent with the style reference.
- Verified all four PNG headers: width 2048, height 1152, width × 9 equals height × 16. This clears the specific 1920-pixel minimum and exact-ratio request.
- Dimension-only export used macOS sips. Resize output already measured 2048 × 1152; the following exact-size crop operation therefore removed nothing. No image content was recreated for the hero. Original source hashes checked unchanged after export.
- Generated native files and prior project images preserved. Final hashes recorded in ASSET_REGISTER.json.

## Limits

The underlying sources are 1672 × 941. Final exports are interpolated enlargements, not newly captured or AI-reconstructed fine detail. This matters for very large display or print, although the requested pixel dimensions are satisfied. Website placement, compression, responsive crops, mobile use and final alternative text have not been implemented or tested. Handwriting is visually indistinct; no OCR guarantee. Brad has not accepted the exact final assets. No client, site or business depicted is an actual project claim.

One export orchestration attempt had a syntax error before running any image operation; corrected and successfully rerun. All resulting files were checked from actual PNG headers and viewed.

## Scope and next action

Brad reviews the final set for the scene and heatmap style. Selection permits recording his exact image choice; website replacement and publication need separate scope. Existing website flow/colour/copy decisions remain independent. Existing prompts, asset register and dimension check are sufficient; no new skill, agent, watcher or schedule was created.

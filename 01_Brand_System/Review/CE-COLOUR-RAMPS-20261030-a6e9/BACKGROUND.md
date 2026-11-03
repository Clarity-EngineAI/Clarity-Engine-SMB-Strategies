# Clarity Engine photographic colour experiments

30 October 2026, Pacific/Auckland. CE-COLOUR-RAMPS-20261030-a6e9. Review v1.0.

## Authority and result

Brad directly handed Codex this colour-only experiment step. New hues beyond the existing palette are explicitly allowed for these experiments. This overrides colour restrictions within these photographic experiments only. It does not change any approved brand standard or permit website application or publication.

Three finished treatments on one unchanged source photograph: Blue and apricot, Leaf and citron, Rose and peach. The strongest two are also rendered on business-work.webp. Five new treatment PNGs, 1536 × 1024, plus four original/reference comparison exports. The existing Full Kōwhai ramp is reproduced with its seven exact RGB stops and luminance weights. No crops, added shapes, masks, synthesis or redrawn people. RENDER_RECIPE.js preserves the canvas rendering method; ramps.js presents the finished files. The page has full-size PNG download links.

## Checked sources

- ../CE-RAMP-EXAMPLES-20261030/ramps2.html, treatment I, inspected as source and in browser.
- ../CE-S338-PALETTETEST-20261029-5e1b/compare.html and its 1-kowhai-desktop.png website context. Context screenshot displayed in this review under the expandable website view.
- ../../Current/COLOUR_IDENTITY/DIRECTION_A/values.md and ../../CURRENT_DESIGN_GUIDE.md.
- ../../Website_v8_1_TypeUI_Working_Copy/assets/team-learning.webp and business-work.webp. Layout/photo sources only, not the retired brand styling in that folder.
- Latest top entry in 00_Governance/PROJECT_MANIFEST.md records all nine former graphic treatments rejected. The older NEXT_SESSION.md recommendation for Open Arch is superseded by that rejection and Brad’s current request.

## Method and colours

For each unchanged pixel, y=(0.2126R+0.7152G+0.0722B)/255. Map y^gamma to seven evenly spaced RGB colour stops by linear interpolation, exactly the same kind of mapping as the successful reference. There is no repeated darkest stop in the new ramps. Gamma below one opens the middle and shadow tones without clipping either end. These are deliberately coloured photographs, including coloured skin, not natural skin retouching.

- Blue and apricot: #16374C, #396B88, #76B1CC, #B8D8E4, #F2C49C, #FFE4CB, #FFFFFF. Gamma 0.85. Cooler blue middle tones complement the website gold; apricot provides a warm link. Strongest contrast of the new choices.
- Leaf and citron: #243E35, #4F7958, #8EB17A, #C7D995, #E5EDB3, #F4F7D9, #FFFFFF. Gamma 0.78. Strongest tonal lift; green and citron replace blue/teal-gold. Yellow-green faces are the main trade-off.
- Rose and peach: #3B3044, #7E637C, #B693A6, #DEB9BF, #F2D2C2, #FFE9DC, #FFFFFF. Gamma 0.86. Warm plum/rose alternative, no gold or teal ramp. Softer separation of dark clothing limits small uses.

Recommendation: Blue and apricot as lead; Leaf and citron for supporting variety. Rose and peach is a softer alternative. This is visual judgement from the checked two-source set, not client acceptance, a whole-site trial or a replacement palette proposal.

## Cleanup and preservation

Codex identified ../CE-PHOTO-TREATMENTS-20261030-f7d2 as the likely rejected folder and asked Brad before deletion. Brad replied “none yet - ignore”. Cleanup cancelled: no rejected file or folder was deleted, renamed or moved. WHAT_NOT_TO_DO.md labels one retained example by link; the old set is preserved in full. Original photographs, successful ramp pages, website and brand files remain unchanged. BASELINES.json records initial fingerprints.

## Checks and limits

- All five new treatment PNGs visually inspected at full size. Faces, hair, hands, clothing texture, laptop and notebooks remain recognisable. Recognisable faces does not mean natural skin colour.
- All nine PNG files have verified PNG chunk checksums, complete IEND markers and 1536 × 1024 dimensions: EXPORT_CHECKS.json.
- Final browser inspection at 1440, 768 and 390 px. All seven final screenshots opened and visually checked. No horizontal overflow or clipped headings. Inspector: zero failures after two documented allowances. Source lint: zero failures/warnings.
- Allowances: eyebrow detector mistakes functional save/context links and the brand name for promotional labels; still-page is intentionally permitted because this is a stable colour comparison, not a moving marketing page. No animation added to distract from photographs.
- Three retained warnings: no first-screen action button because the review begins with the comparison context; no video because it would defeat a controlled still-photo comparison; untitled-section is a detector limitation on the clearly headed nested website placement sample, whose h3 is visible in screenshots.
- All three placement selectors clicked successfully; selected state, caption and image changed. Context and second-original detail controls checked separately. Keyboard focus styles included. No participant or assistive-technology trial, print check, full-site application or colour-calibrated display test.
- First export attempt was truncated by the browser read limit. Re-exported in chunks and validated every complete PNG before delivery. Only validated exports remain.

## Shared records and saving

The main manifest, NEXT_SESSION.md, NEXT_SESSION_MANIFEST.md and FIND_IT.md contain pre-existing unsaved Claude work. They are protected by the one-writer rule. Prepared exact additions are in SHARED_UPDATES_PENDING.md; no occupied shared file is overwritten. Separate unique checkpoint and full prompt provide a direct continuation route. The user guide is unchanged because this is an internal visual choice, not a changed operating procedure.

Routine saving is limited to reviewed neutral source/recipe/authority/check/handover text on a named isolated Codex branch. Raster exports, screenshots, original sources, licensed fonts, existing website, rejected set and unrelated mixed backlog are excluded pending confirmed redistribution eligibility. Local review remains complete. SAVE_RECEIPT.md records the exact saved subset and remote verification. This is not a complete backup.

Recommended next-session model: gpt-6.1-sol.
Reasoning level: medium.
Reason: compare Brad’s colour choices and make a focused adjustment to the existing treatment recipes.

Resume Clarity Engine from 00_Governance/NEXT_SESSION.md.

# Clarity Engine | Blue and apricot across four more photographs

30 October 2026, Pacific/Auckland. CE-BLUE-FOUR-20261030-b4e7. Version 1.0. Status: Review.

## Authority and scope
Brad directly handed Codex this repeatable step: four existing photographs, excluding team-learning.webp and business-work.webp, with the exact Blue and apricot recipe. New standalone review only. No generation, masks, shapes, crops, per-image corrections, website changes, brand changes, deletion or publication.

Sources and SHA-256 fingerprints: SOURCES.json. All four are existing generated project photographs in CE-IMAGE-PROMPTS-DAYLIGHT-20261030-a3f7/made/v2, not evidence of actual clients. Van and dentist: 1024 × 1024. Building site and café: 1536 × 1024. Native dimensions and composition retained.

## Exact method
Read ../CE-COLOUR-RAMPS-20261030-a6e9/BACKGROUND.md and RENDER_RECIPE.js; visually inspected exports/clarity-engine-team-blue.png. SOURCE_RENDER_RECIPE.js is an unchanged copy. RENDER_RECIPE.js extracts the same browser canvas calculation: y=(0.2126R+0.7152G+0.0722B)/255; y^0.85; linear interpolation between seven evenly spaced RGB stops; assign floats into Uint8ClampedArray. Stops: #16374C, #396B88, #76B1CC, #B8D8E4, #F2C49C, #FFE4CB, #FFFFFF. Alpha unchanged. No separate image adjustment.

Reproduced the finished supplied reference from team-learning.webp and compared decoded RGBA pixels: ZERO differing channels. This proves recipe fidelity in the same browser rendering method. Reference reproduction is a check only, not one of the four new images.

## Delivery
index.html shows each original beside its treatment, source path, actual website colour swatches and full-size downloads. exports/ holds four finished PNGs and four side-by-side PNGs. Comparison sheets include labels and swatches outside the unchanged photos. Source photographs and prior experiment files remain unchanged.

Website colours from current values.md and saved recipe: White #FFFFFF, Tidal ink #051C1F, Kōwhai #FCBB20, Tide #005860, Slate #445D60. These five context colours are not the photographic colour ramp. Existing current fonts linked locally; no font redistribution in remote save.

## Visual findings
- Van: strongest all-round result. Face, beard, tattoo, fabric and cables remain distinct. Skin changes between blue and apricot; van edges become pale apricot.
- Building site: the cool sky and dark jacket work together, and the plan stays readable at large size. Faces lose warmth and some facial separation. Blue spreads across most of the scene; apricot framing/plan can compete with faces.
- Dentist: eyes, mouth, hair, facial tattoo and clipboard remain recognisable. The dentist’s lighter face and grey hair flatten into pale blue/apricot; the patient separates better. The tray at the front becomes a conspicuous apricot patch.
- Café: best blue/apricot balance of the four, with warm areas on skin, cardigan and counter. Hair, apron and writing action remain clear. Bright window/jar highlights get busy; fine ticket marks and face detail are hard to judge in the phone pair.

Recommendation: van first, café second for colour balance. Same recipe is less flattering on the dentist and visually more uniform on the building site. No photo-specific repair made. Stylised skin is inherent in the mapping; exact geometry preservation does not mean natural skin or identical local contrast.

## Checks and limits
Browser checks at 1440, 768 and 390 px, with screenshots in inspection-final/. Phone keeps pairs side by side at Brad’s request; use full-size links for facial assessment. Source lint and direct link/dimension/source fingerprint checks are recorded separately. No physical phone, colour-calibrated display, participant, screen-reader, print or whole-site test. Still-page allowance is intentional for a controlled photo comparison. No footage is appropriate; save links are beneath each pair rather than a marketing action at the top.

## Shared records and saving
Pre-existing unsaved work in PROJECT_MANIFEST.md, NEXT_SESSION.md, NEXT_SESSION_MANIFEST.md, FIND_IT.md and the CE-136 register prevents direct shared-file editing under the one-writer rule. Prepared exact additions are in SHARED_UPDATES_PENDING.md. Unique checkpoint and prompt are saved at the paths below. This leaves shared navigation integration pending, not completed. No changed operating procedure, so no practical-guide page needed.

Routine saving covers only newly authored neutral text/code/checks/handovers. Source photographs, raster outputs/screenshots, licensed fonts and all unrelated work remain local-only because photographic redistribution eligibility is not confirmed. This is not a complete backup. See SAVE_RECEIPT.md for verified result.

Checkpoint: 00_Governance/Sessions/Checkpoints/2026-10-30-BLUE-FOUR-b4e7_COMPLETE.md
Prompt: 00_Governance/Sessions/Prompts/2026-10-30-BLUE-FOUR-b4e7_REVIEW.md

Recommended next-session model: gpt-6.1-sol.
Reasoning level: medium.
Reason: compare four finished photographs and apply only Brad’s focused feedback.

Resume Clarity Engine from 00_Governance/NEXT_SESSION.md.

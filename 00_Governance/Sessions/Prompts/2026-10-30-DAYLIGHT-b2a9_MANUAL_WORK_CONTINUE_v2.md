Manual-work photo series v2: resume Clarity Engine from 00_Governance/NEXT_SESSION.md.

Version 2 of the continuation prompt, reviewed by Claude on 30 October 2026. It replaces `2026-10-30-DAYLIGHT-b2a9_MANUAL_WORK_CONTINUE.md` (kept as it was). Where the two differ, follow this one. Task CE-DAYLIGHT-MADE-20261030-b2a9. Status of every image: Review, none approved.

Model: gpt-6.1-sol, medium (as in version 1). Helpers: no. Do not start or fork another chat from this prompt.

## What changed from version 1, and why (read this first)

1. **The colour treatment is a brightness map, so tone matters more than clothing colour.** `STEP3_PICTURES/recolour.py` turns each pixel's brightness (0 dark to 1 light) into the ramp ink, ink, Tide, Slate, Kōwhai pressed, Kōwhai, white. Roughly: brightness under 0.17 becomes flat ink; about 0.33 becomes Tide; about 0.5 Slate; above about 0.67 becomes gold, and near 1 white. Teal, olive and stone shirts of the same brightness will look the same after treatment. So clothing variety is set as **three brightness bands**, not colour names (dark-mid, mid, light-mid), and the photos must avoid big light surfaces (white walls, cream shirts, white tablecloths, hi-vis orange), because those become large gold areas. This is why Brad found the two bright Old photos turned into big gold areas in step 3. Small white paper is fine and is a natural accent.
2. **Treatment proof moves earlier.** Run a read-only test after the first three new images, not at the end.
3. **A cast and shot plan is written out below** (people, ages, heritage, clothing band, task, props, camera). Codex does not need to invent it. If a current image already matches its row, keep it; otherwise regenerate.
4. **Realism is asked for positively.** Image tools respond better to "shot on a 35 mm lens, available window light, creased clothing" than to long lists of "avoid". The shared photographer text below does that.
5. **Variety of shot, not just people.** Camera distance, angle and number of people now differ per scene so the set does not read as twelve eye-level medium shots.
6. **Handwriting shows as loose pen lines, not legible words.** Image tools garble words. Keep "no legible text, no logos, no readable screens".
7. **Attempt cap and order of work** are set so context does not fill. Three attempts per image, then record the failure and move on.
8. **Orange hi-vis, sticky notes and brochure racks are removed** (they would turn into gold blocks). Chef whites replaced with a mid-tone apron.
9. **One decision stays open for Brad** (see "Open for Brad"): which colour ramp the new set gets.

## Read first, in this order

1. `AGENTS.md`, the top of `00_Governance/NEXT_SESSION.md`, and this prompt.
2. `01_Brand_System/Review/CE-IMAGE-PROMPTS-DAYLIGHT-20261030-a3f7/made/_records/LATEST_DIRECTION.md` and `HANDOVER_STATE.json`.
3. The photography references: in `01_Brand_System/Review/CE-S338-PALETTETEST-20261029-5e1b/STEP3_PICTURES/compare.html` look at the untreated "business-work old" and "team-learning old" only. The recoloured "new" pictures are not references.
4. `12_Business/Marketing/Website/SLOT_MAP.md` and `SIZES_SUMMARY.md` (version 2, approved as a starting point).
5. `01_Brand_System/Review/CE-IMAGE-PROMPTS-DAYLIGHT-20261030-a3f7/README.md`, `prompts/`, `DAYLIGHT_IMAGE_PROMPTS_ALL.txt`, `made/MADE_LOG.md`, `made/_records/QUEUE.json`, `used-prompts/`. Look at the ten current images before deciding edit or regenerate.
6. `01_Brand_System/Review/CE-S338-PALETTETEST-20261029-5e1b/STEP3_PICTURES/recolour.py` (the treatment; read it, do not change it).
7. The imagegen skill. Use the built-in image tool. Do not switch to a paid API or command-line route.

## Rules that stay from version 1

- Natural photographs with visible faces. No heat map, false colour, face removal or palette recolouring in the saved images. The treatment is a later, separate stage.
- Different people in every scene. Do not copy either reference actor. No two faces alike. Vary age, gender, build, hair and features. Include Māori, Pasifika, mixed-heritage, Asian New Zealand and Pākehā people. No caricature, no costume.
- Manual work leads: handwritten notes, paper booking diaries, printed plans, order cards, forms, a whiteboard. Pen touches the page; hands are believable. People are capable and calm. Screens never lead; a closed laptop or idle phone only where it belongs.
- Tourism is two real counter scenes with staff and travellers: an adventure-experience booking counter and a bicycle-hire counter. No walker on a track.
- No repeated yellow book, folder or other forced brand prop. A brand-coloured accent is not needed.
- Sizes: squares 1024 x 1024 for 01, 04, 05, 06, 07, 08, 12. Landscapes 1536 x 1024 for 02, 03, 09, 10, 11. Nothing portrait. 13 (funky bar) is unused and its file is kept.
- Keep every existing image. Save the corrected set in a new versioned folder under `made/` (for example `made/v2/`), one PNG per active prompt named as the prompt stem. Never overwrite or delete. No live website file changes.
- 12 active prompts. The collection file matches them exactly.

## Shared photographer text (replace the stale PHOTOGRAPHER_LOCK.txt; use this in every prompt)

> Candid documentary photograph, as if one photographer spent a working day in New Zealand taking it. 35 mm lens look, camera at chest to eye height unless the scene says otherwise, ordinary available window or open-shade daylight, true-to-life colour, slightly uneven exposure, moderate depth of field with the background still readable. Real people with natural skin texture, age lines, flyaway hair, creased and lightly worn clothing, ordinary hands holding a pen or tool the way people really do. One clear manual task in progress. Handwriting appears as loose pen lines on ruled or plain paper with no legible words. No logos, no readable screens, no AI symbols, no text overlays. Muted workwear, no black clothing. Faces and key objects sit in the mid-tones; no large white or cream surfaces, no hi-vis orange, no blown highlights, no crushed black shapes.

Add per image: the scene row below, the shape and size, and "faces in the middle 60% of the height, bottom-left corner and outer edges calm" for 02, 03 and 10.

## Cast, clothing, task and camera plan (twelve scenes)

Clothing bands: D = dark-mid (about brightness 0.2 to 0.3, never black), M = mid (0.35 to 0.5), L = light-mid (0.55 to 0.65, small areas only). Colours are working suggestions, not an approved palette.

| # | Shape | People (fictional) | Clothing | Manual task and props | Camera |
|---|---|---|---|---|---|
| 01 van | square | Samoan electrician, late 20s | olive work shirt (M), trousers D | writes in a paper job diary on a knee; cable coil, toolbox | three-quarter from outside the open van door, slightly low |
| 02 builder office | landscape | Pākehā builder, 60s, grey stubble | slate-blue shirt (M), work jacket on chair (D) | reads a printed plan with a pencil; mug | from the side across a timber desk, medium |
| 03 site | landscape | Tongan builder, 40s, and Indian NZ consultant, 30s | builder stone shirt (L, small), consultant teal cardigan (D) | trestle table, printed plans and a handwritten list; pen on the list | wider, slightly raised, half-built frame behind |
| 04 dentist | square | Pākehā dentist, 60s, silver hair; Māori patient, 30s | dentist mid-teal scrubs (M); patient denim shirt (M) | dentist writes on a clipboard form beside the chair; patient listens | side-on, medium, room tones mid-grey and timber, no big white surfaces |
| 05 mechanic | square | Māori mechanic, 30s | work-blue overalls (D) | fills in a job card on a clipboard at the bench; car on hoist soft behind | low three-quarter |
| 06 adventure booking | square | Chinese NZ woman staff, 30s, behind the counter; young travellers, back and side view, one face visible | staff olive fleece (M); travellers' packs and jackets mixed M and D | writes in a paper booking diary; printed trip list on the counter | over the travellers' shoulders, staff face clear |
| 07 bicycle hire | square | Fijian Indian NZ man staff, 50s; a family of three, mixed heritage | staff mid-green polo (M); family M and D | writes on a hire form on a clipboard; bikes lined up behind in shade | front-on, wider than 06, kiosk in open shade |
| 08 florist | square | Cook Islands Māori florist, 50s | dusty-green apron (D) over a grey shirt (M) | checks a handwritten order card against buckets; string and kraft paper | closer, slightly above the bench, hands visible |
| 09 insurance | landscape | Filipino NZ advisor, 40s; Māori and Pākehā couple, 50s | advisor slate jacket (M); couple M and D | advisor points at a printed summary; forms and pen on the table | from the table end, three-quarter, all faces visible |
| 10 whiteboard | landscape | six people, mixed heritage and ages, 20s to 60s; include Māori, Pasifika, Asian NZ and Pākehā | varied M and D, a few L | one person stands at the whiteboard drawing loose marker diagrams (no legible words, no sticky notes); others hold paper | standing speaker in the middle band, not high in frame; wide-strip safe |
| 11 cafe | landscape | Pākehā woman owner, 40s, curly hair | teal-grey apron (D) over a stone top (L, small) | writes order tickets and slots them on a spike; no screen | across the counter, medium, cafe interior mid-tone |
| 12 restaurant | square | Indian NZ owner man, 40s; Samoan head chef woman, 30s | owner rust-brown shirt (M); chef grey-blue apron (D) over dark-mid shirt | handwritten prep list and booking book on a set table | seated pair, slightly high angle, tables set mid-tone, no white cloths |

Each current image: if it already matches its row and the checks pass, keep it. If only clothing or a prop is wrong, try one edit. If the cast, task or scene is wrong, regenerate. A large number of black outfits and yellow books means most of the ten will need regeneration; that is expected. Maximum three attempts per image, then record the failure in `MADE_LOG.md` and move on.

## Order of work

1. Snapshot the current prompts, collection, shared photographer text and image metadata into a dated copy (`made/_records/` or a versioned folder). Preserve everything.
2. Write the twelve active prompts and the collection from the shared text and the table above. Remove the charcoal clothing and mustard notebook lines from the body, not just add to them. Record the 07 mapping (old guided-walk file name to the new bicycle-hire name).
3. Generate or edit in this order, so the early checks catch problems cheaply: 06, 07, 11, then run the treatment test (below) on those three and on the two Old references.
4. If those pass, do 12, 01, 08, 05, 04, then 02, 03, 09, 10.
5. Make one contact sheet of all twelve (and a second with the two Old references beside them). Check: no two faces alike; ages and heritage spread; clothing bands balanced; no yellow prop repeats; the set looks like one photographer.
6. Update `MADE_LOG.md` and the queue; write the continuation if context is crowded, before quality drops.

## Treatment test (read-only proof, not for the website)

Copy the brightness-to-ramp function from `recolour.py` into a new script in the output folder. Never edit `recolour.py`. For each of the first three images, the two Old references, and later all twelve, write the treated version into `<set folder>/_treatment_test/` and record:

- the share of pixels with brightness above 0.67 (the gold and white area) and below 0.17 (flat ink);
- whether faces and hands stay readable (look at the treated picture);
- whether any large block of gold sits behind the faces.

Measure the Old references first and use them as the comparison. The aim is a picture that treats no worse than the Old ones and ideally with less gold area. If any image has a large gold block or flat ink faces, correct the photograph (lower exposure on the light surface, change the wall or clothing tone) and regenerate. Do not bake the treatment into the saved pictures.

## Checks before calling a group done

Exact pixel sizes (record any resampling; native squares were 1254 x 1254 reduced to 1024 x 1024 with `sips`). Believable anatomy and task. Distinct people. Cast, age and clothing balance. No repeated yellow prop. A genuine booking or hire transaction in 06 and 07. Realism. Crop safety by looking at 02, 03 and 10 cropped to the Services strip shape (2.8:1). Look at the saved exports, not the tool preview. State plainly what failed. Save the exact submitted prompt and the source and target paths for each image.

## Open for Brad (not for Codex to decide)

- Which ramp the new set gets: the full Kōwhai ramp (ink, Tide, Slate, gold, white) or "ink and Tide only" for daylight photos, which is what the step 3 notes recommended for the bright ones. The photographs above are exposed to work under either. Brad has not answered this.
- Whether the new photos stay in natural colour on the site or are treated (decision list item in `SLOT_MAP.md`).
- Approval of each image, the whole set, the treatment, live website use and publication are separate decisions. Nothing here approves them.

## Records and saving

The shared files (`PROJECT_MANIFEST.md`, `NEXT_SESSION.md`, `NEXT_SESSION_MANIFEST.md`, `PROJECT_SCOPE_SUMMARY.md`, CE-136, `SAVING_STATUS.md`, `FIND_IT.md`) hold other unsaved work. Do not overwrite or absorb it. This task's pending additions are in `made/_records/SHARED_UPDATES_PENDING.md`; add the version 2 changes there. Check the lock owner; never remove another session's lock. An image save does not approve the asset or back up the workspace.

Next action: write the twelve prompts from the table and shared text, then start with 06, 07 and 11.

Recommended next-session model: gpt-6.1-sol. Reasoning level: medium. Reason: bounded scene plan, one image at a time, careful inspection.

Resume Clarity Engine from 00_Governance/NEXT_SESSION.md.

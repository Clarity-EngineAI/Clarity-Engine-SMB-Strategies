Website picture slot map: paste into Claude. Starting point only; no page, picture or live file is changed.

Model: Claude Sonnet 5.5, medium, on the Mac. Helpers: no. Size: about 15 files read, about 20 minutes.

## Job

Make one plain "picture slot map" for the whole Clarity Engine website: every place a picture goes, the shape and pixel size it needs, and which picture (existing or planned) fills it. It is a starting point for Brad to react to, not a final layout.

## Read first, in this order

1. `/Users/admin/Developer/____Clarity Engine Business Setup/AGENTS.md` and `00_Governance/NEXT_SESSION.md` (top 50 lines only).
2. `12_Business/Marketing/WEBSITE_STRATEGY.md`: the approved plan (D-WEBSTRATEGY-20261029-4200). It sets the 21 existing and 5 new pages, the 11-screen home page order, the ladder and the three visitor routes. Its words are the source; the summary below is only a guide.
3. The current site, `01_Brand_System/Website_v8_1_TypeUI_Working_Copy/`: every `.html` page and `home.css`, `services.css`, `experience.css`, `style.css`, for each `<img>`, `<picture>`, CSS `background-image` and `aspect-ratio`/width rule. Record the shape and the displayed width at laptop (1440) and phone (390). Search, do not read whole files.
4. Existing pictures: `Website_v8_1_TypeUI_Working_Copy/assets/` (`people-together.webp` 1660x948, `people-together-830.webp`, `people-checking.webp` 1122x1402 portrait, `business-work.webp` 1536x1024, `team-learning.webp` 1536x1024). The recoloured versions are in `01_Brand_System/Review/CE-S338-PALETTETEST-20261029-5e1b/STEP3_PICTURES/` (waiting on Brad's approval; do not treat as final).
5. The 13 planned daylight pictures: `01_Brand_System/Review/CE-IMAGE-PROMPTS-DAYLIGHT-20261030-a3f7/README.md` and `prompts/`. Current shapes: portrait 1024x1536 (01 van, 07 guided walk, 08 florist, 11 cafe), square 1024x1024 (05 mechanic, 06 tourism booking, 12 restaurant), landscape 1536x1024 (02 builder, 03 consultant and builder, 04 dentist, 09 insurance advisor, 10 whiteboard, 13 bar at night). None has been generated yet.
6. Earlier image folders for context only: `01_Brand_System/Review/CE-IMAGES-20261029-b7e2/` and `CE-IMAGES-20261029-f4c8/`, and the older six-industry heat-map set `CE-IMAGE-PROMPTS-20261029-c6d4/` (a retired style).

## What the strategy says, as a guide (check it against the file)

- 21 pages today: Home, Services, Pricing, Free guides, About, Contact, Privacy; five tool pages (ChatGPT, Claude, Gemini, Copilot, Grok); five cheat sheet pages; Blog list plus three articles. Five new pages: Check your email, Confirmed, Unsubscribed, Page not found, Safety checklist.
- Home page, 11 screens, each "something to look at": 1 first screen (people picture, five AI logos); 2 four short lines beside a picture; 3 sample Setup Workbook page; 4 sample AI Configuration Pack page; 5 "Would you send this?" example; 6 customer replies, meeting notes, checklists; 7 four or five short quotes (no portraits supplied yet); 8 five logos and a small picture of the two-page cheat sheet; 9 Brad's photo (Brad supplies; not available); 10 three blog articles; 11 closing line, no picture needed.
- Rules that affect pictures: no colour filter on the page; Kōwhai gold is for buttons only, one per view; no pale tints; real photos need no label such as "fictional" on the page.

## Method

1. List every picture slot found in step 3 of "Read first" and every slot the strategy needs that the current site lacks (for example the Home screen 2 picture, tool-page headers, the five new pages, the Free guides page, blog article headers and cards).
2. For each slot, record: page, section, what the screen's job is, shape (landscape, square, portrait, wide banner), displayed width at 1440 and at 390, the file size to make (2x the largest displayed width, capped sensibly; WebP), whether the subject needs a safe area for text or a crop, and the alt-text purpose in one line.
3. Match pictures to slots. Use an existing picture first. Then one of the 13 planned pictures whose scene and shape fit the screen's job and the visitor (owner, IT or office manager, staff member). Mark any slot with no fit as "needs a new picture" and say what scene and shape.
4. Flag mismatches: a planned picture whose shape suits no slot; a slot that needs a shape none of the 13 has (for example a wide 16:9 or 3:1 banner); pictures that cannot be used as they stand (the people photos used on a home first screen with no text safe area).
5. Add a short "decide later" list: things that depend on what Brad has not given (photo of Brad, testimonials and rating source, how his own site relates, the step 3 colour approval, natural colour or recoloured for the new daylight photos).

## Output (review folder only)

New folder: `01_Brand_System/Review/CE-IMAGE-SLOTS-20261030-<4 characters>/`

- `SLOT_MAP.md`: one table, one row per slot, plus the short lists from steps 4 and 5. Plain NZ English, no em dashes, no emojis, no jargon without a one-line explanation.
- `SIZES_SUMMARY.md`: one short page. How many slots per shape; the three or four sizes the whole site needs; what each planned picture should be generated at if the 13 shapes need changing.
- `README.md`: what this is, sources read, what was not checked.
- `slots.json`: the same table as data, so a later session can update it.

Do NOT: change any page, stylesheet or live asset; generate or edit any picture; delete or rename anything; change the 13 prompt files (list suggested changes only); invent Brad's photo, testimonials or ratings.

## Checks (run before saying done)

- Every `<img>`, `<picture>` and CSS background image found by search in the current site appears in the map, or is listed as unused. Quote the search command and the count.
- Every one of the 13 planned pictures is either matched to a slot or listed as unmatched.
- Every number (slots, pages, sizes) in the summary matches the table; re-count from the files, not from memory.
- State what was not checked: pages that look different at other widths, dark mode, print.

## Close-out

Follow AGENTS.md close-out: update `PROJECT_MANIFEST.md`, add a checkpoint, a next-session prompt and the `NEXT_SESSION_MANIFEST.md` line, add one `FIND_IT.md` line. Start the reply with Done, Next, Decision needed. State plainly what Brad has to do. Status of the new folder: Review. One main task only: do not start generating pictures or changing the site.

Approval gate: Brad reviews the slot map. Approval permits generating pictures to the agreed sizes only; step 5 of the palette redo (website colours and picture swap) and the home page build still wait for their own gates.

Recommended next-session model after this one: Claude Sonnet 5.5, medium; reason: the slot map is a structured comparison of known files.

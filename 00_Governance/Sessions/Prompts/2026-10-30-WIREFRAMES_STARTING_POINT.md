Website wireframes: paste into Claude. Starting point only; no page, picture or live file is changed.

Model: Claude Sonnet 5.5, medium, on the Mac. Helpers: no. Size: about 26 pages, about 40 minutes (Brad said go on 30 October 2026).

## Job

Brad's words: "provide me with a wireframe visual for each page that shows where text, buttons and images will be positioned. Inside each picture show the size and ratio for each image you place."

Make one wireframe per website page: 21 existing pages and 5 new ones (26). Each shows a laptop (1440) layout and a phone (390) layout with grey boxes for headings, text blocks, buttons and pictures. Every picture box is labelled with its size and shape, for example "Portrait 4:5, 520 x 650". One HTML file per page plus an index page, so Brad can click through in a browser.

## Read first, in this order

1. `AGENTS.md` and `00_Governance/NEXT_SESSION.md` (top 40 lines).
2. `01_Brand_System/Review/CE-IMAGE-SLOTS-20261030-c9e5/SLOT_MAP.md` and `slots.json` (approved, D-IMAGESLOTS-30-c9e5). The picture sizes and shapes come from here. Use "Shown at 1440" and "Shown at 390".
3. `12_Business/Marketing/WEBSITE_STRATEGY.md` section 5 (lines 153 to 337): page order, headings, buttons and asks. Read by range.
4. The current page files in `01_Brand_System/Website_v8_1_TypeUI_Working_Copy/` for what is on each page now. Search, do not read whole files.

## Rules

- Grey boxes and plain labels only. No brand colours, no real photos, no styling beyond what makes the layout readable.
- Use the approved wording where the strategy gives it (for example the Home first screen). Elsewhere use short placeholder text and say so on the page. Do not invent facts, prices, testimonials or Brad's story.
- Gold buttons: one per view, as the strategy says. Label the button text and where it goes.
- Show each Home screen in the strategy's order (1 to 10, plus 7b).
- Pages with no picture still get a wireframe; say "no picture".
- Mark Proposed slots (from the slot map) so Brad can tell them from the approved plan.
- Plain NZ English, no em dashes, no emojis.

## Output (review folder only)

New folder `01_Brand_System/Review/CE-WIREFRAMES-20261030-<4 characters>/`: `index.html`, one HTML file per page, `README.md` (sources, what was not checked). Status: Review.

Do NOT change any page, stylesheet or live asset, generate pictures, or change the slot map.

## Checks

- 26 wireframes exist; count the files.
- Every picture box matches a row in `slots.json` (id, shape, size). Quote the count of boxes against placements.
- Open `index.html` in the built-in browser at 1440 and 390 and look at three pages.
- State what was not checked.

## Close-out

Follow AGENTS.md close-out. Start the reply with Done, Next, Decision needed. Approval gate: Brad reviews the wireframes. Approval permits the build plan only; the real build waits for its own gate.

Recommended next-session model after this one: Claude Sonnet 5.5, medium; reason: applying a layout rule to known pages.

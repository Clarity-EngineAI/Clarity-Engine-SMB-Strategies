# Picture sizes the website needs

30 October 2026. CE-IMAGE-SLOTS-20261030-c9e5. Version 2, 30 October 2026 (Home screens 2, 3, 4 landscape). Status: Approved for picture sizes only (D-IMAGESLOTS-30-c9e5). Numbers come from `slots.json` (33 rows, 112 placements). Shown sizes are worked out from the style sheets, not measured in a browser.

## Slots by shape

| Shape | Slots | Placements |
|---|---|---|
| Wide banner (2.4:1 or 2.8:1 strip) | 2 | 2 |
| Landscape or card (3:2) | 10 | 15 |
| Portrait (4:5) | 2 | 2 |
| Square | 2 | 8 |
| Document page (A4 portrait capture) | 3 | 11 |
| Logo, icon or small | 10 | 74 |
| No picture needed | 4 | 0 |
| Total | 33 | 112 |

One of the 10 landscape slots (the unused blog template) has no placements today.

## The four sizes to generate

1. **Large landscape 1920 x 1280.** Full-width strips: Home first screen, Services strip. The page crops it to a wide shape.
2. **Landscape 1536 x 1024.** Pricing, blog headers, and the source for the 960 x 640 cards (cut down, not regenerated).
3. **Portrait 1024 x 1536.** Brad's photos only (Home screen 8 and About). The page crops it to 4:5.
4. **Square 1024 x 1024.** Who we help, and the email pages.

Not generated: document captures (1120 x 746 for the top half of the two sample pages, 480 x 680 for cheat sheet covers), logos (at least 2x the shown size), and testimonial portraits (144 x 144, supplied by each person).

## The 13 planned pictures

Generate at the shapes already set. Changes I suggest (not made):

- 11: change the prompt from portrait to landscape 1536 x 1024 (version 2, Home screen 2).
- 01, 04, 07, 08: change to square 1024 x 1024 if "Who we help" goes ahead. Otherwise leave them.
- 02, 03, 10: add one line asking for the bottom-left corner and the outer edges to stay calm, and for faces in the middle 60% of the height, if any of them is cropped into a wide strip.
- 1536 x 1024 is the largest size the earlier prompts used. For a full-width strip at 1280 shown, that is about 1.2 times, so it will look slightly soft on sharp screens. Use 1920 x 1280 only if the generator can make it.
- 13: leave as is; no slot uses it.

## Small fixes found on the way

- `claude.png` is 32 x 32 and is shown at 42 and 58 px. Make a copy at 116 x 116 or larger.

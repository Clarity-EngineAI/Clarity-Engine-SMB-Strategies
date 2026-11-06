# Design: Clarity Engine website

Status: Review. Drafted 6 November 2026 from the brand kit and the v12 spec. It restates recorded decisions and adds none. Brad has not approved this file as a master standard. Never pick colours, fonts or logos beyond what is written here.

Source of truth: [CURRENT_DESIGN_GUIDE.md](01_Brand_System/CURRENT_DESIGN_GUIDE.md), the kit in `01_Brand_System/Current/` (D-ONEBRAND-325-9d2c). If this file disagrees with the kit, the kit wins. Retired: style guide v1.0 (Satoshi, Instrument Sans, #ffd64e yellow). Do not build from it or from `Website_v8_1_TypeUI_Working_Copy` colours, fonts or logo.

## Overview

Warm light on a clean white page. Sea-teal ink, one deep gold button, generous white space, large confident type. Calm, practical and adult. No pale tints on the website, no decoration for its own sake.
Source: [colour values](01_Brand_System/Current/COLOUR_IDENTITY/DIRECTION_A/values.md), "Idea".

## Colours (Direction A, Kōwhai, Approved)

| Name | Hex | Role |
|---|---|---|
| White | #FFFFFF | The page, cards, inputs |
| Rule | #D0D9DD | Lines and dividers only |
| Tidal ink | #051C1F | Text, headings, dark bands |
| Slate | #445D60 | Supporting text, borders, disabled |
| Kōwhai | #FCBB20 | Buttons only. One per view |
| Kōwhai pressed | #E5A700 | Button hover and pressed |
| Tide | #005860 | Links, secondary actions, focus ring, whole sections with white text |
| Deep red | #8D1B19 | Problem: red words, 2 px red border and the word "Problem" |
| Leaf | #276438 | Done: green words and the word "Done" |

- Proportion by area: White 78%, Tidal ink 12%, Kōwhai 7%, Tide and states 3%. Brad accepted that whole Tide sections may need a higher Tide share; the number is not set.
- Never two Kōwhai buttons in one view. No Kōwhai bands, panels, headings or text. Gold on white is 1.7 to 1, so it always carries dark ink.
- Maximum 4 colours on a screen: White, Tidal ink, Tide, Kōwhai. Slate and Rule count as ink shades.
- No pale tints. Hover and selected row: a Tide line (4 px left bar), not a fill. Quiet notice: white, Rule border, 4 px Tide left bar and a written label. Disabled: dashed Slate border and Slate text. Strong panel: a whole Tide section or a Tidal ink band.
- Retired and never used: Chalk #F8FAFD, Mist #EBF1F4, Foam #D7F4F3, #ffd64e, #1c1b1f, #f9f6f0.
- Exception: lilac #cec8f4, mint #c5e5cb, yellow #ffd64e and pale grey #ebe9ef are approved only for guides, checklists, setup plans, documents and one website mockup test (D-GUIDESTYLE-20261104). Do not spread them across the live site.
- Signature: a 4 px Tide rule across the full width where a section changes (v12 spec).

## Typography

| Role | Font |
|---|---|
| Reading text | PP Neue Montreal Regular (400) |
| Emphasis, labels, buttons | PP Neue Montreal Medium (500) |
| Italic (titles, terms) | PP Neue Montreal Italic (400) |
| Headings | PP Neue Montreal Medium (500), letter-spacing about -0.03 em at display sizes (D-HEADFONT-20261104) |

- Fonts are locked and licensed. Files load from `01_Brand_System/Current/fonts/web/`, which is kept out of git. Do not substitute other fonts. Do not mention font licences.
- Conflict to resolve: the v12 spec (6 November) still lists PP Frama 400 for headings, but D-HEADFONT-20261104 (4 November) moved website headings to PP Neue Montreal Medium. This file follows the recorded decision. Brad confirms which holds. See [FONT_DECISION.md](01_Brand_System/Current/FONT_DECISION.md).
- Scale (v12): Display 88/44 px, Heading 56/34, Statement 32/24, Sub-heading 22/20, Lead 21/18, Body 18/17, Small and labels 15 (sizes at 1440 / 375, scaled with clamp). Line heights 1.0 to 1.55. Body measure 60 to 70 characters.

## Layout and spacing

- 12-column grid, content max 1320 px, gutter 24 px. Side margin 20 px at 375, 40 px at 768, 60 px from 1200. Phones use 4 columns and stack in reading order.
- Spacing scale: 4, 8, 12, 16, 24, 32, 48, 64, 96, 144 px. Section padding 144 px at 1440, 64 px at 375. More space above a heading than below.
- Five section layouts only: Split, Statement band, Ruled list, Switch panel, Picture. Every section uses one.
- Word budget per section: headline up to 14 words, one paragraph up to 40 words, one action.
- Square-cornered buttons, a very large headline, lots of white. Take structure from references, never their words, names or colours.
Source: [v12 SPEC](01_Brand_System/Website_Mockup_v12/SPEC.md).

## Components

- Buttons: Kōwhai fill with Tidal ink text for the one main action; outlined or Tide for secondary. The header button is outlined while the first-screen gold button is visible, then turns gold once that has scrolled away.
- Links: Tide. Focus ring: Tide.
- Ruled list: heading and paragraph in 4 columns on the left, ruled rows in 8 on the right.
- Numbered steps: only for things done in order, three to six steps, number in the heading font, Tide on light.
- Large figures: one to three per view, each true, checkable and with its words beside it.
- Pull quote: only a line repeated from the same page, or a real person's words with permission. Never invented.
- Status: Problem and Done use colour plus their word, never colour alone.

## Logo and movement

- Logo: black mark on white; white mark on Tidal ink or Tide. Never on a Kōwhai ground. Rules: [LOGO_RULES.md](01_Brand_System/Current/LOGO_BRAND_KIT/LOGO_RULES.md). Masters: [MASTER_FILES](01_Brand_System/Current/LOGO_BRAND_KIT/MASTER_FILES/README.md). Do not use `Brand_Kit_v3/assets/Wrong brand logo`.
- The animated mark is Sweep (D-ANIMMARK-325-9d2c).
- Motion: gentle only. Fade and rise 400 ms once, rising 16 px; hover and focus change colour only, 150 ms. A waiting animation only for waits over 1 second. Respect reduced motion. Pages work fully without script. Rules: [MOVEMENT_RULES.md](01_Brand_System/Current/LOGO_BRAND_KIT/MOVEMENT_RULES.md) (Review, not approved).

## Imagery

Use Brad's own photographs. Label made-up examples plainly in everyday words. Image rules: `Current/LOGO_BRAND_KIT/IMAGES/IMAGE_STYLE_GUIDE.md`. Until a picture is approved, leave an empty frame.

## Do

- One idea per section, one action per section.
- Generous white space; type does the work.
- Dark text on light. Every status has a word.
- Check at 375, 768 and 1440 px.

## Do not

- Pale tints, gradients, glass effects, glowing orbs, decorative icons or card grids.
- Two gold buttons, a gold band or gold text.
- Retired colours, Satoshi, Instrument Sans, or the Arial fallback in documents.
- Colour alone carrying meaning.
- A numbered 1-2-3-4-5 strip for the five stages (fixed rule, strategy v2 section 3).
- Build from the retired v1.0 guide or the old kit colour tokens.

## Open for Brad

1. Approve or correct this file; it is a Review draft.
2. Heading font: Neue Montreal Medium (recorded 4 November) or Frama (v12 spec).
3. The Tide share cap for whole Tide sections.
4. Several consumers still use the older style: [CONSUMERS.md](01_Brand_System/Current/CONSUMERS.md).

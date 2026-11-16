# Website v12 home page: spec

Task CE-WEB-V12-LAST-ATTEMPT. Written 6 November 2026, Gate 0. Status: Review (mockup only, nothing approved, nothing live).

In plain words: one home page, one grid, one type scale, five section layouts. Every section uses one of the five. Built as plain HTML, CSS and vanilla JS so it can sit on Cloudflare as static files later.

## Inputs read (Gate 0)
- Launch list section 3 (binding): `12_Business/Marketing/WEBSITE_V11_LAUNCH_LIST.md`.
- Words: `_Archive/Website/Website_Mockup_v11/shared/COPY.md`, terms register `12_Business/Marketing/TERMS_TO_DECIDE.md`, strategy v2 section 4 (messaging, copy rules) and 13 (design bar).
- Structure moves: `12_Business/Marketing/BRILLIANT_NOISE_ADAPTATION.md` (structure only, no words, no names).
- Brand: `CURRENT_DESIGN_GUIDE.md`, Direction A colours, `Current/FONT_DECISION.md`.
- Reference screenshots picked (closest to what Brad liked): the reference site shots 1, 2 and 3 in `_Archive/Website/Website_Mockup_v11_References/shots/`. What we take from them: a white page, one strong colour used with confidence, a very large headline with its second half in that colour, square-cornered buttons, a full-width coloured rule between sections, lots of white. What we leave: their words, names, blue, logos and layout details.

## Grid
- 12 columns. Content max width 1320 px. Gutter 24 px. Side margin: 20 px at 375, 40 px at 768, 60 px from 1200.
- Phones (under 768): 4 columns, everything stacks in reading order.

## Type scale (one scale, two fonts sets)
| Role | 1440 | 375 | Line height | Font (brand set / reference set) |
|---|---|---|---|---|
| Display (H1) | 88 px | 44 px | 1.0 | PP Object Sans 700 (was PP Frama) / Abril Fatface |
| Heading (H2) | 56 px | 34 px | 1.06 | PP Object Sans 700 (was PP Frama) / Abril Fatface |
| Statement (big lines) | 32 px | 24 px | 1.2 | PP Object Sans 700 (was PP Frama) / Abril Fatface |
| Sub-heading (H3) | 22 px | 20 px | 1.3 | PP Neue Montreal 500 / Archivo 600 |
| Lead | 21 px | 18 px | 1.5 | PP Neue Montreal 400 / Archivo 400 |
| Body | 18 px | 17 px | 1.55 | PP Neue Montreal 400 / Archivo 400 |
| Small, labels, buttons | 15 px | 15 px | 1.4 | PP Neue Montreal 500 / Archivo 500 |

Sizes between 375 and 1440 scale smoothly (CSS clamp). Body measure 60 to 70 characters.
6 November 2026: headings are PP Object Sans Bold (D-HEADFONT-OBJECT-20261106) and the `?type=` switches, including the reference set, were removed. Before that: font sets switched with `?type=reference`. Same layout, only the type changes. Brand fonts load from `../Current/fonts/web/` (kept out of git). Reference fonts load from Google Fonts.

## Spacing scale
4, 8, 12, 16, 24, 32, 48, 64, 96, 144 px. Section padding: 144 px top and bottom at 1440, 64 px at 375. More space above a heading than below it.

## Colour budget
- Max 4 colours on any screen: White #FFFFFF, Tidal ink #051C1F, Tide #005860 (the one accent), Kōwhai #FCBB20 (one button per view, nothing else).
- Slate #445D60 (supporting text) and Rule #D0D9DD (lines) are shades of the ink family, not extra colours.
- Rating colours appear only inside rating chips (Gate 2).
- Signature: a 4 px Tide rule across the full width where a section changes.
- Gold count: one gold button per view. The header button is outlined while the first screen's gold button is on screen, and turns gold once it has scrolled away.

## The five section layouts
1. **Split.** Text in 6 columns, proof in 6. Used by: first screen, you work with Brad.
2. **Statement band.** A full-width Tide or ink band. Big heading over 8 columns, a short paragraph and one action in 4. Used by: the question, the close.
3. **Ruled list.** Heading and one paragraph in 4 columns on the left, ruled rows in 8 on the right. Used by: how we work, what happens first, what you get, questions.
4. **Switch panel.** Heading above, a two-way or step switch, then one panel that changes. Used by: the two emails (inside the first screen). The builder walkthrough's switch sits inside a Ruled list from 9 Nov 2026.
5. **Picture.** One wide photo with a short caption line. Used by: the people picture.

## Word budget per section
Headline up to 14 words, one paragraph up to 40 words, one action. Lists keep one line per item.

## Section order (Gate 2 target, about 9)
1. First screen: who it's for, tools question, two emails (Split + Switch panel).
2. The question (Statement band).
3. How we work, five stages (Ruled list).
4. What happens first, ruled timeline (Ruled list).
5. Builder walkthrough, rated steps, "AI with no setup" / "Clarity Engine setup" (renamed 6 Nov 2026 from "Their day" / "Mapped with us"). From 9 Nov 2026 a Ruled list with the switch in the left column: the steps stay put and only what happens at each one changes (COPY_CHANGES items 39 to 42).
6. Safe and fitted, folded in with the people picture (Picture).
7. What you get (Ruled list).
8. You work with Brad (Split).
9. Questions (Ruled list), then the close with the quiz invite folded in (Statement band).

## Header versions
- Version 1 (default, from 6 Nov 2026, 11:10 PM, Brad's request): the question "Your team is already using AI. Do you know if they're using it well?" on screen 1, "AI setup and training for your business." on screen 2.
- Version 2 (`#header-2`): the earlier order, kept to rewind: the approved heading on screen 1, the old question "Someone on your team is already using AI. Do you know what they're putting in?" on screen 2.

## Not used, on purpose
Labels above headings, section numbers, card grids, pills, gradients, glass, glow, logo strips that scroll, numbered stage strips, made-up reviews, prices, Grok.

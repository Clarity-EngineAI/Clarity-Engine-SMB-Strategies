Website design proof and visitor journey: resume Clarity Engine from 00_Governance/NEXT_SESSION.md.

**DONE (marked 14 Nov 2026 by audit 2 part 2, CE-AUDIT2-20261114; evidence: 32de68bb; Checkpoints/2026-10-29-335-9d2c_WEBSITE_PROOF_BUILT.md). Do not resume from this file. The live handoff is `00_Governance/NEXT_SESSION.md`.**

Model: Claude Opus 5.5, reasoning high. Reason: a design and strategy judgement across the palette, journey and movement; the last two sessions followed rules and missed the design.

## What Brad said on 29 October 2026 (chat, S334), in his words where it matters
- The site feels "clinical", "washed out", "empty", "lifeless". Before the brand-kit restyle it felt "funky and engaging", "bolder and more purposeful", "more focused on guiding the visitors through a process".
- The light blue is "weak and limp". Nothing leads, so he "floats around unsure what to do".
- He wants icons, graphics, movement, some background movement and life. Wants "vibrant and a little bit funky, but also really professional and slick, not soft and floaty".
- Too many type sizes fight for hierarchy (seven sizes in the "Start where work gets stuck" section).
- Journey: "there needs to be some strategy around user journey through this site". On the home page, a small caption under the picture ("People lead. AI helps.") looks like a button. The four steps (1 Find a useful start, 2 Make it yours, 3 Check it together, 4 Put it to work) sit below the fold in tiny text, "irrelevant, yet meant to be meaningful".
- Concern: the palette may have locked the project into lots of work that will all feel lifeless.
- Instruction given: "make the proof". New home heading is already in: "AI setup and training for your business." (`a330d08e`).

## Evidence from S334 (checked, not opinion)
- Older look to compare: commit `34d38bf1` (cream page, lilac tab and panel, green strips, colour-led). Current: `HEAD`. Nothing was removed between them except colour and type; the home page has one animation (`panel-in`), no inline graphics, six pictures.
- Icon and illustration files sit unused in `assets/` (`icon-*.svg`, `discover-work.svg`, `create-brief.svg`, `launch-pack.svg`, `hero-collage.svg`). The kit has 24 icons (`01_Brand_System/Current/LOGO_BRAND_KIT/ICONS/`) and a movement rulebook (`MOVEMENT_RULES.md`, status Review).
- The palette (`01_Brand_System/Current/COLOUR_IDENTITY/DIRECTION_A/values.md`) allows 78 percent of a page near-white, ink 12, Kōwhai gold 7, and one gold moment per view. Directions B (black and white, one hot dot) and C (deep bush-green field, butter cream) exist beside it.
- Home journey today: header (Services, Pricing, Free guides, Blog, About, Let's talk) then hero with "Book a 15-minute intro" (cal.com), then picture, then four chapters (Discover, Create, Check, Use), then a closing gold section with the same cal.com button and "Or start with a free guide". Only 3 real links to cal.com, 1 to Services, 1 to Guides, 1 to Contact.
- Type in the Discover section: PP Frama 51 and 25 px; PP Neue Montreal 22, 18, 17, 16 and 12 px, two caps letter spacings.

## Tasks, in order
1. Journey strategy first. One short plain page, written for Brad (non-technical, NZ English, short bullets). Who arrives (owner, IT manager, staff), what each needs, the one path through the home page (what the visitor sees, then does, then feels, at each step), where the four steps live (they must be big, early and meaningful, not a footnote), what each other page is for, and the one action each page asks for. Cover the whole site map, not only the home page. Put it in this review folder: `00_Governance/Reviews/CE-S307-LOGOKIT-20261028-9d2c/F4_JOURNEY_STRATEGY.md`. Ask Brad to agree it before the proof is polished (short check, not a long wait).
2. Proof, built separately. Do NOT change `Website_v8_1_TypeUI_Working_Copy/`. Make a copy such as `01_Brand_System/Website_Proof_v1/` served on its own port, and keep the older (`34d38bf1`) and current looks viewable beside it.
3. Proof scope: the home hero and the "Start where work gets stuck" section only. Include: the four steps as a clear, large, guiding element near the top; kit icons on each step; slow background movement behind the hero (kit rules: the mark never moves; use bands and reveal; test the Sweep mark idea); fade-and-rise on scroll; bold use of Tide, Tidal ink and Kōwhai as large areas; ONE type scale (suggest: Frama 51, Neue Montreal 22, 18, 12 caps, one spacing); remove or restyle the "People lead. AI helps." caption so it does not look like a button.
4. Show Brad three versions side by side: older look, current, proof. Give one recommendation with its main trade-off.
5. Palette decision: the proof will likely break the kit's 78 percent pale rule and the one-gold rule. State this plainly. Changing the palette or rules is Brad's decision (D-ONEBRAND-325-9d2c). If he picks Direction C or B, say which kit pages and the TypeUI package would have to change.

## Rules
- Do not pick colours, fonts or logos that are not in the kit without Brad's say (memory: brand-single-source-of-truth). Propose, show, wait.
- Respect `AGENTS.md`: plain NZ English, no em dashes, no emojis, copy suggestions stay suggestions, no publication, no TypeUI upload without Brad's yes.
- Movement must stop for people who ask their device for less motion, and the page must work in full without scripts.
- Do not judge by rules alone. Look at screenshots at 1280 and 375 px and say honestly whether it feels alive and guiding. Brad's words above are the test.
- P3 audit items 9 to 14 stay on hold until Brad says. F4b cheat sheet PDFs stay shelved.

## Approvals
D-ONEBRAND-325-9d2c (one brand), D-GOLDMOMENT-330-9d2c (one gold moment, may be reopened by Brad), D-AUDITFIX-333-9d2c (items 1 to 8 done). New: Brad said "make the proof" on 29 October 2026.

## Checks
Screenshots of all three looks at 1280 and 375 px; tap areas 44 px or more and text 12 px or more still hold in the proof; reduced-motion test; page weight noted.

## Next action and gate
Write the journey strategy, ask Brad to agree it, then build the proof. Approval gate: Brad chooses a direction after seeing the three looks.

Recommended next-session model: Claude Opus 5.5. Reasoning level: high. Reason: palette, journey and motion judgement, not bounded fixes.

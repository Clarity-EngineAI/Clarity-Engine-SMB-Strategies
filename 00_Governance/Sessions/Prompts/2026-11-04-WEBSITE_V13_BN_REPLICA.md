Website v13: build a 1:1 replica of Brilliant Noise's home and MakeSense pages for Clarity Engine, from 00_Governance/Sessions/Prompts/2026-11-04-WEBSITE_V13_BN_REPLICA.md (branch claude/exciting-meitner-tafv0g, or the session's designated branch).

Task: CE-WEB-DESIGN-RETHINK, v13. Written 4 November 2026. Replaces the v12 approach.

## Why
Brad's verdict on v12 (4 Nov 2026): the designs offered so far are unusable. Stop designing. Replicate brilliantnoise.com exactly (font hierarchy, type scale, colour, spacing, layout, components) so Brad edits from a full replica.

## Hard rules
- **No design tools.** Do not use impeccable or TypeUI, in any form (skills, MCP, CLI, detectors). The impeccable skill has been removed from the repo. If the TypeUI connector is still attached to the session, do not call it.
- **No original design decisions.** Every size, weight, colour, gap and layout comes from `12_Business/Marketing/BRILLIANT_NOISE_STYLE_SPEC.md` or from measuring their live page. If a value is missing, measure it (`node 12_Business/Marketing/bn-measure.js <scratchpad folder>`, or your own computed-style read). Never guess, never "improve".
- **Rebuild, don't download.** Write our own HTML and CSS that reproduces their system. Do not save or copy their HTML, CSS, JS, images, video, logo or copy into the repo. Screenshots for comparison go in the session scratchpad only.
- **Their fonts are allowed:** Archivo, Abril Fatface and Geist Mono load from Google Fonts (open licence). Put them behind three CSS tokens so Brad can swap to PP Neue Montreal later in one place.
- **Their colours, as tokens:** #0000FF accent, #0A0A0A ink, #E2FC09 acid, #F5F5F5 soft band, plus the greys in the spec. Kit colours replace them only when Brad says so.
- **What is ours:** the Clarity Engine logo (`01_Brand_System/Website_Mockup_v12/shared/assets/brand/`) and the words. Use the v12 copy, already mapped section by section to their layout: `01_Brand_System/Website_Mockup_v12/index.html` and `business-assessment.html`. Never use Brilliant Noise's sentences, name, product name or logo.
- Mockup only. No live site changes. NZ English, no em dashes, no emojis in our copy.
- No invented stats. The McKinsey figures stay as in v12 and stay on the launch checklist (`12_Business/Marketing/WEBSITE_LAUNCH_CHECKLIST.md`). The made-up reviews stay in local files only, with the visible marker in any published preview.

## Brad's feedback on v12, second round (chat, 4 Nov 2026): these rules win over the replica where they differ
"The fonts are too thin and don't feel solid. The site is too text heavy. The ideas are all text, there are no graphics making the information interesting. No icons or elements to introduce variation."

**Solid type**
- Headings: Archivo 700 (H1, H2, "Let's start."), Archivo 600 for H3 and card titles. Never below 600 for any heading. Tracking no tighter than -0.02em.
- Body: Archivo 400 at 17px minimum, colour #1A1A1A. No grey body text; grey (#6B7280) only for captions and source lines.
- Leads and hero subs: Archivo 500, 20px or larger.
- Numbers (stats, prices, durations, step labels): Geist Mono 600, large.
- If Brad later moves to PP Neue Montreal, headings use Bold (700), not Medium. Medium is what made v12 thin.

**Fewer words** (hard limits, count them)
| Element | Max words |
|---|---|
| Hero sub | 25 |
| Section lead line | 18 |
| Card, stage or reason text | 12 |
| Timeline step text | 15 |
| Deliverable line | 10 |
| FAQ answer | 30 |
Cut v12 copy to fit. Cut sentences; never shrink the font to fit more.

**Every idea gets a graphic** (fixed map; build these, nothing else)
| Section | Graphic |
|---|---|
| Home hero | Industry picker in the black panel: before and after shown as two chat bubbles with highlighted marks, not paragraphs |
| How we work (5 stages) | One icon per stage, large (40px), above a two-to-four-word title and one line; a connecting line runs through the five cards |
| Trust row | AI tool logos at 32px with names |
| Quiz | The quiz card picture (from v12) |
| Problem stats | Each number gets a simple bar: 89, 37 and 6 out of 100, filled in the accent colour |
| How it works | Timeline as a horizontal track with four nodes (an icon each: chat, people, document, handshake), product panel beside it |
| What you get | Six small document thumbnails (from the v12 fan pages) in a 3 by 2 grid, each with its number and name, instead of a text list |
| Why now | One icon per reason (lock, eye or archive, gauge, hand raised), large, beside a short title and one line |
| Reviews | Round portrait slots and large quote marks |
| FAQ | Text is fine here; a plus mark per question |
| Let's start | The form, plus a small "15 minutes, free" badge |

**Icons**
- One set only: Phosphor Icons (MIT licence), "bold" weight, loaded from a pinned version on unpkg or jsdelivr, or inlined as SVG. No emojis, no mixed sets, no clip art.
- Icons in the accent colour or ink, never multicolour. Sized 32 to 48px in feature spots, 20px inline.
- Check each icon means the thing it sits beside; if no icon fits, use none.

## Steps
1. Read `12_Business/Marketing/BRILLIANT_NOISE_STYLE_SPEC.md` in full. Then load https://brilliantnoise.com/ and https://brilliantnoise.com/makesenseassess/ in headless Chromium at 1440x900 and 390x844 and screenshot both into the scratchpad as the target.
2. Build `01_Brand_System/Website_Mockup_v13/`: `index.html` (replica of their home: hero with mono eyebrow, two-beat Abril Fatface H1 with blue second beat, sub, two buttons, black visual panel on the right; four-card "How we work"; logo wall; lead magnet; footer) and `business-assessment.html` (replica of /makesenseassess/: black hero, problem stats, soft-grey timeline with product panel, numbered deliverables with duration, black "Why now", acid testimonials, FAQ, blue "Let's start." with white form card, footer). One `shared/site.css` with every value from the spec as a token.
3. Where our content differs in count, keep their layout: five stages go in their four-card grid style (five columns); price slot shows "Duration" only (Brad's decision: no price); logo wall becomes the AI tools row until there are client logos.
4. The industry picker (Building, Professional services, Retail and hospitality, Trades) sits in their hero's right-hand black panel. The email desk sits in their timeline's product panel. The document fan sits in the black hero's right-hand panel. Restyle all three to their panel look (black frame, mono caption), nothing new.
5. Compare: screenshot ours and theirs at 1440 and 390, section by section, side by side in the scratchpad. Match their spacing, grid, colour and position exactly. Type weights and sizes follow "Solid type" above where it differs. Then check every word limit and every graphic in the map is in place. Report anything you could not match.
6. Publish both pages as one private Artifact (Google Fonts load from fonts.googleapis.com). Commit, push, write a checkpoint in `00_Governance/Sessions/Checkpoints/`, and update this prompt with what is done and what Brad must decide.

## Decisions waiting on Brad (ask at the end, do not decide)
- Swap their fonts for PP Neue Montreal, and their blue, acid and black for Tidal ink and kōwhai? (Both are single token changes once the replica matches.)
- Product name "Business Clarity Assessment" confirmed?

## Status (4 Nov 2026, session on branch claude/nice-johnson-m107d1)
- Done: steps 1 to 6. Build in `01_Brand_System/Website_Mockup_v13/`; preview https://claude.ai/artifact/R366VTz1kWbLCvfHvEJ7E5; checkpoint `00_Governance/Sessions/Checkpoints/2026-11-04-WEBSITE_V13_BN_REPLICA_BUILT.md` (what matched, what differs and why).
- Waiting on Brad: fonts and colour swap, product name, phone hero order, FAQ accordion or not, plus the v12 launch-checklist items.

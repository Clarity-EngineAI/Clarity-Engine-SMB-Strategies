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

## Steps
1. Read `12_Business/Marketing/BRILLIANT_NOISE_STYLE_SPEC.md` in full. Then load https://brilliantnoise.com/ and https://brilliantnoise.com/makesenseassess/ in headless Chromium at 1440x900 and 390x844 and screenshot both into the scratchpad as the target.
2. Build `01_Brand_System/Website_Mockup_v13/`: `index.html` (replica of their home: hero with mono eyebrow, two-beat Abril Fatface H1 with blue second beat, sub, two buttons, black visual panel on the right; four-card "How we work"; logo wall; lead magnet; footer) and `business-assessment.html` (replica of /makesenseassess/: black hero, problem stats, soft-grey timeline with product panel, numbered deliverables with duration, black "Why now", acid testimonials, FAQ, blue "Let's start." with white form card, footer). One `shared/site.css` with every value from the spec as a token.
3. Where our content differs in count, keep their layout: five stages go in their four-card grid style (five columns); price slot shows "Duration" only (Brad's decision: no price); logo wall becomes the AI tools row until there are client logos.
4. The industry picker (Building, Professional services, Retail and hospitality, Trades) sits in their hero's right-hand black panel. The email desk sits in their timeline's product panel. The document fan sits in the black hero's right-hand panel. Restyle all three to their panel look (black frame, mono caption), nothing new.
5. Compare: screenshot ours and theirs at 1440 and 390, section by section, side by side in the scratchpad. Fix every difference in type size, weight, line height, spacing, colour or position until they match. Report anything you could not match.
6. Publish both pages as one private Artifact (Google Fonts load from fonts.googleapis.com). Commit, push, write a checkpoint in `00_Governance/Sessions/Checkpoints/`, and update this prompt with what is done and what Brad must decide.

## Decisions waiting on Brad (ask at the end, do not decide)
- Swap their fonts for PP Neue Montreal, and their blue, acid and black for Tidal ink and kōwhai? (Both are single token changes once the replica matches.)
- Product name "Business Clarity Assessment" confirmed?

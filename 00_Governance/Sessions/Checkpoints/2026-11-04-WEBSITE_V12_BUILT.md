# Checkpoint: website v12 built on the Brilliant Noise journey (CE-WEB-DESIGN-RETHINK)

In plain words: two new pages, built from scratch on Brilliant Noise's journey. The home page hooks and sends people to the Business Clarity Assessment page, which persuades and ends in a form. Published privately for Brad to review.

Date: 4 November 2026. Status: Waiting on Brad. Branch `claude/exciting-meitner-tafv0g` (continues `claude/website-rethink-20261104`).

## What was built
- `01_Brand_System/Website_Mockup_v12/`: `index.html`, `business-assessment.html`, `shared/` (base.css, home.css, assessment.css, site.js, assets copied from v11, brand-fonts gitignored), `README.md`.
- Built end to end in this session, without helper agents, from the journey map's "Visual language" and "Voice" sections.
- Kept from v11 and rebuilt: industry picker (Building, Professional services, Retail and hospitality, Trades) as a real tab control with numbered marks and notes; document fan on ink (assessment hero); marked-up email desk with margin notes (assessment "How it works").
- New: three-figure problem section, numbered deliverables with duration, four reasons on ink, kōwhai reviews band, five objections, tide "Let's start." form, AI Insights sign-up first in the footer.
- Published privately, with Brad's fonts copied from the v11 artifact: https://claude.ai/artifact/88oRJtugur41h67Wb8G6X8 (the review band carries a visible "made-up reviews" marker there only).

## Stats (step 4)
- 89% use AI regularly in at least one function; 37% attribute some EBIT impact; 6% are high performers (5% or more of EBIT, impact called significant). Cited on the page to McKinsey, The state of AI in 2026, August 2026, 1,719 respondents.
- **Not checked at source.** mckinsey.com returned HTTP 503 on 4 Nov 2026 and a second attempt was blocked. Checked against The Register (25 Aug 2026, quoting the report: 37%, 6%, definition, 1,719) and a Market Radar summary (89%). Marked [VERIFY] in the HTML and on the launch checklist.

## Checks
- Chromium screenshots at 1440 and 390 px with the real fonts; no sideways scroll on either page (a 2 px overflow from 12-column gaps on phones was found and fixed); no console errors.
- impeccable `detect` once per page at 1440x900 and 390x844 (technical check only). Fixed: label text inside document pages below 11 px on front pages, placeholder contrast 4.2:1, quote line height 1.22. Left on purpose: eyebrow and kicker flags and the large H1 (Brad's brief), nested-card flags on the before/after frames, tiny text on the fan's back pages (they are scaled pictures of pages).
- Gold: one kōwhai moment per view (hero button, quiz button, reviews band).
- No em dashes; US spellings only inside the deliberate "without setup" examples.

## For Brad to decide
1. The pages overall: does this journey make a visitor want to get in touch?
2. "Business Clarity Assessment" as the name (used throughout).
3. Which of the six deliverables really come with the assessment (setup plan, personal note, skills check, workflow map, AI policy draft, roadmap). Some belong to later stages in the v11 copy.
4. Headline copy, ready for your own words: home "Your team already uses AI. Is it set up for your business?"; assessment "Everyone's got AI. Hardly anyone has it set up."
5. Answer to "What happens to what our staff tell you?" says "It stays with us. You see the patterns, not who said what." Confirm that is how you work.
6. Swap the two made-up reviews (Rachel Tane, Sam Patel) before launch.

## Launch checklist
New file: `12_Business/Marketing/WEBSITE_LAUNCH_CHECKLIST.md` (reviews, McKinsey at source, Privacy Act and personal-account lines, deliverables, forms).

## Brad's verdict (chat, 4 November 2026)
- v12 not accepted: "your design offerings are poor at best and completely unusable."
- Remove TypeUI and impeccable. Next session builds a 1:1 replica of brilliantnoise.com (font hierarchy and style) for Brad to edit from.
- Done here: `.claude/skills/impeccable` removed; measured spec `12_Business/Marketing/BRILLIANT_NOISE_STYLE_SPEC.md` and script `bn-measure.js` written; new prompt `00_Governance/Sessions/Prompts/2026-11-04-WEBSITE_V13_BN_REPLICA.md`.
- TypeUI is a claude.ai connector, not a repo file: Brad disconnects it in claude.ai Settings, Connectors.

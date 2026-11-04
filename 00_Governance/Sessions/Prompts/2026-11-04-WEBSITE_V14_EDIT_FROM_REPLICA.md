Website v14: apply Brad's decisions and edits to the v13 replica, from 00_Governance/Sessions/Prompts/2026-11-04-WEBSITE_V14_EDIT_FROM_REPLICA.md (start from branch claude/nice-johnson-m107d1, or the session's designated branch).

Task: CE-WEB-DESIGN-RETHINK, v14. Written 4 November 2026. Continues v13.

## Where things stand
- v13 is built: `01_Brand_System/Website_Mockup_v13/` (`index.html`, `business-assessment.html`, `shared/site.css`, `shared/site.js`). Every look value is a token in the `:root` block of `site.css`.
- Private preview: https://claude.ai/artifact/R366VTz1kWbLCvfHvEJ7E5 (update this same artifact; read it first with the Artifact tool, then publish with its URL).
- What matched Brilliant Noise, what differs on purpose and why: `00_Governance/Sessions/Checkpoints/2026-11-04-WEBSITE_V13_BN_REPLICA_BUILT.md`. Read it before changing anything.
- Draft PR: Clarity-EngineAI/Clarity-Engine-SMB-Strategies#194. It also carries unmerged v11 and v12 history from `claude/exciting-meitner-tafv0g`.

## Brad's decisions (Brad fills this in before starting; blank means ask, do not decide)
1. Fonts: keep Archivo and Geist Mono, or PP Neue Montreal (Bold for headings)? Answer:
2. Colours: keep blue, acid and black, or Tidal ink and kōwhai (kit values in `01_Brand_System/Website_Mockup_v12/shared/base.css`)? Answer:
3. Product name "Business Clarity Assessment" confirmed? Answer:
4. Phone hero: headline first (as now) or picker first (as Brilliant Noise)? Answer:
5. FAQ: plus marks as markers (as now) or open-and-close accordion? Answer:
6. Other edits, section by section (screenshots or marked-up preview comments welcome):

## Rules (unchanged from v13)
- No impeccable, no TypeUI, in any form.
- No new design decisions beyond Brad's answers above. Values come from `12_Business/Marketing/BRILLIANT_NOISE_STYLE_SPEC.md`, the v13 tokens, or Brad.
- Solid type: headings Archivo 700 (600 for H3 and card titles), tracking no tighter than -0.02em, body 17px #1A1A1A, leads 500 at 20px or more, numbers Geist Mono 600. If PP Neue Montreal: headings Bold, never Medium.
- Word limits stay (hero sub 25, section lead 18, card text 12, timeline step 15, deliverable 10, FAQ answer 30). Each limited element carries `data-max`; the check script counts them.
- Icons: Phosphor bold only, inlined as the SVG sprite at the top of each page. To add one, take the SVG from the `@phosphor-icons/core@2.1.1` npm package (`assets/bold/<name>-bold.svg`) and add a `<symbol id="i-<name>">` to the sprite.
- Their fonts and layout only. Never their copy, name, logo, images or files. Our logo: `shared/assets/brand/`.
- PP Neue Montreal files are licensed and gitignored. If Brad picks it, copy the three .woff2 files from the v11 or v12 artifact as v12 did, never commit them.
- Mockup only. NZ English, no em dashes, no emojis. McKinsey figures stay [VERIFY]; reviews stay made-up locally with the visible marker in the published preview only (`<!--PREVIEW-MARKER-->`).

## Steps
1. Read the checkpoint above, `site.css`, both HTML files and the launch checklist `12_Business/Marketing/WEBSITE_LAUNCH_CHECKLIST.md`.
2. Apply Brad's answers. Font and colour swaps are token changes in `:root`; check nothing else hard-codes a colour.
3. Check: serve the folder (`python3 -m http.server 8813` inside `01_Brand_System/Website_Mockup_v13/`), run `node 12_Business/Marketing/site-check.js <scratchpad>/ours http://localhost:8813`. Every word limit must pass, overflow must be 0 at 1440 and 390, no console errors. To compare with Brilliant Noise again, run `node 12_Business/Marketing/bn-measure.js <scratchpad>/bn`, then `python3 12_Business/Marketing/site-compare.py <scratchpad>`. Screenshots stay in the scratchpad.
4. Publish: copy the folder to the scratchpad, replace `<!--PREVIEW-MARKER-->` with the visible made-up-reviews line, turn `index.html` into the page body (no doctype, html, head or body tags; title "Clarity Engine Website v13" or v14), publish with `business-assessment.html`, `shared/` and the used assets as files, to the preview URL above.
5. Commit, push, update PR #194 or open a new draft PR, write a checkpoint in `00_Governance/Sessions/Checkpoints/`, and add a status line to this prompt.

## Still open for launch (not this session unless Brad says)
McKinsey figures at source, which six deliverables come with the assessment, the staff-confidentiality answer, real reviews.

## Status
4 Nov 2026: done as `01_Brand_System/Website_Mockup_v14/` with a preview bar for Brad's comparisons. Checkpoint: `00_Governance/Sessions/Checkpoints/2026-11-04-WEBSITE_V14_DECISIONS_APPLIED.md`. Brad's answers: compare both fonts, show Tidal and kōwhai, name AI Clarity Check, show both phone hero orders, FAQ as Brilliant Noise, copy mirrored plus a Brilliant Noise copy draft (names swapped, never to ship).
Continued in `00_Governance/Sessions/Prompts/2026-11-04-WEBSITE_V15_FINE_TUNE.md` (v14 rounds 2 to 7: Tidal palette, new hero demo, What gets set up, Pricing, About, Contact).

# Checkpoint: design rethink steps 3 to 5, three v11 home pages built and judged (CE-WEB-DESIGN-RETHINK)

In plain words: three new home page designs are built on one shared copy deck, judged with impeccable, and published on one comparison page. Brad tries /impeccable live on the Mac (step 6), then chooses (step 7).

Date: 4 November 2026. Status: Waiting on Brad. Cloud session, branch `claude/website-rethink-20261104`, draft PR Clarity-EngineAI/Clarity-Engine-SMB-Strategies#192.

## What was built
- `01_Brand_System/Website_Mockup_v11/` (one folder instead of separate v11_* folders, so the same relative links work on localhost and in the published preview):
  - `index.html`: comparison page (step 7).
  - `shared/`: COPY.md (every word, stop-slop 42/50), base.css, base.js, SNIPPETS.html, assets (Brad's bradfriis.com portrait, people picture, kit logos, AI logos), brand-fonts/ (licensed, gitignored).
  - `a-emails/` Design A "Marked up": two emails lead, proof marks and margin notes.
  - `b-documents/` Design B "What you get": six documents fanned on Tidal ink in the guide colours.
  - `c-builders-day/` Design C "A builder's day": a pile of real work maps into rated steps.
  - Each has README.md with ideas, contrast ratios, gold count and a Step 5 review section.
  - `DESIGN_BRIEF.md`, `JUDGE_BRIEF.md`: the briefs used.
- Both header versions in every design: open `index.html#header-2` for the swapped version (Brad's request).
- Published privately (with Brad's fonts, licence confirmed by Brad): https://claude.ai/artifact/5ScaKYHHmhKMMbHMDiToZm

## Structure and words
- Structure from `12_Business/Marketing/BRILLIANT_NOISE_ADAPTATION.md`: business assessment as the front door, "What happens first" ruled timeline (about two weeks), personal note per person, objections section.
- Copy changes made during the work: tuned email now says "finalising" (NZ spelling to contrast "finalize"); "what we record" changed to "what we write down".
- Privacy Act line checked against OPC guidance "AI and the Information Privacy Principles".

## Checks (step 5, one reviewer per design, Chromium only)
- impeccable audit, distill, polish and harden run on each; fixes listed in each README.
- No sideways scroll at 1440, 1024, 768, 375, 320; 200% zoom emulated; keyboard on every control; no-JS and reduced motion readable.
- Gold: at most one kōwhai moment per view at 1440 and 375 (scripted count).
- Contrast computed for every new pair; lowest text pair 6.08:1.
- All helper-written files read in full before publishing.

## Not checked
Safari, Firefox, real phones, screen readers, colour-blind simulation. The Grok logo SVG uses foreignObject with a blur and may not draw outside Chromium: needs a flat export.

## Copy flags for Brad (from the nervous-owner reads)
- "Untuned AI" / "Their setup" and "Mapped with us" are insider words.
- The free chat as first step sits about five screens down on a phone.
- "Bigger AI projects" and "Roadmap" can read as an upsell.
- Empty review slots read as unfinished; real reviews needed before launch.
- Price only appears in the FAQ.
- "Business assessment" can sound like an audit of staff.

## Step 6 on the Mac (/impeccable live)
1. `git fetch origin && git checkout claude/website-rethink-20261104 && git pull`
2. Copy the PP font files into `01_Brand_System/Website_Mockup_v11/shared/brand-fonts/` (gitignored).
3. `cd 01_Brand_System/Website_Mockup_v11 && python3 -m http.server 8411` and open http://localhost:8411/
4. Start `claude` in the repo root. impeccable loads from `.claude/skills/`. Run `/impeccable live` on the design Brad wants to react to; it will ask to set up `.impeccable/live/config.json` (files: `01_Brand_System/Website_Mockup_v11/**/*.html`).
5. Record Brad's feedback in this checkpoint's follow-up.

## Next
Step 6 with Brad on the Mac, then step 7: Brad picks A, B, C or a mix, and header version 1 or 2. Choosing approves the look for mockups only.

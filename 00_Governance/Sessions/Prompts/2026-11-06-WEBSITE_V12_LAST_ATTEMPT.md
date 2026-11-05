Website v12, last attempt: resume Clarity Engine from 00_Governance/Sessions/Prompts/2026-11-06-WEBSITE_V12_LAST_ATTEMPT.md.

Model: Claude Opus 5.5, high reasoning. Reason: one high-end design built to a tight spec, with screenshot checks as it goes.
Machine: Mac.
Task: CE-WEB-V12-LAST-ATTEMPT. Status: Not started. Written 6 November 2026.
Authority: Brad, chat, 6 November 2026: "you have one more attempt ... if you fail no more attempts." Launch list approved and edited by Brad: `12_Business/Marketing/WEBSITE_V11_LAUNCH_LIST.md` (section 3 is binding).

## In plain words
Build ONE home page, to a high-end agency standard, in a new folder `01_Brand_System/Website_Mockup_v12/`. Not three designs. This is the last attempt. If Brad is not satisfied, the design is dropped and the existing v11 (Designs A, B, C) stays as the direction. Do not name or link the reference website anywhere a reader or file could see it, and do not use its words, until Brad says so. (Brad's note, 6 Nov: "Do not reference this site until I say so." I read "this site" as the reference website, Brilliant Noise. If unsure, ask Brad once at Gate 1.)

## Why earlier attempts fell short (read this, then avoid it)
1. **Three designs at once, one fixed page order.** `Website_Mockup_v11/DESIGN_BRIEF.md` lines 18-35 gave all three designs the same 16 sections in the same order. Only the first screen differed. The rest was one template three times.
2. **Copy was locked before layout.** Rule: "Do not write new reader-facing copy" (DESIGN_BRIEF line 11). Layout had to fit finished text, so text sits where it fits, not where it reads best.
3. **Rules were mostly "don't".** The brief is a long no-list (no pills, no gradients, no cards...). A no-list produces safe and bland. Nothing said "look like this".
4. **No visual reference to match.** Builders worked from words. Screenshots came only at the end, and the judge was another agent reading the same words.
5. **Too many moving parts.** 16 sections, 5 stage names, 4 rating colours, gold, lilac, mint, yellow, ink, chalk, mist, foam. Colour meaning competed with brand.
6. **Brad saw it only at the end.** No checkpoints where he could say "wrong direction" cheaply.
7. **Tested on Chromium only.**

## The method for this attempt (follow it)
**Gate 0: lock inputs (no design yet).**
- Read in order: `12_Business/Marketing/WEBSITE_V11_LAUNCH_LIST.md` (binding), `TERMS_TO_DECIDE.md`, `WEBSITE_STRATEGY_V2.md` sections 4 to 8 and 13, `BRILLIANT_NOISE_ADAPTATION.md` (structure only), `01_Brand_System/CURRENT_DESIGN_GUIDE.md`, `Website_Mockup_v11/shared/COPY.md` (the words), the three v11 `README.md` files (what worked), `Website_Mockup_v11_References/` screenshots.
- Pick the 2 or 3 reference screenshots closest to what Brad liked. Write `SPEC.md` first: 12-column grid, one type scale (sizes and line heights for 1440 and 375), one spacing scale, a colour budget (max 4 colours on any screen: ink, chalk, one accent, and the rating colours only inside rating chips), and 5 section layouts only, each reused. Every section must use one of the five.
- Word budget per section (headline, one short paragraph, one action). Copy may be re-cut to fit and placed where it reads best, but keep Brad's approved names and meanings (T-codes in the register). Run stop-slop on every line. Keep a list of every copy change for Brad.

**Gate 1: Brad checks the hero (stop and wait).**
- Build only: header, first screen, second screen. Two header versions as before (`#header-2`).
- Show Brad Playwright screenshots at 1440 and 375, plus the two font sets (below). He says go, adjust or stop.

**Gate 2: whole page, real copy (stop and wait).**
- About 9 sections, not 16. Cut or merge: fold "Fitted to your business / Careful with your clients" into the safety section; fold the quiz invite into the close unless Brad wants it separate. Keep: tools question, difference (two emails), people picture, how we work (five stages, no numbered strip), what happens first (ruled timeline), builder walkthrough (rated steps), what you get, you work with Brad, questions, close.
- Screenshots 1440 and 375, full page, looked at section by section.

**Gate 3: final checks, then Brad.**
- Browsers: Chrome and Edge (both Chromium) and Safari first. Playwright here has Chromium only (`~/Library/Caches/ms-playwright`). Run `npx playwright install webkit` as a Safari stand-in, and say plainly that WebKit is not real Safari. Then Firefox if time allows.
- Real checks you can run: no sideways scroll at 1440, 1024, 768, 375, 320; computed contrast; keyboard; no-JS; reduced motion; grep for em dashes and for "sample, mockup, draft, placeholder" in visible text; gold count.
- impeccable audit, distill, polish, harden (Brad's standing rule for design reviews).
- Say what was not tested.

## Binding decisions from Brad (launch list section 3, 6 Nov 2026)
- Keep "Untuned AI" and "Mapped with us".
- Free chat near the top on phones, not five screens down.
- "Larger AI projects" (not "Bigger"). Use "AI Clarity Roadmap".
- "Business assessment" must say it looks at the business, not at staff.
- No prices anywhere. Pricing page explains how quotes work.
- No reviews until real ones exist. No invented clients, results or quotes.
- Leave Grok out completely (logo and copy). Use the other four tools.
- Fonts: build two versions of the page, one in Clarity Engine brand fonts (`01_Brand_System/Current/fonts-local` and `FONT_DECISION.md`) and one in the fonts closest to the reference website. Same layout, only the type changes, so Brad compares type alone. Do not raise font licences (standing instruction).
- Hosting will be Cloudflare; domain www.clarityengine.co.nz is bought. Build plain HTML, CSS and vanilla JS so it deploys as static files. Do not deploy anything.
- Mockup folder only. No live site changes. No git push without Brad's go.

## Reuse from v11 (do not rebuild)
People picture, Brad's portrait, tool logos (minus Grok), the two emails (with the "finalising" fix), the rated builder workflow, base tokens where they fit the new SPEC. Take what worked from A (marked-up emails), B (documents as proof) and C (builder's day), but make one coherent page, not a mix of three.

## Model and helpers
Do the design yourself. Helpers (subagents) may do checks only, one at a time, after Gate 2. Record any helper use. Tell Brad "About N files, N minutes, helpers yes/no. Go?" before the final test run.

## Close-out
Checkpoint in `00_Governance/Sessions/Checkpoints/`, manifest and NEXT_SESSION updates, `FIND_IT.md` line, commit specific files only. End with Brad's decision: keep v12, or drop it and stay on v11. Do not promote either to the live site.

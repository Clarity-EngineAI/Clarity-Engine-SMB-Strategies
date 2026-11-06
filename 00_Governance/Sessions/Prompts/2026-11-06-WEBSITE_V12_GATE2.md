Website v12 Gate 2: resume Clarity Engine from 00_Governance/Sessions/Prompts/2026-11-06-WEBSITE_V12_GATE2.md.

Model: Claude Opus 5.5, high reasoning. Reason: full page build to a tight spec with screenshot checks.
Machine: Mac.
Task: CE-WEB-V12-LAST-ATTEMPT, Gate 2. Status: Gate 1 passed with Brad's edits. Written 6 November 2026.

## In plain words
The v12 hero (header, first screen, question band) is built and Brad has edited it. Now build the rest of the home page (Gate 2), stop for Brad, then Gate 3 checks. Brad wants this finished: keep moving, keep chat short.

## Read first, in order
1. `00_Governance/Sessions/Prompts/2026-11-06-WEBSITE_V12_LAST_ATTEMPT.md`: the method, gates and binding decisions. Still in force.
2. `01_Brand_System/Website_Mockup_v12/SPEC.md`: grid, type, colour budget, five layouts, Gate 2 section order.
3. `01_Brand_System/Website_Mockup_v12/COPY_CHANGES.md`: every word change so far, including Brad's (items 8 to 13).
4. `01_Brand_System/Website_Mockup_v12/index.html`, `site.css`, `site.js`: the built hero. Extend these; do not rebuild.
5. Words for the rest: `01_Brand_System/Website_Mockup_v11/shared/COPY.md`.

## Brad's decisions since Gate 1 (6 Nov 2026, chat)
- Hero title bolder: PP Frama Bold (loaded from `../Current/fonts-local/Frama/web/`). Brand lock says Regular only; Brad has not yet confirmed Bold as a brand change. Ask once at Gate 2 whether Bold also goes on the other big headings.
- Switch label "Their setup" is now "Clarity Engine".
- Example heading: "Same business, same question." then "AI can be automated to reply to email in your voice, manage your calendar, quotes, pricing enquiries, customer service and more. See the untuned AI versus Clarity Engine responses below."
- Copy to add (COPY_CHANGES item 13): "We start with you, your people, tools and the information to protect. Then we agree on your AI roadmap, how we'll measure success and provide you a quote." Brad said record it as copy to add. Recommended home: the "What happens first" lead or the How we work line; also the future tool pages. Older mockup folders stay unchanged.

## Gate 2 job
- About 9 sections, per SPEC.md "Section order". The two emails already sit in the hero, so there is no separate difference section.
- Use "Larger AI projects" and "AI Clarity Roadmap" (launch list 3.3). "Business assessment" must say it looks at the business, not at staff (3.4). No prices, no reviews, no Grok.
- Builder walkthrough uses the "Their day" / "Mapped with us" switch.
- Screenshots: the existing script `shoot.js` lives in the old session's scratchpad; recreate it (Playwright in a scratch folder, launched with `executablePath` set to `~/Library/Caches/ms-playwright/chromium-1248/.../Google Chrome for Testing`). Full page at 1440 and 375, look section by section.
- Stop for Brad: go, adjust or stop. Then Gate 3 per the main prompt.

## Not done or not tested
Safari, Firefox, Edge, real phones, keyboard, no-JS, reduced motion, impeccable audit/distill/polish/harden. Nothing pushed: four local commits on `claude/website-rethink-20261104` (6dbf96ca to 5e7dd42f). No git push without Brad's go.

## Close-out
Checkpoint, NEXT_SESSION and manifest updates, FIND_IT line, commit specific files. End with Brad's decision: keep v12 or drop it and stay on v11. Nothing goes live.

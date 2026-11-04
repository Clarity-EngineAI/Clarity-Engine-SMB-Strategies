# Website audit fixes (S334)

Task CE-S307-LOGOKIT-20261028-9d2c. 29 October 2026. Claude Sonnet 5.5. Authority: D-AUDITFIX-333-9d2c (Brad, chat). Site: `01_Brand_System/Website_v8_1_TypeUI_Working_Copy/`. Nothing published. Nothing uploaded to TypeUI. P3 items 9 to 14 not touched.

In plain words: items 1 to 8 are fixed. Every tap area is 44 px or more and all text is 12 px or more, on all 22 pages at 1280 and 375 px. Item 6 was reversed after Brad saw it (see table). Score is now 17 out of 20.

## What changed

| Item | Fix | Where |
|---|---|---|
| 1 Tap areas | Menu links, logo links, footer "Let's talk business.", cheat sheet jump links, pricing questions, home "Explore the setup" and "Or start with a free guide" now 44 px tall. Consent checkbox rows 44 px. | `style.css` (end block), `experience.css` (end block) |
| 2 Home labels | Every 10 and 11 px size set to 12 px (step numbers, chapter labels, book words, small labels). | `experience.css`, `home.css`, `style.css` |
| 3 One menu button | Home now says "Menu" like the other 21 pages (screen readers still hear "Open menu"). | `index.html`, `home.css` line 231 |
| 4 Small button | `.button.small` 46 px to 48 px. | `style.css` |
| 5 Notch | Kept at 24 px. Written down as the one exception in the kit and the TypeUI package. | `01_Brand_System/Current/LOGO_BRAND_KIT/KIT/README.md`; `.agents/skills/typeui-design-system/` `SKILL.md`, `checks.md`, `components/surfaces.md` |
| 6 One gold block | REVERSED at Brad's request (29 October 2026, chat): the "Quick Guide" book cover is gold again. Making it pale teal flattened the picture. Two gold blocks can show together on tall screens again; the rule needs another fix later. | `experience.css` |
| 7 Version label | Cheat sheets now read "Online field guide, October 2026". | 5 files in `resources/` |
| 8 Heavy images | `microsoft-365.png` 2446 px to 690 px wide. Home picture now has an 830 px copy (`assets/people-together-830.webp`, 27 KB) and keeps the 1660 px one for big screens. | `assets/`, `services.html`, `index.html` |

## Checks run (script in the session scratchpad, Chrome via Puppeteer)

- Tap areas and text size, 22 pages at 1280 px and 375 px: no link, button or form field under 44 px, no text under 12 px.
- One left over, by design: the "Privacy details" link on the contact page (16 px tall) sits inside a sentence next to its checkbox. The whole checkbox row is 44 px. Sentence links are normally exempt.
- Gold blocks (measured before item 6 was reversed): 22 pages at 1280 and 375 px wide, 800 and 1080 px tall, scrolled in 50 px steps. Never more than one gold block in view (only the home page has one; none elsewhere).
- Screenshots: home on a phone (menu button reads "Menu" and fits), a cheat sheet on desktop (new label).
- impeccable detector on source files and on six pages at both widths: no tap, text size, contrast or gold findings. Left: kicker labels, numbered labels, capitals, tight line spacing (P3 items 12 to 14), plus "cramped padding" (set aside as a false alarm in S333).

## New score: 17 out of 20 (Good)

| Area | Was | Now | Why |
|---|---|---|---|
| Accessibility | 3 | 4 | Tap areas and text sizes pass |
| Speed | 3 | 3 | Big images fixed; lazy loading still open (P3 item 9) |
| Phone and screen sizes | 3 | 4 | Tap areas pass at 375 px |
| Colours and tokens | 3 | 3 | Old colour names remain (P3 item 10) |
| Fit with the brand kit | 3 | 3 | Buttons, menu, gold and corners now match; label patterns remain (P3 items 12 to 14) |

Limits: scored by me with the impeccable rubric and detector, not a second reviewer. Not checked: 200% text size, keyboard walk-through, screen reader, real phone, other browsers. The new `/impeccable audit` was run as the detector plus the same measurements, not the full written report.

## Still waiting for Brad
- P3 items 9 to 14 (not approved).
- Copy suggestions in `F4_WEBSITE_REVIEW.md`.
- F4b cheat sheet PDFs (shelved). Note: the PDFs still carry "v0.2"; only the web pages were changed.

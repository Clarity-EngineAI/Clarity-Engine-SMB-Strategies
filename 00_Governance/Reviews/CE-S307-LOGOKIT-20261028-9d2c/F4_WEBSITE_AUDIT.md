# Website audit with impeccable (S333)

Task CE-S307-LOGOKIT-20261028-9d2c. 29 October 2026. Claude Opus 5.5. Report only: nothing on the site was changed.

In plain words: the site is in good shape (15 out of 20). Nothing blocks a visitor. The main fixes are small: some links are too small to tap easily, the home page step numbers are tiny, the two menu buttons do not match, and a few kit rules are not met yet.

Site checked: `01_Brand_System/Website_v8_1_TypeUI_Working_Copy/`, all 22 pages, at desktop (1280 px) and phone (375 px) width.

## Score

| # | Area | Score | Main finding |
|---|---|---|---|
| 1 | Accessibility | 3 | Desktop menu links are 38 to 41 px tall (kit rule 44 px) |
| 2 | Speed | 3 | One logo image is 10 times bigger than it shows |
| 3 | Phone and screen sizes | 3 | No sideways scroll on any page; some small tap areas |
| 4 | Colours and tokens | 3 | Colours come from one list; old colour names still in use |
| 5 | Fit with the brand kit | 3 | Two menu button styles; button and corner sizes off the kit |
| | **Total** | **15/20** | **Good** |

## Does it hang together?

Yes. Every page loads the kit fonts (PP Frama and PP Neue Montreal, both checked as loaded), the same header logo (`assets/brand/ce-lockup-black.svg`), one menu with Blog, and colours from the one list at the top of `style.css`. No page scrolls sideways at 375 px. No broken images. Every page has one main heading and a main area. Every form field has a label.

## Fix list (for Brad to approve)

Priority: P1 fix before going live, P2 fix in the next pass, P3 nice to have.

### P1
1. **Small tap areas.** Desktop menu links are 38 px tall on inner pages and 41 px on the home page. Footer "Let's talk business." is 26 px. Cheat sheet jump links ("First useful task", "Prompting" and so on) are 28 px. Pricing questions are 31 px. Home "Explore the setup" is 38 px and "Or start with a free guide" is 14 to 16 px. Kit rule: 44 px. Command: `/impeccable harden`.
2. **Home step numbers are tiny.** "01" to "04" are 11 px on desktop and 10 px on a phone. Kit rule since F6: 12 px or more. Command: `/impeccable polish`.

### P2
3. **Two different menu buttons.** Home shows an icon (☰) with a spoken label; the other 21 pages show the word "Menu". Pick one and use it everywhere. Command: `/impeccable distill`.
4. **Small buttons are 46 px tall.** `.button.small` in `style.css` sets 46 px; kit rule is 48 px. Command: `/impeccable polish`.
5. **Header notch corners are 24 px.** Kit corners are 4 px. This is a look choice, so it needs Brad's eye: keep the curved notch as the one exception, or square it to 4 px. Recommended: keep it and write it into the kit as the one exception, because the curve is what makes the header recognisable. Command: `/impeccable polish`.
6. **Two gold blocks can show together on the home page.** The "Quick Guide" cover and the closing gold section sit about 150 px apart. On an 800 px tall screen they just miss each other; on a taller screen both show at once, which breaks the one-gold-moment rule (D-GOLDMOMENT-330-9d2c). Command: `/impeccable distill`.
7. **Version label shown to readers.** All five cheat sheets show "Online field guide 01 / v0.2 10 October 2026" at the top. Project rule: no version or draft labels on reader pages. Suggest "Online field guide, October 2026". Command: `/impeccable clarify`.
8. **Heavy images.** `microsoft-365.png` is 2446 px wide but shows at 200 to 230 px. `people-together.webp` is 1660 px wide and shows at about 330 px on a phone with no smaller copy. Command: `/impeccable optimize`.

### P3
9. Images below the first screen do not wait to load (1 to 5 per page). Command: `/impeccable optimize`.
10. Old colour names (`--lime`, `--blue`, `--coral`) now hold kit colours. They work, but are confusing to anyone editing. Rename in one sweep. Command: `/impeccable polish`.
11. The arrow after "Explore the setup ↗" suggests a new window; it opens on the same site. Command: `/impeccable clarify`.
12. Long labels in capitals. Some top labels run 31 to 44 letters in capitals (about, privacy, cheat sheets, setup pages), which is slower to read. Keep capitals for short labels only. Command: `/impeccable typeset`.
13. Blog list titles that run to two lines are packed tight (line spacing 1.08). Give them a little more room. Command: `/impeccable typeset`.
14. Small capital labels above most headings, plus "01 / 02 / 03" labels on the services page. This is a common, generic web pattern and it repeats a lot. Keep it where it helps people find their way and remove it elsewhere. Command: `/impeccable distill`.

## Full scanner results (added after the install)

Brad approved the scanner's missing parts in chat. They are installed in the impeccable skill folder (`~/.claude/skills/impeccable/node_modules`), not in the project. The full scanner then ran on all 22 pages (desktop and 375 px) and on the source files.
- Agrees with item 2, and adds more: the home page labels "01 / Discover" to "04 / Use" and the words on the pictured books are also 10 px. The book words are part of a picture, so they are a lower priority than the step labels.
- New items 12, 13 and 14 above came from the scanner.
- False alarms, checked and set aside: "text touching the screen edge" (no paragraph on any page sits closer than 16 px to the edge at 375 or 1280 px); "cramped padding" on 6 coloured sections (text sits 20 to 52 px in from the section edge).

## Already known, not new
- Contact and guide forms are preview only (`config.js`: `enquiryMode: "preview"`). Sending is a later, separate decision.
- Copy suggestions in `F4_WEBSITE_REVIEW.md` are still waiting for Brad's picks.

## What works well
- One font pair and one colour list across all 22 pages.
- Skip link, clear focus ring (3 px), labelled menu toggle, labelled form fields.
- Movement turns off for people who ask their device for less motion.
- No sideways scroll at phone width on any page.
- Only one gold moment in the first screen on every page.

## How the four commands apply
- **audit:** this report.
- **distill:** items 3, 6 and 14 (one menu button, one gold block per screen, fewer small labels).
- **polish:** items 2, 4, 5 and 10 (sizes and names that drift from the kit).
- **harden:** item 1 (tap areas), then a check at 200% text size, which this audit did not run.

## How it was checked, and limits
- impeccable's automatic scanner first ran in reduced mode and found nothing; after Brad approved the install it ran in full mode (see above). A script also measured every page in the browser: tap sizes, text size, contrast, gold blocks, headings, labels, images, sideways scroll, fonts loaded. Screenshots taken of home, services, a cheat sheet, a blog post (desktop) and home, a cheat sheet, contact (phone).
- One false alarm: the script flagged the home step numbers as low contrast. They sit on the dark hero (`#D7F4F3` on `#051C1F`), which is fine; only their size is a problem.
- Not checked: 200% text size, keyboard-only walk-through, screen reader, real phone, other browsers, page speed scores.
- TypeUI: connected and signed in this session (0 requests used). Nothing uploaded.

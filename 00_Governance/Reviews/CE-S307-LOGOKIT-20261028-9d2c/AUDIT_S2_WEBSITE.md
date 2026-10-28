# Audit session 2: public website

In plain words: the website works and nothing is broken, but it does not yet use the new brand at all, and it still shows build notes, a form that sends nothing and a privacy page that is not a real policy, so it is not ready for the public.

Task CE-S307-LOGOKIT-20261028-9d2c, audit session 2 (S319), 29 October 2026. Claude Opus 5.5 (the prompt recommended Sonnet 5.5), no helper agents. Read-only: nothing in the website was changed. Status: findings only, nothing approved. Coverage: [AUDIT_LEDGER.md](AUDIT_LEDGER.md), rows 43 to 109.

**Done:** all 21 website pages measured by script at 375 and 1200 px; 11 pages looked at by eye on a phone and 6 on desktop; forms, phone menu, links and the missing-page case tried. **Next:** Claude runs session 3, the discovery form and other web applications. **Decision needed:** none to start. Brad decides which findings get fixed after session 7.

## Which site was audited

- Current site: `01_Brand_System/Website_v8_1_TypeUI_Working_Copy/`. Evidence: memory note "Website current state" and `01_Brand_System/CURRENT_DESIGN_GUIDE.md` line 15 ("his latest unfinished implementation reference").
- `PROJECT_MANIFEST.md` does not name this folder (searched for "v8_1", "TypeUI" and "Mockup_v3": no hits). Recorded as a gap, finding 2.20.
- `Website_Mockup_v3` is an older copy: the v8.1 folder has extra files the older one lacks (`AGENTS.md`, `.agents/`, `assets/fonts/`, new pictures), and the README in v8.1 calls itself version 8.1. Not audited.
- The v8.1 folder is not in git at all (`git ls-files` returns 0 files; `git status` shows it untracked). It has no backup in the repository.

## How it was checked, and the limits

- Measured: a script loaded every page in a frame at 375 and 1200 px and checked sideways scroll, tap target size, smallest text, contrast of every text run on a plain background, missing or broken pictures, headings, landmarks, em dashes, the current-page marker, and every internal link (fetched each one).
- Eye, phone (375 px): home, about, services, pricing (menu open and closed), contact (empty submit tried), guides, privacy, articles list, one article, one setup page, one cheat sheet. Eye, desktop (1200 px): home, pricing, services, contact, one setup page, one cheat sheet.
- The other four setup pages, four cheat sheets and two articles share a template with the one seen; they were measured and their text searched, not looked at by eye. Their ledger rows say so.
- Text search over every page for build labels, version numbers, placeholders, invented figures and "a" before a vowel.
- The impeccable detector ran in **reduced mode** again (HTML parser modules missing). It reported 3 hits, all the same pattern (finding 2.15). This is an undercount.
- Not checked: the home task cards and "Reveal what needs checking" button, and the services tool buttons (seen, not clicked); a real phone, Safari, Firefox, a screen reader, full keyboard tabbing, reduced motion by emulation (only the code rule was read), the five PDFs (session 4), the booking site, picture licences beyond the provenance files.

## Measured results that were clean

- No sideways scroll on any page at either width.
- No broken internal link (every local link fetched, none failed).
- No text run below 4.5 to 1 contrast on a plain background (text over photos was skipped by the script, see 2.17).
- Every picture has alt text; every page has one main heading, a main area, a menu and a footer; language set to NZ English; no em dashes.
- The phone menu shows the current page underlined (session 1's "menu hides the current page" fault is not present here).
- Search engines are told not to list the site (`robots.txt` and a noindex tag on every page). Correct while unpublished.

## Findings, most serious first

### 2.1 The website does not use the brand yet. Serious (known, needs its own scope)

- Where: `style.css` line 1 (`font-family:'DM Sans'`), line 2 (`--paper:#f9f6f0;--yellow:#ffd64e`), `home.css` and `services.css` lines 1 to 4 (Satoshi and Instrument Sans), purple, mint and pink panels on the home and services pages.
- What is wrong: three fonts that are not PP Frama or PP Neue Montreal; yellow `#ffd64e`, not Kōwhai `#FCBB20`; a beige page, which the colour rule bans ("Never hue 60 to 110"); purple `#cec8f4`, mint and pink that are not in the 12-colour set. The name "Clarity Engine" is typed in the site font, not the approved wordmark.
- Why it matters: anyone who sees the website and then a letter, slide or email will see two different businesses.
- Fix: one website restyle session using `01_Brand_System/Current/`, once Brad gives website scope (AGENTS.md: "Existing website application requires separate scope").

### 2.2 The brand records say the website "mostly already matches". It does not. Serious

- Where: `01_Brand_System/Current/CONSUMERS.md` line 10: "Mostly already matches. Supporting pages still use DM Sans (conflict 4)."
- What is wrong: the home page also uses non-brand fonts and every page uses non-brand colours (2.1). The record understates the work.
- Why it matters: a restyle planned from this line will be scoped far too small.
- Fix: correct line 10 to say fonts, colours, logo and wordmark all need changing.

### 2.3 Build notes and version labels on reader pages. Serious

AGENTS.md bans draft, test and review labels on reader pages. Found:
- Privacy page title "Privacy | Clarity Engine Website Review", heading label "WEBSITE REVIEW", "Privacy details for this review version" and a section "Before this goes live" (`privacy.html` lines 1, 2, 7).
- Articles list: "Three sample articles for this website concept" (`blog/index.html` line 2); each article card "Sample article"; each article "SAMPLE ARTICLE" and byline "blog content for review" (`blog/*.html` line 2).
- Cheat sheets: "V0.2 10 OCTOBER 2026" in the heading and footer "online v0.3 Review. The downloadable PDF remains v0.1 ... Confirm suitability before client use." (`resources/*-cheat-sheet.html` lines 2 and 10). The heading says v0.2 and the footer says v0.3: they also disagree.
- "PDFs are preserved from an earlier review version. They use an older visual design and have a separate correction review pending." on guides, every setup page and every cheat sheet (`guides.html` line 11, `setups/*.html` line 12, `resources/*.html` line 9).
- Fix: move these to the README and the background records; keep only true reader messages (for example, that email delivery is not available yet).

### 2.4 The contact form asks for everything, then sends nothing. Serious

- Where: `contact.html`, handler in `site.js` (the "submit" listener): "Your enquiry has not been sent or saved. Please use the booking link to get in touch."
- What is wrong: a visitor fills in five fields and ticks consent before learning it was for nothing. The page has no email address or phone number anywhere, so the booking link is the only way to reach Brad.
- Why it matters: a business owner who does not want a video call has no way to make contact.
- Fix: until delivery is set up, replace the form with a plain email address (or hide it) and say so before the visitor starts typing.

### 2.5 "Email option" offered five times leads to a form that cannot email. Moderate

- Where: `guides.html`, one "Email option" link per guide, leading to the "Guide by email" form, which says "Email delivery is currently unavailable" and "This form does not send or save your email."
- Fix: remove the five links and the form until email works, or label the links honestly.

### 2.6 The privacy page is not a privacy policy. Serious before going live

- Where: `privacy.html`.
- What is wrong: no privacy contact, no mention of the Privacy Act 2020, no retention period, and the page itself says these "still need to be confirmed".
- Fix: write the real policy once the enquiry recipient, delivery service and retention period are decided. This is a go-live blocker, not a design fix.

### 2.7 Grammar mistakes repeated across pages. Moderate

- "Use a example first." on all five setup pages (`setups/*.html` line 8).
- "Try a example" (`guides.html` line 2).
- "a enquiry" on the ChatGPT cheat sheet (lines 4 and 8) and in the first article ("Practise a enquiry", `blog/ai-setup-auckland.html` line 8).
- Fix: "an example", "an enquiry". Check the PDFs in session 4 for the same.

### 2.8 Empty label "WORKED EXAMPLE /" in all three articles. Minor

- Where: `blog/*.html` line 8: the label ends in a slash with nothing after it.
- Fix: drop the slash or finish the label.

### 2.9 The menu changes between the home page and every other page. Moderate

- Home menu: Services, About, Free guides, Pricing, Let's talk (no Articles, no Contact) and an icon button. Every other page: Services, Pricing, Free guides, Articles, About, Contact, Let's talk, and a word button "Menu".
- The home footer has Contact, Articles and Privacy; every other footer has only "Let's talk business." and Privacy, plus a tagline the home footer lacks.
- Why it matters: links move or vanish as you go from the home page to any other page.
- Fix: one menu and one footer for every page.

### 2.10 "Articles" in the menu, "Field notes" on the page. Minor

- The menu says Articles; the page heading and back links say "Field notes" and "All field notes". Pick one name.
- The articles list also skips a heading level (measured), which confuses screen readers.

### 2.11 Phone menu: links too small and the page shows through. Moderate

- At 375 px with the menu open, the links are 37 px tall (target 44 px) and sit in the small header notch while the page heading shows at the left edge behind them.
- Fix: a full-width menu panel with 44 px rows.

### 2.12 Pricing rows run together. Moderate

- Where: `pricing.html`, "01 / Initial setup" to "03 / Other costs", style `.price-rows` in `style.css` line 10.
- What is wrong: at both widths each row's last line ("Fixed quote after discovery") touches the next row's label ("02 / ONGOING SUPPORT") with no space. The heading "The right starting point for your team." also sits directly on its paragraph.
- Fix: space between rows and under headings.

### 2.13 The pricing page has no prices. Minor (content choice)

- Every row says the quote decides. That is honest, and no figure should be invented. A reader may still feel misled by a "Pricing" menu link. Consider renaming it "How quotes work", or adding a starting figure once Brad sets one.

### 2.14 Tap targets under 24 px. Moderate

Measured at 375 px:
- Footer "Privacy" link 21 px tall (every page except the cheat sheets).
- "All field notes" and "All AI setups" back links 18 px (articles and setup pages).
- Guide links ("Read the guide", "Download 2-page PDF", "Email option") 22 px, fifteen of them on `guides.html`.
- Consent tick boxes 18 x 18 px (contact and guides).
- "Or start with a free guide" 14 px tall (home).
- Fix: give these links padding to 44 px; enlarge the tick box hit area.

### 2.15 Thick coloured side borders on cards. Minor

- Detector hits: `experience.css` lines 32 and 44 (`border-left:4px solid var(--purple)`, `border-left:3px solid #75a27d`), `services.css` line 20 (`border-left:5px solid #cec8f4`). Seen on the home "customer reply" card and the services business brief.
- Why it matters: a common template look that makes the site feel generic.
- Fix: decide in the restyle (2.1).

### 2.16 The logo is a large picture shrunk to 25 to 32 px. Moderate

- Where: every page header, `<img class="brand-mark" src="assets/clarity-engine-logomark.png" width="1987" height="2048">`.
- What is wrong: this is the same cause of blur the logo audit found (REVIEW.md: blur comes from shrinking the 1987 px PNG). The kit has a sharp vector mark.
- Fix: use the master SVG from `01_Brand_System/Current/` in the restyle.

### 2.17 Small text and text over photos. Minor

- Smallest text 10 px (home step labels "01 / Discover" at 375 px); several labels 11 to 12 px.
- Text over the home photos ("People lead. AI helps.", "AI can help with the work. You bring the judgement.") was not measured by the script because it sits on a picture; by eye it reads, but it has not been measured.

### 2.18 Placeholders shown to readers. Minor

- Cheat sheets: "Replace {{business.name}} with your business name" (`resources/*.html` line 4). Curly-brace codes are a build convention; a business owner will not know what they are.
- Fix: "[your business name]", matching the square brackets used in the same sentence.

### 2.19 Missing pages and details. Moderate

- No 404 page: a wrong address shows the server's raw "Error response" page (tried `missing-page.html`).
- About page has no picture of Brad and nothing about his background, only "Start with Brad Friis".
- Articles have no date and no author name.
- Fix: add a branded 404, a short bio and photo, and dates and author on articles.

### 2.20 The current website is not in the project records or in git. Moderate (records, not design)

- `PROJECT_MANIFEST.md` never names `Website_v8_1_TypeUI_Working_Copy` (search for "v8_1" and "TypeUI": no hits).
- The folder is untracked in git, so it has no backup in the repository.
- Fix: add it to the manifest and decide with Brad whether to save it under the routine saving policy.

### 2.21 Twelve pictures in the folder are not used by any page. Minor

- Searched every page, style and script: `business-work.webp`, `create-brief.svg`, `discover-work.svg`, `hero-collage.svg`, `hero-collage-mobile.svg`, `icon-create.svg`, `icon-discover.svg`, `icon-launch.svg`, `icon-test.svg`, `launch-pack.svg`, `team-learning.webp`, `test-together.svg`.
- Why it matters: a later session may reuse one by mistake, or publish files nobody checked.
- Fix: move them to an archive folder in the restyle.

## Fixes from session 1 checked on the website

- Phone menu hiding the current page (1.1): not present on the website; current page underlined.
- Fixed-width frames: none; no sideways scroll at 375 px.
- Build notes and file names in reader text: present, finding 2.3.
- Tap targets under 24 px: present, finding 2.14.
- Footer sender details on forms: no email or address anywhere, finding 2.4.
- Invented numbers: none found. The setup page says "These are starting points to discuss, not promised features or measured client results."

## Counts, session 2

- Listed: 67 (rows 43 to 109)
- Looked at: 58
- With findings: 46
- Not checked: 9 (five PDFs, left for session 4; the two page scripts for the home task cards and the services tool buttons, not clicked; the website favicon; reduced motion by emulation). Each row says what would make it possible.
- Detector: reduced mode, so an undercount.

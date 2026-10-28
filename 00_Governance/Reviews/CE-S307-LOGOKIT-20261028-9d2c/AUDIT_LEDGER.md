# Audit ledger (session 1: kit web pages)

In plain words: this list shows every kit web page, how it was checked and the result. Session 1 rows only; later sessions add their own rows below.

Built 29 October 2026 (S318 audit session 1) by listing folders with `ls`, not from memory. Layout: `KIT/` has 10 pages (cover plus chapters 01, 03 to 10), `KIT/examples/` has 13 example pages plus the signature preview and the email newsletter page, and the logo chapter sits one folder up.

Check methods: E375 = by eye in the built-in browser at 375 px; E1200 = by eye at 1200 px; M = measured by script in the page (overflow, tap targets, text size, images, console); D = impeccable detector (ran in DEGRADED mode: HTML parser modules missing, regex fallback, so it undercounts).

| # | Medium | Path (under `01_Brand_System/Current/LOGO_BRAND_KIT/`) | How checked | Result |
|---|---|---|---|---|
| 1 | Kit web page | `KIT/index.html` | E375 + E1200 + M + D | finding 1.16 |
| 2 | Kit web page | `KIT/01-idea.html` | E375 + E1200 + M + D | clean |
| 3 | Kit web page | `KIT/03-colour.html` | E375 + E1200 + M + D | findings 1.12, 1.13 |
| 4 | Kit web page | `KIT/04-type.html` | E375 + E1200 + M + D | finding 1.11 |
| 5 | Kit web page | `KIT/05-layout.html` | E375 + E1200 + M + D | finding 1.15 |
| 6 | Kit web page | `KIT/06-buttons.html` | E375 + E1200 + M + D | clean (shared 1.8) |
| 7 | Kit web page | `KIT/07-applications.html` | E375 + E1200 + M + D | findings 1.3, 1.8, 1.14 |
| 8 | Kit web page | `KIT/08-examples.html` | E375 + E1200 + M + D | clean (thumbnails small at 375 px, see 1.8 for shared links) |
| 9 | Kit web page | `KIT/09-icons.html` | E375 + E1200 + M + D | finding 1.3 |
| 10 | Kit web page | `KIT/10-movement.html` | E375 + E1200 + M + D | findings 1.5, 1.6, 1.9, 1.10 |
| 11 | Kit web page | `LOGO_CHAPTER.html` | E375 + E1200 + M + D | finding 1.3 (approved file, held); Arial line 134 is the deliberate do-not example |
| 12 | Kit web page | `KIT/examples/business-card.html` | E375 + E1200 + M + D | finding 1.15 |
| 13 | Kit web page | `KIT/examples/cheat-sheet.html` | E375 + E1200 + M + D | findings 1.2, 1.3 |
| 14 | Kit web page | `KIT/examples/colour-in-use.html` | E375 + E1200 + M + D | clean (links 26 px tall: 1.8) |
| 15 | Kit web page | `KIT/examples/flyer.html` | E375 + E1200 + M + D | finding 1.2 |
| 16 | Kit web page | `KIT/examples/form.html` | E375 + E1200 + M + D | clean |
| 17 | Kit web page | `KIT/examples/letter.html` | E375 + E1200 + M + D | findings 1.2, 1.3 |
| 18 | Kit web page | `KIT/examples/newsletter.html` | E375 + E1200 + M + D | findings 1.3, 1.4 |
| 19 | Kit web page | `KIT/examples/setup-plan.html` | E375 + E1200 + M + D | findings 1.2, 1.3 |
| 20 | Kit web page | `KIT/examples/signature.html` | E375 + E1200 + M + D | findings 1.2, 1.3 |
| 21 | Kit web page | `KIT/examples/signature-preview.html` | E375 + E1200 + M | finding 1.16 (test frame, fields shown, no real details) |
| 22 | Kit web page | `KIT/examples/slides.html` | E375 + E1200 + M + D | findings 1.2, 1.15 |
| 23 | Kit web page | `KIT/examples/social.html` | E375 + E1200 + M + D | findings 1.2, 1.3, 1.15 |
| 24 | Kit web page | `KIT/examples/video-background.html` | E375 + E1200 + M + D | finding 1.2 |
| 25 | Kit web page | `KIT/examples/website.html` | E375 + E1200 + M + D | findings 1.3, 1.10 |
| 26 | Kit web page | `KIT/examples/email/newsletter.html` | E375 + E1200 + M | finding 1.7 |
| 27 | Example preview picture | `KIT/examples/thumbs/business-card.jpg` | seen in context on 08-examples.html at 375 + 1200; file not opened full size | clean (right example, none broken) |
| 28 | Example preview picture | `KIT/examples/thumbs/cheat-sheet.jpg` | seen in context on 08-examples.html at 375 + 1200; file not opened full size | clean (right example, none broken) |
| 29 | Example preview picture | `KIT/examples/thumbs/colour-in-use.jpg` | seen in context on 08-examples.html at 375 + 1200; file not opened full size | clean (right example, none broken) |
| 30 | Example preview picture | `KIT/examples/thumbs/flyer.jpg` | seen in context on 08-examples.html at 375 + 1200; file not opened full size | clean (right example, none broken) |
| 31 | Example preview picture | `KIT/examples/thumbs/form.jpg` | seen in context on 08-examples.html at 375 + 1200; file not opened full size | clean (right example, none broken) |
| 32 | Example preview picture | `KIT/examples/thumbs/letter.jpg` | seen in context on 08-examples.html at 375 + 1200; file not opened full size | clean (right example, none broken) |
| 33 | Example preview picture | `KIT/examples/thumbs/newsletter.jpg` | seen in context on 08-examples.html at 375 + 1200; file not opened full size | clean (right example, none broken) |
| 34 | Example preview picture | `KIT/examples/thumbs/setup-plan.jpg` | seen in context on 08-examples.html at 375 + 1200; file not opened full size | clean (right example, none broken) |
| 35 | Example preview picture | `KIT/examples/thumbs/signature.jpg` | seen in context on 08-examples.html at 375 + 1200; file not opened full size | clean (right example, none broken) |
| 36 | Example preview picture | `KIT/examples/thumbs/slides.jpg` | seen in context on 08-examples.html at 375 + 1200; file not opened full size | clean (right example, none broken) |
| 37 | Example preview picture | `KIT/examples/thumbs/social.jpg` | seen in context on 08-examples.html at 375 + 1200; file not opened full size | clean (right example, none broken) |
| 38 | Example preview picture | `KIT/examples/thumbs/video-background.jpg` | seen in context on 08-examples.html at 375 + 1200; file not opened full size | clean (right example, none broken) |
| 39 | Example preview picture | `KIT/examples/thumbs/website.jpg` | seen in context on 08-examples.html at 375 + 1200; file not opened full size | clean (right example, none broken) |
| 40 | Shared stylesheet | `KIT/kit.css` | source read (lines 49, 51, 73, 75, 160) + effect seen on every page | findings 1.1, 1.8, 1.10 |
| 41 | Shared stylesheet | `KIT/examples/ex.css` | effect seen on 8 example pages (scaled boxes); source not read in full | finding 1.2 |
| 42 | Shared script | `KIT/motion.js` | not possible: script not read; fade and rise it drives seen working on page 10 | not checked. To make possible: read motion.js and test with reduced motion emulated (DevTools tool would not connect this session) |

## Counts, session 1

- Listed: 42
- Looked at: 41 (26 pages by eye at 375 and 1200 px and measured; 13 thumbnails in context; 2 stylesheets)
- With findings: 23 (see `AUDIT_S1_KIT_PAGES.md`, findings 1.1 to 1.16)
- Not checked: 1 (`KIT/motion.js`, reason and what would make it possible are in its row)
- Detector: ran in reduced mode, so an undercount.

## Later sessions

Sessions 2 to 7 add their rows below this line before they start looking.

## Session 2 rows: public website (S319, 29 October 2026)

Built by `find` over `01_Brand_System/Website_v8_1_TypeUI_Working_Copy/` (96 files). Font files and the `.agents/` TypeUI skill notes are build tools, not reader-facing, so they are listed as one row each. Check methods as above.

| # | Medium | Path (under `01_Brand_System/Website_v8_1_TypeUI_Working_Copy/`) | How checked | Result |
|---|---|---|---|---|
| 43 | Website page | `about.html` | E375 + M + D | findings 2.9, 2.14, 2.19 |
| 44 | Website page | `blog/ai-setup-auckland.html` | E375 + M + D | findings 2.3, 2.7, 2.8, 2.14, 2.19 |
| 45 | Website page | `blog/better-ai-business-results.html` | M + D + text search; template seen on its ChatGPT twin, not by eye | findings 2.3, 2.8, 2.14, 2.19 |
| 46 | Website page | `blog/index.html` | E375 + M + D | findings 2.3, 2.10 |
| 47 | Website page | `blog/which-ai-for-small-business.html` | M + D + text search; template seen on its ChatGPT twin, not by eye | findings 2.3, 2.8, 2.14, 2.19 |
| 48 | Website page | `contact.html` | E375 + E1200 + M + D + empty submit tried | findings 2.4, 2.14 |
| 49 | Website page | `guides.html` | E375 + M + D | findings 2.3, 2.5, 2.7, 2.14 |
| 50 | Website page | `index.html` | E375 + E1200 + M + D + home task cards seen, not clicked | findings 2.1, 2.9, 2.14, 2.15, 2.16, 2.17 |
| 51 | Website page | `pricing.html` | E375 + E1200 + M + D + phone menu opened | findings 2.11, 2.12, 2.13 |
| 52 | Website page | `privacy.html` | E375 + M + D | findings 2.3, 2.6 |
| 53 | Website page | `resources/chatgpt-cheat-sheet.html` | E375 + E1200 + M + D | findings 2.3, 2.7, 2.18 |
| 54 | Website page | `resources/claude-cheat-sheet.html` | M + D + text search; template seen on its ChatGPT twin, not by eye | findings 2.3, 2.18 |
| 55 | Website page | `resources/copilot-cheat-sheet.html` | M + D + text search; template seen on its ChatGPT twin, not by eye | findings 2.3, 2.18 |
| 56 | Website page | `resources/gemini-cheat-sheet.html` | M + D + text search; template seen on its ChatGPT twin, not by eye | findings 2.3, 2.18 |
| 57 | Website page | `resources/grok-cheat-sheet.html` | M + D + text search; template seen on its ChatGPT twin, not by eye | findings 2.3, 2.18 |
| 58 | Website page | `services.html` | E375 + E1200 + M + D | findings 2.1, 2.15 |
| 59 | Website page | `setups/chatgpt.html` | E375 + E1200 + M + D | findings 2.3, 2.7, 2.14 |
| 60 | Website page | `setups/claude.html` | M + D + text search; template seen on its ChatGPT twin, not by eye | findings 2.3, 2.7, 2.14 |
| 61 | Website page | `setups/copilot.html` | M + D + text search; template seen on its ChatGPT twin, not by eye | findings 2.3, 2.7, 2.14 |
| 62 | Website page | `setups/gemini.html` | M + D + text search; template seen on its ChatGPT twin, not by eye | findings 2.3, 2.7, 2.14 |
| 63 | Website page | `setups/grok.html` | M + D + text search; template seen on its ChatGPT twin, not by eye | findings 2.3, 2.7, 2.14 |
| 64 | Website style or script | `config.js` | source read | clean (no secrets; booking link only) |
| 65 | Website style or script | `experience.css` | detector + source lines 32, 44 | finding 2.15 |
| 66 | Website style or script | `experience.js` | not possible this session: not read, home task buttons and "Reveal what needs checking" not clicked | not checked. To make possible: click each control at 375 and 1200 px |
| 67 | Website style or script | `home.css` | source read (font rules) | finding 2.1 |
| 68 | Website style or script | `resources/resources.css` | effect seen on two cheat sheets; source not read | clean |
| 69 | Website style or script | `services.css` | detector + source lines 1 to 4, 20 | findings 2.1, 2.15 |
| 70 | Website style or script | `services.js` | not possible this session: not read, tool buttons (Microsoft 365, Google Workspace, Other apps) not clicked | not checked. To make possible: click each button at 375 and 1200 px |
| 71 | Website style or script | `site.js` | source read (menu, booking, both forms) | findings 2.4, 2.5, 2.11 |
| 72 | Website style or script | `style.css` | source read (lines 1, 2, 10, 14, 16) | findings 2.1, 2.12 |
| 73 | Download (PDF) | `downloads/clarity-engine-chatgpt-cheat-sheet.pdf` | link fetched (file present); content deferred to session 4 | not checked here: session 4 (print and office documents) |
| 74 | Download (PDF) | `downloads/clarity-engine-claude-cheat-sheet.pdf` | link fetched (file present); content deferred to session 4 | not checked here: session 4 (print and office documents) |
| 75 | Download (PDF) | `downloads/clarity-engine-copilot-cheat-sheet.pdf` | link fetched (file present); content deferred to session 4 | not checked here: session 4 (print and office documents) |
| 76 | Download (PDF) | `downloads/clarity-engine-gemini-cheat-sheet.pdf` | link fetched (file present); content deferred to session 4 | not checked here: session 4 (print and office documents) |
| 77 | Download (PDF) | `downloads/clarity-engine-grok-cheat-sheet.pdf` | link fetched (file present); content deferred to session 4 | not checked here: session 4 (print and office documents) |
| 78 | Website picture | `assets/business-work.webp` | searched every page, style and script: not used | finding 2.21 (unused) |
| 79 | Website picture | `assets/chatgpt.webp` | seen in context on guides, ChatGPT setup | clean |
| 80 | Website picture | `assets/clarity-engine-logomark.png` | seen in every header | finding 2.16 |
| 81 | Website picture | `assets/claude.png` | seen in context on guides, Claude setup | clean |
| 82 | Website picture | `assets/copilot.svg` | seen in context on guides, Copilot setup | clean |
| 83 | Website picture | `assets/create-brief.svg` | searched every page, style and script: not used | finding 2.21 (unused) |
| 84 | Website picture | `assets/discover-work.svg` | searched every page, style and script: not used | finding 2.21 (unused) |
| 85 | Website picture | `assets/favicon.svg` | not possible: browser tab icon not looked at | not checked. To make possible: open the file at 16 and 32 px (session 6 covers the brand favicon) |
| 86 | Website picture | `assets/gemini.png` | seen in context on guides, Gemini setup | clean |
| 87 | Website picture | `assets/google-workspace.svg` | seen in context on services | clean |
| 88 | Website picture | `assets/grok.svg` | seen in context on guides, Grok setup | clean |
| 89 | Website picture | `assets/hero-collage-mobile.svg` | searched every page, style and script: not used | finding 2.21 (unused) |
| 90 | Website picture | `assets/hero-collage.svg` | searched every page, style and script: not used | finding 2.21 (unused) |
| 91 | Website picture | `assets/icon-create.svg` | searched every page, style and script: not used | finding 2.21 (unused) |
| 92 | Website picture | `assets/icon-discover.svg` | searched every page, style and script: not used | finding 2.21 (unused) |
| 93 | Website picture | `assets/icon-launch.svg` | searched every page, style and script: not used | finding 2.21 (unused) |
| 94 | Website picture | `assets/icon-sun.svg` | seen in context on home | clean |
| 95 | Website picture | `assets/icon-test.svg` | searched every page, style and script: not used | finding 2.21 (unused) |
| 96 | Website picture | `assets/launch-pack.svg` | searched every page, style and script: not used | finding 2.21 (unused) |
| 97 | Website picture | `assets/microsoft-365.png` | seen in context on services | clean |
| 98 | Website picture | `assets/people-checking.webp` | seen in context on home | finding 2.17 (text over photo not measured) |
| 99 | Website picture | `assets/people-together.webp` | seen in context on home, services | finding 2.17 (text over photo not measured) |
| 100 | Website picture | `assets/team-learning.webp` | searched every page, style and script: not used | finding 2.21 (unused) |
| 101 | Website picture | `assets/test-together.svg` | searched every page, style and script: not used | finding 2.21 (unused) |
| 102 | Website file | `robots.txt` | source read | clean (blocks search engines while unpublished) |
| 103 | Website fonts | `assets/fonts/` and `assets/*OFL.txt` | listed; licence files present | finding 2.1 (not brand fonts) |
| 104 | Build notes (not reader-facing) | `README.md`, `AGENTS.md`, `TYPEUI_SETUP.md`, `.agents/` | README read; others not reader-facing, not read | clean for readers (README is a build note, correctly kept off pages) |
| 105 | Expected page | `404 page` | wrong address tried | finding 2.19 (missing) |
| 106 | State | `Contact form: empty, error, sent` | empty submit tried; handler read | findings 2.4, 2.5 (errors are browser bubbles only) |
| 107 | State | `Phone menu open and closed, current page` | opened at 375 px, link sizes measured | finding 2.11 (current page shown, clean) |
| 108 | State | `Keyboard route and focus` | focus style read (style.css line 3, 3 px outline); skip link present; full tab route not walked | finding 2.14 only; tab route not walked |
| 109 | State | `Reduced motion` | not possible: no emulation; code rule read (style.css line 16 turns off all motion) | not checked. To make possible: Chrome DevTools emulation or the Mac Reduce motion setting |

## Counts, session 2

- Listed: 67 (rows 43 to 109)
- Looked at: 58
- With findings: 46 (see `AUDIT_S2_WEBSITE.md`, findings 2.1 to 2.21)
- Not checked: 9 (five PDFs left for session 4, `experience.js`, `services.js`, website favicon, reduced motion; each row says what would make it possible)
- Detector: ran in reduced mode, so an undercount.

## Session 3 rows: discovery form and web apps (S320, 29 October 2026)

Built from `ls` of `02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/web/`, the `sections` list in `web/app.js` lines 4 to 19 (14 sections), and a `find` for HTML files with scripts or inputs under `02_*` to `11_*`. Current form confirmed as the CE-S137 local build: it is the only copy named in `11_Training_and_Adoption/User_Guide/discovery-form.md` (line 10) and in the S303 manifest entries. The other copies are not named in the manifest or the user guide. Paths under `CE-S137/` mean `02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/`. Results filled in as checked.

| # | Medium | Path or screen | How checked | Result |
|---|---|---|---|---|
| 110 | Form page | `CE-S137/START_HERE.html` (getting started) | source read; seen styled at 375 px via the wrong-link page | findings 3.3, 3.14 |
| 111 | Form shell | `CE-S137/web/index.html`, Brad's view on opening | E375 + E1200 + M | findings 3.1, 3.8 |
| 112 | Form section 01 | Before we begin (`agreement`) | E375 + M; errors and accept clicked | findings 3.6, 3.7, 3.8 |
| 113 | Form section 02 | Your business | E375 + E1200 + M; answers typed, saved, reloaded | findings 3.4, 3.5, 3.8 |
| 114 | Form section 03 | Experience with AI | E375 + M | finding 3.12 |
| 115 | Form section 04 | People and responsibilities | M at 375 | clean |
| 116 | Form section 05 | Tools and materials | M at 375 | clean |
| 117 | Form section 06 | Information and setup | M at 375 | clean |
| 118 | Form section 07 | How the work happens | M at 375 | clean |
| 119 | Form section 08 | Useful exceptions | M at 375 | clean |
| 120 | Form section 09 | Work to improve | M at 375 | clean |
| 121 | Form section 10 | Summary and next step | M at 375; output buttons clicked | findings 3.2, 3.9 |
| 122 | Form section 11 | Full questionnaire | M at 375 (302 fields, collapsed) | clean |
| 123 | Form section 12 | Your workflow diagrams (owner only) | not possible: owner had no downloads enabled | not checked. To make possible: enable downloads on an owner view |
| 124 | Form section 13 | Instruction setup (Brad only) | M at 375 (locked until outputs ready) | clean |
| 125 | Form section 14 | Assigned sections (Brad only) | M at 375; owner view created | finding 3.14 |
| 126 | Form view | Owner (client) view through an access link | E375; agreement, questions and finish clicked | findings 3.4, 3.5, 3.11 |
| 127 | Form state | Errors: answers to check, save failure, conflict | clicked empty terms, outputs with limits | findings 3.7, 3.9 |
| 128 | Form state | Empty: brand new blank record | blank record opened | finding 3.6 (locked sections explained clearly) |
| 129 | Form state | "I don't know yet" answers | both kinds tried, saved, reloaded | finding 3.5 |
| 130 | Form state | Save and resume (reload, reopen) | saved, reloaded, section jump with unsaved typing | finding 3.10 |
| 131 | Form state | Long and very short answers | 5,600 characters and one letter saved and reloaded | clean |
| 132 | Form state | Keyboard route and focus | 22 Tab presses, focus style read | finding 3.5 (extra stop per question) |
| 133 | Form state | JavaScript off | source read only; no way to turn JavaScript off in the pane | finding 3.13 (not seen) |
| 134 | Form state | Reduced motion | not possible: Chrome DevTools not connected; CSS read (line 116, 0 animations) | not checked. To make possible: connect Chrome remote debugging or use the Mac Reduce motion setting |
| 135 | Form state | Answer history and restore dialog | "Show saved versions" clicked, no dialog in 1.2 s | not checked. To make possible: recheck with a longer wait |
| 136 | Form output | Report and downloads (PDF, diagrams) | Report PDF and HTML fetched; diagrams and recovery copy not clicked | finding 3.2; diagrams not checked (saves files, needs Brad yes) |
| 137 | Form state | Withdrawn or wrong access link | wrong link opened at 375 px | finding 3.3 |
| 138 | Form file | `CE-S137/web/reopen.js` | source read; port 8773 matches launch.py line 137 | clean |
| 139 | Form file | `CE-S137/web/style.css` (brand applied?) | source read | findings 3.1, 3.16 |
| 140 | Form picture | `CE-S137/web/assets/clarity-engine-logo.png` | measured: 1987 px shown at 32 px | finding 3.1 |
| 141 | Detector | impeccable detector over `CE-S137/web/` | ran, reduced mode (5 results) | finding 3.16 (undercount) |
| 142 | Older form | `02_Discovery/Client-facing/Owner_Discovery/START_HERE.html` | listed only; not named as current in manifest or user guide | not checked. To make possible: Brad confirms whether it is still used |
| 143 | Older form | `02_Discovery/Client-facing/Full_Discovery/START_HERE.html` | listed only; not named as current in manifest or user guide | not checked. To make possible: Brad confirms whether it is still used |
| 144 | Older form | `02_Discovery/Client-facing/Staff_Discovery/START_HERE.html` | listed only; not named as current in manifest or user guide | not checked. To make possible: Brad confirms whether it is still used |
| 145 | Older form | `02_Discovery/Client-facing/Interview_Test/` (3 HTML files) | listed only; not named as current in manifest or user guide | not checked. To make possible: Brad confirms whether it is still used |
| 146 | Other web app | `08_Workflows_and_Prompts/Discovery_Pack_Tool/` | listed only; not named as current in manifest or user guide | not checked. To make possible: Brad confirms whether it is still used |
| 147 | Older copies | 18 HTML forms in `02_Discovery/Review/CE-S10x/S112/` and `Internal/*/Trials/` | listed only; not named as current in manifest or user guide | not checked. To make possible: Brad confirms whether it is still used |

## Counts, session 3

- Listed: 38 (rows 110 to 147)
- Looked at: 29
- With findings: 19 (see `AUDIT_S3_FORM.md`, findings 3.1 to 3.16)
- Not checked: 9 (owner downloads section, reduced motion, answer history, older forms rows 142 to 145, the pack tool row 146, the older copies row 147). Row 136 has a finding and also leaves the diagram downloads not checked.
- Clean: 10
- Detector: ran in reduced mode, so an undercount.

## Session 4 rows (print and office documents)

Paths under `01_Brand_System/Current/LOGO_BRAND_KIT/` unless shown in full. Website is `01_Brand_System/Website_v8_1_TypeUI_Working_Copy/`.

| # | Medium | Path | How checked | Result |
|---|---|---|---|---|
| 148 | Word file | `TEMPLATES/clarity-engine-setup-plan.docx` | opened in Word for Mac, saved as PDF, 5 pages looked at; fonts and XML read | findings 4.3, 4.4, 4.8, 4.9, 4.10, 4.11 |
| 149 | Word file | `TEMPLATES/clarity-engine-letter.docx` | opened in Word for Mac, saved as PDF, 1 page looked at; fonts and XML read | findings 4.4, 4.9 (otherwise clean) |
| 150 | Word file | `TEMPLATES/clarity-engine-cheat-sheet.docx` | opened in Word for Mac, saved as PDF, 1 page looked at; fonts and XML read | findings 4.4, 4.9 (otherwise clean) |
| 151 | PowerPoint file | `TEMPLATES/clarity-engine-slides.pptx` (all nine layouts) | opened in PowerPoint for Mac, saved as PDF, 9 slides looked at; fonts, sizes, layouts and descriptions read | findings 4.4, 4.5, 4.6, 4.7, 4.12, 4.13 |
| 152 | Build script | `TEMPLATES/build_word.js` | source read (colours, sections, field names) | findings 4.3, 4.8, 4.11 (source of) |
| 153 | Build script | `TEMPLATES/build_slides.js` | source read (photo note, fonts) | findings 4.5, 4.6 (source of) |
| 154 | PDF download | website `downloads/clarity-engine-chatgpt-cheat-sheet.pdf` (row 73) | fonts read, text read, 2 pages looked at | finding 4.2 (also "a enquiry") |
| 155 | PDF download | website `downloads/clarity-engine-claude-cheat-sheet.pdf` (row 74) | fonts read, text read, 2 pages looked at | finding 4.2 |
| 156 | PDF download | website `downloads/clarity-engine-copilot-cheat-sheet.pdf` (row 75) | fonts read, text read, 2 pages looked at | finding 4.2 |
| 157 | PDF download | website `downloads/clarity-engine-gemini-cheat-sheet.pdf` (row 76) | fonts read, text read, 2 pages looked at | finding 4.2 |
| 158 | PDF download | website `downloads/clarity-engine-grok-cheat-sheet.pdf` (row 77) | fonts read, text read, 2 pages looked at | finding 4.2 |
| 159 | Form PDF | `02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/Tests/exports/Clarity-Engine-discovery-r7.pdf` (finding 3.2) | fonts read, text read, pages 1 to 3 looked at, pages 12 and 13 read | finding 4.14 (adds to 3.2) |
| 160 | Form PDF | `02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/Tests/exports/Clarity-Engine-workflows-r7.pdf` | fonts read, pages 1 to 3 looked at | finding 4.14 (adds to 3.2) |
| 161 | A4 example, print preview | `KIT/examples/cheat-sheet.html` | served on 18309, printed by Chrome's print engine (headless), 2 pages looked at | finding 4.1 |
| 162 | A4 example, print preview | `KIT/examples/flyer.html` | served on 18309, printed by Chrome's print engine (headless), 2 pages looked at | finding 4.1 |
| 163 | A4 example, print preview | `KIT/examples/letter.html` | served on 18309, printed by Chrome's print engine (headless), 2 pages looked at | finding 4.1 |
| 164 | A4 example, print preview | `KIT/examples/setup-plan.html` | served on 18309, printed by Chrome's print engine (headless), 7 pages looked at | finding 4.1 (and 4.3 in the HTML) |
| 165 | Print proof | real paper print of one A4 example | not possible: printer Canon MG3000 is available but printing needs Brad's yes | not checked. To make possible: Brad says yes, best after 4.1 is fixed |
| 166 | Detector | impeccable detector over the four A4 example pages | ran, reduced mode (parser modules missing) | 0 results; an undercount, not clean |

## Counts, session 4

- Listed: 19 (rows 148 to 166)
- Looked at: 18
- With findings: 17 (see `AUDIT_S4_PRINT.md`, findings 4.1 to 4.14)
- Not checked: 1 (row 165, paper print proof, needs Brad's yes)
- Clean: 0. Rows 149 and 150 are clean apart from the shared findings 4.4 and 4.9.
- Detector: ran in reduced mode, so an undercount.
- Session 2 rows 73 to 77 (the five PDFs) are now checked here as rows 154 to 158.

## Session 5 rows (email, social and screen backgrounds)

Rows added 29 October 2026 (S322) before anything was looked at, from `ls` of `KIT/examples/`, `KIT/examples/email/`, `EMAIL_SIGNATURE/` and the kit root. Paths under `01_Brand_System/Current/LOGO_BRAND_KIT/`. Kit pages already looked at as web pages in session 1 (rows 18, 20 to 24, 26) are judged here as the email, social or screen item they show.

| # | Medium | Path | How checked | Result |
|---|---|---|---|---|
| 167 | Email newsletter (the file a sending tool would use) | `KIT/examples/email/newsletter.html` | eye at 375 px in the browser, measured, opened in Apple Mail from a local file | findings 5.8 (and 1.7) |
| 168 | Email newsletter, reader without the brand fonts | same file, brand fonts blocked | brand fonts removed from the font lists, looked at at 375 px | finding 5.2 (layout holds in Arial) |
| 169 | Email newsletter, dark mode | same file | opened in Apple Mail with Mail in dark mode | clean in Apple Mail (light body kept). Gmail and Outlook dark mode not checked: needs a test send, which needs Brad's yes |
| 170 | Email newsletter in a real email app | Apple Mail (local file, nothing sent) | local .eml opened in Apple Mail, nothing sent, top and bottom looked at | findings 5.1 (signature), 5.8 |
| 171 | Email signature, master | `EMAIL_SIGNATURE/signature.html` | source read, opened in Apple Mail from a local file | findings 5.1, 5.3 |
| 172 | Email signature, kit preview | `KIT/examples/signature-preview.html` | source read (row 21 saw it by eye in session 1) | finding 5.1 |
| 173 | Email signature, set-up steps | `KIT/examples/signature.html` | source read | finding 5.10 (and 1.3) |
| 174 | Email signature picture | `EMAIL_SIGNATURE/ce-lockup-black-48px@2x.png` | file read (396 x 96), compared byte for byte with the master | clean (same file as MASTER_FILES) |
| 175 | Email signature moving mark | `EMAIL_SIGNATURE/ce-mark-animated-240.gif` | ffprobe: 80 frames, 4 s, loop flag read; frames 0, 20, 40, 60 looked at; seen moving in Apple Mail | finding 5.1 |
| 176 | Email logo pictures | `MASTER_FILES/png/ce-lockup-black-48px@2x.png`, `ce-lockup-white-48px@2x.png` | file sizes read (396 x 96 each), shown at 198 x 48 in the newsletter | clean |
| 177 | Social square post | `KIT/examples/social.html` (1080 x 1080) | eye at 1200 px, positions measured in real pixels | finding 5.9 (label size) |
| 178 | Social portrait post | `KIT/examples/social.html` (1080 x 1350) | eye at 1200 px, positions measured, words counted | finding 5.9 |
| 179 | Social story | `KIT/examples/social.html` (1080 x 1920) | positions measured in real pixels | finding 5.6 |
| 180 | LinkedIn banner | `KIT/examples/social.html` (1584 x 396) | positions measured in real pixels | finding 5.5 |
| 181 | Profile pictures | `KIT/examples/social.html` (two circles) | measured (mark 78 x 80 in a 160 circle) | clean |
| 182 | Business card, front and back | `KIT/examples/business-card.html` | positions measured in mm and pt | findings 5.7, 5.12 (margins and sizes match the page) |
| 183 | Video call background | `KIT/examples/video-background.html` | eye at 1200 px, positions measured in real pixels | findings 5.7, 5.11 |
| 184 | Ready-to-use picture files for social, banner, video background, card | searched `0*` folders for exported files | find over every 0* folder for png, jpg, pdf named video, social, banner, linkedin, story, card, zoom, teams | finding 5.7 (only the old Brand_Kit_v3 specimen found) |
| 185 | Email standard | `HTML_EMAIL_STANDARD.md` | read in full (66 lines) | findings 5.4, 5.2 |
| 186 | Detector | impeccable detector over the session 5 HTML files | ran, reduced mode (parser modules missing) | 0 results; an undercount, not clean |

## Counts, session 5

- Listed: 20 (rows 167 to 186)
- Looked at: 20 (row 169 in Apple Mail only)
- With findings: 15 (see `AUDIT_S5_EMAIL_SOCIAL.md`, findings 5.1 to 5.12)
- Clean: 4 (rows 169 for Apple Mail, 174, 176, 181)
- Not checked inside looked-at rows: Gmail, Outlook (Mac and Windows), phone email apps, email dark mode outside Apple Mail, real LinkedIn and Instagram posting, a real video call. Each needs a test send or a post, which needs Brad's yes.
- Detector: ran in reduced mode, so an undercount.

## Session 6 rows (movement and pictures)

Rows added 29 October 2026 (S323) before anything was looked at, from `ls` and `find` of `MOTION/`, `IMAGES/`, `ICONS/`, `MASTER_FILES/`, plus `MOVEMENT_RULES.md`, `KIT/motion.js` and `KIT/10-movement.html`. Paths under `01_Brand_System/Current/LOGO_BRAND_KIT/`. Results filled in as each row was checked.

| # | Medium | Path | How checked | Result |
|---|---|---|---|---|
| 187 | Movement notes | `MOTION/README.md` | source read, claims checked against files | finding 5.1 still stands; claims on Sweep timing see 6.10 |
| 188 | Movement check record | `MOTION/check_results.txt` | read; compared with frame-by-frame brightness | finding 6.1 (only first and last frames checked) |
| 189 | Draft moving mark | `MOTION/ce-mark-animated-240.gif` | ffprobe: 80 frames, 4 s, loop forever | finding 5.1 (already in use in the signature) |
| 190 | Preview moving mark, Burst | `MOTION/preview/ce-mark-anim-burst-240.gif` | ffprobe, loop flag, brightness per frame, frames tiled and seen | findings 6.1, 6.9 |
| 191 | Preview moving mark, Pulse | `MOTION/preview/ce-mark-anim-pulse-240.gif` | ffprobe, loop flag, brightness per frame, frames tiled and seen | finding 6.9 |
| 192 | Preview moving mark, Sweep | `MOTION/preview/ce-mark-anim-sweep-240.gif` | ffprobe, loop flag, brightness per frame, frames tiled and seen | finding 6.9 |
| 193 | Signature moving mark, Burst | `MOTION/signature/ce-mark-anim-burst-96.gif` | ffprobe, loop flag (2), size, brightness per frame | finding 6.1 |
| 194 | Signature moving mark, Pulse | `MOTION/signature/ce-mark-anim-pulse-96.gif` | ffprobe, loop flag (2), size 96 KB, brightness per frame | clean |
| 195 | Signature moving mark, Sweep | `MOTION/signature/ce-mark-anim-sweep-96.gif` | ffprobe, loop flag (2), size 47 KB, brightness per frame | clean |
| 196 | Social video, Burst, ink ground | `MOTION/social/ce-mark-anim-burst-1080-ink-ground.mp4` | ffprobe, brightness per frame, frames seen, ground colour read | findings 6.1, 6.11, 6.12 |
| 197 | Social video, Burst, white ground | `MOTION/social/ce-mark-anim-burst-1080-white-ground.mp4` | ffprobe, brightness per frame | findings 6.1, 6.11 |
| 198 | Social video, Pulse, ink ground | `MOTION/social/ce-mark-anim-pulse-1080-ink-ground.mp4` | ffprobe, brightness per frame, frame 50 seen | findings 6.11, 6.12 |
| 199 | Social video, Pulse, white ground | `MOTION/social/ce-mark-anim-pulse-1080-white-ground.mp4` | ffprobe, brightness per frame | finding 6.11 |
| 200 | Social video, Sweep, ink ground | `MOTION/social/ce-mark-anim-sweep-1080-ink-ground.mp4` | ffprobe, frame 0 colour and colour tags read | findings 6.11, 6.12 |
| 201 | Social video, Sweep, white ground | `MOTION/social/ce-mark-anim-sweep-1080-white-ground.mp4` | ffprobe, frame 0 seen | finding 6.11 |
| 202 | Movement build tools | `MOTION/build_animated_mark.sh`, `make_animated_mark.html`, `make_gif.html` | build script read (frame writing, encode settings) | finding 6.1 (cause), 6.12 |
| 203 | Movement rules | `MOVEMENT_RULES.md` | read in full (40 lines) | findings 6.9, 6.10 |
| 204 | Reduced motion path | `KIT/motion.js` and the pages that load it | source read; headless Chrome with and without forced reduced motion (DevTools would not connect) | finding 6.6; the rest works |
| 205 | Movement chapter and waiting state | `KIT/10-movement.html` | E375 + E1200 + M (overflow, link heights) + D | findings 6.6, 6.10, 6.13 |
| 206 | Image style guide | `IMAGES/IMAGE_STYLE_GUIDE.md` | read in full (68 lines), against prompts and inbox pictures | finding 6.8 |
| 207 | Image prompts | `IMAGES/CHATGPT_IMAGE_PROMPTS.md` | read in full (115 lines) | findings 6.3, 6.4, 6.8 |
| 208 | Image register | `IMAGES/IMAGE_REGISTER.md` | read in full (45 lines) | finding 6.7 |
| 209 | Image terms check | `IMAGES/OPENAI_TERMS_CHECK.md` | read in full (35 lines); web pages not re-read | clean (its own limits stated) |
| 210 | Image inbox | `IMAGES/INBOX/README.md` and two PNG files | both pictures seen and sized (1672 x 941), brand check applied | findings 6.3, 6.7, 6.8 |
| 211 | Icon register | `ICONS/ICON_REGISTER.md` | read in full; contrast recalculated (13 pairs, all match) | finding 6.14 |
| 212 | Icon set, 24 single files | `ICONS/svg/ce-icon-*.svg` | viewBox, line width, colour read for all 24; shapes compared with Lucide | clean |
| 213 | Icon sprite | `ICONS/ce-icons.svg` | symbol count (24) | clean |
| 214 | Icons on every ground | the 24 icons drawn on paper, ink and gold grounds | E1200 on 09-icons.html, computed colours on 11 grounds | clean (Kōwhai on white shown as Never) |
| 215 | Icon sources and licence | `ICONS/lucide/` (24 SVGs and LICENSE), `ICONS/build_icons.py` | 24 originals and LICENSE present, credit checked | clean |
| 216 | Favicon set | `MASTER_FILES/favicon/` (8 files) | sizes, clear pixels, SVG dark rule read; 16 to 192 px seen enlarged | finding 6.5 |
| 217 | Master files notes | `MASTER_FILES/README.md`, `svg/BUILD_REPORT.txt`, `scripts/check_results.json` | read; BUILD_REPORT and check_results read | finding 6.2 |
| 218 | Lockup review page | `MASTER_FILES/LOCKUP_REVIEW.html` | E1200 (three screens) + E375 overflow + 47 images load | finding 6.2 (warning shown correctly); otherwise clean |
| 219 | Master SVG files | `MASTER_FILES/svg/` (4 files) | viewBox and notice read | finding 6.2 |
| 220 | Lockup PNGs, black | `MASTER_FILES/png/ce-lockup-black-*` (12 files) | all 12 sized, 1x/2x/3x checked, ink measured, seen on the review page | finding 6.2 |
| 221 | Lockup PNGs, white | `MASTER_FILES/png/ce-lockup-white-*` (12 files) | all 12 sized, seen on dark grounds on the review page | finding 6.2 |
| 222 | Mark PNGs, black | `MASTER_FILES/png/ce-mark-black-*` (12 files) | all 12 sized, ink width to height measured (0.969 to 0.97) | clean |
| 223 | Mark PNGs, white | `MASTER_FILES/png/ce-mark-white-*` (12 files) | all 12 sized | clean |
| 224 | Detector | impeccable detector over the session 6 HTML files | ran over 5 HTML files, reduced mode (parser modules missing) | 1 result (09-icons.html:16); an undercount, not clean |

## Counts, session 6

- Listed: 38 (rows 187 to 224)
- Looked at: 38
- With findings: 29 (see `AUDIT_S6_MOVEMENT_PICTURES.md`, findings 6.1 to 6.14; row 189 carries 5.1)
- Clean: 9 (rows 194, 195, 209, 212, 213, 214, 215, 222, 223)
- Not checked inside looked-at rows: Safari, Firefox, real phones, the favicon on a real dark tab bar, videos posted to a real account, Reduce motion in a full browser (headless Chrome only), screen reader.
- Detector: ran in reduced mode, so an undercount.

## Session 7 rows: across all media (S324, 29 October 2026)

Built before looking: one row per rule, checked in every medium where it applies. Media: K = kit pages, W = website, F = discovery form, O = Word and slides, P = website PDFs, E = email and signature, S = social and screen pieces, M = movement files, I = picture prompts. Method: `grep -rn` over the named folders, both sides of every contradiction quoted with file and line. No new visual checks; earlier sessions' eye checks are reused and cited.

| # | Rule checked across media | Media | How checked | Result |
|---|---|---|---|---|
| 225 | Lockup (logo with the name) only where cleared for public use | K W F O P E S | grep `ce-lockup` over the kit, templates, website, form | finding 7.2 |
| 226 | One animated mark, the right file, used the same way | K E S M | grep `.gif` and `anim` over kit and signature | finding 7.3 |
| 227 | Movement words agree (waiting state, loops, timing) | K M | grep loop, waiting, light up, 1.6, 2.2 over rule files, kit, MOTION | finding 7.3 |
| 228 | One gold thing per view | K W O S I | grep the rule and `FCBB20` or kōwhai use per medium | finding 7.11 |
| 229 | Brand fonts everywhere; Arial only as hidden email backup | K W F O P E | grep font-family and font names per medium | finding 7.4 |
| 230 | Colour values the same in every medium | K W F O E | hex values per medium against `DIRECTION_A/values.md` | finding 7.1 (kit, templates and email use only the 12 colours; website, form and PDFs use the old guide colours) |
| 231 | "Clarity Engine" Title case, never bold, approved wordmark | K W F O P E | grep name spellings and bold around it | finding 7.7 |
| 232 | One rule for real versus field contact details | K O E S | grep phone, email, `{{clarity.` across pieces | finding 7.5 |
| 233 | One placeholder style for readers | K W O P E | grep `{{` and `[your` in reader text | finding 7.12 |
| 234 | One tap target size rule | K W F E | grep 44, 48, 24 px in rule files and kit | finding 7.8 |
| 235 | Lines are 1 px, never decoration | K W F | grep `border-left` thicker than 1 px | finding 7.10 |
| 236 | One tagline and one way to describe the business | K W O P E S | grep taglines across media | finding 7.6 |
| 237 | Voice: kit pages against the voice page | K | voice page rules read, kit text searched | clean (banned words only as Not us examples on the voice page; build notes already 1.3) |
| 238 | Voice: website against the voice page | W | earlier findings plus grep for banned words | finding 7.6 |
| 239 | Voice: discovery form against the voice page | F | earlier findings plus grep for banned words | no new finding (3.2, 3.9 confirmed) |
| 240 | Voice: Word and slides against the voice page | O | build scripts' text searched | clean (0 banned words in build_word.js and build_slides.js; build note already 4.6) |
| 241 | Voice: email and signature against the voice page | E | newsletter and signature text read | no new finding (5.2, 5.8 confirmed) |
| 242 | Voice: social, card and video pieces against the voice page | S | social example text read | clean (0 banned words; word count already 5.9) |
| 243 | NZ English spelling in every medium | K W F O E | grep US spellings | clean (US spellings only in code: CSS color, schema Organization, licence names) |
| 244 | No em dashes in reader text in any medium | K W F O E S | grep for the em dash character | clean (0 files with an em dash in kit, templates, signature, website, form) |
| 245 | No build notes or approval labels on reader pages | K W F O P E S | earlier findings plus grep for draft, review, test, version | no new finding (1.3, 2.3, 3.9, 4.2, 4.6 form one theme in the summary) |
| 246 | Rule files agree with each other and with the current design guide | all | rule files read side by side | findings 7.1, 7.3 |
| 247 | Logo size rules (minimum size, display size) the same everywhere | K O E S | grep min size rule against display sizes | finding 7.9 |
| 248 | Reduce motion respected in every medium that moves | K W F E | earlier findings plus grep `prefers-reduced-motion` | finding 7.3 |
| 249 | Records describe the live work truthfully | all | README, CONSUMERS and manifest claims against findings | finding 7.1 |

## Counts, session 7

- Listed: 25 (rows 225 to 249)
- Looked at: 25 (all by mechanical search over every medium, both sides quoted in `AUDIT_S7_ACROSS_MEDIA.md`)
- With findings: 17 (findings 7.1 to 7.12)
- Clean: 5 (rows 237, 240, 242, 243, 244)
- No new finding, earlier findings confirmed: 3 (rows 239, 241, 245)
- Not checked: no new screen, print or app checks were made; this session compared text and rules. What sessions 1 to 6 could not check still stands (see `AUDIT_SUMMARY.md`).

## Counts, all seven sessions

Listed 249, findings 105 (16 + 21 + 16 + 14 + 12 + 14 + 12). Per-session row counts are under each session's heading above.

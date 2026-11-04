Website v15: fine-tune the v14 mockup with Brad, page by page. Read this whole file first and follow it.

Task: CE-WEB-DESIGN-RETHINK, v15. Written 4 November 2026. Continues v14 (`00_Governance/Sessions/Checkpoints/2026-11-04-WEBSITE_V14_DECISIONS_APPLIED.md`).

## Start here
1. Branch: if Clarity-EngineAI/Clarity-Engine-SMB-Strategies#195 is merged, start from `main`. If it is still open, keep working on its branch `claude/vibrant-feynman-h9cd6z`, or the session's designated branch made from it.
2. Read, in this order:
   - this file
   - the v14 checkpoint above (six rounds of Brad's feedback)
   - `01_Brand_System/Website_Mockup_v14/README.md`
   - `shared/site.css` (`:root` tokens first)
   - the five pages
3. The preview is private to Brad: https://claude.ai/artifact/R366VTz1kWbLCvfHvEJ7E5. Update this same artifact. Read it first with the Artifact tool, then publish to its URL.

## Where things stand (Brad, 4 Nov 2026: "starting to look very good, some fine tuning still required")
Folder `01_Brand_System/Website_Mockup_v14/`:

| Page | File | What it holds |
|---|---|---|
| Home | `index.html` | Hero demo, five stages, "What gets set up", AI tools row, quiz, footer |
| AI Clarity Check | `business-assessment.html` | Black hero with document fan, problem stats, how it works, what you get, why now, reviews, FAQ, "Let's start." |
| Pricing | `pricing.html` | "No surprise bills." with a quote page (no figures), a section per stage, how a quote works, money questions, close |
| About | `about.html` | Brad's photo (small: 260px on desktop, 96px beside the name on phones), story placeholder, four draft principles, where we work, close |
| Contact | `contact.html` | Booking first, details, short note form (preview only) |

- **Shared:** `shared/site.css` (every look value is a token in `:root`), `shared/site.js` (menu, tabs, demo cycling and replay, document fan, mock forms), `shared/preview.js` and `shared/copy-bn.js` (mockup-only copy switch; delete both before launch), `shared/assets/` (logo, favicon, AI tool logos, `brad-friis.webp`).
- **Hero demo:** "A message comes in. Here's what happens." Four businesses, each an emailed complaint or enquiry. Four steps:
  1. Comes in.
  2. Reply drafted in your voices (business voice plus the person's own voice, marked in the draft).
  3. You're told (it's in Drafts; nothing is sent without you).
  4. Follow-up booked in the calendar.
- **No CRM** anywhere (Brad).
- **"What gets set up" has seven items:** business accounts, privacy settings, business instructions, your voices, projects with the right files, email and calendar, AI policy.

## Brad's decisions so far (do not reopen)
- **Look:** Archivo and Geist Mono. Tidal ink and kōwhai (kit values, now the `:root` palette). Headline first on phones.
- **Names:** the product is called "AI Clarity Check". Stage names: AI Clarity Check, Tailored setup, Hands-on training, Building good habits, Bigger AI projects. Menu: How we work, AI Clarity Check, Pricing, AI Insights, About, Contact. Button: "Book a free chat" (`TERMS_TO_DECIDE.md`).
- **FAQ:** every answer open, as Brilliant Noise does it.
- **Demo:** emailed messages only; no CRM; calendar yes. Public review replies are not part of the setup offer (a Bigger AI projects job if asked).
- **Prices:** none on the site. Pricing explains how we quote.

## Rules (unchanged)
- No impeccable, no TypeUI.
- **Layouts from Brilliant Noise; words are ours.** `copy-bn.js` holds their words as a reference only, behind the preview switch. It must never ship.
- **Solid type:** headings Archivo 700 (600 for H3 and card titles), tracking no tighter than -0.02em, body 17px, leads 500 at 20px or more.
- **Word limits stay:**

  | Element | Max words |
  |---|---|
  | Hero sub | 25 |
  | Section lead | 18 |
  | Card text | 12 |
  | Timeline step | 15 |
  | Deliverable | 10 |
  | FAQ answer | 30 |

  Each limited element carries `data-max`.
- **Icons:** Phosphor bold only, as an inline SVG sprite at the top of each page. Get them from `npm pack @phosphor-icons/core@2.1.1` (`assets/bold/<name>-bold.svg`).
- **Writing:** NZ English, no em dashes, no emojis. "Clarity Engine" or "we" for the business; "I" (Brad) for who does the work.
- **Never invent clients, prices, reviews or promises.** McKinsey figures stay [VERIFY]. Reviews are made up, so the published preview shows the marker.
- **Fonts:** PP Neue Montreal is no longer used. No licensed font files go in git.

## How to check and publish
1. Serve the site: `cd 01_Brand_System/Website_Mockup_v14 && python3 -m http.server 8813`
2. Check: `node 12_Business/Marketing/site-check.js <scratchpad>/check http://localhost:8813`. It checks all five pages at 1440 and 390. Every word limit must pass, overflow must be 0, and there must be no console errors.
3. Screenshot: add `?bar=0` to hide the preview bar.
4. Prepare: `python3 12_Business/Marketing/site-publish-prep.py 01_Brand_System/Website_Mockup_v14 <scratchpad>/pub "Clarity Engine Website v14"`
5. Publish `<scratchpad>/pub/page.html` with `root` set to `<scratchpad>/pub`. In `files`, list the other four pages and the changed `shared/` files. The page itself is index.html, so never map `index.html`.
6. Commit, push, update the PR, write a checkpoint, and add a status line here.

## Waiting on Brad (ask before deciding)
1. **Fine-tuning notes,** page by page (screenshots or preview comments welcome).
2. **About:** his story (two or three short paragraphs), to replace the placeholder.
3. **About:** confirm or replace the four draft principles. The strategy's "values from v1" were not found in the repo.
4. **Pricing:** confirm the promises "You can stop after any stage" and "no contract that locks you in".
5. **Strategy doc:** update `WEBSITE_STRATEGY_V2.md` stage 2 to add email and calendar (on the site since v14 round 5).
6. **Booking (done 4 Nov 2026):** every "Book a free chat" and "Book online" link goes to https://cal.com/clarity-engine/ai-intro-chat-clarity-engine in a new tab.
   - Styling is set in Brad's Cal.com account, not on the site: Settings > My account > Appearance. Booking page theme is set to Light.
   - Brand colours and corner style need Cal.com's paid Teams plan (Brad's screenshot, 4 Nov 2026). On the free plan, buttons stay near-black (#292929). That sits well with Tidal ink, so no upgrade is needed for launch.
   - If Brad upgrades: light #005860 (tide), dark #FCBB20 (kōwhai), corner style Sharp.
   - The per-link "Link color" only colour-codes links inside Brad's Cal.com dashboard. Bookers never see it.
   - Later option: embed the booking calendar inline on the Contact page, styled with Cal("ui", { theme, cssVarsPerTheme }). Copy the snippet from Cal.com (booking link, three-dot menu, Embed) rather than writing it by hand. The private preview may block Cal.com's script, so test it on the real host.
7. **For launch:**
   - a form service (the Contact note form)
   - McKinsey figures checked at source
   - the six deliverables
   - the staff-confidentiality answer
   - real reviews with permission
   - a privacy page
   - a real host (the preview is a private claude.ai page; the repo is private, so it has no public HTML link)

## Status

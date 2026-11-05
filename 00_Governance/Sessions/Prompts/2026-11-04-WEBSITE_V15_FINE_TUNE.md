Website v15: interview Brad page by page, then apply his answers to the v14 mockup. Read this whole file first and follow it.

Task: CE-WEB-DESIGN-RETHINK, v15. Written 4 November 2026. Continues v14 (`00_Governance/Sessions/Checkpoints/2026-11-04-WEBSITE_V14_DECISIONS_APPLIED.md`).

## What Brad wants from this session
Brad asked for an interview, not a form to fill in: "interview me for my notes, page by page", then the open items. For each open item, help him understand the best approach and what to consider, and suggest copy that matches the writing and layout of the rest of the site. Then apply his answers, check, publish, and push.

## Start here
1. Branch: start from `main`. Clarity-EngineAI/Clarity-Engine-SMB-Strategies#195 (v14) was merged on 4 Nov 2026.
2. Read, in this order:
   - this file
   - the v14 checkpoint above (eight rounds of Brad's feedback)
   - `01_Brand_System/Website_Mockup_v14/README.md`
   - `shared/site.css` (`:root` tokens first)
   - the five pages
3. The preview is private to Brad: https://claude.ai/artifact/R366VTz1kWbLCvfHvEJ7E5. Update this same artifact. Read it first with the Artifact tool, then publish to its URL.
4. Serve the site locally (see "How to check and publish") so you can screenshot each section as you ask about it.

## How to run the interview
- **Open with a short message:** "We'll go page by page: Home, AI Clarity Check, Pricing, About, Contact. Then the three open items. About 20 to 30 minutes. You can say 'skip' or 'fine as is' at any point."
- **Show before you ask.** For each page, send screenshots with SendUserFile, desktop and phone, `?bar=0`, one per section or pair of sections. Brad reads in the Claude app, often on his phone.
- **One page per turn.** Ask at most four questions at a time. Use AskUserQuestion where there are clear options: two to four options, the recommended one first and marked "(Recommended)", each with a one-line trade-off. Use plain questions where you need his own words.
- **Every question needs:**
  - what you're asking about (name the section)
  - why it matters to a visitor
  - your recommendation and its main trade-off
  - draft copy where the answer is words: two options, within the word limits, in the site's voice (see "Copy style")
- **Probe vague answers.** "Feels off" should become a specific change: what to cut, what to say instead, what to move.
- **Write answers down as you go,** in `12_Business/Marketing/WEBSITE_V15_NOTES.md`: one heading per page and one per open item, each answer word for word plus the agreed change. This survives if the session runs out of room.
- **Don't change the site during the interview.** Once all pages and open items are done, play back the full change list in one message. Wait for Brad's go-ahead, then apply everything.
- **Brad's preferences:** direct, no praise, no filler. Explain the what, how and why in short bullets. If his answer would make the site worse, say so plainly and suggest something better.

## Interview guide, page by page
Prompts to draw from. Ask what matters; skip what he has already settled.

**1. Home (`index.html`)**
- **Hero headline and sub:** does "Your team already uses AI. Is it set up for your business?" still say it best?
- **Hero demo** ("A message comes in. Here's what happens."):
  - Are the four businesses (building, professional services, café, trades) the right examples, and right for his clients?
  - Is the auto-advance speed (11 seconds) comfortable, or should it wait for a click?
- **Five stages:** are the one-line descriptions right? Is anything missing?
- **"What gets set up" (seven items):** does each match what he actually sets up? Is the "Setup record" graphic believable?
- **AI tools row:** are these five the tools he supports? Does the "independent, no commission" line stay?
- **Quiz section:** keep it, given the quiz isn't built yet? Options: hide until built, or link to "coming soon".
- **Overall:** what would a builder or café owner find confusing, or skip?

**2. AI Clarity Check (`business-assessment.html`)**
- **Hero:**
  - "Everyone's got AI. Hardly anyone has it set up." Keep it?
  - Is the document fan clear?
- **Problem stats:** the McKinsey figures are still [VERIFY]. Keep the section and check them at source before launch, or replace it with something from his own work?
- **How it works:** do the four steps match how he actually runs the Check? Is "two weeks" true?
- **What you get:** the six deliverables are still open. Which does a client really get from the Check alone? Is "Duration: about two weeks" right?
- **Why now:** are the four reasons right for NZ owners (Privacy Act 2020, personal accounts, confidence, people holding back)?
- **Reviews:** these are made up. Does he have real ones? If not, hide the band at launch.
- **FAQ:** right questions? The staff-confidentiality answer ("It stays with us. You see the patterns, not who said what") must be something he will stand behind.
- **"Let's start." form:** keep the form here as well as the Cal.com link, or keep only the booking link?

**3. Pricing (`pricing.html`)**
- **Hero:** "No surprise bills." Right tone?
- **Four stage sections:** are the "what changes the quote" lists accurate?
- **How a quote works:**
  - Is "a fixed price before anything starts" true?
  - How soon after the free chat does a quote go out? Only state a time if he commits to it.
- **Money questions:** right four? Any he hears often that are missing (GST, payment terms, deposits)? Never add figures.

**4. About (`about.html`):** covered mostly by the open items below. Also ask:
- Is the photo now the right size?
- Is "Founder, Clarity Engine" the right title?
- Is "Where we work" right? Auckland in person, NZ by video, email and phone.

**5. Contact (`contact.html`)**
- **Booking:** Cal.com free plan, Light theme. Brad decided against the Teams plan for now. Is the button wording right?
- **Note form:** keep the "Rather send a note?" form? It needs a form service before launch (Formspree, Tally or similar). Recommend one, with its trade-off.
- **Reply time:** the old "I'll reply within one working day" was removed because it's a promise. Does he want to make it?

## Open items: approach, considerations, draft copy
Take these after the five pages, or when the About page comes up.

**A. Brad's story for About (replaces the dashed placeholder)**
- **Why it matters:** this is the "who is this person, can I trust him" screen. Owners buy from someone they can picture sitting at their table.
- **Approach:** interview, don't ask him to write. Ask these one or two at a time:
  1. What did you do before Clarity Engine? Roles, industries, years.
  2. What made you start it? Was there a moment or a client?
  3. Who do you most like working with, and why small and medium NZ businesses?
  4. What do you see go wrong when businesses use AI on their own?
  5. What won't you do? (Sell licences, lock people in, replace staff?)
  6. Anything personal you're happy to share (where you live, family, a hobby that shows up in the work)?
- **Things to consider:**
  - Two or three short paragraphs, written as "I".
  - Specific beats impressive: one real detail beats a list of titles.
  - Every claim must be true and checkable. No client names without permission.
  - Keep it plain, like the rest of the site.
- **Draft:** write two versions from his answers:
  - a plain, factual one
  - a warmer one that opens with the moment he decided to start
  
  Mark each paragraph's word count. Let him pick, mix or edit.

**B. The four principles (keep or change)**
- **Current drafts,** each with one line:
  - Safe before clever: private details stay out until the rules are set and agreed.
  - People decide: nothing changes, and nothing gets sent, until a person says yes.
  - Your tools, not ours: we set up the AI you already pay for. No commission.
  - Plain English: every plan and guide is written for the whole team.
- **Things to consider:**
  - Principles only earn their place if they're promises a client can see kept. Behaviours, not adjectives such as "integrity" or "passion".
  - Three or four is right. More dilutes them.
  - Each line stays within 12 words.
  - They should not repeat the FAQ word for word.
  - The strategy mentions "values from v1". Ask Brad whether he has them, because they weren't found in the repo.
- **Possible alternatives,** if he wants to swap one:
  - **"You keep the keys."** Your accounts, your logins, your files. Nothing runs through us.
  - **"Shown, not sold."** We show it on your own work before you pay for more.
  - **"Built to outlast us."** Written steps, so your team keeps going without us.
  
  Use AskUserQuestion: keep all four (Recommended), swap one, or rewrite.

**C. The two Pricing promises: "You can stop after any stage" and "no contract that locks you in"**
- **Why it matters:** under the Fair Trading Act 1986, a claim on the site must be true in practice. If his terms say otherwise, the line has to change.
- **Ask him:**
  1. Is each stage agreed and paid for separately?
  2. Does monthly support have a minimum term or a notice period?
  3. Does anything carry over if a client stops, such as unused hours or a deposit?
- **Draft options** to fit his answers (FAQ answer 30 words max):
  - **If the promise is fully true:** keep "No. Each stage is quoted and agreed on its own. You can stop after any of them."
  - **If monthly support has notice:** "Each stage is agreed on its own. Monthly support stops with [X] days' notice. Nothing else carries over."
  - **If there is a minimum term:** drop "no lock-in" and say "Monthly support runs for at least [X] months. Everything else is agreed one stage at a time."
- **Recommendation:** keep the promise only if his written terms match it. Otherwise use the matching draft.
- **Also update:** the Pricing hero quote page ("You can stop after any stage") and the "Is there a contract that locks me in?" FAQ.

## Copy style (match the rest of the site)
- **NZ English;** no em dashes; no emojis. "Clarity Engine" or "we" for the business; "I" for Brad and the work he does.
- **Short sentences** and real work words: quotes, emails, invoices, rosters. Never "leverage", "transform" or "productivity".
- **Say what the reader gets, then how.** Light humour is fine for everyday work; never about privacy, money or staff.
- **Headings are statements with a full stop** ("No surprise bills.", "What gets set up."). Section leads stay within 18 words.
- **Never invent** clients, prices, reviews, figures or promises.

## Where things stand
Folder `01_Brand_System/Website_Mockup_v14/`:

| Page | File | What it holds |
|---|---|---|
| Home | `index.html` | Hero demo, five stages, "What gets set up", AI tools row, quiz, footer |
| AI Clarity Check | `business-assessment.html` | Black hero with document fan, problem stats, how it works, what you get, why now, reviews, FAQ, "Let's start." |
| Pricing | `pricing.html` | "No surprise bills." with a quote page (no figures), a section per stage, how a quote works, money questions, close |
| About | `about.html` | Brad's photo (260px on desktop, 96px beside the name on phones), story placeholder, four draft principles, where we work, close |
| Contact | `contact.html` | Booking first, details, short note form (preview only) |

- **Shared:** `shared/site.css` (every look value is a token in `:root`), `shared/site.js` (menu, tabs, demo cycling and replay, document fan, mock forms), `shared/preview.js` and `shared/copy-bn.js` (mockup-only copy switch; delete both before launch), `shared/assets/`.
- **Booking:** every "Book a free chat" and "Book online" link opens https://cal.com/clarity-engine/ai-intro-chat-clarity-engine in a new tab.
  - Cal.com is on the free plan (Brad's decision, 4 Nov 2026), with the booking page theme set to Light. Brand colours need the paid Teams plan.
  - Reconsider the upgrade if the calendar is later embedded on the Contact page. Upgrade colours would be light #005860, dark #FCBB20, corners Sharp.

## Brad's decisions so far (do not reopen)
- **Look:** Archivo and Geist Mono. Tidal ink and kōwhai. Headline first on phones.
- **Names:** the product is called "AI Clarity Check". Stage names: AI Clarity Check, Tailored setup, Hands-on training, Building good habits, Bigger AI projects. Menu: How we work, AI Clarity Check, Pricing, AI Insights, About, Contact. Button: "Book a free chat".
- **FAQ:** every answer open.
- **Demo:** emailed messages only; no CRM; calendar yes. Public review replies are not in the setup offer.
- **Prices:** none on the site.

## Rules (unchanged)
- No impeccable, no TypeUI.
- **Layouts from Brilliant Noise; words are ours.** `copy-bn.js` is reference only and must never ship.
- **Solid type:** headings Archivo 700 (600 for H3 and card titles), tracking no tighter than -0.02em, body 17px, leads 500 at 20px or more.
- **Word limits:**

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
- **Facts:** McKinsey figures stay [VERIFY]. Reviews are made up, so the published preview shows the marker.

## How to check and publish
1. Serve the site: `cd 01_Brand_System/Website_Mockup_v14 && python3 -m http.server 8813`
2. Check: `node 12_Business/Marketing/site-check.js <scratchpad>/check http://localhost:8813`. It checks all five pages at 1440 and 390. Every word limit must pass, overflow must be 0, and there must be no console errors.
3. Screenshot: add `?bar=0` to hide the preview bar.
4. Prepare: `python3 12_Business/Marketing/site-publish-prep.py 01_Brand_System/Website_Mockup_v14 <scratchpad>/pub "Clarity Engine Website v14"`
5. Publish `<scratchpad>/pub/page.html` with `root` set to `<scratchpad>/pub`. In `files`, list the other four pages and the changed `shared/` files. The page itself is index.html, so never map `index.html`.
6. Commit, push, open a draft PR, write a checkpoint, and add a status line here.

## Brad viewing the preview on his phone
- **Signed in:** the link only opens for his claude.ai account. On his phone, open the link in the browser where he's signed in to claude.ai, or in the Claude app. Sending the link to himself by email or message is the easy way.
- **Not signed in:** to open it without signing in, he can use the page's Share menu to set "anyone with the link". That makes it reachable by anyone who has the link.

## Still open for launch (not this session unless Brad says)
- a form service for the Contact note form
- a privacy page
- McKinsey figures checked at source
- real reviews with permission
- a real host (the repo is private, so there is no public HTML link)
- `WEBSITE_STRATEGY_V2.md` stage 2 to add email and calendar
- delete `preview.js` and `copy-bn.js`

## Status
- 4 Nov 2026: interview done and applied. Checkpoint `00_Governance/Sessions/Checkpoints/2026-11-04-WEBSITE_V15_INTERVIEW_APPLIED.md`. Preview v15 published.
- 4 Nov 2026: Brad asked for a visual rethink (hero demo confused 5 testers; photo off About; site lacks a designer's touch). Next session: `00_Governance/Sessions/Prompts/2026-11-04-WEBSITE_V16_VISUAL_RETHINK.md`.

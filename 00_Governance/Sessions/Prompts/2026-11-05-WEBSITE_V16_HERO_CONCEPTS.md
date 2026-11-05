Website v16, part 2: design the Home hero visual that shows what Clarity Engine does, replacing the confusing demo. Read this whole file first and follow it.

Task: CE-WEB-DESIGN-RETHINK, v16 part 2. Written 5 November 2026. Continues `00_Governance/Sessions/Prompts/2026-11-04-WEBSITE_V16_VISUAL_RETHINK.md` (the v16 brief) and the work recorded in `12_Business/Marketing/WEBSITE_V16_NOTES.md`.

## Where things stand
- **Branch:** `claude/trusting-turing-0tt67t`. It holds v15 and v16 so far.
  - PR Clarity-EngineAI/Clarity-Engine-SMB-Strategies#196 is open as a draft and not merged. Brad hasn't decided whether to merge.
  - Keep working on this branch. If #196 has been merged by the time you start, branch from `main` instead.
- **Working copy:** `01_Brand_System/Website_Mockup_v16/`.
  - The offer was rewritten there on 5 Nov 2026 (details below). All checks pass.
  - **Not published yet.** The private preview still shows v15.
- **Not touched:** `01_Brand_System/Website_Mockup_v14/` holds v15 as history.
- **Done in the first v16 session:**
  - the audit of why the site reads as "boxes and words" (in the notes, Part A)
  - the About rebuild: industry index instead of the photo, values set A, "What we won't do", "What to expect"
  - the offer rewrite across all pages
  - the public email changed to hello@clarityengine.co.nz
- **Still open:**
  - **The Home hero visual.** That's this session.
  - **Brad's review of the rebuilt About page.** He corrected the offer before approving it, so ask him to look at it on screen.
  - **The visual-language proposal** (the v16 brief, Part D).
  - **Publishing v16.**

## Read first, in this order
1. this file
2. `12_Business/Marketing/OFFER_CURRENT.md`: how the business actually works. It's the source of truth. The previous session got the offer wrong until Brad corrected it.
3. `12_Business/Marketing/WEBSITE_V16_NOTES.md`: every answer from Brad, word for word
4. the v16 brief, `00_Governance/Sessions/Prompts/2026-11-04-WEBSITE_V16_VISUAL_RETHINK.md`. Read Part B (the main visual), Part D, the starting-point concepts, the rules and the check-and-publish steps. Where it disagrees with this file, this file wins.
5. `12_Business/Marketing/WEBSITE_STRATEGY_V2.md`: section 4 (core message and copy rules) and sections 6 and 7 (earlier ideas for showing it visually). Its offer details are out of date; `OFFER_CURRENT.md` wins.
6. `01_Brand_System/Current/LOGO_BRAND_KIT/LOGO_RULES.md` and `MOVEMENT_RULES.md`: the 27-ray mark and its Sweep animation. The movement rules are a proposal Brad hasn't approved, so treat them as a reference, not a limit.
7. `01_Brand_System/Website_Mockup_v16/index.html` and `shared/site.css` (`:root` tokens first)

## The job
Replace the Home hero demo ("A message comes in. Here's what happens.") with one visual that shows what Clarity Engine does. The headline stays: "Your team already uses AI. Is it set up for your business?" The sub, the buttons and the hero layout can change if the concept needs it.

### Why: what five testers said (Brad, 5 Nov 2026, word for word)
> there was too much text and they couldnt really understand what was being done. the design was confusing and they really didnt understand what each part was doing. it felt heavy and they didnt know what they were supposed to look at. by the time they thought they knew it had changed. they felt it should have been much much simpler and should have been selling the value and idea more - they said it just felt like a piece of complicated software dong something.

### The rules every concept is judged against
- **Sell the value, not the mechanism.** Show the result for the owner. If it looks like software doing something, it fails.
- **One thing to look at.** One focal point. No panels of parts, no labels to decode, no legend.
- **Very little text.** About 12 words at most inside the visual.
- **Light, not heavy.** More space, fewer elements and fewer boxes than the demo.
- **Motion and sequence are welcome when they deliver the idea better.** Brad's words: banning them "is a huge limitation on the delivery of ideas - the issue is to deliver them in a way that works!" The demo failed on pace and clarity, not on movement. Any concept that moves or steps must let people understand each moment before the next one comes. `prefers-reduced-motion` gets a still version that still makes the idea clear.
- **The pass mark:** someone who has never seen the site looks for 5 seconds, then says in their own words what Clarity Engine does.

### What the visual should get across
Draw from `OFFER_CURRENT.md`:
- **AI set up around this business:** its knowledge, its voice and its rules. Not a blank box.
- **Basics first:** email, calendar and one knowledge base working, and the team trained on best practice. Bigger projects come later.
- **Safe and people-led:** nothing goes out until a person says yes.

Don't try to show all of this. The best concept probably shows one of them so clearly that the rest follows.

### Concepts
Prepare at least five genuinely different concepts. The v16 brief (Part B) lists starting points:
- blur to clear
- the rays as the business
- a blank box against a fitted one
- the stages as one object
- before and after on one page
- an illustration series

Replace any of them with something better. For each concept, give:
- the one idea a viewer takes away in 5 seconds
- what it proves to a nervous owner
- how it works on a phone
- motion and pacing, if any
- build cost
- risk of AI-slop clichés
- the main trade-off

### Process
1. **Ask for references.** Before designing, ask Brad once for links or screenshots of 2 to 5 sites whose style he likes, from any industry. Make it optional.
2. **Build mockups:**
   - Build each concept as a static mockup in the real page shell (the header, the headline, the tokens).
   - Put them in the session scratchpad, not in `Website_Mockup_v16/`.
   - For a concept that moves, show the key frames, and a short recording if possible.
3. **Send screenshots:** desktop at 1440 and phone at iPhone 13, with SendUserFile, one pair per concept. Brad reads in the Claude app, often on his phone.
4. **Let Brad pick a shortlist of two or three.** Write him a 2-minute test he can run with the same five people: show each concept for 5 seconds, ask "What does this business do?", and note their words. Give him a one-page sheet to fill in. Recommend a final pick only from what they said.
5. **Build the winner** into `Website_Mockup_v16/index.html`. Remove the demo's markup, CSS and JS (the `.demo`, `.flow`, `.ind-tabs` rules and the demo block in `shared/site.js`). Keep the four-business demo only in v14 as history.
6. **Ask Brad to review About on screen,** and the rest of v16. Then publish, commit, push, update PR #196 (or open a new draft PR if it has been merged), and write a checkpoint.

## How to run it
- **One topic per turn.** At most four questions at a time.
- **Use AskUserQuestion:** two to four options, the recommended one first and marked "(Recommended)", each with a one-line trade-off. Every question names what it's about, why it matters to a visitor, your recommendation and its main trade-off.
- **Draft copy** where the answer is words: two options, within the word limits.
- **Write answers down as you go,** word for word, in `12_Business/Marketing/WEBSITE_V16_NOTES.md` (add a "Part B: hero visual" entry). Commit and push after each topic. The container restarts often: local servers die, so check the port before screenshotting.
- **Brad's preferences:** direct, no praise, no filler. Explain the what, how and why in short bullets. If his idea would make the site worse, say so plainly and suggest something better.

## Copy rules
- **NZ English;** no em dashes; no emojis.
- **"We" everywhere, never "I"** (Brad, 5 Nov 2026). Customers' own voices in examples can use "I".
- **Short sentences** and real work words. Never "leverage", "transform" or "productivity".
- **Headings are statements with a full stop.**
- **Never invent** clients, prices, reviews, figures or promises. Never claim "no commission". The promise is "If we ever earn a referral fee, we tell you first".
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

## Decided (do not reopen)
- **Look:** Archivo and Geist Mono. Tidal ink and kōwhai. Headline first on phones.
- **Names:**
  - The paid first step is the "AI Clarity Diagnostic".
  - Stages: AI Clarity Diagnostic, Tailored setup, Team training and support, Bigger AI projects.
  - Menu: How we work, AI Clarity Diagnostic, Pricing, AI Insights, About, Contact.
  - Button: "Book a free chat" (Cal.com: https://cal.com/clarity-engine/ai-intro-chat-clarity-engine).
- **Pricing:**
  - one fixed price for the diagnostic and setup, quoted within two working days
  - monthly training and support, with no minimum term
  - projects priced on request
  - no prices on the site
  - no durations
- **About:**
  - no photo of Brad, and no "I do the work myself"
  - values: Your business first / Straight answers / People stay in charge / Leave you stronger
  - "Where we work" as one statement
- **Form:** the "Get in touch" form (design A, "How can we help?") on the diagnostic page and Contact.
- **Public email:** hello@clarityengine.co.nz.

## Rules
- No impeccable, no TypeUI.
- **Layouts from Brilliant Noise; words are ours.** Anything new must be original.
- **Icons:** Phosphor bold only, as an inline SVG sprite, and only where they add meaning. Get them from `npm pack @phosphor-icons/core@2.1.1`.
- **Look:** no gradients, glows, shadows, glassmorphism, card soup or template look.
- **Images:** original only. No stock photos and no AI-generated people. Hand-built SVG is fine.
- **Facts:** McKinsey figures stay [VERIFY]. Reviews are made up, so the published preview shows the marker.
- **Mockup tooling:** `shared/copy-bn.js` and `shared/preview.js` are mockup-only. Delete them before launch.

## How to check and publish
1. **Serve:** `cd 01_Brand_System/Website_Mockup_v16 && python3 -m http.server 8813`
2. **Check:** `node 12_Business/Marketing/site-check.js <scratchpad>/check http://localhost:8813`. Every word limit must pass, overflow must be 0, and there must be no console errors.
3. **Screenshots:**
   - Add `?bar=0`.
   - Set `.site-header{position:static}` before element screenshots.
   - Use `deviceScaleFactor: 2` for anything Brad sees.
   - Don't strip SVGs with a greedy regex when reading page text (in v15 that hid content).
4. **Prepare:** `python3 12_Business/Marketing/site-publish-prep.py 01_Brand_System/Website_Mockup_v16 <scratchpad>/pub "Clarity Engine Website v16"`
5. **Publish:** the private preview https://claude.ai/artifact/R366VTz1kWbLCvfHvEJ7E5. Read it with the Artifact tool first. Publish `<scratchpad>/pub/page.html` with `root` set to `<scratchpad>/pub`. In `files`, list the other four pages and the changed `shared/` files. Never map `index.html`.

## Still open for launch
- Set up the hello@clarityengine.co.nz mailbox, forwarding to Brad (Cloudflare Email Routing works).
- Build the quiz, or remove its button.
- Form sending: a Cloudflare Worker with `send_email` and Turnstile (recommended), or Formspree. Research is in `WEBSITE_V15_NOTES.md`.
- Open the McKinsey PDF and confirm the figures.
- Hide the made-up reviews.
- Make the written terms match the Pricing page: fixed setup, monthly with no minimum term, nothing carries over.
- bradfriis.com:
  - remove "Available for commercial roles"
  - align the Clarity Engine description with `OFFER_CURRENT.md`
- Update `WEBSITE_STRATEGY_V2.md` to match `OFFER_CURRENT.md`.
- Choose a host (Cloudflare).
- Delete `preview.js` and `copy-bn.js`.

## Status
- 5 Nov 2026: prompt written. Not started.

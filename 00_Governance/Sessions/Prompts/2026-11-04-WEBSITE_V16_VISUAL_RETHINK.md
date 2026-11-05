Website v16: replace the hero demo and Brad's About photo with visuals that show what Clarity Engine does, and give the site a designer's hand. Read this whole file first and follow it.

Task: CE-WEB-DESIGN-RETHINK, v16. Written 4 November 2026. Continues v15 (`00_Governance/Sessions/Checkpoints/2026-11-04-WEBSITE_V15_INTERVIEW_APPLIED.md`).

## Brad's brief, word for word (4 Nov 2026)
> i do not want my photo on the about page. I want a graphic of some sort that highlights the work that we do. this needs a deeper assessment and strategy - write the prompt for this work to happen. I find the site is clean and minimal, yet there are no elements really that feel like a designer has added their touch of style to the site. its all boxes and words.
>
> In addition, the example on the home page of communication happening for the tredes, professional services etc - feedback has come back from 5 people I showed it to and they siad they didnt understand it and it felt way too busy - this too needs a major rethink. its not gettign the ideas across well enough and is confiusing people - the opposite of what we claim to do. I want you to remove the attachment to this as the way we delvier the concpet of what clarity engine does and prepare a fresh and new set of poptions for hwo we can delvier this info - and when I say 'this in' I simply mean to delvier an idea using visual of what clarity engine does.

## What the five testers said (Brad, 5 Nov 2026, word for word)
> there was too much text and they couldnt really understand what was being done. the design was confusing and they really didnt understand what each part was doing. it felt heavy and they didnt know what they were supposed to look at. by the time they thought they knew it had changed. they felt it should have been much much simpler and should have been selling the value and idea more - they said it just felt like a piece of complicated software dong something.

**What this means for every new concept.** Each concept is judged against these rules:
- **Sell the value, not the mechanism.** The visual shows the result for the owner, not a system at work. If it looks like software doing something, it fails.
- **One thing to look at.** One focal point, so the eye knows where to go first. No panels of parts, no labels the viewer has to decode, no legend.
- **Very little text.** At most about 12 words inside the visual. It should read without anyone reading every word.
- **Motion and sequence are welcome when they deliver the idea better** (Brad, 5 Nov 2026: banning them "is a huge limitation on the delivery of ideas - the issue is to deliver them in a way that works!"). The demo's problem was pace and clarity, not movement itself: "by the time they thought they knew it had changed." Any concept that moves or steps through ideas must let people understand each moment before the next one comes. How is the design problem to solve: pace, a visible sense of progress, people being able to take it at their own speed, or fewer, bigger steps.
- **Light, not heavy.** More space, fewer elements and fewer boxes than the demo.
- **The 5-second test** (Part B) is the pass mark. Someone who has never seen the site says what Clarity Engine does, in their own words.

## What this session must deliver, in plain words
1. **The main visual:** a fresh set of options for one visual that shows what Clarity Engine does. It replaces the Home hero demo ("A message comes in. Here's what happens."). The demo is no longer the starting point: don't refine it, don't reuse its four-business picker, and don't fall back on email flows.
2. **The About graphic:** options for a graphic that replaces Brad's photo on About and shows the work we do. The photo comes off About for good.
3. **A designer's touch:** a short visual-language proposal that stops the site being "all boxes and words". One or two signature elements, used with restraint across all five pages.
4. **The process:** Brad picks from visual mockups, not descriptions. Build only what he picks, then check, publish, commit, open a draft PR and write a checkpoint.

## Why it matters
- **Five people didn't understand the demo and found it too busy.** Clarity Engine claims to make AI clear. A confusing hero undercuts that claim on the first screen.
- **The test for the new visual:** someone who has never heard of us looks for 5 seconds, then says in their own words what Clarity Engine does. Aim for something close to the core message: "AI fitted to your business and your people, set up safely and taught by a real person" (`12_Business/Marketing/WEBSITE_STRATEGY_V2.md`, section 4).
- **The About graphic** shows what Brad's story says: 25 years alongside NZ businesses of almost every kind, working out the market, the offer and where the opportunity sits. AI goes in the same place.

## Start here
1. **Branch:** check Clarity-EngineAI/Clarity-Engine-SMB-Strategies#196 (v15).
   - If it's merged, start from `main`.
   - If not, branch from its head `claude/trusting-turing-0tt67t`, so v15 is included.
2. **Folder:** copy `01_Brand_System/Website_Mockup_v14/` (it holds v15) to `01_Brand_System/Website_Mockup_v16/` and work only in the copy. v14 stays as history. Update `README.md` in the new folder.
3. **Read, in this order:**
   - this file
   - the v15 checkpoint, and `12_Business/Marketing/WEBSITE_V15_NOTES.md` (all of Brad's answers, word for word)
   - `12_Business/Marketing/WEBSITE_STRATEGY_V2.md`: sections 1, 4 (messaging and copy rules), 6 (toolbox for showing it) and 7 (three directions)
   - `01_Brand_System/CURRENT_DESIGN_GUIDE.md`, `01_Brand_System/Current/LOGO_BRAND_KIT/LOGO_RULES.md` and `01_Brand_System/Current/LOGO_BRAND_KIT/MOVEMENT_RULES.md` (the 27-ray mark, the Sweep animation, the background mark)
   - `01_Brand_System/Current/GUIDE_AND_DOCUMENT_STYLE.md` (lilac, mint and yellow from the client documents: Brad liked them in documents, but they "never translated well to the website")
   - `12_Business/Marketing/BRILLIANT_NOISE_STYLE_SPEC.md` (where the current layout came from)
   - `shared/site.css` (`:root` tokens first), then the five pages
4. **The preview** is private to Brad: https://claude.ai/artifact/R366VTz1kWbLCvfHvEJ7E5. Read it with the Artifact tool, then publish updates to the same URL.
5. **Serve and screenshot** every section before you design (see "How to check and publish"). The audit in Part A needs the current state on screen.

## Part A. Assess first: why it reads as "boxes and words"
Do this before proposing anything, and show Brad the short result.
- **Screenshot audit:** take every section on desktop (1440) and phone (iPhone 13), with `?bar=0`. For each, note in one line what a designer would add or remove. Typical causes to check:
  - cards and frames everywhere
  - one type size doing every job
  - no imagery
  - no visual motif
  - the same two-column rhythm on every section
  - colour used only as fills
- **What we already own:**
  - the 27-ray mark and its Sweep movement
  - Geist Mono
  - Tidal ink and kōwhai
  - the document pages (setup plan, staff guide), which read as real artefacts
  
  A signature should grow from these, not be bolted on.
- **Look outside:** find 4 to 6 reference sites, ideally consultancies or studios, with a clear signature style that isn't template-like. For each, give the URL, one screenshot and the one move worth learning. Don't copy layouts or assets. Brad's rule: "Layouts from Brilliant Noise; words are ours." Anything new must be original.
- **Ask Brad for his own examples.** His standing preference: "When design direction is unclear, ask for examples, references, or visual comparisons before proposing a final answer." Ask once, early, and make it optional.

## Part B. The main visual: what Clarity Engine does
- **Drop the demo as the starting point.**
  - Keep it in the v14 folder as history.
  - In v16, the hero panel is the space to redesign.
  - Write down why it failed (too many parts, four steps with four businesses rotating, a voice key to decode, reading required). The new options must avoid each of these.
- **Prepare at least five genuinely different concepts.** Each needs:
  - the one idea a viewer takes away in 5 seconds
  - what it proves to a nervous owner
  - how it works on a phone
  - motion and sequence: what moves, when, and how a first-time viewer keeps up. `MOVEMENT_RULES.md` is a proposal, not approved; use it as a reference, not a limit. Respect `prefers-reduced-motion` (show a still version that still makes the idea clear).
  - build cost
  - risk of AI-slop clichés
  - the main trade-off
- **Starting points, not a shortlist.** Replace any of them with something better:
  1. **Blur to clear.** One generic AI paragraph comes into focus as a reply that is plainly this business's own. The brand name is Clarity Engine, and this makes "clarity" literal. Risk: it reads as a photo filter if it isn't done with care.
  2. **The rays as the business.** The mark's 27 rays become the parts of a business AI should know (people, voice, files, privacy rules, calendar), drawn together into the centre ring. The idea is one set-up AI that knows the whole business. Risk: an abstract diagram that needs a caption.
  3. **A blank box against a fitted one.** Two chat boxes, as still as possible. One is empty and generic. The other already knows the business name, the services, the voice and the rules. One line under each. Risk: it looks like a product screenshot.
  4. **The five stages as one object.** A single drawn path or document that builds in five marks (Check, setup, training, habits, bigger projects). It shows that we start small and stay. Risk: it turns into a timeline graphic.
  5. **Before and after, on one page.** The setup record from Home, made the hero: the few lines that change, shown large and still. Risk: dry.
  6. **An illustration series.** A small set of drawn scenes in one line style taken from the mark (an owner at a counter, a tradie in a van, an office), each with one plain caption. Risk: cost, and stock-illustration look. Needs an illustrator or a strict hand-drawn SVG style.
- **Show, don't describe.**
  - Build each concept as a static mockup in the real page shell (hero copy, header, tokens), as a lab page in the scratchpad.
  - Screenshot each on desktop and phone.
  - Send them with SendUserFile, a pair per concept.
  - Don't change the v16 pages until Brad picks.
- **Test before choosing, if Brad agrees.** Write a 2-minute test he can run with the same five people: show each shortlisted concept for 5 seconds, ask "What does this business do?" and write down their words. Give him a one-page sheet to fill in. Recommend a finalist only from what they said.

## Part C. The About graphic (the photo comes off)
- **Remove `brad-friis.webp` from About** on desktop and phone. Keep the file in `shared/assets/`. Ask whether the photo should appear anywhere else (Contact, for example). Don't assume.
- **What it must show:** the work behind Clarity Engine, as the story describes:
  - many kinds of NZ business (wineries and manufacturers; shops, cafés and online businesses; tourism operators, tradies and professional firms)
  - the same questions every time (who are your customers, what are they really buying, where's the next opportunity: grow, or narrow down and do it better)
  - AI set up around the answers
- **Prepare at least three options**, with the same notes as Part B. Starting points:
  1. **An industry index.** A typographic composition of the industries, set like a printed index or masthead, with the questions running through it.
  2. **The three questions as a diagram.** Customers, what they buy, the next opportunity, drawn in the same visual language as the main visual.
  3. **A mark-derived graphic.** The rays, each labelled with an industry, meeting at "the same questions".
- **The graphic must match the main visual from Part B,** so pick the two together, or at least check they belong to one family.
- **Credit:** the "Founder, Clarity Engine" line goes with the photo. Ask whether Brad's name stays on About in text, for example in the intro or under the story.

## Part D. The designer's touch: a small visual language
- Propose **one or two signature elements**, used with restraint on all five pages. Options include:
  - a recurring line motif from the rays
  - a distinctive section opener (large Geist Mono numerals, an index line)
  - a type scale with one dramatic size jump per page
  - an image treatment
  - one consistent diagram style
- Show **before and after pairs** for three sections (Home stages, Pricing pillars, Contact) so Brad can see the difference.
- **Check against the rules:**
  - Archivo 700 headings (600 for H3 and card titles), tracking no tighter than -0.02em, body 17px, leads 500 at 20px or more
  - Tidal ink and kōwhai, with one kōwhai moment per view
  - Phosphor bold icons only, and only where they add meaning
  - no gradients, glows, shadows, bounces, parallax or glassmorphism
  - no card soup, no template look
- If the proposal needs a colour from the document palette (lilac, mint, yellow) or a new one, say so plainly and show it. Colour isn't fixed (strategy, section 7), but it's Brad's call.

## How to run the session
- **Open with a short message:** what you'll do (assess, show options, Brad picks, then build), and roughly how long it will take.
- **One topic per turn:**
  1. Part A result and the reference request
  2. Part B concepts
  3. Part C options
  4. Part D proposal
  5. the full change list to approve
- **Questions:** at most four at a time. Use AskUserQuestion with two to four options, the recommended one first and marked "(Recommended)", each with a one-line trade-off. Every question names the section, why it matters to a visitor, your recommendation and its main trade-off.
- **Images:** Brad reads in the Claude app, often on his phone. Send screenshots before asking.
- **Probe vague answers.** "Feels off" becomes a specific change. If his pick would make the site worse, say so plainly and suggest something better.
- **Write answers down as you go,** word for word, in `12_Business/Marketing/WEBSITE_V16_NOTES.md`. Commit and push after each topic. The session may restart without warning (v15 had several container restarts). Local servers die on restart, so check the port before screenshotting.
- **Brad's preferences:** direct, no praise, no filler. Explain the what, how and why in short bullets. Point out weaknesses in his prompts and ideas when you see them.

## Copy style (unchanged)
- **NZ English;** no em dashes; no emojis. "Clarity Engine" or "we" for the business; "I" for Brad and the work he does.
  - Exception: About's story and "Where we work" have no "I" (Brad, v15).
- **Short sentences** and real work words: quotes, emails, invoices, rosters. Never "leverage", "transform" or "productivity".
- **Headings are statements with a full stop.** Section leads stay within 18 words.
- **Never invent** clients, prices, reviews, figures or promises.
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

## Brad's decisions so far (do not reopen)
- **Look:** Archivo and Geist Mono. Tidal ink and kōwhai. Headline first on phones.
- **Names:**
  - The product is "AI Clarity Check".
  - Stages: AI Clarity Check, Tailored setup, Hands-on training, Building good habits, Bigger AI projects.
  - Menu: How we work, AI Clarity Check, Pricing, AI Insights, About, Contact.
  - Button: "Book a free chat".
- **v15 copy** is approved as applied. That includes:
  - the "Get in touch" form (design A, "How can we help?")
  - the About story
  - "Where we work" (single statement)
  - the Pricing promises
  - "two weeks"
  - no reply-time promise
  - the quote within two working days
- **Hero copy:** "Your team already uses AI. Is it set up for your business?" stays. Only the visual beside it changes.
- **Prices:** none on the site.

## Rules (unchanged)
- No impeccable, no TypeUI.
- `shared/copy-bn.js` and `shared/preview.js` are mockup tooling. Delete both before launch.
- **Icons:** Phosphor bold only, as an inline SVG sprite at the top of each page. Get them from `npm pack @phosphor-icons/core@2.1.1` (`assets/bold/<name>-bold.svg`).
- **Images and illustrations:** original only. No stock "team meeting" photos and no AI-generated people. Hand-built SVG is fine.
- **Facts:** McKinsey figures stay [VERIFY]. Reviews are made up, so the published preview shows the marker.

## How to check and publish
1. **Serve:** `cd 01_Brand_System/Website_Mockup_v16 && python3 -m http.server 8813` (restart it after any container restart).
2. **Check:** `node 12_Business/Marketing/site-check.js <scratchpad>/check http://localhost:8813`. It covers all five pages at 1440 and 390. Every word limit must pass, overflow must be 0, and there must be no console errors.
3. **Screenshots:**
   - Add `?bar=0`.
   - Set `.site-header{position:static}` before element screenshots, or the sticky header covers the section.
   - Use `deviceScaleFactor: 2` for anything Brad sees.
4. **Text check:** don't strip SVGs with a greedy regex when reading page text. In v15 that hid list items and led to a wrong question. Read the raw HTML.
5. **Prepare:** `python3 12_Business/Marketing/site-publish-prep.py 01_Brand_System/Website_Mockup_v16 <scratchpad>/pub "Clarity Engine Website v16"`
6. **Publish:** publish `<scratchpad>/pub/page.html` with `root` set to `<scratchpad>/pub`. In `files`, list the other four pages, the changed `shared/` files and any new assets. Never map `index.html`.
7. **Finish:** commit, push, open a draft PR, write a checkpoint, and add a status line here.

## Still open for launch (not this session unless Brad says)
- Build the quiz, or remove its button.
- Form sending:
  - a Cloudflare Worker with `send_email` and Turnstile (recommended: free, but beta)
  - or Formspree
  
  Research is in the v15 notes.
- Open the McKinsey PDF and confirm the three figures.
- Hide the made-up reviews.
- Make Brad's written terms match "stop after any stage" and "no lock-in".
- bradfriis.com:
  - remove "Available for commercial roles"
  - align the Clarity Engine description
- Choose a real host (Cloudflare).
- Update `WEBSITE_STRATEGY_V2.md` stage 2 for email and calendar.
- Delete `preview.js` and `copy-bn.js`.

## Status
- 4 Nov 2026: prompt written. Not started.
- 5 Nov 2026: part 1 done (offer rewrite, About). Checkpoint `00_Governance/Sessions/Checkpoints/2026-11-05-WEBSITE_V16_OFFER_REWRITE.md`. Hero work continues in `00_Governance/Sessions/Prompts/2026-11-05-WEBSITE_V16_HERO_CONCEPTS.md`.

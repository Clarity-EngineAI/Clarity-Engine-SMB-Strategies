# Clarity Engine website and marketing strategy, version 2

**Status:** Review. Not approved. Task CE-WEBSTRATEGY-V2, written 4 November 2026.
**Replaces nothing yet.** The approved v1 (`WEBSITE_STRATEGY.md`, D-WEBSTRATEGY-20261029-4200) stays in force until Brad approves this version. Where this file is silent, v1 still applies.
**What approval would allow:** design exploration (mockups) built on this strategy, and the build tasks listed in section 12. It would not approve any price, going live, a new paid tool, an email service or a colour palette.
**Pictures:** `WEBSITE_STRATEGY_V2_DIAGRAMS.html` (same folder).

## In plain words

- Clarity Engine is a person-led AI setup and training service for NZ businesses of 1 to 30 people.
- The site's job is to show five things a nervous owner cannot see today: how we get to know the business, what gets set up, how people are trained, how we stay until it sticks, and what bigger work comes later.
- It proves this with one walkthrough for a building company. The visitor sees a generic AI email next to one written in the builder's voice, the builder's quote-to-invoice work rated step by step for how well AI fits, and the real documents the builder receives.
- The first free step is a short quiz that tells visitors where they stand and tells Brad who is a good fit. A "Book a free intro" button stays on screen the whole way down.
- The look has to be rethought from scratch to a high-end agency standard. This file sets what the site must say and prove. The next task works out how it looks.

Where a line says "Brad, 4 Nov 2026", it is Brad's answer in chat on that date. Everything else cites a file.

---

## 1. What Clarity Engine is

**For a business owner, in one paragraph:**
Clarity Engine helps NZ businesses use AI properly. We start by learning how your business really works, from you and your staff. Then we set up the AI tools you already use (ChatGPT, Claude, Gemini or Copilot) so they know your business, sound like you and keep private information private. We train your people hands-on, in groups or one to one, on the work they actually do. We check in every week while new habits settle, and we write down the steps so they stick. Once everyone is confident, we help with bigger jobs. You work with Brad, in person in Auckland or by video anywhere in NZ.

Sources: the stages (Brad, 4 Nov 2026, prompt `00_Governance/Sessions/Prompts/2026-11-04-WEBSITE_STRATEGY_FULL_REVIEW.md`); the staff form (`02_Discovery/CE-005_FACILITATOR_GUIDE.md`); group or one-to-one, weekly check-ins, in person or video (Brad, 4 Nov 2026).

**Against "just buy ChatGPT":** a subscription gives you a blank box. Without setup, everyone uses it differently, it doesn't know your business, it writes like everyone else's AI, and nobody has decided what must stay out of it. We set the tool up to fit your business and teach your people.

**Against generic AI agencies:** many sell automation first, or workshops with no follow-up (v1 peer scan, `WEBSITE_STRATEGY.md` section 3, "What others do"). We start with your people and safety, stay weekly while it beds in, and only build bigger automation once the basics work. We are independent of the AI companies, so we can say "works with", never "partner".

## 2. Ideal customer

**Who:** the owner or manager of an NZ business with 1 to 30 staff (Brad, 4 Nov 2026). They can see AI could help but don't know how to start, and they want a real person to help, step by step (Brad, prompt). The manager often checks, and staff carry the habits (v1, section 2).

**Where:** Auckland in person, the rest of NZ by video (Brad, 4 Nov 2026).

**What worries them** (from v1 section 2 and the discovery forms' own questions in `02_Discovery/Client-facing/Staff_Discovery/`):
- "My staff are already pasting things into ChatGPT and I don't know what."
- "I tried it and it wrote rubbish that sounds nothing like us."
- "I don't have time to learn this, and I can't tell which tool is right."
- "I don't want to pay for something that sits unused."
- "Is my customer information safe?"

**What makes them book:**
1. They see their own kind of work in the example (a trade, an office, a service business).
2. They see the difference between generic AI output and output that sounds like them.
3. They can tell what happens first, and that nothing changes without their say-so.
4. They see a real person and a real place.
5. They see that other owners rate it (the review strip, once real reviews exist).
6. There is a small first step that costs nothing: the quiz, a cheat sheet or a free intro.

**Who is a poor fit** (the quiz should notice): large firms needing enterprise IT projects, anyone wanting only an automation build with no training, and anyone wanting AI to make customer, financial or staffing decisions without a person checking.

## 3. The offer: five stages

The site shows five stages. They hold the approved order (assess, make safe, train, then workflows: `WEBSITE_STRATEGY.md` section 8 "Already approved", A3) and add one new stage, Settling in.

**Conflict check:** none breaks an approval. "Assess" becomes Understanding. "Make safe" sits inside Alignment, which also covers tuning the setup and the AI policy. "Train" is Hands-on training. "Workflows" becomes Bigger AI work, still scoped and quoted separately (`AGENTS.md`, Stage One direction). Settling in is new. It takes over the "monthly support across at least six months" already in Stage One and gives it a shape. **Weekly versus monthly:** Brad says weekly check-ins (4 Nov 2026), while Stage One says monthly support. Recommended: weekly check-ins during Settling in (first weeks), then the approved monthly support after that. Brad to confirm (section 14, D3).

The stages must not appear as a numbered 1-2-3-4-5 strip (fixed rule, prompt). How to show them is in section 6.

### Stage 1. Understanding
- **What happens:** the owner fills in the owner form, and each staff member fills in a shorter staff form on their own. Then a conversation. We learn the business, the people, the accounts and tools, what must stay private, how AI is used today, and where work is slow or repetitive.
- **Client gets:** a clear picture of where they stand, and a written setup plan.
- **Afterwards they can:** see exactly what will be set up and why, before anything changes.
- **Status:**
  - Owner form: exists (`02_Discovery/Internal/Full_Discovery/AUDIENCE_FORMS.md`, owner v0.4).
  - Staff form: exists (staff v0.2, `02_Discovery/Client-facing/Staff_Discovery/START_HERE.html`).
  - Setup plan output: exists, format approved 3 Nov 2026 (branch `claude/form-platforms-chatgpt-20261030`, `.../CE-FORM-SETUPPLAN-20261103/REVIEW.md`).
  - Gap to note: the form tool only imports owner forms so far (`08_Workflows_and_Prompts/Discovery_Pack_Tool/README.md` line 27: "Staff/full forms ... are unsupported").

### Stage 2. Alignment
- **What happens:** we agree what to set up and why, and who must approve each step. Then we set up the AI accounts safely: privacy and training settings, sharing, memory, business instructions, projects with the right files. The setup is tuned to the business's voice and work. We recommend an AI policy: what goes in, what stays out, who checks.
- **Client gets:** a safe, tuned AI setup, a recommended AI policy, and a record of what was changed.
- **Afterwards they can:** use one setup the same safe way across the team, with AI that knows the business and writes like it.
- **Status:**
  - Safety checks: exist (`03_Security/CE-004_SECURITY_BASELINE.md`, checks S01 to S10).
  - Safe setup order (protect, then how it works, then apps): exists in the setup plan output (REVIEW.md above).
  - AI policy: **missing** (`12_Business/Operations/README.md` line 7: "To do, not yet written: the AI policy."). Brad approved listing it on the site and building it next (4 Nov 2026). It must exist before launch.

### Stage 3. Hands-on training
- **What happens:** training on the business's own tasks and its chosen tool, in group sessions or one to one, whichever the first consultation shows is needed (Brad, 4 Nov 2026). Training is matched to each role and to where people are struggling. Every staff member gets a short user guide.
- **Client gets:** trained staff, user guides for each task, and a skills check showing who needs what.
- **Afterwards they can:** use AI for real daily work and check what it produces.
- **Status:**
  - Lesson menu and the Do this, Check this, Expected result format: exist (`11_Training_and_Adoption/TRAINING_ELEMENTS.md`).
  - Training plan output: planned (branch `.../CE-FORM-PLATFORMS-MACWIN-20261030/OUTPUTS_PLAN.md`, output 2).
  - Staff skills check: planned (`.../CE-FORM-STAFFCHECK-20261102/STAFF_CHECK_STRATEGY.md`).
  - Not yet done with a client: "No client lesson, learning pack or ongoing support trial was performed" (`11_Training_and_Adoption/User_Guide/training-and-support.md`).

### Stage 4. Settling in (working name)
- **What happens:** weekly check-ins while new habits form. What works gets written down as short "how we do it here" steps for each task, so it becomes the normal way of working. The staff skills check is repeated at about six weeks to show progress.
- **Client gets:** weekly support, written how-we-do-it steps (operating procedures), and a progress check.
- **Afterwards they can:** keep going without us, because the steps are written and the team is confident.
- **Status:**
  - The stage as a whole: **missing**, a new design (Brad, 4 Nov 2026).
  - Six-week recheck: planned (`STAFF_CHECK_STRATEGY.md`).
  - Per-task guides: method exists (`training-and-support.md`).
  - Weekly check-ins and the procedure format: not designed.
- **Name:** "Settling in" is a working name. Brad's preferred direction is "Onboarding and Training", which would need stage 3 renaming. Further exploration is recorded as task B8 in section 12.

### Stage 5. Bigger AI work
- **What happens:** once everyone uses AI with confidence, we look at larger jobs: connecting AI to other business tools, automating repeated work and managing workflows. Each is scoped and quoted on its own.
- **Client gets:** a workflow map of their main work, rated for how well AI fits each step, and a roadmap of bigger jobs worth doing.
- **Afterwards they can:** pick the next job knowing what it involves and what stays with people.
- **Status:**
  - Separately scoped work: approved (`AGENTS.md`).
  - Workflow sequences: planned, not built (`OUTPUTS_PLAN.md`, output 3).
  - AI-fit rating: **missing**, new in this strategy (section 5).
  - Roadmap format: exists (`02_Discovery/Review/CE-S219-PLAN-EXAMPLE-20261022-d4b8/ROADMAP.md`).

## 4. Messaging

**Core message (Recommended):**
> AI that knows your business, set up safely and taught by a real person.

**Supporting points:**
1. **We start with your business, not the tool.** Owner and staff tell us how work really gets done.
2. **Safe before clever.** Private information stays out. People check and decide.
3. **It sounds like you.** Your setup knows your business and writes in your voice, not generic AI.
4. **Hands-on, with your people.** Groups or one to one, on your real work, with a guide for each task.
5. **We stay until it sticks.** Weekly check-ins, written steps, then bigger work when you're ready.

**Tone:** lively, warm and plain, like a capable friend who knows the tools. Confident without hype. Light humour is welcome about everyday work (the 9pm quote, the inbox). Never about privacy, money or staff decisions (`AGENTS.md`, Stage One direction).

**Copy rules (website, socials and email all follow these):**
1. One idea per line. Short sentences. NZ English, metric, no em dashes, no emojis.
2. Say what the reader gets, then how. "Your quotes go out the same day" before "AI drafts the wording".
3. AI "can help", never "will". No promised time savings or results unless measured and approved.
4. Use real work words: quotes, site notes, invoices, rosters, emails. Not "productivity", "leverage" or "transform".
5. "Works with" next to AI logos, never "partner" or "certified".
6. Never invent clients, quotes, reviews, prices or numbers. Reviews appear only in the reviewer's exact words, with permission.
7. Name Brad. "We" for Clarity Engine, "You work with Brad" where it's personal (Brad, 4 Nov 2026).
8. Every page, post and email ends with one clear next step.
9. Check copy against the AI-tells list (section 13) before it goes out. Our own words must never read like AI wrote them.

## 5. The worked example: a building company

**What Brad asked:** show the workflow sequences the form produces, ranked for how suitable each step is for AI, and the depth of what is delivered (prompt, point 4).

**The honest position today:**
- The form tool does not yet produce workflow sequences. They are output 3, planned and not built (`OUTPUTS_PLAN.md`; checkpoint `00_Governance/Sessions/Checkpoints/2026-11-03-SETUPPLAN_OUTPUT1_BUILT.md`, on branch `claude/form-platforms-chatgpt-20261030`).
- There is no AI-suitability rating anywhere. The closest thing is a review order in `02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/outputs.py`: process first, then existing tool, then AI, then automation.
- The existing report already records, for each task: who does it, the tool, checks, approvals, handovers and gaps (same file, `_workflow_text`).

So the example has to be built. It will be truthful if it follows the real output format and claims nothing beyond it.

**How it's presented (Brad, 4 Nov 2026):**
- A building or construction company, shown as a walkthrough for that type of business. Heading idea: "For a building company, it looks like this."
- No "sample" or "mock" badge, and no client name, client quote or results that suggest a real client. It describes how the service works for that kind of business, so it reads as genuine without claiming a client that doesn't exist. This keeps it within the Fair Trading Act (section 9).

**The workflow to show: from enquiry to paid invoice.** Builders recognise every step. Steps, each with an AI-fit rating:

| Step | Who | Rating | Why |
|---|---|---|---|
| Enquiry comes in (phone, email, web) | Office | Fit with checks | AI drafts a friendly reply in the company's voice; a person reads it before it goes. |
| Site visit and measure | Builder | Keep human | Judgement on site. AI has no part here. |
| Turn site notes into a tidy job note | Builder | Good fit | AI turns a voice memo or rough notes into a clear note. Builder checks measurements. |
| Price the job | Owner | Keep human | Pricing is a business decision. Use the estimating spreadsheet or software first. |
| Write the quote letter and scope | Office | Fit with checks | AI drafts scope wording from the job note. Owner checks inclusions, exclusions and price. |
| Follow up quotes with no reply | Office | Good fit | AI drafts the follow-up; a person sends it. |
| Variations during the job | Builder, office | Fit with checks | AI drafts the variation note; client sign-off stays with people. |
| Invoice and payment reminders | Office | Existing tool first | The accounting software already does this. No AI needed. |

**The three ratings** (new, working labels for Brad to approve):
- **Good fit:** AI drafts, a person checks quickly.
- **Fit with checks:** AI drafts, a named person checks facts, money and promises before anything is sent.
- **Keep human:** judgement, money decisions or client commitments. AI stays out. ("Existing tool first" appears where software the business already pays for already does the job.)

The rating comes from the existing review order (process, then existing tool, then AI, then automation) and the 13-point risk review already in `outputs.py`. It does not replace them.

**The depth, shown on click:** a visitor taps any step and sees what the real output records: what goes in, what comes out, who checks, what stays private (for example client addresses stay in the job system), and what happens if it's wrong. This shows the depth Brad wants without a wall of text.

**Same builder, two emails (the AI slop vs Clarity Engine contrast):** a customer asks when their deck quote will be ready.
- *Generic AI, untuned:* long, over-polite, American spelling, empty phrases ("I hope this message finds you well", "we are thrilled"), and a promise the builder never made.
- *Their tuned setup:* short, plain Kiwi tone, the builder's own sign-off, an honest timeframe taken from the job note, and nothing promised that wasn't agreed.
- Final wording is written in the design stage, from a voice guide built for the walkthrough builder, then checked with the stop-slop skill. These are made-up emails for a type of business, not a client's.

**What it is built from:**
- the setup plan output (exists)
- the workflow-sequence output (to build, B2)
- the AI-fit rating (to approve and build, B2)
- the AI policy (to write, B1)
- the staff guide format (exists)
- the staff skills check (planned)

The walkthrough's "What you receive" shows all five as page previews (Brad, 4 Nov 2026). None can go live until it exists in its real form.

## 6. Ways to present it (toolbox for the design stage)

Each idea notes what it proves to a nervous owner, what it costs, and the risk of it looking like AI slop. The design stage picks and combines. They are not all meant to be used.

1. **Slop versus tuned email.** A toggle or side-by-side, with the generic version's problems lightly marked (wrong spelling, empty phrases, invented promise).
   - Proves: setup makes a visible difference, in seconds.
   - Cost: low.
   - Slop risk: low if the marks are specific. High if it becomes a generic "before/after" card.
   - Research: no consultancy site found with a hands-on "your voice" demo, so it can set us apart (web research, 4 Nov 2026, Jasper and Grammarly cited as product examples).
2. **Built-in chat screens, typed out.** A tool-neutral chat window built in the page (not a screenshot), showing a real task being asked and checked. "Works with" logos sit beside it (Brad, 4 Nov 2026).
   - Proves: this is everyday and simple.
   - Cost: medium.
   - Slop risk: medium. Avoid a blinking cursor and sparkle icons, which are known AI tells.
3. **Interactive workflow map.** The builder's steps as a horizontal sequence, coloured by rating, with each step opening its detail.
   - Proves: depth and judgement, and that we know when AI should stay out.
   - Cost: medium to high.
   - Slop risk: low. It's specific content.
4. **"What you receive" document fan.** Real page previews of the setup plan, workflow map, AI policy and a staff guide. Each opens to a readable page.
   - Proves: there's real work behind the price.
   - Cost: medium. Needs the real documents.
   - Slop risk: low.
5. **Stages without a numbered strip.** Options:
   - a pinned scroll, where each stage swaps in its real document or screen
   - stages as named services, each with its own short page
   - a timeline drawn as the client's weeks ("Week 1: we listen")
   - Research: a pinned scroll only looks premium when each step shows a real artefact (web research, Framer pattern note).
6. **Messy to clear.** One real-looking artefact (a job list, an overflowing inbox) settles into a clear rated workflow card as the visitor scrolls.
   - Brad partly agrees with the principle (4 Nov 2026).
   - Slop risk: medium to high. The "untangled line" is close to stock-footage cliché. Only worth doing with a real artefact.
7. **The quiz as an experience.** One question per screen, quick taps, a result card at the end.
   - Proves: we listen first, and they learn something before talking to anyone.
   - Cost: medium. Needs the email tool for the full report.

## 7. Showing what Clarity Engine does, visually: three directions to test

Brad has not chosen a first screen (4 Nov 2026). These go into the design stage as three mockup directions, judged side by side:

- **A. "Sounds like you."** The first screen leads with the slop versus tuned contrast. Fastest to understand, and it shows writing only.
- **B. "What you receive."** It leads with the real documents fanned out under the headline. It shows depth and value, and moves less.
- **C. "From busy to clear."** It leads with the builder's day turning into a rated workflow. It shows the method. Highest effort and highest cliché risk.

Each direction still carries the other two further down the page. The design stage tests each with the existing palette first: the Kōwhai kit, plus the guide colours lilac `#cec8f4`, mint `#c5e5cb` and yellow `#ffd64e` from `01_Brand_System/Current/GUIDE_AND_DOCUMENT_STYLE.md`. Brad's verdict: these colours worked in the form and guides but "never translated well to the website" (4 Nov 2026). Colour is therefore not fixed, and the palette may change after trying new ideas.

## 8. Site map and journey

**Fixed site-wide elements:**
- **Floating "Book a free intro" button**, always on screen as people scroll (Brad, 4 Nov 2026). Hidden on the booking page. On phones it sits at the bottom edge and never covers text.
- **Header:** How we work, For your AI tool (drop-down: ChatGPT, Claude, Gemini, Copilot, Grok), AI Insights, How we quote, About, then a "Where do you stand?" quiz link.

**The ladder of asks** (replaces v1 section 4 order):
1. **Quiz** (main free step, new). Visitor gets a short result. Leaving an email gets the full report and a cheat sheet, and sends Brad their answers.
2. **Cheat sheet** (kept, now offered in the quiz result, tool pages and AI Insights posts) (Brad, 4 Nov 2026).
3. **Free intro call** (approved, v1 rung 2). Floating button plus the end of every page.
4. **Understanding** (the paid start, fixed quote after the intro).
5. **Alignment, training, Settling in** (Stage One setup and education, then support).
6. **Bigger AI work** (separately scoped).

**Pages** (each with one job, who arrives, what they see, the one ask):

1. **Home.**
   - Job: show who it's for, what happens, the difference it makes, and that a real person does it.
   - Arrives: Google, LinkedIn, a referral.
   - Screens, in order:
     1. **Who it's for and what we do.** The approved first words (D-FIRSTWORDS-336-9d2c) are the starting point, with the hero visual from section 7. "Works with" logos.
     2. **The difference:** slop versus tuned.
     3. **How we work:** the five stages (section 6, idea 5).
     4. **"For a building company, it looks like this":** the workflow map.
     5. **What you receive:** the document fan.
     6. **Safe before clever:** what stays private, the AI policy, people decide.
     7. **What people say:** the review strip.
     8. **Where do you stand?** The quiz invitation.
     9. **You work with Brad:** photo, Auckland or video.
     10. **Close:** book a free intro, or start with a cheat sheet.
   - One ask: the quiz (early), then book (late). The floating button is always there.
   - Kept from v1: the people picture full width, Brad's photos, no text-only screens, no button that repeats the next heading.
2. **How we work** (rewrite of `services.html`).
   - Job: explain the five stages in more depth.
   - Each stage covers: what happens, what you get, what you can do afterwards, and one real document preview. Group or one-to-one training explained. Bigger AI work explained as later and separately quoted.
   - Ask: book a free intro.
3. **How we quote** (replaces `pricing.html`, Brad, 4 Nov 2026).
   - Job: remove price worry without numbers.
   - Covers: a fixed quote after Understanding; what changes the quote (team size, tools, how many tasks); Settling in and monthly support agreed separately; bigger work quoted per job. No figures.
   - Ask: book a free intro.
4. **Quiz** (new).
   - Job: help the visitor see where they stand, and flag good-fit prospects to Brad.
   - Ask: email for the full report.
   - Name and questions are decided in the design stage (task B3). Frame:
     - **Question areas:** team size; which AI tools are used and on which accounts; whether staff use personal accounts; whether there are rules on what goes in; how confident the team is; which work is slow or repetitive; what they want first.
     - **Prospect signals for Brad:** 1 to 30 staff; already paying for or trying AI; no rules yet; wants hands-on help; NZ based.
     - **Result:** a short, kind, specific summary. The full report needs an email.
     - **Privacy:** answers are stored only with consent. Needs the privacy page and email tool first (v1 section 7).
5. **For your AI tool** (five pages, `setups/*.html`, kept from v1).
   - Job: meet visitors who search by tool.
   - Each shows a built-in screen for that tool's task, what we set up for it, and its cheat sheet.
   - Ask: cheat sheet, then intro.
6. **AI Insights** (blog, renamed from Field Notes, Brad, 4 Nov 2026).
   - Job: answer the questions owners search for and give LinkedIn something to link to.
   - Keep the three existing articles.
   - Ask: the quiz at the end of every post.
7. **Cheat sheets** (kept, `resources/*`).
   - Ask: email for the PDF, then the quiz.
8. **About.**
   - Job: put a trusted face on the service.
   - Covers: Brad's photo (from bradfriis.com for now, Brad, 4 Nov 2026), Auckland in person and NZ by video, why Clarity Engine exists, the values from v1.
   - Brad's background is a placeholder until a short story session (Brad, 4 Nov 2026).
   - Ask: book a free intro.
9. **Contact.**
   - Job: the booking link and a short enquiry form for people who won't book.
10. **Privacy.**
    - Must be done before the quiz and email go live (v1 section 5.9).

## 9. Proof and trust

**What can honestly be shown now:**
- the five stages and real document formats that exist (section 3)
- the safety approach
- "Works with" logos
- Brad's real name, photo and location
- the builder walkthrough, framed as a type of business

**What cannot be shown yet:**
- reviews
- client names or the BOOST pilot (pilot evidence only, `AGENTS.md`)
- results or prices

**Review strip** (Brad, 4 Nov 2026):
- A row of cards styled like Google reviews. Each card has 5 gold stars, a short excerpt, the reviewer's first name and business type, and a date.
- Gold is used only for the stars. This reopens v1's ink-or-teal star rule (`WEBSITE_STRATEGY.md` section 11, item 8).
- The design stage uses placeholder text. **The live site shows reviews only once real ones exist.** A made-up review on a live site would almost certainly mislead under the Fair Trading Act. Bachcare was fined $117,000 for hiding reviews below 3.5 stars ([Consumer NZ](https://consumer.org.nz/shopping/online-shopping/bachcare-fined-for-manipulating-customer-reviews)), and the Commerce Commission says a review must not mislead about the reviewer's overall message ([ComCom](https://www.comcom.govt.nz/business/dealing-with-typical-situations/ensuring-customers-get-a-complete-picture-of-your-online-reviews/)).
- Reviews will come from places other than Google at first, because there is no Google Business Profile yet (Brad, 4 Nov 2026). So each card says where the review came from, and the Google mark and "See all on Google" link appear only on reviews that are really on Google. Google's display rules require the original link and attribution when Google reviews are shown ([Google Places policies](https://developers.google.com/maps/documentation/places/web-service/policies)).
- Rules, kept from v1 and extended:
  - real reviews only
  - written permission
  - exact words
  - an excerpt must not change the overall message
  - show the true count
  - disclose any relationship or incentive
  - never hide lower ratings in a way that misleads

**What to collect:**
- 4 to 5 reviews with permission (expected soon, v1 section 11)
- set up a Google Business Profile and ask reviewers to post there
- Brad's photos
- Brad's story
- the MBIE AI co-funding check (task B7)
- later, with permission, one real client walkthrough

## 10. Socials and email

**Socials.**
- LinkedIn comes first. It's where NZ owners and managers read business advice.
- Each post takes one idea from the site (a slop versus tuned pair, one workflow step and its rating, one safety tip) and links to the quiz or an AI Insights post.
- Facebook, Instagram and YouTube are not set up yet. The site keeps spaces for them (footer icons hidden until live) (Brad, 4 Nov 2026).
- Short built-in-screen clips from the design stage can be reused as Instagram and LinkedIn videos later.
- Detail is a later task.

**Email.**
- Email starts when someone takes the quiz or downloads a cheat sheet and agrees to hear from us.
- First email: their full report or cheat sheet.
- Then, only with their consent, a few short emails: one useful tip each, the builder walkthrough, and one invitation to a free intro.
- Same voice and rules as section 4.
- Needs the email tool and the privacy page (v1 section 7).
- Detail is a later task.

## 11. What changes from v1, what stays, and why

**Stays:**
- the angle (calm, safe start, one person who stays with you)
- the values
- the no-invention rules
- "works with"
- the approved first words as a starting point
- the people picture and Brad's photos
- no numbered strip, no sun or logo backgrounds, no big orange fields
- the "Would you send this?" check idea, which now lives inside the slop versus tuned contrast
- the email law notes
- the privacy page first

**Changes, and why:**
1. **Four steps become five stages, adding Settling in.** Brad's offer now includes weekly check-ins and written steps (4 Nov 2026).
2. **A building-company walkthrough with a rated workflow map.** v1 had no worked example of the method's depth. This was Brad's main complaint.
3. **The quiz becomes the main free step.** Cheat sheets move into its result. The quiz also qualifies prospects (Brad, 4 Nov 2026).
4. **A floating "Book a free intro" button.** Brad found asking for a call on the first screen pushy. A quiet, always-there button keeps the call one tap away without pushing (Brad, 4 Nov 2026).
5. **The Pricing page becomes How we quote.** No prices on the site (Brad, 4 Nov 2026).
6. **The blog is renamed AI Insights** (Brad, 4 Nov 2026).
7. **Reviews become Google-styled cards with gold stars.** This reopens v1's star colour rule (Brad, 4 Nov 2026).
8. **The look is fully rethought to a high-end agency standard,** with TypeUI used actively (section 13). v9 and v10 kept the same structure and changed only colour or layout (`00_Governance/Sessions/Checkpoints/2026-11-04-WEBSITE_MOCKUP_V10_THREE_BUILT.md`).
9. **Socials name LinkedIn first,** with spaces kept for others.

## 12. Before launch: things that must exist

Each item is a separate task, built in this order. Each is reviewed by Brad.

- **B1.** AI policy template (Alignment). Missing.
- **B2.** Workflow-sequence output and the AI-fit rating (Bigger AI work and the walkthrough). Planned and missing respectively.
- **B3.** Quiz name, questions, scoring and prospect signals.
- **B4.** Email tool choice and privacy page update (v1 open items).
- **B5.** Google Business Profile and real reviews with permission (Brad).
- **B6.** Brad's photos and a short story session.
- **B7.** MBIE AI co-funding check. Mention it only if it really applies (Brad, 4 Nov 2026).
- **B8.** Stage 4 name exploration ("Settling in" versus "Onboarding and Training"), and the design of weekly check-ins and the how-we-do-it step format.
- **B9.** Staff skills check build (planned).
- **B10.** Retire the old colours (Chalk, Mist, Foam) still in the live working copy's `style.css` once a palette is chosen.

The design stage can start before these exist. It uses placeholders in mockups only.

## 13. Brief for the design stage (next task)

**The bar:** lively, vibrant, professional, trustworthy; it looks like a high-end design agency built it (Brad, 4 Nov 2026).

**Steps:**
1. **Reference shortlist.** Gather 8 to 10 live high-end agency and service sites and show Brad screenshots. He picks what feels right before any design (Brad, 4 Nov 2026). Candidates to check live first: Pentagram, Locomotive, Koto, Linear's site, Stripe's site, Basecamp, plus 2 or 3 NZ studios.
2. **TypeUI, actively** (authorised by Brad, 4 Nov 2026, for mockups only):
   - Use the section catalogue (hero, reviews, FAQ, features, navigation), the design-system tools and the generation workflow to produce starting sections.
   - Use its components for UI examples and sequences, motion, distinctive buttons and drop-down menus.
   - Rebuild each to our standard.
   - Nothing reaches the live site without Brad's choice.
   - The TypeUI connection must be re-authorised through `/mcp` first.
   - TypeUI's own note says to use one design skill. Our rule is to judge with impeccable (memory note, design reviews). Recommended: TypeUI for generating, impeccable for judging.
3. **Three hero directions** (section 7) as full home-page mockups, each using the presentation ideas from section 6.
4. **Colour:** first try the existing palette properly (Kōwhai kit plus the guide colours), then propose changes only if it still fails.
5. **Judge each mockup:** impeccable audit, distill, polish and harden; contrast checks; phone width; the nervous-owner read.
6. **Anti-slop list.** None of these:
   - purple gradients
   - glass effects
   - glow
   - gradient text
   - sparkle icons
   - identical card grids or nested cards
   - icon tiles above headings
   - small badge pills above the headline
   - tiny numbered section labels
   - bouncy motion
   - blinking cursors
   - endless logo marquees
   - stock illustrations
   - generic claims

   Source: the impeccable slop catalogue (https://impeccable.style/slop) and design commentary from the web research. Removing a tell is not enough: replace it with something specific to Clarity Engine.

## 14. Decisions for Brad

Each has a recommendation. Brad confirms or changes.

- **D1. Approve this strategy.** It allows the design stage and tasks B1 to B10. Prices, go-live, colours and new tools stay unapproved.
  *Recommended: approve.*
- **D2. Core message:** "AI that knows your business, set up safely and taught by a real person."
  *Recommended: approve as the working line.* The design stage may tighten the words.
- **D3. Weekly, then monthly.** Weekly check-ins during Settling in, then the approved monthly support.
  *Recommended: approve.* Con: weekly time is costed in the quote, and the length of the weekly period still needs setting.
- **D4. AI-fit ratings:** Good fit, Fit with checks, Keep human, plus "Existing tool first".
  *Recommended: approve the labels for the walkthrough and B2.*
- **D5. Floating button wording.** The approved last-screen words are "Book a 15-minute intro" (D-FIRSTWORDS-336-9d2c). Brad called it "Book a free intro".
  *Recommended: "Book a free intro" on the floating button.* Con: it doesn't say how long the call is.
- **D6. Build order:** design stage next, with B1 (AI policy) and B2 (workflow output) in parallel as their own tasks.
  *Recommended: approve.*

## Sources checked for this version

- **Files:**
  - prompt `00_Governance/Sessions/Prompts/2026-11-04-WEBSITE_STRATEGY_FULL_REVIEW.md`
  - `AGENTS.md`
  - `12_Business/Marketing/WEBSITE_STRATEGY.md`
  - discovery and form files and outputs plan (paths in section 3)
  - `03_Security/CE-004_SECURITY_BASELINE.md`
  - `11_Training_and_Adoption/` files named in section 3
  - `12_Business/Operations/README.md`
  - `01_Brand_System/Current/GUIDE_AND_DOCUMENT_STYLE.md`
  - v10 checkpoint
- **Web research, 4 Nov 2026** (URLs inline):
  - Waboom, Section AI, Linear Method, Ramotion process
  - Commerce Commission, Consumer NZ, Google Places policies
  - impeccable slop list, Nielsen Norman Group on sparkle icons
- **Not checked:**
  - the Commerce Commission's 2019 review infographic itself
  - the MBIE co-funding pilot
  - whether a hand-built Google-styled card raises trademark issues (avoid the Google logo unless the review is on Google)
  - the reference sites in section 13 (to check live)
- **No reader trial:** no owner has read this page.

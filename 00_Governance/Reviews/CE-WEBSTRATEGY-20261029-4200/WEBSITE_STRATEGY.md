Current copy: 12_Business/Marketing/WEBSITE_STRATEGY.md

# Clarity Engine website strategy

In plain words: this is the plan every website change must follow from now on, so nothing is a guess. It builds nothing and changes no page.

Status: Approved by Brad on 29 October 2026 (D-WEBSTRATEGY-20261029-4200), together with his answers in section 11. Written 29 October 2026 by Claude for Brad. Task CE-WEBSTRATEGY-20261029-4200.

**What the approval permits:** changing website pages one at a time, in the order in R13, each change shown to Brad before it goes into the working copy.
**What it does not approve:** any price, an email service, going live, the new ideas N1 to N7, or the optional rating line in the home first screen (it would change D-FIRSTWORDS-336-9d2c). Brad's words: "Approved: the strategy with my answers in section 11." (chat, 29 October 2026). Pictures of the plan are in `WEBSITE_STRATEGY_DIAGRAMS.html` (same folder).

How to read it: each decision is marked **Already approved** (with its ID), **Recommended** (my advice, not approved) or **New idea** (not in any earlier plan). Facts I checked are marked as checked. Page names match the working copy `01_Brand_System/Website_v8_1_TypeUI_Working_Copy/`.

---

## 1. Purpose of the site

**One sentence:** help a small New Zealand business owner feel safe enough to talk to Brad, and keep in touch with the ones who are not ready yet.

The site does three jobs, in this order:
1. Show the owner that Clarity Engine is a calm, safe way to start with AI (not a sales pitch, not a tech lecture).
2. Give something useful for free, so a person who is not ready still takes one small step (a cheat sheet for the AI they use).
3. Make it easy for a ready person to book 15 minutes with Brad.

**What success looks like.** Three things Brad can count by hand, with no tracking software:
- Number of free 15-minute intros booked each month.
- Number of people who ask for a cheat sheet by email and agree to hear from Brad.
- Of those, how many later book an intro.

I have not set targets. Any number I picked would be invented. Suggested: count for the first three months, then Brad sets targets from what actually happened. Recommended.

**Today's honest position (checked 29 October 2026).**
- The site is not live. `robots.txt` blocks all search engines ("Local review concept"). Nobody can find it yet.
- No email address is collected or sent anywhere. Both forms are in "preview" mode (`config.js`: `guideMode: "preview"`, `enquiryMode: "preview"`).
- Every page sends people to the same booking link: `https://cal.com/brad-friis/ai-for-business`.
- No prices are confirmed anywhere.

---

## 2. Who visits

Three kinds of visitor. They are not equal: the owner pays, the manager checks, the staff member tells the owner.

**The owner (the buyer).** Runs a business with about 1 to 30 people (Brad's first-client range, `CE-005_SERVICE_AND_DISCOVERY_PLAN.md`). Busy, curious about AI, a bit wary.
- Wants to know: Is this for a business like mine? What actually happens? What does it cost? Can I trust this person?
- Fears: wasting money, staff putting customer details into the wrong tool, looking behind the times, being sold something technical.
- Wants to do: get a straight answer without feeling stupid.
- Arrives by: Google ("AI setup Auckland"), a blog article, a social video, a referral from another owner. After the site goes live.

**The IT or office manager (the checker).** Often sent the link by the owner.
- Wants to know: Which tools does this work with? What access does Brad need? What stays private? Who owns the accounts afterwards?
- Fears: a stranger getting into company accounts, a mess to clean up, being blamed if something leaks.
- Wants to do: tick off the safety questions, then tell the owner "yes" or "no".
- Arrives by: a link from the owner, or a search such as "is ChatGPT safe for business".

**Staff (the users).** Not the buyer, but they carry the message.
- Wants to know: Can this help me today? Will I get in trouble for using it?
- Fears: getting it wrong, looking silly, being replaced.
- Wants to do: get one useful task working.
- Arrives by: a cheat sheet a colleague shared, or a blog article.

Illustrations of these three journeys are in the diagrams page. They are examples, not real clients.

---

## 3. Marketing angle and values

### What others do (a short look, not a market study)
On 29 October 2026 I read the public pages of six NZ and Australian AI setup and training firms. I read search extracts and a few pages, not whole sites. Sources: Unicorn Factory, GenAI Training NZ, Harkness AI, ELab AI (all New Zealand); AIRE and Flowtivity (Australia).

What I saw:
- **A free first call is normal.** AIRE offers a free 30-minute discovery call. Flowtivity offers a free 30-minute assessment and a free one-hour consult with a named person. Clarity Engine's 15 minutes is lighter than both, which suits a nervous first-timer.
- **Many show prices.** AIRE shows workshops "from $5,500 + GST" and a $2,900 + GST session. Unicorn Factory shows illustrative project prices. Clarity Engine shows none. That is a trust gap, and it is Brad's call (see Open questions).
- **Most sell one-off workshops or large projects.** In what I read, none combined safe setup, team training and monthly support for a very small business in one clear path. That is the gap Clarity Engine fills.
- **Plain comparison articles win attention.** Harkness AI publishes "which AI tool for a NZ business" and NZ-dollar price guides with dates. That is the same ground as Clarity Engine's blog.
- **A named person builds trust.** Flowtivity puts a first name behind the free call. Clarity Engine's site has no photo or bio of Brad today (checked: `about.html` says "Start with Brad Friis" and then says nothing about him).
- **Proof numbers are used.** AIRE quotes "6,000+ trained" and review counts. Clarity Engine has none yet, and must not invent any.

### The angle (Recommended)
**A calm, safe start with AI, with one person who stays with you.**

Why this and not a free YouTube video: a video shows a tool. It does not set up your accounts, check what your staff paste in, or stay around afterwards. Why not a big IT firm: they sell projects and systems; a 10-person business wants someone who explains things plainly and comes back next month.

The order of the work is the angle: **assess, make safe, train, then put it to work** (Brad, 29 October 2026; matches the Stage One direction in `AGENTS.md`). Most others start with tools or tasks. Clarity Engine starts with safety and people. That is the difference to say clearly and often.

### Values the site shows
- People stay in charge. AI helps; a person checks. (Already in the home copy: "Would you send this?")
- Safe before clever.
- Plain words. No jargon, no hype.
- Honest about limits: no promised results, no made-up numbers.
- Independent. Clarity Engine is not owned by or paid by any AI company.

### Tone
Warm, direct, a little dry. Short sentences. Everyday NZ words. A light touch of humour is allowed (`AGENTS.md`), never about private information or big decisions.

### What the site never says
- Prices, dates, savings or results Brad has not confirmed.
- "Partner", "certified" or "approved by" next to any AI logo. Use "works with" only.
- Client stories or quotes that are not real and permitted.
- That AI "will" do anything. It "can help with" things.
- Anything that sounds like a technical manual to a nervous owner.

---

## 4. Key drivers: the ladder of asks

Brad's examples (free cheat sheet for email, free 15-minute fit check, safe-setup consultation) become the first rungs of a ladder. A visitor should always be able to take the next small step, never a leap.

**Rung 1. Free cheat sheet for the AI tool you use.** Status: Recommended as the first rung (Brad's idea; wording of the exact rung is mine).
- Visitor gets: a two-page cheat sheet for ChatGPT, Claude, Gemini, Copilot or Grok, with one task to try and how to check the answer.
- Brad gets: an email address and permission to write to them. Also learns which tool they use.
- Where it appears: the home first screen (the logo row leads to it), a "Free cheat sheets" screen near the end of the home page, each tool page, each cheat sheet page, the guides page, the end of every blog article.
- What happens next: an email with the cheat sheet, then tips (only if they tick the box), then one invitation to a 15-minute intro. See section 7.

**Rung 2. Free 15-minute intro.** Status: Already approved as the words "Book a 15-minute intro" (D-FIRSTWORDS-336-9d2c, last screen).
- Visitor gets: a short, friendly talk about their business and where AI might help. Nothing to prepare. Brad's purpose is to check fit and where they are at.
- Brad gets: a conversation and a feel for whether this is a good client.
- Where it appears: the menu ("Let's talk"), the last screen of the home page, the end of every other page.
- What happens next: Brad's short prep note, the call, a same-day summary. See section 7.

**Rung 3. Safe-setup session.** Status: Recommended; whether it is a separate paid step is Brad's call.
- Visitor gets: help to make their AI use safe: the right accounts, privacy settings, a short list of what goes in and what stays out. This is "assess, then make safe" on its own.
- Brad gets: a first paid job that costs the client less than full setup, and a way to prove his work.
- Where it appears: the services page, the pricing page, and as the likely outcome of the intro call. Not on the home first screen.
- Price: not set. None shown until Brad decides.

**Rung 4. Setup and training.** Status: Already approved as Stage One (`AGENTS.md`, 17 October 2026): initial paid setup and education.
- Visitor gets: the full work in Brad's order (assess, make safe, train, workflows) and the three handover documents (Setup Workbook, AI Configuration Pack, Quick Guide).
- Where it appears: services and pricing pages, the home chapters.
- Price: "fixed quote after discovery" (current pricing page wording). No figures.

**Rung 5. Monthly support.** Status: Already approved as Stage One (at least six months).
- Visitor gets: Brad as their ongoing AI support person.
- Where it appears: services and pricing, one line on the home page.
- Price: "separately agreed monthly fee" (current wording). Retainer terms are still open (`CE-005`).

**Rung 6. Bigger projects.** Status: Already approved as separately scoped work (`AGENTS.md`).
- Visitor gets: connections to their other business tools, custom automations.
- Where it appears: a mention on services only. Not promoted on the home page. Decide each by quote.

### Main ask and second ask, page by page
- Home: first screen = pick your AI (rung 1). Last screen = book a 15-minute intro (rung 2), cheat sheet as second.
- Tool pages: main = free cheat sheet (rung 1). Second = book an intro (rung 2).
- Cheat sheet pages: main = get the PDF by email (rung 1). Second = book an intro (rung 2).
- Guides: main = choose your tool and get the sheet (rung 1). Second = book an intro.
- Blog index: read an article. Article: main = cheat sheet for the tool discussed (rung 1). Second = book an intro.
- Services: main = book an intro (rung 2). Second = see how pricing works.
- Pricing: main = book an intro (rung 2). Second = ask a question (contact).
- About: main = book an intro (rung 2).
- Contact: main = book an intro (rung 2). Second = send a note.
- Privacy: no ask. It exists to build trust and to be legal.

---

## 5. Page by page

There are 21 live pages in the working copy plus one unused article template (22 HTML files; checked with a file count). The 21: home, services, pricing, guides, about, contact, privacy (7); blog index and 3 articles (4); 5 tool pages; 5 cheat sheet pages. This section covers all 21. New pages are listed at the end.

Rules for every screen (Recommended; the first three come from Brad's own feedback):
- One job per screen. Say it in the plan before building.
- A button must do something scrolling cannot (take the visitor somewhere, or book).
- No text-only screen. Every screen has a picture, a worked example or a real document to look at.
- One main action, one easy second action at most.
- Less is more: the fewest words that carry the idea.

Copy shown below is a draft to react to, not final. Where words are already approved, the ID is given. Where Brad's chapters are used, they come from `F4_HOME_CHAPTERS_WORDING.md` (idea approved by Brad, 29 October 2026; he said the copy may need work).

### 5.1 Home (`index.html`). Status: change.
**One job:** in one scroll, show a nervous owner that this is safe, clear and for them, and give each kind of visitor a next step that suits them.
**Who for:** the owner first, the manager second.
**Arrives from:** Google, a social video, a referral, the logo/footer of any page.
**Pictures:** Brad's people pictures stay. The new full-width trades-office picture is still in the Codex image series, under review. Do not build until it is chosen.

**Screen 1. "Is this for me, and can I trust it?"** Already approved (D-FIRSTWORDS-336-9d2c).
- Heading: AI setup and training for your business.
- Line: Get AI set up safely around your business, and teach your team to use it well.
- The action: "Which AI does your team use?" then five logos (ChatGPT, Claude, Gemini, Copilot, Grok). Each opens that tool's page.
- Small line: Using more than one, or not sure yet? That's fine. We start there.
- Picture: the people picture, whole people showing.
- No button. "Let's talk" stays in the menu.
- Why it sits here: it is the one screen everyone sees. It says what we do, then asks a question the visitor can answer in one tap. A logo is a lower-effort first step than a form.
- Recommended small addition: make "not sure yet" a link to the blog article "ChatGPT, Claude, Gemini, Grok or Copilot? Start with your business." It gives the unsure visitor a place to go instead of a dead end.

**Screen 2. "What happens, in what order?"** Words already approved (D-FIRSTWORDS-336-9d2c).
- Heading: First safe. Then useful.
- Four short lines, no numbers, Brad's order: See where you are. Make it safe and steady. Train your people. Then, put it to work.
- Recommended change to how it looks, not to the words: put a picture beside the four lines (for example `people-checking.webp`, already in the site). Brad rejected text-only screens on 29 October 2026.
- Why it sits here: it answers "what is the order?" in ten seconds, before the long chapters.
- Risk to watch: the chapters right after repeat these four lines. Keep this screen to the four lines only, with no button.

**Screen 3. See where you are.** Wording in `F4_HOME_CHAPTERS_WORDING.md`.
- Heading: See where you are.
- Line: Before we change anything, we look at how AI is already used in your business.
- Four short points: who uses it; which tools and accounts; what needs protecting; what is working and what worries you.
- Look at: a sample page of the Setup Workbook (the document cards already on the site).
- You get: Setup Workbook, the decisions behind your setup.
- Why it sits here: step one of the service. It tells the owner they will not be pushed into tools.
- Ask: none.

**Screen 4. Make it safe and steady.**
- Heading: Make it safe and steady.
- Line: Then we set AI up properly, so everyone uses it the same safe way.
- Four points: business accounts set up right; privacy and security in place; your business in the brief; email and calendar only where it helps and only with your say.
- Look at: a sample page of the AI Configuration Pack.
- You get: AI Configuration Pack, your agreed knowledge and rules.
- Why it sits here: this is what the manager needs and what makes Clarity Engine different. It is the biggest reason to choose it over a video.
- Ask: none. Open point for Brad: whether "Your business, in the brief" belongs here or later (his own note in the chapter file).

**Screen 5. Train your people.**
- Heading: Train your people.
- Line: You and your staff practise on your own work, and learn to check what AI gives you.
- Look at: the "Would you send this?" example already on the site. It is the best idea on the page (`F4_WEBSITE_REVIEW.md`). Keep it working.
- You get: Quick Guide. Do this, check this, know what to expect.
- Why it sits here: it answers the staff and owner fear of getting it wrong, and shows judgement staying with people.
- Ask: none.

**Screen 6. Then, put it to work.**
- Heading: Then, put it to work.
- Line: Once AI is safe and your team is confident, we build it into the jobs you repeat every week.
- Look at: the three task examples already on the site (customer replies, meeting notes, team checklists).
- Why it sits here, and not earlier: Brad's order. Tasks come last (`clarity-service-order`).
- Ask: none.

**Screen 7. Free cheat sheets.** Already approved as "near the end" (D-FIRSTWORDS-336-9d2c).
- Heading: Free cheat sheets.
- Line: Pick the AI you use.
- Five logos. Each opens that tool's cheat sheet request.
- Look at: the logos plus a small picture of the two-page sheet.
- Why it sits here: someone who has read this far wants proof of quality. A free sheet is the lowest-risk way to try it.
- Main ask for this screen: get the sheet (rung 1).

**Screen 7b. What people say.** Added after Brad's answers of 29 October 2026; see section 11, item 8. Sits between "Then, put it to work" and "Free cheat sheets".

**Screen 8. Meet Brad.** New idea; needs Brad's facts and photo.
- Heading: Hi, I'm Brad.
- Three short lines from Brad: what he does, how he works (people stay in charge), where he works (Auckland and New Zealand). I will not write his background; he supplies it.
- A photo of Brad.
- A link: More about Brad (goes to About).
- Why it sits here: the last doubt before booking is "who is this person?" A named face answers it. Peers who do this (for example Flowtivity) show it works as a design choice, though I have no data on results.

**Screen 9. From the blog.** Recommended (suggested earlier in `F4_WEBSITE_REVIEW.md`).
- Heading: Plain answers.
- Three article links with one line each.
- Why it sits here: shows the site is alive and helps visitors who are still researching. Optional if the page feels long.

**Screen 10. The ask.** Already approved (D-FIRSTWORDS-336-9d2c).
- Heading: Let's start with your business.
- Line: A 15-minute conversation about your work and where AI might help.
- Button: Book a 15-minute intro.
- Second action: Or start with a free cheat sheet.
- Small link: How pricing works.
- Footer line (approved): Clarity Engine is independent. Product names and logos belong to their owners.
- Why it sits here, once: the ask is earned after the visitor has seen what happens and who Brad is.

### 5.2 Five tool pages (`setups/chatgpt.html`, `claude.html`, `gemini.html`, `copilot.html`, `grok.html`). Status: change.
**One job:** a person who picked their tool sees what Clarity Engine would do for that tool, and takes the cheat sheet.
**Who for:** the owner or manager already using that tool.
**Arrives from:** the home logo row, the services page, a search for "ChatGPT for business NZ".
**Today:** the first and only strong ask is "Book a 15-minute intro". The cheat sheet sits far down the page. For a person who just tapped a logo, that is the wrong order.

Recommended order (same on all five):
1. Heading and one line, as now ("ChatGPT, with your business built in."). Ask: **Get the free ChatGPT cheat sheet**, with the email form beside it and "or read it online now". Second: Book a 15-minute intro.
2. The worked example already on the page ("Draft a customer reply"), with the expected result and the check. It proves quality.
3. What we do for this tool, cut from five blocks to three: business context, team training, handover. Connections move to services.
4. Honest line about plans and features (already there): features depend on the exact product and plan.
5. Final ask: Book a 15-minute intro.

Draft copy for the cheat sheet block: "Free ChatGPT cheat sheet. Two pages: one task to try, and how to check the answer." Button: "Send it to my email." Under it: "Tick the box if you'd like short monthly tips too. You can unsubscribe at any time."

Why: the visitor chose a tool, so the easiest yes is a free thing for that tool. The paid ask comes after they have seen it work. Mark: changes the S335 journey (`F4_JOURNEY_STRATEGY.md`, status Review), which gave these pages "book an intro" as the one ask.

### 5.3 Five cheat sheet pages (`resources/*-cheat-sheet.html`). Status: keep, small change.
**One job:** be genuinely useful, and show Brad's quality.
**Arrives from:** the tool pages, the guides page, a shared link.
**Keep:** the whole online guide. It is thorough and honest. The online version stays free to read with no email.
**Change:** add the "send me the two-page PDF" request near the top, and keep the "talk with Brad" block at the end. Fix before email goes live: the PDFs are the older design with a correction review pending (stated on every page).
**Ask:** main = PDF by email (rung 1). Second = book an intro.

### 5.4 Guides (`guides.html`). Status: keep, change.
**One job:** one place to choose a tool and get its sheet.
**Today:** five rows, each with three links, plus a form lower down that does not send anything.
**Change:** one row per tool with two actions: "Get the cheat sheet" (email) and "Read online". One form, no separate preview block. Rename the menu item to "Free cheat sheets" (Recommended; the home page already calls them that).
**Ask:** main = get the sheet. Second = book an intro ("Want this built around your business?" stays).

### 5.5 Services (`services.html`). Status: change (rewrite order).
**One job:** explain what Clarity Engine does, in Brad's order, so an owner or manager can see what they are buying.
**Who for:** the owner and the manager.
**Arrives from:** the menu, the home page, tool pages.
**Problem found (checked):** the page runs "Know the business, Connect the work, Equip the team". That is not Brad's order. It puts connecting email and files in the middle, and has no clear "make it safe" step. It also hides workflows.
**Change:** rewrite in the four steps, same as the home chapters, with a short "what you get" under each, then the three handover documents, then the boundaries ("a conversation does not give permission to connect accounts"). Move the "connections" detail under step 2 where it fits, as email and calendar only with your say. Keep the five tool links.
**Look at:** the three document cards (they already exist).
**Ask:** main = book a 15-minute intro. Second = see how pricing works.

### 5.6 Pricing (`pricing.html`). Status: keep, change.
**One job:** remove the fear of a surprise bill.
**Today:** no figures, a plain explanation of what shapes a quote, and a good FAQ.
**Change:** show the ladder as three plain stages (safe-setup session, setup and training, monthly support) with what each includes and what changes the cost. Still no prices until Brad decides. If Brad gives even a "from" figure for the first step, show it (peers do; see section 3).
**Ask:** main = book a 15-minute intro. Second = ask a question.

### 5.7 About (`about.html`). Status: change.
**One job:** answer "who is this person and why should I trust him?"
**Today:** a heading, a service paragraph, three principles. Nothing about Brad (checked).
**Change:** add Brad's photo and a short, true account in his own words: what he did before, why he started Clarity Engine, how he works. I do not write his story. Keep the three principles. Add the line that Clarity Engine is independent.
**Ask:** main = book a 15-minute intro.

### 5.8 Contact (`contact.html`). Status: keep, change.
**One job:** every way to reach Brad.
**Change:** booking first; then the phone and email (+64 22 854 9696, brad@clarityengine.co.nz; D-CONTACT-325-9d2c); then a short note form. The form stays in preview until the email tool is chosen (see section 7 and Open questions). While it is in preview, say plainly that it does not send (already done). Keep "leave out passwords and private information".
**Ask:** main = book. Second = send a note.

### 5.9 Privacy (`privacy.html`). Status: change, must be done before email goes live.
**One job:** build trust and meet the law.
**Today:** a review notice that says the recipient, delivery service, retention and privacy contact are still to be confirmed.
**Change:** a real notice in plain words: who we are; what we collect (email, chosen tool, a record of consent); why; where it is kept (named email tool); how long; how to unsubscribe or ask for it to be deleted; who to contact (D-CONTACT-325-9d2c). Cal.com handles booking details under its own terms (already stated). Brad's retention answer is needed first.
**Ask:** none.

### 5.10 Blog index and three articles (`blog/`). Status: keep, grow.
**One job:** answer real questions people search for, so the right owners find Clarity Engine.
**Today:** three articles: "AI setup in Auckland: what should your business actually get?", "ChatGPT, Claude, Gemini, Grok or Copilot? Start with your business.", "Better AI results start with a clearer business brief." All are 3-minute reads with one booking link.
**Change:** end each article with the cheat sheet for the tool it discusses (rung 1) and then the intro (rung 2). Add articles over time from the topic list in new idea N5 (section 8). Use the article template.
**Ask:** main = cheat sheet. Second = intro.

### 5.11 New pages (all New idea unless stated)
- **Check your email.** Shown after a cheat sheet request. Says what to expect and to check spam. Needed once email is live.
- **Confirmed.** Shown after the visitor clicks the confirm link. Needed if double opt-in is used (see section 7).
- **Unsubscribed.** Shown after someone unsubscribes. Needed once tips are sent.
- **Page not found.** Already flagged as missing in `F4_WEBSITE_REVIEW.md`. Needed before going live.
- **A one-page safety checklist** (a second free download, not tied to one tool). See New ideas.

Page count check: 21 existing live pages (7 + 4 + 5 + 5), all covered in 5.1 to 5.10. Up to 5 new pages (check your email, confirmed, unsubscribed, page not found, safety checklist). Result if all are built: 26.

---

## 6. The visitor's journey in one picture

The diagrams page shows this properly. In words:

- **First:** the home first screen or a blog article. They learn what we do and pick their AI.
- **Next:** the tool page. They see a worked example and take the free cheat sheet.
- **Then:** an email with the sheet, tips if they asked, and one invitation to talk.
- **Last:** the 15-minute intro, then a safe-setup session or a quote.

Why this order: it matches how trust grows. A stranger needs a free, low-risk step first; a ready person needs a quick way to book. The site gives both, side by side, from the first screen.

---

## 7. What happens after the website

Draft only. Nothing is sent or set up.

### The law (checked from the official source)
On 29 October 2026 I read the Department of Internal Affairs page "Three steps to ensure you are not spamming" (dia.govt.nz/Spam-Three-Steps). In plain words, for New Zealand marketing emails:
1. **Consent.** Send only with express, inferred or deemed consent. Ticking a box on a website counts as express consent. The sender must be able to prove it, so keep a record of who agreed and how.
2. **Identify.** Say who you are and how to contact you. The contact details must still work 30 days after sending.
3. **Unsubscribe.** Every marketing message needs a free, working way to stop. Act on it within five working days.
The DIA also advises "double opt-in": send a link to confirm before any marketing goes out, so nobody can sign up someone else.
Penalties of up to $500,000 for a business are quoted by law-firm summaries; I did not check that figure against the Act. This is guidance, not legal advice. Brad should confirm with a lawyer or the DIA before the first email goes out.

The current guide form already separates "send me the guide" from "send me tips", with the tips box unticked. Keep that.

### Cheat sheet follow-up (draft steps)
1. The visitor picks their tool, enters their email and, if they want, ticks the tips box. Page says "Check your email".
2. Email 1 (straight away): a short confirm link. The sheet is sent when they confirm. This is the double opt-in step and keeps the list clean.
3. Email 2 (after confirming): the PDF, one sentence on the first task to try, and "Reply with one question and I'll answer it."
4. If they ticked tips: four short tips over two weeks (one task and one check each), then one monthly tip. Each ends with a small line, not a pitch.
5. About day ten: one email inviting them to a free 15-minute intro. Once only.
6. Every email names Brad and Clarity Engine, gives contact details and has an unsubscribe link.

### Booking follow-up (draft steps)
1. Cal.com sends the booking confirmation.
2. Brad sends one short note with three easy questions: which AI tools do you use, how many people, what worries you most. (Could be built into the booking form instead; see New ideas.)
3. The call. Brad listens, checks fit, says the likely next step, and does not promise results.
4. Same day, Brad sends a short summary and the next step.
5. If there is a fit: offer a safe-setup session or a quote. If not: say so kindly and point to the cheat sheet.
6. If they do not turn up: one friendly note offering another time.

### What this needs before it can work
- An email tool (not chosen). Needs a double opt-in feature, a consent record, an unsubscribe link and a place to keep the list.
- A real privacy notice (section 5.9).
- A new version of the PDFs (older design, correction review pending).
- Brad's time: who writes and sends the tips, and how often. Open question.

---

## 8. Decisions

### Already approved
- **A1.** The home first screen words, the logo row as the one action, no button, cheat sheets lower down, the last screen as the one ask. Reason: Brad confirmed them. D-FIRSTWORDS-336-9d2c.
- **A2.** The home page plan, with white page, no pale tints, Tide for whole sections, gold only for buttons. Reason: Brad confirmed. D-HOMEPLAN-335-9d2c. (Colours are not changed by this strategy.)
- **A3.** The service order: assess, make safe, train, then workflows. Reason: it matches how the work is done. Brad, 29 October 2026 (recorded in `F4_JOURNEY_STRATEGY.md` and `F4_HOME_CHAPTERS_WORDING.md`).
- **A4.** The four home chapters in that order (idea approved; copy may still change). Reason: Brad said "the idea is much better". `F4_HOME_CHAPTERS_WORDING.md`.
- **A5.** Stage One direction: stabilise the AI environment, teach everyday use, show useful help; paid setup and education, monthly support over at least six months, separately scoped bigger projects. `AGENTS.md`, 17 October 2026.
- **A6.** One public contact: +64 22 854 9696 and brad@clarityengine.co.nz. D-CONTACT-325-9d2c.
- **A7.** "Works with" wording for logos, never partner, certified or approved. D-FIRSTWORDS-336-9d2c.
- **A8.** The kit in `01_Brand_System/Current/` is the one brand. D-ONEBRAND-325-9d2c.
- **A9.** Rejected and staying rejected: big sun, very orange screens, removing the people pictures, numbered 1 to 4 steps, a button that only scrolls to the next heading, text-only screens, a restyle when he asked for flow. Reason: Brad rejected each on 29 October 2026 (S335 and S337).

### Recommended
- **R1.** The angle: "a calm, safe start with AI, with one person who stays with you." Reason: it is true, it is different from the others, and it is the order of the work.
- **R2.** The ladder of six asks in section 4. Reason: gives every kind of visitor a next step that suits them.
- **R3.** Tool pages lead with the free cheat sheet; the intro is the second ask. Reason: a person who tapped a logo wants something for that tool first.
- **R4.** Keep the online cheat sheets free to read; send the printable PDF by email. Reason: open reading builds trust and search visibility; the PDF is the thing worth an email address. Trade-off: some people will leave rather than give an email. Not possible until email works and the PDFs are redone.
- **R5.** Double opt-in for the list. Reason: DIA advises it and it keeps the list real. Cost: one extra click for the visitor.
- **R6.** Rewrite the services page into the four steps. Reason: it currently shows a different order from Brad's.
- **R7.** Pictures on every home screen, including screen 2. Reason: Brad rejected text-only screens.
- **R8.** Add "Meet Brad" to the home page and a real About page. Reason: the site has no face or story today.
- **R9.** Real privacy notice before any email is collected. Reason: legal and trust.
- **R10.** Count results by hand for three months (bookings, sign-ups, "where did you hear about us" on the booking form). Reason: no tracking needed, and no new privacy text.
- **R11.** Rename the menu item "Free guides" to "Free cheat sheets". Reason: matches the words on the home page.
- **R12.** Make "not sure yet" under the logos a link to the "which AI" article. Reason: it avoids a dead end.
- **R13.** Build in this order, one page at a time with Brad looking after each: home, tool pages (one first, then the other four), cheat sheet pages and guides, services, pricing, about and contact, privacy, blog changes. Reason: the home page is the most visible; the tool pages are the first step of the ladder.

### New ideas (not in any earlier plan)
Each shows benefit, cost and risk. None is approved.

- **N1. A one-page "AI safety checklist" for owners.** Benefit: a second free offer that fits step 2 (make it safe) and is not tied to one tool, so it works for people unsure which tool to pick. Cost: Brad writes or approves about one page; a design pass. Risk: it must not sound like legal or security advice; needs plain, careful wording.
- **N2. Three questions on the booking form.** Benefit: Brad starts the call knowing the tools, size and worry. Saves the prep note. Cost: a few minutes in Cal.com. Risk: a longer form can lower bookings; keep to three, all optional.
- **N3. A named first paid step: "assess and make safe".** Benefit: lowers the commitment compared with full setup. Cost: Brad decides scope and price. Risk: it may blur the "setup and training" message; keep it as step one of the same path, not a separate product.
- **N4. NZ funding note.** The government's Business AI support pilot offers co-funding of up to 50 percent, capped at $15,000, through the Regional Business Partner Network, for existing network customers (Beehive release "New pilot helps small businesses harness AI"). Benefit: could help clients afford the work and gives a reason to talk. Cost: check current eligibility and whether Clarity Engine can be a provider. Risk: schemes change or end; the pilot was for at least six months, and I have not checked what is open now. Do not mention it on the site until confirmed.
- **N5. Blog topics that answer real searches.** Benefit: brings in the right owners once the site is live. Cost: about a page each. Topics: what not to paste into AI at work; a one-page AI rules sheet for a small team; which Microsoft Copilot do you actually have; the Privacy Act and AI in plain words; what a safe setup includes; ChatGPT, Claude and Copilot prices in NZ dollars (dated). Risk: price and feature pages go out of date fast; date every one. Peers already publish similar pieces, so be plainer and more practical.
- **N6. "Works with" logos in the footer of every page.** Benefit: reinforces the tool choice without extra screens. Cost: small. Risk: wording must stay "works with".
- **N7. A short video from Brad (30 to 60 seconds) on the home page or About.** Benefit: strongest trust signal for a one-person firm. Cost: Brad's time, and caption work. Risk: needs captions and a plain thumbnail; skip if it delays launch.

---

## 9. What this changes

**Kept as they are:** D-FIRSTWORDS-336-9d2c (all words and rules); D-HOMEPLAN-335-9d2c; D-ONEBRAND-325-9d2c; D-CONTACT-325-9d2c; the service order; the chapter wording (copy may still change); the Stage One direction.

**Added to, not replaced:**
- Screen 2 of the home page keeps its approved words and gains a picture (to follow Brad's rejection of text-only screens).
- The home page gains "Meet Brad" and optionally "From the blog".

**Changed from the earlier S335 journey (`F4_JOURNEY_STRATEGY.md`, status Review, never approved):**
- The tool pages move from "book an intro" as the one ask to "free cheat sheet" first.
- The blog ends with the cheat sheet first, not the booking.
- The F4 audit suggestion to fold Contact into "Let's talk" is replaced by keeping a small contact page (it carries the phone, email and a note form).

**Replaced:** the S337 home copy (`01_Brand_System/Website_v8_2_First_Screen_Copy/`) stays as history only and is not built from. The services page's current three-part order is replaced by the four-step order.

**Not touched by this strategy:** colours, fonts, the logo kit, any website file, the picture series.

---

## 10. Open questions for Brad

Answered on 29 October 2026: see section 11. Kept below as asked.

Only the ones only he can answer. Each has my recommended answer and its main con.

1. **Which email tool?** It must collect consent, support double opt-in, hold a list and send a sequence. Recommended: choose one tool in the next session, with an NZ-friendly privacy position, before anything else. Con: another monthly cost and another account to run. Until then, forms stay in preview and the site should not go live asking for emails.
2. **Is the safe-setup session a separate paid step, and at what price?** Recommended: yes, as step one of the same path, with a fixed price you set. Con: you must define its scope and price.
3. **Will you show any prices, even "from"?** Recommended: show a "from" figure for the first paid step only. Con: it commits you; ranges anchor expectations. Peers who show prices (for example AIRE) use it to filter.
4. **How much time for calls and follow-up each week?** Recommended: set a cap on free 15-minute intros per week (for example the number you can do without strain) and show only that many slots on Cal.com. Con: fewer bookings at first.
5. **Your story and photo for About and "Meet Brad".** Recommended: a short, true account in your own words, a plain portrait. Con: it asks for something personal; I will not write it for you.
6. **Retention for the email list.** Recommended: keep emails until the person unsubscribes, delete on request, and delete a sign-up that never confirms after 30 days. Con: you must keep to it. This answer is needed for the privacy page.
7. **Should the PDF be email-only?** Recommended: yes, once the PDFs are redone and email works; the online guide stays open. Con: some visitors will not give an email.

---

## What was and was not checked

Checked:
- The current site: all 21 live pages and the template were read for headings, copy, links and asks (counts by file listing, `find`). No page was changed.
- `config.js` and `robots.txt`.
- The booking link appears on every page group.
- NZ consent rules from the DIA page. The MBIE pilot from the government's Beehive release.
- Six peer sites, briefly (see section 3).

Not checked:
- Real visitors. Nothing here has been tried with anyone.
- Peer results and what their pages earn.
- Whether the MBIE pilot is open today, or fits Clarity Engine.
- The $500,000 penalty figure against the Act itself.
- Whether the email tool Brad chooses supports every step in section 7.
- How the copy fits the final trades-office picture (still in the image review).

Approval needed: Brad reviews this strategy. Approval lets Claude change pages one at a time in the order in R13, each shown to Brad first. It does not approve prices, an email tool, going live or any new idea.

---

## 11. Brad's answers, 29 October 2026

Source: Brad in chat, 29 October 2026, replying to section 10. Recorded as his words. This is not yet an approval of the strategy.

**1. Email tool.** Brad gave his addresses, not a tool. `brad@clarityengine.co.nz` is his personal contact (the public contact, D-CONTACT-325-9d2c). He has also set up `sales@`, `hello@` and a support address (he typed it `support@carityengine.co.nz`; the spelling needs checking). All forward to his Gmail.
- What it means: Gmail is the inbox, not a tool for sending tips to a list. The list needs an email service that keeps the consent record, handles unsubscribe and sends from `clarityengine.co.nz`. The domain also needs to be set up so receiving mail systems trust it, or the tips land in spam. I have not checked that this is done.
- Recommended: keep `brad@` as the public contact and the sender name on tips (a personal feel, and it keeps D-CONTACT-325-9d2c). Use `hello@` as the general enquiry address. Leave `sales@` and `support@` off the site until needed. Con: they all arrive in one Gmail anyway, so the extra addresses add little for now.
- Next: shortlist three email services against these tests: double opt-in, unsubscribe, a record of consent, a short email sequence, NZ dollar price, where the data is kept. A Sonnet research job. Nothing collects an email until one is chosen.

**2. Safe-setup session: paid, needs an offer and a pricing framework.** Brad: it starts with the full form completed, then a plan drafted for how to set up their AI environment. The form also shows where they need training. He has not extended the form to other staff, and doing so adds cost.
- What it means: the third rung of the ladder is really "the form, then a written plan". That is a clear, paid first step. Working name only: "AI setup plan".
- Recommended: treat this as its own session, "Offer and pricing framework", on Claude Opus 5.5 at high reasoning. It sets the steps in order (form, plan, setup, training, support), what each includes, what changes the price (number of people, tools, accounts, connections), and how a quote is built. Brad supplies his time per step and what his time is worth. I will not invent prices.
- Con: it is a large job and the services and pricing pages wait on it.

**3. Show any price?** Brad: needs discussion; maybe the 15-minute call gathers what is needed to quote.
- Recommended: show no prices for now. Say plainly how a quote works: a short call, then a written quote, no obligation (the pricing page already says "fixed quote after discovery"). Revisit a "from" figure after the first five quotes, when Brad can see what is typical. Con: some visitors leave without a number, and peers who show prices use that to filter out poor fits.
- Change to the call: it now also gathers quote information. Use the three pre-call questions (N2) and a short quote checklist (people, tools and accounts, what worries them, when). Risk: 15 minutes is tight. If it runs over, book a second short call.

**4. Free calls per week.** Brad: 10.
- Recommended: cap the Cal.com page at 10 a week. Rough sum: 10 calls of 15 minutes is 2.5 hours, and about 20 minutes each for preparation and the same-day summary is a little over 3 more, so about 6 hours a week. Estimate only. Con: a cap can turn away a keen visitor; show "next free time" so they can still book later.

**5. Brad's story and photo.** Brad needs help, and bradfriis.com has material to draw on. How Brad is positioned needs thought.
- I have not read bradfriis.com yet. Recommended: a separate session, "Positioning and About story". It reads the site, proposes one positioning with reasons, and drafts the About page and the "Hi, I'm Brad" screen for Brad to correct. Open to settle first: how Clarity Engine relates to Brad's own site. Con: it needs Brad's time to confirm facts, and a photo.

**6. Retention (Brad asked: newsletter sign-ups, or what?).** It covers every email address the site would collect, not only newsletter sign-ups:
- people who ask for a cheat sheet only;
- people who also tick the tips box;
- people who start but never confirm;
- people who unsubscribe;
- and the details from enquiries and bookings.
The DIA says the sender must be able to prove consent, so the record of consent is kept for as long as the address is held.
- Recommended: keep confirmed subscribers until they unsubscribe. Delete an address that never confirms after 30 days. After an unsubscribe, keep only the address on a "do not email" list so the person is never added again (con: it keeps an address someone asked to leave; the other way is to delete it and risk re-adding). Delete everything on request. Keep the tips box unticked (not checked whether a pre-ticked box would count as consent).
- Needed for the privacy page.

**7. Printable PDF by email only.** Brad: that makes sense. Recommended R4 stands. It waits for the new PDFs and a working email service.

**8. Testimonials and a star rating (new).** Brad expects four or five testimonials soon, with a rating he expects to be 5 out of 5. He wants this built in and prominent on the main page, to build confidence and show he adds value.
- Recommended: yes. Add a screen "What people say" between "Then, put it to work" and "Free cheat sheets", so proof comes before the first ask. Look at: four or five short quotes, each with first name, business and role, and a real photo or business logo if the person agrees. Show the rating as text with the real count, for example "5 out of 5, from 5 reviews". Put one short quote near the ask on Services, Pricing and the tool pages too.
- Option for Brad: a one-line rating under the logo row in the first screen. That changes an approved screen (D-FIRSTWORDS-336-9d2c), so it needs his yes. My advice: not at first. The first screen has one job. Add the line later if the new screen works.
- Rules: only real testimonials, with written permission from each person for name, business and photo, and the date; use their exact words, trimmed only where the meaning stays the same; keep the original message; show a star rating only with the true count and where it came from (for example Google, or direct from clients); do not offer a reward without saying so. Stars use the ink or Tide colour, not gold, because gold is for buttons only (D-HOMEPLAN-335-9d2c). The stars need a text label for screen readers.
- Not checked: current New Zealand rules on reviews and testimonials. The Fair Trading Act 1986 bans misleading claims, so confirm before publishing.
- Needed from Brad: the testimonials, the permission for each, and where the rating comes from.

### Decisions added
- **R14.** Add the "What people say" screen to the home page, and a short quote near the ask on Services, Pricing and tool pages. Reason: trust before the ask. Recommended.
- **R15.** No prices on the site for now; quote after the call; revisit after five quotes. Reason: Brad prefers to quote from what he learns; matches the current pricing page. Recommended.
- **R16.** Keep `brad@` as the public contact and tips sender; `hello@` for general enquiries. Reason: personal feel, keeps D-CONTACT-325-9d2c. Recommended.
- **R17.** Retention defaults in item 6. Reason: the law puts proof of consent on the sender. Recommended.
- **R18.** Rung 3 becomes the paid "form, then written plan" step, sized and priced in the offer framework. Reason: it is what Brad described. Recommended.
- **Capacity.** 10 free intro calls a week. Reason: Brad's answer. Brad's decision.

### What comes next, in this order
1. Brad confirms or corrects this section and approves the strategy (or says what to change).
2. Offer and pricing framework (Claude Opus 5.5, high). Everything on Services and Pricing waits for it.
3. Positioning and About story (Claude Opus 5.5, high), once Brad has said how his own site relates.
4. Email service shortlist (Claude Sonnet 5.5, medium).
5. Home page, then the rest in the order in R13.
6. AI policy for each client (added 29 October 2026 at Brad's request; not yet in this strategy). Its own task: what it covers, which form answers feed it, whether it sits in setup or is its own step, and its price (Claude Opus 5.5, high). Status of item 2: the framework is written for Brad's review, `00_Governance/Reviews/CE-OFFERPRICING-20261029-4200/OFFER_AND_PRICING_FRAMEWORK.md`.

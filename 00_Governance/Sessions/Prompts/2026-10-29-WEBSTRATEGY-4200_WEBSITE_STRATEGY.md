Website strategy: resume Clarity Engine from 00_Governance/NEXT_SESSION.md.

Paste into Claude.

- Manifest version: check the header in `00_Governance/PROJECT_MANIFEST.md`. Two entries both say v4.61 (Codex image prompts and "Website strategy comes first"). Renumber the strategy entry to v4.62 first, once no other assistant holds `.git/clarity-engine-save.lock`.
- Saving: the S337-end records were written but not committed, because Codex held the save lock. Commit them first: this prompt, `00_Governance/Sessions/Checkpoints/2026-10-29-337-9d2c_COPY_REJECTED_STRATEGY_NEXT.md`, `01_Brand_System/Website_v8_2_First_Screen_Copy/README.md`, and the strategy entries in `PROJECT_MANIFEST.md`, `NEXT_SESSION.md` and `NEXT_SESSION_MANIFEST.md`.
- Task: CE-WEBSTRATEGY-20261029-4200. Write the full website strategy. Status: ready.
- Recommended model: Claude Opus 5.5. Reasoning level: high. Reason: marketing strategy, visitor journeys and many linked decisions, not a page edit.

## Why this task exists

Brad, 29 October 2026, after rejecting the S337 home page copy: "There's no strategy, and I keep asking you to make things better but there's no strategy, so you're guessing."

Five sessions in a row changed the home page without an agreed plan, and each one got worse (S334 flat, S335 bold proof rejected, S335 pictures rejected, S337 text-only screens rejected). **This session builds nothing.** It writes the strategy that every later page change must follow.

## What Brad asked for (his words, summarised)

1. The purpose of the site.
2. Key drivers, values and the marketing angle.
3. Page by page: the elements and the copy on each screen, what is said, when and why. Start with Home, then each next section.
4. The journey: what a visitor sees first, next and last, and why.
5. Diagrams that explain the user flow.
6. A visual sitemap.
7. User journeys, shown as diagrams.
8. A reason for every decision, and new ideas not already included.

His examples of drivers:
- **Free cheat sheet** for the AI tool of their choice. Purpose: get their email address so Brad can start building a relationship.
- **Free 15-minute assessment** with Brad. Purpose: check whether Clarity Engine suits their business and where they are at.
- **Consultation to secure their AI setup and make it safe.**
- "Whatever... a really comprehensive strategy page by page."

## Before you start (Brad's big-job rule)

Read the sources, then tell Brad the size in this shape and wait for a yes: "About N files, about N minutes, helpers: yes/no. Go?" If you want a short look at 4 to 6 similar NZ or Australian AI setup and training websites for the marketing angle, include it in that line.

## Sources, read in this order

1. `00_Governance/NEXT_SESSION.md` (top block) and this prompt.
2. `AGENTS.md`, sections "COMMUNICATION WITH BRAD" (Stage One direction: stabilise the AI environment, teach everyday use, show useful help; paid setup and education, then at least six months of monthly support, then separately scoped bigger projects) and "STYLE AND BEGINNER WRITING" (client copy: less is more).
3. `00_Governance/PROJECT_SCOPE_SUMMARY.md`.
4. `00_Governance/CE-005_SERVICE_AND_DISCOVERY_PLAN.md` (what Clarity Engine actually sells).
5. `00_Governance/Reviews/CE-S307-LOGOKIT-20261028-9d2c/F4_JOURNEY_STRATEGY.md` (S335 journey, Review), `F4_HOME_FIRST_SCREEN_WORDS.md` (D-FIRSTWORDS-336-9d2c), `F4_HOME_CHAPTERS_WORDING.md`, `F4_HOME_PLAN_AND_PALETTE.md` (D-HOMEPLAN-335-9d2c), `F4_WEBSITE_REVIEW.md`.
6. The current site, every page: `01_Brand_System/Website_v8_1_TypeUI_Working_Copy/` (home, services, pricing, guides, about, contact, privacy, `setups/` five tool pages, `resources/` five cheat sheets, `blog/` three articles). Note what each page says and asks for today.
7. Auto-memory: `clarity-service-order`, `website-flow-not-restyle`, `website-current-state`.

## Facts already checked (29 October 2026), do not assume otherwise

- The guide form and the contact form are in "preview" mode (`config.js`: `guideMode: "preview"`, `enquiryMode: "preview"`). **No email address is collected or sent anywhere yet.** The cheat-sheet-for-email idea needs an email tool, a consent wording and a privacy update. The strategy must say this plainly and list it as a decision for Brad.
- The cheat sheets are open web pages and PDFs today, with no email step.
- Booking goes to `https://cal.com/brad-friis/ai-for-business` from every page.
- No prices are confirmed. Do not invent prices, dates, results or client claims.
- In New Zealand, marketing emails need the person's consent (Unsolicited Electronic Messages Act 2007). Check the current rule from an official source before relying on it.

## What to deliver

**1. Strategy document**, `00_Governance/Reviews/CE-WEBSTRATEGY-20261029-4200/WEBSITE_STRATEGY.md`. Plain NZ English, short sections, no tables. Start with "In plain words:" and one sentence. Sections:
- **Purpose of the site.** One sentence, then what success looks like (for example: emails collected, intro calls booked).
- **Who visits.** Owner, IT or office manager, staff. What each needs to know, fears and wants to do. How each arrives (Google search, the blog, social videos, a referral, a cheat sheet someone shared).
- **Marketing angle and values.** Why Clarity Engine and not a free YouTube video or a big IT firm. The tone. What we never say.
- **Key drivers: the ladder of asks.** From smallest to biggest: free cheat sheet (email), free 15-minute fit check, safe-setup consultation, setup and training, monthly support, bigger projects. For each: what the visitor gets, what Brad gets, where on the site it appears, what happens next (for example, the email that follows a cheat sheet). Say which ask is the main one on each page.
- **Page by page.** Home first, then every other page. For each page: its one job, who it is for, how people arrive, then screen by screen: the elements (heading, line, picture, example, button), the draft copy, and why that screen sits there. Name the one main ask and any second ask. Mark each page keep, change, merge, drop or new.
- **What happens after the website.** The follow-up after a cheat sheet download or a booking, in plain steps. Draft only, nothing sent or set up.
- **Decisions.** Every decision with a one-line reason. Mark each as "Already approved" (cite the decision ID), "Recommended" or "New idea". Group new ideas at the end, each with benefit, cost or effort, and risk.
- **What this changes.** Which earlier decisions the strategy keeps, changes or replaces (for example, D-FIRSTWORDS-336-9d2c).
- **Open questions for Brad.** Only the ones only he can answer (budget, email tool, prices, how much time he has for calls). Each with a recommended answer.

**2. Diagrams page**, `00_Governance/Reviews/CE-WEBSTRATEGY-20261029-4200/WEBSITE_STRATEGY_DIAGRAMS.html`, one self-contained page with inline SVG. Publish it as a private Artifact and give Brad the link. It must show:
- **Sitemap.** Every page and how they link.
- **Home page flow.** Each screen top to bottom, its one job and its ask.
- **The ladder of asks,** as a funnel or steps from stranger to client.
- **Three user journeys,** one per visitor type, from first arrival to booking or leaving with a cheat sheet. Show where they might drop off and what brings them back.
Plain labels a 10-year-old could follow. Brand colours from `01_Brand_System/Current/` only.

**3. Short summary for Brad in chat**, under 150 words, with links to both files and the decisions waiting on him.

## Rules

- Build nothing. No change to any website file, the kit or the S337 copy.
- Brad's rejected ideas stay rejected: big sun, very orange screens, removing the people pictures, numbered 1 to 4 steps, a button that only scrolls to the next heading, text-only screens with nothing to look at, a restyle when he asked for flow.
- Keep the service order: assess, make safe, train, then workflows. Never lead with picking a task.
- Logos: "works with" wording only, never partner, certified or approved.
- Separate facts, Brad's approvals, recommendations and new ideas. Do not present a recommendation as approved.
- Client-facing copy: less is more, everyday NZ words, no jargon.

## Checks before showing Brad

- Every page in the current site appears in the sitemap and in the page-by-page section (count them and say the count).
- Every ask on every page appears in the ladder.
- Every decision has a reason and a status.
- No invented prices, results or client stories.
- The diagrams page opens at laptop and phone width with no sideways scrolling.

## Close-out

- Checkpoint `00_Governance/Sessions/Checkpoints/2026-10-29-WEBSTRATEGY-4200_STRATEGY_READY.md` (use the actual date), matching next prompt, manifest and `NEXT_SESSION.md` updates, routine save.
- Next action after: Brad reviews the strategy. Approval gate: Brad approves the strategy before any page is changed. Page work then follows the strategy one page at a time.

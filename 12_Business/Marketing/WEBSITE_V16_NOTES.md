# Website v16 notes: hero visual, About and visual language

Task CE-WEB-DESIGN-RETHINK, v16. Started 5 November 2026. Brief: `00_Governance/Sessions/Prompts/2026-11-04-WEBSITE_V16_VISUAL_RETHINK.md`.
Brad's answers are recorded word for word, then the agreed change. Nothing changes in `01_Brand_System/Website_Mockup_v16/` until Brad picks.

## Start
- Brad: "i don't know if i should merge it - i do know we have some work to do though and lets get to it. sorting out the top of the website where the confusing demo is and the about page - the about page I'd like to explore ideas that express our values and perhaps list some of the tools we use?? needs strategic thinking"
- Working on branch `claude/trusting-turing-0tt67t` (PR #196 unmerged). Folder `Website_Mockup_v16` copied from v14 (which holds v15).

## Part A: audit
- Given in chat (5 Nov 2026): frames inside frames (five framed document pages), the same section formula everywhere (mono eyebrow, heading, lead, text left, box right), one type voice with no size jumps, no imagery, the 27-ray mark used only in the header.

## Part B: hero visual
Session 2 (5 Nov 2026), prompt `00_Governance/Sessions/Prompts/2026-11-05-WEBSITE_V16_HERO_CONCEPTS.md`. Branch `claude/sweet-shannon-g621v3`, started from `claude/trusting-turing-0tt67t` (PR #196 still open, not merged).
- References. Asked once (optional). Brad: "the purpose here is for you to create innovative approaches to imparting the setup and value it offers to users. I want to see what you have first."
- Six concepts built as lab mock-ups (scratchpad `lab/hero.html?c=A..F`, real header, headline and tokens). Each plays once and holds; `prefers-reduced-motion` shows the last frame. Screenshots at 1440 and iPhone 13, key frames and one recording sent 5 Nov 2026.

| | Concept | 5-second idea | Proves to a nervous owner | Phone | Motion | Build | Slop risk | Main trade-off |
|---|---|---|---|---|---|---|---|---|
| A | The clear reply | A bland AI email turns into one that sounds like this business. | The setup makes a visible difference. | Works; panel sits under the buttons. | Generic line holds 1.8 s, blurs out as the real reply sharpens, caption at 3.4 s. Two moments. | Low | Low to medium (blur can read as a filter) | Shows writing only, not calendar, knowledge base or training. About 16 words, over the 12 target. |
| B | The box that knows you | An empty AI box gets your voice, prices, rules and files, then knows your business. | It isn't a blank tool; it's set up around them. | Tags go 2 by 2, lines dropped. | Four tags arrive 0.6 s apart, then the box fills. | Low | Medium (reads as product UI) | Most literal of the six; least ownable. |
| C | Basics first | Email, calendar, one knowledge base and the team are sorted first; bigger projects later. | We start small and sensible, nothing scary. | Strong; a list reads well narrow. | Four ticks 0.7 s apart, then "Later". | Low | Low to medium (to-do list look) | Says what we do, not why it's better. Doesn't show AI. |
| D | Your business at the centre | Your AI draws on your voice, files, rules, calendar and team. | One setup that knows the whole business. | Labels shrink to about 13 px. | Short rays draw out, then five long ones with labels. | Medium | Medium to high (hub-and-spoke diagram) | Abstract; echoes the mark without being it. Must not be mistaken for the logo. |
| E | Fitted | A garment label: AI fitted to your business. | Made to measure, not off the rack. | Works; label scales down. | None, or a gentle settle. | Low | Low (original metaphor) | The metaphor needs a beat to land; some may not get it in 5 seconds. |
| F | You decide | It drafts. It books. You decide. | People stay in charge. | Becomes a second headline under the first. | Three lines 1.2 s apart, then the caption. | Very low | Low | It's only type, so it competes with the headline and isn't really a visual. |

- My recommendation for the 5-second test: A, B and C. E as a wildcard if Brad wants a fourth.
- Brad on A to F: "try again. none of these are working as expected. definitely no underline pleae - this is typical AI slop. Im surprised you dont have btter ideas. is there antoher tool I should be putting this into instead of you?"
- Agreed: A to F dropped. No highlight underlines anywhere. Round 2 starts from an idea owners already know, not from a layout.
- Round 2 (5 Nov 2026), three concepts:
  - G. Inducted: a new-starter lanyard badge reading "AI", stamped "Inducted". Caption: "Like any new starter, your AI needs an induction." Idea: you wouldn't let a new hire start without an induction. Trade-off: a metaphor, so it needs the caption.
  - H. The Saturday question: "Do you work Saturdays?" Out of the box: "Sorry, I can't see your calendar." Set up for you: "Yes, 8 till 12. Kyle's on." Idea: set-up AI knows your business. Trade-off: about 20 words; closest to the dropped A.
  - I. The setup docket: a printed docket. Email, calendar, knowledge base, team trained: done. "Sent without you: 0." Idea: the basics done, and nothing goes out without you. Trade-off: no prices on it, but a docket can suggest a bill.
- Brad on G, H, I: "none of these. what about an animation using the clarity engine logo?"
- Brad on the logo rules: "its my logo and I own it so youcan do as you're instructed". Agreed: the hero animation may move and rearrange the mark's rays. The final frame is always the exact master mark. LOGO_RULES.md is unchanged for every other use.
- Round 3 (5 Nov 2026), two logo animations, white master mark on Tidal ink, lab `logo.html?c=L1|L2`:
  - L1. Into place. The 27 rays start scattered and faded around the centre ring: "Everyone's using AI their own way." They glide into the mark over about 2 seconds, then: "We set it up around your business." Plays once, about 4.5 seconds, holds.
  - L2. Lights on. Opacity only, like Sweep. The mark starts dim and lights a quarter at a time: Email, Calendar, Knowledge base, Your team, trained (with "1 of 4" to "4 of 4"). Ends: "Basics first. Set up for your business." Plays once, about 6.6 seconds, holds.
  - Recommendation: L1. Its picture is the whole idea (scattered to clear, which is the brand name). L2 explains more, but it's a progress bar made from the logo.
- Brad on L1 and L2: "thats better, but its missing many of the things we do - business voice, brand rules, how to respond, what to never say, pricing and quotes etc.. also it shouldnt be in a box - why not use the black logo so there's no box?"
- L3 (5 Nov 2026), lab `logo3.html`: L1 rebuilt on white with the black master mark, no panel. Nine words scatter with the rays: Your voice, Brand rules, How to reply, What never to say, Prices and quotes, Email, Calendar, Knowledge base, Your team. They're hand-placed round the mark, tilted and in slate. As the rays settle into the mark, the words settle into a three-column index under the caption (two columns on phones). Captions: "Everyone's using AI their own way." then "We set it up around your business." Plays once, about 6 seconds, holds.
  - Trade-off: nine items means more text than the testers wanted. It stays light because the words are read as a pattern first, then as a tidy list, not as sentences.
- Brad on L3: "run a new prompt to continue developing the animation - a slower sequence, better font use and overall quality"
- Agreed: L3 saved to `01_Brand_System/Hero_Animation_Lab/`. Polish prompt: `00_Governance/Sessions/Prompts/2026-11-05-WEBSITE_V16_HERO_ANIMATION_POLISH.md`.
- L3 v2 (5 Nov 2026, part 3, lab `Hero_Animation_Lab/hero-l3.html`; v1 kept as `hero-l3-v1.*`). Started from: about 6 s, 2.6 s hold, 1.6 s settle, caption 2 at 4.5 s, 96 px mark-to-caption gap.
  - Beats, about 11.5 s, plays once: arrive 0 to 0.8 s; caption 1 at 1 s, held to 4 s; rays arc in clockwise from 12, 4.4 to 7.3 s; words follow from 5 s; mark alone to 8.3 s; caption 2 at 8.3 s; one Sweep pass at 9.5 s.
  - Rays: one shared 24 degree arc, three alternating radii, small tilts, fixed pattern. Nothing over a word or the side dot. Fade as one group.
  - Type: services in Archivo, sentence case, three sizes (larger: Your voice, What never to say, Prices and quotes), no tilt. End list: two-column ruled list (voice, rules, reply, never say, prices | email, calendar, knowledge base, team). Captions 20 px Archivo 500, caption 1 slate, caption 2 ink.
  - Composition: caption moved above the mark (my call, to free the space under the mark for the scattered words and close the gap). Visual centred on the hero text at 1440. Phone hero 1640 to 1309 px tall; mark 132 px; starts when 60% in view.
  - Checks: 60 fps, no dropped frames over 11 s (headless Chrome); layout shift 0.004; no overlaps; overflow 0; reduced motion shows the end frame.
  - Sent: desktop and phone recordings, start and end frames. Questions asked: size scale, end list, Replay, pace.
  - A second session ran the same prompt at the same time and built a 9-second version (no Sweep, words curve round the outside of the mark). It's parked on branch `claude/sweet-shannon-l3-alt`, not merged. Brad, asked which goes forward: "Branch version (Recommended)". Agreed: this build continues. The alternative is only there for reference.
  - Size scale. Brad: "Keep my three (Recommended)". Agreed: larger sizes for Your voice, What never to say, Prices and quotes.
  - End list. Brad: "Two ruled columns (Recommended)".
  - Replay. Brad: "No Replay (Recommended)".
  - Pace. Brad: "As is (Recommended)". Agreed: about 11.5 s with one Sweep pass at the end.
  - Brad: "bring the word paths and ?t= freeze across". Applied to `hero-l3.js`: words curve down then across, outside the mark, lowest first. Start positions reassigned so left-column words start left and right-column words start right, which stops paths crossing. Sizes unchanged. Timeline, Sweep and pace unchanged. `?t=` and `?check=1` added. Check: no overlaps at rest or in flight at 1440 or 390; 60 fps on both. Brad asked for the four questions again in a new session; they were already answered above, so not re-asked.
  - Brad: "Add AI Policy to the animation in the last text slot bottom right". Applied: "AI policy" (sentence case, like the other nine) is the tenth item, right column row 5. Small size, starts low on the right. Both columns now hold five. No overlaps at 1440 or 390.
  - Brad: "approved, build it into v16 and publish". Applied: L3 replaces the four-business demo in `Website_Mockup_v16/index.html` (mark inline, no fetch). CSS in `shared/site.css`, script in `shared/hero.js`. Removed: the demo markup, `.panel`, `.demo-*`, `.ind-tabs`, `.flow*`, `.chip`, `.voices-key`, `.replay` rules, the demo block in `shared/site.js`, and nine demo-only icons. `.panel-cap` and the tabs script stay (the diagnostic page uses them). The demo lives on only in v14. Checks: word limits pass, overflow 0, no console errors, five pages at 1440 and 390. Published to the private preview (version 11).

## Part C: About
- Values. Brad: "Rewrite as values" (the four v15 principles are reopened as values).
- Tools list. Brad: "Im not sure about this now - what else could this page present to generate confidence and trust?"
- Tools style. Brad: "again, need more possible approaches for this page"
- Next: two value sets drafted, and a menu of trust-building blocks for About, given in chat.
- Values set. Brad: "Set A (Recommended)". Agreed: Your business first. / Straight answers. / People stay in charge. / Leave you stronger. (lines as drafted in chat)
- Blocks. Brad: "I'd like to say the first three - but that coudl be a lot of informaiton??" (Values + What we won't do; Breadth index as the graphic; What to expect + your information)
- What we won't do. Brad ticked: "Lock you into a contract, Replace your staff, Put client data in AI without rules". Not ticked: "Sell licences or take commission". Flagged: the site says in four places that we don't sell licences or take commission. Asked whether that is still true.
- Brad: "I can't guarantee I wont ever have an affiliate connection with a company and offer great deals to customers..."
- Agreed: soften all four mentions to a disclosure promise ("If we ever earn a referral fee, we tell you first"). "Clarity Engine is independent, based in Auckland" in the footer stays (ownership, not commission). Exact wording in the change list.
- Mock-up. Brad: "Yes, mock it up (Recommended)"
- Mock-up shown (lab only): industry index replaces the photo; story paragraph 1 trimmed to its first sentence because the index now lists the industries; "How we work with you" on ink (values A with kowhai mono numerals, plus "What we won't do": Lock you into a contract. / Replace your staff. / Put client details into AI before the rules are agreed.); "What to expect" in four lines (A free chat / The AI Clarity Check / You decide / Your information stays yours). Waiting on Brad.

### How the business actually works (Brad, 5 Nov 2026, word for word)
- Brad on the About mock-up: "you have completely misunderstood the business offefr. 15 minute chat. then a proposal and quote. then a full diagnostic of their business, including tests for staff on AI competency. the diagnostic then produces the training guides, setup strategy (custom instructions, security settings, projects set up, memory extraction from the overall tool they use and segregated to each relevant project etc). this setup is done by me alongside them, and is based on the results from the initial form. It also includes connecting their calendar, email etc. I set up their 'voice' for their email responses and test things. Over a longer period of time that two weeks (this steup is for the owner and the overall tool they use) - then once that is completed, I start to work my way around their team, providing 1-1 setup and then group training. also derived from the major diagnostic are the workflows that underpin the businesses operations and recommendations on which parts to begins using AI to automate, make more efficient etc.

  the initial setup has a fixed price. the ongoing training and support is a monthly investment on top of the intial setup.

  THATS how the busienss rolls.

  If they want to develop any of the bigger workflow automations the from generates they are priced on request. I will likely bring in external developers to produce this work, with me project managing it and adding a margin."
- Brad on his name: "I do not want to say 'I do the work myself'. I do not want to make it obvious I am a one man band. In addition, in the future I will collaborate with other contract developers and even bring in more sales people to expand the busienss."
- Brad on the index caption: "Cut the caption (Recommended)"
- Brad on the privacy line: "Yes, keep it"
- Offer table shown in chat (free chat, proposal, Check, setup, team monthly, projects on request). Answers:
  - Stage names. Brad: "I think there needs to be some mention of the need to 'stabiolise and upskill the team on the best practice use of AI in the workplace before larger AI slutions are considered. that the first step is get the basics workign well - automated emails, calendar integration, unified knowledge base etc"
  - Fixed price. Brad: "I'm wondering if the 'Clarity Check' carries enough weight. the diagnostic is a major piece of work - over 150 questions and gathering of information is included in this. it spits out multiple guides and documents as a result.. everything needed to set the business up and map future workflows"
  - Timing. Brad: "No time stated (Recommended)". Agreed: remove every "two weeks"; no durations on the site.
  - Voice. Brad: "'We' everywhere (Recommended)". Agreed: no "I" anywhere in site copy (customer demo voices excepted). Overrides the earlier "I for Brad" rule.
- Name. Brad: "AI Clarity Diagnostic (Recommended)". Agreed: "AI Clarity Check" becomes "AI Clarity Diagnostic" everywhere.
- Stages. Brad: "Yes, these four (Recommended)". Agreed: 1 AI Clarity Diagnostic / 2 Tailored setup / 3 Team training and support (monthly) / 4 Bigger AI projects (priced on request), framed as "basics first".
- Fixed price. Brad: "One fixed price for both". Agreed: one fixed price covers the diagnostic and Tailored setup; team training and support is monthly.
- Depth. Brad: "Yes, say 150+ (Recommended)".
- Consequence: the offer described across the site (two-week Check, stage-by-stage quotes, "I" voice) does not match. Impact list and new offer structure put to Brad before any more design work.

### Applied to Website_Mockup_v16 (5 Nov 2026, for Brad's review, not published)
- AI Clarity Check renamed AI Clarity Diagnostic everywhere (nav, titles, lockup, footer, copy).
- Every "two weeks" removed. Every site "I" changed to "we" (customer demo voices unchanged).
- Home: hero sub; stages now four ("Basics first. Then bigger things."); setup item 05 "One knowledge base"; tools caption now a referral-fee disclosure.
- Diagnostic page: track (free chat, proposal and fixed quote, 150+ questions, plan and guides); deliverables (skills check tested at the start, workflow map with what to automate first, training guides replace roadmap); "150+ questions" replaces the duration; FAQs on survey, licences and what happens after.
- Pricing: three pillars (Diagnostic and setup, one fixed price; Team training and support, monthly, no minimum; Bigger AI projects, priced on request, specialist developers managed by us); quote page table; track; lock-in and licence FAQs; "Can we stop after the setup?" replaces "Can we just do the Check?".
- About: lab version applied (industry index, no photo, no "I do the work myself", caption cut, values set A, what we won't do, what to expect rewritten for the real offer).
- Checks: word limits pass, overflow 0, no console errors.

- Email. Brad: "hello@clarityengine.co.nz". Applied: all seven brad@ addresses on the five pages now hello@clarityengine.co.nz. Launch list: the mailbox must exist and reach Brad.

## Part D: visual language
- Brad: "delete the alt branch - is this needed?" Not needed (his pick was the branch version and its two useful parts are ported). Deleted locally; this session can't delete GitHub branches, so `claude/sweet-shannon-l3-alt` needs deleting by hand.
- Brad: "just lkeep going with the next task of hte build". Started Part D.
- Proposal A (5 Nov 2026, lab `01_Brand_System/Visual_Language_Lab/vl-a.css`, CSS only, nothing live). Two signature elements, both from the new hero:
  - Ruled index: sets sit on hairline rules, never in boxes (the hero's end list). Home stages lose their cards, icons and connecting line. The Pricing panel and the Contact form lose their boxes.
  - Large numerals: numbered content opens with a large Geist Mono numeral (56 px stages, 72 px pricing pillars), the one size jump in a section. Stage 01 in tide, the rest in ink.
  - Trade-off: removing the stage icons loses a quick visual cue per stage; the numerals carry the order instead. No new colours.
  - Sent: before-and-after pairs for Home stages, Pricing pillar, Contact.
- Brad on proposal A: "no, Im not willing to number throughout the site. link me to the html I can open to see the site as it is atm." On the stage icons: "no numerals". On numeral colour: "no numerals".
  - Agreed: no large numerals anywhere. Proposal A is not applied. The ruled-index half (no boxes) is not yet decided. Brad is reviewing the live preview first.
  - Open point: Pricing already shows small "01", "02", "03" above each pillar (live since v15). Not changed; flagged to Brad.
  - Brad: "show me the proicing umbers" (screenshot sent). Asked keep or remove. Brad: "Take them out (Recommended)". Applied: the three `pillar-num` lines removed from `pricing.html`, the `.pillar-num` rule removed and `.pillar h2` top margin set to 0 in `shared/site.css`. Checks pass. Published (version 12). The site now has no section numbers.

- Part 4, back to the reference (5 Nov 2026). Brad's answers, word for word: "1 - yes brilliant noise, diagnostic page, remove the lines too", "2 - How we work - you have called it Work", "3 - delete the aniumation entirely - its shit", "4 - remove any references to 'made up busienss' etc.", "Do not deviate from the original refrence site." Full message in `00_Governance/Sessions/Prompts/2026-11-05-WEBSITE_V16_BACK_TO_REFERENCE.md`.
- 6 Nov 2026: style sheet (`WEBSITE_V16_STYLE_SHEET.md`) and short Pricing words (`WEBSITE_V16_PRICING_COPY.md`) written and sent to Brad for one yes. Flagged: the reference itself uses numbers, lines and boxed stage cards; the style sheet drops all three on Brad's say. Nothing built yet.

- 6 Nov 2026: Brad "Yes, build it". Steps 2 to 8 done and published (version 13). Checkpoint `00_Governance/Sessions/Checkpoints/2026-11-06-WEBSITE_V16_BACK_TO_REFERENCE_DONE.md`.
- 6 Nov 2026: Brad "Yes, use the plan". Home hero right side is now a still setup plan in a product frame, no numbers inside. Published (version 14).
## Agreed change list

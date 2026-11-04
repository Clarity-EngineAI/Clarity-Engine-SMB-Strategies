# Checkpoint: website v14, Brad's decisions applied (CE-WEB-DESIGN-RETHINK)

In plain words: v14 renames the product AI Clarity Check, rewrites the copy to follow Brilliant Noise's shapes, makes the FAQ match theirs, and adds a preview bar so Brad can flip fonts, colours, phone hero order and a word-for-word Brilliant Noise copy draft on the live preview.

Date: 4 November 2026. Status: Waiting on Brad. Branch `claude/vibrant-feynman-h9cd6z`, from `main` (v13 merged).

## Brad's answers and what was done
1. Fonts, "show me both": Type switch, Archivo or PP Neue Montreal. Montreal Bold is browser-thickened Medium because no Bold file is on hand.
2. Colours, "show Tidal ink and kōwhai as a mockup": Colour switch. Kit values from v12 `base.css`. Greys that were hard-coded on black are now tokens so the switch reaches them.
3. Name: AI Clarity Check, everywhere (titles, nav, hero lockup, stage card, note page, footer).
4. Phone hero, "not sure", then "both, show me on a phone": Phone hero switch. Headline first keeps the promise and buttons on the first screen; picker first pushes the headline below it on a 390px phone.
5. FAQ, "same as Brilliant Noise": every answer open, hairline between, plus marks removed (as their page, read 4 Nov 2026).
6. Other edits, "match Brilliant Noise more closely, use their copy with our name": two layers.
   - Ours: copy rewritten to mirror their section shapes and sentence lengths; stage cards take their name, tag and bold-first-sentence pattern; hero buttons, nav and footer links follow theirs.
   - BN copy: `shared/copy-bn.js`, their copy word for word with Brilliant Noise and MakeSense swapped. A yellow warning shows on screen whenever it is on. Not swapped in: their reviewers' names (real people), registration and VAT numbers, and the client-logo heading.

## Checks
- `site-check.js` on the default view: all word limits pass, sideways overflow 0 at 1440 and 390, no console errors, all Archivo and Geist Mono weights load. Every switch combination also has overflow 0.
- Screenshots in the session scratchpad only.

## Published
https://claude.ai/artifact/R366VTz1kWbLCvfHvEJ7E5 (same preview, now v14). Montreal files copied server side from the v12 artifact, never committed.

## Round 2 (same day)
- Brad picked Archivo, Tidal ink and kōwhai, headline first. Tidal is now the `:root` palette; the Montreal, blue palette and picker-first code is removed; the bar keeps only the copy switch. Montreal files removed from the folder and the preview.
- Brad: the site does not say what gets set up. Added a home section "What gets set up" after the stages: six ruled items (business accounts, privacy settings, business instructions, your voice, projects with the right files, AI policy) and a "Setup record" page in a frame showing before and after. Contents from `WEBSITE_STRATEGY_V2.md`, stage 2.
- Restored decided terms that round 1 had changed to mirror Brilliant Noise: stage names (Tailored setup, Hands-on training, Building good habits, Bigger AI projects), menu (How we work, Pricing, AI Insights, About, Contact) and "Book a free chat".
- Checks: word limits pass, overflow 0 at 1440 and 390, no console errors.

## For Brad
1. Edit the copy. The BN copy layer is their writing and must not ship; use it only as a reference.
2. Check the six setup items against what you actually set up for clients.
3. Still open from v13: McKinsey figures at source, the six deliverables, the staff-confidentiality answer, real reviews.

## Round 3 (same day): hero demo
- Brad: the site felt bland, and the real problem was the hero demo. It didn't say what it was for, and the industry pills didn't look clickable. Colours stay as they are (Tidal) if the demo is fixed.
- Rebuilt the demo with a heading ("Try it. Same request. Two answers."), one line on how to use it, and labelled steps ("Your business", "The request", "Without setup", "With setup").
- Two versions behind the preview bar's "Demo" switch:
  - A: four labelled tiles with icons (hammer, briefcase, coffee, wrench) that look like buttons. They step through the businesses every 7 seconds, with a fill bar, until someone touches the panel.
  - B: a dropdown for the business and a "Without setup / With setup" switch showing one answer at a time.
- New Phosphor bold icons: hammer, briefcase, coffee, wrench, check, caret-down.
- Checks: word limits pass, overflow 0 at 1440 and 390, no console errors.

## Round 4 (same day): demo rebuilt around the real service
- Brad: the before/after chat examples were off track. The service builds a business voice plus each person's own voice. An agent picks up an incoming complaint or enquiry, drafts the reply, tells the person a draft is waiting, adds the action to the CRM and books the follow-up in the calendar.
- The demo is now "A message comes in. Here's what happens." Pick one of four businesses (tiles, which step through on their own until touched). Five steps then appear in turn: Comes in (complaint or enquiry), Reply drafted in your voices (business voice and the person's own voice, marked in the draft with a key), You're told (in Drafts, nothing sent without you), CRM updated, Follow-up booked. A Replay button runs it again.
- The A/B demo switch is removed. The setup list's voice row now reads "Your voices: a voice for the business, and one for each person."
- Open: CRM and calendar actions are not in the approved stage 2 setup list (`WEBSITE_STRATEGY_V2.md`). Brad to say whether they are part of Tailored setup or Bigger AI projects, so the site doesn't promise more than the setup includes.

## Round 5 (same day)
- Brad: calendar yes, CRM no. The CRM step is removed from the demo (four steps now). "Email and calendar" is added to the setup list as item 06 and as a row in the setup record. This was added on Brad's word; `WEBSITE_STRATEGY_V2.md` stage 2 should be updated to match.
- Every example is now an emailed message. The café is an emailed complaint from Jess Patel, not a public review.
- Brad asked whether replying to public reviews is easy. The answer was given in chat. It isn't part of the site.

## Round 6 (same day): Pricing, About, Contact
- Built `pricing.html`, `about.html` and `contact.html`, with the layouts of Brilliant Noise's services, about and contact pages in our styling. Menu and footer links on every page now point to them. All five pages pass the checks: word limits, no sideways scroll at 1440 or 390, no console errors.
- The content comes from `WEBSITE_STRATEGY_V2.md` section 8 and the v2 wireframes: no prices; a fixed quote after the free chat; what changes the quote for each stage; monthly support agreed separately; bigger work quoted per job.
- For Brad to check:
  - About has a visible placeholder for his story (from the story session).
  - The four principles are drafts drawn from existing rules: safe before clever, people decide, your tools not ours, plain English. The "values from v1" were not found in the repo.
  - The photo is `brad-friis.webp` from v11.
  - The contact booking link and form are previews only.

## Round 7 (same day): photo fix and handoff
- Brad: "starting to look very good, some fine tuning still required". The photo of Brad was far too large everywhere and broken on phones.
- Cause: the image's own height (1181px) beat the layout because the CSS set no `height: auto`. Fixed. The photo is now 260px wide on desktop. On phones it is 96px, sitting beside the name above the heading.
- Added `12_Business/Marketing/site-publish-prep.py` (the publish recipe as a script). `site-check.js` now checks all five pages by default.
- Next session: `00_Governance/Sessions/Prompts/2026-11-04-WEBSITE_V15_FINE_TUNE.md`.

## Round 8 (same day): booking link
- Brad's Cal.com link (https://cal.com/clarity-engine/ai-intro-chat-clarity-engine) now sits behind all seven "Book a free chat" and "Book online" links, opening in a new tab. The JS that blocked booking links in the mockup is removed. The forms are still mock only.
- Styling lives in Cal.com: Settings > My account > Appearance. Recommended settings are in the v15 prompt.
- Cal.com's docs don't confirm a theme parameter in the link URL, so none is used.

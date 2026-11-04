# Checkpoint: website v15, Brad's interview applied (CE-WEB-DESIGN-RETHINK)

In plain words: Brad was interviewed page by page. His answers are in `12_Business/Marketing/WEBSITE_V15_NOTES.md` (word for word), and all 15 agreed changes are applied to `01_Brand_System/Website_Mockup_v14/`.

Date: 4 November 2026. Status: Waiting on Brad's review. Branch `claude/trusting-turing-0tt67t`, from `main` (v14 merged).

## What changed
- Home: demo Building becomes Insurance (Kevin, Sam's first-house enquiry, shield-check icon). Names: Mere to Molly, Wiremu to Kyle, customers Tom Harris and Anna Collins. Aroha is the one Maori name. Setup record now an 8-person insurance adviser. Grok removed from the tools row.
- AI Clarity Check: building examples become Kyle's plumbing company (fan, before/after email). McKinsey stats corrected ("9 in 10", 37% "added to their profit", 6% with "real value", full report title). Still [VERIFY]: figures came from search snippets of McKinsey's pages, not the PDF.
- Shared "Get in touch" form on the Check page and Contact: "How can we help?" (A free chat / A question / I'm a client / Something else), name, email, phone (optional), then chat questions or a message box. Works with no JavaScript (all fields show). Replaces the old Check form and Contact's "Rather send a note?".
- Pricing: quote page now insurance advisers; "Travel outside Auckland" added to the Check and Setup quote factors; quote "within two working days".
- About: story placeholder replaced (no "I"; 25 years alongside NZ businesses, the market and offer questions, AI in the same place). Intro now "In person anywhere in New Zealand, or by video." "Where we work" rebuilt as one statement, one typeface, ink and slate only.
- Contact: "Based in Auckland. In person anywhere in NZ, or by video."

## Correction made during the session
The Pricing question "each list has only one item" was wrong: a text-stripping step hid list items. The lists already had team size and tools. Only "Travel outside Auckland" was added.

## Checks
`site-check.js`: all word limits pass, overflow 0 at 1440 and 390, no console errors. Form switching tested in a browser on both pages.

## Published
https://claude.ai/artifact/R366VTz1kWbLCvfHvEJ7E5 (same private preview, now v15).

## Launch list (not done)
- Build the quiz, or the Home quiz button is a dead link.
- Form sending: a Cloudflare Worker with `send_email` and Turnstile (recommended, free, beta) or Formspree. Research in the notes.
- Open the McKinsey PDF and confirm the three figures.
- Hide the made-up reviews band.
- Written terms must match "stop after any stage" and "no lock-in".
- bradfriis.com: remove "Available for commercial roles"; align the Clarity Engine description.
- Update `WEBSITE_STRATEGY_V2.md` stage 2 for email and calendar (carried from v14).

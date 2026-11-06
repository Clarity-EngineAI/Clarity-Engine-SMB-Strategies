# Checkpoint: v12 headline swap and builder switch

6 November 2026, 11:15 PM. Task CE-WEB-V12-LAST-ATTEMPT. Status: Review. Mockup only, nothing live. Follows `2026-11-06-WEBSITE_V12_FONT_DECIDED.md`.

## Done
- Previous save receipt committed on its own: `1b25a0e1` on `claude/website-rethink-20261104`, remote matches.
- Builder switch ("AI with no setup" / "Clarity Engine setup"): Impeccable context loaded PRODUCT.md and DESIGN.md cleanly. Polish: the per-step AI lines moved from small text to body size with balanced wrapping, so the view's point reads above the role labels. Checked at 1440 and 375 (no sideways scroll, tab switch works, fonts load). Detector: same 10 findings as before (9 ruled-line padding, 1 chip border), all known false positives. Saved `92b2108f`, remote matches.
- Headline swap, Brad's request in chat 11:04 PM: screen 1 is now "Your team is already using AI. Do you know if they're using it well?" (Brad's wording) with the lead "We set it up around your business and teach your people to use it well." Screen 2 band is now "AI setup and training for your business." The earlier order stays at `index.html#header-2`. Long-headline size moved to the default. COPY_CHANGES 32 and 33, SPEC header versions, README updated. Shots: `Website_Mockup_v12/shots/headline-swap-hero-1440.png`, `headline-swap-hero-375.png`, `headline-swap-band-1440.png`. 0 em dashes.

## Waiting on Brad
- Confirm the swap on screen.
- Wording echo: the hero lead and the band text both end "use it well", right after the headline's "using it well?". Suggestion only, not applied.

## Next
B1 AI policy template: `00_Governance/Sessions/Prompts/2026-11-06-AI_POLICY_TEMPLATE_B1.md`. Model: Claude Opus 5.5, high.

## Save
Headline swap and these records saved in one CE-130 commit after this checkpoint; see `git log` on `claude/website-rethink-20261104`. Lock released after remote check.

# Checkpoint: website strategy v2 revised (CE-WEBSTRATEGY-V2-REVISE)

In plain words: strategy v2 now presents the first stage as a business assessment with the owner and team, never as a form. Every name still to decide is in a new terms register with a recommendation. "Settling in" is gone. Useful content from older files is reused and recorded. No website page was changed.

Date: 4 November 2026. Status: Review. Model used: Claude Opus 5.5. No helpers.

## Outputs
- `12_Business/Marketing/TERMS_TO_DECIDE.md` (new, Review): 18 entries, T01 to T18. AI Insights (T18) Decided; T16 screen headings Open; the rest Recommended.
- `12_Business/Marketing/WEBSITE_STRATEGY_V2.md` (revised, still Review): copy rules 10 and 11 added; stage 1 is "Business assessment"; stage 4 is "Stage 4, name to decide"; visitor questions on every home screen; visitor routes; new section 15 (reused content with source paths) and section 16 (background, internal use only, holding all form and tool citations); decisions D7 (names, each linked to its T entry) and D8 (what the assessment promises).
- `12_Business/Marketing/WEBSITE_STRATEGY_V2_DIAGRAMS.html` (updated to match).
- `00_Governance/Sessions/Prompts/2026-11-04-WEBSITE_DESIGN_RETHINK.md` (now reads the register first and applies copy rule 10).
- v1 (`WEBSITE_STRATEGY.md`) untouched.

## Recommended names (for Brad to confirm)
Business assessment, Safe setup, Hands-on training, Making it stick, Bigger AI projects. Quiz "Where do you stand with AI?". Pricing page "How pricing works" (keeps the approved link words; Brad had said "How we quote"). Floating button "Book a free intro". "What you get". AI-fit labels: Good fit, Fit with checks, Keep it human, Use your software (four, not three).

## Checks run
- Em dashes: 0 in all three files (grep count).
- "Settling in": appears only where v2 says it is withdrawn (lines 3, 81, 85).
- Client-facing sections 1 to 11 searched for form, tool produces, generate, output, produce. Remaining hits: the new copy rule itself, "habits form", "in its real form", and the contact page's enquiry form. All acceptable.
- Every T code used in v2 (T01 to T18) has a register entry. 31 working terms counted in both v2 and the register, none missing.
- Every cited path tested. Not found on disk, as expected: `/mcp` (a command), the branch name, `resources/*` and `setups/*.html` (site-relative; both folders exist in the working copy), and `2026-11-03-SETUPPLAN_OUTPUT1_BUILT.md` (confirmed present on branch `claude/form-platforms-chatgpt-20261030`).
- Quotes rechecked: `Discovery_Pack_Tool/README.md` line 27, `12_Business/Operations/README.md` line 7, `training-and-support.md` sentence, and the approved words in `WEBSITE_STRATEGY.md` lines 176, 246 and 250.
- Citation fix during checks: the approved words are in v1 section 5, not section 6. Corrected in both files.
- Nervous-owner read of the home journey: screen 3 said the first step was the assessment, but the true first step is the free intro. Fixed in v2 and the diagrams.

## Not checked
- The diagrams page was not reopened in a browser after the text edits (string replacements inside existing elements only).
- No owner has read the register or the revised strategy.

## Next
Brad reviews the revised v2 (section 14, D1 to D8) and the register's recommendations. Then the design rethink: "Website design rethink: resume Clarity Engine from 00_Governance/Sessions/Prompts/2026-11-04-WEBSITE_DESIGN_RETHINK.md." TypeUI must be authorised via `/mcp` first.

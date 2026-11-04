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

## Update, same day: Brad's answers on the register
- Decided: T01, T03, T05, T06, T07, T09 (menu label "Pricing"), T10 ("Book a free chat" on the floating button), T11, T13 (menu How we work, Pricing, AI Insights, About, Contact; tool choice on the page, not the menu), T14, T15 ("AI policy (staff agreement)"), T18. Brad: the others are fine for now and can be changed later.
- Still open, with recommendations: T02 "Tailored setup" (replaces "Safe setup", which Brad's balance rule shows is too simple), T04 "Building good habits" (Brad's own idea, over "Embed good habits"), T08 core message (Brad: still needs work; option 1 recommended), T10 last screen "Book a free 15-minute chat", T12 "Design A, B and C" (explained in plain words), T17 five lines with "Fit it to your business and your people, safely." T16 open for the design stage.
- New copy rule 12 (Brad): plain, but not too simple. Every line keeps the selling point, AI fitted to the business and its people.
- New D9: "Our part and your part" per stage, recommended briefly on the site and in full in the assessment.
- Checks: 0 em dashes in all edited files; no old names left in client-facing text (only the history notes); every T code resolves.
- Second update, same day: Brad decided T02 "Tailored setup" with the line "Fitted to your business and your people, and made safe.", T04 "Building good habits", and the last home screen button "Book a free 15-min chat". Still open: T08 core message, T12 design names, T17 home screen 2 lines, T16 headings.
- Third update, same day: Brad accepted T08 core message "AI fitted to your business and your people, set up safely and taught by a real person.", T17 five lines on home screen 2, and T12 Design A, B and C. Only T16 screen headings remain open (design stage).
- Approval, same day: Brad said "Approve as recommended" in chat. Strategy v2 approved with D1 to D9 as recommended (D-WEBSTRATEGY-V2-20261104). v2 now replaces v1 (kept unchanged as history). Next: CE-WEB-DESIGN-RETHINK.

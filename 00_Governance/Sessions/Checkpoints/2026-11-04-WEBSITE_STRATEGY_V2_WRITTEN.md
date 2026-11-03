# Checkpoint: website and marketing strategy v2 written (CE-WEBSTRATEGY-V2)

In plain words: the new website strategy is written and waiting for Brad's review. It shows the five stages, a building-company walkthrough with a rated workflow, a quiz as the first free step, and a brief for a full design rethink. No website page was changed.

Date: 4 November 2026. Status: Review. Model used: Claude Opus 5.5, with three read-only research helpers (business files, site and brand files, web research) in plan mode.

## Outputs
- `12_Business/Marketing/WEBSITE_STRATEGY_V2.md` (Review)
- `12_Business/Marketing/WEBSITE_STRATEGY_V2_DIAGRAMS.html` (Review)
- The approved v1 (`WEBSITE_STRATEGY.md`, D-WEBSTRATEGY-20261029-4200) is untouched and stays in force until v2 is approved.

## Brad's answers in chat, 4 November 2026 (recorded as statements, carried into v2)
- No prices on the site. Pricing page becomes "How we quote".
- Proof: Google-review-styled cards, 5 gold stars, short excerpts. Placeholders in mockups only. No Google Business Profile yet; reviews will come from elsewhere first.
- In person in Auckland, by video across NZ. Customers: solo operators to SMBs of up to 30 staff.
- Use his five stages. Stage 4 "Embedding" replaced by working name "Settling in"; Brad's preferred direction "Onboarding and Training" recorded for further exploration. Stage 4 covers weekly check-ins, written how-we-do-it steps, 6-week skills recheck. Group or one-to-one training is set at the first consultation.
- Worked example: a building or construction company, shown as a walkthrough for a type of business, no "sample" label. Claude flagged that presenting a made-up business as a real client would breach the Fair Trading Act; Brad accepted the business-type walkthrough.
- Built-in, tool-neutral screens rather than real screenshots. "What you receive" shows setup plan, ranked workflow map, AI policy, staff guides and skills check.
- Voice: "we", with Brad named. Photos from bradfriis.com until new ones.
- Main asks: a short quiz (name and questions explored later; must flag good prospects; free result, email for full report) and a floating "Book a free intro" button. Cheat sheets kept, behind the quiz.
- AI policy may be listed now; build it next.
- Blog named "AI Insights" (not Field notes).
- Socials: LinkedIn; spaces kept for Facebook, Instagram, YouTube (not set up).
- MBIE co-funding: check first, then decide. Brad's background: placeholder for now.
- TypeUI authorised for design exploration in mockups only: section catalogue, design-system tools, generation workflow, and components for UI examples, sequences, motion, buttons, drop-downs. Judged with impeccable; nothing to the live site without Brad's choice.
- Colours and look not committed. Previous web designs were not good enough; a total rethink, testing the existing palette first, palette may change.
- Hero direction open: messy to clear, AI slop versus tuned, and what you receive all to be explored.

## Checks run
- Every file path cited in v2 tested for existence (13 paths; one checkpoint found only on branch `claude/form-platforms-chatgpt-20261030`, citation corrected to say so).
- Key quotes grepped against source: "No client lesson..." (`training-and-support.md` line 33), the review order (`outputs.py` line 344), staff form (`CE-005_FACILITATOR_GUIDE.md` line 7), owner-only import (`Discovery_Pack_Tool/README.md` line 27), AI policy missing (`12_Business/Operations/README.md` line 7), 6-week retest (`STAFF_CHECK_STRATEGY.md` line 210), guide colour hex values, retired colours still in `style.css` line 7.
- Em dash count 0 in both new files. Diagrams page opened in the browser pane and renders.

## Not checked
- Commerce Commission 2019 review infographic; MBIE co-funding; Google-styled card trademark question; the reference sites named for the design stage.
- No owner has read the strategy. The home journey was read by Claude as a nervous owner only.

## Next
Brad reviews `WEBSITE_STRATEGY_V2.md` and answers decisions D1 to D6 in its section 14. Then the design-stage task (`00_Governance/Sessions/Prompts/2026-11-04-WEBSITE_DESIGN_RETHINK.md`). TypeUI must be re-authorised via `/mcp` before that task.

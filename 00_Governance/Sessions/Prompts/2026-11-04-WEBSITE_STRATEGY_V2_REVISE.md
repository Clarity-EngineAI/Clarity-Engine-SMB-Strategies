Website strategy v2 revision: resume Clarity Engine from 00_Governance/Sessions/Prompts/2026-11-04-WEBSITE_STRATEGY_V2_REVISE.md.

Model: Claude Opus 5.5, high reasoning. Reason: positioning and naming judgement across a long strategy, with source checks.
Machine: Mac.
Task: CE-WEBSTRATEGY-V2-REVISE. Status: Not started. Written 4 November 2026 from Brad's feedback on v2.
Manifest version: entry "Website strategy v2 written | 4 November 2026".

## In plain words
Brad reviewed strategy v2 and wants three changes before he approves it:
1. Do not reveal that the setup is driven by the discovery form. Present it as a consultation, or a business assessment.
2. "Settling in" is the wrong term. Brad was promised a note of every term that needs more thought and planning, and v2 does not have one. Build it.
3. Look at two older files for content that saves time. Do not copy their design or structure; this is a fresh take on the website.

Then hand over to the design rethink.

## Read first, in this order
1. `12_Business/Marketing/WEBSITE_STRATEGY_V2.md` (the file you are revising) and `WEBSITE_STRATEGY_V2_DIAGRAMS.html`.
2. `00_Governance/Sessions/Checkpoints/2026-11-04-WEBSITE_STRATEGY_V2_WRITTEN.md` (Brad's answers of 4 Nov 2026).
3. `12_Business/Marketing/Website/Wireframes_v2/index.html` (26 page layouts with picture sizes) and `12_Business/Marketing/Website/SLOT_MAP.md`.
4. `12_Business/Marketing/WEBSITE_STRATEGY_DIAGRAMS.html` (v1 pictures: sitemap, home screens with a visitor question for each, ask ladder, visitor routes).
5. `AGENTS.md` client-facing copy rules.

## Steps (prove each before the next)

**1. Terms register.**
- Create `12_Business/Marketing/TERMS_TO_DECIDE.md`. List every name or phrase in v2 that is a working term, not a decision.
- At minimum include:
  - the name for the first stage (consultation or business assessment)
  - all five stage names
  - stage 4 ("Settling in" is rejected; Brad's direction was "Onboarding and Training", which clashes with stage 3)
  - the quiz name
  - the three AI-fit labels (Good fit, Fit with checks, Keep human, Existing tool first)
  - the core message
  - "How we quote"
  - the floating button words
  - "What you receive"
  - the three hero direction names
  - header menu labels
- For each term give:
  - the current working term
  - why it is open
  - 3 to 5 options in plain NZ English
  - your recommendation, with one line on why
  - status: Open, Recommended or Decided
- Mark "AI Insights" as Decided (Brad, 4 Nov 2026).
- Check: every working term used in v2 appears in the register. Grep v2 for each stage and label name.

**2. Reposition the form as a consultation or business assessment.**
- On every client-facing idea in v2 (messaging, page plans, home screens, walkthrough, quiz, emails, socials), describe stage 1 as a consultation or business assessment with the owner and the team: conversations and short questions for each person.
- Never say a form or tool produces the plan.
- Keep it truthful. Do not claim anything the assessment does not do.
- Internal source citations to the form files stay, but move them into a background section headed for internal use only.
- Add a rule to the copy rules: client-facing words never mention the form, the tool or automatic generation.
- Check: grep v2's client-facing sections for "form", "tool produces", "generate" and "output".

**3. Mine the two older files for reusable content only.**
- List what can be reused to save time: page list, picture sizes and ratios, slot map, visitor questions per screen, visitor routes, wording already approved (D-FIRSTWORDS-336-9d2c).
- Record each reuse in v2 with its source path.
- Do not copy layouts, section order or visual style. Say in one line what you deliberately did not reuse.

**4. Revise v2.**
- Apply steps 1 to 3. Replace "Settling in" with a neutral placeholder ("Stage 4, name to decide") pointing to the register.
- Update section 14 decisions so that each naming decision links to its register entry, with your recommendation.
- Keep the status as Review. Keep v1 untouched.
- Update the diagrams page to match.

**5. Checks.**
- Re-run the path and quote checks from the v2 checkpoint.
- Confirm 0 em dashes.
- Read the home journey as a nervous NZ owner who has never heard of the form: is it clear what happens first?

**6. Hand over to the design rethink.**
- Update `00_Governance/Sessions/Prompts/2026-11-04-WEBSITE_DESIGN_RETHINK.md` so it reads the terms register and uses the agreed or recommended names.

## Rules
- Do not change any website page.
- No invented clients, results, prices or quotes.
- NZ English, plain words, no em dashes, no emojis.
- Recommend, then ask Brad to confirm.
- Ask Brad only what the files cannot answer, in one message, each question with a recommended default.

## Close-out
1. `PROJECT_MANIFEST.md`.
2. A checkpoint in `00_Governance/Sessions/Checkpoints/`.
3. `NEXT_SESSION.md` and `NEXT_SESSION_MANIFEST.md`.
4. One line in `FIND_IT.md` for the terms register.
5. Commit and push explicit paths per `00_Governance/CE-130_ROUTINE_SAVING_POLICY.md`.

## Approval gate
Brad approves revised v2 and the register's recommended names. Only then does the design rethink start:
"Website design rethink: resume Clarity Engine from 00_Governance/Sessions/Prompts/2026-11-04-WEBSITE_DESIGN_RETHINK.md."
TypeUI must be authorised via `/mcp` before that design task.

## All next steps in order
1. This revision task (Opus, high).
2. Brad reviews revised v2 and the terms register.
3. Design rethink (Opus, high). Prompt: `00_Governance/Sessions/Prompts/2026-11-04-WEBSITE_DESIGN_RETHINK.md`.
4. Separate build tasks from v2 section 12, each its own session:
   - B1 AI policy template (Opus)
   - B2 workflow output and AI-fit rating (Opus)
   - B3 quiz questions and scoring (Sonnet)
   - B4 email tool and privacy page (Sonnet)
   - B6 Brad's story session (Sonnet)
   - B7 MBIE co-funding check (Sonnet)
   - B9 staff skills check (Sonnet)
   - B10 retire old colours, after a palette is chosen (Haiku)
   - B5 (Google Business Profile, real reviews) is Brad's to do.

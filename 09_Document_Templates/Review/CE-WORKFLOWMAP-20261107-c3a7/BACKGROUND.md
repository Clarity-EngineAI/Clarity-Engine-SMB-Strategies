# Workflow map and AI-fit rating: background

7 November 2026, 1:15 AM NZDT; updated 7 November 2026, 2:20 PM NZDT (section 7b). Task B2 (`12_Business/Marketing/WEBSITE_STRATEGY_V2.md` section 12). ID CE-WORKFLOWMAP-20261107-c3a7. Version 0.1. Status: Review. Brad approves it as a master standard; drafting does not.

In plain words: why the map and the rating work the way they do, where each rule came from, and what was and was not checked. The client never sees this page.

Files:
- Template, filling guide and rating method: [WORKFLOW_MAP_TEMPLATE_v0.1_Review.md](WORKFLOW_MAP_TEMPLATE_v0.1_Review.md)
- Filled example (building company from the website): [example/WORKFLOW_MAP_EXAMPLE_BUILDER_v0.1_Review.html](example/WORKFLOW_MAP_EXAMPLE_BUILDER_v0.1_Review.html)
- Check evidence: `shots/` (A4 print as PDF, desktop 1280 and phone 375 screenshots)

## 1. Purpose

The website promises a "Workflow map: your main work, step by step, rated for AI" (`01_Brand_System/_Archive/Website/Website_Mockup_v12/index.html` line 300) and shows a builder walkthrough with four ratings (lines 212 to 271). Strategy v2 lists the map as planned and the rating as missing (section 16). The ratings' names and meanings were decided by Brad on 4 November 2026 (T07, D4). This task gives both a reusable form and a method.

## 2. Requirements and acceptance checks

| # | Requirement | Source | Result |
|---|---|---|---|
| R1 | Uses the four decided ratings, with their decided meanings | Strategy v2 section 5, D4 | Pass. Same names and one-line meanings as the website key. |
| R2 | Each step records what goes in, what comes out, who checks, what stays private and what happens if it's wrong | Strategy v2 section 5 "The depth, shown on click" | Pass. Plus who, how often and what's used now. |
| R3 | The rating method reproduces the website's builder ratings | Website lines 251 to 265 | Pass. All 8 steps rated by the four questions match (2 good fit, 3 with checks, 2 kept human, 1 software). The first ordering failed on two steps and was corrected (section 3). |
| R4 | Gaps are printed, never filled in; AI suggestions stay proposals | `OUTPUTS_PLAN.md` output 3 checks | Pass. "Not rated yet" rule; "Still to find out" section; agreeing the map sets nothing up. |
| R5 | Existing tools before AI | `outputs.py` review order (process, existing tool, AI, automation) | Pass. Question 2 rates Use your software before any AI rating. |
| R6 | Feeds the approved AI policy without contradicting it | `CE-AIPOLICY-20261106-b1e4` Part A, `{{policy.kept_human}}` | Pass. Part A A5 maps ratings to policy fields. Example matches the policy example's checkers, private items and kept-human list. |
| R7 | People keep consequential decisions; AI never sends, pays, signs or agrees | AGENTS.md core controls | Pass. Rating rule and Part B section 4. |
| R8 | No promised savings, prices or results | Strategy v2 copy rule 3, 6 | Pass by read-through. "Where to start" says "happen often and are quick to check", not time saved. |
| R9 | Reusable: client facts are fields | AGENTS.md master and client boundary | Pass. 9 step fields and 10 document fields, each step field with Ask this, Write down this and If it's missing. |
| R10 | Plain NZ English; no codes, em dashes or draft labels in the reader's copy | AGENTS.md style rules | Pass by search: 0 em dashes; no codes in Part B or the example. |
| R11 | Brand and document style | `GUIDE_AND_DOCUMENT_STYLE.md` | Pass with one noted departure (section 5). |
| R12 | Accessible: labelled fields, readable contrast, works on a phone, colour never alone | Design rules; style guide rule 4 | Pass. 3 fields labelled (browser accessibility tree); lowest text contrast 7.0 to 1 (slate chip on white); no sideways scroll at 375 px; chips carry words and a shape; brand fonts load. |

## 3. How the rating works, and why

Four questions in order; the first yes wins:
1. Is this step where something gets decided (judgement, price, promise, a decision about a person), or does it need information that must stay out of AI? Human only.
2. Does software the business already pays for do it? Use your software.
3. Will the draft tell someone outside the business facts, prices, dates or promises they will rely on? Fit with checks.
4. Otherwise: Good fit.

Why this order:
- Decisions first, because they are the highest cost of error and MBIE says a person "should always be involved" in decisions about money and similar (source below). It also stops a decision step being waved through as "software does it". In the first draft, software came first and "Price the job" became Use your software (the estimating spreadsheet). Moving decisions first fixed it.
- "Writing up a decision is not making it." Without this line, "Variations" became Human only because it records a promise. The website rates it Fit with checks: AI writes the note, people set the price and get sign-off. The rule now asks whether the step itself decides.
- Software before AI follows the existing review order in `02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/outputs.py` (`_plan`, "Review process and existing-tool options before AI and automation") and business.govt.nz's advice not to "force technology into every process".
- Outside readers decide between the two AI ratings, matching business.govt.nz's tiers: rewriting and turning notes into a checklist are low risk; sending customer messages, changing prices and updating customer records are higher risk.
- "More careful when unsure", "Not rated yet" and "never sends" carry over from the outputs plan and the AI policy.

The rating does not replace the 13-point risk review in `outputs.py` (`risk_fields`). That review is for each improvement project before any build. The rating is a quick first sort of everyday steps.

## 4. Sources checked (7 November 2026)

| Source | What it says | How it is used |
|---|---|---|
| [MBIE, Responsible AI guidance for businesses: use and outputs](https://www.mbie.govt.nz/business-and-employment/business/support-for-business/responsible-ai-guidance-for-businesses/artificial-intelligence-system-specific-considerations/use-and-outputs) | Human review depends on reliability and "tolerance for the impact of inaccuracy". "If an AI system is helping to make big decisions, like those about money, health, or the law, a person should always be involved." Warns of automation bias. | Question 1 order; "If it's wrong" field decides the rating; named checker, not "someone". |
| [business.govt.nz, How AI can help your business](https://www.business.govt.nz/operations/getting-started-with-ai/how-ai-can-help-your-business) (last reviewed 26 August 2026) | Low risk: rewrite an email, turn notes into a checklist. Higher risk: sending customer messages automatically, changing prices, updating customer records. "Focus on tasks where results can be checked by a person." Quick check: time saved, ease of review, risk, frequency, value. | Question 3; "Where to start" uses frequency and ease of checking (not time saved, which is unmeasured). |
| [Dell'Acqua and others, "Navigating the jagged technological frontier"](https://pubsonline.informs.org/doi/full/10.1287/orsc.2025.21838), Organization Science | Field experiment, 758 consultants. AI helped on 18 tasks inside its abilities (more tasks, faster, higher quality) and made people 19 percentage points less likely to be right on a task outside them, within the same kind of work. | Why each step is rated separately rather than rating a whole job. Not quoted to clients. |
| [NIST AI 600-1, Generative AI profile](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.600-1.pdf) | Generative AI can "confidently present erroneous or false content"; human roles in oversight should be "clearly defined and differentiated". | "AI can sound sure and still be wrong" (already in the policy); one named checker per AI step. |

Not used: generic "AI readiness" scoring frameworks. They rate whole organisations, not steps, and would add a score nobody asked for.

## 5. Links to existing material

- Field mapping to the form record used by `outputs.py` `_workflow_text`: In = `task.inputs`; Out = `task.outputs`; Who = contribution `person`; Used now = contribution `tool`; Who checks = `checks.who`; If it's wrong = `checks.wrong`. Stays private comes from the protection answers and the AI policy's never list.
- Not in the form record yet: how often, the rating and its reason. A future builder (outputs plan, output 3) would need these three fields per task. Not built; not authorised.
- AI policy: Part A A5 says which policy fields the map fills. The policy's own Part A already points to "the keep it human steps from the workflow map".
- Roadmap format: `02_Discovery/Review/CE-S219-PLAN-EXAMPLE-20261022-d4b8/ROADMAP.md`. Not changed.

## 6. Design notes

- Built to `01_Brand_System/Current/GUIDE_AND_DOCUMENT_STYLE.md`, reusing the AI policy example's styles: numbered topic boxes, yellow heading rule, labels (yellow Good to know, lilac table band, grey for gaps and Who must agree).
- Departure: the rating chips copy the website's outline chips (`_Archive/Website/Website_Mockup_v12/site.css` lines 311 to 321) so the document matches its preview on the site. The Good fit chip uses Leaf, which the style guide reserves for Done. It is an outline with its own words and a filled-circle shape, never a fill, so it does not read as Done. Alternative if Brad prefers: all chips in Tidal ink, told apart by shape and words only.
- Step details show everything, not click-to-open. A document must print complete; the click version belongs to the website.
- Print: three A4 pages in Chrome. Steps do not split across pages, which leaves some space at the foot of page 1.
- Fonts load from `01_Brand_System/Current/fonts/web/`, kept out of git under the font licence. A copy saved elsewhere falls back to a plain sans-serif.

## 7. Open questions for Brad

1. When is the map made? The website and strategy put it in stage 5 ("Once everyone is confident, we map your work"). But the approved AI policy (stage 2) takes its "we don't use AI for" list from the map, and the setup plan needs to know which tasks to set up. Recommended: make the first map of the main work during the business assessment, and map more work in stage 5 alongside the roadmap. Trade-off: the website's stage 5 line would later need a small wording change (a separate website task, not done here).
2. Steps with missing answers show as "Not rated yet" to the owner. Recommended: keep it; it is honest and prompts the answer. Alternative: leave unrated steps off the map until answered.
3. Chip colours: keep the website's chips (recommended, so preview and document match), or switch to all Tidal ink (stricter to the style guide)?

Brad's answers, 7 November 2026, 1:15 AM ("1 - approved, 2 - yes, 3 - yes"):
1. The first map is made during the business assessment; stage 5 maps more work with the roadmap. Applied to template Part A. The website's stage 5 line ("Once everyone is confident, we map your work") and strategy v2 section 3 stage 5 still say stage 5 only; changing them is a separate website task, not done.
2. "Not rated yet" stays visible to the owner. No change needed.
3. Keep the website's rating chips. No change needed; the Leaf departure in section 5 is accepted.

Approval of B2 as a master standard: not yet given. Brad was asked and skipped the question. Status stays Review.

## 7a. Diagram options (7 November 2026, 12:30 PM)

Brad rejected the text-list map: "absolutely no way is this an effective way to delvier the workflows." He asked for the diagram-design skill, for diagrams generated from the business assessment form ("the outputs need to match"), and for three options mocked up from his picks in `08_Workflows_and_Prompts/Diagram options/`.

- Picked from his ten: swimlane (his full and minimal swimlane examples), role-scoped data flow, and stage cards (his medallion example). The others (charts, trees, layer stacks) do not show a sequence of work between people.
- One source: `options/record_builder.json` is a form record in the form's own format (`ce-managed-1`) and passes the form's `model.validate`. The three stages are form parent tasks; the eight steps, people, tools, handovers, checks and connections are form fields. Nothing in the diagrams is typed by hand.
- The AI-fit rating and the two "start here" steps sit in `options/ai_fit_builder.json`, keyed by task id, because the form has no rating field. Adding one is a form change and needs its own authority.
- `options/build_options.py` reads both files and writes `option-1-swimlane.html`, `option-2-handovers.html` and `option-3-stages.html`. It is a review mock-up, not a change to `outputs.py`.
- Style: a `clarity-engine` profile saved in the skill's profile folder (`~/.diagram-design/profiles/`, outside git) plus the project marker `.diagram-design` (`profile: clarity-engine`), both approved by Brad in chat. Brand colours and fonts; rating chips copy the website; Tide marks only the two start-here steps. Text contrast 5.4 to 1 or better.
- Checks: skill `self_check.py` OK on all three; screenshots at 1340 px in `options/shots/`; brand fonts load (browser font check); below about 1000 px the diagram scrolls sideways inside its frame rather than shrinking. Budget: 8 steps and 9 connections, inside the skill's 9 and 12.
- Not checked: print, Safari and Firefox, a screen reader, a reader test, a second workflow or a record with gaps ("Not rated yet" draws a dashed circle but was not shown).

## 7b. Enquiry to booking options (7 November 2026, 2:20 PM)

The 7a options drew the wrong workflow. The one Brad wants drawn is Sam's: an email enquiry is checked against Sam's rules, a calendar hold is pencilled in, a reply is drafted, Sam gets a message, and Sam checks and taps send. Task prompt: `00_Governance/Sessions/Prompts/2026-11-07-ENQUIRY_TO_BOOKING_DIAGRAMS.md`. The 7a files stay in `options/` as history and were not changed.

Files in `enquiry/`:
- `record_enquiry.json`: one form record (`ce-managed-1`, passes `model.validate`): 1 person, 3 tools, 6 materials, 5 tasks, 6 connections, 1 proposed improvement.
- `ai_fit_enquiry.json`: ratings by task id, worked out with the four questions in section 3. Check against Sam's rules, Check Sam's calendar and Message Sam: Good fit. Write the reply: Fit with checks (Sarah relies on the time it offers). Sam checks and taps send: Human only.
- `build_enquiry.py` writes `option-1-swimlane.html` (who does each step), `option-2-handovers.html` (what passes between steps) and `option-3-sequence.html` (what happens, in order). Every word in the diagrams comes from the two files above, apart from fixed words such as "Finish", "Only if" and "Sam must agree". The gate person, the outside person, the channel and the arrow words are all worked out from the record.
- `shots/`: the three options at 1340 px.

Decisions made without asking Brad mid-task (recorded so he can overturn them):
- Sarah is not a "person" in the form. People are the business's own staff; they get roles and checks and feed the AI policy and setup plan. Sarah appears in the workflow start and finish, and as the outside person the send step hands over to. The form already allows a handover to someone outside the business (its own tests use "Review team"). Her lane and lifeline are labelled "Outside the business".
- What passes between steps (Sarah's email, Rules result, Calendar hold, Draft reply, Note to Sam) is drawn from the form's materials, which each step uses or creates. That keeps arrow words short and means the arrows cannot say something the record does not.
- Both ways out of the rules check are recorded as "only if" links ("Fits the rules", "Does not fit"), so the diagrams show the branch from the data. What happens when an enquiry does not fit is still open; for now Sam is told and decides.
- The third option is a sequence diagram, not one of Brad's earlier picks. None of those shows a time-ordered exchange between a person and their tools, which is the clearest way to show that nothing leaves before Sam taps send.

Style: the document style (D-DOCSTYLE-MASTER-20261107), checked against `CE-AIPOLICY-20261106-b1e4/example/AI_POLICY_EXAMPLE_BUILDER_v0.1_Review.html`. The `clarity-engine` profile in `~/.diagram-design/profiles/` was rewritten from the 7a brand colours to this style: white page, square corners, Rule borders, Ink and Slate text, mint and lilac number tiles, yellow heading line, coloured bands. The skill's own style guide was not changed. Deliberate departures from the skill:
- Text sizes 16, 12 and 11 px (the skill's presentation sizes), to match the benchmark's 16 px body text.
- The send step is the one focal element: a 2 px Ink border plus a grey "Sam must agree" band with its words. Its arrow is also 2 px. No other emphasis colour is used.
- The sequence option's branch box says "Only if" rather than the usual "opt", and adds a second box around the send step. Fine for this reader; not the skill's standard form.
- The page is wider than the benchmark (86rem, not a reading column) so the diagram fits without shrinking. Everything else matches: logo, heading font, topic boxes, tiles, yellow lines and bands.

Checks done:
- `model.validate` passes on the record; colour contrast check in the script (lowest text contrast 7.0 to 1).
- Skill `self_check.py`: OK on all three.
- Screenshots at 1340 px reviewed. First round found three faults in the sequence option (frames hid the lifelines, Sam's bar ran through the band, the finish row was cramped); fixed and re-shot.
- Phone width: at a true 375 px (browser device emulation) the page does not scroll sideways (375 of 375 px) and each diagram scrolls inside its own frame (1272 px wide). Brand fonts load. Headless Chrome cannot go below 500 px, so its "375" shots were wrong and were removed.
- Wording: no price or dollar estimate anywhere ("No price", "It never estimates a price"); the draft is "saved to drafts. Not sent"; "Nothing reaches Sarah until Sam taps send".
- Side by side with the benchmark at 1340 px: same family.

Not checked: print, Safari and Firefox, a screen reader, a reader test with an owner, and a record with gaps. Choosing an option does not approve form changes, a rating field in the form, or client use.

## 7c. Enquiry steps, simple version (7 November 2026, 3:15 PM)

Brad (chat, 7 November 2026): the options were overcomplicated. Options 2 and 3 are "complete fails", kept only as examples of what not to do (renamed `NOT-THIS_option-2-handovers.html` and `NOT-THIS_option-3-sequence.html`, screenshots likewise; `build_enquiry.py` writes the new names). Option 1 stays as history. He asked for: a simple, obvious layout; a series of pictures with "Next step" between them so it fits a phone; minimal stacked words, not sentences; "human in the loop" in the intro, because nothing goes out before a human in the loop approves it. Its only job is to show an email enquiry through to the business's reply. This is the last attempt on this diagram.

Inspiration: Brad's five screenshots in `01_Brand_System/_Archive/Images/Website - screenshots/Workflow examples/`. The two closest were the row of picture cards (a small picture of the inbox, the draft and so on, a bold title, one line) and the "1 email, 3 jobs done" image (the email, the AI, then the finished jobs). No further research was needed.

File: `enquiry/enquiry-steps.html`. Four cards: 1 Sarah, emails the business; 2 AI assistant, gets it ready; 3 Sam, human in the loop, checks and approves; 4 Sarah, gets the reply. Each card has a coloured name band, a small picture of the actual thing (the email, three ticked jobs, the draft with "Approve and send", the reply and visit time) and two or three stacked words. Phones: cards stack with "Next step" and a down arrow. Wide screens: one row with arrows. Sam's card is the only one with a heavy border and a yellow band.

Decisions taken without asking Brad (open to overturn):
- Hand-written HTML in the document style, not the diagram-design skill or the record-driven script. The earlier "diagram-design only" instruction produced the rejected options; this layout is too simple to need it. The record and script stay for the form work later.
- The rules check and "Message Sam" steps are left out; the AI's jobs follow Brad's example (read, check calendar, draft). The tentative calendar hold shows as "Tue 1:45 pm" and the draft as "Not sent".
- Sarah's bands are lilac so her cards do not merge into the grey picture area.

Checks: 1340 px and 375 px screenshots in `enquiry/shots/` (the 375 px one rendered in a true 375 px frame); at 375 px the page is 375 of 375 px wide with nothing wider; brand fonts load; no price; nothing is sent before Sam approves. Not checked: print, Safari, Firefox, a screen reader, a reader test.

## 7d. Handed to Codex or ChatGPT (7 November 2026, 3:10 PM)

Brad (chat, 7 November 2026): "your efforts are not good enough". `enquiry-steps.html` is rejected and kept as history. He asked for a prompt for Codex or ChatGPT, "much better with visuals": the pictures should look like a mailbox when messages are shown and like the agent's response window when the AI is working, with a link to his examples folder. Prompt: `00_Governance/Sessions/Prompts/2026-11-07-ENQUIRY_VISUALS_CODEX.md`. Output folder for Codex: `enquiry/v2/`. Codex does not commit; Claude saves after Brad's review.

## 8. Limits

- No reader test was run. Nobody outside the project has read the map or used the method.
- The method was tested on one workflow only (the website's builder). A second business type would show whether the four questions hold up.
- The example's "how often" and "used now" answers describe a typical builder, not a real client.
- The template is Markdown; there is no builder that fills it into the styled HTML yet. The example was made by hand.
- Print checked in Chrome only (A4, three pages). Not printed on paper. Safari and Firefox not checked.
- The full-page phone screenshot captured the first screen only; the phone layout was checked by measuring page width (375 of 375 px, no element wider than the screen).

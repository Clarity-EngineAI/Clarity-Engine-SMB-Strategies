# S51: The document template system and its specimen page

**Open this folder first:** `/Users/admin/Developer/____Clarity Engine Business Setup/.claude/worktrees/chatgpt-business` (branch `claude/form-platforms-chatgpt-20261030`). Do not search the main folder first.

In plain words: design the one template every Clarity Engine document will use, and build one page that shows every part of it in use, in each provider's colour.

Paste into Claude. Model: Fable 5.2, effort high.
Row in `13_Research_Programme/STATUS.md`: S51. Needs: Gate F1, Gate D.

---

## 1. Model, effort and tool

1. Tool: Claude Code, opened on this folder.
2. Model and effort: Fable 5.2, high.
3. Why this is the cheapest that works: The brand and template work has gone round in circles since October on other models, and every later document is checked against this one specimen. Every other session uses a cheaper model.
4. No helper agents and no subagents. Brad has not approved them for this session.

## 2. Question set and what is out

This session answers:

1. What is the one base template every CE document uses? Give the rule for each element that can appear: title block, document label, headings, body text, numbered steps, "You should see" check, Stop and safety note, tip, table, copy box for prompts, diagram frame, screenshot with step caption, glossary entry, prompt card, research credits, footer, page numbers, version and date.
2. How is a document about one provider marked? It carries that provider's logo at the top right, and a clear label saying which provider and product it covers, for example "Anthropic: Claude Desktop and Cowork".
3. What is the colour for each of the six kinds of document: Anthropic, OpenAI, Google, Microsoft, General Information, and CE's own business documents? Should each echo the provider's own colour, or stay inside CE's palette, and why?
4. Which formats must the template exist in: HTML, Word and Google Docs, PowerPoint and Google Slides, and PDF for print? Specify each one. Phase 2 builds them.
5. How does a document look when CE delivers it to a client's staff: CE-branded, client-branded or co-branded? Recommend one, with reasons.
6. Build the specimen: one page that shows every element in use with its rule beside it, in every provider colour. All Phase 2 work is checked against it.

Out of scope:

1. Building the Word, PowerPoint, Google and PDF versions. This session specifies them.
2. Changing the brand folder, or restyling any existing guide.
3. The website. Workstream G owns that.
4. Rules for the words. The writing standard `d01` governs those, and the specimen obeys it.
5. Font and logo licences for assets Brad has bought. He settled that on 29 October 2026.

Traps:

1. Colour is never the only signal. The label and the logo say which provider a document covers.
2. No Arial. Plain "1." numbers with no box or tile. No emojis.
3. Use only official logo files from each provider's own brand or press page, and only in the way that page allows. Quote the rule. Where it does not allow the use, or the file cannot be fetched, show a marked placeholder and say so.
4. The specimen must read at 320 pixels wide with no sideways scroll, and must print cleanly.
5. The specimen is one self-contained HTML file. It loads nothing from the network.

## 3. Read first

1. `13_Research_Programme/STATUS.md`, row S51. If its State is not Ready, or a need is not met, stop and tell Brad which one. If it is clear to run, set the State to Running. `HANDOFF_PROTOCOL.md` section 8 says how a need is met.
2. `13_Research_Programme/HANDOFF_PROTOCOL.md`, sections 3, 6, 7, 8 and 11.
3. `13_Research_Programme/Knowledge/General_Information/f01-brand-assessment.md`, all of it, and the rows for Gate F1 and Gate D in `13_Research_Programme/DECISION_LOG.md`.
4. `13_Research_Programme/Knowledge/General_Information/d01-instructional-writing-standard.md`, `d02-do-and-dont-pairs.md` and `d04-self-check-block.md` in the same folder.
5. `00_Governance/Sessions/Prompts/2026-11-18-FABLE_RESEARCH_PROGRAMME_PLANNER.md`, section 2, part F, items 2 to 7.
6. `/Users/admin/Developer/____Clarity Engine Business Setup/01_Brand_System/CURRENT_DESIGN_GUIDE.md`
7. `/Users/admin/Developer/____Clarity Engine Business Setup/01_Brand_System/BRAND_REGISTER.md`
8. The folder `/Users/admin/Developer/____Clarity Engine Business Setup/01_Brand_System/Current/`
9. The folder `/Users/admin/Developer/____Clarity Engine Business Setup/01_Brand_System/Website_Mockup_v13_Document_Style/`
10. `/Users/admin/Developer/____Clarity Engine Business Setup/00_Governance/Reviews/CE-WEBSTRATEGY-20261029-4200/WEBSITE_STRATEGY.md`
11. The folder `/Users/admin/Developer/____Clarity Engine Business Setup/09_Document_Templates/`
12. `11_Training_and_Adoption/Field_Guide/field_guide_source.html`: the styles and the first step only, to see CE's current guide layout.
13. The folder `11_Training_and_Adoption/Field_Guide/fonts/`, which holds the font files CE's guides already use.
14. All five files in `13_Research_Programme/Format_Reference_Pack/`. The specimen must be able to show each of those layouts.

Read only what is listed. If a listed file is missing, stop and tell Brad. Do not search the main folder for another copy.

## 4. Sources

1. The current WCAG from the W3C, for contrast.
2. Each provider's own brand or press page, for its logo and the rules for using it.
3. Named authorities on document design, where a rule needs a reason beyond CE's own decisions.
4. The findings Brad approved at Gate F1, cited by their numbers in `f01`.
5. Use the official pages first. Open each page yourself in this session. A search result's summary of a page is not the page.
6. After the official pages: named experts and reputable publications, each with an author and a date. These are labelled Reported, never Documented.
7. Avoid content farms, undated listicles and AI-written summaries. A page with no author and no date is not a source.
8. Labels: Verified live, Documented, Reported, Unconfirmed. Their meanings are in `13_Research_Programme/HANDOFF_PROTOCOL.md` section 6. Desk research can give Documented, Reported or Unconfirmed only.

## 5. Outputs

1. `13_Research_Programme/Knowledge/General_Information/f02-document-template-system.md`: the specification, in the report layout.
2. `13_Research_Programme/Knowledge/General_Information/f02-template-specimen.html`: the specimen page.
3. `13_Research_Programme/Knowledge/General_Information/INDEX.md`: add two rows.
4. `13_Research_Programme/Handoff/Results/R-S51.md`

Create a folder if it is missing. Write no other file.

Rules for the two files:

1. Give every rule an ID, `F01`, `F02` and so on, grouped by element. The specimen shows the rule ID beside each element.
2. Start `f02` with `## Decisions for Brad`, in plain words: the colour question, the client-branding question, and any change to a past decision, each with one recommended answer, its reason and its downside.
3. Include one provider table: the provider, the label text, the colour's name and hex value, the text colour used on it, the contrast ratio, where the official logo comes from, and the quoted rule for using it.
4. Mark the specimen "Specimen v0.1" with the date. Use the fonts Gate F1 settled on, embedded in the file.
5. The specimen's words follow `d01`. Its sample content is made up: the business is Ridgeline Builders and the product is a made-up one.

## 6. Do and do not

Do:

1. Act on every finding Brad approved at Gate F1. In `f02`, list each one with the rule that answers it.
2. Work out every contrast ratio with the WCAG formula and show the two colours and the number. S52 works them all out again.
3. Check each colour for readers who are colour-blind. Name the method you used.
4. If the `modern-web-guidance` skill is available in this session, use it before you write the HTML.
5. Open the specimen in a browser tool at 320 pixels wide, at desktop width and in print preview. Fix what breaks.
6. Run the `d04` self-check block on the specimen's words and fix what it finds.
7. Run the `impeccable` skill's audit on the finished specimen and fix what it finds.
8. Run `open` on the specimen at the end, so Brad sees it in Chrome.
9. Write in NZ English. No em dashes, no emojis, and plain "1." numbers.
10. Put every date as `2026-11-20`, and every price with its currency, its billing period and whether GST is included.
11. Say what you did not check and what could go wrong. Put it in the "Not checked" part of each file and of the result file.

Do not:

1. Invent a URL. Every URL is copied from the address bar of a page you opened.
2. Quote from memory. Every quote is copied from the page while it is open.
3. Fill a gap with a guess. Write "not found", label the claim Unconfirmed, and say what would settle it.
4. Show a third-party price as official. A price is Documented only from the provider's own page.
5. Raise a label. Nothing becomes Verified live without a screenshot from a live test.
6. Edit any file this prompt does not list as an output. The `STATUS.md` cells named in part 8 are the one exception.
7. Change an existing project file. Outside `13_Research_Programme/` nothing changes at all.

## 7. Self-check

1. Run `python3 13_Research_Programme/Tools/check_topic.py --report 13_Research_Programme/Knowledge/General_Information/f02-document-template-system.md` and paste the output into the result file.
2. Run `python3 13_Research_Programme/Tools/check_quotes.py 13_Research_Programme/Knowledge/General_Information/f02-document-template-system.md --hand-checks 13_Research_Programme/Handoff/Results/R-S51.md` and paste the output into the result file.
3. For each quote the script marks UNREACHABLE or NOT FOUND, open the page with your own web tool. If the words are there, paste the sentence around them into part 6 of the result file and run the script again. If they are not there, correct the claim or relabel it Unconfirmed.
4. Both scripts must exit clean before you hand off. If one cannot, say why in the result file and set your row to Stopped.
5. List the elements named in part 2, question 1, each with its rule ID and where it appears in the specimen.
6. Paste the contrast table: the two colours, the ratio, and pass or fail at AA for the text size used.
7. Paste the page's scroll width at a 320 pixel window. It must not be wider than the window.
8. Paste what the `d04` self-check reported on the specimen's words.
9. Search the specimen's source for "Arial" and for any link that starts `http`. Paste the result. There must be no Arial and no network link.
10. Give the claim and label counts for each file.
11. List every Unconfirmed item with what would settle it.
12. Re-read each output against `13_Research_Programme/Format_Reference_Pack/` and fix what does not match.
13. Report what you checked, with the output. Do not report only that you checked.

## 8. Hand-off

1. Write `13_Research_Programme/Handoff/Results/R-S51.md` in the layout in `HANDOFF_PROTOCOL.md` section 3.
2. In `STATUS.md`, edit row S51 only: the State (Done, or Stopped), the result file name and today's date.
3. Run `git add` on each of your files by name. Commit with one sentence that says why, ending with the date. Run `git push`. Never use `git add -A` or `git add .`.
4. Run `git status --short` after the push and paste what it prints into your reply to Brad.
5. What the next session needs from this one: S52 works out every contrast figure again and checks each rule against the specimen. Gate F2 comes after that review.
6. Tell Brad, in plain words and in under 150 words: that the specimen is open in Chrome, the two decisions waiting on him, and what was not checked. Give the specimen's full path, starting `/Users/admin/`.

## 9. Size

1. One specification and one specimen page. This is a full session.
2. Write the specification first, then the specimen. If the stop rule hits, say which elements the specimen does not yet show.
3. Stop at 60 percent of the context or 90 minutes, whichever comes first. Then write the result file with what is unfinished, and set your row to Stopped. `HANDOFF_PROTOCOL.md` section 8 says how the next session carries on.

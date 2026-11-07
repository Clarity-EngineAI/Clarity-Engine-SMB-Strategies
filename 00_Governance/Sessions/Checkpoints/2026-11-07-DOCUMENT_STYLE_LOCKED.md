# Checkpoint: document style locked as the overruling style (D-DOCSTYLE-MASTER-20261107)

7 November 2026, 12:55 PM NZDT. Status: Decided.

In plain words: Brad confirmed the guide and document style (the AI policy look) overrules every other branding rule for forms, documents and diagrams. The website stays on Kōwhai and Tide until he sees and approves a mockup in this style.

## Brad's words (chat, 7 November 2026)

- "This is your benchmark for document design. This is the over ruling style guide I want used for the project."
- "It is 100% confirmed that all forms and documents will follow the provided style as Clarity Engine's identity."
- "For now the website is connected to the kowhai green teal colour - I want to see a mockup where this colour style has been applied ... When I have seen it, if approved we update the brand kit to reflect it."

Benchmark taken as the B1 AI policy example (the document Brad had open): `09_Document_Templates/Review/CE-AIPOLICY-20261106-b1e4/example/AI_POLICY_EXAMPLE_BUILDER_v0.1_Review.html`. Brad to correct if he meant another file.

## Why the diagrams were off-style

The diagram-design profile `~/.diagram-design/profiles/clarity-engine.md` (7 November) took its tokens from the website colours: paper #FAFAF7, a grey panel #F1F3F1 behind each diagram, rounded corners and a Tide accent. It never used the document style's white page, label bands, number tiles or yellow heading line.

## Done

- Recorded in `01_Brand_System/Current/GUIDE_AND_DOCUMENT_STYLE.md`, `CURRENT_DESIGN_GUIDE.md`, `DESIGN_GUIDE_HISTORY.md`, `FIND_IT.md`.
- Diagram prompt `2026-11-07-ENQUIRY_TO_BOOKING_DIAGRAMS.md` now requires document style tokens.
- Website prompt written: `00_Governance/Sessions/Prompts/2026-11-07-WEBSITE_V13_DOCUMENT_STYLE.md`.

## Not done

- Colour record `values.md` and brand kit unchanged (wait for website approval).
- Diagram profile outside the project folder not yet rewritten.
- Existing documents in the older style still move one task each (`01_Brand_System/Current/CONSUMERS.md`).
- No GitHub save yet in this step.

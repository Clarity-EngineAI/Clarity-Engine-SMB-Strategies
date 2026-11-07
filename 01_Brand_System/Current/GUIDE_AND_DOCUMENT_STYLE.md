# Guide and document style

In plain words: this is how every Clarity Engine guide, checklist, setup plan and document should look and be laid out. It uses light, lively colours and one instruction per line.

Approved by Brad Friis in chat on 4 November 2026 (D-GUIDESTYLE-20261104). Status: Approved for the uses below. Not yet applied to existing documents; see "Applying it".

Locked 7 November 2026, 12:50 PM (D-DOCSTYLE-MASTER-20261107). Brad, in chat: this is "the over ruling style guide I want used for the project" and "It is 100% confirmed that all forms and documents will follow the provided style as Clarity Engine's identity." For forms, documents and diagrams, this page overrules every other branding rule.

Benchmark build: [Ridgeline Builders AI policy](../../09_Document_Templates/Review/CE-AIPOLICY-20261106-b1e4/example/AI_POLICY_EXAMPLE_BUILDER_v0.1_Review.html). When this page and a new build disagree, match the benchmark.

## Where it applies

- Guides, checklists, setup plans, forms, diagrams and printed or PDF documents Clarity Engine gives to clients. Locked.
- The website: not yet. The website stays on Kōwhai and Tide until Brad sees a mockup in this style and approves it. If he approves, the brand kit is updated to match.

It does not change the logo rules, the fonts or the contact details in [the current design guide](../CURRENT_DESIGN_GUIDE.md).

## Where it overrules the colour record

The colour record [values.md](COLOUR_IDENTITY/DIRECTION_A/values.md) says no pale tints, Kōwhai gold for buttons only, and lists #ffd64e and #cec8f4 as retired. For the uses above, this page wins: lilac, mint, yellow and pale grey are current. The colour record has not been edited; it is updated only if Brad approves the website mockup.

## Colours

| Colour | Hex | Use |
|---|---|---|
| Lilac | #cec8f4 | Labels for questions to ask and for things to write down; the group heading band; number tiles on even topics |
| Mint | #c5e5cb | Labels for steps to do; step number tiles; a chosen answer |
| Yellow | #ffd64e | Labels for things worth knowing; the line under a topic heading |
| Pale grey | #ebe9ef | Labels for who must agree and for gaps |
| Tidal ink | #051C1F | All text, tick boxes, focus outline |
| White | #FFFFFF | The page and the inside of every box |
| Rule | #D0D9DD | Box borders and dividers |
| Kōwhai | #FCBB20 | Buttons only, one main button a view |
| Tide | #005860 | Links |
| Deep red, Leaf | #8D1B19, #276438 | Problem, and Done, as in the colour record |

Rules:
1. Text is always dark on a light fill. Never white text on a lilac, mint or yellow fill.
2. Each colour keeps one meaning across every document. Do not use mint for a question or yellow for a step.
3. Fill only the label band and the number tile. The content under a label stays on white inside a Rule border.
4. Colour never carries meaning alone. Every band has its words.

## Fonts

PP Frama for headings and PP Neue Montreal for text, as in [the font decision](FONT_DECISION.md). Labels are small capitals with spacing.

## Layout rules

1. One instruction per line. Never put two actions, or an action and its explanation, in one line.
2. Steps are a numbered list. Each has a number tile and a tick box. A ticked step turns green with the word Done.
3. Facts and warnings go in a separate "Good to know" list, never inside a step.
4. Every topic is a bordered box with a numbered tile and a heading, then the bands in this order: Who must agree, Ask this, Do this, Good to know, Write down this.
5. Anything the reader is asked to write down has a place to go: a typing box, or two choices such as on and off. Never a blank line for paper alone.
6. After the steps, a "What we found" page gathers every written answer into one short table. An unanswered line says Not found out yet. It has a Print button that does not print.
7. Group headings (such as "1. Protect first") are a lilac band with a dark left edge.
8. Plain NZ English. Short lines. No codes or jargon in the reading flow.
9. Print: steps and boxes do not split across pages.

## Reference builds

- Working code: `STYLE` and the label rules in `02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/pack.py`, saved as commit 4a6c267d on branch `claude/form-platforms-chatgpt-20261030`.
- Sample: `02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/revisions/CE-CARD-CHATGPT-BUSINESS-20261104/sample/CE-DEMO-03/outputs/CE-DEMO-03_chatgpt-1.2_setup-plan.html` (on the same branch).
- The older guide Brad liked, with the same three colours: `09_Document_Templates/Review/CE-S258-CHECKLIST-PREP-20261025-d3f8/continuations/2026-10-25-f3a9-editorial-v04/example/Claude_Setup_Mac_v0.4_Review.html`.

## Applying it

Nothing is restyled yet except the setup plan builder. Existing documents keep their look until each is moved, one task each, and listed in [the consumers list](CONSUMERS.md). Until then, build every new guide, checklist and document to this page.

Not checked: contrast ratios for dark text on each fill, and the layout at phone width. Check both on the first website mockup.

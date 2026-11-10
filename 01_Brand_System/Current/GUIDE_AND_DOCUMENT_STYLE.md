# Guide and document style

In plain words: this is how every Clarity Engine guide, checklist, setup plan and document should look and be laid out. It uses light, lively colours and one instruction per line.

Approved by Brad Friis in chat on 4 November 2026 (D-GUIDESTYLE-20261104). Status: Approved for the uses below. Not yet applied to existing documents; see "Applying it".

Locked 7 November 2026, 12:50 PM (D-DOCSTYLE-MASTER-20261107). Brad, in chat: this is "the over ruling style guide I want used for the project" and "It is 100% confirmed that all forms and documents will follow the provided style as Clarity Engine's identity." For forms, documents and diagrams, this page overrules every other branding rule.

Updated 10 November 2026, 1:05 PM: "Document header" added with Brad's approval (D-DOCHEADER-20261110); reference build moved to the current setup plan sample.

Updated 10 November 2026, 7:15 PM: no teal in forms and documents (D-NOTEAL-DOCS-20261110). Brad, in chat: "I hate the teal tbh", then "approved" to taking it out of links everywhere in forms and documents. Links and focus outlines are Tidal ink with a plain underline. The website is not changed by this.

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
| Tidal ink | #051C1F | All text, links (plain underline), tick boxes, focus outline |
| White | #FFFFFF | The page and the inside of every box |
| Rule | #D0D9DD | Box borders and dividers |
| Kōwhai | #FCBB20 | Buttons only, one main button a view |
| Tide | #005860 | Not used in forms or documents (D-NOTEAL-DOCS-20261110) |
| Deep red, Leaf | #8D1B19, #276438 | Problem, and Done, as in the colour record |

Rules:
1. Text is always dark on a light fill. Never white text on a lilac, mint or yellow fill.
2. Each colour keeps one meaning across every document. Do not use mint for a question or yellow for a step.
3. Fill only the label band and the number tile. The content under a label stays on white inside a Rule border.
4. Colour never carries meaning alone. Every band has its words.

## Document header

Approved by Brad Friis in chat on 10 November 2026, 12:57 PM (D-DOCHEADER-20261110): "approved", after seeing the setup plan samples. Brad asked for it so the kind of document can be told at a glance from the top right corner.

1. One row: the Clarity Engine lockup on the left (master file, black), a coloured block naming the kind of document on the right. Both the same height: 44 px on screen, 32 px on a phone (the logo's minimum).
2. The block has the kind's icon and its name in small capitals, dark text on the fill.
3. Next line: the business name, as the main heading in PP Frama. It stays on one line: its size shrinks with its length, never below 24 px. On a phone a very long name wraps instead.
4. In the header block only, the fill colour means the kind of document. This is the one exception to rule 2 under Colours. The block always has its icon and words, so colour never carries the meaning alone.

| Kind of document | Fill | Icon (from the [icon register](LOGO_BRAND_KIT/ICONS/ICON_REGISTER.md)) |
|---|---|---|
| AI Setup Plan | Mint #c5e5cb | setup (gear) |
| Training Plan | Lilac #cec8f4 | learning (graduation cap) |
| Others | Chosen when each is built | Chosen when each is built |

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

- Working code: `STYLE`, `_doc_head` and the label rules in `02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/pack.py`, saved as commit fbeb1a56 on branch `claude/form-platforms-chatgpt-20261030` (header and typing boxes added 10 November 2026; earlier version commit 4a6c267d).
- Sample: `02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/revisions/CE-CARD-CHATGPT-BUSINESS-20261104/sample/CE-DEMO-03/outputs/CE-DEMO-03_chatgpt-1.3_setup-plan.html` (on the same branch). Brad on 10 November 2026: the look and layout "looks great".
- The older guide Brad liked, with the same three colours: `09_Document_Templates/Review/CE-S258-CHECKLIST-PREP-20261025-d3f8/continuations/2026-10-25-f3a9-editorial-v04/example/Claude_Setup_Mac_v0.4_Review.html`.

## Applying it

Restyled so far: the setup plan builder, and the discovery form (10 November 2026, on branch `claude/form-platforms-chatgpt-20261030`: lilac record band, mint for the current section and chosen answers, pale grey for questions still open, yellow for a must-know note, one gold main button). Existing documents keep their look until each is moved, one task each, and listed in [the consumers list](CONSUMERS.md). Until then, build every new guide, checklist and document to this page.

Not checked: contrast ratios for dark text on each fill, and the layout at phone width. Check both on the first website mockup.

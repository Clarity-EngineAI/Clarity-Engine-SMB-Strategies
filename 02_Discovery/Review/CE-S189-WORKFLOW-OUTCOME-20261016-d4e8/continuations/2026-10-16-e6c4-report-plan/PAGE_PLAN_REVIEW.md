# Clarity Engine report structure and design plan

Use four reader pages, including the cover, followed by complete indexed supporting records. This adds one reader page to the earlier three-page limit. It gives the opening room to explain the purpose and scope while keeping the workflow and completed enquiry check readable.

Please review the page count and design approach below before the report is rebuilt. The existing pump-repair source and authoring authority remain in place. [Background and evidence](BACKGROUND.md) records the feedback, authority, source routes and checks.

## The revised page plan

| Page | Format and purpose | Content and layout |
| --- | --- | --- |
| 1. Water-pump repair enquiry | A4 portrait. Formal cover. | Original Clarity Engine logo and name at the top left. Large report title, subtitle “Workflow and enquiry check”, preparation date and “Prepared by Clarity Engine”. Open space gives the title priority. A short contents list points to pages 2, 3, 4 and the supporting-record index. No invented business or recipient name. |
| 2. Purpose and scope | A4 portrait. Explain the report, business context and enquiry. | Short introduction and intended reader first. Clear “What this covers” and “Outside this report” sections. A compact business-context list records the equipment-repair business, four roles, unknown tools and AI experience, information protection and setup limits. Then the exact customer enquiry. Finish with the two missing details and the distinction between a preferred day and an agreed booking. |
| 3. From enquiry to collection | A4 landscape. Show who does what and what passes to the next person. | Compact seven-stage diagram above a three-column table: Stage; Who does what; Handover and stop point. All seven stages, return for missing details, booking and receipt before inspection, manager and customer agreement before repair, passing checks before readiness, and collection before closure remain visible. Later stages describe expected actions rather than completed work. |
| 4. Check the enquiry before booking | A4 landscape. Show the complete useful result. | Two balanced columns. Left: exact enquiry, four-item checklist and completed results. Right: complete note, complete reply and human check before sending. A short closing section explains possible AI help, the manual fallback and checking returned answers before agreeing a booking. No shortened note or reply. |
| 5 onwards. Supporting records | A4 portrait, with landscape only if needed for readable tables. | Linked index, complete accepted case source, all stage conditions, exact worked wording, assumptions and unknowns, source-to-page map, authority and feedback records, design sources and actual inspection results. Internal provenance and approval states stay here. Each section links back to its reader page and the index. |

The cover counts as reader page 1. There are four reader pages, not three plus an uncounted cover. Pages 2 and 4 replace and reorganise the earlier first and third reader pages; page 3 replaces the earlier workflow page. No required content is dropped into the background to make the front fit.

The existing report has thirteen supporting pages. Retaining that count would give seventeen pages in total. This is a planning baseline, not a promised total: updated supporting records may need more pages after layout. Any change beyond four reader pages returns for a decision. Essential text stays at least 11 pt.

## The proposed opening

**Cover title:** Water-pump repair enquiry

**Subtitle:** Workflow and enquiry check

**Introduction:** “This report follows one water-pump repair enquiry from first contact to collection. It is for the owner and the person who handles enquiries. It shows what to check before arranging a booking and what information passes between people.”

**What this covers:** “The enquiry check, a reply asking for missing details, and the seven stages from enquiry to collection. Later stages show expected actions. No inspection or repair result has been supplied.”

**Outside this report:** “Diagnosis, repair instructions, prices, confirmed bookings and payment terms. It does not assess the whole business or authorise changes to accounts, tools or customer records.”

**Context on page 2:** Equipment-repair business; customer, coordinator, technician and manager. Existing tools, accounts, AI experience and setup are unknown. No real customer details are needed. Before real information is used, agree permission and how it will be protected. These facts and unknowns precede possible AI help.

**Exact enquiry:** “My water pump switches off after about ten minutes. Can you repair it and let me know the cost before you start?”

Page 4 retains the source note and reply word for word:

**Completed note:** “Reported fault: the pump switches off after about ten minutes. Ask for its make and model and the preferred drop-off day. The customer wants a quote before repair.”

**Reply for the coordinator to check:** “What make and model is the pump, and which day would you like to drop it off? We have noted that you would like a quote before any repair.”

The coordinator compares both with the enquiry and checklist, retains the reported fault and quote request, asks for both missing items, and removes any invented diagnosis, price, confirmed day or repair promise. A person decides whether to send the reply. AI could help prepare it, but no AI run or measured benefit is supplied. A checklist alone may be enough.

## The supporting record index

Use these linked sections after the four reader pages. Each entry has a page reference in the PDF and a matching HTML destination. Keep complete wording available offline within each output.

- A. Business context and complete accepted source, including the exact enquiry.
- B. All seven stages, people, handovers, prerequisites and unresolved alternative routes.
- C. Checklist, all four results, complete note, reply and human check.
- D. Assumptions, unknowns, information protection and scope limits.
- E. Authority, recorded feedback and the later structure decision when given.
- F. Design sources, permitted font choice and asset-use limits.
- G. Source-to-page map and actual inspection results, including unavailable checks.

The seven visible stage labels on page 3 are: Receive the enquiry; Check the details; Ask for missing details; Inspect and prepare a quote; Get agreement; Repair and test; Arrange collection and close. Use numbered stages and the conditional connections described below.

## Reuse the existing form design

The current form is the primary reference. Its rendered desktop and mobile opening was inspected using the current web files and an empty, temporary browser session. No real business record was opened.

| Form element | Reuse in the report | Necessary adaptation |
| --- | --- | --- |
| Original logo | Use `web/assets/clarity-engine-logo.png`, the same black circular mark shown beside Clarity Engine in the form. Keep the original file and full proportions. | Place on a light background on the cover and every report page. Use width with automatic height. The 1987 × 2048 px source is slightly taller than wide; never force it into a square, crop, recolour or redraw it. |
| Brand group | Logo to the left of “Clarity Engine”, with clear space around both. The form uses a 39 px wide mark, a 13 px gap and a 21 px name at desktop size. | Proposed print mark width 10 mm, with proportional height; proposed cover mark width 14 mm. Inspect these sizes alongside the name before acceptance. Keep the mark visible at mobile sizes. |
| Colours | Ink `#242424`, paper `#f8f7f3`, white content, muted text `#5b5b55`, rules `#deddd7`, lime `#f1ff42`, lilac `#e9e3f5`, focus `#544074`. | Use lime sparingly for a key rule or emphasis and lilac for a human-check note. Labels and borders must carry meaning when backgrounds are disabled or in greyscale. Do not import the old report’s gold palette or the separate proposed document palette. |
| Typography | The form’s sans-serif hierarchy, clear document title, section headings and ordinary sentence-case copy. Its font stack is Helvetica Neue, Arial, sans-serif. | Recommend the already permitted Arial fallback for both report formats, consistently, without installing or distributing font files. This is a disclosed report adaptation, not final master-font approval. Check the actual rendered and embedded font. If matching fonts cannot be maintained, report the mismatch. |
| Type sizes | Large document title, smaller section headings, restrained emphasis and readable body text. | Proposed cover title 34 pt, page title 24 pt, section heading 16 pt, subheading 12 pt, body/table/diagram labels 11.5 pt. Essential text never below 11 pt. Small screens use at least 16 px body text. Use regular and bold permitted faces; inspect line wrapping and avoid simulated intermediate weights. |
| Spacing and rules | Generous white space; aligned left edges; thin horizontal section rules; quiet supporting text. The form uses 42 px top padding in the main area, 22 px paragraph gaps and 28 px above section rules. | Translate this rhythm to print: proposed 18 mm side margins, 6–8 mm between main sections, 3–4 mm after paragraphs, and at least 6 mm before the footer. Landscape uses width for handovers rather than smaller type. Final fit requires rendering. |
| Section treatment | Plain headings and a clear introduction before detail. Limited bordered or tinted notes. | Use one purposeful human-check treatment. Remove answer boxes, saving controls, permission form controls and the managed-record banner. Report contents replace the form’s question navigation. No decorative card grid. |
| Print behaviour | Reuse the form’s identity and visual language. | Do not copy its rule that hides the brand in print. Keep the logo, name, headings and diagram in print and PDF. |

The wider document style guide remains a proposal. Reusing this form for this report does not approve new master brand standards. The logo’s unresolved redistribution rights restrict saving and distribution, not its authorised local use. Keep branding in local deliverables; save only eligible text records until separate rights are confirmed.

## One foundation for HTML and PDF

Use one report source for the wording, sections, logo reference, design values and diagram meaning. Generate the PDF from that same HTML and shared stylesheet. Make report files in a new version folder; preserve the existing report and all form files. This work belongs to the report deliverable, with no changes to the form application or its exporter.

On a wide screen, the HTML should present the same four reader pages in the same order, with the same heading hierarchy and colour roles as the PDF. Page references point to the same content. Screen navigation can sit outside the printable pages.

On small screens, sections become a single readable column. Reflow the workflow into a vertical diagram using the same stage labels and connections. Keep the diagram and all stage information visible, alongside an accessible text equivalent. Do not hide the diagram as the current report does below 900 px. Tables can become labelled rows with the same wording. “Page 3” can remain a section reference even when the screen no longer resembles a sheet of paper.

The diagram must express the actual conditions: stage 2 sends missing information to stage 3; stage 3 returns answers to stage 2. Complete checked details lead to an agreed booking and physical receipt before stage 4. Avoid a direct unconditional arrow from asking for details to inspection. Manager and customer agreement precede repair. Passing checks precede readiness; actual collection precedes closure. Do not invent declined-quote or failed-test resolution routes.

Keep text, logo, hierarchy and connections unchanged between formats. Print with backgrounds off must remain readable through text labels and borders. A screen-only lime accent must not become an unrelated black emphasis bar in the PDF without a necessary, recorded print adaptation.

## Why four pages

| Option | Benefit | Trade-off |
| --- | --- | --- |
| Keep three reader pages | Preserves the exact old limit. | A combined cover and opening leaves little room for introduction, scope, context and enquiry. It would need a visible fit proof before being recommended and would not provide a separate formal cover. |
| Four reader pages, including cover | Adds only the cover. Keeps the two wide pages for the workflow and completed check; places the introduction and scope together with business context. | One extra reader page and a longer total document. Recommended. |
| Five or more reader pages | More room for separate introduction and context pages. | Adds length without a demonstrated need. Not recommended at this stage. |

If page 2 or either wide page does not fit legibly at the agreed minimum, bring back the precise conflict. Do not shrink essential type, remove required content or add another reader page silently.

## Checks before finished quality review

1. **Source accuracy:** Map every accepted source item to both outputs. Check the exact enquiry, reported fault, both missing details, quote request, all seven stages, every handover and stop condition, complete note/reply, unknowns and manual fallback. Later actions must not read as completed findings.
2. **Visual consistency:** Compare each corresponding PDF and desktop HTML page directly at comparable scale. Inspect every final page and diagram, logo proportions, actual fonts, type sizes, hierarchy, colour roles, clipping and page numbers. Repeat after the last content change.
3. **Reading and access:** Check offline opening, complete index and two-way links, keyboard navigation and visible focus, mobile widths including 320 and 390 px, enlarged text, contrast, greyscale and print with backgrounds off. Keep the whole diagram and essential wording available. Record physical print, screen-reader or other-device checks as unrun if unavailable.
4. **Human acceptance:** Brad reviews the finished result for usefulness and design. Automated checks and assistant read-through cannot establish his acceptance or participant understanding. No participant trial or AI capability test is part of this rebuild.

## Review decision

Accept or correct the proposed four reader pages, with the cover counted, and the form-based design approach. This is the new structure decision requested before rebuilding. Pump-case acceptance and report authoring authority are already recorded and do not need to be repeated. Finished quality acceptance remains separate.

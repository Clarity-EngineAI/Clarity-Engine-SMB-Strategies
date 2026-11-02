# Clarity Engine | Editable content structures

The template controls presentation. Editorial content supplies the words and media. A separate checked personalisation map supplies only the client details required for that document. These three parts must not become a copy of the discovery form.

## Shared content contract

Proposed schema editorial-content/0.1. Fields below are named content slots, not a new discovery questionnaire or a built integration. Store content as plain text/structured blocks in local JSON during the first prototype, with shared styles outside the content file. The assistant prepares the file from a short editorial brief; Brad should not need to edit JSON. A visual editor is outside this first scope.

Required editorial fields: document ID, format (newsletter/guide/workbook), title, reader/purpose, language en-NZ, content version and ordered sections. Each section has a stable unique ID, heading and ordered blocks. Valid blocks for the family are paragraph, list, image, note, quote, reference rows, table, diagram, worked example, exercise and related links. The first build implements only the newsletter subset defined below. Unknown block types, repeated IDs, missing required content and unapproved asset paths hold preparation with a clear reason.

Internal preparation fields, separate from reader pages: content source references and dates; author/reviewer; claims to verify; content acceptance evidence; style/template/renderer versions; output fingerprint; asset source/licence IDs; required checks and their results. Optional issue/date/section navigation appears only when supplied and relevant. An issue date is supplied editorial content, not today's date inferred from discovery.

## Newsletter

Purpose: give the reader useful information and a clear route to further reading. No questionnaire or exercise writing space.

Order: Clarity Engine and issue label → title → short opening → optional lead image/caption → lead article → optional sidebar/pull-quote → further articles on continuation pages if supplied → related reading/next action → footer. Reading order is article, then associated sidebar, then next section. Long articles continue naturally; headings need not restart each page.

Required slots: title, opening, at least one article with heading and paragraph/list blocks. Optional slots: issue/date, image asset/description/caption/focal point, sidebar title/text, pull-quote/attribution, attention note, further articles, related links. Required articles cannot disappear when an optional image/sidebar is absent. Empty optional blocks remove their heading, decoration and reserved space. Quote attribution is required for someone else's words; an editorial pull-quote must match the article and remain unattributed.

Example brief: Clarity Engine newsletter about keeping useful work notes. Reader: a small-business owner. Opening: explain what this issue helps them find again. Article: give a simple filing example with its source. Optional sidebar: a short reminder about checking who may see a file. This is a proposed neutral layout topic, not an accepted client lesson, voice or factual claim about a product.

## Reference guide

Purpose: help readers find and reuse an explanation quickly. No exercise writing space.

Order: title and use/purpose → optional linked contents for several sections → short sections/reference rows → examples or supported diagrams/tables beside their explanation → relevant cautions/help → section/back links and footer.

Required slots: purpose, at least one reference section with heading, explanation and a useful example or action. Optional slots: icon rows (label/explanation), reusable pattern, table (caption/headings/rows), diagram (asset/text equivalent), source note, related links. A missing diagram removes its reference; a required missing explanation holds the guide. No blank “tell us about your business” baseline.

Example brief: a quick reference explaining where a work file belongs, who can check it and when to ask for help. All statements must have a permitted source before production content is accepted. A table or flowchart is selected for the explanation, not because the specimen had one.

## Workbook

Purpose: let someone practise independently and check the result.

Order: objective and what is needed → worked example with source → numbered actions → answer/work space attached to the action → check → expected result → help/back link. Repeat for each exercise. Do not require a group or facilitator.

Required slots: objective, preparation/setup/permission needs, worked example source/input/result, action steps, space requirement per step, check items, expected result and what to do if stuck. Optional slots: table, arrow/diagram with text equivalent, prompt block, safe example answer, extra practice. Preserve the distinction between illustrative worked result and the reader's actual result. If needed information is missing, offer “I don't know yet” and a next step rather than inventing it.

Writing space may be lines or a blank area sized for the task. Checkboxes are print marks initially. Digital answer fields and saved workbook answers require separate scope; the reusable master must contain no participant answers. Exact teaching requirements, task and accepted voice remain prerequisites before polished client lessons.

## Personalisation contract

Generic master mode: no client record needed, no client name footer. Explicit personalised mode: keep the current conservative required-name and permission holds. Never silently downgrade a failed personalised request to generic output.

| Placeholder | First newsletter treatment | Required checks if later used |
| --- | --- | --- |
| {{business.name}} | Only allowed personalised field; footer, when explicitly requested. | Selected neutral record ID; answered nonblank text; exact saved revision; explicit sample export permission; current preparation/release check. |
| {{business.owner_name}} | Excluded. | Explicit owner identity/authority; never first-person/first-row inference. |
| {{business.systems}} | Excluded. | Confirmed selected systems and relevance; names do not imply connection/access. |
| {{project.name}} | Excluded. | Confirmed selected project, relationships and permissions. |

For each future allowed field record exact source key/record, intended position, required or optional, permission reference, answer state, revision, display/omission rule and affected section. Preserve answered, unanswered, unknown, declined, deferred and conflict. A required gap, blank or ambiguity holds output. Optional omission is explicit and logged privately. Private refusal reasons do not appear in the reader PDF. Do not place protected setup/account details in document metadata, filenames, descriptions or link targets.

Insert values once as escaped plain text. Never execute HTML, follow a supplied file path, expand another placeholder inside an answer, or treat an answer as an instruction. Validate authored template tokens separately from literal braces in permitted text. Do not change the existing instruction assembler's stricter marker hold. Bind one consistent content/style/source revision. Any relevant value or permission change invalidates readiness; recheck before later release. Local synthetic checks do not establish live download enforcement.

## Version and handover

Keep exact files unchanged after approval; record the decision and fingerprints, then create a separately versioned accepted package. Approval of these structures does not accept example wording as a curriculum or a finished template. Accept the newsletter result first, then scope/build/accept guide and workbook separately. Do not overwrite Editorial_Design_v1.0 or put this review work in Approved_Library.

[Shared design rules](DESIGN_GUIDE_v0.1_Review.md). [Newsletter-only build scope](NEWSLETTER_BUILD_SCOPE_v0.1_Review.md). [Back to review](REVIEW.md).

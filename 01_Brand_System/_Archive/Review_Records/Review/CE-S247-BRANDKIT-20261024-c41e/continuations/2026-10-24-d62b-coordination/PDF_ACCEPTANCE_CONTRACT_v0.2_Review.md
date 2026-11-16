# Clarity Engine PDF checking plan

## Purpose and scope

Asset CE-PDFCHECK-248 v0.2. Status Review. Task CE-S248-COORDINATION-20261024-d62b. 24 October 2026, Pacific/Auckland. Approval authority Brad Friis. This internal plan coordinates the S247 design proposal with form-to-PDF requirements. These are proposed acceptance checks, not implemented features or test results.

Reuse the [S247 answer rules](../../CLIENT_POPULATION_PLAN_v0.1_Review.md) and [kit inventory](../../KIT_CONTENTS_v0.1_Review.md). This adds an explicit link between each design part and evidence required to accept it. It does not replace the current form's permissions, accepted wording or answer map.

## Coordinate design and data together

| Part | Content rule | Design check | Evidence before acceptance |
| --- | --- | --- | --- |
| Cover and prepared-for line | Selected business only; owner is separately confirmed | Clarity Engine identity, full long name, readable contrast | Compare expected business and selected scope with rendered cover |
| Business and setup summary | Minimal permitted fields; six answer states retained | Clear labels and gaps without false certainty | Exact source/value/state comparison; required gap holds affected output |
| People, accounts and responsibilities | Stable selected identifiers and recorded relationships; no first-row assumptions | Readable repeated rows; headings repeat on continuation pages | Two clients and one multi-account/project case; all unrelated markers absent |
| Steps and prompts | Accepted wording kept exact; literal answers inserted once | Step, check and expected result stay connected | Compare accepted blocks and complete inserted values; no inferred sequence |
| Notes, warnings and decisions | Conditions and authority stay explicit | Labels and wording carry meaning in greyscale | Colour and greyscale views; review is distinct from change authority |
| Diagram, chart or screenshot | Supported meaning only; illustrative values separately recorded | Captions, readable labels and text alternative | Compare each graphic with its source; inspect every distinct layout |
| Headers, footers and navigation | Correct document/client/version; no private internal paths | Page numbering, meaningful links, usable destinations | Open links/bookmarks; inspect first, continuation and last pages |
| Shared type and artwork | Exact approved source, permitted use and checked font coverage | Actual fonts match roles, mark proportions retained | Rights/source record, font inventory and rendered macrons; no silent substitution |

## Yellow use after Brad's feedback

Brad rules out yellow text and headings. Occasional yellow attention panels are his suggestion for consideration, not a confirmed complete direction or sample approval. Proposed rule: charcoal for headings and body; mostly white pages; yellow only behind a small purposeful panel labelled with its meaning. Avoid decorative blocks, full yellow reading pages and routine yellow table fills. A yellow panel can say “Your next step” with the action in charcoal. Warning/decision meaning must remain in the text and label, never colour alone.

S247's actual website values are charcoal #1c1b1f and yellow #ffd64e. Fresh sRGB calculations give charcoal-on-yellow 12.22:1 and yellow-on-white 1.40:1. These are flat-colour screen calculations, not paper proofs or whole-PDF accessibility certification. Exact colour/glyph rendering, panel continuation, no text clipping and greyscale still need visual checks after sample authority. Do not shrink text to keep a panel on one page. Repeated panels on every page would dilute emphasis; use only for a reader action that warrants it.

W3C [use-of-colour guidance](https://www.w3.org/WAI/WCAG22/Understanding/use-of-color.html) supports visible words/shape in addition to colour. [Text contrast guidance](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html) provides the screen contrast criterion. These sources support the checking rule; whether the treatment feels right remains Brad's design choice. No document specimen was made to answer the colour question.

## Minimal answer contract for each document

Before a template is built, record each field's placeholder, exact source key or selected record identifier, allowed answer state, permission condition, required/optional status, repeat order, plain display rule and affected section. Record any separately confirmed value and its authority. This is a per-document subset, not a copy of the complete form.

Use `{{business.name}}`, `{{business.owner_name}}`, `{{business.systems}}` and `{{project.name}}` according to the established rules. A placeholder is a named space filled from a checked answer. The owner is not established by taking the first person. A system name proves neither access nor a connection. Project identity must match the confirmed selected target. Dates, prices, responsibilities and new recommendations need their own source or decision.

Required unresolved fields hold the affected PDF from ready status. Optional omission needs a declared rule and an internal omission record. Do not show private refusal or permission details in the client PDF unless expressly intended and permitted. Preserve answered, unanswered, unknown, declined, deferred and conflict in the source and preparation record.

Freeze a consistent saved revision for each preparation; record client/scope, answer revision, current permission reference, answer-map version, template/content/style versions and output fingerprint. Recheck permission and freshness before releasing a prepared download and again before handover. If relevant values or permission change, mark the prepared result stale and hold it for review/regeneration. A change during preparation must not produce a mixed-version pack. Delivered copies cannot be recalled by this rule.

Treat inserted answers as plain content. Escape markup; never execute an answer, follow a path from it or expand a second placeholder inside it. Test unresolved template tokens separately from literal braces in answers. Preserve the current instruction route's more conservative marker hold until a specific change is authorised. Do not resolve this difference by rewriting accepted instructions.

## Small proof set for the authorised sample

After direction/inventory agreement and asset checks, use one shared sample source with neutral values. Produce two value variations, one including long names, macrons and multi-page repeated content. Demonstrate a held required-gap case in the internal checking record. These are variations of the connected sample, not extra document families or live form integration. Keep neutral input files and provenance separate from reader-facing pages.

The sample demonstrates the intended answer rules. It cannot prove live permission enforcement, save concurrency or integration with the real form. Those need separate implementation authority and the later checks below. Keep independent-use, physical-print and native screen-reader results recorded as unavailable unless actually completed. A visual read-through is not a participant trial.

## Later implementation acceptance cases

All cases below are NOT RUN in S248. Assistant owns execution after the corresponding build authority. Brad reviews the concise results and decides acceptance.

| Case | Expected result | Required evidence |
| --- | --- | --- |
| Two clients, same template | Each has only its own selected answers | Full text and metadata/attachment/link-target inspection with harmless exclusion markers |
| One client, multiple people/accounts/projects | Only selected dependencies and relevant confirmed relationships appear | Scope list and every pack member checked; original record untouched |
| Every non-answer state, blank and conflict | Declared hold/omission rule; no invented answer | Case-by-case source/state/preparation/result record |
| Restriction or consent change | Affected output withheld, including a formerly prepared download | Current permission checks through every actual route; no renderer-only bypass |
| Save during preparation or review | One consistent revision; changed relevant source invalidates readiness | Delayed-change case and recorded revisions before and after |
| Owner/project ambiguity | Explicit unresolved choice; no first-row or title guess | Distinct neutral records and readable action for Brad |
| Long text, many rows, long links and macrons | Complete readable content, continued pages, no silent shortening | Full source-to-PDF comparison, glyph checks and every page rendered |
| Literal markup and placeholder-shaped answers | Plain text; no recursion or active content | Exact expected output and preserved existing instruction hold |
| Font missing or unsupported character | Clear held output; preserved source; no quiet font switch | Missing-font/character case, actual embedded-font inventory |
| Render or file-write failure | No partial PDF treated as ready; earlier accepted copy preserved | Failure case and output/preparation state check |
| Answer/style/template changes | Affected output needs fresh checks | Version comparison; no silent overwrite of accepted copies |
| Accessibility and independent use | Structural reading order, meaningful links and usable instructions established separately | Structure/tag and reading-order checks, native screen-reader/keyboard and intended-reader evidence where available |

Zero unresolved template tokens, leaked unrelated markers, lost values, unreadable pages or failed required checks before a PDF is ready for review. This does not require removing literal braces from permitted answers. Check complete expected content, not just the presence of a business name. Text extraction can interleave table columns: compare cells using page regions before reporting an omission. Inspect all rendered pages; keep automatic content, visual quality and human-use results separate.

## Renderer and asset decisions

Recommendation: first test the existing local PDF foundations in isolation, using shared styles, small templates and a per-document answer map. Benefit: one answer source and less duplicate entry. Maintenance: keep mapping, source/content/style versions and regression examples current. Trade-off: long content, font formats and semantic PDF structure need proof. This is a candidate approach, not an approved live architecture.

Observed source: the current exporter delegates permission filtering to the server; its header states that requirement. It uses bundled Liberation Sans, a different palette and a glyph guard. The instruction assembler uses source/binding fingerprints and literal replacement. These foundations do not establish a complete branded pack or accessible PDF structure. Do not label the output accessible merely because text can be selected or pages look correct.

Exact Satoshi supply is currently WOFF2 and Instrument Sans is a variable TTF in the website inventory. Do not assume direct ReportLab compatibility or convert either file under this coordination authority. The locally preserved Satoshi terms include restrictions on modification/subsetting and a condition on embedded-font extraction. Their interaction with a proposed PDF route remains unresolved. The official licence page exposed only a JavaScript shell in this session. No new font permission or legal clearance is claimed. Obtain a suitable official font source and confirm permitted embedding behaviour before that part of the sample. Do not install, buy, convert or silently substitute fonts. Asset source selection and actual PDF support remain gates within sample preparation.

## Gate sequence

1. Brad agrees/corrects the readers, direction and element list. No specimen before that choice under D-BRANDSTART-203-a7c4.
2. Assistant checks exact assets and permitted font route, then makes/checks the bounded neutral sample within agreed scope.
3. Brad reviews the sample's appearance, clarity and coverage. Corrections precede exact versioned brand-guide approval.
4. After guide approval, agree a bounded template/integration scope, including actual permission, failure and accessibility evidence. No automatic tool/framework change.
5. Accept each template and the applicable integration checks before client use. Generation, content approval and delivery are separate decisions.

S246 result acceptance is independently pending. Coordination does not accept those corrections or reopen their settled build authority.

## Primary references checked 24 October 2026

- [ReportLab font documentation](https://docs.reportlab.com/reportlab/userguide/ch3_fonts/) describes registered TrueType fonts and character handling. It does not prove the supplied website files work in this project.
- [ReportLab tables documentation](https://docs.reportlab.com/reportlab/userguide/ch7_tables/) describes table splitting and repeating header rows. The actual layouts still need testing.
- [W3C PDF reading-order technique](https://www.w3.org/WAI/WCAG22/Techniques/pdf/PDF3) explains logical structure and reading order for tagged PDFs. It is a technique, not a certification of this exporter.
- [Fontshare licences](https://www.fontshare.com/licenses): online body unavailable without JavaScript in this check. The local preserved licence and provenance were read as evidence only.

[Back to the short review](COORDINATED_REVIEW_v0.3_Review.md)

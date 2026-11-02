# Clarity Engine diagram design requirements

Use the installed diagram-design skill to make workflow diagrams readable. Preserve every recorded task, relationship and uncertainty. A simpler picture must not change how the work happens.

## Choose the view for the work

Use a flowchart as the main view for task order, choices, parallel paths, joins and returns. Use optional swimlanes when seeing which person or team does the work makes handovers clearer. Keep software and material details in a referenced key or the report.

The skill's semantic-pattern routing was checked. An ordinary captured business workflow can use the flowchart type directly; it need not become a policy trace, technical architecture or lifecycle model. Choose a specialist pattern later only if the recorded work needs it.

Use one task box for a task with several contributors and list their contributions in its key. Do not choose a sole owner simply to fit a lane. If a shared task has no meaningful single lane, use a shared-work lane naming the contributors or the flowchart view. Lane position must not assign responsibility or authority.

## Shapes and connections

- Use rounded start/end shapes only for known starts and confirmed ends of recorded paths. Keep an intended finish separate.
- Use rectangles for tasks. Keep subtasks inside a clearly labelled parent detail panel, with the parent completion rule or gap beside it or in its referenced key. Do not infer that rule from layout or a join.
- Use a decision diamond for a real recorded choice, with a label on every outgoing path. Keep parallel splits distinct from choices.
- Use a clearly labelled join with its recorded readiness rule. A small merge marker alone cannot express all-versus-any readiness.
- Use a labelled open marker for unknown next work. Do not give an unknown the same shape as a finish.
- Route connectors with rounded right-angle bends. Avoid diagonal lines, overlapping routes and arrows running behind unrelated boxes. Give separate connections distinct attachment points and space.
- Keep connector labels clear of lines and task boxes, using an opaque background matched to the local surface. Use short labels and a key when the recorded condition needs more words.
- Show returns as labelled connections to the existing task. Use a bottom key for any symbols or line styles, covering only those actually used.

Keep short connector labels within the skill's 14-character limit where practical, with their full meaning in the key. Do not truncate a condition into a misleading abbreviation. The label and key together must preserve the recorded condition. Do not let all-caps labels carry long beginner instructions.

## Keep larger workflows complete

Use the skill's normal budget of up to nine nodes and twelve connections per view, up to five lanes, two focal accents and two callouts. Count decision/start/end symbols in the view budget. Split a crowded workflow into an overview and linked detail panels rather than shrinking text or dropping tasks.

The budget limits each view, not the captured workflow. An overview group is a view grouping, never a newly reported task. Label its full detail link and retain stable task references across panels. Every task, subtask, branch, join, return and gap must appear in the combined views and text. The selected-workflow export includes all its detail panels; all-workflow export includes every workflow's panels.

The skill normally limits a decision diamond to three exits. A real business choice with more exits must retain all its recorded conditions across linked detail panels or a clearly referenced path list. Do not invent nested decisions to reduce the exit count. Keep alternatives available in the underlying answers.

Removing a decorative label is useful. Removing a recorded dependency because its relationship looks obvious is not acceptable. User requirements for explicit connections and complete coverage take priority over the skill's deletion advice.

## Branding and readable layouts

Use Clarity Engine's existing approved design decisions and reusable document patterns. The installed style guide currently has shipped default colours, default fonts and web font loading, with no project profile marker found at this workspace root. Resolve Clarity Engine styling before using those defaults.

Before the first authorised diagram rendering, resolve the skill's project-profile/style guide gate against the then-current Clarity Engine decisions. Keep exact typography, permitted font use and any remaining brand approvals visible in the internal record. This written requirements task creates no profile and changes no installed skill or settings.

Use restrained light presentation as the initial review direction, subject to current brand decisions. No decorative shadows, gradients or icons. Static views are sufficient. Do not generate dark/editorial variants or animation without a reason and authorised scope.

Plan for a document-inline canvas for a short workflow, a wider document canvas for handovers, and A4 landscape for printing. Confirm the actual size before later drawing. Use the matching type sizes and a 4 px layout grid. Readability takes priority over fitting an entire large workflow on one sheet.

Check text contrast against its actual background: at least 4.5:1 for normal text and 3:1 for large text and essential arrows/shapes. Use words and shapes as well as colour. Keep a local scrolling/zoom region and a readable text alternative on small screens; print/export must include the whole drawing without clipping.

## HTML and export boundaries

For a later diagram artefact made with this skill, its normal source is self-contained HTML with inline SVG. The linked answers remain the factual source. The HTML is a generated view of one answer version, not a separately edited master workflow. The form's future renderer and delivery mechanism remain unchosen.

Use an accessible SVG title and description, unique identifiers and a readable text equivalent. Keep scripts, external files and hidden excluded data out of exported SVGs. The skill's default web-font imports must not silently introduce network requests into permitted local/offline delivery. Use only the approved font/delivery treatment and disclose any fallback.

The skill supplies procedures for SVG and PNG export. It does not establish the requested PDF, batch export, report inclusion or application export controls. Keep these as requirements for later implementation and separate testing. Export only when requested by the authorised action; do not emit extra files automatically. A transparent PNG may follow the skill where legibility on the intended background has been checked; an explicit permitted solid background can be required for reliable sharing.

## Checks before a later diagram is delivered

Check the skill's type fit, complexity, connector geometry, contrast, typography and accessible-SVG rules. Run its available checks only within the later authorised scope, then inspect the rendered diagram and exported files. Check task/connection coverage against the answer snapshot and compare the text equivalent. Do not claim a structural check proves visual quality or successful export.

No diagram was generated or rendered in this task. No skill checker, font installation, profile setup or export procedure was run. This is a written design integration.

[Report and export requirements](REPORT_AND_DIAGRAM_REQUIREMENTS_REVIEW.md). [Skill source and conflict record](Background/REVIEW_RECORD.md).

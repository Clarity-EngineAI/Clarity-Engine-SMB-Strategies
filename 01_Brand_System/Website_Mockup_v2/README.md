# Clarity Engine website mock-up, version 2

Asset: CE-WEB-001 | Version: 2.0 | Status: Review | Date: 10 October 2026, Pacific/Auckland

Purpose: let Brad review clearer service positioning, useful interactive diagrams and value-led copy. Location: `01_Brand_System/Website_Mockup_v2/`. Owner and approval authority: Brad Friis. Website copy/design and final brand adoption: NOT CONFIRMED. This is a local review concept.

Open [index.html](index.html) directly in a browser. It works offline. Temporary local preview: http://127.0.0.1:8766/ while the server runs. The original [v0.1](../Website_Mockup_v0.1/index.html) is preserved unchanged.

## What changed and why

- Clearer opening: “Less time on repeat. More room for your business.” Followed immediately by what Clarity Engine does: business-specific AI setup and practical team training. The benefits are proposed positioning, not measured client results or guaranteed savings.
- What we do: three worked fictional examples show the input, relevant business context, a possible first draft, the human check and the intended value. No live AI is called.
- Who we work with: Auckland businesses of 1–30 people, with selectable guidance for new, current and more experienced users. These are starting-point explanations, not a readiness assessment.
- How we work: four selectable steps, each with “We do”, “You get” and a matching input/action/result diagram. Discovery starts with the business, people, tools and protected information before task selection or changes.
- What the client takes away: plain-language explanation of the Setup Workbook, AI Configuration Pack and personalised Quick Guide.
- Retained source logo, light editorial layout, deep blue/pale blue palette and system font fallback. Diagrams are functional HTML/SVG geometry. No new visual standard is adopted.

## Interactions

1. Select any of the four parts in the opening diagram to see its purpose and value.
2. Select a work example to update both the input and illustrative draft, including the checking step.
3. Select an experience level to see an appropriate starting approach.
4. Select a process step, or use “Next step”, to see the activities, takeaway and diagram change together.
5. Expand FAQs or open the contact preview. Contact details and booking arrangements are not yet confirmed.

`index.html` contains the content and initial examples. `style.css` handles layout, responsive widths, focus and reduced motion. `site.js` updates the four diagrams/examples and controls the contact dialog. Buttons use native keyboard controls, visible focus and explicit selection state. Changing content is announced through polite live regions. The contact dialog returns focus to its trigger and keeps Tab navigation within its buttons.

## Sources, authority and limits

- Current user request: another mock-up as version 2, more interactivity, engaging diagrams that simplify the offer, and stronger value-led copy explaining what/who/how. D63 records this revision authority. Content adoption is a separate decision.
- [Manifest](../../00_Governance/PROJECT_MANIFEST.md), D04 and D28–D31: three-part package, established business setup/alignment direction, Auckland businesses of 1–30 staff, staged teaching, personalised learning material and later improvement. D59: Clarity Engine branding. D62: existing brand plus light/editorial website direction.
- [v0.1 README](../Website_Mockup_v0.1/README.md): inherited identity and visual provenance. The unchanged logo is copied from v0.1. [Document guide](../CE-012_DOCUMENT_STYLE_GUIDE.md), sections 2–3 and 6: proposed palette, offline font fallback and information-format guidance, still Review.
- No client or BOOST material, testimonials, invented customer results, prices or contact details. The fictional source note is supplied within the example itself. It demonstrates source checking; it does not promise a specific provider feature.
- Intended retainer duration and exact commercial/support terms remain open and are not advertised as commitments. Tool connections are discussed only as later possibilities requiring agreement and checks. No provider-specific capability claim or setup procedure is made.
- No installation, tracking, network fonts, collection, storage, sending or publication. No production readiness, final brand adoption, CE-013 authority or real-client action follows from this mock-up.

## Checks and remaining review

[Browser results](../Review/CE-S056/BROWSER_CHECKS.json) and [check script](../Review/CE-S056/check-website.cjs).

Passed: syntax; local HTTP 200; 320/390/550/768/850/1024/1440 px geometry and images; every selection in all four groups at each smaller width; one active choice per group; unique changed content; keyboard Enter/Space selection; skip link moves focus; process next-step cycle; all FAQs; all contact triggers; Escape/close; focus return/containment; mobile contact; fragment destinations; reduced motion; readable initial content without JavaScript. No browser errors, external requests, forms or stored browser data observed.

Visually inspected: desktop first screen/full page/process and mobile first screen/diagram/process. Full mobile page also captured. Checks initially found that the skip destination needed an explicit focus target and Tab could leave the dialog controls. Both were fixed and the complete check passed. Visual inspection found joined words when mobile line breaks were hidden; explicit spaces were added and final checks/screenshots refreshed.

Unverified: screen-reader experience, actual browser zoom, real devices, participant understanding and final approved font/brand geometry. Browser geometry does not prove these. A beginner read-through is not a participant trial.

One next task: Brad reviews version 2 copy, diagrams and process, recording requested changes or exact accepted scope. Contact route, commercial terms, final font and publication remain separate decisions.

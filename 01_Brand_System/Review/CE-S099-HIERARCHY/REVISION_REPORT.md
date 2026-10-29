# Clarity Engine website hierarchy corrections

ID: CE-WEB-HIERARCHY-099. Version: 1.0. Status: Review.
Date: 12 October 2026. Authority: Brad Friis, current correction request, recorded under D109.
Purpose: correct the homepage and services reading order, spacing and visual continuity shown in Brad's three screenshots.
Outputs: `../../Website_Mockup_v8/index.html`, `../../Website_Mockup_v8/services.html`, website version 8.1 Review.

## Review findings and applied corrections

| Problem | Correction | Why it helps |
|---|---|---|
| Two-column hero gives copy, action and imagery separate reading paths | Heading, introduction, action and full-width image now follow each other | Visitors can understand the offer before moving into the story |
| Discover heading competes with a large right-hand explanation | One introduction, with a shorter lead and supporting paragraph underneath | One starting point, with a clear next step |
| Left task menu, quote column and nested output create three competing areas | Horizontal task choices directly above one example; friction is the example header | The choice and its result stay together |
| Huge arrows and overlapping labels draw attention away from content | Removed chapter arrows, oversized closing arrow and scene labels; retained useful navigation | Fewer competing signals |
| Create and Use split text and visuals with unrelated vertical alignment | Introductions precede the business-brief diagram and selectable guide covers | Each visual has context before it appears |
| Services repeats large headings and three text columns with weak boundaries | Three numbered stages, with yellow discovery, paper business brief, dark tool explorer and illustrated training/handover | The page explains a sequence, with distinct media for different ideas |
| Provider list, benefit list and caveat repeat the same material | Three selectable tool panels with a shared concise control statement | One choice and one relevant explanation at a time |
| Handover is another line-based list | Three legible document covers with brief descriptions | Makes the deliverables visible and easier to compare |
| Footer wording requested for removal | Exact sentence and its enclosing span removed from all 15 current-site pages containing it | Implements Brad's explicit copy instruction |

Recommendation: retain one vertical reading order for introductions and reserve columns for closely related material, such as the review image/exercise or three handover covers. This costs some page length but gives visitors a clearer place to start. The design retains the existing palette, Satoshi/Instrument typography, thermal imagery, logo, header and exact homepage h1. No new framework, dependency or media service.

## Source and authority boundaries

The current user request authorises local design corrections and footer removal. Screenshots are visual evidence, not additional instructions. Existing services copy supplies the service descriptions, scope, quote, human-check and permission boundaries. No new promise of a specific working integration, live AI output or measured business result is added. Five AI setup links now lead to their actual routes, replacing the misleading earlier “Explore the five AI tools” link to the connections anchor.

D107 remains the source of the thermal imagery direction. Its original generation/provenance records remain under `../CE-S097-HEATMAP/`. Existing abstract people are reused without editing the images. Prior photographs and supporting-page imagery outside these two pages were not audited or replaced in this task.

Previous v8 preserved in `originals/Website_Mockup_v8/`; all 65 v7 fingerprints match. Shared styles/scripts, fonts, images and downloads remain unchanged. Fourteen other HTML files have only the requested footer removal. `README.md` documents current composition. Full changed/new lists are in `STATIC_CHECKS.json`.

## Checks completed

- Chrome, both pages at 320, 360, 390, 600, 768, 991, 992, 1024, 1440 and 1920 px: no page overflow, headings/buttons/paragraphs outside the viewport, unloaded images or page errors.
- Desktop and phone full-page renders inspected, with closer checks of Discover, business brief, human check, guide covers and services tool choices. Screenshots saved in this directory. Screenshot-only overrides hide the fixed skip link/page frame and disable smooth scrolling to avoid capture artefacts; product source retains its normal behaviour.
- All three task choices, task End key, human-check reveal, all tool choices and tool End key pass. Tool tabs also implement Left/Right/Home navigation.
- Fifteen selected homepage cover states across five widths fit within the viewport. Twelve title/content states across four widths and services covers have no internal horizontal overflow.
- Both phone menus open, Escape closes them and focus returns to the menu button.
- Without JavaScript, all task/tool panels remain visible. Both saved files initialise their controls with reduced motion requested and without a server.
- All 21 HTML routes checked: 480 local references resolve, fragments exist, IDs are unique, each page has one h1. Exact footer sentence absent throughout current v8.
- Header and homepage h1 source unchanged. Seven sampled text/background colour pairs exceed 4.5:1 contrast. This is a sample, not a full accessibility audit.
- Test-helper syntax and initial footer-only comparison expectations corrected before final passing runs. No browser failure was suppressed.

Evidence: `BROWSER_CHECKS.json`, `DETAIL_CHECKS.json`, `STATIC_CHECKS.json`, `PRESERVATION_AND_CONTRAST.json`, `BASELINE.json`. Checks use the existing installed browser/runtime. No installation, agents, Git mutation or publication. Temporary checking server stopped at close-out. Browser-open request queued; visible app tab unconfirmed.

## Limits and next task

This is a checked local revision for Brad's visual review. No final visual acceptance, master-brand adoption, award readiness, conversion result or public release is claimed. Other supporting pages retain their earlier layout. No Safari/Firefox, physical devices, participant test, screen-reader audit, complete keyboard audit, actual browser zoom, full accessibility or speed assessment was completed. Booking and external destinations were not activated.

One next task: Brad reviews the revised homepage and services page and records acceptance or specific corrections. No blocker to local review. Publication remains a separate decision. Portal BACKLOG/D108, BOOST review, P2-P7 wait and API BLOCKED remain separate.

Recommended next-session model: gpt-6.1-sol.
Reasoning level: medium.
Reason: Review the two rendered pages and apply any specific remaining corrections.

# Clarity Engine homepage v8: build review

Asset: CE-WEB-DIRECTION-097. Version: 1.0. Status: Review.
Date: 12 October 2026. Authority: Brad's current request. Finished visual acceptance, master-brand adoption and publication: NOT CONFIRMED.

## Completed

- Built a separate local [homepage v8](../../Website_Mockup_v8/index.html). The header and main heading match v7 exactly. Its 65 files remain unchanged.
- Replaced the homepage collage with two newly generated scenes containing abstract thermal figures. No original person photographs were used as generation references. Generated people and face treatment were visually inspected. No claim about unrelated image rights is made.
- Created one visual story: find useful work, give AI the business context, check its work, keep practical guidance. The customer-reply rule connects the task explorer to the human-check exercise.
- Added keyboard-operable task examples, a revealable unsupported promise and selectable guide covers. Motion is small and optional. All content remains available without JavaScript.
- Kept existing fonts, mark, supporting pages, PDFs and shared scripts/styles/configuration. Added no framework, dependency, analytics, external resource request, AI connection or data collection.
- Saved the [design strategy](DESIGN_STRATEGY.md), [image prompts and provenance](IMAGE_PROMPTS.json), scripts and check records. The initial composition generator is retained as evidence only; the final HTML contains later refinements and is the source of truth.

## Checks

| Check | Result | Evidence |
|---|---|---|
| Layout and image loading | 14 widths: 320, 360, 390, 480, 600, 601, 768, 991, 992, 1024, 1200, 1440, 1600 and 1920 px. No document overflow, out-of-page main elements or unloaded images after eagerly decoding the lazy image for checks. | BROWSER_CHECKS.json |
| Task controls | Three choices show exactly one panel. Arrow keys, Home, End and wraparound work; mobile orientation and ArrowRight checked. | BROWSER_CHECKS.json; EXTRA_CHECKS.json |
| Human check | Enter/click reveals the unconfirmed promise, visible explanation and updated expanded state. A second click closes it. | BROWSER_CHECKS.json |
| Guide covers | All three choices raise the selected cover and update pressed state. All 15 selected states at five widths stay inside the page. | BROWSER_CHECKS.json; EXTRA_CHECKS.json |
| Navigation | Mobile menu Enter/Escape and return focus pass. Static destinations and fragments checked throughout the copied site. Existing booking links inspected, never followed or submitted. | BROWSER_CHECKS.json; STATIC_CHECKS.json |
| Fallbacks | At 390 px without JavaScript all three task examples, the human-check explanation and navigation are readable. Reduced-motion preference disables smooth scrolling and animation. Direct-file task switching and image loading pass. | BROWSER_CHECKS.json |
| Runtime | No observed page errors, failed requests or external requests during tested homepage sessions. | BROWSER_CHECKS.json |
| Structure and preservation | 21 HTML routes have existing local references/fragments, unique IDs and one main heading. Header/h1 exact match. All 65 v7 fingerprints and copied supporting-file bytes match. | STATIC_CHECKS.json; BASELINE.json |
| Sampled contrast | Seven representative text combinations checked. The permissions note originally fell below 4.5:1, then was changed to charcoal on yellow and enlarged to 14 px. Final sampled combinations exceed 4.5:1. This is a sample, not full accessibility certification. | EXTRA_CHECKS.json |
| Visual inspection | Desktop/mobile full-page captures and hero, create, check/revealed-check, use and selected-cover views inspected. Both generated originals inspected. Initial overflow at 320/992/1024 px fixed and rechecked. | desktop-*.png; mobile-*.png |

Screenshot captures disable smooth scrolling and hide the fixed outer frame to prevent stitched section-capture artefacts. These checking-only overrides are not saved to the website. The delivered page retains its original fixed outer frame and reduced-motion-aware smooth scrolling. Geometry checks precede those screenshot overrides.

Two generated WebP images total 258,226 bytes. Both original PNGs remain at their recorded generation paths. No content edits were applied during WebP encoding.

## Limits and next task

Chrome headless on the installed desktop browser was used. No Safari/Firefox, physical devices, screen reader, complete keyboard/accessibility audit, real participant trial, actual browser zoom/text-only enlargement, speed benchmark or cross-page visual redesign was completed. Static reference checks do not certify supporting-page copy, legal content, account capabilities or the booking destination. No award, conversion result or whole-site readiness claim.

The app browser-open request returned queued; visible panel opening is not confirmed. The saved direct-file page is the durable review result. The temporary checking server is stopped during close-out.

Concurrent BOOST close-out CE-S096 updated governance to manifest v1.95/context v0.96 during this task. Latest records were reread and preserved before CE-S097 writes. BOOST form, answers and its separate review gate are unchanged by this task. No exclusive-lock claim. No agents, installation, Git mutation, sending, spending, external client-record change, publication or backup claim.

One next task: Brad visually reviews v8 and records acceptance or specific corrections. No repeated scope question is required. Review status remains until an explicit bounded decision. P2-P7/API/BOOST/brand/release gates remain separate.

Recommended next-session model: gpt-6.1-sol.
Reasoning level: medium.
Reason: Review the rendered design and make precise, bounded corrections if requested.
Recommendation only; no model switch. Exact name and supported level are available in current host tool metadata.

Resume Clarity Engine from 00_Governance/NEXT_SESSION.md.

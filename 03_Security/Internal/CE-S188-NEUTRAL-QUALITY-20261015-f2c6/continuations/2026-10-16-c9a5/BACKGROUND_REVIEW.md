# Clarity Engine | Correction scope evidence and boundaries

16 October 2026, Pacific/Auckland. Continuation CE-R188-c9a5. Task CE-S188-NEUTRAL-QUALITY-20261015-f2c6. Asset CE-NEUTRALQUALITY-188 v1.3 Review. Manifest v2.97 REVIEW; context v1.94. Scope review COMPLETE; implementation STATUS: NOT CONFIRMED. Brad Friis is the decision authority. No correction has been built or tested in this continuation.

## Authority and retained evidence

Brad's current instruction is to review the correction scope while preserving content and recovery gates. D-SCOPEREVIEW-188-c9a5 records that review instruction only. D-UNTIMED-188-f2c6 continues to cover the existing neutral checks without a duration cap; it does not authorise a new exporter correction. D-SAVE-130-3f82 permits the reviewed eligible records to be saved privately.

The preceding RESULTS.md and CHECKS.json at ../2026-10-16-b7e4/ establish the affected placement and narrative failures. Panel 7 SVG/PNG/PDF placement Fail and HTML/PDF narrative Fail remain. Other seven SVG panels have operator appearance evidence. Independent native-browser rendering remains Not checked. Prior content parity, 36 checks, service closure, inventory and reviewed pages are retained as historical evidence, not rerun or relabelled as new results. Original elapsed duration remains unknown; there is no timed or private recovery pass.

## Source inspection and scope findings

Read-only inspection used the frozen S185 local-evidence/final-readback/ClarityEngineRecovery sources. Exact local routes, all thirteen source fingerprints and pre-write shared copies are in protected local-evidence/BEFORE.json. No private database was opened. References below are to that frozen source.

| Finding | Checked support | Clarification |
| --- | --- | --- |
| Derived JSON fields necessarily change | outputs.py build_report (582-617) and report_export (816 onwards): JSON serialises the entire report including html, diagrams and text | Preserve saved business values, revision, relationships, consent and JSON keys/types; explicitly allow the named derived presentation fields to change. Do not promise byte-identical JSON. New schema fields remain separately reviewed. |
| Background must respect workflow selection | server.py filtered_diagram (125-134) removes unrelated workflows/entities, answers, improvements and review text for assigned downloads; outputs.py diagram_bundle selects workflows but first builds a report from its supplied record | Derive the companion from the already permitted input AND requested workflow scope. Do not reuse a whole report background for a single-workflow package. Keep unresolved cross-workflow references as unresolved; do not fetch their hidden details. |
| A standalone PDF is one response | outputs.py report_export returns bytes, MIME type and filename; diagram_bundle also returns one PDF for a selected workflow | Prefer an in-PDF appendix with numbered/text references. ZIP companions can be separate indexed members. Keep endpoint signatures, MIME types and existing format names. No new server route in this scope. |
| Existing filtering is a prerequisite | model.py permitted (211-233), server.py permitted (83-88) and download-control/report routes | Do not change permission logic. Accepted terms, current consent, restrictions and inactive-follow-up filtering must still apply. Do not claim the raw record is safe merely because it was passed to a renderer. |
| Two narrative paths could drift | outputs.py _workflow_text, _plain_report, build_report and _pdf | Build a shared structured rendering representation from permitted data; derive HTML, PDF and matching text from it. Preserve generated findings/plan logic and record meanings. Do not infer headings by splitting user punctuation. |

These are review findings, not proof that a future implementation meets them. No server or model changes are proposed. If the implementation cannot meet the scope without them, stop and return the specific conflict for a decision.

## Bounded implementation after approval

Create one new revision under the established recovery project version-folder pattern. Before editing, record exact candidate paths, frozen baseline hashes and existing dependency/font fingerprints. Only outputs.py, focused existing output/neutral checks and necessary bundle read-me wording are expected. Do not mutate the authoritative app, S185 archive/helper, prior revisions or any target file. Use installed dependencies; no install, environment or settings change. Produce new neutral filenames under a new output directory.

The prior five-part scope remains applicable: shared diamond placement, structured narrative, consistent reading order, permission-checked background and preserved labels/instructions. Keep C1-C8 where needed, task-inventory-versus-sequence wording, unresolved references, source revision and true unavailable-feature messages. Full shortened labels and relocated codes must have a same-revision reference. If a title cannot fit safely, use a declared shortened label with its permitted full wording available; never silently clip or shrink it beyond readability.

## Acceptance checks to run after approval

1. Compare preserved permitted content with each new output, including findings, plans, gaps, answer states and relationships. Keep a declared relocation map for codes/full labels and an explicit list of changed derived JSON fields. Preserve unknown permitted extension fields in an appropriate background view; never drop them silently or expose fields outside that output's scope.
2. Use neutral cases for main-owner report, a selected workflow, assigned limited downloads and blocked/revoked/restricted permission. Add identifiable neutral markers to forbidden fields and unrelated workflows; confirm they are absent from HTML, PDF, JSON and every ZIP member/metadata. Use the existing test harness where possible; no service start is included. If a required check needs a live service or installation, leave it pending and return that requirement.
3. Check every companion/reference, bundle member/index and read-me. A standalone PDF must work after copying/printing it, with no absolute machine path or unavailable companion dependency. Confirm MIME types, filenames and callable return shapes remain compatible. Generic ZIP remains the SVG alias.
4. Inspect all eight new panels in SVG, embedded HTML, PNG and the two PDF contexts. Check the diamond title's actual bounds and inset with one/two-line, long and macron titles. Keep selectable SVG text, accessible title/description, arrows, grouping and matching references. Native-browser results require operator confirmation where local opening is unavailable; no hosting/service workaround.
5. Inspect every new narrative PDF page, including a long answer and a heading near a page boundary. Inspect desktop/narrow HTML and keyboard access to background details. Distinguish automatic content checks from appearance and participant usability. A beginner read-through is not a participant trial.
6. Run relevant existing neutral/output checks in the available local environment. Record exact coverage and any pending requirement; do not present earlier results as a pass for changed code. Return all corrected neutral samples and evidence for Brad's visual review. Failures remain Review.

## Gates and close-out

One next task: Brad reviews CORRECTION_SCOPE_REVIEW.md and records the exact local correction decision. No implementation, source regeneration, helper rerun, service start, target change, private archive access, transfer, installation, settings/access expansion, overwrite or deletion occurred. Existing recovery loss/time/version/custody decisions are retained. Local correction approval alone would not release target preparation, private recovery, master or client use.

The stale PROJECT_CONTEXT startup route still pointed at the earlier SVG review; it now points to this scope decision. Earlier evidence and stages remain preserved. CHECKS.json records this review's static checks. INCLUSION.json names eligible records and exclusions. Full checkpoint/prompt and pointer/index paths match. Large initial reads were truncated; current authority, relevant source functions, guide section, policy and startup route were read in bounded extracts. Unrelated history was not audited.

Model recommendation: gpt-6.1-sol, high reasoning. The current app tool catalogue lists that exact combination; official OpenAI model documentation was opened on 16 October 2026 and confirms high: https://developers.openai.com/api/docs/models/gpt-6.1-sol. No model change is claimed. Writing Clearly and Concisely and OpenAI Docs were used; no agents or skill build.

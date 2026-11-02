# CE-S028 | Six-question capture test

9 October 2026, Pacific/Auckland. CE-005 REVIEW. CE-005-TEST-001 v0.1 Review. Authority: Brad’s current build request, D37.

## Request and outcome

Brad: “build the short test version. it only needs a few quesitons - not the whole thing while we test.” He explicitly requires both routes to deliver the same single branded document, with correction notes beside answers rather than replacing collected content. Previous clarification: audio upload/extraction plus a dynamic typed backup that Brad or the client completes.

Built six questions using existing CE-005 references: business, AI experience, people, tools, information excluded from AI and repeated work. One shared renderer produces the customer document for typed and audio answers. Original answers are text; corrections are separate expanding fields. Save and return downloads a self-contained HTML document. Review acknowledgement captures a name/date and is reset by later edits; it is not an identity-verified signature. Client copies omit raw transcript/evidence.

Typed fields grow. Drafts download and reopen; saved-draft imports validate only embedded data and never execute imported code. Client review prints full notes; PDF is a reading copy, not the editable return file. Fictional examples are labelled. No complete assessment, plan generator, onboarding programme or private client material included.

Audio upload/transcription/mapping code is implemented, using a local-only Node service with no installed packages. Optional launcher asks before enabling paid processing and reads a key without saving it. Server enforces local host/origin, per-launch token, processing agreement, type/size limits and one recording at a time. Missing/unclear answers stay marked. Evidence quotes must match supplied time/speaker segments. Existing answers cannot be silently replaced, including edits during processing. Provider retention is not promised by local in-memory handling.

## Outputs

Client-facing: `02_Discovery/Client-facing/Interview_Test/START_HERE.html`, `EXAMPLE_CLIENT_REVIEW.html`, `START_LOCAL_TEST.command`, `READ_ME_FIRST.md`, `brand.png`.
Internal: `02_Discovery/Internal/Interview_Test/README.md`, `core.mjs`, `capture.mjs`, `server.mjs`, `build.mjs`, `tests.mjs`, `openssl.cnf`, `CHECK_RESULTS.json`.
Existing form/example/guide/background and approved baseline originals remain unchanged. Brand appearance derives from existing proposal sources; final standard not adopted. No files migrated.

## Checks and limitations

Final checks: 10/10 internal tests pass; launcher syntax passes; generated files rebuilt and read back. Tests establish shared output, safe JSON/HTML escaping, missing/conflict handling, exact evidence validation, actual review event behaviour with a minimal DOM adapter, mocked provider request flow, transport failure, upload authority/limits and explicit unconfigured state. These are not browser, layout, speech-recognition or real AI accuracy tests. Generated files are under 1 MB each before answers/notes.

Local HTTP preview failed with EPERM in both normal and escalated execution. Browser automation kernel failed reading its system OpenSSL configuration. Preview request through the app returned queued, not confirmed visible. Bundled Node works with an empty project-owned OpenSSL configuration. Installed Sites/security skill sources were unreadable even after escalation; neither workflow was applied. Existing brand proposal and complete assessment form were readable. Official transcription, Structured Outputs and mapping-model docs checked; sources linked in internal README.

No API key supplied to this session; no paid request or recording processed. Actual browser save/reopen, print/mobile/accessibility, real acoustic/semantic accuracy, email attachment delivery and account access remain untested. Original-answer protection is an interface safeguard, not tamper-proofing. No client consent or handling recorded. No settings/connection changes, installation, public hosting, client data, subagents, commit or push. Remote backup unverified.

## State and next task

D37 authorises this small prototype and fictional internal checks, superseding earlier no-implementation limits only within that scope. Master asset/content acceptance remains NOT CONFIRMED. CE-005 REVIEW; CE-006 onwards BACKLOG. No whole-service approval inferred.

One next task: Brad tries the six-question capture/review cycle, first typing/save/reopen/return notes, then an agreed fictional recording through the optional launcher. Record failures and correction effort against predetermined answers. Fix the small test before extending the questionnaire or generating onboarding plans. For real people/private recordings, agree handling and storage first. Product credentials stay out of chat and saved master files.

Recommended next-session model: gpt-6.1-sol.
Reasoning level: medium.
Reason: Check the small capture trial and correct any saving, review or audio-mapping failures.
Recommendation only; no model switch. Exact name/level from supplied app catalogue.

Resume Clarity Engine from 00_Governance/NEXT_SESSION.md.

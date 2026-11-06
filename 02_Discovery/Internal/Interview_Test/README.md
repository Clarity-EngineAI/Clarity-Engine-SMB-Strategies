# CE-005-TEST-001 | Interview capture test

Version 0.1 · Review · 9 October 2026. Owner/master approval: Brad Friis. Authority: current request to build a short test of both routes with one shared, note-enabled branded client document. Adoption/release STATUS: NOT CONFIRMED.

## Scope and files

Six existing question references, in order: business, AI experience, people, tools, information excluded from AI, repeated work. This deliberately omits most of CE-005 and cannot establish client readiness or generate a complete onboarding plan.

- `core.mjs`: question list, answer validation, shared customer review renderer and note-saving behaviour.
- `capture.mjs`: expanding fields, draft download/reopen, audio input and the common review output.
- `server.mjs`: local-only audio upload, transcription and structured answer mapping. No packages required beyond Node.js 24.
- `build.mjs`: generates the standalone typed form and fictional client review.
- `tests.mjs`: internal checks, including a small DOM adapter for review events. These are not live browser/layout tests.
- `openssl.cnf`: empty local configuration for the bundled runtime, whose system configuration is inaccessible in the current sandbox.
- `../../Client-facing/Interview_Test/`: generated files, existing brand mark, one-page start notes and optional local launcher.

The branding uses the existing proposal source `Clarity_Engine_Transfer/01_Brand_Sources/clarity-engine-style-guide.html`: ink #1A1E23, deep blue #1A3340, canvas #FBFBFD, pale wash #EDF5FA and its logomark. System typography keeps the files portable without external font requests. This test does not adopt a final brand standard. Originals remain unchanged.

## One customer document

Both routes call `renderReview`. Route and raw audio evidence are absent from the customer document. The original answers are ordinary text, not editable fields. Each has a separate expanding note field. **Save and return** downloads a self-contained HTML document with answer snapshots, notes, reviewer name and review acknowledgement. A later note or reviewer-name edit resets that acknowledgement. This is a typed review acknowledgement, not an identity-verified digital signature.

Protection prevents accidental editing through the normal interface. It is not tamper-proof; someone editing HTML source could change the file. Brad retains the original output outside this reusable master and checks the returned notes against it. The test does not merge feedback or resolve corrections automatically.

Draft and review data are embedded as escaped JSON. Draft import reads only that JSON and validates expected fields; imported scripts are never executed. No browser storage or remote form database is used. Data remains in the page until the person downloads a file. Download invocation cannot prove the recipient kept the file. Browser/email policies for HTML attachments vary and need testing on the client’s actual device. Production delivery format or hosting is undecided.

Printing replaces note fields with their full text. PDF output is not a fillable correction form. Long paragraphs grow on screen; very long rows may span printed pages and need visual review. Accessibility uses visible labels, focus outlines and live status messages; no assistive-technology trial completed.

## Audio behaviour and control

The optional launcher asks before enabling paid OpenAI audio processing. It reads an API key without echoing it, passes it to the local server and does not write it to a file. The key never enters the browser, transcript, review document or logs. The service binds only to 127.0.0.1; it is not a public client upload portal. Keep the terminal open during use; Control+C stops it. No external message, account setting or persistent automation is created.

Upload needs a per-launch token, matching origin, supported file extension, bounded nonempty size and explicit recording-handling checkbox. Only one upload runs at a time; immediate repeats are rejected. No automatic retries. Recordings/transcripts are processed in memory and not saved by this application. This is not a promise about the AI provider’s retention. File-extension checks are not a security scan or proof of actual audio content.

Processing calls `gpt-4o-transcribe-diarize` with `diarized_json` and `chunking_strategy=auto`, then `gpt-4.1-mini` through the Responses API using strict JSON schema and `store:false`. Local limit is 24 MiB; larger recordings are excluded from this short test. Real account model access and actual response compatibility remain unverified. CE_MAPPING_MODEL can override the mapping model, but a change needs a new compatibility/accuracy check.

Every nonempty mapped answer needs an exact quote from a supplied transcript segment. Unknown questions, missing evidence, empty answers marked complete and fabricated quotes are rejected. Missing answers stay missing; contradictions and unclear speakers/meaning must be flagged. An exact quote does not prove the paraphrased answer is correct. Audio answers remain read-only and Brad must check them before producing a client review. Re-running audio cannot silently replace populated answers; use a new interview after saving the old one.

Confirmed record corrections, client-record storage, audio retention, account capabilities, participant consent and use of private material remain client-specific decisions. The master contains only fictional examples. Transcription and AI mapping have not been acoustically or semantically validated against a real recording in this session.

## Run and verify

Use the client-folder launcher for the local test. Its runtime path is a convenience for Brad’s current Mac; another computer needs compatible Node.js and a revised launcher path.

Build and test from the master root using the bundled Node runtime, with `--openssl-config=02_Discovery/Internal/Interview_Test/openssl.cnf` and respectively `build.mjs` or `--test tests.mjs` in this folder. Nothing needs installation. Generated HTML is self-contained; source changes require rebuilding it.

Before real client use: test typed save/reopen; notes and original preservation; a long answer and long note; mobile layout; downloaded-file return; missing/unclear answers; a real agreed fictional recording with expected answers; evidence links, speaker attribution and correction effort. Do not claim accuracy or less manual work before those checks.

## Sources checked 9 October 2026

- Existing CE-005 form v0.5 supplies the question references. Approved CE-004 discovery/security specifications remain unchanged.
- [OpenAI file transcription](https://developers.openai.com/api/docs/guides/speech-to-text) documents speaker/time segments and the transcription options.
- [OpenAI Structured Outputs](https://developers.openai.com/api/docs/guides/structured-outputs) documents strict structured fields, not factual accuracy.
- [GPT-4.1 mini](https://developers.openai.com/api/docs/models/gpt-4.1-mini) identifies the mapping model; account access has not been established.

Installed Sites/security guides were inaccessible even after escalation. No Sites hosting or plugin workflow was applied. Local preview binding failed with EPERM; the computer-use browser kernel failed reading its system OpenSSL configuration. Visual/browser download verification remains incomplete. Internal checks and saved-file readback are recorded in CE-S028; they do not replace a participant trial.

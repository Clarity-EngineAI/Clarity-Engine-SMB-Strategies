# Clarity Engine discovery document pack tool

CE-005-PACK-001 | v0.1 Draft | 10 October 2026

**Incomplete:** local import, answer review, document layouts, previews and downloads work. Live AI generation has not been run. No authorised AI connection, model or spending limit was found. Use fictional information only.

## Launch and try it

1. Double-click `Launch.command` in this folder. Keep its window open.
2. Open [the local tool](http://127.0.0.1:8780).
3. Load `tests/fixtures/owner-completed.html`. To test corrections, also load `tests/fixtures/owner-corrected.html`.
4. Check the answers. Show **Corrections and differences**, change the estimated time to 20 minutes, and confirm the choice.
5. Continue to generation. **Preview document layout locally** works without an AI connection. It shows the structure only; it does not generate tailored recommendations.
6. Preview the documents, acknowledge their limits, then download them. Keep the six HTML files together so their background links work.

If macOS blocks the launcher, open this folder in a terminal and run `node server.mjs`. Node.js is already available on the checked development Mac. No installation is needed. Stop the server with Control-C in its window. If port 8780 is in use, stop the earlier instance first. The tool listens only on this computer at 127.0.0.1.

## What works

- Owner form v0.4 saved drafts and correction copies. One file, or one matching draft/correction pair.
- File type, size, data structure, question IDs, version evidence and repeated-account checks. Up to 12 MB per file, two files.
- Original answers, correction notes, earlier records, missing answers and explicit choices. A difference is held for review, not automatically applied.
- Selecting necessary answers and showing the exact information intended for AI processing.
- Five coordinated Draft document structures and a separate background record. Individual HTML and text downloads, readable previews, date and version.
- A server-side OpenAI Responses adapter, disabled by default. It accepts one structured pack, checks titles/sections/source IDs, handles refusal/failure and requires deliberate retry.

Staff/full forms, PDFs, older owner versions and arbitrary supporting files are unsupported. Reopen older owner drafts in the current owner form and save a new copy first. The original forms and demonstration remain intact.

Correction files have no `sourceVersion` in their JSON data. The importer checks the v0.4 footer, reads text from the known original-answer markers and reads correction notes from `ce-review-data`. Drafts use `ce-data`. No imported HTML is mounted or executed. Changed footer/marker formats need a versioned importer update.

## Information and permission

The current build is for fictional development only. The original notes choice must be Yes before proceeding. Notes and recording choices do not authorise AI processing. A separate named confirmation is required for the displayed AI service/model and selected information.

- Before generation, answers stay in the browser tab. The local server receives selected checked answers only when generation is requested.
- AI receives the business name, interview date, selected question/answer text and source IDs, plus the tool's generation rules. It does not receive the original files, filenames, excluded answers, correction history or earlier records.
- No supporting sources are selected or read automatically. Material references in the form remain references, not attached evidence.
- The server does not write answers, outputs, credentials or request bodies to diagnostic files. Browser/provider/operating-system behaviour is outside that claim.
- Downloads go to the browser's chosen location. The background download includes original answers and corrections, including excluded answers, to preserve the audit trail. Treat it as sensitive if later real use is approved.
- No encryption, automatic deletion, retention verification, backup or recovery claim. The tab holds unsaved work; reloading loses it. Originals remain intact. Downloads are separate files.
- Keep any later client records/output packs outside this reusable master workspace and separate from approved final documents. Real use needs separate scope, client permission and handling checks.

The adapter sets `store: false`. This is not a promise of zero retention or verified account controls. [OpenAI data controls](https://developers.openai.com/api/docs/guides/your-data) and [Structured Outputs](https://developers.openai.com/api/docs/guides/structured-outputs) were checked on 10 October 2026. A valid structure and valid source references do not establish factual accuracy or appropriate recommendations.

## Connection still needed

Brad must identify an approved connection and authorise a model and spending limit for a fictional test. No credentials were acquired, settings changed or paid calls made. Do not paste a key into this chat, browser code or source files.

After that authority is recorded, the server expects these process environment values supplied through an approved secret-handling method:

| Name | Purpose |
|---|---|
| `OPENAI_API_KEY` | Server-side key for the approved account. Never returned to the browser. |
| `CE_AI_MODEL` | Approved API model name. No guessed/default API model. |
| `CE_AI_ENABLE` | Must equal `authorised` to enable requests. Set only after the approval is recorded. |
| `CE_LOCAL_PORT` | Optional local port, normally 8780. |

These fields are a connection contract, not an instruction to acquire a key or change settings now. The current adapter supports OpenAI only; another selected service needs its own reviewed adapter. The original business's reported provider may be different from the service drafting this pack. The generation rules keep these separate.

No automatic retry: a failed or timed-out request may already have incurred a charge. Review the connection/limits, then reconfirm permission before retrying. Requests are limited to 1 MB and one generation at a time. A monetary budget cap is not implemented; agree a model/token limit and check account-side spending controls before a live test. Output is bounded and no provider tools are enabled.

## How the parts work together

- `public/importer.mjs`: reads known answer fields into a review record. Original provenance stays local.
- `public/questions.json`: a v0.4 snapshot from the owner question source. Update and retest it when the source changes.
- `public/app.mjs` and `index.html`: four stages, answer edits, selected-information preview and downloads.
- `server.mjs`: serves only this tool's public assets; checks request origin, token, size, confirmation and data; keeps the API key on the server.
- `public/pack.mjs`: one generation contract, five layouts, shared proposed first task and source validation. Rendering escapes imported/model text.
- `public/document.css`: follows the existing local document pattern and system-font fallback. It does not approve new brand standards.

This uses existing Node.js and browser features with no added dependencies. The benefit is a small local tool that can be inspected and maintained. The maintenance cost is checking saved-form compatibility, provider behaviour and generated content when those change.

## Checks and limits

Run from the workspace root:

```sh
node --test 08_Workflows_and_Prompts/Discovery_Pack_Tool/tests/core.test.mjs
node 08_Workflows_and_Prompts/Discovery_Pack_Tool/tests/browser-check.mjs
```

The browser check uses the existing bundled Playwright library and installed Chrome. It creates fictional fixtures using the actual owner form. Test transport substitutes are confined to test files; they are labelled simulated and make no provider calls.

Checked: current draft/correction, missing and conflicting answers, long answers, additional accounts and earlier workflows, notes refusal/absence, AI confirmation refusal/absence, malformed/unsupported files, scripts/resources as inert input, simulated failure and deliberate retry, selected payload changes, downloads/reopened files/source anchors, desktop/390 px phone layouts and basic keyboard order. Evidence: `00_Governance/Sessions/Checkpoints/2026-10-10-80_CHECKS/`.

**Still unverified:** one complete fictional pack through a real AI service; factual quality; materially different answers producing appropriate different recommendations; cross-document semantic consistency; meeting speed; actual provider access/data controls; participant, screen-reader and intended-client-device use. The structural tests cannot substitute for these checks. No real client data was processed.

**One next task:** review and approve the AI connection/model/spending limit, then run and review one complete fictional pack through the live route and compare a materially different case. Keep real client use gated.

Recommended next-session model: gpt-6.1-sol.
Reasoning level: high.
Reason: Complete the connection gate and assess live generation, source support and consistency across the five documents.

Resume Clarity Engine from 00_Governance/NEXT_SESSION.md.

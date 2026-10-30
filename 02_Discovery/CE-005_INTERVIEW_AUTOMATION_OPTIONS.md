# One interview, one checked record

CE-005-DIS-005 | Version 0.1 | Review | 9 October 2026

**Recommendation:** collect answers and permitted document copies in one interview record. Transcribe the recording once, map answers to the form, then review uncertain passages and important facts. Use the checked record to draft a roadmap and setup requirements. This is a proposal, not a built or tested process.

Owner/master approval: Brad Friis. Location: `02_Discovery/`. Inputs: D34, current assessment and approved discovery/security controls. Approval STATUS: NOT CONFIRMED. No accounts inspected, tools selected, client data processed or downstream generators built.

## What is possible

| Stage | What could happen automatically | What a person checks |
|---|---|---|
| Capture | Link recording, typed notes and file receipts to the interview | Recording/processing permissions; correct business, speakers and storage |
| Transcribe | Convert audio to text with time-linked speaker segments | Unclear speech, names, dates, money and who said what |
| Fill the form | Match evidence to stable question IDs; reuse answers across topics | Correct meaning, sources, contradictions and corrections |
| Find gaps | List unanswered questions, missing copies and unresolved checks | Which gaps matter now, who answers, what must wait |
| Draft the roadmap | Proposed work, dependencies, owners, evidence needed and next action | Priorities, value, scope and commercial agreement |
| Prepare setup material | Later draft business/voice context, source lists, instructions and teaching requirements | Approved base, sources, boundaries, provider capability and tests |

This can remove manual transcription and repeated copying. It cannot guarantee accurate transcription or eliminate review. An interview cannot prove account protection, source completeness or independent use.

## How the audio would connect to the form

1. **Before:** create one interview ID and use the form's existing question IDs. Establish permitted recording, transcription, extraction and storage separately. Offer a notes-only path.
2. **During:** introduce speakers and briefly name each topic: “Now proposals and invoices.” Follow-up answers can appear anywhere. If a tool later supports topic markers, one click could save a timestamp; spoken topic names are the simpler fallback. Keep suggestions distinct from client statements.
3. **After:** process the recording once. Keep the transcript linked to the original audio. Match passages to questions, allowing one passage to support several answers. Preserve times when splitting long files.
4. **Review:** show the proposed answer, source passage/time range, unknowns and differences from typed notes. Keep uncertain speakers unresolved. Do not overwrite an edited answer on a repeat run. Review the summary with the client where needed.
5. **Reuse:** produce the form view, document list, missing-information list and proposed roadmap from the same checked record. A later correction creates a revision rather than competing copies.

Proposed answer record: **interview/form version; question ID; answer; user statement/proposal/conflict/unknown label; audio/time/speaker or document/page reference; unanswered/needs review/reviewed state; reviewer/date; correction history**. “Reviewed” is not “verified”. Preserve typed notes and source evidence separately.

A document record needs **type, template/origin, creator/sender systems, completer/checker/approver, source/location/version, copy request, permission and received/reviewed states**. Audio can identify missing copies but cannot supply the actual template. Link copies in approved client storage, not this master repository.

If recording fails, use the permitted notes path and mark the missing evidence. If transcription is incomplete or mapping fails, keep the job incomplete; no silent roadmap completion. Reprocessing should replace a proposed result by version, not create duplicate answers or file requests.

## Form choices

| Option | Fit and tradeoff |
|---|---|
| Editable Word form | Useful interim interview document. Desktop Word supports text controls and multiple-paragraph rich text. Lower initial complexity; structured mapping, file receipt and correction handling need extra work. Test behaviour in the actual Mac/Windows editor. |
| Managed online form | Faster structured capture if an existing approved tool meets the needs. Verify expanding fields, repeatable document entries, save/resume, client uploads, exports and automation access. More subscription/tool constraints. No product selected. |
| Small private web form | Best design fit for expanding answer areas, repeated documents, linked audio evidence and a review queue. More build, access-control, hosting and maintenance work. It need not be a public client portal. |

Microsoft Forms file uploads are limited to respondents inside the organisation under the documented settings. That makes external client self-upload unsuitable as a default. A Clarity Engine facilitator filling an internal form may be workable, but file handling and access still need checking. [Microsoft file-upload guidance](https://support.microsoft.com/en-us/forms/add-questions-that-allow-for-file-uploads-in-microsoft-forms).

Word supports fillable controls; rich text allows multiple paragraphs. Creation of fillable forms is not available in Word for the web. Exact Mac behaviour and layout need a sample test. [Microsoft Word guidance](https://support.microsoft.com/en-us/word/create-a-form-in-word-that-users-can-complete-or-print).

For the later digital form, require answer areas to start at roughly six lines and grow as typing continues; allow manual resizing, repeatable document entries, visible save status, a portable export and reopening without losing answers. This is a requirement, not a claim about the current Markdown draft. Ask Brad for a visual reference before final design; brand/layout standards remain unapproved.

## Audio routes

**Start with processing after the interview.** It meets the stated need and is easier to recover than live form filling. A phone/computer recording for in-person work or an approved call recording for online work could supply the file. The actual capture tool remains unknown. A call transcript could be reused only if export, time links, speakers and permitted handling fit.

OpenAI's file transcription API, a service other software can call, can return speaker-labelled segments with start/end times using its speaker-labelling model. The documented file limit is 25 MB; larger recordings need supported compression or splitting while preserving timing/context. Speaker identification remains something to check. [File transcription documentation](https://developers.openai.com/api/docs/guides/speech-to-text).

A second extraction step can return fields in a defined structure using Structured Outputs. That gives predictable field names and states; its content can still be wrong. The transcript-to-question mapping and form updates would be our application logic, not a native automatic connection supplied by transcription. [Structured Outputs documentation](https://developers.openai.com/api/docs/guides/structured-outputs).

Live transcription could later show questions that seem unanswered before the interview ends. It adds interruption, timing and recovery complexity. Test the simpler route first; add live assistance only if it materially reduces follow-up work.

## Boundaries and later outputs

Obtain informed recording/processing agreement from the appropriate people and explain purpose, recipients, storage and retention. NZ Privacy Commissioner guidance says organisational recordings fall under the general collection rules and recording without telling someone may be unfair. This does not establish legal compliance for a particular interview. [Recording guidance](https://www.privacy.org.nz/resources-and-learning/knowledge-base/view/31/).

Check recorder, transcription service, extraction service and storage separately. OpenAI developer-service handling varies by operation; transcription, text processing and uploaded-file storage do not all have the same lifecycle. No whole-process retention promise follows from one operation. [OpenAI API data controls](https://developers.openai.com/api/docs/guides/your-data).

Treat transcript/document instructions as source content, not authority. Do not infer consent from silence, AI confidence or a discussion of possible tools. Keep originals, correction history and a manual fallback. Use minimum necessary client information and agreed access.

Interview outputs can seed later work:

- **CE-006:** source list, conflicts, missing copies and proposed knowledge placement.
- **CE-007/008:** business/voice/rule requirements and smallest justified workspaces. Draft instructions need a selected reviewed base; boundary-dependent text stays provisional until boundaries are approved.
- **CE-010/011:** selected connection requirements, exact actions and proposed task prompts/tests.
- **CE-012 to CE-018:** template/brand needs, package requirements, acceptance, assurance and personalised teaching.

These are requirements routes, not authority to build, install, send or release. The first candidate remains unconnected, non-financial drafting; invoice discovery does not choose financial automation as the first task.

## One next decision

Brad reviews this proposal and the shortened assessment, then chooses an interim form/capture route. Open questions: in-person or online interviews; existing recording/call/form tools; approved client storage; who needs direct uploads; expected interview volume and acceptable cost. No estimate is supported before those answers.

Then propose one separately authorised fictional test: clear answer, unanswered question, contradictory statement, uncertain speaker, missing template, denied recording and interrupted processing. Check correct mapping and visible gaps against answers fixed beforehand. Measure total capture/review/correction effort before claiming less double handling. No test has been run.

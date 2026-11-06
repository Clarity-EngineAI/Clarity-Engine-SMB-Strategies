# Clarity Engine mock-form and document assessment

CE-005-PACK-001-ASSESS-082 | v0.1 Review | 10 October 2026, Pacific/Auckland

Purpose: assess the completed fictional case, its document evidence and the current local tool. Authority: Brad's current request, recorded in `AUTHORISED_REQUEST.txt`, within D89's local fictional-testing scope. Master adoption and real use: STATUS: NOT CONFIRMED.

## Result

Yes, the completed Harbour Garden Care mock is useful test evidence. It contains 225 invented answers and seven repeat groups. Its existing business brief, general instructions, task instructions, focus report and quick guide broadly agree on the business, the drafting task and Alex's decisions. They remain assistant-authored examples. They do not establish that the new tool can generate equivalent documents.

Live generation remains incomplete. No approved connection, API model or spending limit was supplied during this assessment. The current process has none of the three connection environment names. No credential files or values were inspected, no connection was enabled and no provider request was made. The tool's five-document generation route, live factual quality and response to a materially different case remain unverified.

## Keep these two cases separate

| Case | Evidence | Intended use |
|---|---|---|
| Completed full mock, CE-S049 | `02_Discovery/Internal/Full_Discovery/Trials/CE-S049/COMPLETED_FULL_FORM.html` and `COMPLETED_RECORD.json`; kind `ce-full-discovery`, source version 0.7; 225 answers; estimated 18 minutes per enquiry | Main source-support benchmark |
| Owner fixture, CE-S080 | `08_Workflows_and_Prompts/Discovery_Pack_Tool/tests/fixtures/owner-completed.html`; owner v0.4; 102 fields, 11 non-empty selected answers; estimated 15 minutes per enquiry | Sparse import and interface check |

Similar business names do not make these the same answer set. The correction fixture's 20-minute estimate belongs to the separate owner test. Do not overwrite the full mock's 18-minute estimate or combine the records without a recorded source choice.

The full mock fails the current importer with the expected unsupported-owner message. The same failure was observed in Chrome. Previously loaded owner answers remained intact. This is the documented owner-only scope, not a damaged mock. A faithful owner-format test copy would need an explicit answer crosswalk, visible gaps and separate processing confirmation. Renaming the full file or changing its kind/version would lose evidence and is unsuitable.

## Source support and consistency

Sources below are fictional statements, not verified business facts. Paths in this table are within `02_Discovery/Internal/Full_Discovery/Trials/CE-S049/`.

| Claim or boundary | Checked source IDs | Document result |
|---|---|---|
| Household garden care, sole owner Alex, accountant helps with accounting | CE-Q01-01/02/04/05; CE-Q02-04 | Business brief and task instructions agree; no team is invented |
| ChatGPT, Google Workspace and Xero are reported tools | CE-Q03-01 to 06 and repeats --2/--3 | Brief preserves unknown plans, access and settings; reported ChatGPT use does not select an API model |
| Ordinary enquiry drafting is the proposed first AI task | CE-Q10-02/14/15; CE-Q11-05; CE-Q14-01 | Report, task instructions and guide agree; manual source repair/checklist comes before the AI comparison |
| Alex controls prices, bookings, sending and consequential decisions | CE-Q11-08; CE-Q14-04; CE-Q15-03 | Task instructions and guide retain these boundaries; fictional Alex cannot authorise actual actions |
| Repair inconsistent green-waste wording | CE-Q05-09; CE-Q08-17; CE-Q09-02/03; CE-Q11-03 | Supported report priority; no claim that live templates were inspected or repaired |
| Friendly, practical and brief writing | CE-Q06-02/03/04 | Brief, task instructions and sample reply broadly agree |
| Invented practice only; private customer information excluded | CE-Q04-03/04; CE-Q10-06; CE-Q14-04 | Preserved in task instructions, report and guide; no real-data authority inferred |
| Account protection, retention, recovery and backup remain unchecked | CE-SETUP-01 to 14; CE-Q02-07 to 10 | Report retains prerequisites; generating instructions is not a completed setup or security control |
| 8 enquiries × 18 minutes = 144 minutes; proposed 12-minute total = 96 minutes | CE-Q11-01/10/11/13/14/16 | Arithmetic is correct; 48 minutes is a potential weekly difference before upkeep, not measured saving |
| Learning and support remain proposed | CE-Q13-01 to 04; CE-Q14-06 to 08 | No competence, delivered training or purchased support is claimed |
| Requested Friday visit is unconfirmed | SYN-03 with SYN-01/02 | Sample asks for details and avoids a booking or price promise |

All 14 entries in `ANSWER_TO_OUTPUT_MAP.json` quote their corresponding saved answers exactly. All three synthetic references have existing basis IDs. These checks establish record integrity, not exhaustive claim coverage. The manual review above checks the material business and task claims; it is not a line-by-line certification of every sentence or a participant trial.

## Findings to resolve

1. **Source references do not prove support.** A deliberately false entry claiming 20 staff and approved automatic sending passed `validatePack` while citing the real business-description ID. The validator checks the existence of IDs and document structure, not whether the answer supports the claim. Retain human claim review. Before release, check each substantive claim against its cited answer; reject unsupported facts and permissions. Do not describe structural success as factual verification.

2. **A shared first-task header does not prove consistent instructions.** A deliberate quick-guide instruction to calculate and automatically send invoices passed validation while the common header still said “Draft enquiry replies”. Rendering retained both. The production prompt asks for agreement, but code does not establish agreement in meaning. Review task, inputs, outputs, exclusions and decision-maker across all five documents. A single shared task record could reduce repeated drafting drift, but free-text meaning still needs review. This is a recommendation, not an implemented change.

3. **The standalone quick guide is missing its practice sources.** `QUICK_GUIDE.txt:4` says the enquiry and service sheet are “below”; they are absent from that text file. The combined `START_HERE.html` includes the full synthetic references. The combined page can support review; the standalone guide cannot be completed as written. Include the practice material or a clear working link and location before treating the guide as independently usable.

4. **Some source trails need greater precision.** The focus report's benefit paragraph is supported, but its evidence line omits CE-Q11-01, which supplies the 12-minute target. SYN-01's basis list omits CE-Q05-05--2, which supports its waste-removal condition. Broad group references in the brief and the 14-row map are not complete per-claim evidence. Preserve the sources and add exact references in a revised candidate rather than silently replacing the historical example.

5. **The intended live input route is unresolved.** The completed full form cannot enter the current owner-only tool. Use the completed case as a benchmark now. For the live tool test, prepare a separately labelled, source-mapped owner-format fixture or explicitly scope full-form support. The owner fixture already present is suitable for sparse-input checks, not a substitute for all 225 answers. Missing permission answers must remain missing; fictional business answers do not grant processing authority.

These observations are consistent with official OpenAI documentation: schema-conforming output can still contain mistakes. Schema checks establish shape, not accuracy. [Structured Outputs, checked 10 October 2026](https://developers.openai.com/api/docs/guides/structured-outputs?api-mode=responses).

## Checks and limits

- Existing core suite: 12 passed, zero failed, with local and test-only mocked transports.
- New direct probes: full-form rejection, owner-fixture distinction, 14 exact answer mappings, three synthetic-reference basis lists, two accepted semantic counterexamples and correct benefit arithmetic.
- New Chrome check: rejected full form preserves loaded owner answers, generation disabled, no page errors, external requests or provider calls. Screenshot inspected. No broad visual, phone or accessibility retest was needed for this assessment; implementation was unchanged.
- Existing full mock, examples, tool source/tests/fixtures and named concurrent font-review files are fingerprinted in `SOURCE_FINGERPRINTS.json`; preservation readback belongs in `CLOSEOUT_VERIFICATION.json`.
- Diagnostic output first used an encoded-space path. Its two files were moved to the authoritative check folder, and the script now decodes file URLs correctly. Readback verifies the final paths.
- No new generation, full-form conversion, recommendation fix, settings change, installation, agent, real client processing, publication, commit/push or backup verification.

## One next task

Review and resolve the live-test setup using this mock: record the approved AI connection/model/spending and secret-handling scope, confirm the faithful input route, then run the actual fictional five-document route and a materially different case within that authority. The processing confirmation must name the service, model and selected information. No live call while that authority is absent.

Recommendation: retain the owner-only implementation for now and use a separate source-mapped test copy. It keeps the test focused; the trade-off is that it does not establish full-form import support. The completed full mock remains the reference for expected content and omissions. `LIVE_TEST_BRIEF.md` records the unexecuted checks.

Recommended next-session model: gpt-6.1-sol.
Reasoning level: high.
Reason: Resolve the input and connection gates, then judge source fidelity and consistency in actual generated documents.

Resume Clarity Engine from 00_Governance/NEXT_SESSION.md.

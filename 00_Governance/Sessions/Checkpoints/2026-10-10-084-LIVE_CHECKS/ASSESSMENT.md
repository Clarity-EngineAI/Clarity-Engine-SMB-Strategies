# Clarity Engine generated-document assessment

CE-005-PACK-001-ASSESS-084-LIVE | v0.1 Review | 10 October 2026, Pacific/Auckland

Purpose: generate and assess two fictional five-document packs using the current Codex environment. Authority: Brad’s request to complete the approved test, followed by “is it not possible to run it through this environment?” The assistant disclosed and used a chat-generation/local-rendering route. This is a change from the earlier API-test plan, not API connection or spending approval. The two packs remain Draft. Master adoption and real-client use: STATUS: NOT CONFIRMED.

## Result and recommendation

The content test is complete in this environment. Two new packs were drafted from recorded fictional inputs and passed through the existing tool’s document validator and renderer. Each has five documents, a background/source record and matching text copies. All 63 entries were reviewed against their cited sources. No material invented business fact, unsupported approval, conflicting task instruction or cross-case carry-over was found in that self-review.

Recommend using the packs for Brad’s content review. The documents are useful Draft candidates. They do not establish that the local tool can automatically generate them, that another run will produce the same quality, or that beginners can use them successfully. The original end-to-end OpenAI API test remains incomplete.

Open `START_HERE.html` beside this assessment to review both packs. Separate ZIP files keep each pack’s six HTML files together so background links work.

## What was actually tested

| Stage | Result | Evidence or limit |
|---|---|---|
| New content drafted by the current Codex assistant | Complete | `case-a/GENERATED_PACK.json`, `case-b/GENERATED_PACK.json`; content is new, not the historical CE-S049 outputs or layoutPreview placeholders |
| Full source preservation | Pass | Case A: 225/225 original answers exact, including 74 repeated-answer fields across seven repeat groups; three additional original synthetic practice sources retained verbatim |
| Existing document contract | Pass | Existing `validatePack` accepts both packs; five titles, 21 sections per pack and valid non-empty source IDs |
| Missing document/unknown source rejection | Pass | Local negative checks reject these malformed variations; this checks structure, not truth |
| Claim support | Pass with minor editorial issue | 35 garden entries and 28 library entries reviewed; `CLAIM_REVIEW.json` records each result; worksheets reproduce claim and source together |
| Consistency within each pack | Pass in self-review | Same proposed task header; bodies agree on inputs, outputs, prerequisite, human decisions, exclusions and fallback |
| Different case gives different content | Pass in this curated run | Different people, tools, task, account gaps, event checks and fallback; no garden people, timing or accounting tool in library pack |
| Practice sources and links | Pass, navigation improvement recommended | Background includes the actual practice sources; both guide footer links opened in Chrome; same-folder links and source anchors checked |
| Desktop/phone layout | Pass for automated checks and selected screenshots | All 12 HTML files checked at 1360 and 390 px: no horizontal overflow or page errors; 24 captures saved |
| Keyboard link access | Basic check passes | Guide background link reachable by Tab and opens the source record; not a screen-reader/accessibility certification |
| Automatic form-to-service generation | Not tested | No owner importer, answer-selection/confirmation interface, HTTP generation or provider transport exercised by these packs |
| Training, business trial, benefits and real controls | Not tested | No participant/provider-control/retention/backup or real-client readiness evidence |

The 12 existing core tests were not rerun because tool code and fixtures were unchanged; their earlier passes are historical evidence. New checks exercise the functions used here. The check script initially had an incorrect expected repeated-field count and a missing title import; both local harness errors were corrected before the complete pass. They were not provider failures or changes to the tool.

## The two cases

| Item | Harbour Garden Care | Kōwhai Community Library |
|---|---|---|
| Source | Existing full mock, all 225 answers plus three labelled practice references | New invented scenario, 20 input records including event sheet |
| People | Alex alone; accountant limited to accounting/tax | Moana decides use, Sam checks event facts, Priya drafts |
| Reported tools | ChatGPT, Google Workspace, Xero; controls unverified | Paper event sheet, LibreOffice Writer; no reported AI account |
| First task | Compare ordinary enquiry drafting with manual checklist after service-wording repair | Compare weekly event-notice draft with blank template and facts checklist |
| Priority | Fix inconsistent green-waste wording; manual method first | Avoid old dates and unsupported refreshments; manual template first |
| Value | 8 × 18 = 144 minutes; target 8 × 12 = 96; potential 48-minute weekly difference before setup/upkeep, all estimates | No time baseline, saving, target or budget invented |
| Exclusions | Prices, bookings, sending, connections, invoice changes, private customer details | Publishing, sending, account creation, sign-ups, connections, borrower/volunteer private details |
| Practice result | Asks scope/waste questions and leaves Friday unconfirmed | Exact supplied event details; questions about unknown accessibility/cancellation kept outside notice |

Case A retains the 18-minute source estimate. The older owner fixtures’ 15/20-minute answers are not substituted. The new waste-removal claim cites CE-Q05-05--2 as well as SYN-01, rather than treating the older incomplete basis list as complete support. The original records and examples are unchanged.

The library event’s date/weekday was checked: Saturday 24 October 2026. That calendar check does not verify an event; the event, people and public venue address are invented.

## Assessment of each document

| Document | What it does | Assessment |
|---|---|---|
| Business summary | Records the business, people, tools, work and information to protect | Appropriate to each case; reported facts and unverified controls stay distinct |
| Priority report | Explains the proposed first task and why a simpler option comes first | Suitable proposals; garden arithmetic/source basis clear; no library benefit estimate invented |
| Proposed setup workbook | Lists prerequisites, responsibilities, sequence and checks | Useful planning draft; no setup or security control represented as completed |
| Draft AI configuration pack | Gives proposed context, writing rules and a task prompt to review | Prompts explain their labels and stay within drafting; no provider/account selection or installation inferred |
| Quick guide | Gives Do this, Check this and Expected result with actual practice material | Usable for document review with its background file; concision, source navigation and print/participant checks still need work |

## Improvements before client-ready use

1. **Make practice sources easier to reach.** The quick-guide links work and the sources are present. However, the guide opens a long background record containing both claims and all selected answers. Add direct links to the practice sources or a short practice appendix in a later candidate. Do not silently alter the old examples or tool during this assessment.
2. **Shorten client copy.** Repeated Proposal/Unknown labels and the long test-route notice help auditing but slow reading. Move more tracking detail into the background while keeping Draft status, privacy boundaries and permission steps clear. This is an editorial recommendation, not an approved master layout change.
3. **Separate a mixed label.** Library quick guide, final section, entry 28 combines Unknown statements about unperformed training with a fallback recommendation. Both are supported, but split the recommendation into a Proposal entry for clearer meaning. The current candidate stays Draft.
4. **Verify the one-page request.** Alex prefers a printed one-page guide. HTML readability does not establish one-page A4 printing. Physical printing, page count and participant comprehension were not checked. Do not claim the preference is satisfied yet.
5. **Keep the reliability limit visible.** This was one curated generation per case, followed by review by the same assistant that drafted them. The assistant had read the expected results. No blind task-selection test, independent reviewer, repeat-generation reliability or resistance to misleading inputs was established. Earlier structural counterexamples remain relevant.

These are findings and recommendations. No content, brand or client-use approval is created by a passing test.

## Route, cost and permissions

The source inputs were read in the already authorised Codex chat. The assistant authored JSON content, then local code called existing `validatePack` and `renderDocuments` directly. It did not invoke `generate`, simulate a provider response, fabricate a key, select an API model, enable the local server or manufacture notes/AI-processing confirmation.

This answers the practical question: content can be drafted and assessed here without a separate API key. The existing tool cannot automatically use this chat through that test; adding such an integration would be separate work. The exact chat runtime model, response ID and per-pack usage/cost are not independently exposed by this route. No new API charge was initiated; existing account usage/subscription accounting is not measured and this is not a zero-cost claim.

Official [Structured Outputs documentation](https://developers.openai.com/api/docs/guides/structured-outputs), checked 10 October 2026, distinguishes schema adherence from factual correctness. Official [API data controls](https://developers.openai.com/api/docs/guides/your-data), checked on the same date, remain relevant only if a later API route is chosen; no account-control or zero-retention claim is made here.

Original full-form import support is unchanged. The original missing notes choice remains missing. Any automatic API test still needs a supported input route and separately recorded connection/model/spending/secret-handling and named selected-information confirmation. No real client data, account changes, installation, subagent, sending, publication or commit/push.

## Visual and preservation evidence

Chrome checks used an isolated headless instance and task-owned paths. Screenshots manually inspected: garden quick guide desktop, garden configuration desktop, library quick guide phone and library priority report desktop. The remaining pages had automated layout/link checks and saved captures, not a full manual visual review. No external browser request occurred.

The existing source mock, historical examples, AGENTS and discovery tool/tests/fixtures were fingerprinted: 48 files unchanged at the check. Typography assets and the website were not edited. The other font chat completed its own task-owned outputs and left shared indexing pending. Its records are linked separately rather than overwritten; this assessment does not decide fonts or scope the website revision. Final saved-file and governance checks belong in `CLOSEOUT_VERIFICATION.json`.

## One next task

Brad reviews the two Draft packs and this assessment, then agrees the content changes needed for a client-ready candidate. Keep the automated API route, real-client use and master adoption separate. Do not request an API key merely to review these documents.

Recommended next-session model: gpt-6.1-sol.
Reasoning level: high.
Reason: Review the generated packs against their sources and settle the content changes without confusing fictional evidence with operational approval.
Exact name/level supported by current tool metadata. Recommendation only; no switch.

Resume Clarity Engine from 00_Governance/NEXT_SESSION.md.

# Clarity Engine hosted Business Discovery scope

Prepared for Brad Friis by Clarity Engine, 13 October 2026. [Recommendation](RECOMMENDATION_REVIEW.md) · [Internal evidence and approvals](BACKGROUND_REVIEW.md) · [Checked sources](SOURCES_REVIEW.md).

## Recommended delivery

Evaluate a small Cloudflare application first, following Brad's request to spend as little as possible, including free hosting. Use Workers for the hosted application, D1 for saved records and Cloudflare Access for verified email sign-in. Keep reports and workflow diagrams prepared and checked by Clarity Engine initially. Brad will own maintenance and support. The proposed 10 active businesses, five simultaneous users, ordinary business information and no attachments are accepted planning parameters.

This route can plausibly have **NZ$0/month in platform charges within free limits**, assuming a suitable existing domain and Access eligibility. It still requires application development and regular care. If processing exceeds the free runtime, Workers Paid starts at US$5/month, about NZ$8.50 before tax at the stated exchange assumption. No paid upgrade is authorised. [Workers pricing](https://developers.cloudflare.com/workers/platform/pricing/), [Cloudflare plans](https://www.cloudflare.com/plans/).

The trade-off is more software responsibility for Brad than a hosted form service. Cognito Forms Business remains the managed alternative if its recurring charge is preferable to that work. Do not weaken access, saving or recovery requirements to reach a zero-dollar price. Cloudflare hosting is a purpose-built application route, not a free ready-made form service and not a way to publish the existing local server unchanged.

The deciding checks are verified access to a pre-created record, no lost acknowledged saves, enforcement of business/staff permissions, all-route access removal, policy receipts and tested recovery. First prove these with invented data under separate authority. No account, code, deployment or service settings change is authorised by this scope.

## Planning assumptions and unresolved choices

Brad supplied the cost, scale/data and ownership direction during this session. Remaining assumptions still affect implementation estimates and release decisions.

| Item | Working assumption | Decision needed |
| --- | --- | --- |
| Volume | 10 active businesses accepted; one owner and up to two staff each is an estimate, giving 30 external users plus Brad | Typical discovery duration, total registered users, new businesses and growth |
| Simultaneous work | Five simultaneous users accepted; two tabs may accidentally edit one record | Overlapping same-record edits must be handled even at low volume |
| Information | Ordinary business information and no sensitive attachments accepted | Define necessary categories/exclusions with each client; confidential commercial details still need protection |
| Excluded information | Passwords/codes, customer records, bank/card details, private employment/health/legal matters, precise home addresses and attachments | Any exception needs a separate necessity and handling decision |
| Accounts | No paid form/hosting/Microsoft entitlement verified; existing Codex tools can assist research and development | Brad identifies owned subscriptions, account owners and contract constraints |
| Support | Brad confirms he will maintain the service and handle support | Response hours, technical escalation and absence/recovery cover remain to be agreed |
| Cost basis | Minimise cash cost, including free Cloudflare; NZ$150/hour values time only; US$1 = NZ$1.70 is not a live quote | No contractor rate accepted and no spend authorised; confirm any unavoidable costs before proceeding |

Reusable templates use {{business.name}}, {{business.owner_name}}, {{business.systems}} and {{project.name}}. Actual client identities, answers and grants belong in a separate operational record store, outside this master repository.

## Proposed system and information flow

```mermaid
flowchart LR
    B[Client browser on Windows or Mac] -->|Encrypted connection| A[Cloudflare Worker discovery application]
    C[Authorised Clarity Engine reviewer] --> A
    A -->|Only permitted record operations| D[(D1 records, versions, assignments and acceptance)]
    A --> E[Cloudflare Access and email login codes]
    D --> F[Protected recovery copies]
    C -->|Permitted export and human checks| G[Findings, workflow diagrams and next steps]
    G -->|Private delivery to authorised owner| B
```

For Cloudflare, Workers hosts the interface and server operations; D1 stores records; Access handles email verification. The application still controls every business and staff grant. For the form-service alternative, Cognito supplies the application, sign-in and primary records. Clarity Engine maintains a protected export and decision register. Email contains a sign-in code or invitation, not discovery answers. The recovery destination must be chosen and approved before client use. No AI service or business-system connection is part of this first release. A drawing of these parts does not establish their actual security.

## First release and later options

| First release needs | Reason |
| --- | --- |
| Pre-created business record, verified owner and private authenticated access | Prevent anonymous access and accidental duplicate businesses |
| Clear opening, current policies and explicit acceptance before answers are collected | Explain purpose, result, readers, storage, retention, choices and support |
| Short business-first sections, conditional follow-ups and unknown answers | Make independent completion possible without AI knowledge |
| Explicit Save, last confirmed save time, return access and interruption/conflict handling | Protect progress and distinguish saved work from text still in the browser |
| Separate staff records and explicit, minimal approved background | Gather useful staff detail without exposing the owner discovery |
| Submission snapshot, gap/correction review and agreed discovery completion | Preserve what was supplied and distinguish review from permission to change |
| Answer export, readable summary, findings/gaps, proposed next steps and checked workflow diagrams | Deliver the business outcome, even when prepared manually |
| Versioned question sets and policies, access register, recovery and offboarding procedures | Operate and maintain the service responsibly |
| Keyboard, screen-reader and responsive layout checks | Enable clients to complete it on ordinary devices |

Later options: automatic saving after it is proven reliable; richer workflow/task editing; automatic diagram generation from verified structured answers; owner-managed staff invitations; more owners; additional languages; business login integration; higher recovery frequency; approved integrations or AI assistance. Each needs its own value case and authority.

Excluded: attachments, recording/transcription, AI processing of answers, live account connections, payments, sending business messages, automatic recommendations being carried out, a mobile app, offline editing, live co-editing, automatic import of every old HTML form and a separate deployment for every client. A native app adds installation and maintenance without helping the browser-first goal. A full graph editor adds substantial design/testing work before its value has been tested. Excluding live co-editing does not excuse silent overwrites between tabs.

## Access permissions

Authentication checks who has signed in. Authorisation decides which records and actions that person may use. Both are required. A business identifier in a link or a hidden screen field is not an access control.

| Person | Read | Enter or change | Share and administer | Downloads and completion |
| --- | --- | --- | --- | --- |
| Clarity Engine service owner | Operational records needed for the engagement | Create discovery, manage versions/terms; record corrections with attribution | Verify owner, grant/remove scoped access, approve recovery/disposal under agreed authority | Authorise exports; record completion with owner |
| Assigned CE reviewer | Assigned businesses and permitted inputs | Review notes, proposed corrections/findings; no silent rewrite of client answers | No global account/permission administration unless separately granted | Prepare/check assigned outputs; cannot approve implementation for client |
| Business owner or verified delegate | Own discovery, authorised staff returns and released findings | Own answers; accept own terms; request corrections | Approve staff recipient/question/background scope; CE implements grant initially | Own released export; confirms discovery completion; no other business |
| Staff respondent | Own assignment and specifically shared background | Own answers and own acceptance only | Cannot invite others, widen scope or see other staff/owner records | Own response copy if enabled; cannot complete owner discovery |
| Technical maintainer | No routine reading of answers; logged, time-limited access only where justified | Software/configuration under approved change process | No unrecorded role expansion; no account takeover by support shortcut | Recovery under documented authority; no business sign-off |
| Provider personnel | Access allowed by actual service contracts and support controls | Provider operations only | Governed by provider terms, not this table | Disclosure/retention limits require review |
| Uninvited, expired or revoked user | Opening/help only, with no client details | None | None | None |

The owner must know that authorised CE reviewers can read staff returns. If a different confidential-staff process is needed, design it separately. Client permission does not grant access to unrelated people named in an answer.

For Cognito, use external guests rather than broad organisation membership. Its guest documentation permits Public workflow links, and each form has one Public role. Use separate owner/staff forms and separate entries instead of assuming an authenticated Staff role in the owner form is available. The older authenticated-form guide and newer guest guide differ in their description of sharing; the exact pre-created-entry invitation path needs a neutral test. [Guest links](https://www.cognitoforms.com/support/534/guest-access/adding-guests/sharing-authenticated-links), [roles](https://www.cognitoforms.com/support/413/workflow/roles), [authenticated forms](https://www.cognitoforms.com/support/432/workflow/authenticated-forms).

## Client journey and recovery paths

| Stage | Normal journey | Failure or recovery |
| --- | --- | --- |
| 1. Create | CE records agreed purpose, business ID, owner authority, question-set version, proposed readers, storage/retention and support | Missing owner or handling terms: administrative scoping only; no discovery invitation |
| 2. Invite and sign in | Named owner receives private access; verifies their email; sees only the intended business | Wrong/forwarded link reveals no answers. Expired/used code offers a fresh code. Repeated requests are limited. Invitation goes to corrected verified address only |
| 3. Understand | Opening says why, what the owner receives, how to participate, information to omit, policies and support@clarityengine.co.nz | Reader can decline, pause or contact support without entering answers. Support asks what happened, not for access links/passwords/private answers |
| 4. Accept | Unticked acceptance with exact policy/handling versions, identity and time recorded before any discovery answer is saved | Declining blocks answer entry/save. No automatic partial-answer capture, analytics replay or background saving before acceptance. Necessary sign-in details/logs are disclosed separately |
| 5. Answer and return | Start with business, AI experience, people, accounts/tools, information to protect and setup checks; then slow/repeated work. Save confirms record version/time. Return to last saved section on another device | Loss of connection says Unsaved; keep current text in the open tab, allow retry after sign-in and confirm result. Do not promise recovery of unsaved text after tab/device loss. Ambiguous timeout: check latest saved version before retry |
| 6. Staff input | Owner approves recipient, questions and exact background; CE creates separate assignment with own acceptance and revision history | No assignment means no access. Withdrawn sharing blocks future shared-background reads and cached output delivery. Earlier screenshots/downloads cannot be recalled |
| 7. Review and complete | Owner submits a snapshot. CE checks gaps, returns focused questions, owner corrects; preserve original values and authors. Both agree discovery completion | Unresolved facts stay unknown or recorded as limits. New corrections create a new version and reopen affected review. Completion is not setup completion/sign-off |
| 8. Prepare outputs | CE prepares summary, findings, gaps, diagrams and proposed next steps from an identified saved snapshot; checks against answers; owner reviews | Changed answers mark derived outputs out of date. Missing relationships stay gaps; task order must not invent sequence. Restricted use holds affected preparation until resolved |
| 9. Close and leave | Return agreed readable and structured records; remove access; retain/delete on the agreed clock; track recoverable copies and exceptions | Verify recipient and export completeness. Do not cancel provider before export/recovery checks. Report delayed backup expiry honestly; restored copies must reapply removals and deletions |

Proposed invitation defaults for a custom app: seven-day invitation; one-time email code valid for ten minutes; reauthentication after 30 minutes idle and an eight-hour session maximum. These are design choices for approval and testing, not confirmed provider settings. Cloudflare documents ten-minute emailed PINs; the seven-day invitation and idle/absolute limits are proposed application controls and must be proved rather than assumed to be Access defaults. For Cognito, record actual equivalents and assess any difference. Access removal must be enforced on the next request, within 60 seconds of revocation in the release test, including an already open session. Email-only identity depends on mailbox security. Require multi-factor authentication, a second sign-in check, for CE administrators; decide owner requirements from sensitivity.

If a person loses mailbox access, CE checks identity/authority through a previously agreed independent contact route, records the decision, removes old grants and issues new access. Knowing a business name or emailing support is insufficient. No one shares accounts or asks support to send a working session. Recovery owner and absence cover must be named.

## Saving and record states

Show these states plainly: **Entered, not saved → Saved → Submitted for review → Reviewed, with gaps or corrections → Discovery complete**. Submission freezes a snapshot for review; it does not authorise external work. Reviewed means checked to a stated scope, not approved for every purpose. Display output preparation/review/release separately.

For custom storage, use a revision number on every save. The server accepts a save only against the current revision, validates its permitted fields and writes the answers/version/event together. If another tab has saved, preserve both versions, show which answers differ and ask the authorised respondent/reviewer to reconcile. A request identifier prevents duplicate submission when a timeout prompts a retry. A successful response includes the saved revision and time. Do not show Saved merely because a button was clicked.

Cognito documents explicit Save & Resume and link expiry, not the exact conflicting-save guarantee needed here. Saving can be manual in release one; any provider behaviour that loses an acknowledged save fails acceptance. If its default behaviour fails, obtain a proven supported locking/version design or choose the custom route. Do not add fragile browser scripts to bypass the limitation. [Save & Resume](https://www.cognitoforms.com/support/22/building-forms/save-resume). Its [guest FAQ](https://www.cognitoforms.com/support/faq/tags/guest-access) also says removal from a guest list may leave access through existing authenticated links/Public views. Test removal of every route, including already open sessions.

Unknown, unanswered and not applicable must remain distinct. Branching hides irrelevant questions but must not erase earlier answers. Explain what changed when a branch stops applying; retain the old answer and exclude it from current findings with its reason. Reuse existing business/person/tool answers by reference; an owner correction updates affected summaries and marks them for recheck.

Freeze the question-set version for each underway discovery. Small spelling/help fixes may be released after impact review if meaning is unchanged. Meaning, answer type, requiredness or branching changes create a new version. Do not silently migrate existing answers. Offer an explicit mapped migration, preserve original labels/values, record unknown mappings and ask the owner only for new or changed information. Test export/recovery of both old and new versions.

## Privacy acceptance and data handling

Store the exact privacy/security/handling text, version or fingerprint, person, business/assignment, acceptance time and scope. A fingerprint identifies the exact content, but keep the readable text too. Do not overwrite earlier acceptance. A material change to purpose, readers, provider/location, retention or permitted use requires fresh acceptance before affected collection/processing resumes. Keep existing records protected while acceptance is pending and provide the agreed access/return route.

Separate acceptance of necessary saved discovery answers from optional sharing, recording and AI processing. Show only proposed uses; all choices start unselected. No or Discuss first holds that use. The hosted first release offers no recording or AI-processing feature. Provider operational processing still happens and must be described accurately. Do not promise that nobody else can access data or that no algorithms are used by a provider. Privacy acceptance is not a substitute for lawful purpose, minimisation or required security.

The existing master wording says records are in an encrypted Google Drive folder. The local form correctly describes computer storage. Neither describes a hosted provider and its backups. Hosted wording must identify the real destinations and access, rather than copying either claim. The existing accepted retention approach is 30 calendar days after both **setup** completion and client sign-off, with stalled/cancelled work reviewed after 30 days without activity. Discovery completion must not silently start or extend that clock. For a discovery-only service, Brad must approve a separate completion/sign-off trigger and communicate it before collection. [Local handling decision](../../../03_Security/CE-005_DISCOVERY_HANDLING_DRAFT.md), [NZ retention principle](https://www.privacy.org.nz/privacy-principles/9/).

| Before real collection | Required evidence and responsible person |
| --- | --- |
| Necessary information | Brad and client owner agree categories, exclusions, purpose and authority. Ordinary business detail can still be confidential. Use roles and general examples |
| Actual destinations | Maintainer lists answers, exports, generated files, logs, emails, provider support copies and backups, their countries, owners and permitted readers |
| Provider terms | Brad obtains current contract, processing terms and subprocessor/access details; legal/privacy adviser checks material uncertainties and client disclosures |
| Encryption and access | Maintainer verifies encrypted network traffic and stored records/backups; checks account protection, grants and per-business/per-assignment enforcement. Encryption is not protection from an authorised provider/operator |
| Retention and deletion | Brad approves schedule, hold reasons, due dates and disposal owner. Include versions, staff returns, conflict copies, logs, exports, bins and backups. Do not promise immediate removal from recoverable copies |
| Recovery | Maintainer produces a successful isolated restore/export exercise, includes grants/policies/versions and checks that removed access/data is not revived. Provider backup claim alone is insufficient |
| Updates and monitoring | Named maintainer checks service/error/security notices, capacity, access anomalies, expiring domains and failed backups. No answer text, codes, tokens or session replay in diagnostic logs |
| Incident response | Brad is proposed incident owner; appointed cover/maintainer can suspend collection, contain access and preserve minimal evidence under agreed authority. Adviser assesses legal notification and communications |
| Exit and continuity | Owner-held accounts, billing/recovery contacts, code/configuration inventory, readable/structured export, documented provider exit and independently held recovery copies |

Cognito states encryption at rest and HTTPS; its privacy policy describes US processing and deleted data in backups for up to 30 days. Those are provider statements, not tested CE controls. Its terms permit operational/support review and place collection responsibilities on the customer. Clarify whether this service arrangement needs any reseller/white-label agreement; no such agreement is assumed. [Encryption](https://www.cognitoforms.com/support/75/entries/encrypting-entries), [privacy](https://www.cognitoforms.com/legal/privacy), [terms](https://www.cognitoforms.com/legal/terms).

NZ guidance distinguishes overseas disclosure from a provider processing solely as an agent. Assess the actual contracts and uses before deciding which rules apply. Obtain NZ privacy/legal advice for unresolved terms, overseas handling, retention, rights and incident obligations. A specialist security review should cover the custom access design, or the vendor configuration and recovery process, before real client use. No solution is declared secure or compliant here. [Privacy Commissioner guidance](https://www.privacy.org.nz/resources-and-learning/knowledge-base/view/219/), [breach notification guidance](https://www.privacy.org.nz/tuhono-connect/statements-media-releases/how-long-is-72-hours/).

Proposed recovery targets: at most 24 hours of acknowledged changes lost after a major provider/storage failure, and a usable restored service or controlled manual continuation within one business day. A routine interrupted request must lose no acknowledged save. Confirm these targets with Brad; higher assurance needs more frequent independent copies or point-in-time recovery. Test before launch and quarterly, and after material storage/access changes. Review proposed retention for operational logs at 30 days and independent rolling recovery copies at seven days; these defaults need agreement and a proved implementation. Maintain a deletion register outside restored snapshots and reapply it before reopening a restore.

## Delivery options against the requirements

| Approach | Fit and reusable work | Main limits and trade-off | Verdict |
| --- | --- | --- | --- |
| Cloudflare Workers + D1 + Access | Potential zero platform charge at the accepted scale; private email-code sign-in and managed database; reuse browser/question/model concepts | Application permissions, saving/conflicts, receipts, exports and operations must be built. Tight free processing limits, finite user allowance and no NZ-only guarantee. Brad owns support | Recommended first neutral feasibility route under low-cash preference |
| Cognito Forms Business | Documented authenticated guest access, saving/resuming, branching/roles and spreadsheet exports. Reuse question wording/IDs and review method; rebuild form configuration, separate staff flow, policy evidence and export mapping | Public guest role constraint; exact conflict handling, revocation, version freezing and full restore need proof. US processing. Native workflow diagrams are not established; CE prepares them. Form logic creates provider lock-in | Managed alternative if Brad prefers recurring fees to software responsibility |
| Other purpose-built browser app with managed services | Best control over per-business roles, scoped staff records, version conflicts, acceptance, structured exports and diagrams. Reuse model concepts, validation rules, output logic and tests selectively | Sign-in, database access rules, migrations, recovery, updates and support must be built/tested. More responsibility and cost; managed services do not supply correct business permissions | Alternative if Cloudflare constraints fail; higher baseline provider charges |
| OpenAI Sites | Existing tool family; documented hosted app storage, sign-in and private external invitations when available. Could reuse interface concepts and logic adapted to its runtime | Public beta and account limits; no residency support at launch. External viewers need invited account sign-in. Application record permissions still need code; a Site invitation is not staff field permission. Production recovery/export costs and guarantees not established | Keep as a later candidate for a separately authorised neutral test; not a justified shortcut to launch |
| Microsoft Forms, if already licensed | Familiar basic collection and spreadsheet review; questions can be recreated. Incremental licence fee might be zero if entitlement is confirmed | Documented named respondent restrictions focus on people within the organisation; Anyone links can be forwarded. Co-author access includes questions/responses and is too broad for client staff. Complete external private multi-session journey unproven | Do not choose for this full journey; could serve a separately agreed narrower questionnaire |

[Cognito product evidence](SOURCES_REVIEW.md#cognito-forms) · [OpenAI Sites](https://learn.chatgpt.com/docs/sites) · [Microsoft respondent access](https://support.microsoft.com/en-us/forms/choose-who-can-fill-out-a-form-or-quiz) · [Microsoft collaboration](https://support.microsoft.com/en-us/forms/share-a-form-or-quiz-to-collaborate).

Existing ChatGPT/Claude conversations or local command files do not meet independent browser delivery by themselves. No new connector is needed for this assessment. No paid subscription or operational account was inspected. Do not count available agent tools as a purchased production hosting entitlement.

### Cloudflare design and free-tier limits

Use one Worker with static interface assets and server routes, one D1 database and one Access application on a dedicated hostname. Workers is hosted code; D1 is Cloudflare's managed SQL database; Access checks sign-in before the private site opens. Clients need only a browser and email, not a Cloudflare account, app, VPN or a connection to Brad's computer. A proposed subdomain must be checked against Brad's current DNS/domain arrangement; moving the main website is outside scope.

Allow only named email identities. Validate the signed Access token, including signature, issuer, intended application and expiry, at every server route. A signed token is evidence issued by Access; trusting an email header by itself is insufficient. Check active business membership and assignment scope in D1 on every request, including downloads. Keep database/admin credentials out of the browser. Protect or disable alternate Worker/preview addresses and test direct requests so they cannot bypass Access. Use a maintained token-validation library, subject to later dependency approval. [Access email PIN](https://developers.cloudflare.com/cloudflare-one/integrations/identity-providers/one-time-pin/), [token validation](https://developers.cloudflare.com/cloudflare-one/access-controls/applications/http-apps/authorization-cookie/validating-json/).

Access protects the application entrance, not the answers inside it. Staff data remains separate. D1 grants must be enforced by application code, with no assumed PostgreSQL row-security layer. Use parameterised database queries and atomic revision-checked saves. Brad's reviewer screen must use an explicit reviewer grant, not just any successful login. Revoke business membership immediately in the application, then remove Access allowance and sessions; otherwise a person may sign in again. [Session removal](https://developers.cloudflare.com/cloudflare-one/access-controls/access-settings/session-management/).

| Resource | Documented free allowance | Practical implication |
| --- | --- | --- |
| Access | 50 users; community support and up to 24-hour standard logs | Count all users already using this Cloudflare account, not just five simultaneous users. Estimated 31 including Brad fits only if other usage does too. Keep application acceptance/audit records separately |
| Workers | 100,000 requests/day; 10 milliseconds of processor time per request | Volume looks modest, but token checks/validation/export must be measured. Do not run heavy PDF/PNG rendering in this request budget |
| D1 | 5 million rows read/day, 100,000 rows written/day; 5GB account storage; 500MB maximum per free database | Queries/indexes and revision growth matter. At a planning 200 saves × 50KB × 10 businesses, revision content alone is about 100MB; at 200KB each it is about 400MB before other data |
| D1 recovery | Seven-day Time Travel history on Free, 30 days on Paid | Recovery within the provider is not independent backup or a promise of complete deletion after that period |

[Access plans](https://www.cloudflare.com/plans/), [Workers limits/pricing](https://developers.cloudflare.com/workers/platform/pricing/), [D1 prices](https://developers.cloudflare.com/d1/platform/pricing/), [D1 limits](https://developers.cloudflare.com/d1/platform/limits/). The capacity arithmetic is an assumption, not measured form size or usage. Monitor total account consumption and stop collection safely if a quota is reached. Do not automatically upgrade or lose queued answers. Review user capacity at 40 users, database size at 350MB and request/row usage at 70% of a daily allowance. Paid Access is separately priced; a US$5 Workers upgrade does not raise Access's user allowance. Current Access pay-as-you-go lists US$7/user/month, so reprice the whole arrangement before approaching its cap rather than assuming only extra users are charged.

Cloudflare states D1 encryption at rest and in transit. Its Oceania location hint is not a residency guarantee; documented jurisdictions cover EU, US and FedRAMP, not NZ/Australia. Workers/sign-in/log/support processing need separate handling disclosure. Do not promise a New Zealand-only service. [D1 encryption](https://developers.cloudflare.com/d1/reference/data-security/), [data location](https://developers.cloudflare.com/d1/configuration/data-location/).

Brad should retain an independently protected export of answers, versions, grants and exact policies, plus a separately protected access-removal/deletion register. Daily export on active collection days is a proposed manual responsibility until any automation is separately authorised. Test import into a new isolated database; Time Travel does not currently clone/fork a database. Retain source/configuration without secrets and document recovery without the original laptop. Do not use GitHub as a client database or backup. [Import/export](https://developers.cloudflare.com/d1/best-practices/import-export-data/), [Time Travel](https://developers.cloudflare.com/d1/reference/time-travel/).

Cloudflare's self-serve and developer terms apply to this service. Free services may end and do not establish an uptime/support guarantee. Customer responsibility and provider operational access still apply. Review the processing addendum, actual subprocessors, retention and free-account eligibility before client data. Keeping provider charges at zero does not waive specialist review or recovery. [Self-serve agreement](https://www.cloudflare.com/terms/), [developer terms](https://www.cloudflare.com/service-specific-terms-developer-platform/), [processing addendum](https://www.cloudflare.com/cloudflare-customer-dpa/).

### Other custom hosting example

If Cloudflare is unsuitable, assess a small conventional Python application using a supported web framework, managed PostgreSQL storage/sign-in and the existing browser design. PostgreSQL is a database suited to multiple users. This is a proposed design, not permission to install a framework. Keep one application and one managed project initially; separate records using enforced business memberships. Separate projects per client increase cost and operational burden and should follow an actual contractual need.

Illustrative suppliers are Render Pro plus a paid web service, Supabase Pro and Resend email. Supabase documents row-level security, rules that restrict which database records a person may use. Every answer, assignment, revision, acceptance and export must be tied to the correct business/recipient; privileged server paths still need checks. Store staff answers/background separately from complete owner JSON, because restricting rows alone does not hide private fields within a shared row. [Database access rules](https://supabase.com/docs/guides/database/postgres/row-level-security).

Supabase lists Sydney and Singapore regions. Render lists Singapore but no Australia/NZ region. The cost example therefore assumes both application and primary database in Singapore, subject to approval; it makes no NZ-only or Australian-only claim. Logs, email delivery, support and backups need separate location checks. Supabase states stored/network encryption, but Clarity Engine must secure its own application. Its production email requires a custom email service. [Regions](https://supabase.com/docs/guides/platform/regions), [Render regions](https://render.com/docs/regions), [Supabase security](https://supabase.com/security), [email delivery](https://supabase.com/docs/guides/auth/auth-smtp).

Supabase paid daily database backups exclude stored file objects. Release one avoids uploads and can regenerate diagrams; any retained generated files need separate backup coverage. Database dumps and JSON/CSV exports reduce database lock-in; provider sign-in, mail and policies still need migration. Render terms body could not be verified through the retrieved page and remains a procurement gate. [Backups](https://supabase.com/docs/guides/platform/backups), [Supabase terms](https://supabase.com/terms), [Render terms](https://render.com/terms).

## Reuse of the local form

The current CE-FORM-137 v1.3 is Review. D-BUILD-137 authorises neutral local implementation; S139/S140 authorise their local corrections. None releases hosted client wording or a production architecture. D128/D134/D135 preserve planning/review and separate-use treatments; their scoped approvals do not approve unseen variants. BOOST's named meeting approval is not hosted master approval.

| Existing part | Reuse recommendation | Hosted work required |
| --- | --- | --- |
| model.py and full-questions.json | Candidate business-first questions, identifiers, unknown states, reuse/branching and validation concepts | Exact-version wording review; reduce first-release burden; recreate configuration or adapt server validation; retain original mappings |
| People/tools/materials/workflows/tasks/contributors/checks/handovers/connections | Reuse meaning and structure; maintain explicit relationships and gaps | Capture a simpler first-release workflow; CE can structure/verify it during review; do not infer edges from display order |
| server.py Store, revisions, conflicts and separate staff returns | Reuse version-check and separate-return principles/test cases | Replace single-computer record model, in-memory sessions and local bearer keys with verified identities, business memberships, durable transactions and scoped permissions |
| Policy bundle and acceptance fingerprint | Reuse exact-version receipt concept and separate uses | Rewrite computer-only storage/link statements to match chosen service; approve actual provider/retention details; enforce pre-collection gate |
| outputs.py, matching text and diagrams | Candidate pure rendering logic and consistency checks; source record/revision can support provenance | Verify font/runtime rights and packaging, safe rendering, selected-scope filtering and output versioning. Form-service data needs a reviewed mapping; no ready-made import assumed |
| Web interface | Reuse useful section order, typography hierarchy and mobile ideas; browser JavaScript is a stronger direct reuse candidate for Workers than the Python server | Test hosted sign-in, errors, saving, responsive accessibility; branded artwork/font redistribution still needs evidence |
| Existing tests and neutral example | Reuse cases for branches, permission changes, conflicts and export fidelity | Add independent browsers/users/businesses, malicious record IDs, session revocation, network failure, provider restore and real OS tests |
| Launchers/local databases/keys/answers | Preserve as local evidence and pending work | No client launcher, no upload of answers, no automatic migration, no public exposure of the existing server |

Local source inspection shows a single latest record per Store and no business-membership table, local administrator key creation and in-memory sessions. It does not establish a production access model. The current output module also relies on bundled local rendering/font locations. Source reuse reduces analysis effort, not the need to rebuild and test hosted controls. [Local authority](../../../02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/Background/APPROVALS.md), [current correction](../../../02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/revisions/CE-S140-GETTINGSTARTED-20261013-b9d4/REVIEW.md).

## Reports and downloads

Release one delivers an owner answer record, a plain-language business/workflow summary, unanswered/conflicting points, findings tied to evidence, and proposed next steps with value, effort, risks, dependencies, exclusions and required human decisions. Include workflows only where the recorded detail supports them. Keep discovery completion and recommendation acceptance separate.

Supply a readable PDF, diagram SVG/PDF/PNG with matching full text, and a structured answer export with stable question IDs, labels, original values, states, source version and review status. For a form-service route, spreadsheet export is documented; the neutral export-to-record mapping and any JSON conversion require preparation and checking within later authority. Do not present a spreadsheet download alone as complete recovery of policies, permissions and form configuration. Clarity Engine can assemble the first release package manually from permitted exports.

Each released package names business/project, preparation date, question/policy version, saved answer version, author/checker and unresolved limits. Restrict delivery to authorised recipients; staff receive only their scope if enabled. Print/download links must apply the same access checks as the form and must not create public permanent URLs. A later answer change marks affected outputs out of date. A diagram never grants permission to connect the systems it depicts.

## Cost and maintenance estimates

Brad will maintain/support the service and wants the lowest cash cost. The NZ$150/hour figures value work or illustrate outsourcing; they are not an approved contractor rate or an invoice for this assessment. AI-assisted development still consumes Brad's review time and any existing subscription/usage allowance. All NZD figures below are planning estimates, excluding GST. USD prices were checked on 13 October 2026. Conversion assumption: US$1 = NZ$1.70; add actual exchange/payment fees. For a cash allowance including 15% GST, multiply by 1.15 where applicable; supplier tax invoices and recoverability must be checked. Internal labour is valued at NZ$150/hour; a separate contractor quote may differ. No spend is authorised.

| Work | Hosted form service | Custom application |
| --- | --- | --- |
| Bounded feasibility stage | 12–20h; $1,800–3,000 | 16–24h; $2,400–3,600 if selected directly |
| First release, including its feasibility stage | 60–100h; $9,000–15,000 | 160–280h; $24,000–42,000 |
| Scope within total | Form/terms/access/version design, configuration, export/report mapping, failure/recovery checks, beginner trials, operations and handover | Design, managed sign-in/permissions/storage, UI/save/conflicts, outputs, migrations, tests, trials, operations and handover |
| Maintenance | 2–4h/month; $300–600 | 4–8h/month; $600–1,200 |
| Client support assumption | 0.5h per active business/month; $750 for 10 | Same initial allowance; actual pilot data may change it |
| Report/review preparation | 2–4h per completed discovery; $300–600, outside build/support | Same until automation demonstrably reduces work |
| Specialist review allowance | 8–16h; $1,200–2,400; obtain actual quote | 16–32h; $2,400–4,800; obtain actual quote |
| Build contingency | 20% of delivery estimate; $1,800–3,000 | 20%; $4,800–8,400 |

These are judgement estimates, not measured productivity or commitments. Vendor proof work becomes sunk cost if the custom fallback is needed. Allow additional mapping effort for large/changed question sets and re-estimate after feasibility.

For the recommended Cloudflare route, allow **16–24h** for neutral feasibility and **120–200h total** for a first release including that stage, without uploads, heavy hosted rendering or live co-editing. At the illustrative rate that is $2,400–3,600 and $18,000–30,000 respectively. These are uncertain work estimates, not minimum cash payments; Brad may do the work with his existing tools. Allow 3–6h/month maintenance plus the support/report time above. Use a further 20% delivery contingency and 16–32h specialist-review allowance if outsourced. Re-estimate after the neutral proof; no paid labour is commissioned here.

| Monthly supplier example | USD calculation | NZD before tax |
| --- | --- | ---: |
| Cloudflare free target | Workers Free + D1 Free + Access Free, within all applicable limits | $0.00 |
| Cloudflare small paid runtime fallback | Workers Paid minimum $5; D1/Access within included/free allowances | $8.50 |
| Cognito Business, 30 external guests assumed | $129 + $25 documented up-to-50 guest tier | $261.80 |
| Cognito Business, 100 external guests assumed | $129 + $50 documented up-to-100 tier | $304.30 |
| Custom baseline | Render Pro $25 + 0.5c-512mb service $7 + Supabase Pro $25 + Resend Pro $20 | $130.90 |
| Custom baseline with larger app process | Replace $7 service with $25 1c-2g service | $161.50 |
| Custom plus second paid test database/project | Add from $10/month; verify organisational/project billing | +$17.00 |
| Supabase point-in-time recovery option | From $100/month; confirm compute prerequisites and complete quote | +$170.00 minimum |

The current visible Cognito page shows Business guests and $129 monthly/$99 annual-equivalent. Extracted older content shows Team $49 with guests; guest billing documentation still names Team. Use Business monthly for planning and confirm new-account eligibility and guest allowance/tier treatment before purchase. Authenticated invitations can count toward active guests even before use; do not equate billing with submitted discoveries. [Pricing](https://www.cognitoforms.com/pricing), [guest billing](https://www.cognitoforms.com/support/542/guest-access/tracking-guests).

For custom hosting, paid web compute is separate from the Render workspace subscription. Supabase Pro includes the first project through its compute allowance; additional projects cost extra. Resend Pro is an allowance for reliable transactional email, not a need for 50,000 client messages. Use the $25 app process if renderer memory/load tests require it. The Render/Supabase example uses paid tiers; Cloudflare Free is a conditional first-release target only after the defined tests and capacity/recovery review. [Render prices](https://render.com/pricing), [compute names](https://render.com/docs/compute-plans), [Supabase prices](https://supabase.com/pricing), [Resend prices](https://resend.com/pricing).

For Cloudflare, incremental cash costs may remain zero only if the existing domain, protected independent recovery destination and manual monitoring are suitable and already available. Their ownership/control is unverified. Allow **NZ$0–50/month** provisionally for gaps, with exact quote/approval before spend. For the paid managed examples, the separate **NZ$20–50/month** allowance covers approved independent recovery storage, monitoring and domain costs; it is unquoted. Exclude existing email/AI licences, specialist review, first-release labour, support/reports, exchange fees and usage overages from the supplier-only totals. Recheck storage, email, guest and database usage before any higher-volume release. No AI token cost is needed in the proposed first release.

At 10 active businesses, Cloudflare platform fees target $0, or $8.50 for the smallest paid runtime, plus any approved domain/recovery costs. Brad's estimated monthly maintenance/support is 8–11h in total, valued at $1,200–1,650; report preparation is additional. Zero platform fees do not mean zero work. Before completed-discovery report work, the paid hosted-form example is about **$1,332–1,662/month** including maintenance, support and the $20–50 allowance. The custom baseline is about **$1,501–2,131/month**. Cash equivalents at 15% are about $1,532–1,911 and $1,726–2,451 respectively, if GST applies to the whole amount. These totals value time as a cost even when Brad supplies it himself. After feasibility, replace assumptions with real support demand and quotes.

Sites incremental hosting/usage cost, existing account entitlement and limits were not established; no zero-cost or fixed NZD price is asserted. Expect custom-like access/recovery/application work. Microsoft Forms might have no extra licence cost within an owned plan, but this entitlement is unverified and a low licence price does not resolve the requirement gaps.

## Staged delivery and gates

| Stage | Deliverable and check | Authority required before it starts |
| --- | --- | --- |
| A. Scope review | Brad resolves assumptions, acceptable manual work, budget, data/region, retention and accountable support. Record exact scope acceptance | Current task permits this assessment only |
| B. Neutral Cloudflare feasibility | Two invented businesses, owner/staff identities, minimum private interface; prove Access identity and bypass protection, D1 save/conflicts, revocation, policy/export and isolated recovery within free limits; record exact account/user allowance | Separate permission to build the bounded proof, use/create named accounts, configure the selected hostname/access and send named test invitations; target provider spend $0; any paid step requires explicit authority; no client data |
| C. First release preparation | Chosen architecture/configuration, approved question/terms versions, reports/export mapping, operations and fallback; full acceptance cases below | Separate implementation scope, dependency/configuration and procurement authority; preserve local originals |
| D. Readiness and limited client pilot | Specialist review, actual control evidence, two beginner participants, Windows/Mac/device tests, incident/restore exercise; one named business with minimum data | Explicit owner/client data authority and launch decision, approved destinations/readers/policies; no automatic release after test completion |
| E. Broader operation | Review pilot usability/support/cost evidence; agree limits and maintenance; expand only passed scope | Brad accepts pilot evidence and explicitly authorises broader use |

Do not create an account or run stage B during this scoping task. Use independent human review for security/privacy findings. Before first client collection, demonstrate the real configuration, not just neutral documentation. A failed required control holds affected use; a narrower scope needs an explicit new decision.

## Measurable release acceptance checks

These are proposed tests, not completed results. Record OS/browser versions, test data, expected/actual results, evidence and unresolved limits. A provider preview or Mac browser emulating Windows does not count as a Windows test.

| ID | Do this | Expected result |
| --- | --- | --- |
| A01 Windows and Mac | Complete, save, close/reopen and submit on actual Windows 11 Edge/Chrome and supported macOS Safari/Chrome | All four combinations pass; no commands/installations, no dependence on Brad's computer; identifiers, text and states match |
| A02 Device change | Save on Windows, return on Mac using the same authorised identity | Exact saved answers/version and next section restored; signed-out browser shows no answers |
| A03 Separation | Create businesses A/B and staff A1/A2. Attempt record-ID/link changes and direct requests for answers, assignments, history, policies, exports and diagrams across every role, including alternate Worker/preview hostnames and forged/wrong-application/expired identity assertions | Zero unauthorised read/write, including private fields in responses/downloads; no other-business names leaked |
| A04 Staff scope | Share three permitted background fields and five questions with A1; keep sensitive owner fields and A2 answers outside scope | Only those items arrive in page/server responses and exports. Staff edits never replace owner answers; owner/reviewer sees attributed return |
| A05 Invitation and recovery | Forward invitation, use wrong email, expire/reuse code, request many codes, remove access with a session open, recover lost mailbox via agreed independent check | Forwarded/wrong access blocked; expiry/reuse/rate-limit handling clear; revocation effective on next request within 60 seconds; recovery logged, old access removed |
| A06 Acceptance | Try navigation, direct save, partial capture and output requests before acceptance, after No and after a material policy change | No discovery answers collected before valid acceptance; precise identity/time/text/version receipt; old receipts retained; fresh acceptance required for affected use |
| A07 Save reliability | Save 20 successive revisions, reopen each final result; interrupt network before request and after server acceptance; retry ambiguous save | Every acknowledged save survives restart and device return; Unsaved remains visible until acknowledgement; retry produces no duplicate submission |
| A08 Competing edits | Two tabs open revision 1; each changes overlapping and different answers; save in alternating order five times | No silent overwrite. Current and incoming values retained or second writer blocked with a safe retry. User can reconcile without losing either change |
| A09 Questions and changes | Exercise every branch, unknown/not applicable, reused answers and an underway older question set after a new release | No erased values, duplicate business facts or forced guesses; correct original question labels/version remain recoverable; meaning change requires explicit migration |
| A10 Outputs | Prepare package from a saved snapshot, compare every answer/relationship to report/text/diagram, then change an answer | IDs/counts/labels/values and all supplied relationships match; unknown paths remain gaps; old package is visibly out of date; no permission inferred |
| A11 Accessibility | Keyboard-only completion; NVDA with Windows and VoiceOver with Safari; 200% zoom and narrow 390px, tablet 768px, desktop 1440px views | Logical focus/labels/errors, announced save status, usable dialogs, readable contrast; no horizontal question scrolling. Review against WCAG 2.2 AA and report exceptions |
| A12 Beginner trial | Two people unfamiliar with AI independently complete core sections and one workflow on their own devices | Each explains purpose/result/privacy/permission limits, saves/returns without coaching and identifies support; record time/confusion and fix task-blocking issues |
| A13 Backup and exit | Restore invented answers, history, grants, policies/receipts and form definitions into an isolated environment; simulate provider unavailability; import/read structured exports | Within agreed 24h loss/one-business-day recovery targets; all expected records/versions/permissions verified; export usable independently; no reliance on one administrator |
| A14 Deletion and stale copies | Run an authorised synthetic disposal exercise including returns, conflict records, outputs, logs, independent/provider backups; restore an older backup | Live access/records removed as agreed; recoverable-copy dates/holds recorded; deletion register reapplied before service reopens; no immediate all-copy deletion claim |
| A15 Operations and load | Five simultaneous users save/report; fail mail, renderer, database and backup; exercise free CPU/request/row/storage/user limits, incident escalation and maintainer absence | No cross-record leak or false success; ordinary saves meet proposed 95th-percentile 3s target on measured NZ connection; quota failures preserve unsaved work without automatic paid upgrade; queued/failing outputs clear; named cover can continue safely |

[WCAG 2.2](https://www.w3.org/TR/WCAG22/) is the proposed accessibility benchmark. No certification or completed participant/device trial follows from this written scope.

## Decisions before implementation and client use

Brad first reviews this scope using the confirmed lowest-cash preference, 10-business/five-simultaneous-user/ordinary-information scenario and Brad-owned support. Resolve acceptable manual work, availability cover, domain/account capacity and provider/location/recovery choices. Then record whether to authorise the named neutral provider exercise, its exact accounts, spend cap, test recipients and outputs. Acceptance of this document alone does not authorise it.

Before implementation: choose delivery route and precise release scope; confirm terms/commercial use and procurement costs; select maintainer/account ownership and backup destination; approve question/permission/handling version changes; authorise specific tools/framework/configuration work and bounded test access.

Before client use: approve actual data categories, readers, countries/providers, retention/disposal/recovery and support arrangements; obtain security/privacy review and successful test evidence; secure named client authority; approve the exact release. Keep master wording adoption, existing local form review, provider evaluation, client collection, publication and business-system changes as separate recorded decisions.

One next task: Brad reviews the Cloudflare-first recommendation and scope, resolves remaining account/domain/handling/recovery choices and records the specific next authority. Pending questions do not invalidate the completed research, but dependent implementation remains held.

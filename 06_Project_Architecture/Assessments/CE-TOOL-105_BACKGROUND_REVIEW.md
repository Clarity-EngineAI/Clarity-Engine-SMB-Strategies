# Clarity Engine tool assessment: background record

- Asset: CE-TOOL-105, version 1.0, Review. Date: 12 October 2026, Pacific/Auckland.
- Purpose/location: reusable small NZ business tool scope and costs, under `06_Project_Architecture/Assessments/`.
- Authority: current explicit user request for research/assessment only. D116 records this authority, not approval of recommendations. Master/pilot acceptance STATUS: NOT CONFIRMED.
- Inputs: current request; AGENTS.md; NEXT_SESSION; manifest v2.03 and context v1.04 at startup; earlier CE-UI-103 evidence as source routing only; freshly checked official documentation below.
- Deliverable: `CE-TOOL-105_SCOPE_REVIEW.md`, concise assessment. This background holds provenance, assumptions and checks outside reader-facing copy.

## Recommendation and boundaries

One reusable codebase with optional debtor-reminder and enquiry-reply modules, separate client configuration and separately enforced access. Pilot one host and one email route. ChatGPT Work versus Claude is chosen from the client's actual subscriptions, mailbox type and verified tool actions, not a blanket provider ranking. Do not build a separate staff website before evidence shows a need for independent navigation, roles or workflow control. Hosted MCP service remains necessary for the custom panel; inside-chat delivery does not eliminate software operations.

Proposed platform route: versioned plugin/connector instructions plus MCP Apps panel. The host AI coordinates the client's native data/email tools; the panel cannot assume direct access to another connector's credentials or tools. Selection and explicit user decision must survive that coordination. Saved identifiers, recipients and exact content must be checked against the mailbox before rendering successful results. A text description or downloaded email file is not an actual mailbox draft. If native coordination cannot reliably achieve this, estimate a separate directly authorised email adapter before committing to delivery. No claim that the MCP standard automatically supplies cross-connector transactions, shared login, permanent data storage or identical behaviour in different hosts.

Recommended initial separation: one managed hosting account, client-specific service identity, configuration and storage namespace with server-enforced access checks, not a client ID trusted from chat or the browser. Shared tested code; separate records and secrets, no shared customer knowledge store. Store only configuration, necessary job/draft IDs and short retention-limited activity records; mailbox/accounting systems retain source records. Backups, restore checks, encryption, privacy handling, overseas processing and retention need an agreed service plan. Keep each client's deployment on an explicit version; stage changes and preserve rollback. Offboarding revokes native/custom access and service tokens, disables deployment, exports agreed records and handles all retained copies under the agreed retention policy. Removing a plugin alone is not full offboarding.

Configuration includes `{{business.name}}`, `{{business.owner_name}}`, `{{business.systems}}`, enabled modules, approved users/mailbox, business wording, source locations, payment terms and escalation rules. Confirm GST registration and source tax treatment; debtor reminders reuse the amount due and currency, without adding GST again. Calculate overdue days from the due date against local calendar dates in Pacific/Auckland. Source refresh time must be visible. Exclude paid/voided/disputed invoices and respect credit notes, part-payments and agreed payment arrangements. Enquiry replies use approved service information; do not invent prices, availability, quotes, booking commitments or customer consent. Other modules are later candidates, not included scope.

## Checked official evidence, 12 October 2026

| Source | Documented support and limit |
|---|---|
| [OpenAI UI](https://developers.openai.com/plugins/build/chatgpt-ui) and [quickstart](https://developers.openai.com/plugins/quickstart) | MCP tools can return a sandboxed interactive UI. Work can invoke an installed plugin with @. UI and source tools are separate; CE must implement workflow correctness and business state. |
| [Claude interactive connectors](https://support.claude.com/en/articles/13454812-use-interactive-connectors-in-claude) | Interactive cards/fullscreen, checkboxes and actions; MCP Apps shared standard. Documented on web/desktop/mobile. Own connector requirements apply. No actual client account or rendering test. |
| [OpenAI email workflow](https://learn.chatgpt.com/use-cases/manage-your-inbox) | Gmail creates reply drafts; Outlook drafts using connected mailbox; starter workflow explicitly offers saving a reply as a draft. New outbound debtor draft, native IDs, Drafts folder links and chosen account need a specific tool/account check. |
| [Claude Google Workspace](https://support.claude.com/en/articles/10166901-use-google-workspace-connectors) | Gmail drafts and listing saved drafts, plus read/send functionality; Drive search/read/save has its own capabilities. Exact end-to-end save/readback/link sequence is untested. |
| [Claude Microsoft security guide](https://support.claude.com/en/articles/12684923-microsoft-365-connector-security-guide) | Named create/reply/update draft tools require Mail.ReadWrite. Sending has separate tools/permission. Admin consent and business Entra tenant required; shared mailboxes remain read-only. Do not infer shared write access from personal-mailbox write support. |
| [Graph create message](https://learn.microsoft.com/en-us/graph/api/user-post-messages?view=graph-rest-1.0) | A direct software request can create a mailbox draft using Mail.ReadWrite; sending is a separate operation. This proves a possible adapter, not that a client has authorised it. |
| [Gmail create draft](https://developers.google.com/workspace/gmail/api/reference/rest/v1/users.drafts/create) and [scopes](https://developers.google.com/workspace/gmail/api/auth/scopes) | Draft creation returns a draft object. gmail.compose also permits sending; it is not a provider-level draft-only permission. Restricted-scope verification/security assessment may apply to hosted processing. Keep send tools unavailable in the proposed pilot and test permissions; assessment cost not priced. |
| [Xero official MCP repository](https://github.com/XeroAPI/xero-mcp-server) | Lists invoices, payments, contacts and aged receivables by contact. Available commands/scopes do not prove complete or current debtor data in a client's actual connector. Xero has no authority over email drafts. Default broad write/payroll scopes are unsuitable for a read-only debtors pilot. |
| [Xero invoice filtering](https://developer.xero.com/documentation/api/accounting/requests-and-responses/) | Official example uses AmountDue and DueDate. Match invoice/contact IDs, outstanding amounts, status/currency, credits and payment freshness; no reliance on an AI-calculated balance. Direct invoices documentation returned no useful content in the web tool. |
| [Privacy Commissioner](https://www.privacy.org.nz/resources-and-learning/knowledge-base/view/219/) | Overseas handling requires checking applicable safeguards. Processing by an agent on the business's behalf is distinguished from disclosure; this assessment does not give legal clearance. |

## Prices and planning arithmetic

All planning figures NZD excluding GST. Conversion assumptions, not current market quotes: USD 1 = NZD 1.70; AUD 1 = NZD 1.10. Foreign supplier tax/FX fees and actual NZ checkout totals need checking. Labour ranges use 100/hour low and 160/hour high, not a quoted rate or proposed client selling price. Skilled delivery hours, not a beginner's learning schedule or guaranteed elapsed delivery time.

Official anchors:
- [ChatGPT Business](https://learn.chatgpt.com/docs/pricing): 20/user/month annual or 25 monthly, two-user minimum; Work included and shares usage. Converted two seats 68/85 monthly. Annual commitment equivalent is not monthly cancellable billing. Confirm regional checkout and custom-plugin entitlement. Extra purchased credits or separate API use are not assumed free.
- [Claude Team](https://support.claude.com/en/articles/9266767-what-is-the-team-plan): US customer prices excluding tax, 20/user/month annual or 25 monthly, two seats minimum. Same conversion. Account limits and regional tax differ. API credit eligibility is not needed for this host-based design and is not counted as guaranteed cost savings.
- [Microsoft Business Basic](https://www.microsoft.com/en-nz/microsoft-365/business/microsoft-365-plans-and-pricing): 11.30/user/month paid yearly, tax excluded, includes email/OneDrive. Old cached compare-page price 9.70 is not used.
- [Google NZ Workspace](https://workspace.google.com/intl/en_nz/): Starter 10.50/user/month annual commitment or 12.60 flexible, NZD. Tax handling not established in retrieved passage; verify checkout. Direct /pricing URL unavailable, NZ homepage and read-only HTTP text retrieval succeeded. Existing email/file subscription may suffice; no duplicate subscription assumed.
- [Xero NZ canonical pricing](https://www.xero.com/nz/pricing-plans/): Ignite 37, Grow 89/month excluding GST. Update page redirected to current pricing. Older cached 35/83 and temporary promotions excluded. Existing suitable subscription retained; no Xero upgrade inferred solely for reminders.
- [Xero developer pricing](https://developer.xero.com/pricing): Starter five connections, no fee; Core 50 connections A$35/month tax exclusive, 10 GB monthly egress, A$2.40/GB overage. Ten organisations on one app: NZD 38.50/month before overages. Client Xero subscriptions remain separate. Confirm applicable developer/AI terms and distribution before implementation; no blanket commercial permission claimed.
- [Cloudflare Workers](https://developers.cloudflare.com/workers/platform/pricing/): example low-cost managed hosting, paid minimum US$5/month, metered usage/storage. Not a full service quote or selected provider. CE estimate deliberately includes more allowance for hosting, storage, backups and monitoring.

| Delivery-cost estimate | Low | High |
|---|---:|---:|
| Pilot reusable implementation, 60–100h | 6,000 | 16,000 |
| Later production core cumulative, 160–300h | 16,000 | 48,000 |
| Setup each client, 8–16h | 800 | 2,560 |
| Shared maintenance monthly, 4–8h | 400 | 1,280 |
| Per-client support monthly, 1–2h | 100 | 320 |
| Shared infrastructure monthly | 50 | 150 |
| Per-client storage/usage infrastructure monthly | 5 | 20 |

Pilot core allowance: workflow/security design 8–12h; panel/service 20–32h; native mail coordination and result handling 12–20h; verification, failure cases, training and handover 20–36h. Total 60–100h. Production total 160–300h includes pilot learning, one maintained platform/email path, one read-only Xero path if suitable, client configuration/isolation, release/recovery, focused security review and documentation. Additional host/email/accounting integrations, bespoke business logic, formal external audit and provider verification/assessment are excluded and unquoted. Native actions must pass early capability tests before estimates are relied on.

Setup includes discovery/authority, configuration and permitted access, acceptance checks and staff handover; no assumed entitlement to change accounts. Shared maintenance includes provider/API changes, patches, regression checks, release and recovery work. Client support includes reconnections, access/staff changes, wording/configuration and incidents within the allowance. Not a 24/7 support promise. Large incidents or service commitments need a separate quote.

Scenario totals, excluding client subscriptions, extra usage and unquoted gates:
- One-client pilot upfront: 6,800–18,560. CE ongoing: labour 500–1,600 + infrastructure 55–170 + CE two test seats 68–85 = 623–1,855/month. Pilot uses a current approved debtor export, no direct Xero app fee.
- Ten clients cumulative upfront: 16,000–48,000 + setup 8,000–25,600 = 24,000–73,600. This does not add pilot core a second time.
- Ten clients CE ongoing: shared labour 400–1,280 + client labour 1,000–3,200 + infrastructure 100–350 + test seats 68–85 + optional one-app Xero Core 38.50 = 1,606.50–4,953.50/month. Without direct Xero access subtract 38.50. No per-client Xero developer fee assumed for this one-app scenario.
- Two client AI seats each: pilot 68–85/month; ten clients 680–850/month combined. Existing email/file/accounting bills continue, only required upgrades are incremental. Illustrative Microsoft + Xero Grow business: AI 68–85 + two Microsoft seats 22.60 + Xero 89 = 179.60–196.60/month, before extra usage/tax and any CE service selling price. At ten such clients 1,796–1,966/month.
- API/additional credit usage cannot be priced credibly until model, workload and actual host limits are known. Measure per completed job in the pilot; no arbitrary unlimited-use allowance. Selling prices require chosen margin, tax treatment, support scope and measured utilisation. None proposed here.

## Proposed pilot gates, not work performed

First choose business/owner, people and current AI experience, subscriptions, approved mailbox/source and information to protect. Owner/IT review permission scope and handling. Then, only with explicit later authority:
1. Inspect actual installed tool actions. Read a sample; create one approved test mailbox draft; read back ID, recipient, content and correct mailbox; reopen it in the email application. Native reply-draft support does not prove outbound draft support. No sending.
2. One business, one host, one mailbox, current owner-approved debtor export; ten reminder cases and ten enquiry cases. Use controlled sample data first, then specifically authorised limited real records if approved.
3. Refresh old chat; test part-payment/credit/dispute, wrong/missing recipient, source refresh, partial failures, expired access, repeated clicks and timeout recovery. Reconcile unknown outcomes before retrying to avoid duplicate drafts. Test negative access using a separate sample client identity, plus revocation and retained-data removal.
4. Proposed acceptance: every selected recipient and monetary field correct; no sends, unauthorised writes or cross-client leaks; every successful draft found; safe handling of all failed/unknown results. Measure staff completion time against manual work, material corrections and support effort. Agree commercial threshold before continuing; time saving alone is insufficient if support cost outweighs it.

No implementation, install, account inspection/connection, settings change, expenditure, publication, participant trial or rendered-interface test occurred. Documentation supports component capabilities, not a guaranteed end-to-end service. Earlier foundation, BOOST, API, portal and master gates are preserved. The earlier broad CE-UI-103 preparation-pilot recommendation remains its own record; this task adds narrower actual-mailbox-draft feasibility/cost scope for review and does not authorise either pilot.

## Checks and next task

Source/claim and price-date checks, estimate arithmetic, word count, source-vs-assumption separation, beginner read-through, NZ wording and saved-path readback completed. Initial combined startup/tool outputs were truncated; relevant startup routing, decisions D112–D115, task/open-question rows and close-out protocol recovered with targeted reads. No unavailable content used as evidence. No relevant memory evidence found or used. No agents spawned. Local research/governance records only; no Git commit/push or backup claim.

Next single task: Brad reviews CE-TOOL-105 scope, assumptions, costs and proposed pilot conditions. Acceptance and any permission to run tests are separate decisions. No blocker to review; exact client/account/native coordination, commercial and verification requirements remain pre-implementation uncertainties.

Recommended next-session model: gpt-6.1-sol.
Reasoning level: high.
Reason: Review capability and cost assumptions before authorising any connected pilot.

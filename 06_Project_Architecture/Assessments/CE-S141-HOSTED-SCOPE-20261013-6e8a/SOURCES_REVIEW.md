# Clarity Engine hosted discovery source record

Internal record. CE-HOSTED-141-SOURCES v1.0 Review. Checked 13 October 2026, Pacific/Auckland. These public sources establish documented capabilities and contract statements, not the configuration of any Clarity Engine account. No provider account was created or tested. Only short paraphrases are retained here.

## Cloudflare

Brad's same-session lowest-cost request made this the recommended feasibility route. It remains a purpose-built application requiring separate implementation authority.

| Source | Checked support and limit |
| --- | --- |
| [Plans](https://www.cloudflare.com/plans/) | Access Free lists 50 users, community support and up to 24h standard logs; pay-as-you-go US$7/user/month. Count all account users and confirm current eligibility |
| [Workers pricing](https://developers.cloudflare.com/workers/platform/pricing/) | Free 100,000 requests/day, 10ms CPU/request. Paid minimum US$5/account/month plus applicable overages. Static assets and dynamic requests have distinct pricing |
| [D1 pricing](https://developers.cloudflare.com/d1/platform/pricing/) | Free 5m rows read/day, 100,000 rows written/day, 5GB account storage; a free quota is not a reliability guarantee |
| [D1 limits](https://developers.cloudflare.com/d1/platform/limits/) | Free database 500MB, ten databases/account, seven-day Time Travel; Paid recovery history 30 days. Data/row/query limits affect design |
| [Email PIN login](https://developers.cloudflare.com/cloudflare-one/integrations/identity-providers/one-time-pin/) | Allowed emails receive a PIN expiring after ten minutes; clients need email/browser, not a Cloudflare administrator account |
| [Token validation](https://developers.cloudflare.com/cloudflare-one/access-controls/applications/http-apps/authorization-cookie/validating-json/) | Validate signed Access assertions; application must enforce business/record permission independently |
| [Session management](https://developers.cloudflare.com/cloudflare-one/access-controls/access-settings/session-management/) | Removing/revoking sessions is distinct from disabling future authentication. Application membership checks required for immediate record removal |
| [D1 security](https://developers.cloudflare.com/d1/reference/data-security/) | Provider states automatic stored-object encryption and encrypted network transport; provider-managed keys, not end-to-end encryption |
| [D1 data location](https://developers.cloudflare.com/d1/configuration/data-location/) | Oceania hint is not a guarantee. Jurisdictions listed EU, US and FedRAMP. Worker processing can occur elsewhere; no NZ/Australia-only claim |
| [Time Travel](https://developers.cloudflare.com/d1/reference/time-travel/) | Free/Paid recovery history; no current clone/fork via Time Travel. Isolated recovery uses a separate export/import exercise |
| [Import/export](https://developers.cloudflare.com/d1/best-practices/import-export-data/) | Database export/import supports portability; full application configuration/access/deletion recovery still requires design/testing |
| [Self-serve agreement](https://www.cloudflare.com/terms/) | Customer rights/responsibility, operational network processing and Free Services limitations; no free-service uptime/recovery promise inferred |
| [Developer terms](https://www.cloudflare.com/service-specific-terms-developer-platform/) | Applies to Workers/Pages/D1; provider can limit excessive loads. Does not approve CE's application controls |
| [Processing addendum](https://www.cloudflare.com/cloudflare-customer-dpa/) | Processing contract available; actual account acceptance, subprocessor scope, retention and client disclosure require review |

The separate zero-trust pricing URL yielded incomplete plan tables, while the main official plans page exposed the 50-user and US$7 details. An older D1 data-location URL failed; the current configuration route succeeded. A guessed older Cloudflare One plans documentation route was inaccessible. No third-party pricing claim is used to resolve those gaps.

## Cognito Forms

| Source | Checked support and limit |
| --- | --- |
| [Pricing](https://www.cognitoforms.com/pricing) | Browser-visible monthly selection: Pro US$24, Team US$62, Business US$129, Enterprise US$199. Business displays five guests, ten users, folder permissions and one-year audit history. Annual-equivalent Business US$99. Raw extraction also includes older Team US$49/guest content. Use visible Business price; confirm applicable plan before procurement |
| [Guest billing](https://www.cognitoforms.com/support/542/guest-access/tracking-guests) | Five included guests attributed to Team in this article, conflicting with visible new pricing. Additional documented tiers: up to 50 US$25; up to 100 US$50. Shared authenticated invitations can count before use; tier escalation is automatic. New Business treatment needs confirmation |
| [Authenticated guest links](https://www.cognitoforms.com/support/534/guest-access/adding-guests/sharing-authenticated-links) | Guests verify email by one-time code. Guest workflow access is Public role only. Does not prove complete staff isolation, revocation or conflicting-save behaviour |
| [Roles](https://www.cognitoforms.com/support/413/workflow/roles) | Public/Internal/Other roles support conditional field/action behaviour; maximum 20 roles. Role availability is not proof that external guests can occupy every role |
| [Authenticated forms](https://www.cognitoforms.com/support/432/workflow/authenticated-forms) | Authentication for public/save links; embedded authentication is limited. Older organisation workflow-sharing description differs from guest article; pre-created-entry guest route must be tested |
| [Save and Resume](https://www.cognitoforms.com/support/22/building-forms/save-resume) | Explicit saved incomplete entries; expiry choices include up to 28 days or no expiry until status changes. Resume is Public role. No documented guarantee for the required competing-tab case |
| [Guest access FAQ](https://www.cognitoforms.com/support/faq/tags/guest-access) | Removing a guest/list membership alone can leave access through authenticated links/Public views. Remove all access paths and test open sessions |
| [Bulk actions](https://www.cognitoforms.com/product/bulk-actions) | Entry export to XLSX documented. Does not establish complete recovery of form definitions, history, grants and acceptance text |
| [Encryption](https://www.cognitoforms.com/support/75/entries/encrypting-entries) | Provider states stored-data encryption and HTTPS. CE configuration, exports and endpoint protection remain separate |
| [Privacy policy](https://www.cognitoforms.com/legal/privacy) | US storage/processing, provider/third-party handling and deleted-data backups up to 30 days. Policy alone is not a client-specific contract or control audit |
| [Terms](https://www.cognitoforms.com/legal/terms) | Customer retains forms/entries; subscription renewal, plan limits, support/abuse review and collection responsibilities. Commercial/reseller wording needs confirmation for CE's intended arrangement; no entitlement inferred |

Price resolution observation: the actual browser showed Annual selected with Business 99 and Monthly 129; switching only the public pricing radio button displayed 129. No sign-in, trial, subscription or payment action. Pricing initially timed out through web retrieval, then succeeded. The browser-visible evidence resolves the displayed price, not which terms will apply to a future account.

## Custom service example

| Source | Checked support and limit |
| --- | --- |
| [Render pricing](https://render.com/pricing) | Pro workspace US$25/month plus compute. Small web compute US$7; 1 CPU/2GB US$25. Usage and extra services billed separately |
| [Render compute plans](https://render.com/docs/compute-plans) | Current names 0.5c-512mb and 1c-2g; legacy Starter/Standard names still map to them |
| [Render regions](https://render.com/docs/regions) | Singapore listed; no Australian/NZ region listed. No change-in-place of a service region; migration needed |
| [Render terms](https://render.com/terms) | Retrieved page contained heading/navigation but no substantive legal text. Alternate official documentation route failed. Terms, DPA, subprocessors and support contract remain unverified procurement gates |
| [Supabase pricing](https://supabase.com/pricing) | Pro from US$25, first project/compute allowance; additional projects from US$10. Daily backups seven days. Point-in-time recovery from US$100/month with other prerequisites to quote |
| [Supabase regions](https://supabase.com/docs/guides/platform/regions) | Sydney and Singapore available; actual chosen project and ancillary processing must be checked |
| [Supabase row-level security](https://supabase.com/docs/guides/database/postgres/row-level-security) | Database grants/policies can restrict rows. Service privileges can bypass rules. Views and private fields require additional care |
| [Supabase security](https://supabase.com/security) | Provider states stored/network encryption and regional primary database/Auth/Storage. Customer application permissions remain its responsibility |
| [Supabase backups](https://supabase.com/docs/guides/platform/backups) | Paid daily database recovery; stored file objects excluded. Separate independent coverage and restore testing required |
| [Supabase email delivery](https://supabase.com/docs/guides/auth/auth-smtp) | Built-in email is restricted and not intended for production; custom email delivery required |
| [Supabase terms](https://supabase.com/terms) | Customer responsibility for proper configuration, protection and backup; data ownership/export clauses and incorporated DPA. Specialist contract review outstanding |
| [Resend pricing](https://resend.com/pricing) | Transactional Pro US$20/month/50,000 emails; Free 3,000/month with 100/day limit. Pricing evidence does not clear email retention/location/contracts |

## Existing tool families

| Source | Checked support and limit |
| --- | --- |
| [OpenAI Sites](https://learn.chatgpt.com/docs/sites) | Public beta; eligible plans and usage limits. Private external invitations/sign-in when available. Server-side authorisation still needed; editors can read live data. No residency support at launch. Independent application recovery/pricing not established for this use |
| [Microsoft Forms respondent restrictions](https://support.microsoft.com/en-us/forms/choose-who-can-fill-out-a-form-or-quiz) | Anyone versus organisational/specific organisational respondent modes. Does not establish external per-client record permissions |
| [Microsoft collaboration](https://support.microsoft.com/en-us/forms/share-a-form-or-quiz-to-collaborate) | Co-authors can edit questions and response data. Too broad for respondent staff scope |

Existing CE-UI-103 and CE-TOOL-105 assessments were read for project context only. Their older prices/features are not substituted for the current sources above. Sites hosting/policy entitlement and Forms paid entitlement in Brad's accounts remain unknown.

## Privacy and accessibility

| Source | Checked support and limit |
| --- | --- |
| [NZ retention principle](https://www.privacy.org.nz/privacy-principles/9/) | Keep personal information only as long as needed for a lawful purpose; no automatic validation of CE's chosen number of days |
| [Overseas handling](https://www.privacy.org.nz/resources-and-learning/knowledge-base/view/219/) | Distinguishes overseas disclosure safeguards from a provider acting on behalf of the agency; apply to actual terms/uses |
| [Breach timing guidance](https://www.privacy.org.nz/tuhono-connect/statements-media-releases/how-long-is-72-hours/) | Serious/notifiable breach notification as soon as practicable; 72 hours is the Commissioner's guideline, not a reason to wait |
| [WCAG 2.2](https://www.w3.org/TR/WCAG22/) | Accessibility test benchmark; no conformance claim from this written assessment |

## Local evidence read

- AGENTS.md; latest S140 part of NEXT_SESSION; manifest header/current routes and relevant D112/D113/D128/D134/D135/D-BUILD-137/S139/S140 decisions; PROJECT_CONTEXT startup routes and STARTUP_READING_GUIDE.
- CE-130_ROUTINE_SAVING_POLICY and relevant SAVING_STATUS exclusions; CE-136 opportunity register.
- Local form README, Background/APPROVALS, latest S139/S140 review/checkpoint/prompt; model.py, full-questions.json, server.py, policies.py, outputs.py and web source inventory for reuse/preservation. Runtime answers/keys were not opened.
- CE-004_SECURITY_BASELINE relevant S01–S10, gates and stop/re-entry; CE-005_CLIENT_PRIVACY_DRAFT and relevant CE-005_DISCOVERY_HANDLING_DRAFT retention/permission/use records.
- Architecture assessments CE-UI-103 and CE-TOOL-105 relevant delivery routes, with historical feature/cost limits retained.

The root-level PROJECT_MANIFEST.md and PROJECT_CONTEXT.md paths do not exist. Authoritative files are under 00_Governance and 04_Memory_and_Knowledge respectively. Initial broad NEXT_SESSION, combined reads and some security/architecture reads were truncated. The latest pointer, relevant source sections, approval entries and handovers were then read in bounded sections. No claim to have reviewed every preserved historical route or the entire library. No relevant memory registry entry was found or relied on.

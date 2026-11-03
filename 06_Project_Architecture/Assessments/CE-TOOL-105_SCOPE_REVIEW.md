# Clarity Engine reusable business tool

**Pilot-first.** Use a custom panel inside the client’s existing AI platform, backed by a small hosted service. MCP Apps, a shared format for interactive tools, is documented in [ChatGPT](https://developers.openai.com/plugins/build/chatgpt-ui) and [Claude](https://support.claude.com/en/articles/13454812-use-interactive-connectors-in-claude). This avoids a separate staff application, but platform permissions, limits and changes remain dependencies. Cross-platform behaviour is untested.

Staff select Clarity Engine in a new chat, or reopen its previous chat. The panel shows customers, balances, days overdue and checkboxes, or enquiries needing replies. “Prepare emails” saves mailbox drafts. Show success only after receiving draft identifiers and checking saved content. “Open email drafts” opens the correct mailbox’s Drafts folder; individual draft links need testing. Staff edit and send there. Reopening must refresh business data.

| Part | Platform supplies | Clarity Engine supplies/reuses |
|---|---|---|
| Core | Chat, AI, panel container | Panel, workflow rules, result checks, duplicate prevention, activity history |
| Modules | Available connection actions | Debtors: current balances, payment/dispute exclusions. Enquiries: approved answers, missing-detail checks, reply drafts |
| Client setup | User/admin access controls | Separate configuration, credentials and records; NZD, confirmed GST treatment, NZ dates, Pacific/Auckland daylight saving, business wording |
| Lifecycle | Connection/install controls | One versioned codebase; client-specific deployment/settings; staged updates, recovery, support; revoke access and remove retained data under agreed policy |

[ChatGPT email plugins](https://learn.chatgpt.com/use-cases/manage-your-inbox) document mailbox reply drafts. Claude documents [Gmail drafts](https://support.claude.com/en/articles/10166901-use-google-workspace-connectors) and [Outlook draft tools](https://support.claude.com/en/articles/12684923-microsoft-365-connector-security-guide), requiring write access; its shared Outlook mailboxes remain read-only. Drive/OneDrive access alone grants no mailbox rights. Existing logins cannot simply be reused by our hosted service. Test host coordination first; otherwise build a separately authorised mail connection. [Xero’s tools](https://github.com/XeroAPI/xero-mcp-server) list invoices and aged receivables, but each client’s connection, fields and permissions need checking.

All figures **NZD, excluding GST**. Planning assumptions: US$1 = NZ$1.70; A$1 = NZ$1.10, not live exchange quotes. Labour: **$100–160/hour**, delivery cost, not selling price. Ten-client development is cumulative, including pilot work; one platform/mail route assumed.

| Cost owner/item | One-client pilot | Ten clients |
|---|---:|---:|
| CE reusable development | 60–100h: $6,000–16,000 | 160–300h: $16,000–48,000 |
| CE setup, 8–16h/client | $800–2,560 | $8,000–25,600 |
| CE shared maintenance, 4–8h/month | $400–1,280/month | Same |
| CE client support, 1–2h/client/month | $100–320/month | $1,000–3,200/month |
| CE hosting/storage, estimate | $55–170/month | $100–350/month |
| Client AI subscription, two users/business | $68–85/month | $680–850/month |

[ChatGPT Business](https://learn.chatgpt.com/docs/pricing) and [Claude Team](https://support.claude.com/en/articles/9266767-what-is-the-team-plan): US$20/user/month annually or $25 monthly, minimum two users. Budget another $68–85/month for CE’s test workspace. Extra usage/API charges are unknown. Existing email/accounting subscriptions remain payable: examples [Microsoft Basic](https://www.microsoft.com/en-nz/microsoft-365/business/microsoft-365-plans-and-pricing) $11.30/user/month annually, [Xero Ignite/Grow](https://www.xero.com/nz/pricing-plans/) $37/$89 monthly. [Xero developer fees](https://developer.xero.com/pricing): $0 up to five connections; $38.50/month for ten within Core limits. Confirm supplier GST at checkout; Xero/Microsoft published prices exclude tax.

Smallest later-authorised pilot: one business, one platform/mailbox, current debtor export, ten reminders and ten enquiries, no sending. Test saved drafts, reopening, stale/part-paid invoices, duplicates, failed saves, cross-client access and revocation. Expand only with correct recipients/balances, no unintended sends/leaks, measurable time saved and acceptable support cost. Custom Gmail [verification/security assessment](https://developers.google.com/workspace/gmail/api/auth/scopes), commercial terms and extra integrations remain unpriced gates. Nothing built or connected.

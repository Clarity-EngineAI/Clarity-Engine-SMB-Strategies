# Clarity Engine website email handling

CE-WEB-EMAIL-001 | v0.1 | Review | 10 October 2026, Pacific/Auckland

Purpose: define enquiry, guide and newsletter handling before activation. Owner and approval authority: Brad Friis. Authority: current website review request. This is a proposed implementation brief, not an activated service or an approved privacy notice.

## Recommendation

Launch enquiries into the existing Clarity Engine business mailbox first. Keep the free guides readable and downloadable without an email. Add requested-guide delivery once the sending service and handling have been tested. Add business AI tips only for people who separately choose them.

This keeps the first release manageable and avoids paying for or maintaining an unnecessary customer database. The trade-off is fewer automated follow-ups at launch. The website already offers the actual Cal.com booking link.

An inbox receives enquiries. A website delivery service sends form messages and guide emails. A newsletter service manages subscriptions and unsubscribe requests. The same supplier may cover more than one role, but an existing Microsoft 365 or Google Workspace mailbox alone does not establish a working website form.

## Decisions still needed

| Decision | Current evidence | Recommended next action |
|---|---|---|
| Enquiry recipient and mailbox provider | Not supplied in the current task | Brad supplies the actual address and says whether Microsoft 365, Google Workspace or another provider hosts it |
| Sending service and website host | Not selected/verified | Check what the chosen host already supports; recommend the smallest suitable service after the recipient/host are known. Record cost, access and maintenance before configuration |
| Guide/tips choice | Optional separate checkbox is a local preview, not approved live handling | Send only the requested guide unless the person separately asks for tips; keep direct downloads |
| Sender address and domain | Not supplied/verified | Confirm an address Clarity Engine controls; verify the sending domain through the selected service before use |
| People with access | Not agreed | Name Brad and any necessary administrator; keep access limited |
| Retention and privacy contact | Not agreed | Agree the useful retention period, deletion process and contact, then replace the preview privacy notice with actual arrangements |
| Tips content and frequency | Four starter tips and monthly updates are a proposal only | Agree a realistic cadence and prepare the first content before offering an ongoing sequence |

Two focused questions were presented in chat: the receiving address/provider, and the preferred guide/tips approach. No answer is inferred from silence. No supplier account, domain setting, permission, purchase or live sending is authorised by this plan.

## Agreed-purpose handling to implement after decisions

### Enquiry

1. Person supplies name, work email, business, selected AI and a short message. Ask them to leave out passwords and client records.
2. Server checks required fields, length, email format and spam signals. Browser checks alone are insufficient.
3. Send from a verified Clarity Engine address to the agreed mailbox. Put the visitor's validated address in Reply-To, not From. Keep credentials on the server.
4. Confirm only the outcome the service actually reports. If delivery fails or is uncertain, say so and keep a clear route to the booking page. Do not invite repeated submissions that could create duplicates.
5. An enquiry never adds a person to marketing. Avoid storing another full copy unless needed and agreed. Apply the agreed retention period to mailbox messages and any provider logs.

### Requested guide

1. Accept email and one of the five allowed guide choices. Use the guide links controlled by Clarity Engine, not a visitor-supplied destination.
2. Send that guide only. Let the person read/download immediately, including when the email fails.
3. Treat repeated requests as guide requests, not new subscribers. Do not claim that acceptance by a delivery service proves inbox receipt or reading.

### Optional business AI tips

1. The choice starts unchecked and explains what will be sent.
2. Keep the guide request and newsletter consent separate. Record the consent wording/version and date without collecting unnecessary personal details.
3. Recommended: confirm the email address before sending the ongoing sequence. This is a quality recommendation, not a statement that every NZ newsletter must use this exact mechanism.
4. Include the actual sender and a working unsubscribe link. Preserve only the minimum suppression record needed to avoid resubscribing someone who opted out.
5. A new guide request does not undo an unsubscribe. A deliberate new tips signup follows the agreed confirmation process. Keep subscriber details out of general website analytics.

## Check before activation

- Correct recipient, verified sender, working replies and inbox receipt using authorised test addresses.
- Invalid, empty, overlong and malicious input; spam controls and submission limits; no message/header injection.
- Success, rejected/failed send, timeout/unknown result, retry and duplicate request. No false success message.
- Correct guide for all five choices; readable direct links when sending is unavailable.
- Unchecked choice, confirmed signup, no signup for guide-only/enquiry, unsubscribe, repeated guide request after unsubscribe and deliberate resubscription.
- Secrets absent from website files; accurate privacy wording, access, retention and provider logging checked against the actual configuration.

Current checks establish only the static preview: nothing is sent or saved; newsletter choice is unchecked; fields are disabled without JavaScript; entered text is not added as HTML; no personal information enters the URL. `enquiryMode` and `guideMode` in `config.js` are labels, not working activation switches. Real delivery has not been implemented or tested.

## Evidence and next marketing work

The current website, `../Review/CE-S062/BROWSER_CHECKS.json` and `../Review/CE-S062/LOGO_AND_MARKETING_AUDIT.md` describe implemented work and remaining identity corrections. The existing marketing strategy remains Review. The current user direction supersedes its weaker positioning and its old implementation wait; it does not approve commercial prices, newsletter activation or brand adoption.

Next single task: Brad reviews website v3.3 and supplies the email-routing decisions. Then prepare the concrete service configuration proposal, including cost and access, before account/settings work. Correct the identified kit/download sources before those assets are released. Continue guide improvements and sample articles through the existing review stages, preserving technical guides and quote-only pricing.

Research checked 10 October 2026: [NZ DIA commercial messaging guidance](https://www.dia.govt.nz/Spam---Commercial-electronic-messaging-in-New-Zealand) and [NZ Privacy Commissioner business guidance](https://www.privacy.org.nz/responsibilities/your-obligations/). Use these when finalising the actual consent and privacy arrangements; no legal compliance certification is made here.

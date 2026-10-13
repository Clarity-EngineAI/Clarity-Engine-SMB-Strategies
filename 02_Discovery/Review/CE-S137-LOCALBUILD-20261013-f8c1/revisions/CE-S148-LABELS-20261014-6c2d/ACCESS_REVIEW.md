# Clarity Engine access from two computers

For Brad Friis. 14 October 2026.

The shared editing feature works in two separate browser sessions on this computer. Using two physical computers still needs a secure connection and a clear access method. Sending the current local links to another computer will not work.

## What needs to change

| Same trusted network | Different locations |
| --- | --- |
| Keep one service and one client database on Brad's computer. Give both computers one agreed network address for that service. | Give both computers one approved secure address through a private access service or suitable hosting. Keep one authoritative database. |
| Permit only the intended network/device access. A second device must be allowed to reach the service. Some guest networks block this. Brad's computer must stay on and reachable. | Decide who runs the service, availability, provider, storage location, cost, permitted readers and recovery. A route back to Brad's computer still depends on it staying on and connected. |
| Use HTTPS, an encrypted connection, with a certificate both browsers trust. Keep exact checks on the permitted website address and requests. | Use HTTPS and deliberate access controls. Review the provider and operating arrangement before any setup or real information is used. |

Both routes need address-aware links, exact allowed-address checks and cookies suitable for encrypted connections. The current code listens only to itself and accepts only its fixed local address. Do not remove those checks just to make a second computer connect.

HTTPS also matters to the form itself: its browser editing identifiers use a feature that requires a secure page. Browsers make an exception for the same computer's local address. A plain HTTP address on another computer does not receive that exception. [MDN browser guidance](https://developer.mozilla.org/en-US/docs/Web/API/Crypto/randomUUID), [secure contexts](https://developer.mozilla.org/en-US/docs/Web/Security/Defenses/Secure_Contexts).

A public address alone does not make this a production service. The current Python server needs a separate deployment and security review for ongoing remote use. [Python server documentation](https://docs.python.org/3/library/http.server.html).

## Who is signed in

The role labels describe the access used. They do not prove that the person is Brad or the intended client. Anyone holding an active access link can use its permissions.

For a supervised rehearsal with invented information, Brad can explicitly accept confirming each participant in the meeting and privately giving them the correct response link. Record that choice and withdraw access afterwards. No email provider is automatically required for that rehearsal.

Before real-client or independent remote use, settle how Brad and each client are identified, how links are delivered, expiry, withdrawal, replacement and what happens if a link is forwarded. Choose stronger admin sign-in, including a second sign-in check where appropriate. If email codes or an identity provider are chosen, approve the provider, permissions, cost and handling separately. Keep consent choices under the client's control. [OWASP authentication guidance](https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html), [session guidance](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html).

The existing unresolved handling work also remains: exact privacy wording, actual device/storage protection, complete private recovery, retention/correction, safe returns and incident contact. See the [client-handling review](../CE-S146-READINESS-20261014-c4a8/READINESS_REVIEW.md).

## Recommended next bounded step

Review and authorise a short same-network rehearsal using two named computers and invented information only. First choose the trusted network, secure address/certificate method, who may connect, participant confirmation method and test duration. Name who may approve any firewall or certificate-trust changes and how to undo them. No installation, network change or access expansion is authorised by this proposal.

After those choices and authority are recorded, implement only that route against a separate temporary database. Test sign-in, correct business/response, changes in both directions, simultaneous edits, client-only consent, unassigned/withdrawn/expired access, saving/history/export boundaries, disconnection/recovery and shutdown. Restore the original local-only route afterwards and record the result. Remote access and real-client release stay separate decisions.

The benefit is a small test of actual two-device use without choosing a hosting platform. The trade-off is that Brad's computer must run the session and secure local access needs setup and continued care.

[Technical evidence and approval boundaries](BACKGROUND_REVIEW.md).

# Clarity Engine certificate trust adjustment

Internal decision record. CE-ACCESS-151 v1.0 Review. 14 October 2026. Brad Friis approves. Proposed authority: NOT CONFIRMED. This proposal changes S150's accepted trust method; it is not applied.

## Recommendation

For the next fresh invented-information rehearsal, trust only the new exact end-entity certificate in each participating user's login keychain, restricted to SSL. Omit the macOS address-specific trust-string option. Keep the certificate's only alternative name as the exact host IPv4 address. Chrome must still check that address, the signature, server usage and expiry. No certificate authority, all-purpose trust, System trust or warning bypass.

## Why this needs a change

The authorised S150 method created one SSL trust entry with an address-specific policy string. macOS verified the certificate, but Chrome rejected the actual HTTPS address with ERR_CERT_AUTHORITY_INVALID. The rehearsal was stopped as required. [Current Chromium source](https://chromium.googlesource.com/chromium/src/+/main/net/cert/internal/trust_store_mac.cc) explicitly skips policy-specific trust strings. This is a strong explanation of the observed failure; the exact installed binary source revision was not established. [Chromium's trust FAQ](https://chromium.googlesource.com/chromium/src/+/main/net/data/ssl/chrome_root_store/faq.md) also describes SSL trust from default and System keychains. Checked 14 October 2026.

## Exact proposed scope

Replace the previous `security add-trusted-cert -r trustRoot -p ssl -s HOST_ADDRESS -k USER_LOGIN_KEYCHAIN CERTIFICATE` operation with `security add-trusted-cert -r trustRoot -p ssl -k USER_LOGIN_KEYCHAIN CERTIFICATE` on the two controlled user accounts. These are technical placeholders, not ready-to-run commands. The public certificate must be compared by SHA-256 before import. Its critical CA:FALSE and serverAuth constraints, no signing usage, one exact IP alternative name, protected host-only private key and maximum one-day validity stay mandatory.

Keep the two exact allowed socket peers, canonical HTTPS Host/Origin, secure host-only cookies, fresh database and credentials, role/sharing checks, supervised invented information and maximum 60-minute automatic stop. Confirm the second Mac has finished updating. Prepare fresh private addresses/port/fingerprint/deadline; never reopen the stopped database. Check Chrome on the host before transferring the public-only certificate package, then check the second Mac. Stop and remove trust on any warning. Confirm both trust removals and original local service health at closure.

## Trade-off and maintenance

The Mac trust entry itself would no longer carry the address restriction. Browser address checking would rely on the certificate's single IP alternative name. Trust remains for one exact leaf certificate and SSL only; it cannot issue further trusted certificates. This is a deliberate reduction of one extra restriction, not the same previously accepted setting. It needs Brad's revised design and implementation approval. The proposed method remains unverified in Chrome and may still fail. Manual fingerprint comparison, import and removal on both Macs remain work for every rehearsal. No new software, account or service is proposed.

## Decision to record after lunch

Brad reviews this exact change and either authorises a fresh bounded rehearsal with the revised SSL trust scope, or keeps the existing local-only route. No new trust or listener until that decision is recorded. S146 real-client handling/recovery and S148 content review remain separate.

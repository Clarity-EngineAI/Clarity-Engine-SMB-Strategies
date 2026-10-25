# Clarity Engine | Internal download-permission correction scope

CE-FORMDELIVERY-220-e7b2 v1.0 Review. Proposed next task, 22 October 2026. Build authority: **NOT CONFIRMED**. No correction made in S220.

## Problem and intended result

An assigned owner can record a limit against preparing/downloading workflow copies and still receive all five enabled formats. The same happens with a limit in the assignment's current handling terms, even after that exact agreement is accepted. P09/P10 in PROBE_RESULTS.json reproduce it. Source restrictions already hold outputs.

Recommended behaviour: before preparing any assigned diagram output, check the recipient's current agreement and both restriction sources. Hold preparation when a restriction is unresolved; give a short explanation and preserve records. Do not parse free-text restrictions as a safe automatic subset. A later reviewed permitted subset needs its own scope; this correction can fail closed.

## Exact proposed authority

If Brad approves, inspect and correct only the recipient download gate in the current local form at `02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/server.py` and the minimum directly relevant neutral tests. Inspect `model.py`/`policies.py` and callers as dependencies. Use a small shared predicate only if needed to avoid diverging diagram formats; no schema, question, policy or permission-purpose change is implicitly authorised. Preserve the pre-change files/fingerprints and all original records. Any need for a wider behaviour change returns for review.

Receiving source diagrams and sharing a respondent's own returns are distinct actions. Do not simply require consent to share the recipient's own answers as a condition of receiving source material. Record the precise required permissions and maintain existing source-scope/download controls. Do not block legitimate admin private reading or recovery with a derived-output check.

## Focused acceptance checks

- Existing P09 answer restriction and P10 restricted current terms block text/SVG/PNG/PDF/ZIP before payload generation.
- Stale terms, source withdrawal/restriction, revoked access, disabled downloads and out-of-scope workflows remain blocked without content leakage.
- A current unrestricted permitted owner still downloads only the enabled workflows; refusal to share their own returned answers is not silently treated as refusal to receive permitted source information.
- Removing a restriction is a deliberate reviewed test action; any changed terms require current acceptance. Records/history remain intact.
- Staff and unauthorised sessions do not gain output access. Private admin backup/history/import/restore remain available within existing controls and reset permissions as currently intended.
- Run affected tests plus the existing relevant regression suite. Inspect one allowed and one held browser download path. Record exact source/version, expected/actual outcomes and remaining limits.

## Exclusions and later gates

No real client data, operational record migration, account/device/security settings, installation, API connection/spend, hosted access, revised forms, setup generator, S196 exporter rollout, brand/teaching standard, integration, sending, scheduling, publication or release to real-client use. Other packaged/installed copies need their own target/version review; this scope covers the named current local source only.

## Brad's decision

**Do you approve this local correction and its focused checks, or should the scope change?**

Recommendation: approve this bounded correction. Reason: it resolves an observed failure to apply recorded limits. Trade-off: it deliberately holds restricted downloads for human review and leaves the larger service work pending. Approval evidence/date/exact scope must be recorded before edits. Approval of this scope would not accept S219's example or the wider review as a master standard.

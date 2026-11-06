# Clarity Engine permission checks across sharing routes

For Brad Friis. The two proposed fixes affect several ways the form returns information. Fix the shared server checks together, then check each route with invented information.

## Recommended correction

- **Assigned information:** hold shared business details and copied workflows whenever the source agreement is out of date, sharing or notes permission is withdrawn, or restrictions need review. Apply the same result when a view opens, refreshes or receives a save response.
- **Respondent returns:** check the respondent's current agreement, notes and sharing choices, their recorded limits and the limits in their assignment terms before releasing answers to the managed record. A held response must contain no answer content.
- **Recovery and re-agreement:** preserve private answers and history. Keep the terms and permission controls available so the person can review the current terms. Restore access only when the relevant current agreement and permissions permit it.

Use the existing server and agreement checks. The benefit is consistent handling with a small change. The trade-off is that each route still needs its own check because viewing your own answers, sharing someone else's answers and recovering a record have different purposes.

## What this review confirmed

34 evidence checks on the current application passed, including nine checks that reproduced failures. Assigned loading, refreshing and save responses still expose source information after its terms change. Copied owner workflows are affected too. Respondent returns ignore changed policy agreement and assignment-term restrictions. Reports, findings and diagrams already hold on changed source agreement in the tested managed routes.

All 103 protected application, earlier evidence and runtime files remained unchanged. No fix has been made. The tests in the linked background scope must pass after implementation; the current evidence checks do not show that the failures are repaired.

## Decision needed

Approve neutral local implementation and testing of R04/R05 across the routes in the [background scope](BACKGROUND_REVIEW.md), preserving existing features and records. Wording approval, manual client handling and real-client use remain separate decisions under the [client handling review](../CE-S143-PREREAL-20261013-7b2e/READINESS_REVIEW.md).

[Checked evidence](CHECKS.json). No browser, participant or actual client-handling check was performed in this continuation.

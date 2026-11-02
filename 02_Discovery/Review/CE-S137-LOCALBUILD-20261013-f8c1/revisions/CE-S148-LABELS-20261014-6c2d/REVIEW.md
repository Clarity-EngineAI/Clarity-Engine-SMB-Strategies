# Clarity Engine collaborative form

For Brad Friis. 14 October 2026.

The local form now makes the signed-in role and selected response clear. Brad's meeting link signs him in and opens that response in one step.

- Brad sees **Brad: helping with this response**. The client sees **Client: your response**.
- Both views show the business, response name and matching response reference. Saved changes appear in the same client response.
- Brad's managed business record stays separate. Returning to it shows **Brad: managed business record**, with its own business name.
- The terminal provides just two labelled access links. Use a normal window for Brad and a private window for the client, or separate browser profiles. Two tabs in the same profile share one sign-in.
- The form and terminal state that these links work only on the computer running the form.

To open a fresh local meeting, run `python3 collaboration_demo.py --open` from `02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1`. It creates a separate temporary meeting database. Stop it with Ctrl+C. Keep the displayed links private.

All 84 regression tests passed. Two independent browser sessions passed updates in both directions, parallel answers, locks, saving, offline/reload recovery, lost confirmations, conflict review, history and restore, client-only consent, conditional questions, repeated entries and return to the unchanged managed record. Desktop and mobile views were inspected. The existing export checks passed. Original runtime files and the earlier return point are unchanged.

This did not test two physical computers, a client participant or full accessibility. No real client record, original running service, network setting or Cloudflare configuration was changed. Nothing was publicly deployed.

[Two-computer access and the next decision](ACCESS_REVIEW.md). [Evidence, scope and return point](BACKGROUND_REVIEW.md).

# Full mock answers (background note)

13 November 2026, 11:10 PM (NZDT). ID: CE-FORMCONTEXT-20261113.

`CE-MOCK-FULL/record.json` is a complete set of invented answers for a made-up picture framing shop. It is for judging the form only. It holds no client data and is not a master asset. The form reports it as "Ready to make documents" (every main question answered, one workflow with five steps).

To look at it: the form must read a saved copy. Load the file into a separate store (not the walkthrough or blank stores), set filled handling details with `store.set('terms', ...)`, then `store.save(model.validate(record), 0)` after updating `consent.terms_version` to that day's terms fingerprint, and open that store's address. Without filled handling details the questions stay locked behind the terms check. Screenshots are in `../screenshots/`.

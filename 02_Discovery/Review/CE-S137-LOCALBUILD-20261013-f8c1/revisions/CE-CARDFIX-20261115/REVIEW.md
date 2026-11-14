# Card fixes from the second audit (CE-CARDFIX-20261115)

**Done:** ChatGPT card is 1.10 and Claude card is 0.9. Each fact the second audit flagged was checked again against the provider's own page. Both cards stay in Review. Nobody has approved them (roadmap R-09).
**Next:** Brad reads the changes and approves or sends back. History of every change is in `platform_cards/chatgpt_CHANGELOG.md` and `platform_cards/claude_CHANGELOG.md`.

## Where I did not follow the audit

1. Pro and Max sharing "with named people by email" was right. Anthropic's page "Share a chat with specific people" (new source S3) says it is on every plan. The audit read only the public links page. I kept the sentence and added that a public link cannot be limited to named people.
2. Mac quick entry: the audit quoted "Settings > Desktop app (or Settings > System ...)". The page now reads "Settings > General (under Desktop app)". The card now says that.
3. Team connectors: the audit quoted "only when an owner turns the setting off". I could not find that line on the connectors page. The card follows the two pages as read.
4. Free and Go desktop app: left Available. OpenAI's pricing page lists ChatGPT Work as "Limited (desktop app)" for both plans, and the current download pages name no plan limit. If the real download is refused, the note tells the facilitator to write that down.

## Still not checked

- ChatGPT Free and Go Folders. No page says whether the Limited desktop Work includes local folders.
- ChatGPT Enterprise Files storage.
- Claude Ultra data use. The model training page names Free, Pro and Max, not Ultra.
- Every page was read through search extracts, not in a real account or on a real computer.

## What changed in the code

Three tests used Ultra as their "plan nobody has checked" example. Ultra is checked now, so each builds a copy of the card with Ultra set back to Not checked (`test_coverage.py`, `test_setup_plan.py`, `test_training.py`). No other test changed.

## Proof

- Tests: `.venv/bin/python -m unittest discover -p "test_*.py"`, 253 ran, OK.
- Both cards load as JSON, and every cited source exists and every source is cited.
- Samples rebuilt: training 01, 02 and 03 in `../CE-TRAININGPLAN-BUILD-20261114/samples/`, setup plans in `sample/` here (records copied from the "What we found" tidy samples).

ChatGPT card and sample pack review: resume Clarity Engine from 02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/revisions/CE-FORM-PLATFORMS-CHATGPT-20261030/REVIEW.md.

In plain words: the ChatGPT example is built and tested. Brad reviews the card and the sample pack, then corrections follow.

Model: Claude Sonnet 5.5, reasoning medium. Reason: applying Brad's review notes to existing cards and the builder is bounded editing, not new design.

## Status

- Task: CE-FORM-PLATFORMS-CHATGPT. Status: REVIEW, waiting for Brad.
- Decision in force: D-PLATFORMCARDS-20261030.
- Shared records were held by another session on 30 October and not updated. When they are free: add this task to PROJECT_MANIFEST.md, NEXT_SESSION.md, NEXT_SESSION_MANIFEST.md and FIND_IT.md, and fix FIND_IT.md line 42 to point at the current form.

## Read first, in order

1. The review file above (all of it).
2. `platform_cards/chatgpt.json` and `revisions/CE-FORM-PLATFORMS-CHATGPT-20261030/RESEARCH_CHATGPT.md`.
3. `pack.py` and `test_pack.py`, only the parts Brad's notes touch.

## The job

1. Take Brad's review notes on the ChatGPT card and sample pack.
2. Correct the card or builder. Keep the version number moving (1.0 to 1.1) and keep the old card.
3. Rerun the full suite: `.venv/bin/python -m unittest discover -p "test_*.py"` from the form folder.
4. Rebuild the sample pack and say what changed.

## Rules

- No real client data. No changes to any real account. Test 7 is Brad's to run on his own test account.
- A card is written from that provider's own pages, never copied from another card with the name changed.

## Approval gate

Brad approves the ChatGPT card and pack layout as a standard. That does not approve release, client use, or Gemini, Copilot or Grok cards.

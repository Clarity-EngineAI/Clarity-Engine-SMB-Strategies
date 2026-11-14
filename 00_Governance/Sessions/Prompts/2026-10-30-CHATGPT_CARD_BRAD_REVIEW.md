Mac and Windows card differences and one-button outputs plan: resume Clarity Engine from 02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/revisions/CE-FORM-PLATFORMS-CHATGPT-20261030/REVIEW.md.

**DONE (marked 14 Nov 2026 by audit 2 part 2, CE-AUDIT2-20261114; evidence: 2db1b629). Do not resume from this file. The live handoff is `00_Governance/NEXT_SESSION.md`.**

In plain words: the ChatGPT example is built and tested. Next, add Mac and Windows differences to the platform cards, then plan the one-button outputs a finished form should produce.

Model: Claude Opus 5.5, reasoning high. Reason: designing how one template per output joins with the cards is architecture work across several files.

## Carried decision

Brad confirmed this path on 30 October 2026: "i confirm the path and will action it when the other session finishes". Relayed to the build session by a side-fork session (local_3ba194ef), not typed in the build session itself. Recorded here as the carried decision; confirm with Brad at the start if in doubt.

- Build session finishes tests 1 to 6 and closes out. Done: 161 tests pass, saved on branch `claude/form-platforms-chatgpt-20261030`.
- Next task, in a new session:
  1. Add Mac and Windows differences to each platform card. List only the steps that differ. Mark anything unknown as Not checked.
  2. Plan one-button outputs from a completed form: setup plan, training plan, workflow sequences, and per-person focus areas with skill level.
- Approach: one template per output, joined with the cards. Not ten separate provider-by-computer guides.

## Status

- Task: CE-FORM-PLATFORMS-CHATGPT is in REVIEW. Brad's review of the ChatGPT card and sample pack is still open. It can happen alongside this task.
- Decision in force: D-PLATFORMCARDS-20261030.
- Shared records were held by another session on 30 October and not updated. When they are free: add this task and the carried decision to PROJECT_MANIFEST.md, NEXT_SESSION.md, NEXT_SESSION_MANIFEST.md and FIND_IT.md, and fix FIND_IT.md line 42 to point at the current form.
- The ChatGPT work is on branch `claude/form-platforms-chatgpt-20261030`, not yet merged into the working branch. Check which branch you are on before editing.

## Read first, in order

1. The review file above (all of it).
2. `platform_cards/chatgpt.json`, `platform_cards/claude.json` and `pack.py`.
3. `outputs.py` in the form folder, for what it already produces (gaps, plan, workflow diagrams).

## The job

Before building, show Brad a five to seven step plan with the file count and time, and wait for a yes.

1. Research Mac and Windows differences for ChatGPT from OpenAI's own help pages. Add a per-computer field to the card, holding only the steps that differ. Mark the rest Not checked. Do the same for Claude from Anthropic's pages.
2. Plan the four one-button outputs: what each holds, which form answers and card fields feed it, and its checks. A plan only. Building waits for Brad's approval.

## Rules

- No real client data. No changes to any real account.
- A card is written from that provider's own pages, never copied from another card with the name changed.

## Approval gate

Brad approves the card change and the output plan. That does not approve building the outputs, release, client use, or Gemini, Copilot or Grok cards.

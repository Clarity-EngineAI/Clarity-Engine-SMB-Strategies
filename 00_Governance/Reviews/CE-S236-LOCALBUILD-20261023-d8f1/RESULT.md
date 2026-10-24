# Clarity Engine | Local instruction preview checks

- **Done:** Download restrictions corrected first. Local instruction setup and both text previews added to the existing managed form. Accepted wording and existing records preserved. Practical guide updated.
- **Next:** Brad reviews the local flow using the short steps below.
- **Decision needed:** Does this local review flow make sense, or which steps should change?

The form reuses recorded business answers, people and accounts. It asks for missing choices, keeps unknown or conflicting details visible, and records which details were checked for the selected account and project. A changed detail reopens its affected check. A restriction holds preparation. Private managed recovery and history remain available.

The two copies retain the exact accepted wording around inserted values. You can select, edit and download the text for local review. Text edits affect that copy only; download or copy them before leaving. Nothing is installed in an AI account.

## What passed

- Both reported restriction failures reproduced before correction: all five formats downloaded despite a limit. After correction, answer limits and current handling-term limits block all five formats before file preparation. Permitted downloads still work without requiring permission to share the recipient's own answers.
- Final affected suite: **95 test executions, 75 distinct test identities**, all passed. Eleven new focused tests cover download and instruction behaviour. Repeated imported tests account for the other execution count.
- Neutral saving/reopening, current recovery round-trip, older records, conflicting saves, invalid/foreign references and unauthorised requests checked. Imported or restored setups require fresh checks.
- Browser checks covered complete, gap and held previews; starting a setup; existing person/business/project reuse; checking a detail; unsaved-change holds; literal markup/braces; target locking; keyboard focus; edited-copy retention between sections; and downloads. Both generated text files matched their displayed copies. An edited copy also downloaded correctly.
- Layouts inspected at 818 px and 742 px. No page overflow was observed at the checked compact width. Both neutral servers and tabs are closed.

## What still waits

Phone-width, screen-reader, beginner participant, native clipboard, live-account field fit and actual AI behaviour were not tested. The browser tool could not exercise the leave-page warning dialogue; its handler was inspected. This is a local functional check, not a complete accessibility or security certification.

Older installed copies, operational records and private recovery archives were not changed. Client use, account changes, installation, wider access and publication remain outside this work. A scoped private save preserves the reviewed changes; it is not complete app or private-record recovery.

## Brad's review

Use [Prepare instruction copies locally](../../../11_Training_and_Adoption/User_Guide/ai-setup-and-knowledge.md#prepare-instruction-copies-locally). The assistant can reopen a neutral review within the existing local scope if needed.

Look for just three things: confusing steps, repeated questions that should reuse an answer, and unclear messages about what must wait. Recommendation: accept this bounded local implementation result if those steps are clear, then separately plan a specific account check. Reason: the permission and record checks have passed. Trade-off: native account behaviour and beginner use remain untested.

**Does this local flow make sense, or what should change?** Acceptance here concerns the local implementation result only. It does not authorise client use, an installed-copy update or changes to an account.

[Background checks and source identity](BACKGROUND.md). [Save receipt](SAVE_RECEIPT.md).

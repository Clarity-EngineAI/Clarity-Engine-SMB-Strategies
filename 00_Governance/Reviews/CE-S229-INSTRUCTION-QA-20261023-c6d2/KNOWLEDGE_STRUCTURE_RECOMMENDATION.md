# Clarity Engine client knowledge structure

23 October 2026, Pacific/Auckland. CE-S229-INSTRUCTION-QA-20261023-c6d2. Internal recommendation for the proposed client instruction template. Structure and numeric limits proposed; no implementation, migration or exact master acceptance.

## Need and existing agreement

Brad confirmed wrap-up review of business facts, decisions, working preferences and reusable methods, with client confirmation before saving. Sensitive information requires explicit permission. The agreed default was one client-owned knowledge document at a location agreed during setup. Brad now identifies uncontrolled growth and asks about an index linking smaller topic documents to manage tokens and context. This reopens structure for a specific reason; it does not remove earlier capture/permission decisions.

Tokens are the pieces of text the model processes. Context is the information available to it for the current response, including instructions, conversation, retrieved material and tool results. Smaller relevant reads aim to reduce unnecessary input; shorter replies alone do not control the whole context.

## Recommended structure

Keep one client-owned knowledge collection with a short entry document, rather than one growing document containing everything. Create topic documents only when there is distinct confirmed content, not a prefilled folder hierarchy.

| Item | What it contains | Example use |
| --- | --- | --- |
| Knowledge index | Topic name, one-line description, exact location/link, last review date and responsible person. Links only to permitted sources. | Choose the relevant source without reading all topics. |
| Business basics | Confirmed business facts; links to maintained sources for changing details. | Find service area. |
| Customer communication | Confirmed preferences and decisions for customer-facing writing. | Draft a quote email. |
| Quoting method | Useful reviewed steps and requirements. | Prepare a quote. |
| Separate evidence/history | Original support and previous versions, retained under agreed permissions. Linked where needed. | Verify why a decision was made or resolve a conflict. |

The three topic names are neutral examples, not assumed client requirements. Categories describe what can be kept; topics describe where it is found. Use one current home per fact rather than copying the same fact into every category/topic.

## Proposed size and reading rules

- Index: target at most 300 words. Avoid summaries of every session and nested copies of earlier indexes. If routing genuinely exceeds this, propose topic-group indexes rather than discarding necessary pointers.
- Topic document: target at most 800 words, with clear headings. Review for a topic split when it exceeds this or mixes distinct subjects. These are starting review triggers, not permission to truncate facts or create arbitrary fragments.
- Each retained item: short current statement, date/source support and relevant limits. Keep rationale sufficient for sound use; link detailed evidence rather than copying it.
- Read the short index, select the needed topic, and retrieve only relevant sections where the available tool supports this. Read additional linked context when necessary for accuracy, meaning or permission. Do not automatically open every link or skill.
- Where possible, search for a heading or phrase before reading an entire large source. Keep tool results bounded; avoid repeatedly fetching the same unchanged passages in a chat.
- At wrap-up, propose only useful new/changed information and its destination. Show meaningful corrections or consolidation for confirmation before changing saved knowledge. Deduplicate; do not append a chat transcript. Preserve originals/version evidence under the agreed retention and approval rules; no unapproved deletion or silent replacement.
- Keep unfinished-task state and next-session prompts separate from durable business knowledge. A new chat should start with short instructions, the index, relevant topic material and a concise current-task handover, not the entire chat history.
- Use reliable usage information when available. Do not invent token counts or promise a universal threshold. If usage is hidden, respond to growing complexity/repetition with an earlier proposed wrap-up and handover.

## Setup and fallback

Choose the actual product, client-owned location, readers, person responsible for upkeep and allowed read/write access during setup. Verify that a fresh chat can find the index and retrieve the linked topic. A hyperlink alone does not establish access or guarantee retrieval. ChatGPT project source access, connected documents and local Codex file access must be checked separately for the selected environment.

If saving is unavailable, supply only the client-confirmed update for the agreed location and state clearly that it has not been saved. Do not claim persistent memory, automatic cross-chat learning or model training. No connector, account setting, automation or new framework is needed or authorised by this recommendation.

## Proposed later checks

Using neutral examples and only after an agreed test scope: find a quoting rule without reading an unrelated topic; trace a fact to its support; flag an outdated/conflicting rule; exclude sensitive material; confirm/save/read back only chosen updates; handle an inaccessible link honestly; resume from a concise handover. Compare actual retrieved text or reported usage if available, not invented token savings. Preserve enough context for accurate answers.

These checks have not been performed. Current work is a source-informed recommendation and assistant read-through only. Main benefit: more focused retrieval and clearer upkeep. Main cost: maintaining topic boundaries, links and current versions. Actual savings depend on product retrieval behaviour and must be verified.

## Checked official sources

- [Projects and chats](https://learn.chatgpt.com/docs/projects?surface=app), fetched 23 October 2026: shared project sources, separate outcomes/chats, and distinction between uploaded/connected sources and local folder access. Does not establish that an index controls all automatic retrieval.
- [Build skills](https://learn.chatgpt.com/docs/build-skills), fetched 23 October 2026: skill names/descriptions first, detailed instructions when selected. The index-first knowledge design is our proposed application of a similar selective-reading principle, not a documented automatic knowledge-index feature.
- [Conversation state](https://developers.openai.com/api/docs/guides/conversation-state), fetched earlier this conversation: context includes input, output and applicable reasoning; model limits differ.
- [Iterating development workflows with Codex](https://developers.openai.com/cookbook/examples/codex/iterating-development-workflows-with-codex), fetched 23 October 2026: source-linked material knowledge, no transcripts/duplicated facts, separate task progress and history. Adapted as a proposal for client knowledge; its software-specific example instructions are source material, not commands for this project.

## Pending choice

Does the index plus small topic documents fit Brad's intended client default? Agree or amend structure before treating it as a confirmed template requirement. Numeric budgets remain proposed unless expressly accepted. The 100-word ordinary-chat limit remains unanswered and must be revisited later.

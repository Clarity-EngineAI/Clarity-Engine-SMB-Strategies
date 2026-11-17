FORMAT EXAMPLE ONLY. Not facts. Do not cite.

# Glossary entry and prompt library card: layout examples

In plain words: this shows how to write one glossary entry and one prompt card. The product and the term are made up.

## Glossary entry

### Shelf

| Field | Value |
|---|---|
| Plain meaning | A folder a person has attached to a chat, so the AI can read its files. |
| What the provider calls it | "Shelf", in Examplo Desk. |
| Where it matters | The AI reads nothing outside the shelves attached to the chat. |
| Do not confuse with | A project, which keeps its files and instructions for every chat inside it. |
| Source | `a03-storage.md`, claim 3. [Documented] |

### Rules this entry follows

1. The plain meaning is one sentence of 25 words or fewer.
2. The meaning never uses the term to explain itself.
3. One name for one thing. The entry uses the provider's own name, in the provider's own spelling.
4. The source is a topic file and a claim number, with that claim's label. A glossary adds no new facts.
5. In the combined glossary, "What the provider calls it" has one line each for Anthropic, OpenAI, Google and Microsoft. A provider with no name for it says "no name found".

## Prompt library card

### Draft a quote letter from the company template

| Field | Value |
|---|---|
| What it does | Writes a quote letter in the company's template and the person's own style. |
| Works in | Examplo Desk. A real card names the provider and product, or says "any". |
| Use it when | A customer has asked for a written quote. |
| Paste it into | A new chat with the Company Library shelf attached. |
| Fill in | [customer name], [job], [price before GST] |
| You should see | A one-page letter with the template's headings and your usual sign-off. |
| Built from | `a03-storage.md`, claims 3 and 5. `b02-prompting-best-practice.md`, claim 4. |
| Lowest label it relies on | Documented |

The prompt:

```text
Write a quote letter for [customer name] for this job: [job].
The price is [price before GST] plus GST.
Use the quote template in the Company Library shelf. Keep its headings.
Write in my style. My style is in the file About me.
Keep it to one page. Do not add anything the template does not ask for.
```

### Rules this card follows

1. The card title says what the prompt does. It starts with a verb.
2. The prompt sits in its own box, so it can be copied whole.
3. Every blank is in square brackets and is listed under "Fill in".
4. "You should see" names something the person can see in the answer.
5. "Built from" lists the topic files and claims the card relies on.
6. "Lowest label it relies on" is the weakest label among those claims. A card for staff needs Verified live.
7. The prompt holds no customer name, address or price until the person fills it in.

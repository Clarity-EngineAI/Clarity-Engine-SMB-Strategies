FORMAT EXAMPLE ONLY. Not facts. Do not cite.

# Workflow diagram: layout example

In plain words: this shows how to draw where files move when a person uses an AI tool. The product, the person and the job are made up.

## The diagram

```mermaid
flowchart LR
  P["Person<br>Sam, office manager"]
  AI["AI tool<br>Examplo Desk"]
  LIB[("Company library<br>staff can read, not change")]
  OWN[("Own folder<br>Sam's About me file")]
  WORK[("Work folder<br>Job 1042, deck quote")]

  P -- "1. asks for a quote letter" --> AI
  LIB -- "2. reads the quote template" --> AI
  OWN -- "3. reads Sam's writing style" --> AI
  AI -- "4. saves the draft" --> WORK
  WORK -- "5. Sam opens and checks the draft" --> P
```

## Rules this diagram follows

1. One diagram answers one question. This one answers: where does each file move?
2. It shows five things: the person, the AI tool, the company library, the person's own folder, and a work folder.
3. Storage is drawn as a cylinder. People and tools are drawn as boxes.
4. Every arrow has a number and a verb. The numbers give the order things happen in.
5. An arrow points the way the file or the request moves.
6. Each box uses the real name the person sees on screen.
7. Nothing is copied into the AI tool's own storage, and nothing is saved into the company library by the AI.
8. A claim the diagram relies on is named under it, with its label.

## Claims this diagram relies on

1. `a03-storage.md`, claim 3: the app reads only the folders the person attaches. [Documented]
2. `a04-shared-plus-personal.md`, claim 7: two folders in one chat. [Verified live]

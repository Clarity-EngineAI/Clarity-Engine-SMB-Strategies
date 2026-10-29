# ChatGPT form-to-guide example: review

CE-FORM-PLATFORMS-CHATGPT. 30 October 2026, Pacific/Auckland. Status: REVIEW. Built under D-PLATFORMCARDS-20261030. Nothing here approves release, client use, or any change to a real account.

## In plain words

The form now asks which AI service, plan and account a client has. A small builder joins one client's answers with the matching platform card and prints a setup pack. ChatGPT has a full card. Claude has a starting card where every plan is still "Check before setting up".

## What Brad reviews

1. [ChatGPT card](../../platform_cards/chatgpt.json) and its plain [research note](RESEARCH_CHATGPT.md). Look for: a plan you sell that is missing, a step that reads wrong, a limit that looks off.
2. [Sample pack for a made-up client](sample/CE-DEMO-01/pack/CE-DEMO-01_chatgpt-1.0_pack.html) (Kererū Lane Framing, ChatGPT Plus, personal account). Look for: anything a beginner owner could not follow, and whether the five parts are the right ones.

Approving these does not approve release, client use, or Gemini, Copilot or Grok cards.

## What changed

- `model.py`: nine new questions in the "Tools and materials" section: AI service, other service, ChatGPT plan, Claude plan, other plan, whose account, where it is used, who can change settings, date the plan was seen. Every pick-list has "I don't know yet". Original kept in `originals/model.py`.
- `test_first_corrections.py`: one old test assumed every follow-up question takes typed text. It now gives a pick-list follow-up a listed answer, and its count went from 84 to 112 (four new follow-ups, seven checks each). Original kept in `originals/`.
- New: `pack.py` (builder), `test_pack.py` (10 tests), `platform_cards/chatgpt.json`, `platform_cards/claude.json`.

## How the builder keeps clients and platforms apart

- It reads one client folder, named by its client code (like CE-DEMO-01), and the one card whose provider matches the record exactly.
- It refuses, and saves nothing, if the provider or plan does not match the card, the plan is unknown, there is no card, the code is malformed, or another client's business name appears in the pack.
- A feature marked Not on this plan prints "Not available on this plan". Not checked prints "Check before setting up". Neither prints steps.
- Every page carries the client code, card name, version and checked date. A card past its recheck date, or a Business plan on a personal account, prints a warning.

## Checks run

- Full test suite with the form's own Python: "Ran 161 tests ... OK" (151 earlier plus 10 new).
- Tests 1 to 6 from the platforms review, section 7, are in `test_pack.py`. Test 1 uses stand-in cards for Gemini, Copilot and Grok, made only in a temporary folder and marked Not checked.
- Sample pack opened in the browser pane: it renders, no sideways scroll. The brand font file path was checked on disk, but the pane could not load local fonts, so the fonts were not seen rendering.

## Not done or not checked

- Test 7, Brad following the ChatGPT steps on his own test account. Every ChatGPT fact is from OpenAI's help pages, not a real account.
- NZ prices, Go's training default, Business workspace-wide instruction limit, Enterprise file storage and Enterprise sharing are marked Not checked.
- The Claude card only holds what the Claude guide recorded. No Claude plan was checked, so every Claude feature prints "Check before setting up".
- The pack does not yet print the account instruction text itself, training lessons, or project, file and memory proposals. It shows the instruction fit limit and the chosen reply style only.
- The new questions were not opened in the form's browser view. The form draws questions from the same list, so they should appear, but that was not seen.
- One platform profile per client record. A client with two AI accounts needs a second profile; not built.
- Shared records (NEXT_SESSION.md, PROJECT_MANIFEST.md, NEXT_SESSION_MANIFEST.md, FIND_IT.md) were held by another session's unsaved edits and were not updated. The FIND_IT.md line 42 fix also waits.

## How to rebuild the sample

From the form folder: `.venv/bin/python -c "import pack; print(pack.build('revisions/CE-FORM-PLATFORMS-CHATGPT-20261030/sample/CE-DEMO-01'))"`

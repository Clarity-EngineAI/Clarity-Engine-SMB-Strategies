# Mac and Windows card differences and outputs plan: review

CE-FORM-PLATFORMS-MACWIN. 30 October 2026, Pacific/Auckland. Status: REVIEW. Follows CE-FORM-PLATFORMS-CHATGPT under D-PLATFORMCARDS-20261030 and Brad's carried path of 30 October 2026. Nothing here approves building the outputs, release, client use, or any change to a real account.

## In plain words

Both platform cards now hold the steps that differ on a Mac and on a Windows computer. The setup pack prints only the steps for the computers a client uses. The four one-button outputs are planned, not built.

## What Brad reviews

1. [Outputs plan](OUTPUTS_PLAN.md). Look for: an output that is missing or should not be there, and the two decisions under "Focus areas for each person" (the new skill question, and who sees each page).
2. [Sample pack for a made-up bakery](sample/CE-DEMO-02/pack/CE-DEMO-02_claude-0.2_pack.html) (Claude Pro, Mac and Windows). Look at the Desktop app part: are the Mac and Windows steps clear to a beginner?
3. Optional: the [research note](RESEARCH_COMPUTERS.md), for what the pages said and where they disagree.

## What changed

- `platform_cards/chatgpt.json` 1.0 to 1.1: a new `computers` part with Mac and Windows install steps; two sources added (O16, O17); the general desktop steps no longer mix both computers.
- `platform_cards/claude.json` 0.1 to 0.2: the same `computers` part; two sources added (A4, A5); desktop app now Available on Pro and Max, from Anthropic's install page.
- `pack.py`: checks the new part (known computer names, listed sources), picks the computers from "Where will people use it?", prints "On a Mac" and "On a Windows computer" steps, and adds one line per computer saying its menus were not compared with the web.
- `test_pack.py`: 5 new tests (7 to 11). The made-up Gemini, Copilot and Grok cards in test 1 now start with no computer steps, because copying ChatGPT's Mac steps into them was correctly refused.
- Originals kept in `originals/` (local only, as before).

## Checks run

- Full test suite with the form's own Python: "Ran 166 tests ... OK" (161 before, plus 5 new). Run in a separate copy of the branch, with the local fonts, logo and test data copied in (they are never saved to git).
- Both samples rebuilt. CE-DEMO-01 (browser and iPhone) prints no Mac or Windows steps. CE-DEMO-02 prints both, and its pack and record hold no CE-DEMO-01 details.

## Not done or not checked

- No step was tried on a real Mac or Windows computer, or in a real account.
- Menus inside the desktop apps were not compared with the web. Each pack says so.
- Whether the ChatGPT Windows app is on the Free plan is unclear: OpenAI's older page says paid plans only. Plan states were not changed.
- The new sample pack was read as text, not opened in the browser pane.
- The outputs are a plan only.

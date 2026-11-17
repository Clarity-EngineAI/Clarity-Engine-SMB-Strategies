# Gemini field guide: the fourth guide, for Google Workspace businesses

In plain words: Claude, ChatGPT and Copilot have field guides. Gemini is the second most used AI in New Zealand and comes built into Google Workspace, so it needs a guide too, built the same way and using the company's Google Drive as the one store.

Model: Opus 5.5, high effort, on Mac. Paste into Claude.
Folder: `/Users/admin/Developer/____Clarity Engine Business Setup/.claude/worktrees/chatgpt-business` (branch `claude/form-platforms-chatgpt-20261030`).

## Why now (Brad, 18 Nov 2026)

Brad shared a report, "NZ SMB AI Adoption, Pricing & Privacy Benchmark Report" (November 2026). It is not saved in the project. The parts that matter:

1. NZ chatbot web use, October 2026 (Statcounter, as quoted by the report): ChatGPT 46.24%, Gemini 35.29%, Copilot 8.34%, Claude 5.47%, Grok under 1%.
2. Gemini's share comes mostly from being included in Google Workspace business plans.
3. Only 13% of NZ businesses have a formal AI policy (EMA 2026, as quoted).

Treat the report as a third-party source, not checked. Its own tables contradict its chart (".34%" and "4.24%" on page 2). Use it only to explain why Gemini matters. Never quote its prices or privacy claims in the guide.

## Decided already

1. The storage explainer is approved (Brad, 18 Nov 2026): `11_Training_and_Adoption/Storage_Explainer/storage_explainer.html`. Company files live in the company's own storage. The AI reads from it and saves into it. It never holds its own copies.
2. For Gemini that means: company library in a shared drive (staff are viewers), each person's own folder in My Drive, work folders in shared drives where they already are.
3. The Claude guide's format and direction stay as they are (Brad, 18 Nov). Build Gemini to match it.
4. Templates are optional: a command uses the company template if there is one, plain formatting if not.

## Task

1. **Check the facts first.** Current official Google help pages only (support.google.com, workspace.google.com, gemini.google). Quote the page for each answer. Mark anything unconfirmed. Questions:
   - Which Google Workspace business plans include the Gemini app and Gemini in Gmail, Docs, Drive and Calendar?
   - Is there a Gemini desktop app, or is it the browser? What does a new user sign in with?
   - Where do personal instructions go (Gems, saved info, or similar), and can an admin share one Gem or one set of instructions with every staff member, so there is one Rulebook, not 15?
   - How does Gemini read Google Drive files, Gmail and Calendar? Under each person's own permissions? Can it save a new Doc into a chosen folder?
   - Is there anything like Claude Cowork (an agent that works on a folder of files)? If not, what does the guide do instead for the folder steps?
   - Is NotebookLM part of the business plan, and does it help with the company library?
   - Does Google use business-plan prompts for training? Quote the page.
2. **Map the Claude guide's 9 steps to Gemini.** Keep a step only if Gemini can really do it. Say which steps change, merge or drop, and why. Show Brad this map before building.
3. **Build** `11_Training_and_Adoption/Field_Guide/field_guide_source_gemini.html`. Copy the Claude source's layout, CSS and script. Add it to `GUIDES` in `build_field_guide.py` as `Gemini Workspace Field Guide.html`. Run `python3 build_field_guide.py`.
4. **Check** at 320 px inside a 320 px iframe served over a local web server (a file:// iframe blocks the checks). No sideways scroll, all four fonts load. Run `open` on the built guide so Brad sees it in Chrome.
5. **Propose, do not make:** a Gemini line for the storage explainer's real-names table (its Google column now says to use Claude or ChatGPT). Brad approves the page before it changes.

## Read first, in this order

1. `11_Training_and_Adoption/Field_Guide/DIRECTION_NOTE.md`
2. `00_Governance/USER_GUIDE_FORMAT.md`
3. `11_Training_and_Adoption/Field_Guide/field_guide_source.html` (the Claude guide, the model to copy)
4. `11_Training_and_Adoption/Storage_Explainer/storage_explainer.html` (open in Chrome)
5. `/Users/admin/Developer/____Clarity Engine Business Setup/01_Brand_System/Current/GUIDE_AND_DOCUMENT_STYLE.md` (main folder only; not in this worktree)

## Rules that apply

- Never send a staff member to IT, a manager or Clarity Engine for a call the AI policy or the setup already made.
- Training teaches good AI use. Setup jobs (admin settings, connecting storage, sharing the company Gem) are done once by Clarity Engine and are not taught as menu clicks.
- Never tell a user to copy company files into their own AI space. Point the AI at the shared drive.
- Plain "1." numbers, no boxes. One action per line. NZ English. No Arial.
- Say what is not checked: especially any screen you could not see in a live Google Workspace account.

## Not in this task

- Updating the Claude, ChatGPT and Copilot guides to the storage explainer (Step 2 folder location, Step 6 library, optional templates). That is its own task after this one.
- The direction note is still not applied to the ChatGPT and Copilot guides (see `2026-11-18-FIELD_GUIDE_CORRECTIONS.md`).

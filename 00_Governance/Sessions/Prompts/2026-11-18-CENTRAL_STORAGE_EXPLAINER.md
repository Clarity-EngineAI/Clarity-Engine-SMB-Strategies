# Central storage explainer: how AI and company files fit together

In plain words: Brad needs one short visual page that shows a business owner who is new to AI where the company's documents live, and how Claude, ChatGPT or Copilot reach them without each staff member keeping their own copies.

Model: Opus 5.5, high effort, on Mac. Paste into Claude.
Folder: `/Users/admin/Developer/____Clarity Engine Business Setup/.claude/worktrees/chatgpt-business` (branch `claude/form-platforms-chatgpt-20261030`).

## Brad's words, 18 Nov 2026

"We run the risk of having 15 staff, all with templates in their own environments, so 15 different copies. What I need to understand is how everything can become centralised, so there are single source of truth assets and also a single source of stored documents. No business wants each department storing their material inside Claude Cowork folders or ChatGPT folders. How does this overall system connect with a central storage framework, so knowledge and company docs can be stored in one place and backed up too?"

He wants it mapped out "using diagram explainers and copy content, so a business owner who is new to AI could look at it and understand the workflow and how documents are stored for the business."

## The idea to test (not yet verified)

1. The AI tool is never the storage. Files live in the company's own storage: SharePoint and OneDrive (Microsoft 365) or Google Drive (Google Workspace). That storage already has permissions, version history and one copy of everything.
2. One company library: AI policy, templates, brand and company documents. One owner keeps it. Staff can read it, not change it.
3. Each person's own folder (profile, writing voice, lessons) sits in their OneDrive or Google Drive, so it is backed up.
4. Work documents stay in the department and project folders where they already live. The AI saves drafts there.
5. Each AI tool connects to that storage. Templates are optional: a command uses the company template if there is one, plain formatting if not.

## Task

1. **Check the facts first.** Use current official help pages only (Anthropic, OpenAI, Microsoft, Google). Quote the page for each answer. Mark anything you cannot confirm as unconfirmed. Questions:
   - Claude Cowork: does it work on a folder synced from OneDrive, SharePoint or Google Drive? Can one task see a shared company folder and a personal folder together? What connectors does Claude have for SharePoint, OneDrive and Google Drive, and on which plans?
   - Claude Team or Enterprise: can an admin push shared instructions, skills or commands to every staff member, so there is one Rulebook, not 15 copies?
   - ChatGPT Business: connectors to SharePoint and Google Drive. Are files added to a Project copies? Can a shared Project or company knowledge replace per-person uploads?
   - Copilot: confirm it reads SharePoint and OneDrive under each person's own permissions, and whether shared notebooks or agents can hold the company instructions.
   - Backup: do Microsoft 365 and Google Workspace's own version history and retention count as a backup, or does the business need a separate backup service?
2. **Write the explainer** as one HTML page. Aim for a business owner to read it in under 5 minutes. Suggested parts, cut any that do not earn their place:
   - The problem in one picture: 15 staff, 15 copies.
   - The fix in one picture: one company store in the middle, the AI tools reading from it and saving into it, a backup underneath.
   - What goes where: company library, personal folder, work folders. One line each.
   - What happens on a normal day, as a simple flow: ask the AI, it reads the company library and your folder, it saves the draft into the work folder, you check it.
   - Microsoft 365 business or Google business: the same picture with the real names.
   - What the owner must decide, a short list, with a recommendation for each.
3. **Diagrams:** inline SVG drawn in the page, not images. Each diagram replaces words, it does not decorate. Put each one where the reader already has the context. No icons for the sake of it, no animation. Must read at 320 px wide.
4. **Style:** follow `00_Governance/USER_GUIDE_FORMAT.md` and the document style (find `GUIDE_AND_DOCUMENT_STYLE.md`). Colours, fonts and logo only from `01_Brand_System/Current/`; never pick your own. Lilac, mint and yellow are approved for guides. No Arial. Plain "1." numbers, no boxed numbers. NZ English. Plain words a 10-year-old could follow.
5. Save it as `11_Training_and_Adoption/Storage_Explainer/storage_explainer.html`. Run `open` on it so Brad sees it in Chrome. Check at 320 px: headless Chrome on a Mac will not go below 500 px, so load the page inside a 320 px iframe to test it.
6. Brad approves the page before anything else changes. Do not edit the field guides in this session.

## What it feeds later (do not do now)

Once Brad approves, the field guides change to match: Step 2 (where the folder lives), Step 6 (the AI policy and templates come from the company library, not a copy), and the template commands become optional. The Claude guide's format and direction stay as they are (Brad, 18 Nov).

## Rules that apply

- Never send each staff member to IT, a manager or Clarity Engine for a decision the AI policy or the setup already made.
- Training teaches good AI use. Setup jobs (connecting storage, admin settings) are done once by Clarity Engine and are not taught as menu clicks.
- Say what is not checked and what could go wrong.

## State

- 18 Nov 2026: built and approved by Brad ("approved"). Page: `11_Training_and_Adoption/Storage_Explainer/storage_explainer.html`, built by `build_storage_explainer.py` from `storage_explainer_source.html`. Next: update the field guides to match (own task), after the Gemini guide (`2026-11-18-GEMINI_FIELD_GUIDE.md`).

# Gemini field guide: after the build

In plain words: the Gemini guide is built and checked at phone width, but nothing in it has been tried in a live Google Workspace account yet.

Model: Sonnet 5.5, medium effort, on Mac. Paste into Claude.
Folder: `/Users/admin/Developer/____Clarity Engine Business Setup/.claude/worktrees/chatgpt-business` (branch `claude/form-platforms-chatgpt-20261030`).

## Where it stands

1. Built: `11_Training_and_Adoption/Field_Guide/Gemini Workspace Field Guide.html`, from `field_guide_source_gemini.html`. 7 steps.
2. Map and four decisions approved by Brad, 18 Nov 2026: `GEMINI_FACTS_AND_STEP_MAP.md`.
3. One change from the map at build: the Gem writes each reply, and the reader pastes it into Gmail. Gmail's own Gemini panel does not read About me.
4. Checked: 320 px in a served iframe, no sideways scroll with every box open, all four fonts load, 7 Done ticks, no step over 7 lines.
5. Not checked: every Gemini and Drive screen name, Ask Gemini in Drive making four folders from one prompt, Gem knowledge from a shared drive, Gemini reading a website URL in the interview.

## Waiting on Brad

1. The 2-minute folder test: paste the Folder Builder (guide Step 2) into Ask Gemini in Drive. Do all four folders appear?
2. Approve this storage explainer change (proposed, not made), in `11_Training_and_Adoption/Storage_Explainer/storage_explainer.html` line 322:
   - Copilot, Google column: "Made for Microsoft 365. Use Gemini, Claude or ChatGPT."
   - New Gemini row. Microsoft 365: "Made for Google Workspace. Use Copilot, Claude or ChatGPT." Google Workspace: "Built in. A Gem reads Drive files. Ask Gemini in Drive files them."

## Task

1. Take Brad's folder test result. If folders fail, change guide Step 2 to New › Folder by hand, rebuild, re-check at 320 px.
2. If Brad approved the explainer change, make it, rebuild the explainer, check at 320 px.
3. Then the next task from `2026-11-18-GEMINI_FIELD_GUIDE.md` "Not in this task": update the Claude, ChatGPT and Copilot guides to the storage explainer. That is its own session (Opus 5.5, high).

# Claude Workspace Field Guide: restyle in brand colours

In plain words: the ChatGPT field guide is built and waiting for Brad's review. This session restyles Brad's own Claude field guide the same way, so both guides match.

Model: Opus 5.5, medium effort, on Mac.
Paste into Claude, in the folder `/Users/admin/Developer/____Clarity Engine Business Setup` (branch `claude/website-rethink-20261104`).

## Where things stand

1. Built 16 Nov 2026, commit 6d80aa42: `11_Training_and_Adoption/Review/CE-FIELDGUIDE-CHATGPT-20261116/` (guide, SOURCES.md, CONTENT_MAP.md).
2. Not yet approved by Brad. If he asked for changes to the ChatGPT guide, do those first; they set the pattern.
3. Defaults taken that Brad may overrule: commands have no slash (ChatGPT's own slash menu clashes); "Field guide" is a new document kind with a lilac header block and the learning icon; the reader is any small business owner.

## The job

1. Read `Archive/Training/Claude Workspace Field Guide.html` (not in git) and the ChatGPT guide above. Reuse the ChatGPT guide's style block and script; do not redesign.
2. Keep the Claude content as it is, except: make it fit any small business owner (as the ChatGPT guide did), "message Brad" becomes "message Clarity Engine", and no tool switch (Claude has one Cowork path).
3. Check each Claude menu path against Anthropic's help pages with one helper (Sonnet, medium), written to SOURCES.md in a new folder `11_Training_and_Adoption/Review/CE-FIELDGUIDE-CLAUDE-<date>/`.
4. Same checks as the ChatGPT build: headless Chrome at 1280 and 375, ticks survive reload, storage blocked, leftover-word search, impeccable detect. List what was not tested.
5. Commit the new folder only, push, open the guide for Brad.

## Not in this session

The managers and owners guide; the training lessons and lesson builder.

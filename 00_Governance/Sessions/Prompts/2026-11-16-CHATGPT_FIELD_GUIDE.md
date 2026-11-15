# ChatGPT Workspace Field Guide: build it from Brad's Claude field guide

In plain words: Brad's own Claude field guide is the standard every Clarity Engine guide must now meet. This session makes the ChatGPT version, same layout and tick boxes, in brand colours on a white page.

Model: Opus 5.5, high effort, on Mac.
Paste into Claude, in the folder `/Users/admin/Developer/____Clarity Engine Business Setup` (main folder, branch `claude/website-rethink-20261104`). Do not work in the `chatgpt-business` worktree: another session is active there today.

## Why this exists

On 16 November 2026 Brad compared our ten-lesson training page with two guides he made himself and said ours was far worse in layout, instructions and learning. The second guide is the target:

`/Users/admin/Developer/____Clarity Engine Business Setup/Archive/Training/Claude Workspace Field Guide.html` (not in git; read it by this full path)

What makes it good, so you keep it:
1. A sticky contents list on the left, grouped (Before you start, Set it up, Use it every day, Get good at it), with a progress bar ("0 of 9 setup steps done").
2. Every setup step has a number badge, a time ("10 min") and a Done tick box. Ticks are saved in the browser and cross the step off in the contents list.
3. One action per numbered line. Menu paths shown as keys: Settings › Capabilities.
4. "You should see" after steps, so people know it worked.
5. Every copy box says where it goes ("Goes in Settings › Cowork › Edit Global Instructions") and has a Copy button. Prompts are laid out in short lines, not paragraphs.
6. Different content looks different: a flow diagram, a folder tree, a context meter, good and bad prompt side by side, a command card grid, a fold-open prompt library, a glossary.
7. Plain words throughout. No internal codes on the page.

## What Brad asked for (16 Nov 2026, in chat)

1. Replicate the content and format of the field guide for ChatGPT, changing where things are and what they are called.
2. A switch at the top for the two ChatGPT tools: **Work** (main) and **Codex**. The switch swaps only the steps that differ and remembers the choice.
3. Leave team and group settings out. They go in a separate guide for managers and owners, later.
4. Brand colours, white background. No dark mode.

Defaults taken in the prompt-writing session (tell Brad, he may overrule):
- The source guide was written for one person in environmental, legal and compliance work. Make it fit any small business owner or staff member. Email can be Google (Gmail, Calendar) or Microsoft (Outlook).
- "Message Brad" becomes "message Clarity Engine".
- This is a do-it-yourself setup guide, so it teaches the settings clicks. That is on purpose and separate from the training lessons, where Clarity Engine does the setup (see memory note `training-vs-setup-split`). Do not change the lessons or the lesson builder.

## What is known about ChatGPT (checked 16 Nov 2026)

From OpenAI's own page, https://openai.com/index/chatgpt-for-your-most-ambitious-work/ :
1. ChatGPT Work launched 9 July 2026. It is an agent for longer jobs across your apps and files. It is ChatGPT's version of Claude Cowork.
2. The Codex app merged into the new ChatGPT desktop app. The desktop menu shows Work above Codex, Scheduled and Sites.
3. On the desktop app, ChatGPT can use local files and apps.
4. Scheduled Tasks run a job once, on a schedule, or when something happens.
5. A plugins directory connects Google Drive, Gmail, Outlook Email, Teams, Slack, SharePoint and others.
6. Rollout: Pro, Enterprise and Edu first, then Plus and Business.

Not yet checked, so check each before writing it: every menu name and path, where custom instructions live for Work, memory settings, Projects, the privacy setting for training on chats, whether Work has a working folder like Cowork, how the plugins page is reached, slash commands or saved prompts, file types it can create (Word, slides, sheets), and which plan is needed. A DEV Community post mentions a separate Chat tab and Work tab and a persistent filesystem; treat that as unverified.

How Claude maps across (use as a starting point, confirm each):
1. Claude chat is ChatGPT Chat.
2. Claude Cowork is ChatGPT Work.
3. Claude Code is Codex.
4. Cowork Global Instructions and "Instructions for Claude" map to whatever Work and ChatGPT call their instructions. Find out.
5. Claude scheduled tasks map to ChatGPT Scheduled Tasks.
6. Claude connectors map to ChatGPT plugins.

## Brand rules (read these files, do not pick colours or fonts yourself)

1. `01_Brand_System/Current/GUIDE_AND_DOCUMENT_STYLE.md`: the locked style for all guides. Colours, the four colour rules, the document header.
2. `01_Brand_System/Current/FONT_DECISION.md`: PP Frama Regular for headings, PP Neue Montreal for text. Font files are in `01_Brand_System/Current/fonts/web/` (kept out of git; link them by relative path).
3. `01_Brand_System/Current/LOGO_BRAND_KIT/MASTER_FILES/` for the lockup, and `01_Brand_System/Current/LOGO_BRAND_KIT/ICONS/ICON_REGISTER.md` for the learning (graduation cap) icon.
4. Benchmark build in brand style: `09_Document_Templates/Review/CE-AIPOLICY-20261106-b1e4/example/AI_POLICY_EXAMPLE_BUILDER_v0.1_Review.html`.

Suggested colour mapping (keep the source guide's layout, swap its green for these):
- Page and box insides: white #FFFFFF. Text, links (plain underline), tick boxes and focus outlines: Tidal ink #051C1F. Borders: Rule #D0D9DD.
- Step number badges, "You should see": mint #c5e5cb.
- "If the words look different", good-to-know notes: yellow #ffd64e.
- Interview questions, things to write down: lilac #cec8f4.
- "Do this first", warnings, bad prompt: deep red #8D1B19 (as a border or label, dark text on light fill).
- Done tick when ticked, good prompt: Leaf #276438.
- No teal anywhere (#005860 and the source's #0A6A5B are out). Kōwhai #FCBB20 only for one main button a view, if any; Copy buttons are Tidal ink outline.
- Header: lockup left, a lilac block with the learning icon on the right. The header rules do not yet name a kind for this document: use "Field guide" and tell Brad it is a new kind.

## The job, step by step

Keep a progress note per `session-scope.md` (scratchpad `progress.md`), one line per step with the check that proved it.

1. Read the field guide in full, then the four brand files above. Do not read the old lesson builder.
2. Check the ChatGPT facts. Send one helper agent (Sonnet, medium) to help.openai.com and OpenAI's release notes. For each item in "Not yet checked", it returns the current path or answer, the source link and the page date. Anything it cannot confirm is marked "check on screen" and gets an "If the words look different" box in the guide. Write the results to `11_Training_and_Adoption/Review/CE-FIELDGUIDE-CHATGPT-20261116/SOURCES.md`.
3. Write `CONTENT_MAP.md` in the same folder: one line for each section of the source guide, saying what it becomes for Work, what differs for Codex, or why it is dropped. Keep the Rulebook, interview, morning brief, commands, projects, documents, where things are saved, context, prompts, prompt library, safety, fixes, learn next and glossary unless ChatGPT has no equivalent.
4. Build `ChatGPT_Workspace_Field_Guide.html` in that folder as one file. Same structure and parts as the source. Work or Codex switch at the top. Brand colours and fonts. White page, forced light. Every saved-state read and write wrapped in try/catch so the page still works without it.
5. Check it. Screenshots in headless Chrome at 1280 and 375 wide. Tick a step, reload, the tick stays and the progress bar moves. Copy works. The switch swaps the right steps and remembers. Search the file for leftover "Claude", "Cowork", "Anthropic", "Brad", "environmental", "legal" and teal hex codes; each hit is fixed or explained. Every menu path in the guide has a line in SOURCES.md. Then run the impeccable `/audit` on the page and fix what it finds.
6. Open the guide for Brad with `open`. Stage only the new folder and this prompt file, commit, push to the tracked branch.

## Not in this session

1. The Claude version restyled in brand colours (next session, same method).
2. The managers and owners guide for team and group settings.
3. Changing the training lessons or the lesson builder to the new layout.

## Done means

Brad can open one ChatGPT guide that looks and teaches like his Claude field guide, in brand colours on white, with every menu path traced to a source or marked "check on screen". Say plainly what was not tested: Safari, Edge, phones held by a real person, printing, and anything only a real ChatGPT account would show.

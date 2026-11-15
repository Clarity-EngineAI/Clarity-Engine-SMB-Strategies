# Training plan redesign, part 2: apply the approved layout to every lesson

In plain words: Brad signed off the lesson 1 prototype on 15 Nov 2026 (with Save my notes added); this session builds it into the real builder for the start page and all ten lessons, with the new voice lesson, then rewrites the rules and tests.

Model: Opus 5.5, high effort, on Mac.
Paste into Claude, in the folder `/Users/admin/Developer/____Clarity Engine Business Setup/.claude/worktrees/chatgpt-business` (branch `claude/form-platforms-chatgpt-20261030`).

## Before you start

1. Brad has already said yes to the scope (about 4 files, about 2.5 hours, no helpers). Do not ask again. Start at step 1 below.
2. Load the `modern-web-guidance` skill (now linked into `~/.claude/skills`). Guides used: `ui-components/accordion.md`, `ui-components/copy-button.md`. Read them locally under `~/.agents/skills/modern-web-guidance/guides/`, not with npx.
3. Run tests with `.venv/bin/python -m unittest discover -q` from `02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1`. The Mac's plain `python3` lacks the PDF and picture add-ons, so 5 tests fail there. 267 pass with `.venv`.
4. Keep a progress note in the scratchpad, one line per step, with the command that proved it.

## What Brad decided on 15 Nov 2026 (all confirmed in chat)

- **Prototype signed off** as it stands in `revisions/CE-TRAININGREDESIGN-20261115/prototype.py` (uncommitted changes committed with this handoff).
- **Save my notes.** Brad called the old "nothing is saved / write it on paper" line harrowing. Fix, built in the prototype: a Save my notes button at the end of every lesson downloads a copy of the plan with ticks and notes baked in (`checked` attributes, textarea text). The stored-notes script only overrides a field that this browser has stored, so the saved copy keeps its values in a fresh browser. The blocked-storage line now reads: "This web browser keeps your ticks and notes only while this page is open. Before you close it, press Save my notes at the end of the lesson." When it shows, the "kept for you" line (`#saveok`) hides. No private-window line anywhere.
- **Every step tick is saved** (each has `data-f="<lesson>-s<step>-<n>"`). The old builder saved none of them while the page said ticks were kept.
- **Done on the step bar** when every tick in that step is ticked (CSS `:has()`), and no per-line "Done".
- **Copy buttons** say "Copy" with hidden prompt name (spoken "Copy running-late-text"); a `role="status"` line outside the button says Copied, or that copying failed and the words are selected. Plain click listeners (no invoker commands, for older Safari). Old `execCommand('copy')` fallback because the page opens from a file.
- **Voice testing (new).** The voice lesson is rebuilt around a real email the person sent, compared side by side, never pasted into the AI:
  1. Step 1: send a ready prompt; read the draft out loud for a phrase you would never say (keep "at least one phrase to change" wording).
  2. Step 2: open an email you sent of the same kind; compare greeting, sign-off, length, usual words, how friendly or formal.
  3. Step 3: blanks prompt in the same chat, e.g. "Rewrite this draft so it sounds like me. Start with [your greeting]. End with [your sign-off]. Under [number] words. Sound [friendly or formal]."
  4. Step 4: write your own, with how you sound in "Your prompt needs"; fix for a repeat miss: write it in What happened, and Clarity Engine fixes the voice setup at the check-in (setup stays CE work, never a lesson).
  - Recall: "Name three things you compare to check a draft sounds like you." Answer: any three of the five points.
  - From the voice lesson onward, every lesson whose step gives a customer-facing draft (projects step 2 on, asking, ongoing step B, repeat step 1) adds one Check line: "It sounds like the emails and texts you send." Print it only when `voice` is in `setup_checked`.

## The job, in order

1. **Builder.** Move the prototype's layout into `training.py`: generic `render_lesson` for all ten packs, `render` start page, `STYLE`, `STORE` script (replaces `SCRIPT`), copy and save `SCRIPT`, `SAVE_LINE`. Keep the last page "Not in your plan yet", the overdue-card warning, the starter line, no-card line, all gates. Card lines keep their `cardline` span. Help page link moves into "Read this before you begin" (once per card lesson, not twice). Delete `prototype.py` once the builder makes the same lesson 1 (keep `browser_check_save.mjs`, it tests Save my notes).
2. **Retired colours.** The shared `pack.py` style (line 366 and rules at 376, 377, 408) still holds `--red`, `--leaf`, `--tide` and the rules using them. Recommended: a small training-only filter that removes those tokens and rules from the training page style, with a test. Do not change `pack.STYLE` here, because the setup plan uses it (raise that as its own item).
3. **Packs** in `training_lessons.py`, new shape per pack: `goal` ("After this lesson, you can ..."), extra "You need" items, `example_before`, `example_after`, `example_note`, `explain` (new words explained at first use, top of step 1), named `ready` prompts, step actions, one Check and one Not right? per step, `blanks`, "Your prompt needs" list, `come_back` and `answer`, `SHORT`. Rules: verb-first actions, one action each, five or fewer per step, 12 words or fewer per non-card action. Project open line: "Open your project for this kind of work{named}." with the "not sure which" line moved to the before section. Steps 2 to 4 sub line: "Steps 2 to 4 use a real job. Leave out customer, staff, money and health details." No "NZ English" in any prompt. Drafts are read and sent by the person. Privacy title is now "How to use AI and meet the privacy rules in our AI policy". Start page explains "work account" and "check-in" once. Voice pack drops its `KEEP` extra note.
4. **Rules file** `revisions/CE-TEACHREQ-20261114/TEACHING_REQUIREMENTS.md`: checks 2, 10, 11, 16, 19, 20 change; also check 13 (one "Open the next step only when the one before worked" line plus closed steps replaces "only after step N worked"; say so to Brad). Add the voice comparison rule. Cite Brad's 15 Nov 2026 decisions and DESIGN_BRIEF.md. Keep checks 6, 7, 21 and the safety gates as they are.
5. **Tests** `test_training.py`: rewrite lines 63 to 76, 92 to 122, 245, 281 to 311 (new title), 343 to 354, 400 to 402, 409 to 415, 464 to 496, 498 to 504. Add: steps 2 to 4 closed and step 1 open; every closed section opens for print; no retired colour in the page; no "private window" line; every step tick saved; Save my notes on every lesson; voice check line appears only after the voice lesson and only with `voice` checked; action word and verb limits; no "NZ English" in prompts.
6. **Samples.** Rebuild CE-DEMO-01, CE-DEMO-02, CE-DEMO-03 (Claude card) into a new revision folder. Run the whole suite. Run `browser_check_save.mjs` on one sample with Node from `~/.cache/codex-runtimes/codex-primary-runtime/dependencies/node`. Open the samples for Brad with `open`.

## Open item to raise, not to fix here

The demo answer to form question `ai.help` is a copy of the form's own hint text (`model.py` line 42). The hint may be steering people to give that answer. Worth a look in a later form session.

## Rules that still hold

Safety gates, card-only menu names, brand fonts from `01_Brand_System/Current/`, guide colours only (lilac #cec8f4, mint #c5e5cb, yellow #ffd64e, light grey #ebe9ef, ink, slate, rule, white; no red, leaf green or teal), mobile-first, no emojis, no real client data in demos. Every file named to Brad is a clickable link starting `.claude/worktrees/chatgpt-business/`, and every page he must look at is opened with `open`.

## Be honest in the close

Tested in Chrome only (headless): ticks and notes kept after reload, Done on the step bar, Copy, Save my notes copy reopened in a fresh browser, blocked-storage message. Not tested: Safari, Edge, phones, a real beginner, any prompt run on a real model, printing from Safari and Edge, the buttons pressed by hand, fonts on Windows.

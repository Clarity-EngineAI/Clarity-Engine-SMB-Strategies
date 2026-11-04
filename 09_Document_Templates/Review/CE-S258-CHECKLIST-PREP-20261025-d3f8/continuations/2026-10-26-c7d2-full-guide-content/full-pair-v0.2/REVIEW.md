# Clarity Engine | Guide pair 0.2 review

CE-S301-GUIDES-20261027-c4f1. Step 4 of 6. 27 October 2026 Pacific/Auckland. Status: REVIEW. Built by Claude. Pair 0.1 is kept unchanged beside this folder.

## What changed from 0.1

- Client reference section 4 is now "Choose how replies look": the four approved reply styles, Plain explanation as the suggested start, and an "I don't know yet" choice (D-STYLEMENU-263-e6c4).
- Client reference section 11 is now "Ask for a specific result": the six approved commands and Show commands (D-COMMANDMENU-264-f8b2). The eight old slash shortcuts are gone. It says these are ordinary requests, not installed app commands.
- Prompt p19 (Report to deck) opens with "Make" instead of /new-deck and keeps the old shortcut's outline-and-wait rule.
- `prepared-pack/COMMANDS.md` now holds the approved command block, copied without change from `05_Instruction_Generators/Review/CE-S263-RESPONSE-COMMANDS-20261025-e6c4/COMMAND_MENU_v0.1_Review.md`.
- Brad setup guide section 3: F08 fixed. It now says "The prepared form answer says" and that the answer was not entered, saved or reopened through the normal form.
- Brad setup guide section 6: new step to record the client's chosen style and add the style and command wording, then recheck the length.
- Brad setup guide section 16: lists the four styles and six commands instead of "all eight written shortcuts".
- `RETENTION_MAP.md`: F07 fixed (rows for screen-reference and helper-checks); commands row and each old shortcut's new place recorded; P19 marked as changed.
- `FORM_TO_GUIDE_CONTENT_MAP.md` I03 now names the approved styles and commands.
- Links between the five guides point at 0.2. The background notes link points at the 0.1 file.

## Checks run (27 October 2026)

- Old shortcuts (/draft-replies /log-this /morning-brief /new-deck /new-doc /new-project /teach /first-task) in the five HTML files and COMMANDS.md: 0.
- Each of the four style names and seven command names appears at least once in the client reference.
- "currently holds" in the Brad guide: 0.
- Retention map table rows: 24 (was 22); screen-reference and helper-checks: 2 matches (was 0).
- Em dashes in all changed files: 0.
- Local links and in-page anchors in the five HTML files: 0 broken.
- COMMANDS.md command block compared with its source by `diff`: identical.

## Not checked

- Not opened in a browser for the first build (the later additions were; see above).
- Not read by a beginner or a real owner.
- Codex checked the first build (`00_Governance/Reviews/CE-S301-GUIDES-20261027-c4f1/CODEX_RESULT.md`, five PASS), not the additions.
- The account instructions text (`prepared-pack/account-instructions_v0.1_Review.txt`) does not yet include a chosen style or the command block. That waits for the client's choice and the instruction setup work; the guides say so.
- The 23 "your facilitator will help" form questions are a form change and are not part of step 4.

## Added before acceptance: reply-style samples and switching (27 October 2026)

Brad asked for these in chat ("roll this into the plan"). Built after Codex's first check, so `CODEX_RESULT.md` does not cover them.

- Client reference section 4: the same workshop question answered in all four styles, in four closed "open to compare" samples. Adapted from the approved Friday-delivery example (job became bench build, materials became timber).
- New client reference section 5, "Change your reply style": the four reviewed style paragraphs as copy blocks, each with a one-line sample; seven swap steps; a "for one answer" option; a safety line. The route is the documented one from Brad guide section 6, marked "confirm it matches your screen". Old sections 5 to 18 are now 6 to 19.
- Brad guide section 6: try one real question in two styles before Leon chooses; write the choice in the setup record.
- Brad guide section 8: show Leon one swap and back, then recheck the saved text.
- Setup record "Account wording and conflicts": new line for the chosen style and the two styles tried.
- RETENTION_MAP.md: three client section numbers updated (voice 11, correct 8, projects 10).

Checks run on the additions:
- Four copy blocks match the source style wordings exactly (scripted comparison): 4 of 4.
- Local links and in-page anchors in the five HTML files: 214 checked, 0 broken.
- Em dashes in pair 0.2 HTML and MD files: 0.
- Client headings and contents list both run 1 to 19 with no gaps.
- Browser at about 505 pixels wide: samples open and close, tables and copy blocks fit, no sideways scroll.
- Printed to PDF in headless Chrome: client 18 pages, Brad 12, record 11. All four closed samples print.

Not checked for the additions: screen reader, beginner read, real owner use, and the swap route on a real Claude account. The logo is missing in the in-app browser preview only, because that preview loads a snapshot; it appears in the printed PDF.

## Approval

Brad accepting these guides permits treating pair 0.2 as the accepted guide content. It does not approve step 5 (connecting the form to the guides), changes to the account instructions text, client release or publication.

## Codex recheck fixes (27 October 2026)

Codex recheck: seven PASS, two FAIL (`00_Governance/Reviews/CE-S301-GUIDES-20261027-c4f1/CODEX_RECHECK.md`). Three slips fixed with source wording: Help me decide "cause an unacceptable customer problem", Step by step "authorised person", Brad section 12 link label "client section 7". After the fixes: 214 links, 0 broken; 0 em dashes. Detail: `CLAUDE_RECHECK_RESPONSE.md` in the same review folder.

## Brad's acceptance (27 October 2026)

Status: APPROVED. Brad wrote in chat on 27 October 2026: "I accept guide pair 0.2." Decision D-STEP4-ACCEPTED-301-c4f1. Covers pair 0.2 guide content as saved at commit `3708c5b7` (after the Codex recheck fixes). Does not approve step 5 (connecting the form to the guides), changes to the account instructions text, client release or publication. File names keep the `_Review` label; the approval state lives in this record and the manifest.

## Step 5 change to accepted text (27 October 2026)

CE-S302-CONNECT-20261027-e5a9. Reason: the form now saves the chosen reply style, so the sentence "the form cannot save it yet" became untrue. Two changes only:
- Brad guide section 6: "...in the setup record; the form cannot save it yet." is now "...in the setup record, and save it in the form under Experience with AI."
- Setup record "Account wording and conflicts": the reply-style line adds "(also saved in the form, under Experience with AI)".
Nothing else in pair 0.2 changed. Brad's step 5 approval covers these two lines. Detail: `00_Governance/Reviews/CE-S302-CONNECT-20261027-e5a9/REVIEW.md`.

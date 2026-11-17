# Field guides: lock the direction and writing style first (Opus review)

In plain words: three field guides (Claude, ChatGPT, Copilot) are built, but Brad says they are too busy and the writing is weak. Nothing more gets edited until a specialist review sets the direction.

Model: Opus 5.5, high effort, on Mac. Paste into Claude. Folder: `/Users/admin/Developer/____Clarity Engine Business Setup/.claude/worktrees/chatgpt-business` (branch `claude/form-platforms-chatgpt-20261030`).

## Task

Review the three guides as a specialist in software instructional design, adult teaching and user-guide writing. Brad's words: "LESS IS MORE". Lock the direction and the writing style first. Do not patch sentence by sentence before that.

1. Read `11_Training_and_Adoption/Field_Guide/field_guide_source.html` (Claude), `field_guide_source_chatgpt.html` and `field_guide_source_copilot.html`. Same CSS and script in all three. Build with `python3 build_field_guide.py`.
2. Grill the content: what does a first-time small-business user actually need to do, in what order? Cut everything else. Say what you cut and why.
3. Write a short direction note (one page): layout, how keywords are marked, tone, and what each step may contain. Brad approves it before any rebuild.
4. Then apply it to all three sources, rebuild, check each at 320 px.

## Brad's feedback, 18 Nov 2026

- Too many elements on the page. It feels busy. Plain, elegant instructions. It does not need to look like animated software.
- Pills such as "The big picture" repeat the heading and read as marketing. Removed.
- "You should see" was lost among the fonts. Now a solid mint block.
- Too many ways of highlighting keywords. Now two: bold for what you click, grey type for what you type.
- Still untidy (screenshot): the line of facts under the intro ("About 2 hours in total", "3 sittings is fine", "9 setup steps...", "Every grey box has a Copy button") wraps badly on a phone. Cut it or make it one short line.
- "5 to 10 emails you wrote" should read "5 to 10 email samples of your own writing style".
- "Your work login. Your company may ask for your phone to confirm it's you." means nothing to the reader. Rewrite or drop.
- Remove the "Do this first" box (ask your manager or IT three questions). A user should already have the AI policy and a note on what can and cannot go into the AI. The box makes people stop and chase an IT person who may not know. The interview in Step 7 refers to those answers, so fix Step 7 too. Check all three guides, not only Copilot.
- Brad thinks the earlier writing logic was weak in places. Check the whole guide for steps that stall the reader.

## State

- 17 Nov 2026 (later session): direction note written, `11_Training_and_Adoption/Field_Guide/DIRECTION_NOTE.md`. Brad changed its top line to support@clarityengine.co.nz. He agreed only to see it applied, then decide. Applied to the Claude guide only. No sideways scroll at 320 px. Old Claude guide kept beside it as `Claude Field Guide OLD for comparison.html` (delete once Brad decides). ChatGPT and Copilot not touched; they still have "Do this first".
- Brad's correction, 17 Nov: the AI policy is given to every user so nobody chases IT or Clarity Engine with the same question. Never write a line that sends each user to a person for a decision the policy or Clarity Engine's setup already made. Step 3 settings are now stated plainly; "Staying safe" says to leave out anything the policy does not clearly allow.
- Brad's second correction, 17 Nov: templates and company documents are loaded once by Clarity Engine (now in Step 6), not by each user. Interview Parts 4 and 6 now read the policy and templates and ask only about the person's own job. Part 2 still asks each person to describe the company. Brad confirmed the fix, 17 Nov: Part 2 reads the company documents and asks only about the person's own job, in all three guides. Not applied yet.
- 17 Nov: contents menu fixed in all three sources and rebuilt: stray "0" removed, plain "1." numbers in body font, number stays on the first line when an item wraps. Checked by screenshot on the Claude guide at desktop width only.
- 17 Nov: "How it fits together" cut from the Claude guide (Brad: it points first-time readers at steps they have not read, explains nothing, and the claim was wrong). Cut it from ChatGPT and Copilot too in the apply pass. Rule: nothing before Step 1 may point forward to later steps.
- 17 Nov read-through of the Claude guide (Brad confirmed): cut the unexplained "Cowork" line from What you need; Step 3 "You should see" now names each switch; Step 4 says why there are two Rulebooks and what Cowork is; Step 6 Clarity Engine line moved out of the numbered steps and now includes company documents; interview Part 2 reads company documents and asks only about reporting line and co-workers (Part 2 fix applied); Part 5 no longer asks the country a third time; Step 8 permission line says when it happens; backpack drops token numbers the user cannot see. Rebuilt; checked at a true 320 px inside a frame (headless Chrome on Mac will not go below 500 px wide, so plain screenshots crop). Carry all of these to ChatGPT and Copilot.
- 17 Nov: every "Clarity Engine does this with you" line removed from all three guides (Brad: the guide must work as a handout when he is not there). Claude Step 6 now has the user copy in the AI policy, company documents and templates Clarity Engine gives them. ChatGPT and Copilot still carry other "tell Clarity Engine" lines (for example ChatGPT plan check, Step 1); review those in the apply pass.
- 18 Nov: Requirements line now "Your company's AI policy." only. Step 6 copies only the AI policy. Interview Part 2 reads the company website. Brad: keep the Claude guide in its current format and direction. Templates stay in, but must be optional and will come from a central company library: see `2026-11-18-CENTRAL_STORAGE_EXPLAINER.md`, which runs first. Then apply the Claude guide's changes to ChatGPT and Copilot.
- Still unchecked in a live account: where "Customize › Connectors" sits (Step 5), and the "approval option that asks you first" in a scheduled task (Step 8).
- Next once Brad decides: apply the same to ChatGPT and Copilot (and the bigger folder cut if he agrees), rebuild, check 320 px, update `00_Governance/USER_GUIDE_FORMAT.md`, delete the OLD comparison file, commit.

- Done this session, not committed: removed the pills, strengthened "You should see", cut highlighting to two styles, plainer labels, headings in full ink. All three rebuilt. No sideways scroll at 320 px. Screenshot checked on the Claude guide only.
- Not checked: Safari, a real phone, print.
- Still open from before: ChatGPT and Copilot "Check this screen" notes (9 and 11) need a look in a live account. Claims to check by hand: ChatGPT token numbers in the backpack section, `chatgpt.com/schedules`, ChatGPT scheduled tasks reading a calendar, Copilot notebook instructions, whether Cowork scheduled prompts need the computer on.
- Held: the training-builder decision, and the tests and lesson rewrite in `2026-11-17-APPLY_GUIDE_RULES.md`.

## Paste this

Read `00_Governance/Sessions/Prompts/2026-11-18-FIELD_GUIDE_CORRECTIONS.md`. Do the review it describes, write the one-page direction note, and wait for Brad to approve it before changing the guides.

Open items outside this branch (main folder, branch `claude/website-rethink-20261104`):
- `00_Governance/PROJECT_SCOPE_SUMMARY.md` line 49 still names the retired web and print guide. Fix the pointer.
- Move USER_GUIDE_FORMAT.md into `01_Brand_System/Current/` and point to it from `GUIDE_AND_DOCUMENT_STYLE.md`.

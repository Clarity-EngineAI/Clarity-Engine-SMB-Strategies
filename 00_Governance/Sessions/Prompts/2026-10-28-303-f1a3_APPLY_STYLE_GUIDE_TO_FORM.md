Apply the style guide to the discovery form: resume Clarity Engine from 00_Governance/NEXT_SESSION.md.

Manifest v4.39. Task CE-S305-FORMSTYLE-20261028-4e7a (new), status DRAFT until Brad reviews. START ONLY AFTER Brad accepts the brand basics (`00_Governance/Sessions/Prompts/2026-10-28-304-9d2c_BRAND_BASICS.md`). If `01_Brand_System/Current/` has no accepted specification, stop and say so. Model: Claude Opus 5.5, reasoning high. Machine: Mac.

Objective: give the discovery form a clear visual hierarchy in one pass, using the current design guide, and fix the wording problems Brad found. Brad wants it right the first time, not session after session.

Brad's words (28 October 2026): the form is "really just words", with no hierarchy. He wants more buttons and solid background pieces that highlight key text. Someone who does not know what to do should be able to look at a page and follow it. Wording should be familiar, not technical and not condescending.

Sources, read in this order:
0. The accepted brand specification in `01_Brand_System/Current/` (colours, type, logo file, button and panel rules). Where it differs from anything below, it wins.
1. `01_Brand_System/CURRENT_DESIGN_GUIDE.md` and the guide it links (`Approved_Library/Web_and_Print_Style_Guide_v1.0/README.md`, then the PDF). Its starting measurements are checked in each output, not unconditional rules.
2. `01_Brand_System/Website_Mockup_v3/` is NOT the reference. Use `01_Brand_System/Website_v8_1_TypeUI_Working_Copy/index.html` and its styles only to compare look. It is unfinished.
3. The form: `02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/web/` (`style.css`, `index.html`, `app.js`).
4. `00_Governance/Reviews/CE-S303-RELEASE-20261027-f1a3/RELEASE_CHECK.md`, last three sections.

Authority (Brad, in chat, 28 October 2026): apply guide v1.0 to the look and wording of the discovery form on his Mac. This does NOT cover the website, logo choice, release, client-run delivery, account instruction text or publication. Use the logo file the accepted brand specification names for the form; do not choose a logo yourself.

Work to do, in one pass:
1. Hierarchy. One clear page title; section headings that are obviously headings; one primary button per screen (solid), secondary buttons (outlined) and quiet links. Solid-background panels for the one instruction that matters on each screen, and for warnings. Small status labels (for example "Needed", "Saved") instead of grey sentences. Keep Brad's dark band and the owner view without it.
2. Wording fixes found in the trial. F21: Assigned sections top instruction becomes simple, such as "Select the questions the client will answer." F24: owner heading "Client: your response" becomes something familiar, such as "Client form - your answers". F10 and F22: a way to jump up and down from anywhere on the page (a fixed, always-visible control, not only a link at the bottom). F23: tighten the Assigned sections layout so a first-time reader can follow it top to bottom.
3. Use the `impeccable` skill for the design pass. Check each choice against the guide and name the guide rule it uses.
4. Check before showing Brad: screenshots of Brad's view, the owner view, Assigned sections and the setup screen, at desktop width and 375 px phone width. Compare each against the guide checklist. Run node check, the private Python tests (151), 16 save checks, 8 retention checks. Use a throwaway copy with made-up details. Never touch Brad's `.local` records.
5. Keep originals with hashes in `revisions/CE-S305-FORMSTYLE-20261028-4e7a/originals/`. Do not change `model.py` safety rules.

Output: changed form files, a short record `00_Governance/Reviews/CE-S305-FORMSTYLE-20261028-4e7a/REVIEW.md` (what changed, which guide rule each change uses, what was tested, what was not), and the screenshots linked from it. One Brad review at the end, with the few things to look for. Then a Codex check block (Paste into Codex).

Not tested yet and still open: phone width, screen reader, a real owner who is not Brad. Record each as run or not run.

Approvals: F1 to F9 and F11 to F20 approved 28 October 2026. F10 rejected (folded into this task). Release, client-run delivery, account instruction text, publication, B1, B2 and T7 are not approved.

Next action: Claude builds the pass. Approval gate: Brad reviews the result and approves or names changes.
Recommended next-session model: Claude Opus 5.5. Reasoning level: high. Reason: one design pass across the whole form where the hierarchy has to be right first time.

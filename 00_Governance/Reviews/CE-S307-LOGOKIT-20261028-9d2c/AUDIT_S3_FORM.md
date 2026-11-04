In plain words: the discovery form works from start to finish, but it does not use the brand yet, its reports show internal codes and the wrong fonts, and a few questions and messages confuse a first-time owner.

Audit session 3 of 7. Task CE-S307-LOGOKIT-20261028-9d2c, S320, 29 October 2026. Read-only: nothing in the form was changed. Nothing approved.

## Done, Next, Decision needed

- **Done:** the current form (`02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/`) clicked through on a throwaway record at 375 and 1200 px, in Brad's view and an owner view, with saving, reloading, errors, long and short answers, "I don't know yet", the keyboard, a wrong link and the reports. 16 findings below. Ledger rows 110 to 147 (38 listed, 29 looked at, 19 with findings, 9 not checked).
- **Next:** Claude runs audit session 4, print and office documents.
- **Decision needed:** none to start session 4. Fixes wait for Brad after session 7.

## How it was checked

- Current copy confirmed: the user guide names only CE-S137 (`11_Training_and_Adoption/User_Guide/discovery-form.md` line 10). `web/app.js` and `web/style.css` hold uncommitted S303 edits (F18 to F20); that working copy was audited.
- Foundation: 151 Python tests passed (`Ran 151 tests`, `OK`).
- Server run from the real folder with its data in the session scratchpad, port 18309 (`.claude/launch.json` entry "form-audit"). No answers were written into the project.
- A measuring script in the page checked every section: sideways scroll, tap target sizes, smallest text, text contrast, labels, headings, landmarks, images.
- Detector: ran in reduced mode (parser modules missing), so its 5 results are an undercount.
- Not possible: Chrome DevTools (Chrome not connected, "Could not find DevToolsActivePort"), so no reduced motion emulation. The browser pane strips styles from files opened from disk; the getting started page was seen styled only through the server's wrong-link page.

## Findings, most serious first

**3.1 The brand is not applied (serious, already scheduled).** `web/style.css` line 1 sets `font-family:"Helvetica Neue",Arial,sans-serif` and colours `--yellow:#f1ff42` and `--lilac:#e9e3f5`. Neither colour is in `01_Brand_System/Current/COLOUR_IDENTITY/DIRECTION_A/values.md` (searched: 0 matches); they look like the rejected S201 lilac and fluorescent green. The logo is the 1987 px PNG shown at 32 px (`web/index.html` line 15), the cause of blur found in logo Stage 1. Why it matters: an owner's first real contact with Clarity Engine looks unlike the website and kit. This is scheduled work, not a surprise: the form style pass (CE-S305-FORMSTYLE) was planned in the manifest and never run. Fix: run that pass with PP Frama, PP Neue Montreal, the Direction A colours and the SVG mark.

**3.2 The reports show internal codes and use the wrong fonts (serious).** The HTML report (`/api/report?format=html`) shows lines like "Ce-q11-05: Could AI help prepare a first draft?" and "Consent.terms version: State: answered Value: 109b4901a3...". Its style is `font:16px/1.55 Helvetica,Arial,sans-serif`. The PDF report embeds Helvetica and Liberation Sans (an Arial copy), 7 pages. Why it matters: these go to the owner; codes and a long hash look like a fault, and Brad rejected Arial for documents (D-DOCFONTS-316-9d2c). Fix: hide codes and hashes from reader copies; move them to a background section; use the brand fonts in `outputs.py`. PDF pages not seen by eye (session 4 can).

**3.3 An owner with a wrong or withdrawn link sees Brad's private setup steps (serious).** The page shows "This access link is invalid or has been withdrawn." in small grey text, under "For Brad only", followed by nine "For Brad" steps. Why it matters: the owner sees setup instructions not meant for them, and the actual problem is easy to miss. Fix: for a bad link, show only a clear error and "Ask Brad for a new link"; keep Brad's steps on his own page.

**3.4 "Which other part?" appears when it should not (serious for owners).** `web/app.js`, `function condition`: `if(!a)return !admin();` shows every follow-up to an owner before they answer, and "The whole business" is expanded to every area, including "Something else". Seen: the owner view showed "Which other part?" before anything was ticked; Brad's view showed it after ticking only "The whole business". Why it matters: an owner is asked about "the other part" they never named. Fix: show it only when "Something else" itself is ticked.

**3.5 Two ways to say "I don't know yet", and they disagree (moderate).** Ticking the "I don't know yet" option under "How is work arranged?" set its "Answer status" to "Answer provided". Every question also carries an "Answer status" box with six choices, including "Conflicting answers", in the owner view too. Why it matters: Brad reads a "don't know" as an answer; owners see a box meant for Brad; each question takes two keyboard stops. Fix: set the status from the answer, and hide the status box from owners.

**3.6 The sharing question and its help text say different things (moderate).** Question: "May Clarity Engine share the parts you agree to with other people involved?" Help: "Choose Yes if you are happy for Brad to read the answers you give in this form. He cannot see them until you do." The heading says "Your permission choices: recording, AI and sharing" but only sharing is asked when recording and AI are not proposed. Why it matters: this is the consent step; an owner cannot tell what Yes allows. Fix: one plain question that matches what Yes actually does; heading names only the choices shown.

**3.7 Error messages on "Save proposed terms" are hard to act on (moderate, Brad's view).** With empty boxes, the same message appears twice, above and below the button, focus drops to the page body, and no empty box is marked. The message lists all eight boxes rather than the empty ones. "Accept and begin discovery" stays greyed with no reason given until the agreement box is ticked. Fix: mark each empty box, name only those, move focus to the first; say why Accept is not ready.

**3.8 Small tap targets and small text (moderate).** Measured at 375 px: "Save answers" 105 x 38 px with 12 px text (the main save control); every tick-box row 23 px tall (under the 24 px minimum) in business areas, proposed uses and assigned sections; "Answer status" boxes 26 px tall; "Back to top" 73 x 16 px; section label 11 px. Fix: 44 px rows and buttons, 14 px or larger text.

**3.9 Output messages use build words (moderate).** "This candidate holds that preparation." and "Saved. Earlier answer versions are kept. Refresh outputs after any change." Why it matters: Brad and owners do not know what a "candidate" or "outputs" are. Fix: "Reports are paused until you check the extra limits." and "Saved."

**3.10 Coming back starts at section 01 (small).** After saving in section 02 and reloading, the form opened at "Before we begin". Answers were all there. Fix: reopen at the last section used.

**3.11 Owner wording at the end and in labels (small).** The finish panel says "Please email Brad" and shows `support@clarityengine.co.nz`; the old line "Your agreement is saved. You can start answering the questions now." stays on screen after finishing. The section label reads "SECTION 01 OF 2 · ASSIGNED QUESTIONS". Fix: one matching address; clear old status lines; drop "Assigned questions" for owners.

**3.12 The AI section points to a guide the owner does not have (small).** "Your reference guide shows each style in "Choose how replies look"." AI is also explained twice on the same screen. Fix: show the styles inline or drop the pointer; explain AI once.

**3.13 With JavaScript off, the page gives the wrong advice first (small, read from source).** `web/index.html` line 31 tells the reader to "reopen it using OPEN_FORM.command" (an owner cannot), and the "needs JavaScript" message sits last, line 34, after empty section controls. Not seen in a browser (no way to turn JavaScript off in the pane). Fix: put the JavaScript message first and drop the command tip for owners.

**3.14 Brad's owner setup takes nine steps and documents a wrong default (small).** `START_HERE.html` line 4: "The box starts on "Short staff version", which is the staff view, not the owner view." Fix: default to the owner view and cut the steps.

**3.15 The form's latest fixes are not saved in git (small, risk).** `git status` shows `web/app.js` and `web/style.css` modified since 28 October (the S303 F18 to F20 fixes), plus untracked `Tests/`, `revisions/` and `originals_accept_fix/`. Fix: review and save under the routine saving policy.

**3.16 Detector results (reduced mode, undercount).** Four thick left borders used as accents (`web/style.css` lines 2, 47, 198, 208) and one overused-font warning. These go away with the brand pass (3.1).

## What works

- 151 tests pass. No sideways scroll at 375 or 1200 px in any section. No text under the contrast minimum in the measured views. Every input has a label. Header, navigation and main landmarks and a skip link are present.
- Focus is clear (3 px purple outline) and follows the page order.
- Saving and reloading kept a 5,600-character answer, a one-letter answer, ticked boxes and an "I don't know yet" status. Jumping sections keeps unsaved typing; leaving the page warns.
- The owner view works end to end: policies open, agreement, questions, "I have finished".
- Report PDF and HTML generate once answers are saved and limits are "None".

## Not checked, and what would make it possible

- Answer history: "Show saved versions" was clicked; no dialog appeared within 1.2 seconds. Not confirmed either way. Recheck with a longer wait.
- Diagram downloads (PDF, PNG, SVG), "Matching written information", recovery copy save and restore: not clicked, because they save files to the Mac. Possible with Brad's yes or by fetching them in the page.
- Reduced motion: not possible (Chrome DevTools not connected). The stylesheet has no animations or transitions (0 matches) and turns off smooth scrolling for Reduce motion (`web/style.css` line 116), so risk is low.
- Staff view, a real phone, Safari, a screen reader, a real owner.
- Older forms (ledger rows 142 to 147) and the document pack tool (row 146): listed, not opened. They are not named in the manifest or user guide as current. Brad to say if any is still given to clients; if so, a short session can check them.

## Scores (impeccable audit, this form only)

Accessibility 2, Performance 3, Responsive 3, Theming 1, Implementation integrity 2. Total 11 of 20: acceptable, significant work needed (mostly 3.1 and 3.2).

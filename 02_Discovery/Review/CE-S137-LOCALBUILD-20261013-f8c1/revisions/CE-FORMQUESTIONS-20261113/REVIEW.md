# Form question changes: built for Brad's review

13 November 2026, 11:54 PM NZDT. Task CE-FORMQUESTIONS-20261113. Writer: Claude (Cursor). Status: Approved (build), with one open naming fix. Plan Approved (D-FORMQUESTIONS-20261113). Build Accepted 13 November 2026, 11:57 PM (D-FORMQUESTIONS-BUILD-20261113, Brad: accept apart from the form title matching the website; then do setup plan part 2 in a new session). Branch `claude/form-platforms-chatgpt-20261030` (worktree `.claude/worktrees/chatgpt-business`).

## What changed

1. **Business areas:** tick list replaced by 1st / 2nd / 3rd ranking. Rest show as "not a priority yet". Sales, marketing and people questions show once 1st priority is set (every area understood). Old tick answer kept for Brad.
2. **Marketing checks:** one question split into planned, checked, approved. Old answer beside the first new one.
3. **People privacy:** tick list of private kinds, then who may see each. Old typing answer kept for Brad.
4. **Frustrations:** tick list plus optional free box. Old typing answer kept for Brad.

## Screenshots (Brad's view, mock framing shop)

1. [Ranking](screenshots/01-ranking-business-brad.png)
2. [Marketing split](screenshots/02-marketing-split-brad.png)
3. [People privacy ticks](screenshots/03-people-privacy-ticks-brad.png)
4. [Frustrations ticks](screenshots/04-frustrations-ticks-brad.png)

## Checks

- Related tests: completeness, privacy, collaboration, protect_answers: 79 pass.
- First-corrections condition count updated to 189.
- Mock `CE-FORMCONTEXT-20261113/mock/CE-MOCK-FULL/record.json` updated; completeness stage ready.
- Known local-file failures elsewhere unchanged (ReportLab / missing assets).

## Not in this build

Setup plan builder part 2, release, publication, client use.

## Approval (D-FORMQUESTIONS-BUILD-20261113)

Brad accepted the four question shapes on 13 November 2026, 11:57 PM. One open item: the form title "Business Discovery" must match the website name. Checked: website and TERMS_TO_DECIDE T01 use **Business assessment** (Decided 4 Nov 2026). The form uses **Business Discovery** (`web/index.html`, `START_HERE.html`, `web/app.js`). Brad recalled "AI Business Assessment"; that exact phrase is not on the current v13 site.

Next session: pick the shared name (recommendation: rename the form to Business assessment), then build setup plan part 2.

## What approval permits

The four question shapes in the form. Part 2 of finish-the-form-first is authorised for the next session (with the name fix first). Still waiting: release, publication, client use.

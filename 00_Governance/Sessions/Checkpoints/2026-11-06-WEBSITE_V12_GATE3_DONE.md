# Website v12: Gate 2 built, Gate 3 checks done

In plain words: the whole v12 home page is built and passed its checks. Brad now critiques it live with impeccable, then decides: keep v12 or drop it and stay on v11.

Task CE-WEB-V12-LAST-ATTEMPT. 6 November 2026. Status: Review (mockup only, nothing approved, nothing live).

## What was done
- Gate 2 (commit e9c25071): eight sections added after the hero, plus a footer. Every word change is in `01_Brand_System/Website_Mockup_v12/COPY_CHANGES.md` items 14 to 23. Brad said "go to gate three" in chat on 6 Nov 2026.
- Gate 3 checks, run with Playwright 1.65 on file:// pages:
  - No sideways scroll at 1440, 1024, 768, 375 and 320, both font sets, in Chromium, WebKit and Firefox. No page errors.
  - Contrast: 34 text and background pairs measured in Chromium, none below WCAG AA.
  - Keyboard: 35 tab stops, all with a visible focus ring, in reading order. Arrow keys work on the switches.
  - No JavaScript: switches hide, both emails and both walkthrough views show with their labels.
  - Reduced motion: added a rule so nothing moves. Colour changes still run, at 0.01 ms.
  - One gold button on screen at a time, at 1440 and 375.
  - Visible text: 0 em dashes; no "sample", "mockup", "placeholder" or Grok.
- Screenshots: `01_Brand_System/Website_Mockup_v12/shots/gate2-*.png` (both font sets).

## Not done or not tested
- impeccable audit, distill, polish and harden: Brad will run impeccable live himself (chat, 6 Nov 2026).
- WebKit is Playwright's build, not real Safari. Edge was not run separately (it uses the same engine as Chrome). No real phones and no screen reader.
- Brand fonts load from a gitignored folder, so a fresh clone shows fallback fonts.
- Links to inner pages (How we work, Pricing, quiz and others) go nowhere yet. Only the home page exists in v12.

## Open decisions for Brad
- Keep v12 or drop it and stay on v11 (the last-attempt rule).
- Frama Bold: on the first title only. Recommended: keep the other headings Regular until Brad confirms Bold as a brand change.
- Brand fonts or reference fonts (`?type=reference`).

## Git
Commits e9c25071 and the close-out commit on `claude/website-rethink-20261104`. Not pushed: Brad's go is needed first.

# Checkpoint: website v13 builder walkthrough reworked

9 November 2026, 7:49 PM NZDT. Task CE-WEB-V13-DOCSTYLE-20261107, status Review (waiting on Brad). Writer: Claude (Cursor), through Impeccable. Successor prompt: `00_Governance/Sessions/Prompts/2026-11-09-WALKTHROUGH_CHECK_THEN_BRANDKIT.md`. Authority: Brad in chat, 9 November 2026, 7:41 PM: the enquiry-to-invoice walkthrough is "atrociously designed, incredibly messy and unclear... needs a serious rework". Mockup only.

## What was wrong

- Full-width rows spread each step's name, who and rating about 600 px apart.
- A four-chip key sat above the list, so readers had to look back to decode each rating.
- Each step opened into a two-column grid of five small labels (In, Out, Who checks, Stays private, If it's wrong) on dashed lines, with plus and cross icons.
- The two views had different layouts, so switching moved everything.

## Done

- `01_Brand_System/Website_Mockup_v13_Document_Style/index.html`: the walkthrough is now Layout 3 (ruled list). Left: heading, lead, switch, then a "For this builder" tally (or the no-setup line). Right: eight steps, each with name and who, then the rating chip and one plain sentence. The switch changes only the right column. "Clarity Engine setup" shows first.
- `site.css`: old panel, key, accordion and detail-grid rules removed; new list, tally and switch-state rules; the walkthrough head stops being sticky on screens under 820 px tall.
- `site.js`: small view switch for the walkthrough (button group with pressed state); the email tabs are unchanged.
- `COPY_CHANGES.md` items 39 to 42, `SPEC.md` section order and layout lines, `DESIGN.md` Layout 4, Switch panel and Motion lines.
- Shots: `shots/walk-1440.png`, `walk-1440-nosetup.png`, `walk-768.png`, `walk-768-nosetup.png`, `walk-375.png`, `walk-375-nosetup.png`, `walk-1440-noscript-row.png`.

## Checks

- Headless Chrome at 1440, 768 and 375 px: no sideways scroll, no script errors, both views line up row for row.
- Without script: switch hidden, both views show, the no-setup line labelled.
- Impeccable detector: no new findings from this change (section-padding warnings are false alarms on 64 to 144 px padded sections; chip and font-size notes were already there).
- Not done: other browsers and real phones; screen-reader pass; the full-page shots `v13-1440.png` and `v13-375.png` not retaken.

## Open for Brad

1. Does the walkthrough now read clearly? Yes permits keeping this layout in the mockup only.
2. The merged step sentences are Claude's wording (COPY_CHANGES item 41). One weak fact dropped: "Nothing sensitive needed" on the enquiry step.
3. The earlier layout is at commit e67e9572 if Brad prefers it.

## Save receipt

Content commit ff34410f on `claude/website-rethink-20261104`, pushed 9 November 2026; remote tip read back and matched exactly. Included: the 18 files in that commit. Local only, as before: font files; v5 `frames/`, `video-source/`, `__pycache__/`; `.impeccable/`; the two unrelated modified review files already in the working copy, not touched or saved here.

# Clarity Engine interactive examples

## Homepage

`experience.js` adds `experience-ready` after attaching controls. Preserve the progressive enhancement: readable content exists in HTML; JavaScript adds interaction.

- Three task tabs: Customer replies, Meeting notes and Simple instructions. Clicking changes the visible panel. Left/Up and Right/Down wrap through the tabs; Home and End choose first/last. Keep `aria-selected`, roving `tabindex`, `aria-controls` and panel IDs. The script changes orientation to horizontal.
- Human-check reveal: toggles `aria-expanded`, hidden finding, plus/minus indicator and button label. The revealed state highlights the promise line and shows the Kōwhai explanation (this panel is that view's one gold moment). Keep the human-check wording and do not present illustrative output as a live AI result.
- Guide covers: Setup Workbook, AI Configuration Pack and Quick Guide overlap and rotate. Selection changes `aria-pressed`, dims other covers and brings the selected one forward. Keep source positions, opacity, stacking and mobile sizes. These are HTML examples, not downloadable documents.
- Without JavaScript, task controls/reveal/cover picker are hidden and all task panels and checking explanation remain readable.

## Services

`services.js` provides Microsoft 365, Google Workspace and Other apps tabs. Click, Left/Right, Home and End choose a panel; keep selected state and keyboard focus. The first tab is selected on load. Without JavaScript all three panels remain readable, and print also shows all panels.

## Motion

Visible homepage task/reveal panels fade in over 0.25 s only when reduced motion is not requested. Covers transition transform and opacity over 0.4 s. Shared buttons transition background/colour over 0.15 s. Preserve reduced-motion rules and do not introduce autoplay, a carousel or continuous animation.

# Clarity Engine workflow design foundations

Asset: CE-FOUNDATION-102 | Version: 1.0 | Status: Review.
Date: 12 October 2026, Pacific/Auckland. Owner and approval authority: Brad Friis.
Purpose: establish the visual and human-control foundations for the local workflow animations before Stage 3.
Location: `01_Brand_System/Review/CE-S102-FOUNDATIONS/`.

Option A is selected. Use Frama for headings and Neue Montreal for readable working detail. Keep preparation brief, give review the space it needs, and separate a person's decision from the outcome of sending.

## Review material

Open `index.html` locally for the foundation sheet. `foundations-1440.png` and `foundations-390.png` show its desktop and phone layouts. `workflow-1440.png` and `workflow-390.png` focus on the review panel. `foundations.css` holds shared style values and components; `specimen.js` provides local explanatory feedback only.

The sheet is a component reference, not the homepage or a completed workflow. The full review is deliberately taller on phones so its content remains visible. Stage 3 must solve the desktop hero composition without shrinking the review or hiding the message.

## Authority and sources

- D112: Brad selected option A and asked to continue. The separate APPROVAL_RECORD.md records the exact wording, date and bounded scope.
- D111: existing four-stage brief, recorded in CE-S101-TYPE/REVIEW.md and the CE-R101-TYPE prompt. Stage 2 follows selection; prototype acceptance precedes additional stories.
- D113: Brad's current article reference and seven human-control requirements. These are current design requirements. The article provides guidance, not implementation authority.
- Existing type files, glyph checks and role baseline: `../CE-S101-TYPE/REVIEW.md`, `REQUIRED_FILES.json` and `FONT_AUDIT.json`. No foundry research was repeated here.

The [AI UX Playground human-in-the-loop pattern](https://aiuxplayground.com/pattern/human-in-the-loop), checked 12 October 2026, supports showing the action, recipient and content before a person chooses; editing before approval; and separating the decision from execution. Its examples of other products are not evidence of Clarity Engine integrations. Its optional thresholds and autonomy exceptions are not adopted. The following detailed requirements come from Brad's current instruction.

## Typography

| Role | Proposed size and line spacing | Family and weight |
|---|---|---|
| Hero heading | 38–62 px, 1.08; −0.025em tracking | Frama Regular 400 |
| Section heading | 32 px desktop, 28 px phone; 1.15 | Frama Regular 400 |
| Working title | 20 px, 1.3 | Neue Montreal Medium 500 |
| Main reading | 18 px, 1.5; opening paragraph 19 px, 1.55 | Neue Montreal Regular 400 |
| Conversation and full invitation | 18 px desktop conversation; 17 px phone conversation and full message; 1.45–1.5 | Neue Montreal Regular 400 |
| Buttons | 16 px, 1.5 | Neue Montreal Medium 500 |
| States and supporting detail | 14 px, 1.4–1.5; message speaker 13 px | Regular, with Medium speaker labels |
| Dates, times and amounts | Same size as surrounding detail | Neue Montreal with lining and tabular figures |

Fonts fall back to Helvetica Neue, Arial and sans-serif. `font-display:swap` permits immediate fallback text. The specimen reads only three WOFF2 files in Brad's supplied Downloads folder. No binaries are copied or installed. FONT_SOURCES.json records selected WOFF2/TTF/OTF paths and fingerprints, including the real italic for later documents. The supplied font versions remain as audited in Stage 1; folder names do not change binary versions.

Document sizes from Stage 1 remain a baseline for later document work. No Word, Google Docs, Canva, PDF or master document template is changed here. Editable document behaviour and licensing for release require their own checks.

## Colour roles

| Role | Value | Use |
|---|---|---|
| Main text and dark canvas | #1c1b1f | Text on light surfaces; dark opening |
| Warm paper | #f8f7f3 | Main reading canvas; text on dark |
| White | #ffffff | Prepared work and invitation content |
| Secondary text | #555057 | Detail on light surfaces |
| Secondary text on dark | #d1ced5 | Supporting copy on charcoal |
| Main action | #ffd64e | Approve and send, with dark text |
| Customer / selection | #bbcbf4 | Customer messages and explicitly labelled selection |
| Checked / completed | #bfecc7 | Written readiness or confirmed outcome |
| Awaiting review | #fff0ac | Written approval state |
| Neutral work | #eeece7 | Human decision area and neutral states |

Green “Details checked” never means “Sent”. Approval and sending have distinct written labels. Failure uses explicit words and a next step, without adding a new brand colour. Decorative separators use #c6c2bd. Interactive boundaries use #77717b; selected/ready/pending borders use the checked darker colours. CONTRAST_CHECKS.json records 12 text and five boundary checks. These are scoped calculations, not a formal accessibility audit.

## Spacing and structure

Use shared gaps of 4, 8, 12, 16, 24, 32, 48 and 64 px. The stylesheet names these once so future changes can propagate. Use 12–16 px within related detail, 24 px within panels, 32 px between related sections and 48–64 px between major sections. Phone panels use 20 px padding to preserve room at 320 px.

Maximum content width is 1,200 px including side padding. Use side-by-side conversation and invitation above 600 px, then stack in reading order. Keep the human decision below the complete invitation. Do not use fixed panel heights or truncate the message. Controls have a minimum 48 px height, visible keyboard focus and text labels. Corners: 6 px controls, 10 px messages, 16 px workflow frame. No decorative icons are added.

The supplied logo remains unchanged. No alternative logo treatment is proposed. The sheet uses the existing mark on its light canvas. The preserved site's poor dark-header contrast remains an open issue held for Brad's updated file.

## Human decisions and sending states

| State | What the person sees | Permitted next step in the future prototype |
|---|---|---|
| Prepared | Invitation assembled; no approval or sending | Open review |
| Awaiting review | Full recipient, date, start/end time, time zone, duration, subject and full message; exact intended action | Edit, Withhold, or Approve and send |
| Editing | Revised content visible | Return to review; invalidate any previous approval |
| Withheld | Invitation kept unsent | Edit or return to review; no timer resumes it |
| Approved | A person approved this exact version | Begin one sending attempt for that approved version |
| Sending | Progress clearly distinct from success | Wait for the result; prevent repeated sending |
| Sent | Confirmed success for the approved action | Show the confirmed result; no automatic repeat |
| Failed | Explain the cause, what did/did not complete and the next safe step | Check outcome before retry; preserve content |
| Delivery not confirmed | Outcome is uncertain | Check the original attempt; do not treat uncertainty as safe to resend |

“Awaiting human approval” is the visible review label. The sheet's meeting title serves as the invitation subject. All review detail stays visible, including `alex.morgan@example.com`, a reserved example address, Thursday 22 October 2026, 2–2.30 pm NZDT, 30 minutes and the full message. The intended action is to create the calendar invitation and email it to Alex. The sheet states that sending contacts Alex and should not be assumed reversible.

Approval must be tied to the reviewed recipient, subject, full message and meeting details. Editing any of these removes approval and returns to review. No timer, playback loop, scroll trigger or automated cursor may approve for the person. Withhold causes no sending. After sending starts, do not pretend Withhold can undo it.

For Stage 3, use local simulated results only. Keep the reviewed version and one attempt identifier together, prevent a second attempt while sending, and ignore repeated clicks or stale results. If creating an invitation succeeds but emailing fails, show the partial outcome and reuse the existing invitation when retrying the email. Do not create it twice. A real sending service, connection design and cancellation/undo capability are outside this scope.

## Motion and reading

The sheet stays still. The following motion values are proposals for Stage 3, not playback behaviour implemented here:

- Feedback: 140 ms. Entry: 260 ms. Exit: 180 ms. Use a quiet ease-out curve; any entry movement is at most 8 px.
- Animate one meaningful change at a time. Keep routine checking and preparation concise, then stop at the review state.
- During review, keep all recipient, date, time and message detail still. Allow unlimited reading time. Approval never progresses automatically.
- Keep pause, replay and step controls accessible. Replay returns to preparation and never reuses a prior approval to send again.
- Respect reduced motion with no movement and an explicit step sequence. Do not hide text to make the scene shorter.
- Keep information available to screen readers. Announce state changes once, without repeatedly reading the whole conversation.

The durations describe transitions, not adequate reading time. Reading pace, subtle floating effects, off-screen pause behaviour and a complete still alternative need prototype checks. Inspect Gorgias in Stage 3 as already planned. No animation library or new framework is needed for this stage.

## Checks and limits

BROWSER_CHECKS.json records seven Chrome widths: 320, 390, 600, 768, 1024, 1440 and 1920 px. All loaded-font layouts fit, all three faces load, images load, sampled custom fonts match the selected families, and the Māori sample uses Montreal. The controls support keyboard focus and Enter. Their feedback explicitly states that nothing was sent. There are no HTTP requests, page errors or active animations in the check.

A separate 320 px check blocks all fonts. Fallback text remains within the layout. Reduced motion sets motion durations to zero. CALENDAR_CHECKS.json confirms the example weekday, NZDT and 30-minute duration. Desktop and phone screenshots were visually inspected. Source hashes protect earlier website/document work and all Stage 1 outputs.

The local buttons only explain the proposed choices. Editing, storing approval, sending, failure recovery, playback and automatic progression are not implemented or validated. The state table and later acceptance checks do not claim a working state machine. No participant trial, Safari/Firefox, physical-device, assistive-technology, office-app or formal accessibility audit was performed. No live systems, installation, settings, agent delegation, Git mutation or publication occurred.

## Review and next gate

Review these foundations for Stage 3 use. Option A is already selected and should not be asked again. The proposed spacing, colour roles, states and motion remain Review until Brad accepts them or requests corrections. Prototype acceptance, master-standard adoption, site replacement and publication remain separate.

After foundation acceptance, one next build task is the complete local booking story: enquiry, routine acknowledgement under agreed rules, availability check, two options, customer choice, full invitation review, explicit Edit/Withhold/Approve and send, simulated sending and confirmed or failed outcome. Keep the four already requested scenario categories for Stage 4; do not ask Brad to select them again.

Stage 3 checks must cover no automatic approval, withhold staying unsent, edit requiring fresh approval, the approved version being the sent version, duplicate clicks, stale results, unknown/partial failure, retry without duplicate invitations, keyboard use, reduced motion, readable review, pause/replay and desktop hero fit. These checks are deferred until that behaviour exists.

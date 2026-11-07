Enquiry to booking workflow diagrams: resume Clarity Engine from 00_Governance/Sessions/Prompts/2026-11-07-ENQUIRY_TO_BOOKING_DIAGRAMS.md.

Written 7 November 2026, 12:45 PM NZDT. Manifest top entry. Task CE-WORKFLOWMAP-20261107-c3a7, status Review.

Recommended next-session model: Claude Opus 5.5.
Reasoning level: high.
Reason: new diagram design work against the form's record format, with a human sign-off gate that has to read clearly.

## Objective

Redraw the three workflow diagram options for the right workflow: Sam's email enquiry through to a pencilled calendar visit, a draft reply and a note to Sam saying it is ready to send. The last options (7 November) used the Ridgeline builder walkthrough by mistake. Brad: "why is this not the email enquiry, through to calendar meeting setup and note to the person advising it is ready to send version?"

## Tool: diagram-design only

- Use the diagram-design skill: https://github.com/cathrynlavery/diagram-design, installed at `/Users/admin/.agents/skills/diagram-design/`. Read its `SKILL.md` in full first, then the reference for each chosen type (for example `references/type-swimlane.md`).
- Do not use Mermaid, draw.io, Excalidraw or any other diagram tool. Do not ask Brad about Mermaid. The skill's own README calls Mermaid output "slop"; Brad has asked twice for this tool.
- Style: the project marker `.diagram-design` selects profile `clarity-engine` (`~/.diagram-design/profiles/clarity-engine.md`). Do not edit the skill's installed `style-guide.md`.

## Style: the document style, not the website colours (added 7 November 2026, 12:50 PM)

Brad (chat, 7 November 2026): the earlier diagrams "do not adhere to the document and website styling". Cause: the `clarity-engine` profile was built from the website's Kōwhai and Tide colours, with an off-white page (#FAFAF7), a grey panel behind the diagram, rounded corners and a teal accent. Diagrams are documents, and the document style now overrules all other branding rules (D-DOCSTYLE-MASTER-20261107).

Before drawing, rewrite the profile tokens to match `01_Brand_System/Current/GUIDE_AND_DOCUMENT_STYLE.md` and the benchmark `09_Document_Templates/Review/CE-AIPOLICY-20261106-b1e4/example/AI_POLICY_EXAMPLE_BUILDER_v0.1_Review.html`. Copy its CSS values; do not pick colours.

- Page and node fill: white #FFFFFF. No grey panel behind the diagram.
- Borders: Rule #D0D9DD, 1 px. Square corners.
- Text and arrows: Tidal ink #051C1F; supporting text Slate #445D60.
- Step number tiles: mint #c5e5cb, lilac #cec8f4 on alternate steps, ink numbers.
- Label bands (small capitals): mint "Do this", yellow #ffd64e "Good to know", lilac "Write down this", pale grey #ebe9ef "Who must agree".
- Headings: PP Frama with a 4 px yellow line under the title, as in the benchmark.
- The send gate: a 2 px Tidal ink border and a pale grey "Sam must agree" band with its words. Red #8D1B19 only for "never" or a problem.
- Text always dark on a fill. Colour never carries meaning alone.

The profile is outside the project folder, so writing it needs Brad's approval of the file write. If refused, put the same tokens in the build script's CSS instead. Also rebuild the builder options in `options/` only if Brad asks.

Check: open the benchmark and one diagram side by side at 1340 px. They should look like one family.
- Follow the skill: state the plan before drawing, stay within the complexity budget (9 nodes, 12 arrows, accent on 2 at most), use r=8 orthogonal elbows, label masks and the accessible SVG contract, and run `python3 scripts/self_check.py <file>` from the skill folder on every output.

## The workflow (source: `12_Business/Marketing/ENQUIRY_TO_BOOKING_DEMO_PROPOSAL.md`, decision D-ENQUIRYBOOKING-20261106)

Neutral business, not a builder. Owner Sam, customer Sarah. No trade words.

1. Sarah's email arrives (quote for regular help at her shop in Titirangi).
2. Checked against Sam's own rules for which enquiries get a visit (ongoing work within 45 minutes' drive). Sam sets the rules; the AI applies them. No dollar estimate.
3. Sam's calendar checked, travel allowed for (in Glen Eden until 1 pm Tuesday, 15 minutes away). Tuesday 1:45 to 2:30 pm pencilled in as tentative.
4. Reply written in Sam's voice and saved to drafts. Not sent.
5. Sam gets a message: what was done, a short summary and a link to check and send.
6. Sam checks and taps send. Nothing reaches Sarah until then.

The human gate at step 6 must be the most obvious thing on every diagram. Use the accent on the "Sam checks and sends" step (and at most one other). This is a Stage 5 project, quoted on its own; say so in plain words on the page.

## Data must match the form

- Write the workflow as a form record in the form's format (`ce-managed-1`) and check it with `model.validate` from `02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/model.py`. Schema: model.py around lines 245 to 310. Use people, tools (Email, Calendar, the AI assistant), tasks with contributions (kind `software` for AI steps, `human` for Sam), handovers, checks, approval (Sam approves sending) and connections (`next`, `conditional` for "does not fit the rules", `finished`).
- The customer (Sarah) is not a business person in the form. Decide how she appears (start and finish text, or handover wording) and record why.
- Ratings stay in a companion file, because the form has no rating field. Use the approved four ratings and method (BACKGROUND.md section 3).
- Draw all three options from that one record with a script, as before. No hand-typed diagram text.

## Options

Draw three options from Brad's picks in `08_Workflows_and_Prompts/Diagram options/` (copies with plain names can go in `/tmp`, since the filenames contain a special space). Starting point: a swimlane with lanes for Sarah, the AI assistant and Sam; a handover or data-flow view showing what moves (email, rules result, calendar hold, draft, message); and a third type chosen after looking at his examples again. A sequence diagram suits this workflow well and is in the skill. Explain each choice in one line.

## Files

- Output: `09_Document_Templates/Review/CE-WORKFLOWMAP-20261107-c3a7/enquiry/` (record, ratings, script, three HTML options, `shots/`).
- Keep the builder options in `options/` as history. Do not delete or overwrite them.
- Existing script to adapt: `options/build_options.py`. Font stylesheet pattern: `options/fonts.css`.

## Constraints

No website file change. No form code change (`outputs.py`, `model.py`). No real client data, prices or sending. Licensed fonts are not committed. NZ English, no em dashes. Choosing an option does not approve form changes or client use.

## Checks

`model.validate` passes; `self_check.py` OK on all three; screenshots at about 1340 px and a narrow width; the send gate is obvious at a glance; wording matches the proposal (no dollar estimate, nothing sent before Sam taps send).

## Next action and gate

Show Brad the three options with Done / Next / Decision needed. He picks one. B2 is not yet approved as a master standard.

## Close-out

Manifest, checkpoint, this prompt's successor, NEXT_SESSION_MANIFEST, NEXT_SESSION, FIND_IT, then a CE-130 save.

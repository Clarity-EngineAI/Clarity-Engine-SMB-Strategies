# Clarity Engine monthly PDF series

CE-MONTHLY-001 | Version 0.2 | Review | 10 October 2026, Pacific/Auckland

Owner and approval authority: Brad Friis. Purpose: a reusable, single-page business AI series, beginning with ChatGPT. Local production authorised by the current request, recorded as D72; the local design revision is authorised under D73. Final copy, series name, design and release approval: NOT CONFIRMED.

## Open the first issue

- `clarity-engine-monthly-01-chatgpt.pdf`: one A4 page with selectable text, the supplied vector logo, the exact requested footer, two complete business prompts, prompting habits, defined slash labels, follow-ups, a lightbulb feature and monthly sign-up.
- `preview.png`: rendered proof of the PDF.
- `clarity-engine-monthly-01-chatgpt.txt`: plain-text companion with the prompts grouped for copying. Also records the proposed sign-up destination and official sources. This is a local companion, not a live website download.
- `source/issue-01-chatgpt.json`: editable issue content and shared sign-up address.
- `source/build_monthly.py`: standalone builder. It does not modify the website, existing downloads or brand generator.
- `SIGNUP_AND_EDITORIAL_NOTES.md`: series structure, sign-up route and release checks.

## Repeat the format

Keep the page structure. Change the issue content and check it again:

1. Copy `source/issue-01-chatgpt.json` to a uniquely named file for the next issue. Keep the earlier issue intact.
2. Change the issue number, month, topic, heading, prompts, tips, curiosity feature and checked source links. Use `Draft` while writing and `Review` when ready for Brad. Do not mark it Approved without recorded authority.
3. Keep two complete things to try. Use public or fictional facts. Include what to do, what to check and how to reuse the idea. Define any slash labels in the setup prompt. Do not describe them as official product commands.
4. Keep one curiosity feature with something readers can try. Check its product claim against the current official source. Availability can change.
5. Run the PDF skill's operation marker, then the builder with the new data and output paths. The bundled Python interpreter is `/Users/admin/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/bin/python3`. Example arguments:

   `source/build_monthly.py --data source/issue-02-chatgpt.json --output clarity-engine-monthly-02-chatgpt.pdf`

   The example paths describe a future issue. They do not exist yet. Run from this series folder, using the interpreter above. Both supplied paths must identify the same intended issue. The builder writes a PDF, TXT companion and layout report beside the selected output.
6. If the builder reports overflow, shorten the copy or revise the layout. Do not squeeze the type smaller. Headings, text and panel spacing are measured; long replacement content will need editing. This is a fixed editorial template, not an automatic layout for unlimited content.
7. Render the new PDF with Poppler. Inspect the whole page and the footer, confirm the copyable prompts, scan the QR code, and check links and source dates. Ask a beginner to try it before describing it as beginner-tested.
8. Record Brad's review and the sign-up release checks before replacing a website download or sending anything.

## What stays consistent

The Clarity Engine logo, existing fonts, charcoal text, warm white paper, consistent column grid, numbered sections, lightbulb feature, monthly offer and footer form the repeating layout. Purple and blue are removed. Neutral rules organise the page, a warm grey band groups the command setup, and lime is reserved for the closing subscription strip. Links use dark text and underlines. This is the v0.2 Review direction, not a final master standard. The existing marketing kit is a Review design input, not an approved brand standard. No global skill, framework or account configuration is installed.

The current series title is **AI you can use**. It is a proposal. Suggested topics after the opening issue: turning rough notes into useful work; making a clear brief; checking and comparing an answer. These are editorial ideas, not completed issues or a promised schedule.

## Checks and limits

See `../Review/CE-S066/CHECKS.json` and the matching checkpoint. The complete v0.1 originals are preserved under that review folder. The final v0.2 full-page proof was inspected; no purple-blue pixels or lime outside the closing strip were found. Three sign-up links, both source links and the rendered QR payload pass. Issue content is unchanged apart from the version metadata. PDF text is selectable and fonts are embedded; it is not a verified tagged accessible PDF. The TXT companion provides a simple reading and copying alternative. Phone reading will require zoom; the one-page format is intended as a printable or desktop quick reference.

No live ChatGPT output, participant trial, physical print, live sign-up or inbox delivery test is claimed. `/monthly` is the user-selected proposed address. The PDF contains draft recurring-delivery and unsubscribe copy; both must work before release. Existing website and kit files are preserved. No publication, sending, account changes, installation, commit or push.

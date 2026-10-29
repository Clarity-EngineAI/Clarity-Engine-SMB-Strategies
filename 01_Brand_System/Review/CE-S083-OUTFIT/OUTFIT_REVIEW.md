# Clarity Engine | Outfit review

CE-WEB-TYPE-083-OUTFIT | v1.0 | Review | 10 October 2026, Pacific/Auckland

Purpose: assess Outfit before defining the website revision. Authority: Brad's current review request. Inputs: CE-S081-FONT free-font proposal, CE-S079 hierarchy, preserved v6 copy and current official font sources. Approval authority: Brad Friis. Outfit selection, revision scope and master adoption: STATUS: NOT CONFIRMED.

## Recommendation

Recommend **Outfit Regular 400 for the main headings**, paired with the already confirmed **Instrument Sans** for ordinary copy. [Open the saved specimen](SPECIMEN.html).

- Outfit's rounded shapes and single-storey lowercase `a` give the headings a clear, approachable character. Regular has enough presence at the tested large sizes.
- Instrument Sans reads comfortably in the supporting copy. Both families are sans serif, so their contrast is restrained. Size, spacing and placement will need to carry the hierarchy.
- The same-text samples support retaining Instrument Sans for ordinary copy. Outfit also works in short labels; a blanket substitution across every paragraph would need separate review.
- Outfit is a suitable free alternative, not a visual match for PP Frama. Keeping the old size and line-break assumptions produces awkward short final lines.

These are design judgements from the specimen, not participant feedback or final website acceptance.

## The main trade-off

In this specimen, the existing hero takes four lines at 1440 px, five at 768 px and seven at 390 px. The desktop example leaves “Business.” alone; the tablet example leaves “AI.” alone after the first phrase. Those breaks need attention in a later revision. Do not solve them by stretching letters or automatically making the font heavier.

The specimen uses a 71.28 px desktop heading, a 64 px tablet heading and a 40 px phone heading. The tablet setting is a review-fixture choice, **not** the reference's recorded 80 px value or a proposed final rule. Its wrapper and spacing are also specimen settings. The counts establish that the text needs fresh fitting; they do not predict final v6 wrapping.

## Font evidence

| Family | Actual review file | Verified adjustable settings | Review setting |
|---|---|---|---|
| Outfit | `review-fonts/Outfit-variable.ttf` | Weight 100 to 900; no width axis | Weight 400; natural width |
| Instrument Sans | `review-fonts/InstrumentSans-variable.ttf` | Weight 400 to 700; width 75 to 100 | Copy 400; prompt 500; width 100% |

The Outfit binary's default weight is 100 and its older names include “Outfit Thin”. Its family name and weight range identify the variable font. The specimen explicitly requests 400 within that range. Do not treat its filename or default as proof that the rendered text is Regular. Binary names/ranges and hashes are saved in [FONT_SOURCE_INDEX.json](FONT_SOURCE_INDEX.json).

Current [Outfit metadata](https://raw.githubusercontent.com/google/fonts/main/ofl/outfit/METADATA.pb) and [Instrument Sans metadata](https://raw.githubusercontent.com/google/fonts/main/ofl/instrumentsans/METADATA.pb) agree with the binary ranges. The published [Outfit licence](https://raw.githubusercontent.com/google/fonts/main/ofl/outfit/OFL.txt) and [Instrument Sans licence](https://raw.githubusercontent.com/google/fonts/main/ofl/instrumentsans/OFL.txt) provide a free use/embedding route subject to their conditions. Each font's full copyright/licence notice is retained beside it.

Only isolated review assets were downloaded. No font was installed, added to the website or selected as a production asset. The specimen loads these local copies and makes no Google Fonts request. The first remote-font preview lacked reliable loading evidence and was replaced before the final captures.

## Checks and limits

- Inspected the official Outfit specimen and the local pairing at 1440, 768 and 390 px. Saved all three full-page screenshots. Browser resource evidence shows both local font files requested; computed heading weight is 400 and Instrument copy width is 100%.
- No horizontal document overflow was measured at those widths. Visually checked large headings, ordinary copy, short labels, numbers and Māori macrons. Direct character-map checks confirm the tested letters/macrons/numbers exist in both font files.
- Compared Instrument control labels at 400 and 500. Recommend retaining reference weight 400 as the starting point if the later scope includes controls. This is a recommendation, not approval of that weight or a change to the earlier proposal.
- This is an isolated font specimen. No controlled comparison against PP Frama, production web-font optimisation, 320/1024 px website check, cross-browser/device audit, screen-reader test, participant trial or final visual acceptance was completed.
- Carry CE-S076's C06/C07/C08 corrections into any later scope review. C12 illustration text, authentic logo/wordmark, navigation, footer and supporting-page mapping remain separate. No revision scope was defined here.

## Saving boundary and next action

“Assess generation and mock form” was active and saving its assessment. This task writes only `CE-S083-OUTFIT/` and uniquely named checkpoint/prompt files. It does not change the form, document tool, existing website, shared manifest, startup pointer, context or Git state. [MANIFEST_UPDATE_PENDING.md](MANIFEST_UPDATE_PENDING.md) holds the update for later reconciliation. Shared indexing remains incomplete.

One next task: Brad reviews the saved Outfit specimen and font recommendation. If selected, define the bounded website revision against the existing correction evidence. The current request does not approve implementation or final brand standards.

Recommended next-session model: gpt-6.1-sol.
Reasoning level: medium.
Reason: Resolve the font choice from the rendered evidence before defining a bounded revision.
Recommendation only; no model switch.

# Clarity Engine | Download-control result

- **Done:** The three corrections are complete in a separate local copy. Your previous four corrections remain accepted. The live form and your answers were untouched.
- **Next:** Brad reviews this result and accepts it or asks for a change.
- **Decision needed:** Are you happy with this isolated local result?

| Correction | Result |
| --- | --- |
| Keep unfinished choices | Each response keeps its own choices when you move between sections. Discard affects that response only. Leaving or reloading warns before unfinished choices are lost. |
| Show saved settings clearly | Each response shows confirmed On or Off and its saved workflows. Unfinished, saving and unconfirmed changes have separate messages. Save answers stays separate. |
| Control slow or older requests | Enable and Disable cannot overlap for one response. Older grants are rejected after settings change or access is revoked. Lost replies need a saved-settings check, with no automatic Enable retry. |

The assistant ran the tests using made-up responses. The phone and desktop screens were inspected. [Checks and limits](CHECKS.json) and [technical background](BACKGROUND.md) hold the detail.

**Recommendation:** Accept this isolated result, then separately coordinate any live update. The reason is that the choices, confirmation and request order now passed neutral checks. The trade-off is a brief review step when saved settings have changed or a reply is uncertain.

Please look for a missing behaviour or a confusing responsibility in the three rows above. You do not need to run the test plan. Acceptance covers this local result only. It does not apply the changes to your live form or enable anyone's actual downloads.

The [reviewed patch](DOWNLOAD_CONTROLS.patch) is ready for a separately agreed application step. The [private save receipt](SAVE_RECEIPT.md) records the saved scope and verification. Full application copies, databases and screenshots remain local.

# Clarity Engine local permission corrections

Decision D-FIX-145-b6e3. Brad Friis, 14 October 2026, Pacific/Auckland. APPROVED for bounded local implementation and invented-information testing only.

Direct instruction: “I approve implementing these local fixes and testing them with invented information? Real-client use remains a separate decision. The changes must enforce permissions consistently while preserving private records and recovery.”

Scope: R04/R05 and every caller in S144 BACKGROUND_REVIEW.md. Preserve originals, private answers/history, current features and managed recovery. No real-client use, wording/master approval, installation, settings, permission expansion, new framework, migration, hosted deployment or wider implementation. Previous source review is evidence; revised application and result remain Review. Sole writer/saver is root; no subagents.

Implementation plan: add a single source-sharing decision reused by assigned visibility; gate respondent returns using their current assignment agreement, valid assignment terms, notes/sharing and both restriction sources. Add denied and re-agreed HTTP checks plus private recovery checks. Verify original runtime/evidence unchanged.

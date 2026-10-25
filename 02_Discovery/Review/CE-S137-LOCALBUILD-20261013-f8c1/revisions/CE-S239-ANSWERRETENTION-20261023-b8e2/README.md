# Clarity Engine answer retention correction

CE-ANSWERRETENTION-239 v0.1 Review, 23 October 2026. Source-only change package for the checked local form; no installed-copy or client release.

Apply SOURCE_CHANGES.patch only to the exact web/app.js baseline in SOURCE_IDENTITY.json. Keep originals. Copy the supplied test_question_retention.cjs to the source root, then run it with Node. It extracts production question handlers into a minimal simulated form; it is not a native browser or accessibility test. The before source loses a new answer when its status is selected. The corrected source retains it and updates the displayed status while typing or clearing.

The two changes keep the latest answer when status changes and keep the visible status aligned with typed input. Existing permission, save, source-check and instruction-template paths stay intact. No new dependency. Full original app, private data, keys and recovery remain separate local prerequisites.

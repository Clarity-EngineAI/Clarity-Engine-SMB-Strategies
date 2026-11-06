# Clarity Engine verification attempts

The first final verifier incorrectly required the manifest number 2.23 in every navigation file. PROJECT_CONTEXT correctly uses its own version 1.22. All shared writes and readbacks had already succeeded; the verifier stopped before saving CHECKS.json.

The assertion was narrowed to manifest references in the manifest, checkpoint, prompt, next pointer and index, with a separate context-version assertion. Verification resumed using saved pre-write copies. No shared mutation was replayed. The final result is recorded in CHECKS.json.

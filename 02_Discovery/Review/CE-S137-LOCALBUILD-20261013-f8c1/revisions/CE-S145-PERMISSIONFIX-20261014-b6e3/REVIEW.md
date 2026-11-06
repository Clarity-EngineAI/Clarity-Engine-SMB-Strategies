# Clarity Engine permission checks

The local fixes are complete and passed testing with invented information.

- Shared business details and copied workflows are held when the source agreement is out of date, permission is withdrawn or limits need review. Opening, refreshing and save responses follow the same check.
- Respondent answers are returned only when their current agreement, notes and sharing choices, and both sets of recorded limits permit it. A denied response contains no answers.
- Private answers, earlier versions and recovery remain available within their existing access rules. Re-agreement restores only the selected scope.

All 66 regression test cases passed. A focused browser check also confirmed private staff answers remain visible while source information is held. Existing running services were preserved; a normal restart is needed for those processes to load the corrected server.

Next: review the [tested result and limits](BACKGROUND_REVIEW.md) alongside the [remaining client-handling gaps](../CE-S143-PREREAL-20261013-7b2e/READINESS_REVIEW.md). Real-client use remains a separate decision.

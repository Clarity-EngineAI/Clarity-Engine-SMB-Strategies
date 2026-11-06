# Clarity Engine | Claude guide test result

- **Done:** Tested both full guides, their instruction copies, source facts, links and available application paths. No guides or accounts were changed.
- **Next:** Brad reviews the findings and agrees a bounded repair scope.
- **Decision needed:** None to finish this audit. Repairs and exact guide acceptance remain separate decisions.

The saved guide content mostly agrees. The connection from form answers and supplied files to the finished guides is incomplete, so I cannot say all the wiring works.

The main gaps are:

- A failed save can leave an unconfirmed answer visible. Fix the save rollback first, then check that the current view and reopened record agree after a simulated failure.
- An answer meaning “no extra limits” blocks preparation. Add an explicit choice while keeping unknown or specific restrictions on hold.
- A listed file is not a received, checked file. Add receipt and permission checks before connecting prepared content to the guides.
- Instruction previews can be marked complete above the agreed length. Check the entire final text, including existing wording, for each account and Project.
- The full form-to-guide connection and stable separate person/Project runs still need a bounded implementation and test.

I also found two small documentation issues: two supporting source sections are missing from the retention map, and one sentence describes a prepared answer as current form contents. Both are proposed corrections, not completed repairs.

What passed: exact instruction copies, local links, selected source files and the workshop figures. Existing application tests: 38 of 39 passed; one failed because this Python environment lacks its PNG converter. That failure is recorded separately from guide defects.

What remains untested: isolated prompt responses, the complete form-to-guide flow, visible guide use, print, beginner understanding and live Claude setup. Normal file openings queued, and direct viewing was blocked. No workaround or account change was attempted.

Recommendation: resolve save integrity, permission state, file receipt and full-text checks before building/testing the remaining guide connection. This keeps the repair small and testable; it delays a complete-flow result until those foundations and the exact guide review are settled.

Review [the exact fixes](FINDINGS_AND_FIXES.md) for the proposed scope, responsible person and clear retest for each gap. Look for anything missing, a repair that changes more than needed, or an unrealistic responsibility. Testing does not approve those repairs, accept the guides, permit live account changes or permit publication.

Recommended next-session model: gpt-6.1-sol.
Reasoning level: high.
Reason: Review the reproduced failures and agree the smallest repair scope while keeping acceptance and live actions separate.

Resume Clarity Engine from 00_Governance/NEXT_SESSION.md.

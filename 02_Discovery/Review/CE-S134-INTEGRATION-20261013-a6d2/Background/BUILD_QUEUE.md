# Clarity Engine form build queue

## Owner and staff confidentiality

Requirement ID: CE-FORM-PRIVACY-01.
Date: 13 October 2026, Pacific/Auckland.
Decision: requirement approved in the side conversation; implementation QUEUED.
Scope: reusable form design. No actual client information use or software implementation is authorised by this entry.

Brad's instruction: “owner answers stay private by default, with separate staff copies containing only explicitly approved sections. needs to be recorded in the build queue”.

### Required behaviour

- Keep owner answers private by default. Store the full owner record where only authorised readers can access it. A name or role recorded in a workflow grants no access.
- Create separate staff copies containing only the sections explicitly approved for that recipient and use. Record the applicable source version and sharing decision. Missing or unclear permission holds the affected copy.
- Exclude private owner information from the entire staff file, including hidden controls, embedded data, scripts, earlier answers and history. Hiding information on screen is insufficient.
- Apply the same restrictions before preparing reports, diagrams, downloads or AI inputs. Filtering a finished output alone is insufficient.
- Keep staff confidentiality choices and business sharing authority separate. Do not override staff restrictions through an owner-sharing choice.
- Returning staff answers must not overwrite private owner answers automatically. Preserve versions and flag conflicts for authorised review.

### Checks before client use

Use neutral test records with clearly identifiable private owner text. Confirm that it is absent from each staff copy and its underlying data, history and permitted outputs. Check recipient-specific inclusion, withheld or changed permission, and returning corrections. Verify the chosen storage/access method separately. No implementation or security test has been completed by recording this requirement.

### Main-thread continuation

Carry CE-FORM-PRIVACY-01 into the implementation plan and test checklist before building. The delivery method and first build scope remain to be agreed. This side conversation adds only this local queue file; it changes no shared manifest, source form, Git state, permissions or configuration. Include this requirement and file path in the final paste-ready prompt.

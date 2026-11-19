# CE-MACHINE-090 | Internal review record

- Asset: Clarity Engine - The Machine.
- Version/status: 0.1 Review.
- Task: CE-MACHINE-090 / CE-S090-MACHINE.
- Date: 10 October 2026, Pacific/Auckland.
- Owner and master approval authority: Brad Friis.
- Purpose: a beginner-readable, linked map of the whole business AI setup method, its component relationships and its current limits.
- Location: `06_Project_Architecture/The_Machine/`.
- Authority: the current user request authorises creating the diagram, Clarity Engine branding, linked detail pages and saving to GitHub without conflicts with other sessions. It does not adopt new master standards, enable a connection, merge a branch or publish a website.
- Content/design approval: STATUS: NOT CONFIRMED. Next action: Brad reviews the diagram and requests corrections.
- Dependencies: the existing bounded CE-003 architecture, manifest D03-D05/D20/D23/D97, current library structure and current pack/tool evidence. CE-006+ and other build/release gates are unchanged.

## Scope interpretation

“Each component” means the whole Clarity Engine business setup method, rather than just the local pack tool's software files. The overview shows five plain-language activities. Detail pages show the data path, optional modules, human checks, handover relationships, all twelve library areas and current availability. Library areas and master-build tasks are not represented as mandatory client workshops.

The reader-facing PDF has no provenance or approval labels. Page 8 preserves truthful limits on availability. This record carries the actual asset state. No confidential client answers, pilot names, credentials or copied client records are included.

## Source and coverage map

Checked in the authoritative local workspace on 10 October 2026. These are project-relative source routes, not a claim that every source has already been committed to GitHub. SHA-256 fingerprints are in `SOURCE_RECORD.json`.

| Pages | Source | Coverage |
|---|---|---|
| 1, 2, 5, 6 | `00_Governance/CE-003_ARCHITECTURE_ASSESSMENT.md`, sections 2, 3, 4.1, 6-6.2; manifest D20 | Required outcomes, selected modules, early practice/testing, manual fallback, change/re-entry, three-part record relationships |
| 2 | `02_Discovery/CE-004_DISCOVERY_BASELINE.md`; `03_Security/CE-004_SECURITY_BASELINE.md`; manifest D05/D23 | Business-first discovery, permitted handling, outcome comparison and stop/re-entry |
| 3 | `AGENTS.md`; CE-003 sections 2/3/6; `04_Memory_and_Knowledge/Review/CE-005-PACK-PROC/CE-PACK_SOURCE_AND_PLACEMENT.md` | Originals/copies, minimum information, source authority, memory limits, workspace choices, proposed/installed/tested distinction; P1 remains Review |
| 4, 5 | CE-003 sections 3/6/6.1/6.2; manifest CE-010/CE-011/CE-015-CE-018 | Optional connections, templates, finance controls, human checking and scoped release |
| 6 | Manifest D04; CE-003 section 6; `00_Governance/CE-005_SERVICE_AND_DISCOVERY_PLAN.md`, package/learning sections | Approved three-part package; proposed service detail kept distinct from finished shells |
| 7 | `AGENTS.md`, library areas; manifest task table | All 00-11 library areas; reusable/client separation |
| 8 | Manifest header/2.1/task table; `00_Governance/NEXT_SESSION.md`; `08_Workflows_and_Prompts/Discovery_Pack_Tool/README.md` | Current forms/packs/tool, blocked live generation, missing actual-control/use evidence |
| All | `01_Brand_System/CE-012_DOCUMENT_STYLE_GUIDE.md`, sections 2-4/6.6; D97; supplied existing logo | Existing palette and restrained page styling as review input, 11 pt essential labels, selectable text, logo preserved; no new brand standard adopted |

### Master task trace

| Tasks | Diagram coverage |
|---|---|
| CE-001, CE-002 | Governance/library foundation; source evidence in this background record |
| CE-003 | Whole-solution route and component boundaries |
| CE-004, CE-005 | Discovery and safeguards, page 2 |
| CE-006, CE-007, CE-008 | Sources, instructions and workspace, page 3 |
| CE-009 | Delivery route across pages 1-6; not an executable or approved full programme |
| CE-010, CE-011 | Optional connections and useful work, pages 3-4 |
| CE-012, CE-013 | Brand/template inputs, pages 4 and 7 |
| CE-014 | Three-part handover, page 6 |
| CE-015, CE-016, CE-017, CE-018 | Checks, upkeep, independent use and scoped handover/release, page 5 |

## Design and review checks

The PDF is A4 landscape with selectable text, 11 pt or larger essential content, an unchanged existing mark, five overview boxes, labelled detailed flows, seven visible return links and PDF bookmarks. A text equivalent in `README.md` supports small screens and readers who prefer text. Helvetica is the offline document fallback; this does not choose a final master font or change the separate website font decision.

Verification results and limits are saved in `VERIFICATION.json`. All eight rendered pages must be visually inspected, internal targets resolved and README anchors checked before delivery. No participant trial, physical print, full screen-reader/reading-order assessment or physical-device check is claimed. The PDF is not a tagged accessible PDF; the structured text alternative is provided.

## Save and concurrency policy

Work is isolated in a managed Git worktree and a unique `codex/` branch from the checked remote main. Only the new diagram folder and this task's uniquely named checkpoint/prompt are staged. Other sessions' existing working files, the root README and shared governance changes are excluded from the GitHub commit. The authoritative local governance records receive additive, byte-guarded close-out updates with snapshots; previous session briefings and approval gates are retained.

Check remote main immediately before push and mergeability after creating a draft pull request. No force push, reset, automatic merge or clean-up of other work. This establishes the observed state at save time; future edits by other sessions can still require reconciliation.

# Clarity Engine master library

This repository backs up the authoritative local Clarity Engine master library.

## Source of truth

The authoritative working folder is:

`/Users/admin/Developer/____Clarity Engine Business Setup`

GitHub provides version history and off-device backup. It does not replace the local source of truth.

## Start here

Project operating instructions live in [`AGENTS.md`](AGENTS.md). Current build decisions and task status live in [`00_Governance/PROJECT_MANIFEST.md`](00_Governance/PROJECT_MANIFEST.md).

To continue in a fresh chat, use:

> Resume Clarity Engine from 00_Governance/NEXT_SESSION.md.

[`NEXT_SESSION.md`](00_Governance/NEXT_SESSION.md) points to one full prompt and checkpoint. [`NEXT_SESSION_MANIFEST.md`](00_Governance/NEXT_SESSION_MANIFEST.md) keeps the prompt history. [`PROJECT_CONTEXT.md`](04_Memory_and_Knowledge/PROJECT_CONTEXT.md) routes the task to relevant source sections, so new sessions do not need to load every report.

After each substantive task, save a checkpoint and full restart prompt, append the prompt index, update the latest pointer and build manifest, then check the saved paths and statuses. This works through local files; it does not automatically transfer chat memory or run a future session.

The older `LIve files/PROJECT_MANIFEST.md` is a historical draft. Use the manifest in `00_Governance` for current work.

## Library

- `00_Governance`: decisions, controls, registers and the living project manifest
- `01_Brand_System`: approved brand rules and reusable design assets
- `02_Discovery`: business discovery methods and reusable worksheets
- `03_Security`: privacy, access and security controls
- `04_Memory_and_Knowledge`: knowledge-source and memory guidance
- `05_Instruction_Generators`: reusable instruction builders
- `06_Project_Architecture`: project boundaries and structure
- `07_Integrations`: integration intake, permissions and recovery
- `08_Workflows_and_Prompts`: approved workflows and prompt assets
- `09_Document_Templates`: reusable document templates
- `10_Deployment_and_Testing`: deployment, acceptance and assurance tests
- `11_Training_and_Adoption`: training and adoption materials

## Controls

- Read `00_Governance/PROJECT_MANIFEST.md` before starting work.
- Keep reusable Clarity Engine material separate from client information.
- Never commit secrets, credentials or private client data.
- Treat drafts as drafts until Brad Friis approves them.
- Preserve original source files until their provenance and destination are confirmed.

## Current migration note

Legacy source files remain at the repository root, in `LIve files` and in `Archive` until CE-002 records duplicates, provenance and approved destinations. Do not move or delete them yet.

CE-002 review is saved in [`Source_Review/CE-002_SOURCE_RECONCILIATION.md`](00_Governance/Source_Review/CE-002_SOURCE_RECONCILIATION.md), with fingerprints in its companion JSON inventory. Review completion is not migration approval. The existing ignore rules exclude the legacy sources and ZIPs from Git backup by default; preserve them independently until a backup and migration decision is recorded.

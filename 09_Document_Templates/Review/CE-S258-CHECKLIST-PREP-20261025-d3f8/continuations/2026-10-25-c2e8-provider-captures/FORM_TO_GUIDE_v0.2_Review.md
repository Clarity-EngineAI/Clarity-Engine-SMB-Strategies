# Clarity Engine | From the main form to the setup guide

CE-GUIDE-261 v0.2 Review. 25 October 2026. Internal field contract, not a changed form or working connection.

## Current clarification

Brad confirmed that account instructions, each Project’s instructions and any agreed additional skill instructions come from the main form. Common starter rules are combined with permitted current client answers into a single reviewed output. [Instruction sources, proposed fields and length checks](INSTRUCTION_SOURCE_AND_LIMITS.md) extend this contract without changing the live form. Account/Project ceilings are 8,000/5,000 characters, subject to any lower verified product limit; an unknown product limit holds client delivery. Receipt, permission, preparation and acceptance fields below remain unchanged.

## Agreed sequence

Brad approved the completion brief and change map, then confirmed: define fields and destinations now; build compact Mac and Windows Claude Desktop Pro or Max examples with all ten controls; connect the live form only after he reviews the examples. He also confirmed that the main form records collection of brand assets, email samples and related material. D-GUIDEBUILD-261-b6d2. This authorises the local examples and connection specification, not account changes, analysis of actual emails, a live form integration or client issue.

The main form is the source of answers and collection status. Preparation turns permitted answers/material into checked instructions, voice guidance, brand guidance and a selected task. The guide explains how to apply that prepared pack. It does not repeat discovery or collect files from the guide reader.

## Fields and destinations

Existing paths below are checked source candidates, not proof of a populated response or permission. `answers` uses dotted IDs as literal dictionary keys: `record.answers['business.name'].value`, alongside `.state`. New `guide.*` names describe proposed preparation fields. They are not added to the live record. Keep the current assembler's canonical `{{business.name}}` and `{{project.name}}` syntax; do not change its token rules.

| Field to retain or prepare | Existing source or gap | Preparation/check | Guide destination |
| --- | --- | --- | --- |
| Business name and work | `answers.business.name`, `answers.business.work` | Current answered values; preserve macrons | Opening; company file; task context |
| Intended guide reader | `instruction_setup.target.user`; relevant `people[]` | Explicitly choose reader; never choose first person | Opening and help/check responsibilities |
| Tool and account | `tools[]`, `instruction_setup.target.tool_id/account_id/account_label` | Selected work account, current permission, Pro or Max confirmed | Opening; step 1; account instructions target |
| `guide.platform` | New preparation detail | Mac or Windows, OS/app version and interface language | Edition, launcher, folder directions, paste keys |
| `guide.interface` | New preparation detail | Combined/older conversation layout separately from Account/Your Claude Settings layout; check selected account | Steps 3, 4, 6, Projects; mismatch help |
| Account preferences | Reviewed `instruction_setup.bindings` and existing overall preview | Account-safe language, units, explanation and behaviour only; preserve existing text; exact-copy review | Step 4's single copy block and matching supplied TXT |
| Workspace location/tree | Storage answers are candidates only; new `guide.workspace` | Exact OS-specific permitted location, folder scope, owner/readers; original files retained | Steps 2 and 6; file list; save routes |
| Profile/company/information rules | Prepared from current permitted form answers and selected materials | Named checked files with versions, owner, source revision and rules | Step 7; small known-value reading check |
| `guide.materials.brand_collection` | `materials[]` has name/kind/version/location; full receipt fields missing | Confirm actual receipt of logo variants, style guide, fonts, templates and suitable examples as relevant. Record missing/withheld/not needed separately | Opening readiness summary; step 7 and Documents use only selected prepared items |
| `guide.materials.email_collection` | No dedicated verified receipt/analysis field; writing answers are only candidates | Confirm actual received copies and their reader/audience coverage, permission to analyse, redaction and protected location | Preparation only. Guide sees resulting voice filename/version/readiness, never raw emails |
| `guide.materials.other_collection` | `materials[]`; CE-Q08-18 asks which copies could be provided | Record received document/template/example copies separately from a promise to provide them | Prepared files and relevant task only |
| Accepted writing/email voice | `project.voice` candidates and reviewed instruction bindings; prepared voice file required | Distinguish observations from stated preferences and assumptions. Test representative writing; person accepts exact version | Step 7; step 9 comparison; writing reference prompts |
| Accepted visual brand guidance | Prepared guide and selected assets; separate from writing voice | Confirm exact version, usable logo/font rights and supported templates. Collection alone is insufficient | Documents/slides reference and output checks |
| Prepared first task | Selected `workflows[]`/`improvements[]`, then new `guide.first_task` | Audience, frequency, inputs, permitted sources, freshness, output, checker, expected answer and exclusions; no invented current facts | Step 8 and its copy block |
| Project brief/instructions | Selected target project, reviewed project bindings/preview | Name, purpose, scope, readers, source files, exact instructions and save destination | Projects, separate tenth tick; project update prompt |
| Capability/privacy/memory choices | Current terms/restrictions plus new checked setup plan | Record each exact decision, who can authorise it and whether waiting; do not default to enabling | Step 3; safety; Projects memory check |
| Connections and allowed actions | Selected tool/accounts, terms and new `guide.connections` | Not included / waiting / included; named service, account, allowed reads/writes, technical restriction check | Step 5, commands and troubleshooting |
| Help/checker/change authority | Selected people and current action-specific agreement | Who helps, who checks output and who approves file/settings changes | Opening, pause instructions, step 8/9 and final checks |
| Completion applicability | New `guide.step_states` keyed by original IDs | Required/optional/not included/waiting, reason in background, short reader instruction | Nine-step progress plus independent Projects tick |
| Source/version/permission/release record | Existing record revision and current terms plus new preparation record | Recheck immediately before preparation and issue; release records exact pack/steps/presentation versions | Internal background only; edition/check date in guide |

## Collection record

For each brand asset, email series, document, template or other item, retain:

- Stable item ID; purpose; owner; display filename; version/date; protected location; byte size/type and fingerprint when received.
- Collection state: requested, received, missing, withheld, not needed or unknown. Who confirmed receipt, when and what was actually checked. A link or promise alone is not receipt.
- Permission state and evidence for each use: receive/store, analyse, process in the chosen AI tool, reproduce in an output, share with the named reader. These are separate choices. Record exclusions, redactions and retention/deletion arrangements; never perform deletion from a status change alone.
- Preparation state: not started, needs review, tested, accepted or held. Record exact resulting voice/brand/instruction versions, acceptance person/date/evidence and follow-up owner.
- Current response revision and terms fingerprint. Changed answers, withdrawn permission, a new file or changed terms invalidate affected preparation checks.

Email collection records the representative series actually received and the kinds of writing it covers. It has no fixed mandatory sample count. Sampling and analysis require their own permission. Do not search Sent, use unrelated messages or infer a person's voice from a tone preference. Keep raw samples out of guide HTML, browser storage, logs, reusable masters and GitHub. Deliver only minimum checked voice rules and any separately permitted short example. A brand logo's availability does not establish permission to embed it, and a collected font is not automatically licensed.

## Holds and missing answers

Required unanswered, unknown, declined, deferred, conflicting, stale or unpermitted inputs hold the affected personalised step/output. Optional omission needs a recorded choice; display Not included or Waiting plainly. Never fill gaps with plausible details. Route follow-up to the preparation owner; no second interview in the guide. File references are data and grant no automatic fetch, upload, folder access or analysis authority.

The example's neutral identities and materials demonstrate these destinations. Internal pack states are simulated for illustration and do not represent real collection, accepted client voice/brand or authority to change an account. The reader page contains no provenance/status labels; this record and filenames own those facts.

## Later connection acceptance checks

After example review, scope the assembly method and live connection separately. Before release test two separate neutral records, exact answer/revision/permission binding, changed/revoked terms, unavailable/withheld files, safe literal escaping, cross-client separation, file rights/type/size, changed product steps and unchanged unrelated content. Keep issued copies immutable; never silently update or inherit completion for changed steps. No live endpoint, upload service, automatic analysis, schedule or provider call has been built here.

## Checked sources

- `02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/model.py`: managed record shape and `materials` whitelist (id, name, kind, version, location).
- Same directory, `instruction_templates.py`: target selection, canonical token rules, source snapshot, permission/review fingerprints and literal answer IDs.
- Same directory, `full-questions.json`: CE-Q08-18 distinguishes copies that could be provided; CE-Q12-02 records voice-help interest, not receipt or analysis permission.
- `00_Governance/Reviews/CE-S232-INSTRUCTION-TEMPLATES-20261023-c9e5/FORM_FIELD_MAP_v0.1_Review.json`: existing/related/missing fields and exact canonical placeholder rules.
- S260 completion brief, full source/action map and generation method, preserved unchanged. Exact source paths, original-content comparisons and built examples stay local under the existing rights/privacy boundary.

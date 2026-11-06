# Clarity Engine blueprint background index

Internal asset CE-DISCOVERY-BLUEPRINT-117 v1.0 Review. Planning under D128. Approval and build gates are recorded in [ASSET_RECORD.md](ASSET_RECORD.md).

## Read the design

- [Review](../REVIEW.md), [combined conditions](../CONDITIONS_REVIEW.md) and [evidence/output requirements](../EVIDENCE_OUTPUT_REVIEW.md).
- [Original question map](FIELD_MAP.md). Each target is an exact source-definition facet, not an extra question to ask.
- [Beginner/facilitator read-through](BEGINNER_READTHROUGH.md).
- [All baseline headings](BASELINE_REVIEW.md) and [saved copies/preservation requirements](DELIVERY_AND_PRESERVATION.md).
- [Forty planning cases](CASE_REVIEW.md), [saved checks](CHECKS.json) and [check attempts/corrections](CHECK_ATTEMPTS.md).

## Inspect individual records

| Record | Contents |
| --- | --- |
| [SOURCE_FIELD_MAP.json](SOURCE_FIELD_MAP.json) | All 2,447 original occurrences, exact definitions, fingerprints, locators, source context, target and preservation rules |
| [TARGET_FACETS.json](TARGET_FACETS.json) | 722 distinct source/control variants, meanings, neutral questions, audience/part, exact combined conditions, controls, reuse, evidence/output links and exclusions |
| [MODULES.json](MODULES.json) | 19 shared modules, relevance, evidence, responsible roles and section links |
| [SHARED_RECORD_FIELDS.json](SHARED_RECORD_FIELDS.json) | 32 required shared record contracts, with purpose, contents, control, relevance, evidence, sections and owner |
| [ACTIVITY_EXTENSION_FIELDS.json](ACTIVITY_EXTENSION_FIELDS.json) | 39 booking, stock, job/service, recurring, customer and promotion detail fields under C10-C15 |
| [DYNAMIC_FIELD_MAP.json](DYNAMIC_FIELD_MAP.json) | 64 original runtime metadata/control paths, including owner step fields, review, archives and linked history |
| [REPEAT_CONTRACTS.json](REPEAT_CONTRACTS.json) | Full/owner/staff source repeats and target identity/link/preservation requirements |
| [ORIGINAL_160_TARGETS.json](ORIGINAL_160_TARGETS.json) | All original S111 routes, S112 preservation destinations and current target facets/dynamic controls |
| [PROPOSAL_AND_NAME_MAP.json](PROPOSAL_AND_NAME_MAP.json) | 160 proposal and 437 separate name-audit rows with constrained treatment and target links |
| [RECONCILIATION_TRACE.json](RECONCILIATION_TRACE.json) | RC01-RC29 treatment, shared fields and case links |
| [CONDITION_VOCABULARY.json](CONDITION_VOCABULARY.json) | Every scoped condition and missing-fact treatment |
| [EVIDENCE_MINIMUMS.json](EVIDENCE_MINIMUMS.json) | All 12 exact S114 evidence minimums, timing and responsible owner |
| [BASELINE_COVERAGE.json](BASELINE_COVERAGE.json) | All DIS01-DIS10, S01-S10 and R01-R08 source and minimum shared field links |
| [RISK_TRIGGER_CONTRACTS.json](RISK_TRIGGER_CONTRACTS.json) | All eight exact trigger conditions, evidence, combined restrictions and responsible owner routes |
| [OUTPUT_SECTION_MAP.json](OUTPUT_SECTION_MAP.json) | All 19 exact section dependencies, potential source inputs, shared/extension records, partial/hold behaviour and next checks |
| [PLANNING_CASES.json](PLANNING_CASES.json) | Twenty inherited and twenty added case conditions/fields/expected results; planning check type and limits |
| [SOURCE_FINGERPRINTS.json](SOURCE_FINGERPRINTS.json) and [SUPPORTING_SOURCE_FINGERPRINTS.json](SUPPORTING_SOURCE_FINGERPRINTS.json) | Checked 17 source and 15 supporting file identities |

The local build_blueprint.py, extend_contract.py, conditions_and_cases.py and complete_trace.py produce planning records only. They do not build or execute forms or process client answers. Run the first four stages in order if rebuilding the isolated evidence, then verify_review.py. Do not replay governance close-out. The governance folder stores pre-write copies and the bounded close-out readback record.

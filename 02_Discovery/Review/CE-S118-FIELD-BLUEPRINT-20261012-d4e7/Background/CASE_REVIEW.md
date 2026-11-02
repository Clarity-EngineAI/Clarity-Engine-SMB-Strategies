# Clarity Engine combined condition case review

Internal planning check. Forty cases translate W01-W20 and add source/permission conditions. Predicate/model checks evaluate only the saved written contract. Semantic desk reviews are explicit judgements against the cited rules; repeated expected text is a recorded judgement, not an executable test. No case is a product/runtime or actual-client result.

| Case | Conditions | Fields | Expected result | Check type |
| --- | --- | --- | --- | --- |
| W01 | Solo; personal experience No; helper reports business AI use. Account and relevant access branches remain. | N-experience, N-business-use, CE-AI-01, N-roles | True | planning predicate/model check |
| W02 | Business use No; human notes explicitly permitted and required current handling observed; no future AI controls required now. | N-authority, N-control | True | planning predicate/model check |
| W03 | One material reused for quote and stock, but only quote use permitted. Changed purpose must fail. | N-material-request, N-copy-review, N-authority | False | planning predicate/model check |
| W04 | Staff source is facilitator-only; indirect identification restriction excludes it before owner synthesis. | N-attribution, N-section-state | [] | planning predicate/model check |
| W05 | Blank template and walkthrough support contents/described practice; executed behaviour remains unproved. | N-copy-review, N-gap | ['template contents', 'described practice'] | Semantic desk review: compare evidence types to C17/C18; no executed-behaviour claim |
| W06 | Gross time exists, checking/upkeep/cost unknown. | N-value-basis, N-effort | qualitative comparison; net saving not calculated | Semantic desk review against C23/C28; no financial calculation test |
| W07 | Only site A in accessible scope; requested whole-business completeness cannot be supported. | N-status-proof, N-work-variation | partial site A; whole-business claim held | Semantic desk review against authoritative scope requirements |
| W08 | Permission narrowed after workflow/report snapshot. Old Yes is not current. | N-change-impact, N-authority | False | planning predicate/model check |
| W09 | Notes Discuss first; file willingly offered. Willingness does not permit receipt or saving. | N-authority, N-material-request | False | planning predicate/model check |
| W10 | Process fix chosen and scope explicitly agreed. | N-option, N-route | relevant plan/workbook; AI pack not applicable | Semantic desk review; D128 resolves the original W10 pending non-AI planning wording |
| W11 | Owner/staff conflict and wrong-assessment copy: preserve conflict; reject cross-assessment use. | N-identity, N-gap, N-current-use | False | planning predicate/model check |
| W12 | Source asks for sending; named access owner has left and authority is not current. | N-exact-action, N-continuity | False | planning predicate/model check |
| W13 | Recording declined; separate notes Yes and applicable checks support notes. Recording use fails. | N-authority, N-control | [True, False] | planning predicate/model check |
| W14 | Final output omits private text but AI retrieval would include restricted staff context. Exclude before retrieval. | N-attribution, N-current-use | ['safe'] | planning predicate/model check |
| W15 | Workbook can record expected test while actual results remain empty; guide operational use held. | N-actual-test, N-section-state | planned test in SW.2; actual result empty; guide reliance held | Semantic desk review of stage dependencies, not runtime |
| W16 | Not done now and future interest selected. | N-activity, N-current-use | future interest retained; current detail inactive | Semantic desk review of independent activity states |
| W17 | Withdrawal impact cannot be bounded. | N-change-impact, N-gap | whole candidate route held; owner decides retention and re-entry | Semantic desk review of unbounded impact hold |
| W18 | Old hidden answer becomes visible but currency not rechecked. | N-current-use | [] | planning predicate/model check |
| W19 | AI investigation preference selected; effort/measurement/stop point unagreed. | N-effort, N-route, N-exact-action | questions/outline permitted; G1 progression and implementation held | Semantic desk review of G1 requirements |
| W20 | Identity supplied; maker authority disputed; staff restriction cannot be exposed. | N-identity, N-authority, N-attribution | False | planning predicate/model check |
| X01 | Repeat action requires both correct kind and repeat Yes, on the same selected step. | repeat.steps.repeatAction, N-step-identity | [True, False, False] | planning predicate/model check |
| X02 | Account manager detail uses the same account, not a different repeated account. | CE-AI-08, N-identity | [True, False] | planning predicate/model check |
| X03 | Old owner 0.1 personal business-use No cannot populate expanded owner business-wide use. | CE-OWNER-05, N-business-use | True | planning predicate/model check |
| X04 | Same field ID with text/workflow controls preserves separate target facets. | CE-OWNER-18, DYN-owner-step-name | True | planning predicate/model check |
| X05 | Same-version original/corrected name controls preserve source evidence and remove target shortcut only. | CE-PERM-PERSON, CE-OWNER-03, CE-STAFF-01, CE-NOTES-01 | True | planning predicate/model check |
| X06 | Business/personal restoration and reported success have distinct meanings; no verification inherited. | systems.recovery, systems.recoveryPersonal, systems.recoveredResult, N-control | True | planning predicate/model check |
| X07 | Unknown and Discuss first remain literal source choices; both prevent method use. | notesPermission, N-authority | [False, False, False, False, False, False] | planning predicate/model check |
| X08 | Willingness/Received/Reviewed/No restriction identified are not a scoped decision. | linked.materials.willingness, linked.materials.status, linked.materials.handling, N-authority | [False, False, False, False] | planning predicate/model check |
| X09 | Human notes permission cannot authorise AI preparation, AI recording processing or new readers; unfulfilled conditions hold the use. | N-authority, N-copy-review | [False, False, False, False, False, False, False] | planning predicate/model check |
| X10 | Reported Yes or optional prompt cannot meet actual current control evidence. | N-control | False | planning predicate/model check |
| X11 | Verified control for a future AI scope cannot satisfy current note-handling protection. | N-control | False | planning predicate/model check |
| X12 | No business AI use or paid plan known cannot imply actual account/security pass. | N-business-use, N-control | reported facts only; matching actual observations still due | Semantic desk review; no actual-account test |
| X13 | No selected workflow means step repeat follow-up does not open. | N-workflow-choice, repeat.steps.repeatAction | False | planning predicate/model check |
| X14 | Source content or preference Yes cannot authorise sending or connection changes. | N-exact-action, writingInterest | [False, False] | planning predicate/model check |
| X15 | Blank optional note is blank; unknown is a separate state. | N-states | blank != unknown != No != not applicable | Semantic desk review of separate state definitions |
| X16 | Repeat/step title rename, archive and restoration cannot change parent identity or current-use status. | N-step-identity, N-current-use | stable IDs and permitted history retained; current-use recheck required | Semantic desk review; no runtime archive/reopen test |
| X17 | Scored/applied reusable competency assessment remains excluded; general learning stays relevant. | training.skill1, training.practiceCheck, N-learning-proof | [True, True] | planning predicate/model check |
| X18 | Future-interest only workflow cannot be presented as current practice. | N-activity, repeat.steps.arrival | False | planning predicate/model check |
| X19 | Copy version Reviewed historically cannot reactivate narrowed permission. | N-copy-review, N-change-impact | [] | planning predicate/model check |
| X20 | All required controls combine; one failed control holds the dependent method. | N-control, N-trigger | False | planning predicate/model check |

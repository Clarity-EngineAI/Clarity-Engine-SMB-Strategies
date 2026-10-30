# Clarity Engine | Small guide generation and update method

Internal proposal, CE-CLAUDE-BRIEF-260 v0.1 Review. No generator, form integration or new framework is implemented in G1.

## Start small

Use the existing local HTML approach, with one neutral prepared pack and two platform editions. During G2, manually assemble and record the example from a small set of local text/data files. Avoid a database, portal, cloud service, provider API or new dependency. This makes the first example inspectable; it costs some manual preparation and does not yet prove repeatability.

After G3 acceptance, separately scope G4's small assembly script using existing tools. Only then test automated generation and, separately, any link to the live form. Reusing the existing instruction preview does not mean full guide generation or binary upload already works.

## Four independent versions

| Part | Proposed local record | Contents and responsibility |
| --- | --- | --- |
| Client pack | pack.json plus named supplied text/files in private client area | One business/person/account/project; input roles I01–I09; exact filenames, revisions, answer states, permissions, source freshness, help contact and acceptance. Existing form model stores material references; these must be resolved deliberately. No private data in reusable masters. |
| Product steps | claude-desktop-steps.json | A01–A10 with stable IDs, intent, supported OS/plan/layout variants, labels, prerequisites, file/length limits, destination, check, help, official URL, observation date and verification state. Small Mac/Windows route overrides; no copied full guide per platform. |
| Presentation | guide.html structure, shared CSS and minimal controls | Section order/IDs, Clarity Engine style, responsive navigation, copy/checkbox/print handling and asset references. Keep builder revision distinct if a builder later exists. Neither CSS nor layout contains client facts or account settings. |
| Issued output | release.json plus immutable HTML/PDF if approved | Exact pack/steps/presentation/builder revisions, platform/plan/layout support, check results, issue date, file hashes, reviewer/acceptance, change note, superseded release and affected step IDs. Separate issued-guide version even if sources are unchanged. |

Names describe a future small contract, not actual client files already created. In the first example metadata stays internal. Client page shows only product/platform, edition version/check date, relevant steps/files, help and truthful limitations. Never embed private source paths, refusal reasons or account details in filenames, links or public metadata.

Readable markers and canonical fields use the explicit map in SOURCE_CHANGE_ACTION_MAP.md. Values are escaped plain text once; supplied text cannot execute HTML/scripts or expand another placeholder. A file reference grants neither fetching nor attachment authority. Required gaps hold output, never silently become invented material or generic output.

## A changed button, without rewriting the client's content

Example only: suppose a verified layout moves A04 from Settings → Account to Settings → Your Claude.

1. Record the report and check that variant against current help and authorised screens. Keep the observed old variant; do not alter every account's route based on one report.
2. Revise only A04's relevant variant, check and evidence date. Review dependants s4, fixes, glossary and any index label affected by the wording. No changes to I02 client text, brand/voice files or CSS unless evidence requires them.
3. Find releases that use that step revision/variant. Prepare new affected Mac/Windows editions deliberately. The renderer may regenerate a whole HTML file; that does not mean rewriting every source section.
4. Compare outputs by section. Require unchanged client text and unrelated steps, correct A04 route and working essential navigation/copy/print/checkbox controls. Test on the affected platform. G4 must prove this with a simulation, not merely describe it.
5. Approve a new release and prepare a short what-changed/action note. Old issued/downloaded copies stay unchanged. No automatic sending or silent client update.

If a capability, permission, input limit or file support changes, this may affect client content and task scope too. Hold affected steps, review compatibility and obtain relevant decisions. Never truncate accepted instructions or attach a different file to make a route fit.

## Completion ticks

Each edition/release/user-browser uses its own opaque local key, not a business/person name. Keep all ten original checkbox IDs. Store step revision with completion so a changed instruction cannot inherit an old done tick by position. For G2 use a wholly new namespace; leave the source and existing progress untouched. Show a storage-unavailable message when ticks cannot persist.

Progress does not sync through a Claude account, prove a task succeeded or carry into a new release automatically. G4 may propose explicit reuse of unchanged step completion after review; it must never silently reset, migrate or mix users' progress. Downloaded HTML/browser storage behaviour needs actual browser checks.

## Release and maintenance gates

G1: Brad reviews this exact brief/map and bounded two-edition G2 scope. G2: local neutral example only, with unresolved features honestly held. G3: correct/check and obtain exact result acceptance, including unavailable checks. G4: test two distinct neutral packs; missing/declined/stale/conflicting inputs; macron/long/literal HTML/braces text; file permission/type/size holds; cross-client separation; one changed product step with unrelated output unchanged; old release/progress preserved. Then separately scope live form integration. G5: other providers one at a time after Claude acceptance and repeatability. G6: check before issue, on reported mismatch and any agreed active-session review. No unattended monitoring or monthly automation created.

Existing accepted versions remain frozen. Save only eligible neutral planning/reusable source under CE-130. Private client material, source extracts, logos/fonts and uncertain rights remain excluded. A GitHub save records work; it does not approve a guide or prove complete backup.

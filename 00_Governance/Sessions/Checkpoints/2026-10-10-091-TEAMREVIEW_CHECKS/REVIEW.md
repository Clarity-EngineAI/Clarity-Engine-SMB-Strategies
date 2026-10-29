# Clarity Engine: one-off two-agent material review

Asset: CE-MATERIAL-091-TEAMREVIEW | Version 0.1 | Status: Review
Session: CE-S091-TEAMREVIEW / CE-R091-TEAMREVIEW
Date: 10 October 2026, Pacific/Auckland
Authority: Brad's one-off request, preserved in `AUTHORITY.json`. Brad Friis approves master standards.
Purpose: combine beginner clarity/consistency and source/privacy/approval findings from the current D97 cleaned material. This is an internal review record.

## Outcome and recommendation

Both helpers completed inspect-only reviews. The lead combined their findings and checked key evidence. Five confirmed problems remain in the latest inspected copies. The privacy evidence gap and manual permission safeguards are documented limits, not findings of false promises or unauthorised handling.

Brad should review these findings and identify the bounded response. No reviewed asset was changed by this review. The current request expressly excludes asset changes, dependent tasks and external actions. Prior D97 wording authority is retained without using it to override that restriction in this task.

## Prioritised findings

Priority means order of attention: P1 before affected handling, P2 substantive wording/evidence access, P3 minor consistency/copy. A priority does not supply authority to act.

### E01. P1 before affected handling: actual privacy controls are unverified

**Classification: confirmed evidence gap, not a proven operational failure.**

`03_Security/CE-005_CLIENT_PRIVACY_DRAFT.md:5,9` describes encrypted Google Drive storage, deletion and limited access. `03_Security/Internal/CE-005_PRIVACY_BACKGROUND.md:14-16,24-30` records that the account, encryption method, sharing, recovery and disposal controls have not been inspected. The checking and stop rules are in `03_Security/CE-005_DISCOVERY_HANDLING_DRAFT.md:21-29,45-49,69-75`.

D87 approves the named BOOST pack and wording for 11 October 2026. Preserve that approval. Actual handling checks and participant notes, recording and AI-processing permissions remain separate. Resolve and record the applicable controls before affected collection or transfer under the existing rules. No repeat wording/use approval is requested, and this report does not audit an account, certify compliance or conclude that the commitments are false.

### F01. P2: internal review labels remain on reader-facing website pages

**Classification: confirmed problem. Agent 1; privacy-page portion also Agent 2.**

- `01_Brand_System/Website_Mockup_v6/resources/chatgpt-cheat-sheet.html:9,10`: “correction review pending” and “online v0.3 Review”. Matching labels were found across the five provider resource pages.
- `01_Brand_System/Website_Mockup_v6/setups/chatgpt.html:10,12`: “Clarity Engine / Review” and “correction review pending”. Corresponding wording was found on all five provider setup pages.
- `01_Brand_System/Website_Mockup_v6/privacy.html:1,2,7`: “Website Review”, “review version” and replacement instructions. `guides.html:11` also has the correction-pending notice.

These labels conflict with AGENTS and D97, which put status and production tracking in background records. Suggested correction: move internal review/replacement wording to the existing background records. Preserve the truthful unavailable-delivery explanation, unresolved arrangements, provider/account limits and independent-guidance wording. In particular, keep the substantive privacy explanations at `privacy.html:3-7`; removing status labels must not imply the forms send anything.

### F02. P2: individual completion still assumes a facilitator

**Classification: confirmed problem, narrowed after concurrent corrections. Agent 1.**

`02_Discovery/Client-facing/Full_Discovery/START_HERE.html:11` offers “Fill this in yourself” but still displays “Your facilitator will help check anything unclear” fourteen times, plus “The facilitator now works through the setup checks” and “The facilitator helps explain the options”. Matching authoring sources: `02_Discovery/Internal/Full_Discovery/QUESTIONS.json:205,210-288,670`.

An owner working alone needs a clear next action. Suggested correction: give a short individual route, such as recording “I don't know yet” and leaving the affected check for Brad. Keep human checks, uncertainty and held-work boundaries. Put facilitator administration in linked background notes. The earlier plan read-back issue was corrected during this review and is excluded from this finding.

### F03. P2: three privacy evidence links are broken

**Classification: confirmed problem. Agent 2; independently checked by lead.**

All three relative links at `03_Security/Internal/CE-005_PRIVACY_BACKGROUND.md:18` resolve to absent locations. A reader following the privacy document's background link cannot reach these supporting rules and authority.

Suggested targets, relative to that background file:

- Handling: `../CE-005_DISCOVERY_HANDLING_DRAFT.md`.
- Security baseline: `../CE-004_SECURITY_BASELINE.md`.
- Manifest: `../../00_Governance/PROJECT_MANIFEST.md`.

No link was changed by this review.

### E02. P2: staff/full permission safeguards rely on manual steps

**Classification: confirmed, already documented limitation; improvements are suggestions. Agent 2.**

Staff `START_HERE.html:11` says “If no, leave answers unsaved”; full `START_HERE.html:11` says to agree handling first. Both instructions sit inside an initially collapsed “Before you start” panel. In both current files, saving at `:108,119`, correction download at `:126-128` and printing at `:131` have no notes-permission check. The owner source checks permission at `02_Discovery/Internal/Full_Discovery/owner-ui.mjs:182,191-192`.

This difference is already disclosed at `03_Security/CE-005_DISCOVERY_HANDLING_DRAFT.md:53-55`. No actual unauthorised export was observed. Suggest making the brief permission instruction visible before answers. Consistent export safeguards would be a separately agreed behaviour change, not a wording correction silently included in this review.

### F04. P3: resource version numbers disagree

**Classification: confirmed problem. Agent 1; ChatGPT instance checked by lead.**

`01_Brand_System/Website_Mockup_v6/resources/chatgpt-cheat-sheet.html:2` displays V0.2 while `:10` displays v0.3. Agent 1 also checked the same mismatch in `resources/claude-cheat-sheet.html:2,10`.

Suggested correction: reconcile with the authoritative asset/background record, or keep version tracking there. Do not choose the intended version by inference.

### F05. P3: small website grammar errors remain

**Classification: confirmed problem. Agent 1; listed ChatGPT examples checked by lead.**

- `01_Brand_System/Website_Mockup_v6/guides.html:2`: “Try a example”.
- `01_Brand_System/Website_Mockup_v6/setups/chatgpt.html:8`: “Use a example”. Matching wording was found on all five provider setup pages.
- `01_Brand_System/Website_Mockup_v6/resources/chatgpt-cheat-sheet.html:4,8`: “paste a enquiry” and “A enquiry”.

Suggested correction: use “an example” and “an enquiry”. These are copy defects, not findings about tool behaviour.

## Other suggestions

- Garden workbook `case-a/03-setup-workbook.txt:11` still says “using details only if useful”. Its corrected prerequisite at `:15` now names the permitted references, so this is a minor clarity suggestion only. Consider “using the supplied practice references”.
- Full form `START_HERE.html:11` says “copy the remaining questions” while offering “Add another document”. Consider naming the control in the interactive form and retaining suitable instructions in the text version.

Pack paths above are under `00_Governance/Sessions/Checkpoints/2026-10-10-084-LIVE_CHECKS/`. Neither suggestion is an accepted change.

## Source and boundary checks

Agent 2 checked the 63 entries in the two current `GENERATED_PACK.json` files. All referenced source IDs exist in the corresponding `SELECTED_INPUT.json`: garden 35 entries / 177 references; library 28 / 98. This checks reference presence, not every interpretation. Targeted comparisons support the recorded business roles, account gaps, library event facts and garden estimate. The garden's 144 minus 96 equals 48 minutes weekly and is explicitly potential, unmeasured benefit at `case-a/02-priority-report.txt:23`.

Both packs retain limits on sending, publishing, spending, account changes, connections and private records. Examples: garden configuration `:19,29`; library priority report `:17,25` and configuration `:19,29`. These do not establish applied settings or verified training.

Website non-delivery wording is supported by local code inspection of `01_Brand_System/Website_Mockup_v6/site.js:23-36,56-64`. The privacy page retains unavailable delivery and separate newsletter consent. No live delivery or booking operation was tested.

## Concurrent changes and evidence

The initial baseline matched all 203 non-governance D97 registered files. Four shared governance records had changed since D97, consistent with subsequent close-outs. This is a file-identity check, not 203 individual content reviews.

At the mid-review check, 24 baseline paths had changed: forms, question sources, two packs and their archives, and the excluded P1 files. The lead and both helpers made no reviewed-asset edits. A later change to `02_Discovery/Internal/Full_Discovery/build.mjs` brought the final non-shared drift count to 25. Finding snapshots remained unchanged. No attribution, restoration or approval of those concurrent edits is made here. `MID_REVIEW_DRIFT.json` records the paths; `BASELINE.json` preserves initial fingerprints.

Both helpers reread affected findings. The garden summary/reference ambiguity, configuration production labels, library repeated word and staff “master library” wording were corrected in the latest inspected copies. They are not outstanding findings. Full-form plan instructions improved, but the narrower facilitator assumption remains. These observed corrections are not credited as work completed by this review, and were not functionally tested here.

Before shared close-out, a byte/version guard detected the separate CE-S091-WORDSCOPE close-out at manifest v1.89/context v0.90. No shared write had occurred. The lead refreshed and preserved its D99, recorded corrections, P1 v0.2 Review and separate W1/S1 acceptance gates, then added this review as D100 at manifest v1.90/context v0.91. Its record is `00_Governance/Sessions/Checkpoints/2026-10-10-091-WORDSCOPE_CHECKS/DECISIONS.md`. This reconciliation records the newer local state; it does not extend this review into P1 or v7 assessment.

`EVIDENCE_SNAPSHOT.json` identifies 21 local read-evidence snapshots and their fingerprints. These preserve the latest finding/support copies if the workspace changes again. Sources are referenced by project-relative path and line; compact HTML sometimes places substantial displayed content on one line. Final readback, drift and governance checks are in `CLOSEOUT_VERIFICATION.json`. A changing workspace prevents a claim that every output was reviewed as one frozen release.

## Coverage and limits

- Agent 1: owner/staff/full form text and reading guides; facilitator guide and relevant audience/question sources; both packs' ten reading documents and READMEs; v6 main/service/pricing/contact/guides/about/privacy/article-index text; selected ChatGPT/Claude resource and ChatGPT setup text, with targeted wording across all five providers; interview entry and guided-setup samples.
- Agent 2: privacy/background/handling; owner/staff/full permissions and relevant local code; v6 privacy/delivery/service boundaries; both packs' reader documents, selected inputs, background and source references.
- Lead: scope/authority reconciliation, D97 fingerprints, key current text and link checks, concurrent drift checks and required records. Initial combined output was truncated; relevant startup/gate/finding sections were recovered through narrower reads. This was selective inspection, not a complete review of all registered pages, PDFs, archives or generator code.
- No fresh browser, rendered interface, runtime, PDF, accessibility, participant, device, product/account, legal or recovery checks. Earlier D97 checks remain historical evidence. No external BOOST files, external actions, installation, Git changes or backup claim. The Machine, P1 candidates and future v7 scope decisions were excluded from asset review.

## One next task and approval gate

Brad reviews this combined report and gives a bounded response. The one-off two-helper authority is exhausted; it does not authorise further delegation. Report completion is not asset adoption, permission to change an account, release or publication. P1 remains Review, P2-P7 wait, v7 scope is pending and the automatic API route remains BLOCKED. Preserve D87's named scope and all separate master/style/use gates.

Recommended next-session model: gpt-6.1-sol.
Reasoning level: medium.
Reason: Interpret Brad's response and keep wording corrections, permission behaviour and operational evidence checks within their separate boundaries.
Exact name/level supported by current tool metadata. Recommendation only; no model switch.

Resume Clarity Engine from 00_Governance/NEXT_SESSION.md.

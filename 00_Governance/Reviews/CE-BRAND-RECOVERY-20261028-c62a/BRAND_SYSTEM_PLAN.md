# Clarity Engine | One current brand system

The aim is one maintained specification and one clearly named set of usable logo files. The PDF, website and future document templates should use that specification, while older work stays available for comparison and recovery.

## What the checked files tell us

- Brad identifies Brand_Kit_v3/Clarity_Engine_Web_and_Print_Style_Guidelines_2026-10-28_Review.pdf as the closest accurate guide. Its bytes exactly match the current library v1.0 PDF. These are two copies of the same document, not competing versions.
- Brad identifies Website_v8_1_TypeUI_Working_Copy/index.html as the most recent working website and closest styling reference. It is unfinished, so it supplies evidence of intended styling rather than approval of every page or behaviour.
- The current website’s shared colours are charcoal #1c1b1f, warm white #f9f6f0 and yellow #ffd64e. Brand_Kit_v3/assets/tokens.css still specifies the older #17191b, #fafbf8, lime #dfff62 and blue #3448ee. Leaving both discoverable without a status boundary invites the wrong choice.
- The homepage and services use Satoshi Medium and Instrument Sans. Supporting pages still load DM Sans. Some differences are intentional page-family rules; others need a recorded decision before unifying them.
- Brad moved the wrong ce-lockup and ce-roundel variants into assets/Wrong brand logo. That is a useful separation, but the old kit’s index, source builder and specimens can still refer to or recreate those names. A folder name alone cannot prevent reuse.
- The supplied CE_Logomark_Black.svg, white PNG and website logomark must be mapped to exact approved uses. Do not treat all unquarantined files, favicons or generated specimens as approved merely because they remain outside the wrong-logo folder.
- The PDF specifies Satoshi headings but the readable export itself uses Instrument Sans throughout. It is a reference to the desired rules, not an exact font specimen. Starting print measurements and output limits are already qualified.

## Recommended next step

Prepare one bounded brand reconciliation for Brad to review. Use the current PDF as the rule baseline and the named website as supporting visual evidence. Show only real conflicts and missing choices. Do not ask him to choose the whole visual direction again.

1. **Agree the usable assets.** Show the black mark, white reversal, wordmark arrangement and favicon together, with their exact source files. Record what is current, restricted to a particular use, or retired. Exclude the wrong-logo folder and old generators from normal selection.
2. **Write one editable brand specification.** Keep the identity, exact colour roles, typography, logo use, web/print differences and accepted exceptions in one file. For this project, a plain BRAND_SYSTEM.md plus a small explicit asset register is sufficient. Export the PDF from that source. If shared machine-readable values are useful for several builders, add them only as a derived file rather than another independently edited authority. No new framework is needed.
3. **Create a clear current area.** Proposed location: 01_Brand_System/Current/. Put the specification and exact approved assets there, with a short entry page. CURRENT_DESIGN_GUIDE.md remains the stable pointer. Use a named version folder for every accepted release. Keep old kit files as history with a retirement index and a direct link to the current area; preserve them instead of deleting them.
4. **Reconnect active instructions and builders.** After the specification is accepted, update the project instructions, library/menu/context/manifest routes, TypeUI’s local guidance and each active document or website builder to use it. Remove deprecated sources from their normal source lists. Resolve the occupied shared session files with the active writer first. Do not rewrite every historic note.
5. **Check one representative web page and one print page.** Compare the actual logo, colours, type and spacing with the accepted specification. Check phone width, keyboard use, readable text and greyscale printing. Record website exceptions separately. Then update the remaining components within an agreed scope.

**Recommendation:** one plain specification, one asset register, one stable current pointer and versioned releases. This fits the existing file-based project and is easy to inspect. The trade-off is a short reconciliation and a deliberate update to every active consumer. Moving folders alone will leave stale rules in builders and assistant instructions.

## What Brad will review

The reconciliation should show a compact list of exact files and choices: which logo variants are usable, whether remaining DM Sans pages should change, any web/print colour exceptions, and which measurements remain starting rules. Recommend an answer for each actual conflict, with one example. Once Brad accepts that exact list and specification, the assistant can apply the agreed routing/assets changes. Website completion, client production and publication remain separate.

## Recovery

This task backs up the current guide, current-pointer/history records, earlier references required to interpret the progression and the exact named unfinished working-website snapshot. It does not back up the entire workspace, other website versions, accounts or client material. Restore into a new folder and compare the included SHA-256 file fingerprints before replacing any live project file. The README inside the archive gives the steps. An actual return to an earlier guide still needs Brad’s recorded choice.

# Clarity Engine font decision and asset reconciliation

CE-WEB-ASSET-077 | Version 1.0 | Review | 10 October 2026, Pacific/Auckland

Purpose: establish what is decided, what files are available and what must be supplied before a local website revision. Authority: Brad's request, “Reconcile the font decision and permitted assets before the local revision.” Recorded as D85. Brad approves the font route and subsequent revision. This review does not adopt a master brand standard.

## Decision position

**Brad selected PP Frama Regular. Companion font: STATUS: NOT CONFIRMED. PP Frama entitlement/files: STATUS: NOT CONFIRMED.** D77 and D81 establish the reference direction and earlier build scope; D83/D84 record earlier reviews. D85 records this reconciliation request. D86 records Brad's reply: “PP framer regular. Is there a font other than Inter thats a bit more interesting - but also sleek and minimal - its just that Inter is the go to for AI design ...”. “PP framer regular” is recorded as PP Frama Regular, the named face already under review. This is a font choice, not a statement of entitlement or an instruction to implement.

The earlier PP Frama plus Inter pairing is now the reference benchmark, rather than the current proposed final pairing. Brad has asked for a different companion. Recommendation: **PP Frama Regular plus Instrument Sans Regular/Medium**, subject to Brad choosing the companion and permitted assets being available.

Retain the role separation in [CE-S076](../CE-S076/FONT_ROUTE_AND_CORRECTION_REVIEW.md): PP Frama for main headings, overview labels and numbered labels/descriptions; the selected companion for ordinary paragraphs, small card descriptions and controls, with Medium for the section prompt. Inter remains the measured reference font. Inter Tight belongs to the separate document task. Existing DM Sans is not an accepted replacement for PP Frama.

## Companion recommendation

**Instrument Sans is the recommended companion.** My design judgement is that its restrained shapes and small distinctive details suit the requested sleek, minimal direction without making ordinary copy decorative. Use Regular for paragraphs and Medium for controls/short prompts. Keep default letterforms and normal width initially; the available alternate letters are optional, not a reason to add complexity.

The [official Instrument Sans project](https://github.com/Instrument/instrument-sans) describes a precise design with playful details, variable widths/weights/italics and alternate letterforms. Its [licence](https://raw.githubusercontent.com/google/fonts/main/ofl/instrumentsans/OFL.txt) is SIL Open Font Licence 1.1. It offers a free permitted supply route subject to retaining the required notices. No file has been downloaded or adopted.

[Manrope](https://github.com/google/fonts/blob/main/ofl/manrope/FONTLOG.txt) is the secondary candidate. My design judgement is that its more geometric, rounded feel would make the pairing friendlier. Instrument Sans is the stronger starting point for the requested restraint. These are recommendations from primary descriptions/specimens, not an inspected paired website render. The original Manrope repository link returned 404; the official Google Fonts record was readable. Fontshare/Satoshi family/licence pages returned a JavaScript shell, so no Satoshi entitlement recommendation is made.

Trade-off: replacing Inter deliberately gives up exact reference typography. The reference sizes/padding remain useful starting points, but Inter-based `ch` widths and line breaks cannot be accepted unchanged. In an authorised revision, use the selected companion on the corresponding wrappers, remeasure text widths, record deviations and obtain Brad's visual review. Do not secretly load Inter solely to preserve measured widths. PP Frama licence cost/administration still applies.

## Available files and permitted scope

The [asset evidence](ASSET_EVIDENCE.json) records paths, file fingerprints, font metadata and limits. The search covered font files under the authoritative workspace, including preserved copies. It found 19 font files, all from existing DM Sans, Space Grotesk, Baskervville or Commissioner assets. It did not inspect compressed archives, external accounts or font folders elsewhere on the computer.

| Asset | Evidence checked | Position for the later revision |
|---|---|---|
| PP Frama Regular | No font file found in the workspace inventory; no entitlement supplied or recorded in the current decision records | Not ready to use. Reference CSS/URLs identify the requested face but do not supply permission. Do not copy or hotlink reference files. |
| Inter 18pt Regular/Medium | No Inter font file found; official project and licence checked | A permitted supply route exists under the open licence, subject to its conditions. Obtain official assets only after the route/revision scope is settled; retain copyright and licence. Exact style/version and appearance still need comparison. |
| Existing DM Sans and Space Grotesk | V6 includes both files, provenance and SIL Open Font Licence 1.1 notices | Preserve with their notices. Their availability does not select either as the new heading font. V6 currently declares only DM Sans as a page face. |
| Authentic Clarity Engine logomark | V6 file is byte-identical to `Clarity_Engine_Transfer/01_Brand_Sources/Logomark_Black_MASTER.png`; prior use recorded in provenance | Retain the authentic asset and separate wordmark treatment under the existing local scope. Do not turn website font selection into a logo redesign. |
| Six main illustrations and five small icons | V6 provenance matches CE-S073 and records project-authored artwork; six main SVGs use `Arial,sans-serif` and have no external HTTP image references | Retain the existing local artwork. C12 remains a separate review of illustration text and portable rendering. Page fonts will not change text in these image files. No Arial font binary is bundled by those declarations. |
| Generated business/team images | Existing CE-S071 origin recorded in V6/CE-S073 provenance | Preserve as fictional illustrations, without claims about real clients or results. No new generation requested. |
| Provider/service marks | Existing source URLs recorded in provenance | Preserve existing local files. A source URL is not blanket brand-use approval; public-release rights were not audited in this task. |
| Reference captures, CSS and original artwork examples | CE-S073/075/076 preserved evidence | Comparison and identity evidence only. No authority to import reference fonts or artwork follows. |

Direct font metadata inspection found DM Sans Regular v4.004 and Space Grotesk Bold v2.000. Neither V6 font file contains a variable-font table. The current DM Sans CSS nevertheless declares a 100–1000 weight range. This is an existing declaration mismatch to consider when checking the later revision; it was not changed here. Metadata does not prove visual equivalence to the reference.

## Permission evidence still needed

For PP Frama, provide the file location and entitlement covering the licensee, supplied style/version and intended local/web use. Before public use, establish the relevant domain, page-view allowance and expiry. Confirm any illustration/font redistribution use separately. Sensitive receipts can stay outside this reusable library; record a non-sensitive evidence pointer and scope here.

The current [foundry EULA](https://pangrampangram.com/pages/eula), checked today, distinguishes web, image/print and logo uses. General terms specify chosen weights, domain/subdomain and monthly-view coverage, and an annual licence period. Actual entitlement may have its own applicable terms. The [FAQ](https://pangrampangram.com/pages/faq) does not establish this business project's permission. No account, purchase, package or price was established.

The official [Inter licence](https://raw.githubusercontent.com/rsms/inter/master/LICENSE.txt), checked today, allows use, embedding and redistribution subject to its conditions, including retained copyright and licence. The [Inter project](https://rsms.me/inter/) describes optical-size designs. A future supplied variable file needs the intended optical size checked; its family name alone does not prove a match to the reference's static 18pt files.

Brad answered the route question by selecting PP Frama Regular and requesting a more distinctive companion than Inter. No PP Frama file/licence location was supplied. The heading choice is recorded; the companion choice and permission evidence remain open.

## Ready specification for the later local revision

Use CE-S075 C01-C12 with the CE-S076 overrides. The later instruction should identify the accepted companion and permitted assets and authorise a separate local revision preserving V6. Proposed bounded work: assign page font roles, apply C02-C11 and return for visual review. Keep C12 as a separately scoped illustration pass unless Brad includes it with a permitted portable font treatment.

- C06: visible button label is 16/16 px at the three measured widths; keep padding independent of label size.
- C07: overview pills are 80 px at tablet and 64 px at phone, with their distinct padding.
- C08: only numbered 01 retains the 52ch tablet cap; 02–04 remove their desktop 50ch caps. The recorded widths were measured on Inter wrappers. A different companion needs equivalent wrapper roles with fresh measurements, rather than assumed identical widths.
- C10: retain 80 px tablet number discs/pills and 64 px phone discs/pills.

After authorised implementation, check loaded permitted faces and compare 1440/768/390 px, then check 320/1024 px for wrapping, overflow, controls and keyboard use. Inspect affected SVGs independently. Keep checked facts, authentic logo, quote-only prices, supporting routes/PDF bytes, graphics through complete 04, simple footer and the existing booking URL. Brad's visual acceptance, master-brand adoption and live release remain separate decisions.

## Checks and next action

Reconciled D77/D81/D83/D84 and current source routes; read the corrected specification and focused measurements; inventoried local fonts/notices; inspected existing font metadata and SVG declarations; compared provenance and authentic-logo bytes; refreshed primary font sources. Before work, all 171 CE-S076 protected fingerprints matched. Preservation/readback results for this session are saved in `CLOSEOUT_VERIFICATION.json`.

V6, earlier correction evidence and separate pending work remain unchanged. No font acquired, installed or substituted; no website revision, new render, full-site test, visual acceptance or publication. Some combined reads were truncated and initial root/CSS guesses were absent; relevant routed sources were recovered through focused reads. FontTools was unavailable, so name metadata was read directly without installing anything. No current remote-backup claim.

**One next task:** Brad reviews the proposed PP Frama Regular / Instrument Sans pairing and identifies PP Frama permission/assets. Record the companion choice and bounded local revision scope before implementation. The selected PP Frama heading face does not need to be asked again.

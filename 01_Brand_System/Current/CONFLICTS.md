# The real conflicts, for Brad

**Superseded on 29 October 2026 (S326).** Kept as history only. Brad confirmed the kit in `01_Brand_System/Current/` as the one current brand (D-ONEBRAND-325-9d2c). Colours now come from `COLOUR_IDENTITY/DIRECTION_A/values.md`, fonts from `FONT_DECISION.md`, and the logo from `LOGO_BRAND_KIT/LOGO_RULES.md`. Every recommendation below that names #ffd64e, Satoshi, Instrument Sans or a typed name beside the mark is retired.

Status: Review (draft). 28 October 2026. Each one has my recommendation and one example. The recommendations are already written into `../_Archive/Brand_Rules/BS1-draft-1/BRAND_SYSTEM.md`, so "accept" means no change to that file.

Rule used: the style guide you designated on 28 October 2026 wins, except fonts (conflict 4), where your 12 October approval and today's instruction win. The website working copy is supporting evidence. The form and the old kit lose when they disagree.

## 1. Which yellow

Found: website #ffd64e (`_Archive/Website/Website_v8_1_TypeUI_Working_Copy/style.css` line 2), form #f1ff42 (form `web/style.css` line 1), old kit lime #dfff62 (`_Archive/Brand_Rules/Brand_Kit_v3/assets/tokens.css` line 1). The guide says #ffd64e (`GUIDE_TEXT.md`, page 2).

Recommend: #ffd64e everywhere. Retire the other two.
Example: the form's "Save" button is #f1ff42 today; it becomes #ffd64e with charcoal text (12.22 to 1).

## 2. Charcoal and warm white

Found: website #1c1b1f and #f9f6f0 (`style.css` line 2); old kit #17191b and #fafbf8 (`tokens.css` line 1); form #242424 and #f6f5f1 (form `style.css` line 1), and its own later override to #f8f7f3 on line 9.
The guide says #1c1b1f and #f9f6f0.

Recommend: the website and guide values. Retire the others.
Example: the form's page background moves from #f8f7f3 to #f9f6f0. It will look almost the same, and every piece will now match.

## 3. The form's lilac and purple

Found: form lilac #e9e3f5 (form `style.css` line 1) for notices and hover, and focus colour #544074. The S201 lilac and green palette was rejected by S202 (`01_Brand_System/_Archive/Review_Records/Review/CE-S203-BRAND-20261017-a7c4/BACKGROUND_REVIEW.md` line 23, and set aside in `BRAND_SESSION_REVIEW_v1.0.md` line 28). The guide has pale purple #cec8f4 for reference accents only.

Recommend: lilac is retired. Notices use the panel colours in section 6 of the specification. Hover uses sand #eae7e1. Pale purple stays for "Reference" labels only.
Example: the blue-grey "Notice" bar at the top of the form becomes a yellow "Check this" panel, or a mint "Done" panel.

## 4. Fonts: DECIDED 28 October 2026 (PP pair locked, see `FONT_DECISION.md`)

Found, three records that disagree:
- 12 October: you approved PP Frama Regular for headings and PP Neue Montreal Regular and Medium for reading text (`01_Brand_System/_Archive/Review_Records/Review/CE-S102-FOUNDATIONS/APPROVAL_RECORD.md` line 6). The pack is in `/Users/admin/Downloads/the-pangram-pangram-font/PPF Fonts - v7.8` and contains those faces plus Italic.
- 28 October guide v1.0 and the website working copy: Satoshi Medium and Instrument Sans (`GUIDE_TEXT.md` page 3; `services.css` lines 1 and 2). These were adopted on 10 to 11 October because the Pangram files were not yet available.
- Today's instruction: the PP pair is the pairing for the website and media.

Permission is separate. No receipt or licence document is in the pack folder, the plan bought is unknown, and the earlier note says embedding and sharing have conditions (`LICENCE_AND_SOURCES.md`). I could not re-read the live licence (the foundry's site refused the request, twice). Satoshi and Instrument Sans have a confirmed free licence for our own websites and PDFs (`Satoshi-ITF-FFL.txt` lines 53 and 75).

Recommend: the PP pair is the brand font pair (your 12 October approval and today's instruction). Show it on the review sheet and local proofs only, read in place. Every production use stays on its current font until the licence is confirmed for that use, one line at a time (draft 2, section 2c). Arial in Word, Google Docs and email. Retire Helvetica Neue in the form. Guide v1.0 stays unchanged. Do not copy PP files into the website, templates or the form until permitted.
Example: the review sheet shows a heading in PP Frama today. The live website still serves Satoshi until you send the Pangram order details and the web use is recorded as allowed.
Your part: find the order number, plan name and licence terms in your Pangram account or receipt email. Not needed to accept the colours and logo; needed before any font file ships.

## 5. Which logo file the form uses, and the wordmark

Found: the form's `clarity-engine-logo.png` is byte-identical to the website's `clarity-engine-logomark.png`, so it is already the current black mark. Not a conflict. But no approved wordmark or lockup file exists. The ones named "ce-lockup" are in the wrong-brand folder.

Recommend: keep the mark and type the name beside it, as the website does. Do not make or pick a wordmark file in this task.
Example: a document header is the black mark at the left with "Clarity Engine" typed in Satoshi beside it. In Word, the name is typed in Arial.

Your choice, only if you want it: should we later make a proper lockup file? Not needed to accept this specification.

## 6. The favicon (browser tab icon)

Found: `favicon.svg` fills its square with #fafbf8, the old kit's paper colour (`favicon.svg` line 1).

Recommend: keep it as is for now, restricted to the browser tab. Change the square to #f9f6f0 or charcoal only when the website gets its own scope. I did not touch it: a logo change is not allowed this session.
Example: in a browser tab the old-colour square is barely visible. Nobody will notice before the website changes.

## 7. The form's error red and focus ring

Found: error #8b2828 and focus #544074 (form `style.css` line 1). The website's focus ring is amber #916600, and yellow on dark (`style.css` line 3). The guide has no error colour and no status colours.

Recommend: keep deep red #8b2828 for error text only (contrast 8.64 on white). Use the website focus rings (amber on light, yellow on charcoal). Retire #544074.
Example: a "Name is missing" message is deep red text with a red rule on a white panel. The text box you click into gets an amber ring.

## What I did not ask you to choose again

The overall direction, charcoal and yellow, the mark itself, and the Satoshi and Instrument Sans pair were all settled earlier.

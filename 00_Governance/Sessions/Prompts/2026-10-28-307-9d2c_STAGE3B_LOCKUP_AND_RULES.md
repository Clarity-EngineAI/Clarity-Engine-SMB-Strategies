Logo lockup check and rules: resume Clarity Engine from 00_Governance/NEXT_SESSION.md.

Task CE-S307-LOGOKIT-20261028-9d2c, Stage 3 second half. Manifest v4.45. Model: Claude Opus 5.5, reasoning high, Mac. Plain NZ English, no em dashes, no emojis. Open the report with Done, Next, Decision needed.

## Where it stands

- Approved in chat on 28 October 2026: Title case (D-CASE-307-9d2c), and the SOURCE_VECTOR black and white files as the master mark (D-MARKMASTER-307-9d2c). Brad also said to build the master files, marked not safe to use. Both are recorded in `00_Governance/Reviews/CE-S307-LOGOKIT-20261028-9d2c/REVIEW.md`.
- Built and checked by script: `01_Brand_System/Current/LOGO_BRAND_KIT/MASTER_FILES/` (read its `README.md` first). 4 SVGs, 48 PNGs and a favicon set. 54 checked, 0 failed.
- Licence: Brad's partner bought a Pangram "starter pack x 1", order PPF-#125085, dated 10/11/26. Pangram's EULA (section 2.8) needs a separate Logo Licence, and the Starter Pack lists only print, web and social use. Every file stays NOT SAFE TO USE. Recommended next step for Brad: email Pangram with the order number and ask whether logo use is covered. This may also affect Frama and Neue Montreal on the website.

## Do this

1. Build `MASTER_FILES/LOCKUP_REVIEW.html` for Brad. Show the lockup PNGs and SVGs at 96, 64, 48 and 32 px on white and on the Kōwhai grounds. Take the hex values from `01_Brand_System/Current/COLOUR_IDENTITY/`; never pick colours yourself. Show next to it what Brad saw on `WORDMARK_OPTIONS/ALL_FONTS.html` cut 3. Serve on port 18309, never 8765 or 8791.
2. Ask Brad to approve the proposed lockup measurements: name 0.46 x mark height, gap 0.28 x mark height, capitals centred on the mark, minimum mark height 32 px. One question.
3. After his yes, write `LOGO_RULES.md`, the visual logo chapter (with a do and do not page that includes the two failures in the full prompt), and the short HTML and email standard. Follow "Stage 3" in `00_Governance/Sessions/Prompts/2026-10-28-307-9d2c_LOGO_WORDMARK_BRAND_KIT.md`.
Brad added on 28 October 2026, in a side session: "we need an inverted white version of the logo too. in addition i want a complete brand use guide - how it can and cannot be used." He confirmed that "inverted" means the white version. The white mark and lockup are already in `MASTER_FILES/svg/`, with 24 white PNGs that passed the same checks as the black. Show them on the dark grounds in the review page.

The brand use guide is the step 3 rules and chapter. Make it complete: clear space, minimum sizes for screen and print, which version goes on which background, how the name is set, the licence warning, and a do and do not page with real examples.

4. If he changes a measurement, edit the constants in `scripts/build_svg.py`. Then rerun build_svg, render.sh, build_favicon.py and check.sh, and quote the check line.

## Rules

- Never redraw, recolour or simplify the mark.
- Never edit the website, the form, `AGENTS.md`, `CURRENT_DESIGN_GUIDE.md` or `DESIGN_GUIDE_HISTORY.md`.
- Never `git add` `01_Brand_System/Current/fonts/` or `fonts-local/`.
- No subagents.
- fontTools must be installed again in a session venv, because the system Python blocks installs.

Approval gate: Brad approves the master files and the rules. Then Stage 4, brand kit assembly.

Recommended next-session model: Claude Opus 5.5. Reasoning level: high. Reason: strict logo rules every later file depends on.

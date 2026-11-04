# Checkpoint: TypeUI package moved to the current kit

Task CE-S307-LOGOKIT-20261028-9d2c, S332. 29 October 2026. Claude Opus 5.5, no helpers.

In plain words: the website's local TypeUI guidance now describes the current brand kit instead of the old v8.1 look. The online TypeUI copy is unchanged and waits for Brad's approval to upload. F4b (cheat sheet PDFs) is shelved until the website work is done.

## Brad's instructions this session (chat, 29 October 2026)
- List TypeUI's tools, then update the TypeUI package to the kit in `01_Brand_System/Current/`. Ask before uploading anything to TypeUI online.
- No design assessment without impeccable's `/audit`, `/distill`, `/polish` and `/harden`, used as required.
- Shelve F4b until the website work is done with impeccable and TypeUI.
- Asked how impeccable's live browser mode works (answered in chat; see below).

## Done
- 13 files rewritten or updated in `01_Brand_System/Website_v8_1_TypeUI_Working_Copy/.agents/skills/typeui-design-system/`: SKILL.md, brand.md, colors.md, checks.md, assets.md, pages.md and components/ (typography, button, surfaces, navigation, layout, examples, content). Content: Kōwhai tokens as set in `style.css`, PP Frama and PP Neue Montreal, kit SVG logo and favicons, 4 px corners, one menu with Blog, one-gold-moment rule, tap sizes, blog list and article template, impeccable review rule.
- `TYPEUI_SETUP.md` and `11_Training_and_Adoption/User_Guide/website-typeui.md`: a note that the local package changed and the online copy is still v8.1.
- `01_Brand_System/TypeUI_v8_1_Design_Package_Review/` left unchanged as history.

## Checks
- Searched the package for retired values and fonts (#ffd64e, #1c1b1f, #f9f6f0, #cec8f4, #eac13c, #363636, Satoshi, Instrument, DM Sans, lilac, cream, yellow): only lines that name them as retired or history remain.
- Every asset path named in brand.md and assets.md exists; every kit path named exists.
- Token values copied from `style.css` `:root`; blog list row content and template headings read from the files.

## Not done or not checked
- TypeUI tools not listed: `claude mcp list` reports typeui "Pending approval". The project server in `.mcp.json` must be approved in an interactive `claude` session in this folder, then signed in with `/mcp`.
- Nothing uploaded to TypeUI. Needs Brad's yes once the tools work.
- No design assessment run. Next session runs impeccable `audit` first.
- Found in passing, not fixed: `.button.small` is 46 px tall (kit rule 48 px); desktop header notch keeps 24 px corners (kit 4 px); `CURRENT_DESIGN_GUIDE.md` still says the v8.1 working copy "follows v1.0", which F4a made out of date; BS1 draft 2 section 5 still lists the old yellow pill buttons.

## Impeccable live mode (answer given)
A local helper (`live.mjs`) adds a small script to the website's HTML pages. Brad opens the site in a browser, picks an element, chooses an action or types a note, and presses Go. Claude makes about three variants that swap in live; Brad keeps one and it is written into the real files. Needs a one-time `.impeccable/live/config.json` listing the pages (multi-page glob) and a running poll in the session. No install needed.

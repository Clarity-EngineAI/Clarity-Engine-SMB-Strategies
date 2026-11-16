# Consumers that must switch to the specification later

Status: Review (draft). 28 October 2026, updated 29 October 2026 (S326) and 9 November 2026, 7:30 PM NZDT (rows 14 to 16, website v13). This is a list only.

The brand to switch to is the kit in `01_Brand_System/Current/` (D-ONEBRAND-325-9d2c): colours in `COLOUR_IDENTITY/DIRECTION_A/values.md`, fonts in `FONT_DECISION.md`, logo in `LOGO_BRAND_KIT/LOGO_RULES.md`. Switching happens one consumer at a time, each with its own task.

| # | Consumer | Where it takes its look from today | What changes later |
|---|---|---|---|
| 1 | Discovery form | `02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/web/style.css` lines 1 and 9: ink #242424, yellow #f1ff42, lilac #e9e3f5, Helvetica Neue | Colours, type, buttons, panels, logo file name. Task CE-S305-FORMSTYLE-20261028-4e7a. |
| 2 | Website v8.1 working copy | `_Archive/Website/Website_v8_1_TypeUI_Working_Copy/style.css` line 2, `services.css`, `home.css`, `experience.css` | Does not match yet. Fonts (Satoshi, Instrument Sans, DM Sans), colours (#ffd64e and the v1.0 set), logo file and the name beside it all need changing to the kit (audit finding 2.1). Needs its own scope (fix session F4). |
| 3 | TypeUI local guidance | `_Archive/Website/Website_v8_1_TypeUI_Working_Copy/AGENTS.md` and `.agents/skills/` | Point at `Current/` so a website session reads the specification. |
| 4 | Older website mockups | `Website_Mockup_v0.1` to `v8`, `Website_Strategy` | Stay as history. Add to the retirement index only. |
| 5 | Old brand kit | `_Archive/Brand_Rules/Brand_Kit_v3/` (tokens, README, index, generators, specimens) | Add a retirement note that points to `Current/`. Files stay. |
| 6 | Document style guide CE-012 | `01_Brand_System/_Archive/Brand_Rules/CE-012_DOCUMENT_STYLE_GUIDE.md` and its preview | Already replaced by `CURRENT_DESIGN_GUIDE.md`; add a pointer to `Current/`. |
| 7 | Approved web and print guide v1.0 | `Approved_Library/Web_and_Print_Style_Guide_v1.0/` | Stays unchanged. A later PDF is exported from `BRAND_SYSTEM.md`. |
| 8 | Document builders and templates | Newsletter, reference guide, workbook, cheat sheets, proposals (not yet built to this specification) | Must read the specification and run the checker. Template work is not approved. |
| 9 | Email and social posts | No template exists | Use the email and social rows in the specification when they are built. |
| 10 | Project instructions | `AGENTS.md` (design section), `01_Brand_System/CURRENT_DESIGN_GUIDE.md`, `DESIGN_GUIDE_HISTORY.md` | Done 29 October 2026 (S326): pointer chain now leads to `Current/`. |
| 11 | Context and menu files | `04_Memory_and_Knowledge/PROJECT_CONTEXT.md`, library menu, manifest routes | Add one route to `Current/`. Some are held by another writer; check the lock first. |
| 12 | Training and user guides | `11_Training_and_Adoption/User_Guide/` | Check each guide's colours and fonts against the specification when next edited. |
| 13 | Guides, checklists, setup plans and documents | Every existing guide and document, including the rows above | Read [guide and document style](GUIDE_AND_DOCUMENT_STYLE.md) (D-GUIDESTYLE-20261104). It wins over the no-pale-tints rule for these uses. Only the setup plan builder is done; move the others one task each. |
| 14 | Website v12 home page | `_Archive/Website/Website_Mockup_v12/` (Tide bands, dark proof panel, 4 px Tide section rule) | Stays unchanged as history. The website look is now v13 (D-WEBV13-LOOK-20261109, 9 November 2026). |
| 15 | Website v13 written plan | `Website_Mockup_v13_Document_Style/SPEC.md`, copied unchanged from v12: lines 36, 39 and 44 still say four colours, a 4 px Tide rule and Tide or ink bands | Out of date for the look. The page, `site.css`, [DESIGN.md](../../DESIGN.md) and the [website colours](COLOUR_IDENTITY/DIRECTION_A/values.md#website-from-9-november-2026) win. Update only in a task that may edit the v13 folder. |
| 16 | Brand kit preview page | `LOGO_BRAND_KIT/KIT/kit.css` lines 140 to 143 (`.band-tide`, white text on Tide) | Shows Tide bands. Check with Brad whether the kit page follows the website or the document style before changing it; its own task. |

**Filed 16 November 2026.** Rows 2 to 6 and 14 point at folders that moved to `01_Brand_System/_Archive/` (website versions to `_Archive/Website/`, the old kit, CE-012 and BS1 draft 1 to `_Archive/Brand_Rules/`). Paths above were updated; nothing else in this list changed. Old path to new path: [../_Archive/README.md](../_Archive/README.md). Approval: Brad, 16 November 2026: "I approve access and management of all files in this process regardless of any standing rules. I want you to run the most logical and stable solution for the brand and associated media file cleanup."

# Brand archive

In plain words: every older brand, website and media version lives here, sorted by type. Nothing in here is current. For the current version of anything, open [BRAND_REGISTER.md](../BRAND_REGISTER.md).

Filed 16 November 2026 with Brad's approval: "I approve access and management of all files in this process regardless of any standing rules. I want you to run the most logical and stable solution for the brand and associated media file cleanup." Nothing was deleted by the move. A full copy of every moved file was kept until 16 November 2026, then deleted after Brad approved it and the layout was checked (every file was in the archive; the only exceptions were `.DS_Store` files and 16 local proof copies whose commits are on GitHub). The Pangram font pack original is in `/Users/admin/Downloads/the-pangram-pangram-font`.

## The filing rule

1. When a file or folder is replaced by a newer version, move the old one to `_Archive/<type>/`, keeping its own name.
2. In the same change, update the row in [BRAND_REGISTER.md](../BRAND_REGISTER.md): new current file, date, decision ID, and an archive link to what it replaced.
3. Add a line to the path table below (old path, new path), and fix any links that pointed at the old path.
4. Never delete an archived version. Never build new work from `_Archive/`.

## Type folders

| Folder | What goes in it |
|---|---|
| [Website/](Website/) | Website mockups, compare pages, strategy and copy drafts |
| [Brand_Rules/](Brand_Rules/) | Old brand kits, style guides and brand system drafts |
| [Colours/](Colours/) | Colour reviews and palettes that were not chosen |
| [Fonts/](Fonts/) | Font packs and font trials (the Pangram pack was removed from the project after the move; the original is in `/Users/admin/Downloads/the-pangram-pangram-font`) |
| [Logo_Brand_Kit/](Logo_Brand_Kit/) | Old logo files and logo packs |
| [Images/](Images/) | Old pictures and screenshots |
| [Document_Templates/](Document_Templates/) | Old document and newsletter templates |
| [Slides/](Slides/) | Old slide templates (empty on 16 November 2026) |
| [Video/](Video/) | Old video backgrounds and animations (empty on 16 November 2026) |
| [Review_Records/](Review_Records/) | Old review and decision folders (the former `01_Brand_System/Review/`) |

## Old review records whose links were changed

Some pages in `Review_Records/` linked to files that moved. Their links were rewritten so they still open. [Review_Records/RELINK_RECORD.json](Review_Records/RELINK_RECORD.json) lists every file whose links changed anywhere in the project: SHA-256 before and after, and each exact text change. The unedited originals were in the backup, which has since been deleted. The "before" SHA-256 in the record is now the only trace of the original file.

## Old path to new path

Files counted before and after each move matched. Paths are from the project folder.

| Old path | New path | Files |
|---|---|---|
| `01_Brand_System/Website_Mockup_v0.1` | `01_Brand_System/_Archive/Website/Website_Mockup_v0.1` | 5 |
| `01_Brand_System/Website_Mockup_v2` | `01_Brand_System/_Archive/Website/Website_Mockup_v2` | 5 |
| `01_Brand_System/Website_Mockup_v3` | `01_Brand_System/_Archive/Website/Website_Mockup_v3` | 46 |
| `01_Brand_System/Website_Mockup_v4` | `01_Brand_System/_Archive/Website/Website_Mockup_v4` | 56 |
| `01_Brand_System/Website_Mockup_v5` | `01_Brand_System/_Archive/Website/Website_Mockup_v5` | 48 |
| `01_Brand_System/Website_Mockup_v6` | `01_Brand_System/_Archive/Website/Website_Mockup_v6` | 60 |
| `01_Brand_System/Website_Mockup_v7` | `01_Brand_System/_Archive/Website/Website_Mockup_v7` | 65 |
| `01_Brand_System/Website_Mockup_v8` | `01_Brand_System/_Archive/Website/Website_Mockup_v8` | 71 |
| `01_Brand_System/Website_Mockup_v9` | `01_Brand_System/_Archive/Website/Website_Mockup_v9` | 111 |
| `01_Brand_System/Website_Mockup_v9_Compare` | `01_Brand_System/_Archive/Website/Website_Mockup_v9_Compare` | 1 |
| `01_Brand_System/Website_Mockup_v9a_Balanced` | `01_Brand_System/_Archive/Website/Website_Mockup_v9a_Balanced` | 111 |
| `01_Brand_System/Website_Mockup_v9b_Light` | `01_Brand_System/_Archive/Website/Website_Mockup_v9b_Light` | 111 |
| `01_Brand_System/Website_Mockup_v9c_Bold` | `01_Brand_System/_Archive/Website/Website_Mockup_v9c_Bold` | 111 |
| `01_Brand_System/Website_Mockup_v10_Compare` | `01_Brand_System/_Archive/Website/Website_Mockup_v10_Compare` | 1 |
| `01_Brand_System/Website_Mockup_v10a_Editorial` | `01_Brand_System/_Archive/Website/Website_Mockup_v10a_Editorial` | 111 |
| `01_Brand_System/Website_Mockup_v10b_Rail` | `01_Brand_System/_Archive/Website/Website_Mockup_v10b_Rail` | 113 |
| `01_Brand_System/Website_Mockup_v10c_Tiles` | `01_Brand_System/_Archive/Website/Website_Mockup_v10c_Tiles` | 111 |
| `01_Brand_System/Website_Mockup_v11` | `01_Brand_System/_Archive/Website/Website_Mockup_v11` | 41 |
| `01_Brand_System/Website_Mockup_v11_References` | `01_Brand_System/_Archive/Website/Website_Mockup_v11_References` | 34 |
| `01_Brand_System/Website_Mockup_v11_TypeUI_Exploration` | `01_Brand_System/_Archive/Website/Website_Mockup_v11_TypeUI_Exploration` | 24 |
| `01_Brand_System/Website_Mockup_v12` | `01_Brand_System/_Archive/Website/Website_Mockup_v12` | 53 |
| `01_Brand_System/Website_Mockup_v13_Compare` | `01_Brand_System/_Archive/Website/Website_Mockup_v13_Compare` | 1 |
| `01_Brand_System/Website_v8_1_TypeUI_Working_Copy` | `01_Brand_System/_Archive/Website/Website_v8_1_TypeUI_Working_Copy` | 110 |
| `01_Brand_System/Website_v8_2_First_Screen_Copy` | `01_Brand_System/_Archive/Website/Website_v8_2_First_Screen_Copy` | 111 |
| `01_Brand_System/Website_Picture_v1` | `01_Brand_System/_Archive/Website/Website_Picture_v1` | 4 |
| `01_Brand_System/Website_Picture_v2` | `01_Brand_System/_Archive/Website/Website_Picture_v2` | 4 |
| `01_Brand_System/Website_Proof_v1` | `01_Brand_System/_Archive/Website/Website_Proof_v1` | 26 |
| `01_Brand_System/Website_Strategy` | `01_Brand_System/_Archive/Website/Website_Strategy` | 6 |
| `01_Brand_System/TypeUI_v8_1_Design_Package_Review` | `01_Brand_System/_Archive/Website/TypeUI_v8_1_Design_Package_Review` | 13 |
| `01_Brand_System/Clarity_Engine_v8_1_TypeUI_Import_Review.zip` | `01_Brand_System/_Archive/Website/Clarity_Engine_v8_1_TypeUI_Import_Review.zip` | 1 |
| `01_Brand_System/Website headling options.docx` | `01_Brand_System/_Archive/Website/Website headling options.docx` | 1 |
| `01_Brand_System/~$bsite headling options.docx` | `01_Brand_System/_Archive/Website/~$bsite headling options.docx` | 1 |
| `01_Brand_System/Brand_Kit_v3` | `01_Brand_System/_Archive/Brand_Rules/Brand_Kit_v3` | 29 |
| `01_Brand_System/CE-012_DOCUMENT_STYLE_GUIDE.md` | `01_Brand_System/_Archive/Brand_Rules/CE-012_DOCUMENT_STYLE_GUIDE.md` | 1 |
| `01_Brand_System/CE-012_DOCUMENT_STYLE_PREVIEW.html` | `01_Brand_System/_Archive/Brand_Rules/CE-012_DOCUMENT_STYLE_PREVIEW.html` | 1 |
| `01_Brand_System/Current/BS1-draft-1` | `01_Brand_System/_Archive/Brand_Rules/BS1-draft-1` | 1 |
| `01_Brand_System/Current/REVIEW_SHEET.html` | `01_Brand_System/_Archive/Brand_Rules/REVIEW_SHEET.html` | 1 |
| `01_Brand_System/Current/COLOUR_REVIEW` | `01_Brand_System/_Archive/Colours/COLOUR_REVIEW` | 14 |
| `01_Brand_System/Logo Files Schoolwide.zip` | `01_Brand_System/_Archive/Logo_Brand_Kit/Logo Files Schoolwide.zip` | 1 |
| `01_Brand_System/ChatGPT Image 29 Oct 2026, 01_45_04a.png` | `01_Brand_System/_Archive/Images/ChatGPT Image 29 Oct 2026, 01_45_04a.png` | 1 |
| `01_Brand_System/Website - screenshots` | `01_Brand_System/_Archive/Images/Website - screenshots` | 16 |
| `01_Brand_System/Monthly_Series` | `01_Brand_System/_Archive/Document_Templates/Monthly_Series` | 8 |
| `01_Brand_System/the-pangram-pangram-font-starter-pack-explore-pitch_-explore-pitch_bbbf1553150a72f8` | Removed from the project after the move; original in `/Users/admin/Downloads/the-pangram-pangram-font` | 4933 |
| `01_Brand_System/the-pangram-pangram-font-starter-pack-explore-pitch_-explore-pitch_bbbf1553150a72f8.zip` | Removed from the project after the move; original in `/Users/admin/Downloads/the-pangram-pangram-font` | 1 |
| `01_Brand_System/Review` | `01_Brand_System/_Archive/Review_Records/Review` | 21069 |
| `01_Brand_System/PHOTO_INDEX.md` | `01_Brand_System/Current/LOGO_BRAND_KIT/IMAGES/PHOTO_INDEX.md` | 1 |
| `01_Brand_System/TIDY_BRANDING_PROMPT.md` | `00_Governance/Sessions/Prompts/TIDY_BRANDING_PROMPT.md` | 1 |

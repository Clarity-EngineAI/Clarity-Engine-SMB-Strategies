# Clarity Engine website continuation

TypeUI guidance is installed inside this copied website. The website still opens through [index.html](index.html). It needs no new build step.

## Continue work

1. Open this Website_v8_1_TypeUI_Working_Copy folder as the project in your coding tool.
2. Start a new turn so its local guidance can be discovered. The website's AGENTS.md links the files explicitly as well.
3. Ask for one small, named change. Keep the existing appearance and supporting pages.
4. Check the changed page at desktop and phone sizes before accepting it.

For example: "Read this copied website's AGENTS.md and TypeUI guidance. Make only this change: [describe the change]. Keep the existing v8.1 design and all other pages. Show me the result. Do not publish anything."

## Installed guidance

- .agents/skills/typeui-design-system/: your Clarity Engine Imported package, retrieved from TypeUI. It describes the actual website.
- .agents/skills/typeui-fundamentals/: TypeUI's general design and accessibility guidance, from the official repository at commit 2a977f1f6616ae8a5ea84a478ca35601c67f4322. The MIT notice is included.

The importer added generic colours/font/spacing metadata that conflicted with v8.1. Those references were corrected locally before use. Pulling the online package again could restore them, so compare before refreshing. The online package was not edited or published during setup.

Update, 29 October 2026 (S332): the local package now describes the current brand kit (Kōwhai colours, PP Frama and PP Neue Montreal, 4 px corners, one menu). The v8.1 package is kept in `01_Brand_System/TypeUI_v8_1_Design_Package_Review/`. The online TypeUI copy still holds the v8.1 text until Brad approves an upload. Do not pull the online copy over the local one.

The 71 original website files were left intact. Guidance does not alter the rendered page by itself. It also does not approve a redesign, a master brand guide or future publication. Detailed check results are kept in the parent workspace under 01_Brand_System/Review/CE-S205-TYPEUISETUP-20261021-c8d1/.

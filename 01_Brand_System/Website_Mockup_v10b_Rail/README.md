# Website mockup v10b Rail

Internal record. Mockup v10b Rail, task CE-WEB-MOCKUP-V10-THREE, 4 November 2026. Status: Review. Not the live website. Not approved for publication. One of three versions (v10a Editorial, v10b Rail, v10c Tiles) for Brad to choose from.

Copied from `Website_Mockup_v9` (left untouched). Only `index.html` and `services.html` changed, plus two new files: `rail.css` (loaded after `v9.css`) and `rail.js`. All other pages are plain copies.

## Layout
- A sticky rail on the left at desktop width lists the four chapters (Discover, Create, Check, Use) and follows the reader. The chapter in view sits on a lilac tile (`rail.js`, a small IntersectionObserver script; the links still work without it).
- Each chapter has two columns: the question and heading on the left, the answer and the example on the right.
- Pale grey for the rail, the hero and quiet panels. Mint marks the chosen item and the "do this" rule. Yellow marks the one thing worth knowing per chapter, as a label band on white. Lilac marks questions and labels.
- Dark only in the Check chapter ("Looks right. But is it?") and the footer. The closing block is a grey panel.
- At phone width (under 992 px) the rail becomes a short sticky strip across the top.
- Services: the same rail, using its own sections (Know, Connect, Equip, Agree). The tools section is a grey panel, not dark.
- Numbers removed: no 01 to 04 strip in the hero, no 01/02/03 on services, covers or example sheets. The hero chapter list is replaced by the rail.

## Copy approach: plain question and answer
Each chapter answers one question a visitor would ask ("Where do we start?", "What goes into it?", "How do we know it's right?", "What happens after setup?"), shown as a lilac label, followed by a short, direct answer. Services follows the same pattern. Same facts only; no new prices, dates, results or stories.

## Words kept fixed
- Hero heading: "AI setup and training for your business."
- Closing heading "Let's start with your business.", its line "A 15-minute conversation about your work and where AI might help." and the button "Book a 15-minute intro" (D-FIRSTWORDS-336).
- Section order, pages, photos, links and calls to action.

## Checks (4 November 2026)
- No sideways scroll: home and services, scrollWidth 1440 at 1440 px and 375 at 375 px.
- Rail: sticks (top 24 px desktop, 0 px phone) and the active tile follows all four chapters on both pages.
- Contrast, scripted, AA 4.5: home 113 and 103 text nodes, services 92 and 82 (desktop, phone), 0 failures. Text over photos (the Check caption on the photo gradient) not scored by the script.
- Images: home 6 of 6, services 5 of 5. Local links: home 13 of 13 and services 18 of 18 return 200.
- Cover picker, task tabs, reveal button and tool tabs clicked; all change content.
- Design skills (impeccable audit, distill, polish, harden) run; side-edge accent bars replaced with label bands, duplicate chapter labels removed.
- Not done: other pages, real screen readers, tablet in landscape on a real device.

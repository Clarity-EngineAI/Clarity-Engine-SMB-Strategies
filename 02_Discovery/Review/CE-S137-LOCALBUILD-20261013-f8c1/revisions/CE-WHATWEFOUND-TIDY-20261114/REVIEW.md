# "What we found" tidy

14 November 2026. Task CE-WHATWEFOUND-TIDY-20261114. Status: Approved for review samples only (D-WHATWEFOUND-TIDY-20261114, Brad, 14 November 2026). Plan confirmed by Brad in chat on 14 November 2026 (show only what was typed; keep both pages). Built on branch `claude/form-platforms-chatgpt-20261030`.

**Done:** the "What we found" page now lists only the boxes someone typed into, grouped by topic as before. It ends with one line, for example "47 boxes were left empty. They are in the steps." If nothing is typed, it says "Nothing has been typed in yet. The boxes are in the steps." The plan no longer prints "Not found out yet" anywhere.
**Not done:** a real facilitator trying it, printing it to PDF, and a look at it on a phone.

## What to look for

1. Open a sample in a browser. The "What we found" page should be nearly empty, with the one-line message.
2. Type into two boxes in the steps. Those two lines should appear under their topic, with the new empty-box count.
3. Clear a box. Its line should disappear.
4. Whether the closing line is the right wording.

## Checks

- Suite: 228 run, 2 failures and 5 errors, the same 7 add-on tests as before (PNG, PDF and font add-ons missing on this Mac). One test was edited (`test_setup_plan.py`, the Business admin test): it now expects the page to hold no "Not found out yet" and to carry the nothing-typed and empty-count lines.
- Browser check (Chrome, headless): on CE-DEMO-03 (48 boxes) and CE-DEMO-04 (78 boxes), the page starts with 0 visible lines. After typing two boxes it shows 2 lines and "46 boxes were left empty" (76 for CE-DEMO-04). Clearing one box drops it to 1 line. After a reload the typed line is still there. No script errors.
- Not checked: Safari, Firefox, printing to PDF.

## Samples

Rebuilt in `sample/` here: CE-DEMO-02 (Claude Team), CE-DEMO-03 (ChatGPT Business), CE-DEMO-04 (ChatGPT Business and Claude Pro). Only the "What we found" page changed.

## What approval permits and what still waits

Approving permits: using this builder for review samples. Still waits: client use, Enterprise, Ultra, Free and Go folders, training plan, workflow sequences, focus pages and the button.

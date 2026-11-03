# Structural check corrections

Two initial checker attempts stopped on checker assumptions: the first expected section cells to contain only IDs, although they also contain titles; the second expected 12 graph edges, although the diagram has 12 nodes and 11 edges. The parser and edge-count assertion were corrected. These were check-script errors, not form execution failures or failed client controls. No source content or authority state was changed to make a check pass.

The final saved-file structural check and document-case review are recorded in CHECKS.json and SCENARIO_CHECKS.md. They do not execute conditional logic or verify an implementation.

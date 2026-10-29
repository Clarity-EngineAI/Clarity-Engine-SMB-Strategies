# Checkpoint: colour identity built, Brad decides

CE-S306-COLOURIDENTITY-20261028-9d2c, 28 October 2026. Manifest v4.43. Status DRAFT, approval pending.

Done: three different colour directions (A Kōwhai, B The Dot, C Bush), tested by script, each shown as a brand-kit colour chapter, plus a side-by-side page. Recommendation: Direction A; runner-up C.

Files (all in `01_Brand_System/Current/COLOUR_IDENTITY/`): `STRATEGY.md`, `RECOMMENDATION.md`, `COMPARE.html`, `DIRECTION_A/`, `DIRECTION_B/`, `DIRECTION_C/` (each `kit.html`, `values.md`), `TESTS/` (`colourlib.py`, `directions.py`, `run_tests.py`, `build_kits.py`, `results.txt`, `results.json`). Review record: `00_Governance/Reviews/CE-S306-COLOURIDENTITY-20261028-9d2c/REVIEW.md`.

Not changed: logo, fonts, website, form, pointer files, `BS1-draft-2`, `CONFLICTS.md`, `COLOUR_REVIEW/`.

Open: Brad picks A, B or C (or names changes). Pangram order number, plan and licence terms still needed before any PP file ships. The fonts folder `01_Brand_System/Current/fonts/` is not git-ignored: never `git add` it. Git saves held: nothing from this task is committed.

Rebuild: `cd TESTS && python3 run_tests.py && python3 build_kits.py`. View from `Current/` with `python3 -m http.server 8765`.

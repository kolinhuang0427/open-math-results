# Gate 2 Live Novelty Check (`watch-6`) — `targets/docker-2611.31145-cubic-3con-3dm-girth/`

- **Checked (UTC):** `2026-11-28T06:36:02Z`–`2026-11-28T06:38:01Z`
- **Target:** `targets/docker-2611.31145-cubic-3con-3dm-girth/` (`arXiv:2611.31145v1` [`cs.CC`], Janosch Döcker, Britta Dorn, Hannah Van Santvliet, and Katrin Willger, Section 9 Question 9.1 — for which $r \ge 4$ is `Cubic 3-Connected 3DM` restricted to incidence-graph girth $2r$ `NP`-complete and `#P`-complete).
- **Verdict:** **PASS — UNCONTESTED (no external settlement found)**

## Live Checks Run

1. **Local Corpus (`tools/novelty_grep.py`, `RESULTS.md`, `targets/`):**
   - `.venv/bin/python tools/novelty_grep.py "2611.31145" "Cubic 3-Connected" "3-Dimensional Matching" "parsimonious" --max-per-file 5 --max-total 30`: `12` lines across `8/1128` files (`watch/snapshots/arxiv/*` indexing `2611.31145v1` and unrelated parsimonious/Tseitin/CSLib/Hexagon entries; `0` settlements of Question 9.1).
   - `RESULTS.md`: `0` matches; `targets/`: only `targets/docker-2611.31145-cubic-3con-3dm-girth/`.

2. **arXiv (`tools/arxiv_fetch.py abs 2611.31145 --no-cache`):**
   - `['[v1]']` (`2026-11-23`) remains the sole latest version (no `v2+` revision).

3. **GitHub (`gh search code` quoted + unquoted & `gh search repos`, plus direct content inspection):**
   - `gh search code '"2611.31145"'` -> `[]`.
   - `gh search code 2611.31145` -> `qiao-925/news-digest`, `ehijano/rss_fetch`, plus 3 repos inspected directly via `gh api`:
     - `easyvibecoding/sudoku-girth` (`paper/sudoku-girth.tex`, `research/novelty_and_proof_audit.md`): cites Döcker et al. Lemma 3.4/3.5 & Theorem 4.3 for Another-Solution Sudoku only (`0` hits on Question 9.1).
     - `j15marti/pnp` (`research/planar-3dm/{affine-bijunctive,relational-csp}/*_report.md`): cites Theorem 6.6 / Corollary 8.3 as background for planar-3DM CSP closure experiments (`0` hits on Question 9.1 / girth $2r$).
     - `aeyakovenko/3sat` (`notes/two-permutations-and-the-explicit-sat-clock.md`): background citation only.
   - `gh search code '"Cubic 3-Connected" "3DM"'` -> `[]`; `gh search repos '2611.31145'` -> `[]`.

4. **ECCC, Papex, Hexagon, Zenodo, OpenAlex, Crossref, & Web:**
   - **ECCC (`https://eccc.weizmann.ac.il/year/2026/`, `317,661` bytes, `TR26-347` latest):** `0` matches.
   - **Papex (`147,972` bytes):** `0` matches; **Hexagon (`watch/snapshots/hexagonmath-index.md`):** `0` matches.
   - **Zenodo (`"2611.31145"`, `"3-Dimensional Matching" AND "girth"`):** `0` hits; **OpenAlex (`?search=2611.31145`):** `0` hits.
   - **Crossref (`"Cubic 3-Connected" "3-Dimensional Matching"`):** `3` unrelated works (`10.7151/dmgt.2001`, etc.); **Web (`search_web` incl. `STOC`/`FOCS`/`CCC`/`ITCS`/`ICALP`/`STACS`/`MFCS`/`ECCC`):** clear (`arXiv:2611.31145v1` only).

## Coverage Limits
- Does not inspect private GitHub repositories or preprints posted after `2026-11-28T06:38Z`.

# Gate 2 Live Novelty Check (`watch-6`) — `targets/bilardi-2611.24099-nonlinear-mirror/`

- **Checked (UTC):** `2026-11-28T05:55:52Z`–`2026-11-28T05:57:12Z`
- **Target:** `targets/bilardi-2611.24099-nonlinear-mirror/` (`arXiv:2611.24099v1` [`cs.IT,cs.CC`], Gianfranco Bilardi and Carlo Fantozzi, *A Characterization of Rings Where a Linear Transformation and Its Inverse and Transpose Have the Same Information Exchange*, Section 6 `main.tex` L686–687: whether the information exchange under mirror protocols is still the same for a non-linear invertible function $f$ and its inverse $f^{-1}$).
- **Verdict:** **PASS — UNCONTESTED (no external settlement found)**

## Live Checks Run

1. **Local Corpus (`tools/novelty_grep.py`, `RESULTS.md`, `targets/`):**
   - `.venv/bin/python tools/novelty_grep.py "2611.24099" "Bilardi" "Fantozzi" "mirror protocol" --max-per-file 0 --max-total 0`: `8` lines across `3/1113` files, solely indexing `2611.24099v1` in `watch/snapshots/arxiv/{arxiv_submissions.json,arxiv_submissions.md,state.json}`.
   - `RESULTS.md`: `0` matches.
   - `targets/`: only `targets/bilardi-2611.24099-nonlinear-mirror/`.

2. **arXiv (`tools/arxiv_fetch.py abs 2611.24099 --no-cache`):**
   - `['[v1]']` (`2026-11-18`) remains the sole latest version (no `v2+` revision).

3. **GitHub (`gh search code` quoted + unquoted & `gh search repos`):**
   - `gh search code '"2611.24099"'` -> `[]`.
   - `gh search code 2611.24099` -> `5` unrelated astronomy/Boussinesq/weather CSV/DAT hits (`PlanetSpecQ`, `Internship_Work_Renga`, `FBS-Solver`, `FreeROM`).
   - `gh search code '"information exchange" "Bilardi"'` -> `[]`.
   - `gh search repos '2611.24099'` -> `[]`.

4. **ECCC, Papex, Hexagon, Zenodo, OpenAlex, Crossref, & Web:**
   - **ECCC (`https://eccc.weizmann.ac.il/year/2026/`, `317,661` bytes, `TR26-347` latest):** `0` matches.
   - **Papex (`147,972` bytes):** `0` matches.
   - **Hexagon (`watch/snapshots/hexagonmath-index.md`):** `0` matches.
   - **Zenodo (`"2611.24099"`, `"Bilardi" AND "information exchange"`):** `0` hits.
   - **OpenAlex (`?search=2611.24099`):** `0` hits; **Crossref (`"Bilardi" "information exchange"`):** `3` unrelated prior items (`1985`–`1992`).
   - **Web (`search_web` incl. `STOC`/`FOCS`/`CCC`/`ITCS`/`ICALP`/`STACS`/`MFCS`/`ECCC`):** clear (`arXiv:2611.24099v1` only).

## Coverage Limits
- Does not inspect private GitHub repositories or preprints posted after `2026-11-28T05:57Z`.

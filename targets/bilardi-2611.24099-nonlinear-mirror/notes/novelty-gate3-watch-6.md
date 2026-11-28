# Gate 3 Novelty & Sanity Re-Check (`watch-6`) — `targets/bilardi-2611.24099-nonlinear-mirror/`

- **Checked (UTC):** `2026-11-28T06:09:10Z`–`2026-11-28T06:09:33Z`
- **Target:** `targets/bilardi-2611.24099-nonlinear-mirror/` (`arXiv:2611.24099v1` [`cs.IT`, `cs.CC`], Gianfranco Bilardi and Carlo Fantozzi, *A Characterization of Rings Where a Linear Transformation and Its Inverse and Transpose Have the Same Information Exchange*, §6 `L686–687` — **NO** to mirror-protocol invariance of information exchange for non-linear bijections).
- **Verdict:** **PASS (still open, external novelty confirmed; verification check passes)**
- **Label:** `"written proof, internally audited"`

## Local Verification Re-Run
- Paths verified on disk:
  - `targets/bilardi-2611.24099-nonlinear-mirror/TARGET.md`
  - `targets/bilardi-2611.24099-nonlinear-mirror/COUNTEREXAMPLE.md`
  - `targets/bilardi-2611.24099-nonlinear-mirror/verify.py`
  - `targets/bilardi-2611.24099-nonlinear-mirror/AUDIT.md`
  - `targets/bilardi-2611.24099-nonlinear-mirror/notes/check-check-1.md`
  - `targets/bilardi-2611.24099-nonlinear-mirror/notes/check-check-1.py`
- Command: `.venv/bin/python -u targets/bilardi-2611.24099-nonlinear-mirror/notes/check-check-1.py`
- Result: **`PASS`**, `CHECK1_EXIT=0`
- Observed checks:
  - `F_METRICS: I^f=3, L_tree(f)=8; I^(f^-1)=4, L_tree(f^-1)=9 (bit-by-bit & L103-104 DP verified)`
  - `G_N(n=2..5): bijection verified; S(g_2)=3, S(g_2^-1)=4 .. S(g_5)=6, S(g_5^-1)=10`
  - `SOURCE_QUOTE: verbatim match in main.tex L686-687 & post-audit docs verified`

## Live External & Local Novelty Sweep (`<1h`)

1. **Local Corpus (`tools/novelty_grep.py` & `RESULTS.md`):**
   - `.venv/bin/python tools/novelty_grep.py "2611.24099" "Bilardi" "Fantozzi" "mirror protocol" --max-per-file 0 --max-total 0`: `8` lines across `3/1128` files (`watch/snapshots/arxiv/{arxiv_submissions.json,arxiv_submissions.md,state.json}` only).
   - `RESULTS.md`: `0` matches.

2. **arXiv (`tools/arxiv_fetch.py abs 2611.24099 --no-cache`):**
   - `['[v1]']` remains the sole latest version.

3. **GitHub (`gh search code` quoted + unquoted & `gh search repos`):**
   - `gh search code '"2611.24099"'` -> `[]`; `gh search code 2611.24099` -> `5` unrelated astronomy/Boussinesq/weather CSV/DAT files (`PlanetSpecQ`, `Internship_Work_Renga`, `FBS-Solver`, `FreeROM`); `gh search code '"information exchange" "Bilardi"'` -> `[]`; `gh search repos '2611.24099'` -> `[]`.

4. **ECCC, Papex, Hexagon, Zenodo, OpenAlex, Crossref, & Web:**
   - **ECCC (`https://eccc.weizmann.ac.il/year/2026/`, `317,661` bytes, `TR26-347` latest):** `0` matches.
   - **Papex (`147,972` bytes):** `0` matches; **Hexagon (`watch/snapshots/hexagonmath-index.md`):** `0` matches.
   - **Zenodo (`"2611.24099"`, `"Bilardi" AND "information exchange"`):** `0` hits; **OpenAlex (`?search=2611.24099`):** `0` hits.
   - **Crossref (`"Bilardi" "information exchange"`):** `3` unrelated prior works (`1985`–`1992`); **Web (`search_web` incl. `STOC`/`FOCS`/`CCC`/`ITCS`/`ICALP`/`STACS`/`MFCS`/`ECCC`):** clear (`arXiv:2611.24099v1` only).

## Coverage Limits
- Does not inspect private GitHub repositories or preprints posted after `2026-11-28T06:09Z`.

# Gate 3 Novelty Receipt — `phcom-gt23-well-covered-sandwich`

- **Checked (UTC):** `2026-12-14T18:45Z`–`18:46Z`
- **Watcher:** `wch-2b` (independent of Gate 2 `wch-1b`)
- **Verdict:** **Gate 3 PASS** (no prior $\mathsf{\Sigma_2^p}$-completeness proof for unrestricted `WELL-COVERED GRAPH SANDWICH` `phcom [*GT23]` found; ready for Gate 5 on this 20-year classic!)

## Sources Checked & Exact Queries

1. **`RESULTS.md`:**
   - Query: `grep -iE "gt23|well-covered.*sandwich|well.covered.*sigma|disc\.2022\.113253|2510\.09128" RESULTS.md`
   - Result: Hits only on unrelated `bodirsky-2510.09128-sp-csp-undecidable`. Zero hits for `GT23` or well-covered sandwich.

2. **Local watch snapshots (`watch/`):**
   - Query: `.venv/bin/python tools/novelty_grep.py "GT23" "well-covered sandwich" "well-covered graph sandwich" "113253" "2510.09128" "TR06-011"` (926 files)
   - Result: 1 unrelated hit (`oeis-a113253`).

3. **Live `isitsolved.com` (`tools/isitsolved_watch.py`):**
   - Queries: `"well-covered sandwich"`, `"GT23"`, `"2510.09128"`, `"well-covered Sigma_2"`
   - Result: Live API succeeded. `counts={}` on first 3 queries; `well-covered Sigma_2` returned 2 unrelated reports (Lindelöf hypothesis, Erdős 573).

4. **GitHub live search (`gh search`):**
   - `gh search code "well-covered" "sandwich"` -> unrelated docs/recipes/glossary.
   - `gh search issues "well-covered" "sandwich"` -> 5 unrelated issues.

5. **arXiv API (`tools/arxiv_fetch.py query`):**
   - `(all:"well-covered" OR all:"well covered") AND (all:"sandwich" OR all:"Sigma_2" OR all:"polynomial hierarchy")` -> `0` results.

6. **OpenCitations & Crossref (`doi:10.1016/j.disc.2022.113253`):**
   - `3/3` citers resolved independently via Crossref — all orthogonal:
     - `10.1016/j.tcs.2025.115081` (Barros–Ochi–Pinheiro–Souza, Mar 2025, *On Conflict-Free Spanning Tree*)
     - `10.1016/j.ipl.2023.106419` (Agrawal–Fernau–Kindermann–Mann–Souza, Jan 2024, *Recognizing well-dominated graphs is coNP-complete*)
     - `10.3390/sym16060663` (Hayat et al., May 2024, *γ-Endowed and Symmetric γ-Endowed Graphs*)

7. **Fresh web search (`google_search`):**
   - `"well-covered" "sandwich" "Sigma_2" OR "Σ_2" OR "phcom" OR "GT23"` -> only `phcom.pdf`.
   - `"well-covered graph sandwich" OR ("well-covered" "graph sandwich" "complete" 2020..2026)` -> `0` results.

## Not Covered
- Paywalled full-text PDFs of `10.1016/j.disc.2022.113253` and `10.1016/j.ipl.2023.106419` (titles/scopes clear; fixed-$(k,\ell)$ variants documented in Gate 1/2).
- Unindexed preprints/notes not visible as of `2026-12-14T18:46Z`.

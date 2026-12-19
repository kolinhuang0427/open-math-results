# Gate 3 Novelty Receipt — `rs-1401.0400-misere-nimg-mr-bipartite`

- **Checked (UTC):** `2026-12-14T18:33Z`–`18:35Z`
- **Watcher:** `wch-2b` (independent of Gate 2 `wch-1b`)
- **Verdict:** **Gate 3 PASS** (no prior resolution of misère `NimG-MR` on bipartite graphs found; ready for Gate 5)

## Sources Checked & Exact Queries

1. **`RESULTS.md`:**
   - Query: `grep -iE "nimg-mr|nimg|1401\.0400|tcs\.2015\.06\.034|renault" RESULTS.md`
   - Result: Hits only on our own sibling `rs-1401.0400-misere-uvg-bipartite` (which explicitly notes misère `NimG-MR` on bipartite graphs as a separate target).

2. **Local watch snapshots (`watch/`):**
   - Query: `.venv/bin/python tools/novelty_grep.py "NimG-MR" "NimG" "misere-nimg" "1401.0400" "tcs.2015.06.034"` (926 files)
   - Result: `0` lines across `0/926` files.

3. **Live `isitsolved.com` (`tools/isitsolved_watch.py`):**
   - Queries: `"NimG"`, `"NimG-MR"`, `"1401.0400"`, `"misere NimG"`
   - Result: Live API succeeded; `counts={}` on all 4 queries.

4. **GitHub live search (`gh search`):**
   - `gh search code "NimG-MR"`, `gh search code "1401.0400" "NimG"`, `gh search issues "NimG" "misere"` -> `0` hits (cleared cleanly, exit 0).

5. **arXiv API (`tools/arxiv_fetch.py query`):**
   - `all:"NimG" OR (all:"1401.0400") OR (all:"Nim" AND all:"bipartite" AND all:"misere" AND all:"PSPACE")` -> `3` results, all earlier papers: `1401.0400v2` (source), `1208.0722v1` (Duchêne–Renault, normal-play `Vertexnim`/`NimG`), `1101.1507v3` (Burke–George, normal-play Neighboring Nim).

6. **OpenCitations (`doi:10.1016/j.tcs.2015.06.034`):**
   - Cross-checked with `rs-1401.0400-misere-uvg-bipartite` Gate 2/3 (`18:14Z`–`18:25Z`): `2/2` citers unchanged (`doi:10.1214/16-aap1190` trapping games on random lattices; `doi:10.1109/focs52979.2021.00119` / `arXiv:2106.02114` normal-play Grundy values in Undirected Geography).

7. **Fresh web search (`google_search`):**
   - `"NimG" "misère" OR "misere" "PSPACE" OR "bipartite" OR "polynomial"` -> only `1401.0400v2`, `Burke–George` (*Games of No Chance 5*, 2025 reprint of `1101.1507`), and `hal-04495881v2` (WALCOM 2026 subtraction games, explicitly distinguishing `NimG`).

## Not Covered
- Paywalled journal PDF `10.1016/j.tcs.2015.06.034` (checked via `arXiv:1401.0400v2` eprint) and 2015 French HDR thesis / Duchêne 2016 survey chapter (same coverage note as `rs-1401.0400-misere-uvg-bipartite`).
- Unindexed preprints/notes not visible as of `2026-12-14T18:35Z`.

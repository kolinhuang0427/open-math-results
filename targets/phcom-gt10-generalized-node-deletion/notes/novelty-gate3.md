# Gate 3 Novelty Receipt — `phcom-gt10-generalized-node-deletion`

- **Checked (UTC):** `2026-12-14T18:18Z`–`18:20Z`
- **Watcher:** `wch-2b` (independent of Gate 2 `wch-1b`)
- **Verdict:** **Gate 3 PASS** (no prior resolution of $\mathsf{\Sigma_2^p}$-inapproximability for `GENERALIZED NODE DELETION` `[*GT10]` found; ready for Gate 5)

## Sources Checked & Exact Queries

1. **`RESULTS.md`:**
   - Query: `grep -iE "gt10|generalized node deletion|rutenburg|bfb0016284|2211\.02257|mmww|max weighted.*vertex" RESULTS.md`
   - Result: `0` hits.

2. **Local watch snapshots (`watch/`):**
   - Query: `.venv/bin/python tools/novelty_grep.py "GT10" "Generalized Node Deletion" "Rutenburg" "BFb0016284" "2211.02257" "MMWW" "Gapped-MMWW"` (924 files)
   - Result: `0` lines across `0/924` files.

3. **Live `isitsolved.com` (`tools/isitsolved_watch.py`):**
   - Queries: `"Generalized Node Deletion"`, `"Rutenburg"`, `"2211.02257"`, `"phcom GT10"`
   - Result: Live API succeeded. `counts={}` for `Rutenburg`, `2211.02257`, `phcom GT10`; `Generalized Node Deletion` returned 10 unrelated reports (Calderbank–Fishburn cap, antipodal agreement, asymmetric depth, etc.).

4. **GitHub live search (`gh search`):**
   - `gh search repos "generalized node deletion"` -> `0` hits.
   - `gh search issues "generalized node deletion"` -> `0` hits.
   - `gh search code "generalized node deletion"` -> 2 unrelated/known hits (`konaajay/lmsprojectfrontend` JS UI comment; `diptiaswath/studyCoach` extracted paragraph of `2105.08540v1`).

5. **arXiv API (`tools/arxiv_fetch.py query`):**
   - `all:"generalized node deletion" OR (all:"Rutenburg" AND all:"deletion" AND all:"approximation") OR all:"2211.02257"` -> `1` unrelated result (`2009.04249v1`, physics contracting random networks).

6. **OpenCitations (`doi:10.1007/BFb0016284`):**
   - `9` citers total (unchanged from Gate 1; includes `2504.14390` / `LIPIcs.MFCS.2025.35` Defensive Domination — exact $\mathsf{\Sigma_2^p}$-completeness only, no approximation hardness).
   - Semantic Scholar returned `HTTP 429` for `BFb0016284` and `2211.02257` during this pass.

7. **Fresh web search (`google_search`):**
   - `"Generalized Node Deletion" "Rutenburg" OR "phcom" OR "GT10"` -> only `2105.08540v1` (optimal solution recognition $\Pi_2^p$-complete), `2504.14390` (exact Defensive Domination), `Furini–Ljubić–Martin–San Segundo` (exact branch-and-cut), and `phcom.pdf`.
   - `"Generalized Node Deletion" "approximate" OR "inapproximability" OR "hardness" OR "Pi_2" OR "Π_2"` -> additionally Grüne–Wulf (`2502.05348`, exact $\Sigma_2^p$-completeness of min-cardinality interdiction); zero nonapproximability results.

## Not Covered
- Semantic Scholar endpoint (`HTTP 429` on `BFb0016284` and `2211.02257`).
- Paywalled publisher PDFs (`TSUZ01`, `Umans 1999`, `Rutenburg 1994`) — unchanged from Gate 1/2.
- Unindexed preprints/notes not visible via arXiv/OpenCitations/GitHub/`isitsolved`/Google Search as of `2026-12-14T18:20Z`.

# Gate 3 Novelty Receipt — `meyer-stockmeyer-1972-minimal`

- **Checked (UTC):** `2026-12-14T18:29Z`–`18:31Z`
- **Watcher:** `wch-2b` (independent of Gate 2 `wch-1b`)
- **Verdict:** **Gate 3 PASS** (no prior resolution of `MINIMAL` `phcom [*O3]` / Meyer–Stockmeyer 1972 found; ready for Gate 5 on this 54-year classic!)

## Sources Checked & Exact Queries

1. **`RESULTS.md`:**
   - Query: `grep -iE "meyer.stockmeyer|minimal.*pi_2|\[?\*o3\]?|2610\.34516|minimum equivalent" RESULTS.md`
   - Result: Hits only on our own `hemaspaandra-1104.2312-mee-conp-classification` (which credits `arXiv:2610.34516v1` for unrestricted `MEE`, not `MINIMAL`).

2. **Local watch snapshots (`watch/`):**
   - Query: `.venv/bin/python tools/novelty_grep.py "MINIMAL" "2610.34516" "Meyer-Stockmeyer" "Buchfuhrer" "Umans" "co-SSC" "DNF minimization"` (925 files)
   - Result: Only unrelated matches on the word `minimal` (minimal dominating sets, minimal cuts, minimal DFA, etc.) and zero hits for `2610.34516`, `Meyer-Stockmeyer`, `Buchfuhrer`, `co-SSC`, or `DNF minimization`.

3. **Live `isitsolved.com` (`tools/isitsolved_watch.py`):**
   - Queries: `"MINIMAL"`, `"2610.34516"`, `"Meyer Stockmeyer"`, `"DNF minimization"`
   - Result: Live API succeeded. `counts={}` for `2610.34516` and `Meyer Stockmeyer`; `DNF minimization` returned only `IIS-C-2159` (`k`-DNF resolution time-space tradeoffs `0910.3127`); `MINIMAL` top hits are unrelated (Even–Mansour, Feistel, minimal hypersurfaces, MMP, star discrepancy).

4. **GitHub live search (`gh search`):**
   - `gh search issues "2610.34516"` -> `0` hits.
   - `gh search code "2610.34516"` -> only `Charlie-Wang-03/ai4math-radar` listing `2610.34516` (`MEE`) and our own `open-math-results` (`hemaspaandra-1104.2312-mee-conp-classification`).
   - `gh search code "Meyer" "Stockmeyer" "MINIMAL" "Pi_2"` -> only unrelated Lean/theory files (`Yap83.md`, `observable_normal_forms.tex`, `PvNP-Lean`, `cryptoslop`, `joshlf/pnp`).

5. **arXiv API (`tools/arxiv_fetch.py query`):**
   - `id:2610.34516` -> still `2610.34516v1` (`2026-10-25T19:18:36Z`, no v2, no journal_ref, `MEE`-only).
   - `all:"2610.34516" OR (all:"MINIMAL" AND all:"DNF" AND (all:"Pi_2" OR all:"complete" OR all:"Stockmeyer")) OR (all:"minimum equivalent" AND all:"DNF")` -> 3 unrelated results (`2303.06643v1` QBF solvers for MEE, `2212.12756v2` minimal trap spaces in Boolean networks, `1910.02048v5` probabilistic graphs).

6. **OpenCitations (`doi:10.1016/j.jcss.2010.04.006` BU11 & `doi:10.48550/arXiv.2610.34516`):**
   - `OC-2610.34516`: `0` citers.
   - `OC-BU11`: `39` citers total, `3` from 2024+ (`10.1145/3771733` Carmeli–Grohe–Lindner–Standke *Tuple-Independent Representations of Infinite Probabilistic Databases*, `arXiv:2504.12058` *ProvSQL*, and `10.4230/lipics.icdt.2025.35` HTTP 404 on Crossref). None resolve `MINIMAL`.

7. **Fresh web search (`google_search`):**
   - `"2610.34516" OR ("Meyer" "Stockmeyer" "MINIMAL" "Pi_2" "complete" 2025..2026)` -> 0 competing hits.
   - `"MINIMAL" "DNF" "Pi_2^p-complete" OR "Π_2^p-complete" OR "Sigma_2" "2026"` -> only Buchfuhrer–Umans (`MEE`), Calò–Levy (`2303.06643`), and unrelated neural network / knowledge compilation slides.

## Not Covered
- `10.4230/lipics.icdt.2025.35` returned HTTP 404 on Crossref (note: ICDT 2025 proceedings are database theory).
- Unindexed preprints/notes not visible via arXiv/OpenCitations/GitHub/`isitsolved`/Google Search as of `2026-12-14T18:31Z`.

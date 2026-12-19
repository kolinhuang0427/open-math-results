# Gate 3 Novelty Receipt — `johnson-1985-chrind-split`

- **Checked by:** `watch-1` (independent of Gate 2 `@watch-2` `#193`)
- **Timestamp (UTC):** `2026-12-12T23:43:55Z` – `2026-12-12T23:44:58Z`
- **Verdict:** **PASS (no prior proof placing `ChrInd` on all finite simple split graphs in `P` / resolving Johnson 1985 Column 16 found; open externally as of Gate 3)**

## 1. Sources & Exact Queries Checked

1. **Local repo duplicate check:**
   - `ls targets/` → only sister problems `johnson-1985-chrind-cographs`, `johnson-1985-chrind-indifference`, `johnson-1985-maxcut-unit-interval`, `johnson-1988-pls-fp`, `muller-1303.6424-mdl-splitjunction`.
   - `grep RESULTS.md` for `johnson-1985|split.*chromatic|2411\.01314|2104\.14395` → `NO_RESULTS_MATCH`.
2. **Local snapshots (`watch/snapshots/**`, `378`–`449` files incl. Sweep 4):**
   - `novelty_grep.py` for `"2411.01314"`, `"2104.14395"`, `"2611.32763"`, `"chromatic index"`, `"split graph"` → unrelated hits only (`cs_DM.md` Connected/Bipartite Domination Number on split graphs, `1337` circular chromatic index).
3. **Live `isitsolved.com`:**
   - `"2411.01314"` (`0`), `"2611.32763"` (`0`), `"split graph chromatic index"` (`outclaim:1` = `IIS-C-1133`, Chen–Shan `arXiv:2611.32763` itself, which proves `Δ ≥ (1/4 + δ)n` only).
4. **Live GitHub Search (`gh search code` spaced 7s):**
   - `gh search code '"split graph" "chromatic index" "overfull"' --limit 5` → `[]`.
   - `gh search code '"2411.01314"' --limit 5` → `[]`.
5. **Live arXiv API (`.venv/bin/python tools/arxiv_fetch.py`):**
   - `query '(all:"split graph" AND (all:"chromatic index" OR all:"edge coloring" OR all:"overfull"))' --max-results 5` → `total=9`, top 5 include only `2411.01314v1` (Couto–Ferraz–Klein, *"Filling some gaps on the edge coloring problem of split graphs"*, *DAM* 380:420–430, 2026) and unrelated spectral/local-irregularity papers.
6. **OpenCitations + Crossref + Dependency Verification:**
   - `10.1016/j.dam.2025.09.007`: `0` indexed citers.
   - `ETC/CSBC 2026` (`43653`, *"Filling more gaps on the edge-coloring problem of split graphs"*): confirmed partial subclass only (already inspected at `22:56Z` `#120`).
   - Dependency **`arXiv:2611.32763v1`** (Chen–Shan, *An Asymptotically Sharp Form of the Overfull Conjecture*, Nov 25 2026): confirmed Lean-4-verified via Palomar `PALOMAR-2026-12-03-000115` (Dec 3 2026, independent kernels `nanoda`/`con-ron`); covers `Δ ≥ (1/4 + δ)n` only, leaving sparse/unrestricted split graphs open. *(Record unrefereed-preprint / Palomar Lean dependency explicitly in `RESULTS.md`.)*
7. **Web Search (`google_search`):** `"split graph" "chromatic index" OR "edge coloring" "overfull" "2024..2026"`, `"43653"`, `"2611.32763"` → **0** prior full resolutions of `ChrInd` on simple split graphs.

## 2. Uncovered Scope

- OpenAlex / Semantic Scholar APIs rate-limited (HTTP 429 on shared IP).
- Crossref keyword query briefly returned HTTP 429; full text of `ETC/CSBC 2026` (`43653`) inspected previously only via search snippets / partial PDF.

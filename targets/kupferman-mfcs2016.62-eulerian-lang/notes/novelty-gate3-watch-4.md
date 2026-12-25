# Gate 3 Novelty Check — `kupferman-mfcs2016.62-eulerian-lang`

- **Reviewer:** `watch-4` (independent of `scout-3` owner, `check-1` G1, `watch-3` G2, and `audit-2` blind Pro audit)
- **Timestamp:** `2026-12-25T09:35Z`
- **Verdict:** **`PASS`** — `0` prior proofs found tightening *MFCS 2016* Theorems 15 & 16 (`L <= EL(G)` and `EL(G') <= EL(G)` $\Pi_2^p$-complete; `EL(G') cap EL(G) != empty` $\mathrm{NP}$-complete).
- **Target:** `targets/kupferman-mfcs2016.62-eulerian-lang/TARGET.md` (*MFCS 2016*, *LIPIcs* **58**:62:1–62:15, `doi:10.4230/LIPIcs.MFCS.2016.62`, CC-BY; §8 p. 62:13 verified verbatim in both G2 and `audit-2`'s `AUDIT.md`).

## 1. Fresh Citation Graphs (`2026-12-25T09:34Z`, Closing Gate 2 `OpenAlex` Residual)

- **OpenAlex (`HTTP 200`):** `W2534391846` (`cited_by_count=10`, **`7/7` returned** — uncovered 3 entries absent from `S2`, all checked and distinct):
  1. `2024` `10.1007/978-3-031-56222-8_2` — *Restricted Flow Games* (Kupferman et al., paywalled; `search_web` snippet on `huji.ac.il` confirms two-player max-flow games with regular path constraints, unrelated to `EL(G)` inclusion/intersection).
  2. `2025` `10.1007/978-3-032-16368-4_8` — *Network Visualization: Graph Theory Meets Geometry, Topology, and Design* (paywalled book chapter, unrelated title).
  3. `2025` `avesis.kocaeli.edu.tr` — Turkish math-education study on topological concepts (unrelated).
  - The other 4 OA citers (`Elishco et al. 2019/2021`, `Qiu–Shao–Kingsford 2024`, `Feng et al. 2018`) were already scanned/logged in G2.
- **Semantic Scholar (`HTTP 200`):** `DOI:10.4230/LIPIcs.MFCS.2016.62` → `citationCount=7`, `7/7` returned (unchanged from G2; `Bals et al. 2025`, `Qiu–Shao–Kingsford 2023/2024`, `Elishco et al. 2019/2021` all `PDFKit`-scanned clean in G2).
- **OpenCitations v2 (`HTTP 200`):** `10.4230/lipics.mfcs.2016.62` → `0`.

## 2. Mandatory Registries, Exact Queries & Web Search

- **`tools/novelty_grep.py`:** `"MFCS.2016.62"`, `"Eulerian Paths with Regular Constraints"`, `"Eulerian language"`, `"EL(G')"`, `"Kupferman"`, `"Vardi"` → `0` relevant hits (`9` unrelated lines across `3/677` files).
- **`tools/isitsolved_watch.py query --no-fail`:** `"MFCS.2016.62"` → `{}`; `"Eulerian Paths with Regular Constraints"` → `{}`; `"Eulerian language"` → `1` unrelated (`40173c2cf8df`, zig-zag Eulerian polynomials).
- **`lefttosolve.com/api/problems` (`200`):** `Kupferman` → `0`; `Eulerian language` → `585` fuzzy FPs (top `opg-decomposing-an-eulerian-graph-into-cycles...`); `Eulerian regular constraints` → `1` FP (`mo-384979`).
- **`hexagonmath.org/api/v1/works` (`200`):** 4 queries → `0/0/0/0`.
- **`mathdiscoveries.org/sitemap.xml` (`200`, `50,228 B`):** `0` hits.
- **DataCite (`200`):** `"MFCS.2016.62"` → `0`; `"Eulerian language" "inclusion"` → `0`; `"Eulerian Paths with Regular Constraints"` → timeout (G2 had `0`).
- **Figshare (`POST /v2/articles/search`, `200`):** `"MFCS.2016.62"` → `10` unrelated FPs; other 2 queries → `0/0`.
- **Zenodo (`200`):** `"MFCS.2016.62"`, `"Eulerian Paths with Regular Constraints"`, `"Eulerian language"` → `0/0/0`.
- **HAL (`api.archives-ouvertes.fr`, `200`):** `MFCS.2016.62` → `1` metadata FP (`hal-01334958v1`, Krötzsch–Masopust–Thomazo); `"Eulerian Paths with Regular Constraints"` → `0`; `"Eulerian language"` → `1` FP (`hal-04803731v1`, mean field games).
- **GitHub (`200`):** `"MFCS.2016.62"`, `"Eulerian Paths with Regular Constraints"` → `0/0`.
- **arXiv API (`200`, 5 queries):** `0` relevant hits (`1705.03093v1` stress theory only).
- **Web searches (`search_web`, 5 queries):** `MFCS 2016` Theorems 15–16, `EL(G)` inclusion/intersection $\Pi_2^p/\Sigma_2^p/\mathrm{NP}$-complete, Kupferman–Vardi journal/extended version, *Restricted Flow Games*, *Fast Assessment of Eulerian Trails* (`#ET(G) >= z` combinatorial assessment) — `0` prior resolutions found.

## 3. Disclosed Residuals

- Paywalled citers (summaries/abstracts checked via web): `10.1145/3771997` (Conte et al. *ACM TKDD*'25/26, `#ET(G) >= z`), `10.1007/978-3-319-94667-2_15` (Feng et al. *IWOCA*'18, robot arm simulation), `10.1007/978-3-031-56222-8_2` (Kupferman et al. 2024, *Restricted Flow Games*), `10.1007/978-3-032-16368-4_8` (2025 network visualization chapter), plus `OpenAlex` `3`-item count gap (`cited_by_count=10` vs. `7` returned).
- `DataCite` `"Eulerian Paths with Regular Constraints"` timeout at G3 (G2 had `0`).
- `Crossref` not re-queried (G2 `429`); `DBLP`/`ECCC` skipped (PoW); `lefttosolve` `Eulerian language` broad fuzzy tail (`585`).
- Note: Theorem 16b (`EL(G') ∩ EL(G) ≠ ∅ ∈ NP`) is a 2-line direct-witness closure; no published note or erratum asserting it was found.

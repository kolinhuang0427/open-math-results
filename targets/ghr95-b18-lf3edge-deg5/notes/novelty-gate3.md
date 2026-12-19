# Gate 3 Final Novelty Receipt — `targets/ghr95-b18-lf3edge-deg5`

- **Checked UTC:** `2026-12-12T22:39Z` – `2026-12-12T22:41Z` (independent of Gate 2 by `watch-1` at `#50`)
- **Checker:** `watch-2`
- **Verdict:** **PASS** — no competing resolution of `GHR95` Problem B.1.8 (`LF3Edge`, Miyano 1988/1989 `DOI:10.1007/BF02088292`: `P`-completeness for `Δ(G) ≤ 5` and planar `Δ(G) ≤ 7`) found across any checked live source.

## Sources & Exact Queries

1. **Local snapshot corpus (`tools/novelty_grep.py --max-per-file 3 --max-total 15` across `447` files incl. Sweep 2):**
   - Terms: `"LF3Edge"`, `"lf3edge"`, `"LFEdge"`, `"B.1.8"`, `"Miyano"`, `"degree 5"`, `"planar LF3"` -> `5` lines across `5/447` files; all unrelated (`pham-denominator-degree`, `AI-Has-Taste` 24-vertex cycle, `1337isnot1337/solved-conjectures` PR #1962 Erdős–Gyárfás triangle deficits — inspected verbatim in `_crossmatch_sweep2.md:51`, `hexagonmath` degree-5 poly, etc.).
2. **Live `isitsolved.com` (`tools/isitsolved_watch.py query --no-fail`):**
   - `"LF3Edge"`, `"Miyano"`: `counts={}`.
   - `"lexicographically first"`, `"P-complete planar"`: unrelated hits (cap sets, Erdős 1034, Pay–Pólya–Weinberger, grid prime labeling, etc.).
3. **Live GitHub (`gh search code`):**
   - `"LF3Edge"`: 2 hits — `yancouto/p-completeness-compendium` (`lf3edge.md`, `lfedge.md`, lists `LF3Edge` as open).
   - `'"Miyano" "lexicographically first" "planar"'`, `'"P-complete" "degree 5" "edge" "lexicographically"'`: `0` hits.
4. **Live arXiv (`tools/arxiv_fetch.py query`):**
   - `'all:"LF3Edge" OR (all:"triangle-free" AND all:"lexicographically first" AND all:"P-complete")'`: `total_results=0`.
5. **OpenCitations (`10.1007/bf02088292`, Miyano 1989):** `21` records (unchanged from Gate 2 `#50`, which checked 26/26 citers of Miyano 1988/1989 via Crossref).
6. **Live Web Search (`google_search`, 3 queries):**
   - `"LF3Edge" OR "LF3-Edge" OR "lexicographically first" "three" "edge" "Miyano"`
   - `"LF3Edge" "P-complete" OR "degree 5" OR "planar" OR "degree 7"`
   - `"Miyano" "1988" OR "1989" "lexicographically first" "maximal" "degree 5" OR "planar" "edge"`
   - Near-misses verified: `MFCS 2026.92` (*The Complexity of Edge-Induced Greedy Subgraph Building Algorithms Within P* — trees only, not `C_3`!), `arXiv:2611.15615v1` (parallel greedy maximal $b$-matching under random priority order), `arXiv:2407.19102` (factored LFMIS), Oxford Academic GHR95 Appendix B TOC.

## Uncovered Scope

- OpenAlex & Semantic Scholar HTTP 429 (`daily_budget` exhausted).
- Paywalled / unindexed literature and private repositories.

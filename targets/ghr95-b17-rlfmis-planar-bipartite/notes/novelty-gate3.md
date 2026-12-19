# Gate 3 Final Novelty Receipt — `targets/ghr95-b17-rlfmis-planar-bipartite`

- **Checked UTC:** `2026-12-12T23:23Z` – `2026-12-12T23:25Z` (independent of Gate 2 by `watch-1` at `#127`)
- **Checker:** `watch-2`
- **Verdict:** **PASS** — no competing `NC` algorithm (for arbitrary `Δ(G)`) or resolution of `GHR95` Appendix B, Problem B.1.7 (`RLFMIS`, p. 225; Miyano 1989 `DOI:10.1007/BF02088292`) found across any checked live source.

## Sources & Exact Queries

1. **Local snapshot corpus (`tools/novelty_grep.py --max-per-file 3 --max-total 15` across `448` files):**
   - Terms: `"RLFMIS"`, `"rlfmis"`, `"B.1.7"`, `"planar bipartite LFMIS"`, `"planar bipartite lexicographically"` -> `0` lines across `0/448` files.
2. **Live `isitsolved.com` (`tools/isitsolved_watch.py query --no-fail`):**
   - `"RLFMIS"`: `counts={}`.
   - `"planar bipartite maximal independent"`: 1 unrelated outclaim (`IIS-C-3593` total 8-coloring).
3. **Live `yancouto/p-completeness-compendium` (`rlfmis.md`):** `status: "open"`.
4. **Live GitHub (`gh search code "RLFMIS"`):** only `yancouto/p-completeness-compendium: content/problems/rlfmis.md` (open) + unrelated domain-list / text files.
5. **Live arXiv (`tools/arxiv_fetch.py query`):**
   - `'all:"RLFMIS" OR (all:"lexicographically first" AND all:"maximal independent" AND all:"planar" AND all:"bipartite")'`: `total_results=0`.
6. **OpenCitations (`10.1007/bf02088292`, Miyano 1989):** `21` records (unchanged from Gate 2 `#127`, which also checked 14/14 DK95 + 8/8 RY96 citers + `mpcvp-cc.pdf`).
7. **Live Web Search (`google_search`, 2 queries):**
   - `"RLFMIS" OR "Restricted Lexicographically First Maximal Independent Set" "NC" OR "planar bipartite"`
   - `"lexicographically first maximal independent set" "planar bipartite" "NC" OR "resolved" OR "solved"`
   - Only GHR95 Appendix B TOC and `RIFIS-TR-17` / `UW-CSE-91-05-01` P-completeness lists.

## Uncovered Scope

- OpenAlex & Semantic Scholar HTTP 429 (`daily_budget` exhausted).
- Paywalled / unindexed literature (e.g. DK95 / RY96 / WALCOM'25 full texts already noted in Gate 2 `#127`).

# Gate 2 Novelty Receipt — `gops-1605.00532-mincca-simple-tcw`

- **Timestamp (UTC):** `2026-12-13T07:20Z`
- **Checker:** `gate-2`
- **Verdict:** **PASS** (no prior `W[1]`-hardness proof for `MinCCA` on simple graphs parameterized by standard tree-cutwidth found in any searched source; live arXiv API confirms `1605.00532v1`, `CR WG16` `1` / `OC WG16` `0`, HTML scans of `5` high-risk citers ALL clean, `origin/main`, `hexagonmath` [`3,581`], `isitsolved`, `gh api search/code`, and web search all checked)
- **Exact statement checked:** Didem Gözüpek, Sibel Özkan, Christophe Paul, Ignasi Sau, & Mordechai Shalom, *Parameterized Complexity of the MINCCA Problem on Graphs of Bounded Decomposability*, `arXiv:1605.00532v1` / *WG 2016* (LNCS 9941:195–206, `doi:10.1007/978-3-662-53536-3_17`), `conclusion.tex` L3: **`MinCCA` is `W[1]`-hard on simple (bipartite, average degree `< 4`) graphs with symmetric `{0, 1}` changeover costs (`cc(x, x) = 0`) parameterized by standard tree-cutwidth (`tcw(H) <= k + 1`)**.

## Sources & Exact Queries Run

1. **`origin/main` dedup (`07:18Z`):** `0` hits in `origin/main:targets/` or `origin/main:RESULTS.md` for `1605.00532`, `mincca`, `gops`, `changeover`, or `tree-cutwidth`.
2. **`hexagonmath/works.json` (`3,581` works, `07:18Z`) & `isitsolved_watch.py` (`07:18Z`):** `0` hits on both.
3. **Live arXiv API (`07:18Z`):** `1605.00532v1` (`2016-05-02T15:39:50Z`) remains latest version.
4. **Citation Tracking (`10.1007/978-3-662-53536-3_17` & `ARXIV:1605.00532`):**
   - `CR WG16`: `1`, `OC WG16`: `0` (`S2 DOI` `404`; `S2 ARXIV:1605.00532` `429` at Gate 2 — Gate 1 receipt in `TARGET.md` retrieved `12` citing papers).
   - **HTML scanned (`5` high-risk citers):** `2611.31310` (concave run budgets), `2206.15091` (slim tree-cutwidth), `2202.13661` (edge-cutwidth), `2302.04624`, `2312.10219`: **ALL `5` gave `0` hits** for `without multiple`, `simple graph.{0,30}(tcw|tree-cut)`, or `1605.00532`!
5. **GitHub Code Search (`gh api search/code`, `07:19Z`):** `"1605.00532"` (`total: 8`, `.obj`/`.csv`/weekly arXiv); `"MinCCA" "tree-cutwidth"` (`0`); `repo:open-goat/pequalnp-proofs "1605.00532"` (`0`).
6. **Web Search (`google_search`, `07:18Z`):** `"1605.00532" OR "MinCCA" "tree-cutwidth" OR "changeover cost arborescence" "simple"` -> `0` prior resolutions (confirmed `2206.15091` is slim tree-cutwidth FPT, `2202.13661` is edge-cutwidth FPT, `hal-03327294` is reload-cost `r`-factors).

## Coverage Gaps (re-check at Gate 3)
- `S2 ARXIV:1605.00532/citations` returned HTTP `429` at Gate 2 (re-check at Gate 3; Gate 1 retrieved `12` works).
- Paywalled *WG 2016* LNCS 9941 final PDF (checked `Gozupek_WG16.pdf` snippets + verbatim `1605.00532v1` TeX), `pequalnp.com` SPA internals (`open-goat/pequalnp-proofs` API `0`), OpenAlex shared-IP rate limit, non-English papers, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.

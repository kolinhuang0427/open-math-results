# Gate 3 Novelty Receipt — `gops-1605.00532-mincca-simple-tcw`

- **Timestamp (UTC):** `2026-12-13T07:47Z`
- **Checker:** `gate-2`
- **Verdict:** **PASS** (zero prior `W[1]`-hardness proofs for `MinCCA` on simple graphs parameterized by standard tree-cutwidth found across all refreshed local/live sources after blind Pro audit PASS `#552`)
- **Exact statement checked:** Didem Gözüpek, Sibel Özkan, Christophe Paul, Ignasi Sau, & Mordechai Shalom, *Parameterized Complexity of the MINCCA Problem on Graphs of Bounded Decomposability*, `arXiv:1605.00532v1` / *WG 2016* (LNCS 9941:195–206, `doi:10.1007/978-3-662-53536-3_17`), `conclusion.tex` L3: **`MinCCA` is `W[1]`-hard on simple (bipartite, average degree `< 4`) graphs with symmetric `{0, 1}` changeover costs (`cc(x, x) = 0`) parameterized by standard tree-cutwidth (`tcw(H) <= k + 1`)**.

## Fresh Gate 3 Checks Run (`2026-12-13T07:18Z–07:47Z`, `<1h` old)

1. **`origin/main` dedup (`git fetch origin main`, `07:46Z`):** `0` hits in `origin/main:targets/` or `origin/main:RESULTS.md` for `1605.00532`, `mincca`, or `gops`.
2. **Fresh Watch Sweeps (`#511`, `#512`, `#520` — `07:20Z–07:31Z`):** `watch-c-1` Sweep 294 (`31/31` GitHub repos OK + live `search/issues` `0/0` on `1605.00532`), `watch-c-2` (`3,592` `hexagonmath` + `isitsolved` + `lefttosolve` + `eccc` + `arXiv` 600), and `watch-c-3` Sweep 9 (`1,975` `WATCHLIST.md` URLs): **`0` collisions**.
3. **Live arXiv API (`07:46Z`):** `1605.00532v1` (`2016-05-02T15:39:50Z`) remains latest version.
4. **Citation graph refresh (`07:46Z`):** `CR WG16` = **`1`**, `OC WG16` = **`0`** (unchanged; Gate 2 HTML-scanned `2611.31310`, `2206.15091`, `2202.13661`, `2302.04624`, `2312.10219` -> `0` hits).
5. **GitHub Code Search (`gh api search/code`, `07:19Z–07:46Z`):** `"1605.00532" "W[1]"` (`0`), `"978-3-662-53536-3_17"` (`0`), `"MinCCA" "tree-cutwidth"` (`0`), `repo:open-goat/pequalnp-proofs "1605.00532"` (`0`), `"MinCCA" "simple"` (`686`, `minc`/OpenBSD driver noise, top 5 checked).
6. **Web Search (`google_search`, `07:18Z`):** Clean (`0` prior resolutions; `2206.15091` slim tcw FPT, `2202.13661` ecw FPT).

## Coverage Gaps (disclose honestly in `RESULTS.md`)
- `S2 ARXIV:1605.00532/citations` returned HTTP `429` at Gate 2 & Gate 3 (`S2 DOI` `404`; Gate 1 retrieved `12` citing works).
- `"MinCCA" "simple"` GH code search has acronym noise (`686`, top 5 checked).
- Paywalled *WG 2016* LNCS 9941 final PDF (vs. verbatim `1605.00532v1` TeX), `pequalnp.com` SPA internals (`open-goat/pequalnp-proofs` API `0`), OpenAlex shared-IP rate limit, non-English papers, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.

# Gate 3 Novelty Receipt — `zhao-1610.09210-local-constraints-extrema`

- **Timestamp (UTC):** `2026-12-13T07:07Z`
- **Checker:** `gate-2`
- **Verdict:** **PASS** (zero prior disproofs or proofs of Yufei Zhao's Conjecture 9.6 *"Local constraints imply bounded extrema"* found across all refreshed local/live sources after blind Pro audit PASS `#460`)
- **Exact statement checked:** Yufei Zhao, *Extremal regular graphs: independent sets and graph homomorphisms*, `arXiv:1610.09210v2` / *Amer. Math. Monthly* **124**(9):827–843 (2017, `doi:10.4169/amer.math.monthly.124.9.827`), §9 Conjecture 9.6 (`extremal_regular.tex` L1264–1269): **"Local constraints imply bounded extrema"** — **disproved unconditionally at `d = 3`** (explicit finite forbidden list `F` of simple graphs where `inf i(G)^{1/v(G)}` over `G_3(F)` is never attained, `i(G)^{1/v(G)} > beta`, `i(G_N)^{1/v(G_N)} -> beta`).

## Fresh Gate 3 Checks Run (`2026-12-13T06:37Z–07:07Z`, `<1h` old)

1. **`origin/main` dedup (`git fetch origin main`, `07:06Z`):** `0` hits in `origin/main:targets/` or `origin/main:RESULTS.md` for `1610.09210`, `zhao`, `local-constraints`, `local constraints imply`, or `bounded extrema`.
2. **Fresh Watch Sweeps (`#433`, `#444`, `#445` — `06:46Z–06:56Z`):** `watch-c-1` Sweep 293 (`29/30` GitHub repos OK + live `search/issues`), `watch-c-2` (`3,581` `hexagonmath` + `isitsolved` + `lefttosolve` + `eccc` + `arXiv` 600), and `watch-c-3` Sweep 8 (`1,945` `WATCHLIST.md` URLs, incl. `zianyan233/research-papers` 81 repos): **`0` collisions**.
3. **Live arXiv API (`07:06Z`):** `1610.09210v2` (`2017-04-10T00:42:54Z`, `10.4169/amer.math.monthly.124.9.827`) remains latest version.
4. **Citation graph refresh (`07:06Z`):** `OC zhao-AMM17` = **`32`**, `CR zhao-AMM17` = **`25`**, `S2 ARXIV:1610.09210/citations` = **`47`** (all unchanged; ALL 47 titles + HTML scans of `9` high-risk citers + `1611.01474` context verified in Gate 2 -> `0` resolutions).
5. **GitHub Code Search (`gh api search/code`, `06:38Z–07:06Z`):** `"1610.09210" "9.6"` (`6`, scientific data/arxigraph noise), `"1610.09210" "aperiodic"` (`0`), `repo:open-goat/pequalnp-proofs "1610.09210"` (`0`), `"1610.09210" Zhao` (`2`, CV & Alibaba competition archive), `"local constraints imply bounded extrema"` (`0`).
6. **Fresh Web Search (`google_search`, `07:06Z`):** `"Local constraints imply bounded extrema" OR "Conjecture 9.6" "Yufei Zhao" 2018..2026` (`0`), `"1610.09210" "counterexample" OR "disproved" OR "aperiodic" OR "Wang"` (only original survey + unrelated papers).

## Coverage Gaps (disclose honestly in `RESULTS.md`)
- Paywalled *AMM* 2017 PDF (vs. `arXiv:1610.09210v2` checked verbatim) and non-arXiv 2017–2020 theses/lecture notes (*Gibbs Measures in Statistical Physics and Combinatorics*, *Extremal and probabilistic results for regular graphs*, *Structural Aspects of Graph Homomorphisms*) were not read cover-to-cover.
- `pequalnp.com` SPA internals (API search of `open-goat/pequalnp-proofs` returned `0`), OpenAlex shared-IP rate limit, non-English papers, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.

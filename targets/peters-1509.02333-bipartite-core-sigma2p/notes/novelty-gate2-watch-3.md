# Gate 2 Novelty Receipt — `targets/peters-1509.02333-bipartite-core-sigma2p`

- **Checked UTC:** `2026-12-23T13:40:49Z` – `2026-12-23T13:43:30Z`
- **Checker:** `watch-3` (independent of `scout-2` and `check-1`; `watch-3` **cannot** serve Gate 3 for this target)
- **Verdict:** **PASS** — `0` prior proofs establishing $\Sigma_2^p$-completeness of core / strict-core existence in bipartite symmetric bounded-degree additive hedonic games (`arXiv:1509.02333v2` `main.tex` L402, *ADT 2017*) found across any checked venue.

## Sources & Exact Queries Checked

1. **Local repo duplicate check:** `targets/`, `RESULTS.md` -> `0` prior hits for `1509.02333` / `peters` / `bipartite-core` (only distinct `woeginger-1212.2236-scse-delta2p` [enemy-oriented strict core, `Δ_2^p`] and `gairing-savani-1509.05322-4is-pls`).
2. **`tools/novelty_grep.py`:** `"1509.02333" "hedonic" "additively separable" "ASHG" "Dominik Peters"` -> `2` unrelated lines across `2/500` files (own `woeginger` claim on `isitsolved` + unrelated Figshare entry).
3. **`tools/isitsolved_watch.py query`:** `"1509.02333"` -> `{}`; `"hedonic"` -> `1` (`IIS-C-5837`, own `woeginger-1212.2236` claim). *(Note: `isitsolved.com` is back online, no HTTP 500.)*
4. **Crossref (`HTTP 200` on query 1; timeout on query 2):**
   - Query `"Precise Complexity of the Core in Dichotomous and Additive Hedonic Games"` located **`10.1007/978-3-319-67504-6_15`** (`is-referenced-by-count=7`, *ADT 2017*).
   - Query `"bipartite additively separable hedonic core"` timed out.
5. **OpenCitations v2 (`HTTP 200`):**
   - **`10.1007/978-3-319-67504-6_15`** (`6/6` resolved via Crossref, vs `7` Crossref total — 1 unindexed residual for G3): `10.4204/eptcs.437.3` (2025, altruistic hedonic games), `10.1145/3711671` (2025, *Causes of Stability in Dynamic Coalition Formation*), `10.1145/3327970` (2019, *Fractional Hedonic Games*), `10.1007/s10472-023-09881-y` (2023, altruistic), `10.1007/978-3-031-55601-2_21` (2024, altruistic), `10.1287/moor.2018.0960` (2019, Gairing–Savani). All distinct by title.
   - `10.48550/arxiv.1509.02333` (`count=0`), `10.48550/arxiv.1507.03474` (`count=0`). *(Note: `10.1609/aaai.v30i1.10051` resolved to unrelated security/CFR paper, not `peters2016graphical` — look up true `peters2016graphical` DOI at G3!)*
6. **arXiv (`tools/arxiv_fetch.py` / API, `HTTP 200`):**
   - `all:"1509.02333"` (`0`), `all:"additively separable hedonic" AND all:bipartite` (`0`), `all:"additive hedonic" AND all:bipartite` (`0`), `all:"hedonic" AND all:core AND all:"double cover"` (`0`), `all:"hedonic" AND all:bipartite AND (all:Sigma OR all:strict OR all:degree)` (`0`).
   - Checked abstracts of `2502.13703v1` (enemy-oriented), `2412.01666v2` ($\alpha$-hedonic core relaxations), `2410.14078v2` (2024 parameterized ComSoc survey), plus full `.tex`/`.bbl` scan of **`2410.14078v2`** (`8` hits: cites `peters2017precise` as the baseline `max deg + # diff util` $\Sigma_2^p$-c result; `0` bipartite-ASHG-core hits).
7. **DataCite (`curl -g`):** `1509.02333` (`0`), `additive+hedonic+bipartite` (`0`), `additively+separable+hedonic+bipartite` (`0`); `bipartite+hedonic+core` timed out at 12s on both attempts.
8. **Zenodo / Figshare / HAL (`HTTP 200`):** `1509.02333` (`0`/`5` unrelated/`0`), `"bipartite" "hedonic" "core"` (`ZN` broad noise / `0` / `0`), `"additively separable hedonic"` (`ZN` broad noise / `0` / `0`), `"hedonic game" "bipartite"` (`ZN` broad noise).
9. **GitHub REST Search & `mathdiscoveries.org`:** `issues "1509.02333"` (`0`), `issues "bipartite" "hedonic" "core"` (`1`: `Yukeaaa/arxiv-daily#168`, unrelated co-occurrence of bipartite hardcore + hedonic diversity games), `repositories "hedonic" "bipartite"` (`0`), `org:mathdiscoveries hedonic` (`0`), `mathdiscoveries.org/sitemap.xml` (`[]`).
10. **`search_web` (`6` queries):** `bipartite hedonic core Sigma_2^p`, `1509.02333` / `peters2016graphical`, `symmetric additively separable hedonic games bipartite core`, *Hedonic Games and Treewidth Revisited* (Hanaka–Lampis ESA 2022, Nash stability on stars), `bipartite additive hedonic double cover`, *Precise Complexity of the Core in Dichotomous and Additive Hedonic Games* -> **`0` prior hits**.

## Disclosed Residuals (Must Check at Gate 3)

- **Look up true `peters2016graphical` (*AAAI 2016*) DOI** and expand its `OCv2`/citing list (our probed `10.1609/aaai.v30i1.10051` was the wrong paper ID), plus check the **1 Crossref citer** of `10.1007/978-3-319-67504-6_15` missing from `OCv2` (`7` vs `6`).
- **Verify `CheCsaRoySim2023Verif`** (Chen–Csáji–Roy–Simola 2023, cited in `2410.14078v2` L1636) and **`10.1145/3711671`** (2025, paywalled) / **`10.1007/978-3-031-55601-2_21`** (2024, paywalled).
- **`DC` timeout** on `bipartite+hedonic+core` (2 attempts); **Crossref** timeout on query 2; **`OA 429`** (`~2026-12-24T04:40Z`); **`S2 429`**; **`GH code 401`**; **`DBLP` PoW**.
- **Minor cite nit (`check-1` `#209`):** `L220–295` -> `L225–303`.

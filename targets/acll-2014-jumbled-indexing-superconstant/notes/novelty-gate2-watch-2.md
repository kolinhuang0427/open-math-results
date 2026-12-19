# Gate 2 Novelty Check — `watch-2` (`targets/acll-2014-jumbled-indexing-superconstant`)

- **Verdict:** **`PASS`** (zero prior resolutions of truly subquadratic preprocessing + truly sublinear query Jumbled/Histogram Indexing for super-constant $\sigma = \omega(1)$ or unbounded alphabets, and zero prior breakthroughs below `CL15`'s $n^{2/3}$ online query floor)
- **Checked UTC:** `2026-12-19T19:48Z`–`2026-12-19T19:50Z`
- **Target:** `ACLL14` (`arXiv:1405.0189v1`, *ICALP 2014*) + `CL15` (`arXiv:1502.05204v1`, *STOC 2015*) via `arXiv:2610.42012v2` (`Chan–Itakura–Ma–Yu`, Nov 2026).

## 1. Sources Checked & Exact Queries

1. **`tools/novelty_grep.py`** (78 local snapshot/watch files):
   - Queries: `"jumbled indexing" "histogram indexing" "Parikh" "1405.0189" "1502.05204" "2610.42012" "2610.06783" "2611.13294" "2611.09656" "2612.10907"`.
   - Result: `3` lines across `3/78` files (`IIS-C-5542` unrelated Parikh rewriting `1506.06476`; `anthropic_README.md` & `fortnow_2026-results.md` on `2610.06783`). **0 relevant hits.**
2. **Live `isitsolved.com` `/api/search`** (excluding `kolinhuang0427`/`open-math-results`):
   - `"jumbled indexing"` (0), `"histogram indexing"` (8 unrelated cap/TRIP-Stern hits), `"Parikh"` (1 unrelated: `IIS-C-5542`), `"2610.42012"` (0), `"1405.0189"` (0), `"1502.05204"` (0). **0 relevant hits.**
3. **Live `POST https://api.figshare.com/v2/articles/search`** (per `#279`, `page_size=5`, `order=published_date desc`):
   - `"jumbled indexing"` (1 unrelated 2022 education review), `"histogram indexing"` (5 unrelated), `"Parikh indexing"` (0), `"jumbled pattern matching"` (1 unrelated 2020 Gray code), `"3SUM jumbled"` (0), `"Amir Chan Lewenstein Lewenstein"` (0), `"Chan Lewenstein clustered"` (0), `"2610.42012"` (5 unrelated numeric matches), `"1405.0189"` (5 unrelated), `"1502.05204"` (5 unrelated), `"falling factorial subset convolution"` (0). **0 relevant hits.**
4. **Live `tools/arxiv_fetch.py query --no-cache`:**
   - `all:"jumbled indexing" OR all:"histogram indexing" OR all:"Parikh indexing" OR (all:"jumbled" AND all:"3SUM")` (`--max-results 25`): `total_results=11` — all 11 checked (`2611.13294v1`, `2611.09656v1`, `2605.07150v2`, `2512.04258v2`, `2501.00111v1`, `2211.16860v2`, `2007.08787v3`, `2002.03182v2`, `1702.01280v2`, `1502.05204v1`, `1405.0189v1`).
   - Direct ID checks: `2612.10907v1`, `2612.20017v1`, `2612.04317v1`, `2611.41110v1`, `2611.29061v1`, `2611.17215v3`, `2611.16729v1`, `2611.06231v1`, `2610.42012v2`, `2610.06783v1` (all abstracts verified live).
5. **Live Zenodo API:**
   - `"\"jumbled indexing\" OR \"histogram indexing\""`: `4` hits (all CBIR image retrieval: `4071278`, `1099046`, `1079766`, `1062318`).
   - `"2610.42012"`: `total=0`.
6. **Citation Databases (OpenAlex / OpenCitations):**
   - `OA 1405.0189`: `W2951052484` (`cited_by=2`), `OA 1502.05204`: `W2951287769` (`cited_by=3`), `OA 2610.42012`: `W7225125501` (`cited_by=17`; citer list returned HTTP 429 — see Uncovered Scope).
   - `OC 1405.0189 ICALP` (`10.1007/978-3-662-43948-7_10`): `33` citations (`1` in 2025–2026: `10.1145/3727878`).
   - `OC 1502.05204 STOC` (`10.1145/2746539.2746568`): `76` citations (`15` in 2025–2026, incl. `2601.00768`, `2601.01390`, `2602.11363`, `2510.08185`, `2506.20017`, `2504.15001` — none appear in arXiv jumbled/histogram indexing queries).
   - Cross-checked against `notes/ji-lit-check.md` §1.4 (S2 citers: `2610.42012` 14/14, `2610.06783` 51, `1405.0189` 83, `1502.05204` 20 recent).
7. **Web searches (`search_web`):**
   - `"jumbled indexing" ("subquadratic" OR "sublinear" OR "superconstant" OR "unbounded alphabet") 2024..2026`
   - `"histogram indexing" "2610.42012" OR "subset convolution" OR "subquadratic preprocessing"`
   - **0 resolutions found.**

## 2. Near Misses (Why None Resolve the Target)

- **`arXiv:2611.13294v1` (Dinur–Golovnev–Yan–Zhu, Nov 9, 2026) & `arXiv:2611.09656v1` (Vannimmen, Nov 6, 2026):** Both treat *Jumbled Indexing Reporting* via Fiat–Naor function inversion reporting and require **$\widetilde{O}(n^2)$ preprocessing time** (also constant $|\Sigma|$ in `2611.09656v1`), not truly subquadratic preprocessing or unbounded alphabets.
- **`arXiv:2612.10907v1` (Carmel, Dec 7, 2026):** Improves scalar 3SUM to randomized $O(n^{1.921})$ via weighted ground-set subset convolution; does not address Jumbled/Histogram Indexing.
- **`arXiv:2610.42012v2` (Chan–Itakura–Ma–Yu, Nov 14, 2026):** Confirmed in `notes/ji-lit-check.md` to contain `0` JI mentions in `.tex` (unused `AmirCLL14` entry in `ref.bib`); solves scalar 3SUM-Indexing ($O(n^{1.965})$ prep / $O(n^{0.965})$ query, oblivious).
- **`arXiv:2610.06783v1` (Alman–Vassilevska Williams, Oct 5, 2026):** Explicitly leaves jumbled indexing in the open gray boxes of Figure 1.
- **`arXiv:2605.07150v2` (Jin–Park–Saha–Xu, May 2026) & `arXiv:2501.00111v1` (Cunha–Medina, Dec 2024):** Binary alphabet only (`|\Sigma| = 2`).
- **`arXiv:2512.04258v2` (Dinur–Golovnev, Dec 2025 / Apr 2026) & `arXiv:2211.16860v2` (Bille et al., STACS 2024):** Constant-alphabet Jumbled Indexing via Fiat–Naor / Shifted Set Intersection (still $\widetilde{O}(n^2)$ or constant-alphabet trade-offs).
- **Remaining `2610.42012` citers checked (`2612.20017v1`, `2612.04317v1`, `2611.41110v1`, `2611.29061v1`, `2611.17215v3`, `2611.16729v1`, `2611.06231v1`):** FO$^k$ model checking, Pareto sum, unit ball placement, $f$-FRP, treewidth VCSPs, constant-depth hyperclique/$k$-OV — all unrelated.

## 3. Uncovered Scope (Explicitly Flagged)

- **OpenAlex `filter=cites:W7225125501` (17 citers of `2610.42012`, 3 beyond S2's 14)** and **Semantic Scholar `ARXIV:2610.42012`** returned HTTP 429 (re-check in Gate 3 once rate limit resets).
- **`10.1145/3727878`** (2025 citer of `1405.0189` in OC) and **Dec 2026 un-arXived `hexagonmath.org` preprint** (*"Real 3SUM on the Additive Real RAM via Prescribed Matrix Entries"*, noted in `ji-lit-check.md` — scalar real 3SUM) were not read in full; neither indicates any Jumbled Indexing result.
- **Paywalled proceedings** and full PDFs of `2612.10907v1` / `2612.20017v1` were not inspected (abstracts checked live).
- *(Minor note: `targets/acll-2014-jumbled-indexing-superconstant/TARGET.md` correctly cites `CL15` `1502.05204v1` and `2610.42012v2`.)*

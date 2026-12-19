# Gate 2 Novelty Receipt — `fmnv-1405.2424-split-interval-ld-id-md`

- **Timestamp (UTC):** `2026-12-13T12:22Z`
- **Checker:** `gate-2`
- **Verdict:** **PASS** (extra-thorough audit per `#995`: **ZERO prior `NP`-completeness or `P`-time resolutions of `LD`, `OLD`, or `MD` on `split ∩ interval` graphs** found across *Algorithmica* **78**(3):914–944 (`doi:10.1007/s00453-016-0184-1`, `CR=50, OC=50, S2=63`), *TCS* 2017 (`10.1016/j.tcs.2017.01.006`, `CR=32, OC=33, S2=55`), *WG 2015* (`10.1007/978-3-662-53174-7_32`, `CR=10, OC=12, S2=20`), **`Belo–Cappelle 2025`** abstract, **`arXiv:2612.10947v1`**, **`3/3` full-text arXiv HTML scans**, `origin/main` & `RESULTS.md`, `hexagonmath` [`3,641`], `isitsolved`, `novelty_grep.py`, and web search!)
- **Exact statement checked:** Florent Foucaud, George B. Mertzios, Reza Naserasr, Aline Parreau, & Petru Valicov, *Identification, location-domination and metric dimension on interval and permutation graphs. II. Algorithms and complexity*, `arXiv:1405.2424v3` (Jul 11, 2016) / *WG 2015* / *Algorithmica* **78**(3):914–944 (2017), §Conclusion (`Idperfectgraph-algo.tex` L1407–1409): **`LD`, `OLD`, and `MD` are `NP`-complete on diameter-2 `split ∩ interval` graphs**. *(`Identifying Code` `ID`, `split ∩ permutation`, `unit interval`, and `bipartite permutation` explicitly excluded.)*

## Sources & Exact Queries Run

1. **`origin/main` & `RESULTS.md` dedup (`12:19Z`), `novelty_grep.py`, `isitsolved_watch.py`, & `hexagonmath/works.json` (`3,641` works):** `0` relevant hits.
2. **Flagged Papers Checked Explicitly (`#995`):**
   - **Belo & Cappelle (2025), *Locating-Dominating Sets in Some Subclasses of Split Graphs* (`doi:10.1007/s44425-025-00028-1`, *Matemática Contemporânea*):** Springer abstract read directly — gives closed formulas for `γ_L` in **complete split graphs** and **split corona graphs** + twin reduction; does **NOT** treat `split ∩ interval` complexity.
   - **Das & Sarkar (`arXiv:2612.10947v1`, Dec 7, 2026):** arXiv API summary read — proves `ID` / Discriminating Code on **unit interval graphs** is in `RP` (and `APX`-hardness/approx on arbitrary intervals); orthogonal.
   - **`2016 More results on the complexity of identifying problems in graphs`:** web search returned only general *bibdom* / Hudry publications (no `split ∩ interval` result).
3. **Exhaustive Citation Tracking (ALL 3 DOIs — `63 + 55 + 20` S2 citers!):**
   - `10.1007/s00453-016-0184-1` (*Algorithmica* 2017): `CR=50, OC=50, S2=63` (all keyword-filtered titles inspected; `scout-b-1` inspected all `63/63` `S2 ARXIV:1405.2424` titles in Gate 1).
   - `10.1016/j.tcs.2017.01.006` (*TCS* 2017 Part I): `CR=32, OC=33, S2=55`.
   - `10.1007/978-3-662-53174-7_32` (*WG 2015*): `CR=10, OC=12, S2=20`.
   - **Full-text HTML scanned (`3` high-risk citers; `2011.14849` had no HTML):** `2607.16889` (`81 KB`: `0` hits), `2402.08346` (`197 KB`: `0` hits), `2104.07201` (`121 KB` survey: `0` hits) for `split.{0,25}interval|interval.{0,25}split`.
4. **Web Search (`google_search`, `12:19Z`):** 3 queries covering `More results...`, `Belo Cappelle`, and `split interval locating-dominating/metric dimension/OLD NP-complete` -> `0` prior resolutions.

## Coverage Gaps (re-check at Gate 3)
- `gh api search/code` returned secondary `429` (`retry in ~822s`) at `12:20Z`; re-run `"1405.2424"`, `"locating-dominating" "split" "interval"`, `"metric dimension" "split" "interval"`, and `repo:open-goat/pequalnp-proofs "1405.2424"` at Gate 3!
- `S2 ARXIV:1405.2424` returned `429` (covered by `S2 DOI:10.1007/s00453-016-0184-1` = `63` + Gate 1 `63/63`); `2011.14849` PDF (no HTML), *Advances in Metric Dimension* (2025), and Springer/Elsevier-paywalled PDFs (incl. *Algorithmica* 2017 final PDF vs `1405.2424v3`), `pequalnp.com` SPA internals, OpenAlex rate limit, non-English papers, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.

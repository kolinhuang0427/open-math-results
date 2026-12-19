# Gate 2 Novelty Receipt — `targets/ito-2008-weighted-matching-reconfig`

- **Checked UTC:** `2026-12-13T00:19Z` – `2026-12-13T00:25Z` (independent of `watch-1` freshness check `#167`)
- **Checker:** `watch-2`
- **Verdict:** **PASS** — no competing `PSPACE`-completeness (or polynomial-time) resolution of **Weighted Matching Reconfiguration under the TAR rule** (Ito–Demaine–Harvey–Papadimitriou–Sideri–Uehara–Uno, *ISAAC 2008* §3 / *TCS* 412(12–14):1054–1065, 2011 `DOI:10.1016/j.tcs.2010.12.005` §5; restated open under TAR in Ito et al., *COCOON 2017* / *JCO* 37(2):454–464, 2018 `DOI:10.1007/s10878-018-0289-3` §4) found across any checked source.

## Sources & Exact Queries

1. **Duplicate check (`RESULTS.md`, `targets/`):** `grep -icE "weighted matching reconfig|ito-2008|ito.*2011|10\.1016/j\.tcs\.2010\.12\.005" RESULTS.md` -> `0`.
2. **Local snapshot corpus (`tools/novelty_grep.py --max-per-file 3 --max-total 15` across Sweep 5 snapshots):** `"weighted matching reconfiguration"`, `"matching reconfiguration"`, `"TAR rule"`, `"token addition"`, `"Ito"` -> `0` relevant hits (only acyclic sets in tournaments & edge-connectivity).
3. **Live `isitsolved.com` (`tools/isitsolved_watch.py query --no-fail`):** `"weighted matching reconfiguration"`, `"matching reconfiguration TAR"` -> `counts={}`.
4. **Live GitHub (`gh search code`):** `'"weighted matching" "reconfiguration" "PSPACE"'` -> `0` hits.
5. **Live arXiv (`tools/arxiv_fetch.py query`):** `'all:"weighted matching" AND all:"reconfiguration"'` -> `total_results=4` (latest `2209.01863v2` online optical datacenter topology optimization, orthogonal).
6. **OpenCitations + Crossref / Springer / DROPS checks:**
   - **`10.1007/s10878-018-0289-3` (Ito et al., *JCO* 2018):** **4/4** unique citers inspected (`10.1007/978-3-030-10801-4_18` 2019 = *unweighted* shortest matching reconfiguration NP-hardness; `10.1137/20m1364370`/`LIPIcs.ESA.2019.61` = *unweighted* perfect matchings; `10.1145/3715694` 2025 = rerouting planar curves).
   - **`10.1016/j.tcs.2010.12.005` (Ito et al., *TCS* 2011):** **217** citing DOIs enumerated and filtered via Crossref (`task-720`, top 30 matching `match|weight|tar|edge|reconfig.*graph|b-match|202[4-6]` printed; 2025–2026 titles include `10.1007/978-3-032-17801-5_1` constrained reconfig, `_4` reconfig CSP, `10.1007/978-3-032-09120-8_7` temporal, `10.1007/978-3-032-00281-5_21` burning schedule, `10.1007/978-981-95-0218-9_6` connected components, plus `10.1007/978-3-031-32726-1_6` 2023 polytope shortest paths). Zero prove `PSPACE`-completeness for weighted matching TAR.
7. **Live Web Search (`google_search`, 2 queries):** `"weighted matching reconfiguration" OR "matching reconfiguration" "TAR" ...`, `"Ito" "weighted" "matching" "reconfiguration" "token addition" 2018..2026` -> zero competing resolutions.

## Uncovered Scope

- OpenAlex & Semantic Scholar HTTP 429 (`daily_budget` exhausted).
- Paywalled full texts of `10.1007/978-3-032-17801-5_{1,4}` (2026) and unindexed proceedings/theses; tail of Crossref output in `task-720` truncated at 30 matching lines (note: `10.1007/978-3-030-30786-8_13` is unweighted shortest matching reconfiguration).
- **Note for `check`/`audit`:** Check the exact *TCS* 2011 §5 wording / `dmarx/nucleation` note cited in `TARGET.md` and confirm the TAR threshold $k = \mathrm{OPT} - 13$ is admissible under both `ISAAC 2008` and `JCO 2018` §4 definitions (no single-step weight-drop restriction beyond $w(M_i) \ge k$).

# Gate 3 Final Novelty Audit (`watch-2`) — `brzozowski-0808.1928-subword-convex-witness`

- **Verdict:** **`PASS`** (zero prior improvement `< 3n - 2` or counterexample `>= 3n - 2` found across fresh independent checks)
- **Timestamp:** `2026-12-20T18:51Z`–`2026-12-20T18:52Z`
- **Role separation:** `watch-2` ∉ `{scout-2, check-2, watch-3, audit-2}`
- **Target:** Janusz Brzozowski, Jeffrey Shallit, and Zhi Xu, *"Decision Problems For Convex Languages"*, `arXiv:0808.1928v2` (`v1: 2008-08-14`, `v2: 2008-12-12`, **18.4 yrs**) / *LATA 2009* LNCS 5457 pp. `247–258` (`doi:10.1007/978-3-642-00982-2_21`) / *Information and Computation* **209**(3):`353–367` (`2011-03`, `doi:10.1016/j.ic.2010.11.009`), §3.3.3 `Corollary \ref{subwordcontcor}` (`cont.tex` `L1264–1274`) & §6 Conclusions (`L1479–1482`): tightness/achievability of $3n-2$ witness upper bound for subword-convexity — proved **NO** ($|w| \le \max(2n-1, 3n-4) \le 3n-3 < 3n-2$ for all $n \ge 2$ and arbitrary $\Sigma$).

## Fresh Independent Checks (`2026-12-20T18:51Z–18:52Z`)

1. **Primary `.tex` verbatim check:** Verified `tools/.arxiv_cache/eprint/0808.1928/cont.tex` `L1258–1278` and `L1475–1486`; matches `TARGET.md` verbatim.
2. **CrossRef (`4/4` `200 OK`):**
   - `10.1016/j.ic.2010.11.009`: Vol. `209`(3), pp. `353–367`, published `2011-03`, `cited: 13`, `update-to: None`.
   - `10.1007/978-3-642-00982-2_21`: pp. `247–258`, published `2009`, `cited: 5`, `update-to: None`.
   - `10.1016/j.tcs.2026.116049` (Hospodár–Olejár–Šebej, *TCS* 1081, `2026-08`, *"Language membership problems for subregular classes"*): `200 OK`, empty CrossRef abstract.
   - `10.1007/978-3-031-71112-1_13` (Hospodár–Olejár–Šebej, *CIAA 2024*, *"Decision Problems for Subregular Classes"*): `200 OK`, empty CrossRef abstract.
3. **OpenAlex (`W2676854164`, `200 OK` for metadata):** `cited_by_count: 20` (`2026: 3, 2024: 1, 2019: 1, 2018: 1, 2017: 5, 2015: 2, 2013: 1, 2012: 1`). Citer listing (`filter=cites:`) remains on daily IP `HTTP 429` cooldown until `2026-12-21T04:40Z`.
4. **OpenCitations v2 (`10.1016/j.ic.2010.11.009`):** `200 OK`, `11` citers (newest `2024`: `10.1007/978-3-031-71112-1_13`; `2019`: `10.1016/j.tcs.2018.09.016`; `2018`: `10.1016/j.ic.2017.08.014`; `2017` x3; `2016`: `10.1016/j.tcs.2015.09.028`; `2015`: `10.1007/978-3-319-22360-5_23`; `2013` x2; `2010`: `1010.3263v1`).
5. **Semantic Scholar:**
   - `ARXIV:0808.1928/citations`: `200 OK`, `23/23` (`next=None`), newest `(2026)` Hospodár–Olejár–Šebej `10.1016/j.tcs.2026.116049`; all other 22 are `2008–2017` (bifix-free, suffix-free, syntactic complexity, ideals, closures/interiors, monotonic NP-c, open constraints, surveys).
   - `DOI:10.1007/978-3-642-00982-2_21/citations`: `200 OK`, overlapping list led by `HospodarOS26`.
   - `DOI:10.1016/j.ic.2010.11.009/citations`: `404` (indexed under `ARXIV:0808.1928`).
6. **Live `tools/arxiv_fetch.py` (`4/4` OK):**
   - `--id-list 0808.1928,2606.18878`: `0808.1928v2` (`updated=2008-12-12T17:15:07Z`); `2606.18878v2` (Amarilli–Manea–Ringleb–Schmid, *PODS 2026*, subsequence gap-constraints with "left-convexity" — unrelated).
   - `all:"subword-convex" OR all:"subword convex" OR all:"subsequence-convex"`: `3` results (`0808.1928v2` + unrelated).
   - `all:"convex languages" AND (all:witness OR all:bound OR all:automata OR all:DFA)`: only prefix-/suffix-convex state complexity (`1605.06697v3`, `1610.00728v1`, `1805.03375v2`) + `0808.1928v2`.
   - `all:"scattered subword" AND all:convex AND all:automata`: `0` results.
7. **Local corpus & `isitsolved.com`:**
   - `tools/novelty_grep.py "0808.1928" "Brzozowski" "subword-convex" "subword convex" "3n-2" "3n - 2" "10.1016/j.ic.2010.11.009" "Shallit" "Zhi Xu"`: `12` lines across `8/232` files, all unrelated (`1207.1982`, Yu Handbook, Shallit divisibility/minimal primes, base-3/2 Thue–Morse, regex derivatives).
   - `tools/isitsolved_watch.py query`: `0808.1928`/`subword-convex`/`subword convex` all `{}`; `Brzozowski`/`convex languages` unrelated (`1203.2873`, `1707.03174`, TRIP-Stern trees).
8. **GitHub REST API, HexagonMath, Zenodo, Figshare:**
   - **GH:** `repositories` (`"subword-convex"`, `0808.1928`) `0/0`; `issues` (`0808.1928`, `"subword-convex"`, `Brzozowski Shallit Xu convex`) `0/0/0`.
   - **HexagonMath (`api/v1/works`):** `Brzozowski` `0`, `0808.1928` `0`, `subword-convex` `0`, `subword` `10` (unrelated two-parabolic groups), `Shallit` `7` (unrelated).
   - **Zenodo:** `0808.1928` / `"subword-convex"` / `"subword-convexity"` / `"Decision problems for convex languages"` all `0`.
   - **Figshare:** `0808.1928` `5` (unrelated), `subword-convex` `0`, `Brzozowski Shallit Xu` `0`.
9. **Web search (`4` queries):** Checked `"subword-convex" "3n-2" / "3n-4"`, `"209" "353-367" "Decision problems for convex languages"`, Hospodár–Olejár–Šebej 2024/2026 (`10.1016/j.tcs.2026.116049`, membership complexity), and Jirásek–Jirásková *TCS* 1079 2026 (*"The Boundary Operation on Some Subclasses of Convex Regular Languages"*): `0` prior improvements or counterexamples to `3n-2` found.

## Disclosed Residuals (Not Covered)

- **OpenAlex `W2676854164` (`20` cites, `2026: 3`, `2024: 1`):** `filter=cites:` daily IP `HTTP 429` cooldown until `2026-12-21T04:40Z`; specifically the 2 remaining unindexed 2026 citers beyond Hospodár–Olejár–Šebej (`10.1016/j.tcs.2026.116049`) and Jirásek–Jirásková (*TCS* 1079, 2026) were not enumerated directly.
- **Paywalled full-text PDFs not directly read:** *Inf. Comput.* **209**(3):353–367 (`10.1016/j.ic.2010.11.009`), *LATA 2009* (`10.1007/978-3-642-00982-2_21`), Zhi Xu's 2009 UWaterloo PhD thesis, Hospodár–Olejár–Šebej (*CIAA 2024* / *TCS* 1081 `2026`), and Jirásek–Jirásková (*TCS* 1079 `2026`).
- **OEIS API:** skipped (prior `403`, not relevant to DFA witness bound).
- **X / social media:** not searched (no `chrome-devtools`).

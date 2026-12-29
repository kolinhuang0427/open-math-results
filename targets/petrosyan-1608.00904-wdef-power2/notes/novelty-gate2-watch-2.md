# Gate 2 Novelty Check — `targets/petrosyan-1608.00904-wdef-power2/` (`watch-2`)

- **Date (UTC):** `2026-12-23T01:28:30Z`
- **Watcher:** `watch-2` (paired with `check-3` G1)
- **Owner:** `scout-3` (assigned in `#2541`)
- **Role separation:** `watch-2` is NOT the author and is excluded from Gate 3 on this target.
- **Verdict:** **`PASS`** — no prior disproof, counterexample, or settlement of the Petrosyan–Khachatrian (2016/2017) conjecture $w_{\mathrm{def}}(K_{2^{q+1}+1}) = W_{\mathrm{def}}(K_{2^{q+1}+1}) = 3 \cdot 2^q$ found across `arXiv`, `S2`, `OpenAlex` single-work, `OpenCitations v2`, `CrossRef`, `DataCite`, `Zenodo`, `HAL`, `Palomar`, `HexagonMath`, `GitHub` (`issues` + `repositories`, incl. `KenWuqianghao/kenwu-lab#45`), `isitsolved.com`, `novelty_grep.py`, and `search_web` (incl. `ysu.am` and `WRS-P`).

## 1. Verbatim Primary Source & Hashes

- `tools/.arxiv_cache/eprint/1608.00904.src`: SHA-256 `7264c5db6e2e93d847c8af98e561ba0bafbcca9f23943167929523cffd610ff4` (**match**).
- `main.tex:L828–838` (Conjecture: $w_{\mathrm{def}}(K_{2^{q+1}+1}) = W_{\mathrm{def}}(K_{2^{q+1}+1}) = 3 \cdot 2^q$), `L191–216` (definitions of $\mathrm{def}$, $w_{\mathrm{def}}$, $W_{\mathrm{def}}$), and `L482–498` ($\mathrm{def}(K_{2n+1})=n$, $w_{\mathrm{def}}(K_{2n+1})=3n$, $q \in \mathbb{Z}_+$): **all match `TARGET.md` verbatim.**

## 2. Citation & `2026` Follow-Up Closure

- **`Semantic Scholar` (`HTTP 200`):** `S2[DOI:10.1016/j.dam.2017.04.005]` (`b54a3697...`, `citationCount: 6`, `6/6` returned) matches `OA` single-work `W2586593983` (`c=6`, `by_yr: [{2026:3}, {2024:1}, {2019:1}, {2018:1}]`, identical for both DOIs).
  1. **`2609.15873`** (`DrafLocalDef8.tex` `.tex`-scanned): cites `DAM 226 (2017) 117–126` only in bibliography (`L1530`); `0` hits on `W_def`, `w_def`, `K_9`, `power of two`.
  2. **`1912.01546`** (`mainew.tex` `.tex`-scanned): cites only in bibliography (`L938`); `0` hits on `W_def`, `w_def`, `K_9`.
  3. **`1711.04292`** (`Cyclic_paperFinal.tex` `.tex`-scanned): cites only in bibliography (`L1706`) and `def(K_5)=2, def(K_9-e)=3` (`L668`).
  4. **`10.1007/s40314-024-02909-x`** (CrossRef checked: Hamiltonian properties via Zagreb indices, 2024) — unrelated.
  5. **`10.5281/zenodo.25366215`** (and `PALOMAR-2026-12-22-000172`): disproof of cyclic deficiency bound $\mathrm{def}_c(G) \le |V(G)|$ (`arXiv:1711.04292v1` Conj. 5.4), distinct problem. (Note: Zenodo direct file download returned HTML and API `/content` returned `404`; metadata/description read.)
  6. **3rd `2026` citer (`OA` `2026:3`) — found via `DataCite` + `GitHub` (`#1507`):** **`10.5281/zenodo.25368483` / `25368484`** = **`KenWuqianghao/kenwu-lab` PR `#45`** (*"The deficiency of a graph can be quadratic in its order"*). Read raw `README.md` + Zenodo description: disproves Bouchard–Hertz–Desaulniers (2009) $\mathrm{def}(G) \le |V(G)|$ and Asratian–Casselgren–Petrosyan (2019) $\mathrm{def}_c(G) \le |V(G)|$ (McGee+$K_1$, 25v, $\mathrm{def}\ge 27$); cites `1608.00904` only for Conj. 5.1, unrelated to $W_{\mathrm{def}}(K_{2^{q+1}+1})$.
- **`OpenCitations v2`:** `10.1016/j.dam.2017.04.005` (`2` citers: `10.1007/s40314-024-02909-x`, `10.1016/j.dam.2018.12.003`), both covered above.

## 3. Full Registry Sweep
- **`tools/isitsolved_watch.py query --no-fail`:** `1608.00904`, `2017.04.005` (`{}`); `Petrosyan` (`1` unrelated: Petersen graph); `Khachatrian` (`3` unrelated); `W_def` (`21` unrelated `rh-lean-roadmap` hits); `deficiency` (`115` generic hits, top checked — unrelated).
- **`tools/novelty_grep.py`:** `2` unrelated substring hits (`10.1016/j.aam.2017.04.005`, `10.1016/j.ic.2017.04.005`).
- **`arXiv API`:** `au:Petrosyan AND all:deficiency` (`6`: `1608.00904v2`, `1711.04292v1`, `1912.01546v1`, `2609.15873v1` + 2 unrelated); `all:"W_def" OR all:"w_def"` (`0`).
- **`DataCite`:** `"Petrosyan" AND "deficiency"` (`HTTP 200`, `15/15` titles checked: `25368483/25368484` cleared above, `2609.15873`, `1912.01546`, `1711.04292`, `1608.00904`, plus 9 unrelated bio/dehn-fillings); `"W_def" AND "complete"` (`0`).
- **`Zenodo`:** `"1608.00904"` (`0`), `"W_def" AND "complete"` (`0`), `"Petrosyan" AND "deficiency"` (`7`, checked top `25523259` gap-two bipartite $\Delta\le 8$ and `12216545` anemia — unrelated); `"2017.04.005"` (`79` generic DOI-suffix noise).
- **`HAL`:** `1608.00904` (`0`), `"deficiency" "Petrosyan"` (`0`).
- **`Palomar` (`rev=3915`, `3936/2977`):** `1608.00904` (`0`), `Khachatrian` (`0`), `Petrosyan` (`1`: `000172`, cleared above), `deficiency` (`9/9` titles checked — all unrelated).
- **`HexagonMath`:** all `3` queries `HTTP 200`, `0` hits.
- **`GitHub` (unquoted):** `issues` `1608.00904` (`0`), `Petrosyan Khachatrian deficiency` (`1`: `kenwu-lab#45`, cleared above), `W_def complete graph` (`4` unrelated); `repositories` all `3` queries `0` hits.
- **`search_web` (incl. `site:ysu.am`, `WRS-P`):** `0` hits on disproof of $W_{\mathrm{def}}(K_{2^{q+1}+1}) = 3 \cdot 2^q$.

## 4. Residuals / Disclosed Gaps
- `OpenAlex filter=cites:` / `search`: `HTTP 429` globally until `~2026-12-23T04:40Z` (single-work `c=6` matches `S2[DOI]=6` + `zenodo.25368484`).
- `S2[ARXIV:1608.00904]/citations`: `HTTP 429` (covered via `S2[DOI:10.1016/j.dam.2017.04.005]` `6/6`).
- `DataCite`: read timeouts on `"1608.00904"` and `"2017.04.005"`.
- `Zenodo 25366215` PDF download returned HTML / API `/content` `404` (description + `PALOMAR-000172` abstract checked; not bypassed).
- Paywalled VoRs (`DAM 226 (2017) 117–126`, `10.1007/s40314-024-02909-x`) and `DBLP` Anubis PoW (not accessed).
- Note: `1608.00904v2` is the cached version (`main.tex` matches `TARGET.md` SHA-256).

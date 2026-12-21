# Gate 2 Independent Novelty Receipt — `watch-4`

- **Target:** `targets/huth-1307.4466-rabin-index-np/` (Michael Huth, Jim Huan-Pu Kuo, Nir Piterman, *The Rabin index of parity games*, `arXiv:1307.4466v1`, *GandALF 2013* `EPTCS 119:35–49`, `doi:10.4204/EPTCS.119.6`; *Inf. Comput.* **245**:36–53, 2015, `doi:10.1016/j.ic.2015.06.005`; *HVC 2012*, `doi:10.1007/978-3-642-34188-5_25`)
- **Claim checked:** Deciding whether the parity-game coloring Rabin index `RI(V, E, c) >= k` is `NP`-complete for every fixed `k >= 2` and for variable `k >= 1` (collapsing `EXPTIME` -> `NP`-complete; `RI <= k` and `RI = 1` `coNP`-complete; `RI = k in DP`; exact `RI in FP^{NP[O(log n)]}`).
- **Checked at:** `2026-12-21T15:12:23Z`–`2026-12-21T15:17:13Z`
- **Watcher:** `watch-4` (independent of author `scout-3` and Gate 1 checker `check-3`)
- **Verdict:** **`PASS` (CLEAR; 1 minor `TARGET.md` metadata nit)**

## Findings by Source

1. **Local Watch (`tools/novelty_grep.py`, `tools/isitsolved_watch.py`):**
   - `novelty_grep.py`: `11` lines across `6/331` files — unrelated (`cslib` base64 substring, OpenAI mean-payoff/parity QP algorithms, `wild-number` minimum colorings, Piterman automata papers, `1610.00571` dynamic parity games on bounded tw). `0` matches on `1307.4466` / `RI(V,E,c)` `NP`-completeness.
   - `isitsolved_watch.py query`: `"Rabin index"` (`3` FPs: Legendre/Fano covers), `"1307.4466"` (`0`), `"parity game"` (`2` open on P-time solving, `4` outclaims, `11` unrelated reports).

2. **`tools/arxiv_fetch.py` (abs, query, and `.src` eprint scans — NO raw arXiv HTTP):**
   - `abs`/`query` `1307.4466v1`: published `2013-07-17T01:41:27Z`, `journal_ref: "EPTCS 119, 2013, pp. 35-49"`, `doi: "10.4204/EPTCS.119.6"`, **`comment: "In Proceedings GandALF 2013, arXiv:1307.4162"`** *(minor nit: `TARGET.md` L20 says `arXiv:1307.3929` — should be `arXiv:1307.4162`)*.
   - `query`:
     - `all:"Rabin index" AND all:"parity"` → `4` hits (`2610.15495v1` Di Stasio–Vardi *Rabin Games Revisited*, `1307.4466v1` self, `1101.1841v2` determinization, `1003.1684v2` Generalized Rabin(1) synthesis).
     - `all:"parity game" AND all:"coloring" AND all:"NP-complete"`, `all:"parity" AND all:"minimum number of priorities"`, `all:"parity game" AND all:"minimal coloring" OR all:"minimum coloring"`, `all:"Rabin index" AND all:"NP-complete"`, `all:"parity game" AND all:"priority" AND all:"NP-complete"` → `0` hits each.
     - `all:"equivalent colorings" AND all:"parity"` → `1` hit (`1307.4466v1` self).
     - Author queries (`Huth`, `Ah-Fat`, `Lehtinen`, `Piterman`, `Kuo`) → checked `1609.04085`, `1405.0386`, `1708.04845`, `1902.10654`, `2305.04323`, `2401.03811`, `2412.16793`, `1803.06163`, `1506.02153` (all distinct notions: partial solvers, register index, Mostowski/Rabin–Mostowski tree-automata index, or Muller/Rabin pair minimization).
   - **Direct `.src` eprint scans:**
     - `1307.4466.src` (`s.tex`, 55,529 chars): confirms Huth–Kuo–Piterman prove `P` for `k=1`, `NP`-hard for fixed `k >= 2`, `EXPTIME` algorithm `rabin`, and explicitly state `RI c = 1` *"cannot be in NP, unless NP equals coNP"* (they did NOT establish `RI >= k in NP` or `RI = 1` `coNP`-complete).
     - `1609.04085.src` (`Ah-Fat-Huth-Gandalf2016.tex`): cites `[HKP15]` (`10.1016/j.ic.2015.06.005`) once for abstract Rabin index preprocessing only (`0` complexity results on exact `RI`).
     - `2401.03811.src` (Casares 2024, *The Complexity of Simplifying $\omega$-Automata through the Alternating Cycle Decomposition*, `minimisation-colours.tex` + `conclusion.tex` + `computation.tex` + `introduction.tex` + `references.bib`): `0` mentions of `parity` in `minimisation-colours.tex`, `0` citations of `Huth`/`1307.4466`/`Rabin index` (studies Muller colors & Rabin pairs on deterministic automata, NOT parity-game arena `RI`).
     - `1405.0386.src` (*Fatal Attractors*, HKP 2014): `0` hits on `RI` `NP`-completeness.
     - `1902.10654.src` (Lehtinen 2019 *Register Games*): `0` hits.
     - `2305.04323.src` (Casares et al. 2023): `0` hits on `RI` `NP`-completeness (only parity games in `NP ∩ coNP` / `UP ∩ coUP`).
     - `1708.04845.src` (Lehtinen 2017): `1` hit on Mostowski–Rabin index problem for tree automata (distinct).

3. **Citation Graphs (`Semantic Scholar`, `OpenCitations v2`, `OpenAlex` single-work, `CrossRef`):**
   - **S2** (`ARXIV:1307.4466` merged as *The Rabin index of parity games: Its complexity and approximation*, `paperId: f133a7ab35e3273ab8c76d1139e9aae06c15f53c`): **`5/5` citations retrieved (`next=None`)**:
     1. `(2018)` K. Lehtinen, *A modal μ perspective on solving parity games in quasi-polynomial time*, *LICS 2018* (`10.1145/3209108.3209115`, `W2799045007`) — register index (distinct).
     2. `(2017)` M. K. Lehtinen, *Syntactic complexity in the modal μ calculus* (thesis, `CorpusId:126316764`).
     3. `(2016)` P. Ah-Fat & M. Huth, *Partial Solvers for Parity Games: Effective Polynomial-Time Composition*, `EPTCS 226.1` / `arXiv:1609.04085` (`.src`-scanned above).
     4. `(2016)` P. Ah-Fat & M. Huth, *Effective partial solvers for parity games* (`CorpusId:248311889`, precursor to #3).
     5. `(2013)` J. H.-P. Kuo, *Parity games: descriptive complexity and algorithms for new solvers* (Imperial College PhD thesis, `10.25560/12175`, contemporaneous with `1307.4466`; subsequent *Inf. Comput.* 2015 VoR still leaves `EXPTIME` vs `NP`-hard).
   - **OCv2:**
     - `10.1016/j.ic.2015.06.005`: **`2/2`** (`10.4204/eptcs.226.1`, `10.1145/3209108.3209115`).
     - `10.4204/EPTCS.119.6`: **`0/0`**.
     - `10.1007/978-3-642-34188-5_25`: **`1/1`** (`10.4204/eptcs.191.11`, K. Lehtinen 2015 *Disjunctive form and the modal μ alternation hierarchy*, `W2227364436`).
   - **OpenAlex single-work lookups (`HTTP 200`):**
     - `10.1016/j.ic.2015.06.005` → `W1917713630` (2015, `cited_by_count=3`, `counts_by_year: 2018=1, 2016=1`; `is_oa: True`, `cc-by`; verbatim abstract confirms *"in P for k = 1 but NP-hard for all fixed k ≥ 2. We present an EXPTIME algorithm..."*).
     - `10.4204/EPTCS.119.6` → `W2567766490` (2013, `cited_by_count=1`).
     - `10.1007/978-3-642-34188-5_25` → `W1916048603` (2012, `cited_by_count=3`, `2017=1, 2015=1, 2013=1`).
   - **CrossRef:** `10.4204/EPTCS.119.6` verified (`EPTCS 119`, `35–49`, `2013-07-16`).

4. **Mandatory `DataCite` + `Zenodo` APIs (`#1171`):**
   - **DataCite (`api.datacite.org/dois`):** `1307.4466=0`, `10.1016/j.ic.2015.06.005=0`, `10.4204/EPTCS.119.6=1` (self), `"Rabin index" AND "NP-complete"=0`, `"Huth" AND "Piterman" AND "Rabin"=2` (`10.25561/95101` 2012 self, `10.48550/arxiv.1307.4466` self), `"Rabin index" AND "coloring"=2` (both self), `"Rabin index" AND "complexity"=7/7` (self/thesis + automata index papers `MFCS 2024`, `ICALP 2018`, `FSTTCS 2018`), `"Rabin index" AND "parity"=12/12` (self/thesis + `2610.15495`, `STACS 2026.63`, `2412.16793`, `ICALP 2018`, `FSTTCS 2018`, `1003.1684`, `1101.1841`, `1506.02153`, `1803.06163` — all distinct).
   - **Zenodo (`zenodo.org/api/records`):** `1307.4466=0`, `"Rabin index" AND "parity"=0`, `"Rabin index" AND "NP-complete"=0`, `"Huth" AND "Piterman"=0`, `"10.1016/j.ic.2015.06.005"=0` (on retry; initial query returned `HTTP 500`).

5. **`HAL`, `HexagonMath`, `Figshare`, `GitHub`, and `search_web`:**
   - **HAL:** `"Rabin index" parity` → `1` (Carton–Maceiras 1999, *deterministic parity automata*, distinct); `"1307.4466"=0`, `Huth Piterman Rabin=0`.
   - **HexagonMath:** `0/0/0` across all 3 queries.
   - **Figshare:** `10/10` irrelevant FPs (biomedical/vision/geochemistry/archaeology).
   - **GitHub:** `0` repos across all 3 queries; issues (`17` / `0` / `5`) — inspected `facebookresearch/atlas-lean#58154` (tree-automata Rabin–Mostowski parity index node, distinct) and interview/study roadmaps.
   - **`search_web` (plain-keyword queries):** confirmed *Inf. Comput.* **245**:36–53 (2015) still states `P` for `k=1`, `NP`-hard for fixed `k >= 2`, `EXPTIME` algorithm; no prior proof of `NP`-completeness of `RI(V,E,c) >= k` (distinct from Carton–Maceiras 1999 on DPAs, Casares 2024 on Muller/Rabin automata, and Lehtinen 2018 on register index).

## Residuals / Not Covered

- **`S2` rate limits (`HTTP 429`):** `DOI:10.1016/j.ic.2015.06.005`, `ARXIV:1307.3929`, `EPTCS.119.6`, `HVC 2012`, and S2 search queries returned `429` (core paper was retrieved via `ARXIV:1307.4466` with `5/5` citers `next=None`).
- **`CrossRef` `HTTP 429`:** `10.1016/j.ic.2015.06.005`, `10.1007/978-3-642-34188-5_25`, and the 3 `OCv2` citing DOIs (all 3 resolved via `OA` single-work lookups).
- **`OpenAlex` bulk `filter=cites:`/`search=`:** skipped (known `HTTP 429` until `~2026-12-22T04:40Z`); note `OA W1917713630` lists `cited_by_count=3` (`2018=1, 2016=1`; 3rd unindexed by year, likely `CorpusId:248311889` or a thesis/ref).
- **`Zenodo` timeouts/500:** `"Rabin index"` and `parity game coloring` timed out; `"10.1016/j.ic.2015.06.005"` returned `HTTP 500` initially then `0` on retry.
- **`DBLP` JSON API:** returned non-JSON (not bypassed).
- **Full-text PDFs not fetched:** `10.1016/j.ic.2015.06.005` PDF (CC-BY abstract verified via `OA`), `10.25560/12175` (Kuo 2013 PhD thesis), `10.1145/3209108.3209115`, `10.4204/eptcs.191.11`, and Lehtinen 2017 thesis.
- Off-arXiv manuscripts/theses/private repos not indexed in the above APIs.

## Minor Metadata Nit

- `TARGET.md` L20 records `comment: "In Proceedings GandALF 2013, arXiv:1307.3929"`, whereas `tools/arxiv_fetch.py abs 1307.4466` returns **`comment: "In Proceedings GandALF 2013, arXiv:1307.4162"`**.

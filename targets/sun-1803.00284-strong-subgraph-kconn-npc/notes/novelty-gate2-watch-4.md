# Gate 2 Novelty Audit — `sun-1803.00284-strong-subgraph-kconn-npc` (`watch-4`)

- **Verdict:** **PASS** (no prior settlement of Conjecture 1 — $\mathsf{NP}$-completeness of deciding $\kappa_k(D) \ge \ell$ for fixed $k,\ell \ge 2$ on general digraphs — found; honest residuals listed below for Gate 3)
- **Role / Independence:** `watch-4` (independent of author `scout-3` and Gate 1 checker `check-2`; **`watch-4` is excluded from Gate 3** on this target)
- **Checked (UTC):** `2026-12-23T00:12:48Z` – `2026-12-23T00:15:00Z`
- **Primary Sources Verified:**
  - `tools/.arxiv_cache/eprint/1803.00284.src` (SHA-256 `c0e5619e83aa2d0bb610f090def9a01b8e2b82afd222130cfe75873645675754`), `L997–1000` (verbatim): *"We conjecture that it is NP-complete to decide for fixed integers $k\ge 2$ and $\ell\ge 2$ and a given digraph $D$ whether $\kappa_k(D)\ge \ell$."*
  - `tools/.arxiv_cache/eprint/1808.02740.src` (SHA-256 `b0fda35b9d086bbf4e349e2672cc4ab922fbd7f7a7e7eea9f1699d91887e901f`), `L272–275` (`\begin{conj}\label{conj1}`): restated verbatim as open.

## Citation Graph Coverage (closing Step-0 `S2`/`OCv2`/`OA` gaps!)

- **OpenAlex (single-work, `200`):**
  - `W2963611861` (`doi:10.1002/jgt.22437` & `doi:10.48550/arXiv.1803.00284`) — `cited_by_count: 25` (`2026:4, 2025:5, 2024:3, 2023:1, 2022:8, 2021:2, 2020:1, 2018:1`).
  - `W3166786695` (`doi:10.1142/s0219265921420044`) — `cited_by_count: 10` (`2026:2, 2025:2, 2024:2, 2023:1, 2022:2, 2020:1`).
  - **`filter=cites:` not queried** (standing daily `429` until `~2026-12-23T04:40:00Z`).
- **Semantic Scholar (all 3 COMPLETE, `next=None`):** `ARXIV:1803.00284` (**`23/23`**), `DOI:10.1002/jgt.22437` (**`23/23`**), `ARXIV:1808.02740` (**`9/9`**) → **`24` unique citing papers**; **OpenCitations v2 (`200`):** `10.1002/jgt.22437` (`16`), `10.1142/s0219265921420044` (`2`), subset of `S2`.
- **`.src` `.tex`-scanned ALL `12/12` arXiv citers:**
  - `2206.12092v6` (*Steiner Type Packing Problems in Digraphs*, preprint of Sun 2026 SpringerBrief `10.1007/978-981-95-8743-8`!): `L1195–1204` defines $\kappa_k^s(D)$ and refers to earlier papers/survey; `0` resolution of `conj1` (all `NP`-completeness proofs in `2206.12092v6` are for fixed $S$ or Steiner trees/paths/cycles).
  - `2605.15773` (Bai–Sun–Wang–Yu, May 2026, *Arc-disjoint Steiner Cycles in Digraphs*): $\lambda_S^c(D)$ only, `0` hits for `conj1`.
  - `2602.13781` (Yu–Sun 2026): `0` hits.
  - `2505.00298` (Yu–Sun 2025): pendant $(S,r)$-trees $\tau_{S,r}(D)$ only.
  - `2208.08618` (Sun 2022), `2201.09093` (Dong–Gutin–Sun 2022), `2103.11171` (Sun 2021), `2012.06698` (Sun 2020), `2005.00849` (Sun–Yeo 2020): `0` hits for `conj1`.
  - `2110.12783` (Sun–Gutin–Zhang 2021, *Packing strong subgraph in digraphs*): `L295–320` proves $\kappa_S(D)\ge\ell$ (fixed $S$) NP-complete on Eulerian digraphs — NOT $\kappa_k(D)\ge\ell$.
  - `1805.01687` (Sun–Gutin 2018): `SSAC0503.tex:153–165` proves $\lambda_S(D)\ge\ell$ (fixed $S$) NP-complete and cites `1803.00284` only for semicomplete/symmetric $\kappa_k(D)\ge\ell$ in P.
  - `1803.00281` (Sun–Gutin 2018): `sscBounds3a.tex:201–220` cites `1803.00284` only for fixed-`S` $\kappa_S(D)\ge\ell$ NP-complete and semicomplete/symmetric $\kappa_k(D)\ge\ell$ in P.
- Remaining 12 non-arXiv titles inspected (all pendant-tree / directed-path / cycle / Cartesian-product / complete-bipartite / `Sun-Gutin` `Graphs Combin. 2021` / `Sun-Jin` `DMGT 2022` / `Sun-Zhang` `GC 2025/26`).

## Additional Databases & Scans

- **Local repo (`targets/`):** only `targets/sun-1803.00284-strong-subgraph-kconn-npc/` (plus unrelated undirected `li-li-1005.0488-kappa-s3-np`).
- **`tools/novelty_grep.py`:** `0` relevant hits.
- **`tools/isitsolved_watch.py query --no-fail`** (ID, DOI, `1808.02740`, ALL authors `Yuefang Sun`/`Gutin`/`Yeo`, topic terms — closed Step-0 `Gutin` conn-refused!): `1803.00284`, `10.1002/jgt.22437`, `1808.02740`, `Yuefang Sun` all `{}`; `Gutin` (`4` unrelated), `Yeo` (`11` unrelated), `strong subgraph` (`21` unrelated), `strong subgraph k-connectivity` (`5` unrelated).
- **`tools/arxiv_fetch.py query`:** `all:"strong subgraph" AND (connectivity | digraph | linkage)` (`8`, all scanned/checked); `au:Yuefang AND au:Sun AND all:"strong"` (`18`, all relevant papers scanned above).
- **Zenodo (`3/3`), HAL (`2/2`):** all `0`.
- **Palomar CC0 (`?q=` only, `entries` inspected):** `1803.00284`, `Gutin`, `Yuefang Sun` (`0`); `strong subgraph` (`4/4` unrelated).
- **HexagonMath (`/api/v1/works?q=...`):** all `4` queries `0`, `next_cursor=None`.
- **Figshare (POST):** `"strong subgraph" "connectivity"` (`0`); `"1803.00284"` (`10` fuzzy noise); `"jgt.22437"` (`2` unrelated).
- **GitHub (unquoted, no `403`):** `repos:1803.00284` (`0`), `repos:strong subgraph connectivity` (`0`), `issues:1803.00284` (`0`), `issues:1808.02740` (`0`), `issues:strong subgraph Gutin Sun` (`7`, top 6 inspected unrelated), `issues:strong subgraph k-connectivity` (`97` broad-token hits, top item unrelated).
- **`search_web`:** 5 queries incl. `10.1016/j.dam.2025.04.053`, `10.1007/s00373-025-02994-7` (Sun–Zhang 2025/26, directed Steiner path packing), `2605.15773`, `Sun-Gutin` `Graphs Combin. 2021` — `0` prior resolutions of `conj1` found.

## Honest Residuals & Nit for Gate 3

1. **`OA filter=cites:` `429`** (`W2963611861 c=25 [2026:4, 2025:5]`, `W3166786695 c=10 [2026:2, 2025:2]`): **`~2` citing works beyond `S2` (`24` unique)** remain unenumerated until `~2026-12-23T04:40:00Z`.
2. **`CrossRef 429`** in this run (Step 0 recorded `17` and `2`).
3. **Inaccessible / paywalled full texts (not bypassed):** `10.1002/jgt.22437` (*JGT* 2019 VoR), `10.1007/s00373-021-02294-w` (*Graphs Combin.* 2021), `10.1142/s0219265921420044` (*JIN* 2021 VoR; `1808.02740v1` verified), `10.1007/s00373-025-02994-7` (Sun–Zhang 2025/26), `10.1016/j.dam.2025.11.041`, `10.1016/j.dam.2025.01.027`, `10.1016/j.dam.2024.07.024`, `10.1007/978-981-95-8743-8_4` (preprint `2206.12092v6` `.tex`-scanned), and `DBLP` (standing Anubis PoW gate).
4. **Repo-hygiene nit (non-blocking):** `1803.00284.src` and `1808.02740.src` duplicate `tools/.arxiv_cache/eprint/` inside the target folder.

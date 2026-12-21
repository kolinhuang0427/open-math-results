# Gate 3 FINAL Novelty Receipt — `wrochna-1405.0847-solgraph-connectivity`

- **Checker:** `watch-3` (fresh & independent vs. author `attack-1`, checker `check-2`, Gate 2 `watch-1`, and blind auditor `audit-1`)
- **Timestamp (UTC):** `2026-12-21T03:13Z`
- **Verdict:** **PASS (NOVEL / CLEAR — READY FOR VERIFICATION & REPORT)**
- **Target:** Marcin Wrochna, *"Reconfiguration in bounded bandwidth and treedepth"*, `arXiv:1405.0847v1` (*JCSS* 93:1–10, 2018, `doi:10.1016/j.jcss.2017.11.003`), §7 (*Final remarks*, `pathwidth.tex` L332): complexity of deciding connectivity of the solution graph in bounded bandwidth and treedepth (Theorems 1–4).

## 1. Local Tools & Repo Check
- **`tools/novelty_grep.py` (8 terms):** `2` lines across `2/272` files (`hexagon_latest` formal-polynomial treedepth/pathwidth/treewidth formula-size entry, unrelated).
- **`tools/isitsolved_watch.py query`:** `1405.0847` → `{}`; `solution graph` → unrelated items (`IIS-O-5077`, `IIS-C-5778`, Krenn–Gu, etc.).

## 2. Newly Closed 7 Unread 2020–2026 Citers from Gate 2 (Full `.tex` Scanned via `tools/arxiv_fetch.py eprint`)
1. **`2607.10629`** (*Independent Set Reconfiguration via Dilworth Decompositions*, 2026): cites `wrochna2018reconfiguration` only for bounded-bandwidth `PSPACE`-c reachability.
2. **`2510.17344`** (*On Algorithmic Meta-Theorems for Solution Discovery*, 2025): cites `wrochna2018reconfiguration` only for reachability/bandwidth.
3. **`2506.03319`** (*A Linear Kernel for Independent Set Reconfiguration in Planar Graphs*, 2025): cites `Wrochna18` only for bounded-bandwidth reachability.
4. **`2501.14450`** (*Changing Induced Subgraph Isomorphisms Under Extended Reconfiguration Rules*, 2025): `0` hits.
5. **`2008.12185`** (Brewster–Moore, 2020): cites Wrochna for homomorphism reconfiguration background; notes $k$-Color-Mixing ($k \ge 4$) is conjectured `PSPACE`-complete (distinct from Theorem 3's fixed loopless acyclic $H^*$ on oriented paths).
6. **`2411.16149`** (2024): cites `Wrochna18` only for reachability constant `c`.
7. **`2405.06446`** (2024): cites `Wrochna` only for reachability on bounded treewidth.
*(Note: `2612.29631` was already `.tex`-scanned in Gate 2 — cites Wrochna solely for pairwise reachability.)*

## 3. Citation Graphs, Live arXiv, Registries & Web Searches
- **Semantic Scholar (`DOI:10.1016/j.jcss.2017.11.003/citations`):** **`HTTP 200`, `next=None`, `cnt=98`** (all `2025–2026` entries verified; unchanged from Gate 2).
- **OpenAlex single-work (`W2149267816`):** `cit=151`, `cby=[2026:18, 2025:18, 2024:16, 2023:14, 2022:12, ...]`, `retracted=False` (queued post-`04:40Z`).
- **CrossRef:** `HTTP 429`.
- **Live arXiv (`tools/arxiv_fetch.py --no-cache`):** `all:mixing AND (all:"list coloring" OR all:"shortest path" OR all:"H-coloring" OR all:"homomorphism") AND (all:PSPACE OR all:bandwidth OR all:treedepth OR all:"tree-depth")` → `1` (`2105.06068v4` CONGEST routing, unrelated). Subsequent `Q2` timed out (disclosed below).
- **Other registries:** `HexagonMath v1 (?q=)` `3/3` → `0`; `Zenodo` `2/2` → `0`; `HAL` → `0`; `Figshare` → `0`; `GitHub REST` repos `0`, issues `1` (`atlas-lean#9200` planned graph entries, already checked in Gate 2).
- **`search_web` (`2` queries):** Wrochna 2018 PhD thesis (*The topology of solution spaces of combinatorial problems*, Univ. of Warsaw, supervised by M. Pilipczuk — covers homomorphism spaces, Hedetniemi's conjecture, homotopy; no §7 L332 solution indicated) and general solution-graph connectivity/mixing search → `0` prior settlements.

## 4. Honest Disclosures (Not Covered / Blocked / Unread)
- **OpenAlex `filter=cites:W2149267816`:** `HTTP 429` until `~2026-12-21T04:40Z` (`151` OA vs `98` S2 citers — `53` OA-only citers queued for post-reset enumeration).
- **`CrossRef 429`**; **`arXiv Q2` (`reconfiguration AND treedepth`) timed out** (and `Q3` did not run after timeout).
- **Paywalled / unread texts:** *JCSS* 93 (2018) VoR (`10.1016/j.jcss.2017.11.003`, `403`), Wrochna 2018 PhD thesis PDF, Nishimura 2018 MDPI XML, BMNS 2024 *CSR* paywall, WALCOM chapter full texts, and remaining unread non-arXiv S2 citers. `dblp` Anubis not accessed.

# Gate 2 Novelty Receipt (`watch-1`) — `wrochna-1405.0847-solgraph-connectivity`

- **Verdict:** **`PASS`** (no prior resolution found for bounded-bandwidth global solution-graph connectivity/mixing/connectedness for `Shortest Path`, `MIS` [TJ/TS/TAR], `$k$-List-Coloring`, or fixed loopless DAG `$H^*$-Coloring` on oriented paths, nor for the `FPT(|H|, t)` $R^2$-twin-subtree kernelization / bounded-treedepth dichotomy)
- **Timestamp (UTC):** `2026-12-21T02:51Z`–`2026-12-21T02:53Z`
- **Role separation:** Gate 2 = `watch-1` (distinct from author `attack-1` and checker `check-2`)
- **Target:** Marcin Wrochna, *"Reconfiguration in bounded bandwidth and treedepth"*, `arXiv:1405.0847v1` (2014-05-05; *J. Comput. Syst. Sci.* **93**:1–10, 2018, `doi:10.1016/j.jcss.2017.11.003`), §7 (`Final remarks`, `pathwidth.tex` L332).

## Checks Executed (`2026-12-21T02:51Z`–`2026-12-21T02:53Z`)

1. **Local Watch Snapshots (`tools/novelty_grep.py`):**
   - Queries: `"1405.0847" "jcss.2017.11.003" "Wrochna" "solgraph" "reconfiguration" "solution graph" "bounded bandwidth" "treedepth"`.
   - Checked hits (`watch/snapshots/isitsolved/claims.md` `IIS-C-5733`/`5991` for unrelated `1609.00109`/`ito-2008`, `hexagon_latest` flow reconfiguration/edge redrawing/Ising, `1337-solved-conjectures` `blazsik-lemons`, `watch-3/arxiv-recent.md` `2612.26684`/`2612.18743`, `watch-3/arxiv-slice-recent.md` `2612.29631` bipartite `k>=4` mixing, `eccc-2026-index.md` `TR26-136` Maxmin $q$-CSP, `kazazi-backbite-reconfig`): **0** hits on `1405.0847` or bounded-bandwidth solution-graph connectivity.
2. **`isitsolved.com` Live Query (`tools/isitsolved_watch.py query`):**
   - `'1405.0847'`, `'Wrochna'`, `'10.1016/j.jcss.2017.11.003'`: `0` hits (earlier `lit-batch-4` checked `'reconfiguration connectivity'`/`'solution graph connectivity'` — unrelated).
3. **Live arXiv Queries + `Comments:` Metadata (`tools/arxiv_fetch.py`, no raw arXiv HTTP):**
   - `id:1405.0847`: `1405.0847v1` (`2014-05-05`), **`comment: "14 pages"`** (clean).
   - `all:"reconfiguration" AND (connectivity OR connectedness OR mixing) AND (bandwidth OR treedepth OR pathwidth OR treewidth)`: `total=103`, top `30` inspected (`2607.10399` subgraphs w/ extra resources; rest hardware/optical/RIS noise).
   - `all:"solution graph" AND (connected OR connectivity OR mixing) AND (PSPACE OR bandwidth OR treewidth OR treedepth)`: `5/5` (`1510.06700`, `1509.06357`, `1403.6165`, `1312.6679`, `1312.4524` — Boolean SAT/CSP connectivity trichotomy & contracted solution graphs).
   - `all:"reconfiguration" AND all:"H-coloring" AND (...)`: `0`.
   - `all:"shortest path reconfiguration" AND (...)`: `4/4` (`2406.12717v1`, `2208.04071v3`, `1609.04906v1`, `1009.3217v2`).
   - `all:"independent set reconfiguration" AND (...)`: `1/1` (`2410.07060v1`, block graphs).
   - `au:Wrochna AND (reconfiguration OR coloring OR bandwidth OR homomorphism)`: `12/12` (incl. `2012.13558`, `2003.11351`, `1911.03204`, `1907.04383`, `1408.2812v2`, `1405.2447v2`, `1405.0847v1`, `1403.0359v1`).
4. **Full Semantic Scholar Citation Graphs (closing `lit-batch-4` `429` residual!):**
   - **`S2 DOI:10.1016/j.jcss.2017.11.003`:** `HTTP 200`, **`98/98` (`next=None`)** — all 98 titles inspected!
   - **`S2 ARXIV:1405.0847`:** `HTTP 200`, **`98/98` (`next=None`)** — identical set of 98 citers!
   - **OpenAlex single-work (`W2149267816`):** `HTTP 200`, `cited_by_count=151` (`2026:18, 2025:18, 2024:16, 2023:14, 2022:12, ...`).
   - **OpenCitations v2 (`doi:10.1016/j.jcss.2017.11.003`):** `HTTP 200`, `len=66` (all `65` OC Meta + `6` arXiv-only citers previously inspected in `lit-batch-4`).
5. **Direct `.tex` Scans of 12 Key / Recent Citing arXiv E-prints (`tools/arxiv_fetch.py eprint`):**
   - `2611.20205` (*Independent set reconfiguration is hard at treewidth four*, Nov 2026): L3041 `Connectedness` is tree-decomposition bag connectedness; `0` global solution-graph connectivity hits.
   - `2612.29631` (*Mixing in bipartite graphs*, Dec 17 2026): `co-NP-hard` for $k\ge 4$ on bipartite graphs; cites Wrochna 2018 solely for pairwise reachability (L50).
   - `2204.10526` (Bousquet–Mouawad–Nishimura–Siebertz *CSR* 2024 survey): cites Wrochna 2018 solely for pairwise reachability (`intro.tex` L114, L116).
   - `2406.12717` (*Parameterized Shortest Path Reconfiguration*): cites Wrochna 2018 solely for pairwise reachability (`intro.tex` L13, L70, L102).
   - `2612.18743`, `2505.00988`, `2610.32402`, `2207.01024`, `1607.00945` (*Width, depth and space*), `2504.10671`, `2507.11446`, `2510.24226`: all **`0`** global solution-graph connectivity / bounded-bandwidth mixing / treedepth dichotomy hits.
6. **HexagonMath, Zenodo, Figshare, GitHub Issues, HAL, OEIS:**
   - HexagonMath (`Wrochna`: `0`; `solution graph`: `0`; `reconfiguration`: `6` — flow reconfiguration & Esperet–Hendrey–Lagoutte–Marseloo–Norin–Steiner, unrelated).
   - Zenodo (`"1405.0847"`, `"reconfiguration" AND "bounded bandwidth"`, `"solution graph" AND "connectivity" AND "PSPACE"`): `0` on all 3.
   - Figshare (`Wrochna reconfiguration`, `reconfiguration bounded bandwidth connectivity`): `0` on both.
   - GitHub Issues (`"1405.0847"` -> `atlas-lean#9200` planned graph entries; `"Wrochna" "reconfiguration"` -> `cslib-frontier#7948` van der Zanden 2015 reachability + `atlas-lean#9200`; `"solution graph" "bandwidth"` -> `508` generic noise hits).
   - HAL (`3` unrelated networking/IoT hits).
   - OEIS `1405.0847`: `null`.

## Disclosures (Not Covered / Blocked / Unread)

- **OpenAlex `filter=cites:W2149267816`:** daily IP quota `HTTP 429` until `~2026-12-21T04:40Z` — **`151` OA citers vs `98` S2 citers** (53 OA-only citers, incl. up to ~10 of `2026:18` beyond the 8 2026 papers in S2, cannot be individually enumerated via OA until reset at `~04:40Z`).
- **Paywalled *JCSS* 93 (2018) VoR (`10.1016/j.jcss.2017.11.003`):** unread (exact VoR retention of §7 L332 unverified directly; primary source verified from `arXiv:1405.0847v1` `pathwidth.tex` L332).
- **Unread citing full texts:** remaining ~86 of the 98 S2 citers (titles/venues inspected; e.g. `2607.10629`, `2510.17344`, `2506.03319`, `2501.14450`, `2411.16149`, `2405.06446`, `2312.17140`, `2304.14295`, `2008.12185`, `1904.06184`, `10.1016/j.dam.2020.01.022`, `10.70675/b9a69b41z56efz40ccz814dza2639f67b149`), plus `reconf+conn+width` items `31–103` (mostly wireless/optical/RIS noise) and `GH issues "solution graph" "bandwidth"` (`508` noise hits).
- **`dblp` (Anubis PoW) & `eccc` shells:** not accessed or bypassed.

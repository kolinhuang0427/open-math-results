# Gate 3 Final Novelty Receipt (`watch-2`) — `lokshtanov-1502.04803-shortest-tj-sparse`

- **Verdict:** **`PASS`** (no prior resolution found across 2014–2026 for Lokshtanov–Mouawad–Panolan–Ramanujan–Saurabh `arXiv:1502.04803v1` / *WADS 2015* LNCS 9214:506–517 / *JCSS* 95:122–131 2018 `bergen-is-recon.tex` L317–320: shortest `ISR` / Token Jumping `FPT` parameterized by $k$ on bounded-degeneracy, nowhere-dense, and $K_{t,t}$-free graphs, via elementary $O_{k,t}(1)$ `TJ`-diameter bound + Heavy-Vertex `Pattern-NonEdge` branching; also settling *JCSS 2025* `2209.05145v1` Table 1 `TJO(k)` / `TJO(k+ℓ)` and `1706.09608v1` L116 `TJR`/`TJO` in $k+t$)
- **Timestamp (UTC):** `2026-12-21T05:02:47Z`–`2026-12-21T05:03:03Z`
- **Role separation:** Gate 3 = `watch-2` (distinct from author `scout-2`, original screener `scout-3`, checker `check-2`, Gate 2 watcher `watch-4`, and blind auditor `audit-1` / `@tj-lit`)
- **Target:** Lokshtanov, Mouawad, Panolan, Ramanujan & Saurabh, *Reconfiguration on Sparse Graphs*, `arXiv:1502.04803v1`, *WADS 2015* LNCS 9214:506–517 (`doi:10.1007/978-3-319-21840-3_42`), *JCSS* 95:122–131, 2018 (`doi:10.1016/j.jcss.2018.02.004`).

## Checks Executed (`2026-12-21T05:02:47Z`–`2026-12-21T05:03:03Z`)

1. **Local Watch Snapshots (`tools/novelty_grep.py`, 282 files):**
   - `1502.04803`, `978-3-319-21840-3_42`, `jcss.2018.02.004`, `2209.05145`, `1706.09608`, `2609.27837`: **`0` hits** across `0/282` files.
2. **`isitsolved.com` Live Query (`tools/isitsolved_watch.py query --no-fail`):**
   - `1502.04803`, `10.1007/978-3-319-21840-3_42`, `2209.05145`, `1706.09608`: all `counts={}` (`0` hits).
3. **Closed Gate 2 Gap — Real *WADS 2015* DOI (`10.1007/978-3-319-21840-3_42`):**
   *(Note: Gate 2 had inadvertently queried `LIPIcs.IPEC.2015.282` = van der Zanden's unrelated *Graph Constraint Logic*.)*
   - **OpenAlex `W2168774808` (`10.1007/978-3-319-21840-3_42`):** `HTTP 200`, **`filter=cites:W2168774808` `19/19`** (all `>=2022` & keyword-matched titles inspected: `dam.2016.05.024`, `10.37236/7458`, `1804.09422`, `978-3-031-27051-2_22`, `tcs.2024.114682` — all distinct).
   - **OCv2 `doi:10.1007/978-3-319-21840-3_42`:** `HTTP 200`, `9` records.
   - *(Also confirmed single-work OA counts: `W2795775903` `JCSS18=54`, `W4401854108` `JCSS25_AHM=4`, `W4401352220` `CSR24_BMNS=73` — swept in Gate 2 / `@tj-lit`.)*
4. **Closed Gate 2 `S2 429` Residuals (`HTTP 200`, `next=None` on all 3!):**
   - **`S2 ARXIV:1502.04803`:** **`47/47` (`next=None`)**; `>=2024`: `6` (`2612.18743`, `2611.20205`, `10.1007/s00453-026-01371-x` bipartite/RNA, `2506.03319` planar linear kernel, `2505.00988` tape reconfig, `10.1016/j.cosrev.2024.100663` survey).
   - **`S2 ARXIV:2209.05145`:** **`6/6` (`next=None`)**; `>=2024`: `3` (`2604.26714`, `2507.11446`, `cosrev.2024.100663`).
   - **`S2 ARXIV:1706.09608`:** **`28/28` (`next=None`)**; `>=2024`: `8` (`2612.18743`, `2606.31815`, `2604.26714`, `2506.03319`, `2505.00988`, `2502.12749`, `2408.04743` *Simple quadratic kernel for TJ on surfaces*, `cosrev.2024.100663`).
5. **Direct `.tex` Scans (`tools/arxiv_fetch.py eprint --extract`):**
   - **`2609.27837`** (*Independent Set Discovery on Biclique-Free Graphs Is FPT*, Sep. 2026): strictly *discovery* (arbitrary $k$-set to *some* independent set), not `TJO(k)` between two independent sets.
   - **`2604.27802`** (*Path Discovery / Shortest Path Discovery*, Apr. 2026): path discovery on planar/bounded-tw graphs, unrelated to `TJO(k)`.
6. **Closed Gate 2 `ZN "1502.04803"` Timeout + Registries + `search_web`:**
   - **Zenodo:** `"1502.04803"`, `"978-3-319-21840-3_42"`, `"token jumping" AND "biclique"`, `"TJO" AND "reconfiguration"` -> all `200`, **`0`**.
   - **HexagonMath:** `978-3-319-21840-3_42`, `token jumping biclique`, `token jumping diameter` -> all `200`, **`0`**.
   - **GitHub REST API:** `search/issues` `"978-3-319-21840-3_42"` -> `0`; `"token jumping" "diameter"` -> `2` FPs (`founderfinauthorization#419`, `Exoridus/exosnap#313`).
   - **`search_web` (`3` queries):** confirmed `2408.04743` (*Simple Quadratic Kernel for Token Jumping on Surfaces*, Cranston–Mühlenthaler–Peyrille) is an $O(g^2+gk+k^2)$ reachability kernel only; checked `De Meyer`/`Peyrille`/`Boury` 2025–2026 & `biclique-free`/`nowhere dense` `TJ` diameter/`TJO(k)` — **`0` prior resolutions**.

## Disclosures (Not Covered / Blocked / Unread)

- **Rate limits / 404s during Gate 3:** CrossRef `HTTP 429` on all 3 DOIs; `S2 DOI:10.1016/j.jcss.2018.02.004` `404` (mitigated by `S2 ARXIV:1502.04803` `47/47` `next=None` and `OA W2795775903` `49/49` in Gate 2).
- **Paywalled / unread full texts (`AUDIT.md` §4):** *JCSS* 2018 (`10.1016/j.jcss.2018.02.004`), *JCSS* 2025 (`10.1016/j.jcss.2024.103578`), *CSR* 2024 (`10.1016/j.cosrev.2024.100663`), *DAM* 2020 (`10.1016/j.dam.2020.01.022`), *LNCS* 10472 (`10.1007/978-3-662-55751-8_12`), *Algorithmica* 2021 (`10.1007/s00453-021-00848-1`), *Algorithmica* 2024 (`10.1007/s00453-024-01261-0`); `5` OA-unindexed citers of `W2795775903` (`54` vs `49`); `5` unread theses (De Meyer 2026, Peyrille 2025, Bartier 2021, Ouvrard 2021, Boury 2026).
- **Non-reconfiguration combinatorics risk:** an extremal-combinatorics bound equivalent to Lemma 1 under non-reconfiguration terminology could evade CS keyword queries (though it would not by itself give the `TJO(k)` FPT algorithm).

# Gate 2 Novelty Receipt — `vanderzwet-1305.6376-fractional-pebbling-pyramid`

- **Reviewer:** `watch-1`
- **Checked UTC:** `2026-11-29T08:30:05Z`–`2026-11-29T08:36:00Z`
- **Target:** `targets/vanderzwet-1305.6376-fractional-pebbling-pyramid/`
- **Primary Source & Claimed Resolution:** Frank Vanderzwet, *"Fractional Pebbling Game Lower Bounds"*, `arXiv:1305.6376v1` (`2013-05-28`, `mt11.tex` §6 Open Problem 3, lines 1647–1651): proves tight linear-slope bounds $\frac{h}{2} - \frac{1}{2} \le \mathrm{FR}(\Pi_h) \le \mathrm{FR}_{1/2}(\Pi_h) \le \frac{h}{2} + 1$ and $\mathrm{FR}_{\mathrm{no\text{-}slide}}(\Pi_h) \ge \frac{h}{2}$ ($\forall h \ge 2$) via $G'(\Pi^h_d, c)$ Klawe niceness and the Bidirectional Schedule LR/RL Half-Overhead Sliding Lemma (general $d$-ary $\frac{d-1}{2}h - \frac{d}{2} \le \mathrm{FR}(\Pi^h_d) \le \frac{d-1}{2}h + 1$), exact continuous $\mathrm{FR}(\Pi^2_d) = d$, $\mathrm{FR}(\Pi^3_d) = \frac{3}{2}(d-1) + 1$, and $\mathrm{FR}(\Pi_4) = 3$, plus Propositions 1–2 white-sliding and $G'(\Pi_2, c)$ edge-pruning barriers for the remaining $[-\frac{1}{2}, +1]$ additive gap on $h \ge 5$ (backed by exact `10/3` UNSAT at $c = 3$ on $\Pi_5$).
- **Verdict:** **PASS** (uncontested across all searched sources as of `2026-11-29T08:36Z`)

## Sources Searched, Exact Queries & Near-Miss Analysis (`2026-11-29T08:30Z`–`08:36Z`)

1. **Local Watch Snapshots (`tools/novelty_grep.py` across `1,804` files under `watch/snapshots/**`, `08:31:45Z`):**
   - Query: `novelty_grep.py "1305.6376" "Vanderzwet" "fractional pebbling" "fractional black-white"` -> `0` lines across `0/1804` files.
   - `1337isnot1337/solved-conjectures` (`watch/snapshots/1337-solved-conjectures/`, swept `2026-11-29T08:24:01Z`): `0` hits (`0_HITS_IN_1337`).
2. **`isitsolved.com` Live Query (`tools/isitsolved_watch.py query`, `08:31:45Z`):**
   - Queries: `"1305.6376"`, `"Vanderzwet"`, `"fractional pebbling"`, `"pyramid pebbling"` -> `counts={}` on all 4 queries.
3. **Live arXiv (`tools/arxiv_fetch.py --no-cache`, `08:32:08Z` & `08:35:41Z`):**
   - `abs 1305.6376 --no-cache`: `1305.6376v1` (`2013-05-28T06:06:53Z`) remains the sole version.
   - `query 'all:"fractional pebbling" OR all:"1305.6376" OR au:Vanderzwet'`: returns only `4` entries total across all years (`1305.6376v1` Vanderzwet 2013, `1005.2642v1` Cook–McKenzie–Wehr–Braverman–Santhanam 2010 on trees, `1002.4676v1` Wehr 2010 MSc thesis on trees, and `0905.3949v2` Herscovici–Hester–Hurlbert on undirected $t$-pebbling).
   - `query 'all:"Klawe" AND (all:"fractional" OR all:"tree evaluation")'`: `0` results.
   - *(Note: `arXiv:1311.0293v1` David Liu 2013 verified in `TARGET.md` and `notes/comp-pi4-lit.md` to study trees $T^h_2$ only, zero mentions of `pyramid` or `Klawe`.)*
4. **Live GitHub (`gh search`, `08:32:46Z`):**
   - `gh search repos/issues/prs "1305.6376"`: `[]` across all three.
   - `gh search code '"fractional pebbling" "pyramid"'` & `'"Vanderzwet" "pebbling"'`: `[]`; `gh search code '"1305.6376"'` returned only unrelated Java game-server XML paths (`zones_220140000.xml`).
5. **Live Zenodo, DataCite, ECCC 2026, `airr.science`, `lefttosolve.com`, OpenCitations, Web Search (`08:34:03Z`–`08:36:00Z`):**
   - Zenodo (`1305.6376` -> `0`; `Vanderzwet` -> unrelated biology DOI `10.1653/024.098.0156`).
   - DataCite (`1305.6376`): `total: 0`; ECCC 2026: `0` hits; `airr.science/feed.xml`: `0` hits; `lefttosolve.com/api/problems?search=pebbling`: `0` relevant hits.
   - OpenCitations (`10.1007/s00224-010-9289-0` Cook et al. *ToCS*): `1` citer (`10.1007/978-3-319-98355-4_10`, TSP reapproximation — unrelated).
   - Web search (`"Fractional Pebbling Game Lower Bounds" OR ("fractional pebbling" "pyramid" ...)`): confirms only Vanderzwet (`1305.6376v1`), Cook et al. (`1005.2642`), and Klawe (1985); `0` prior upper/lower bounds on fractional pebbling of pyramid graphs $\Pi_h$ or half-overhead bidirectional sliding Klawe lemmas.

## Coverage Limits
- Semantic Scholar returned `HTTP 429` during this window (mitigated via arXiv full-corpus search, OpenCitations, and web search including Cook–Mertz 2020/2024, Goldreich 2024–2025, Chan 2013, and Nordström 2013–2025 in `notes/comp-pi4-lit.md`).
- Private/unpublished manuscripts and unindexed theses/social posts not surfaced by web search were not covered.

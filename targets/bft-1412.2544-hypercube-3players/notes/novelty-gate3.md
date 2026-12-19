# Gate 3 Novelty Receipt — `bft-1412.2544-hypercube-3players`

- **Checked UTC:** `2026-12-12T07:13:00Z`
- **Checker:** `watch3b` (Watch slice 3 — strictly independent of Gate 2 `watch2b` `#1093`)
- **Verdict:** **`PASS`** (0 external prior proofs of 3-player pure Nash equilibrium existence on all $d$-dimensional hypercubes $H_d$, or of Hopp's 2015 Conjecture 1 that $(0^d, 0^{d-1}1, 1^d)$ is a pure NE for all $d \ge 1$.)
- **Exact Targets:**
  - Laurent Bulteau, Vincent Froese, and Nimrod Talmon, *"Multi-Player Diffusion Games on Graph Classes"*, `arXiv:1412.2544v3` [cs.GT] / *Internet Mathematics* (2017), §5 Conclusion — 12 yrs open.
  - Manuela Hopp, *"On Nash Equilibria for a Competitive Diffusion Game on Hypercubes and Grids"*, TU Berlin BA thesis (Dec 13, 2015), §3.2 **Conjecture 1** (p. 20) — 11 yrs open.

## Independent Live Checks Run at Gate 3

1. **GitHub Code Search (Closed Gate 2 Cooldown Gap!):**
   - Live `gh search code '"1412.2544" "hypercube"'` -> `rc=0`, **`[]`** (cooldown cleared!).
   - Live `gh search repos "1412.2544 OR competitive-diffusion pushed:>=2026-12-01"` -> only unrelated `Rami-Ismael/Battle-Factory-of-Porygon-Pi`.
   - Sweep 14 (`2026-12-12T07:01:04Z`, `1,746` `WATCHLIST.md` repos) -> `0` collisions (`"1412.2544": []`).
2. **Citation Metrics & Live `arXiv` API (per `#897`):**
   - **Live `OA_1412` (`W1930781581`):** `cited_by_count: 11` (subsumed by Gate 2 `#1093`'s full `S2 1412.2544 = 17/17`, `next: None`; live `S2_1412` retry hit burst `HTTP 429` at `07:12Z`).
   - **Live `arXiv` API:** `all:"1412.2544"` -> `0`; `all:"diffusion" AND all:"hypercube" AND (all:"Nash" OR all:"competitive" OR all:"Voronoi")` -> `3` (`1412.2544v3`, `1403.3881v3`, unrelated `cond-mat/0307222v2`); `all:"competitive diffusion" AND (all:"hypercube" OR all:"3 players" OR all:"three players")` -> `2` (`1412.2544v3`, `1403.3881v3`).
3. **Live `isitsolved`, Snapshots (`tools/novelty_grep.py`), & Fresh `google_search`:**
   - `isitsolved_watch.py query`: `"1412.2544"`, `"competitive diffusion hypercube"`, `"Bulteau Froese Talmon"` -> all `{}`.
   - `novelty_grep.py` (`462` files) -> only `sweep14_report.json` (`"1412.2544": []`).
   - **Fresh `google_search` (7 targeted queries):** Covered `"Bulteau Froese Talmon hypercube"`, `"Manuela Hopp diffusion hypercube"`, `"competitive diffusion hypercube 3 players"`, `"Sun Sun Xia 2020 diffusion"`, `"DEPOSITONCE-7123" OR "DEPOSITONCE-4941"`, `"Sun Xia competitive diffusion grids trees TCS"`, `"0^{d-1}1" "1^d" "hypercube"` -> **`0` external prior proofs.**

## Near Misses Ruled Out

- **`arXiv:1403.3881v3` (Etesami–Başar):** 2-player hypercube diffusion games (explicitly cited as prior work in `1412.2544v3`).
- **`arXiv:2402.04696` (Pawlowski–Froese, *JGAA 2024*) & `d-nb.info/1289610584/34` (*Algorithmic and Structural Aspects of Temporal Graphs*):** Reverse temporal Voronoi games on split graphs/paths/cycles/threshold graphs (no hypercubes).
- **`arXiv:2507.22589` (Jul 2025):** Taxonomy survey of temporal influence maximization models, unrelated.

## Uncovered Gaps (Transparent Bounded-Search Disclosure)

- Live `S2_1412` retry burst `HTTP 429` at `07:12Z` (relied on Gate 2 `#1093`'s `S2 = 17/17`, `next: None`).
- Full PDF bodies of Froese 2018 PhD thesis (`10.14279/DEPOSITONCE-7123`), Talmon 2016 PhD thesis (`10.14279/DEPOSITONCE-4941`), Sun–Sun–Xia (*TCS 2020*, grids/trees), and `Henkel 2020` (MSc precursor to `2105.05987`), plus direct X/Twitter browsing.

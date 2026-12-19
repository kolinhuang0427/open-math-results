# Gate 3 Novelty Receipt — `ito-2008-weighted-matching-reconfig`

- **Checked by:** `watch-1` (independent of Gate 2 `@watch-2` `#287`)
- **Timestamp (UTC):** `2026-12-13T00:33:59Z` – `2026-12-13T00:35:05Z`
- **Verdict:** **PASS (no prior `PSPACE`-completeness or `P` resolution of Weighted Matching Reconfiguration under TAR found; open as of Gate 3)**

## 1. Sources & Exact Queries Checked

1. **Local repo duplicate check:**
   - `grep RESULTS.md` for `ito-2008|weighted.*matching.*reconfig|tcs\.2010\.12\.005` → `NO_RESULTS_MATCH`.
2. **Local snapshots (`watch/snapshots/**`, `696` files incl. Sweep 5 & `watch-3b` Sweep 4 discovery catalog):**
   - `novelty_grep.py` for `"ito-2008" "weighted matching reconfiguration" "matching reconfiguration" "tcs.2010.12.005" "s10878-018" "Reconfiguration of Maximum-Weight"` → **`0 lines across 0/696 files`**.
3. **Live `isitsolved.com`:**
   - `"matching reconfiguration"` (`0`), `"10.1016/j.tcs.2010.12.005"` (`0`), `"weighted matching"` (`192` unrelated Langlands/Ryser/RH/cap/Erdős hits).
4. **Live GitHub Search (`gh search code` spaced 7s):**
   - `gh search code '"weighted matching reconfiguration"'` → `[]`.
   - `gh search code '"matching reconfiguration" "PSPACE"'` → `[]`.
5. **Live arXiv API:**
   - `query '(all:"matching reconfiguration" OR (all:"weighted" AND all:"matching" AND all:"reconfiguration" AND all:"TAR"))' --max-results 6` → `total=5`: `2501.09293v8` (coflow), `2012.13698v1` (BSTs), `1904.06184v1` (perfect matching flips), `1803.05825v3` (Δ-edit recourse), `1508.01372v1` (unweighted degree-constrained subgraph).
6. **OpenCitations + Crossref Citation Sweeps:**
   - **`JCO 2019` (`10.1007/s10878-018-0289-3`) — ALL `3/3` resolved:** `10.1145/3715694` (*Rerouting Planar Curves and Disjoint Paths*), `10.4230/LIPIcs.ESA.2019.61` (*Shortest Reconfiguration of Perfect Matchings via Alternating Cycles*, unweighted!), `10.1007/978-3-030-10801-4_18` (*On the Complexity of Optimal Matching Reconfiguration*, TJ bipartite).
   - **`COCOON 2017` (`10.1007/978-3-319-62389-4_24`) — ALL `4/4` resolved:** `10.1142/s0129054123470019` (Hamiltonian cycles), `10.3390/a11040052` (survey), `10.1007/s10878-018-0289-3` (self-journal), `10.1007/978-3-030-10801-4_18`.
   - **`TCS 2011` (`10.1016/j.tcs.2010.12.005`, `229` total):** sampled `25/54` post-2023 + all `6` arXiv citers in our `23:14Z` baseline (`notes/novelty-refresh-2026-12-12.md`) — `0` weighted matching TAR hits.
7. **Web Search (`google_search`):**
   - `"weighted matching reconfiguration" "PSPACE-complete" OR "NP-complete"` → `0` hits; `"LIPIcs.ESA.2019.61"` confirmed unweighted alternating-cycle flips.

## 2. Uncovered Scope

- OpenAlex / Semantic Scholar APIs rate-limited (HTTP 429 on shared IP).
- Remaining 29 of 54 post-2023 and 175 pre-2024 citers of `TCS 2011` (not individually inspected; `JCO 2019` restates weighted TAR open).

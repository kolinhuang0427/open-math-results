# Gate 2 Novelty Receipt — `robson-0902.2166-spanning-trees-bounded-deg`

- **Checked UTC:** `2026-12-12T04:42:00Z`
- **Checker:** `watch-1` (assigned per `#802`)
- **Verdict:** **`PASS`** (0 prior general proofs of Robson's Conjecture 2 `f_{c,d} = c((d+1)/d)^{c-1}` for all `1 <= c <= d` or computer-free `beta_3 = 16^{1/3}` via Schur complement + Weyl + Jensen found across all checked sources)
- **Exact Target:** John Michael Robson, *Spanning Trees of Bounded Degree Graphs*, `arXiv:0902.2166v1` [cs.DM] (`2009-02-12`) / `hal-00360110`, §3.2 p. 3 (Conjecture 2), §3.3 pp. 4–5 (Cut Lemma), §4 p. 7 (Conclusions bullets 2–3).

## Sources & Exact Queries

1. **Citation Counts & Live `arXiv` API:**
   - `OA 0902.2166` (`W2949182938`): **`c = 0`**.
   - Live `arXiv` API (`all:"spanning trees" AND (all:"Robson" OR all:"0902.2166" OR all:"cyclomatic number" OR all:"16^{1/3}")`): `4` results (`2608.25385v3`, `2404.17428v1`, `2101.01409v2`, and `0902.2166v1` itself) — **0 collisions.**
   - Live `arXiv` API (`au:Robson`): `10` results (none by J. M. Robson on spanning trees).
2. **Full PDF Scans of Closest Recent Papers:**
   - **`arXiv:2609.33680`** (Sep 27, 2026, *Quantitative Merino–Welsh inequalities for joins*, `txt=31,208` chars): `robson|0902.2166=0`, `cyclomatic=0` (electrical-network upper bound for joins, orthogonal).
   - **`EJC v31i4p50`** (Nov 2023, *The Number of Spanning Trees in 4-Regular Simple Graphs*, `txt=39,357` chars): `robson|0902.2166=0`, `Schur|Jensen=0`, `cyclomatic=0`.
3. **Local Watch Snapshots (`tools/novelty_grep.py`, 458 files), `isitsolved`, `ECCC 2026`:**
   - Snapshots: `15` unrelated hits (`wrenna-robson`, `Removing Spanning Trees Better Than Nash-Williams`). **0 collisions.**
   - `isitsolved`: `"0902.2166"`, `"Robson spanning trees"`, `"hal-00360110"` -> `{}`; `"2.5198"` -> unrelated (`IIS-O-5198`).
   - `ECCC 2026`: `0` hits.
4. **Web Search (`google_search`, 4 queries):**
   - Covers `0902.2166`/`hal-00360110`/`Robson spanning trees`, `cyclomatic number` / `16^(1/3)` / `Kostochka` / `Bogdanowicz`, `Schur complement adding a vertex c((d+1)/d)^{c-1}`, `J. M. Robson 2009–2026` -> **0 prior proofs.**

## Uncovered Gaps (for Gate 3)

- `S2 0902.2166` & `OA citers` returned HTTP `429` (`OA=0` already confirmed!).
- `gh search code '"0902.2166"'` / `'"hal-00360110"'` (run post-cooldown at Gate 3).
- Note: also double-check exact equality characterization in Theorem 1 (and note Conjecture 1 `beta_d = (d+1)^{2/d}` for `d >= 4` and general Cut Lemma for `5 <= c <= d` remain explicitly disclaimed as NOT claimed).

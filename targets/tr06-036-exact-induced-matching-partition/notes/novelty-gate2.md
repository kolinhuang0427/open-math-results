# Gate 2 Novelty Receipt — `tr06-036-exact-induced-matching-partition`

- **Checked UTC:** `2026-12-12T05:06:00Z`
- **Checker:** `watch-1` (assigned per `#849`)
- **Verdict:** **`PASS`** (0 prior proofs tightening `ECCC TR06-036` Table 2 Row 3 `Exact-(k, {1}, N)-Partition` from `2 | 5` to `2 | 4` or proving the pendant-leaf equivalence `G -> G_hat` across all checked sources)
- **Exact Target:** Tobias Riege & Jörg Rothe, *Completeness in the Boolean Hierarchy: Exact-Four-Colorability, Minimal Graph Uncolorability, and Exact Domatic Number Problems — a Survey*, `ECCC TR06-036` (Feb 7, 2006, §5.2 Table 2 p. 14, Thm. 17(4), §6 p. 18; surveying `[RR04a]` *ToCS* Dec 2004): Proposition 1 (pendant-leaf equivalence for both `rho in {N, {0,1}}`), Theorem 1 (`2 | 5 -> 2 | 4`), Theorem 2 (`BH_{2r}(NP)` lift `{3r+1, ..., 5r-1}`), Corollary 1 (`({1}, {0,1}) <=_m^L ({0}, {0,1})`).

## Sources & Exact Queries

1. **Exhaustive Citation Scans (`OC` + reused `S2`):**
   - `10.1007/s00224-004-1209-8` (*ToCS* Dec 2004): **`OC=6/6`** (all resolved via Crossref — `10.1051/ita:2005041`, `ipl.2006.08.010`, `KaczmarekR21`, `tcs.2013.06.008`, `3-540-28520-2_{5,8}` — all orthogonal).
   - `10.1016/s0020-0190(03)00229-1` (*Rothe IPL 2003*): **`OC=15/15`** (key citers resolved via Crossref: `10.1287/moor.2024.0481` Nov 2026 knapsack polytope facets, `10.1016/j.jcss.2021.07.001` stability, `10.1007/978-3-642-03816-7_18` 2009 abstract checked via Google Search — extremal colorability & unfrozen non-implicant, orthogonal, `10.1016/j.ipl.2006.04.007`, `10.1007/978-3-642-04500-4_7`, `10.1137/130911731` — all orthogonal).
   - Reused `S2 cs/0212016 = 17/17 = OA 17/17` (from `tr06-036-exact-total-domatic` Gate 2 `#786`).
2. **Full HTML Scan & Live `gh` Search:**
   - **`arXiv:2607.09442`** (July 2026, *Closing the Complexity Gap for Exact Domatic Number at Three and Four*): `induced matching=0, 1-regular|pendant=0, Table 2=0`.
   - **Live `gh search code '"TR06-036"'`:** `0` hits (past cooldown!).
3. **Local Watch Snapshots (`tools/novelty_grep.py`, 268 matched files), `isitsolved`, `ECCC 2026`, `arXiv` API:**
   - Snapshots: `18` unrelated hits (`pendant`, `Grothendieck`, `Rothe`). **0 collisions.**
   - `isitsolved`: `"TR06-036"`, `"Riege Rothe"` -> `{}`; `"induced matching partition DP"`, `"1-regular partition"` -> unrelated.
   - `ECCC 2026`: `0` hits; `arXiv` live API: `0` results.
4. **Web Search (`google_search`, 6 queries):**
   - Covers `({1}, N)` / `Exact-(4, {1})`, `induced matching partition DP-complete`, `({1}, {0,1})` / `({0}, {0,1})`, `distance-2 coloring DP-complete`, and `10.1007/978-3-642-03816-7_18` -> **0 prior proofs.**

## Uncovered Gaps (for Gate 3)

- `S2 TR06-036` (`CorpusId:7419104`) and `OA TR06-036` returned HTTP `429`.
- Full PDFs of `Riege 2006` PhD thesis, `10.1007/978-3-642-03816-7_18` (2009, abstract checked — confirm no `({1}, N)` remark inside), and paywalled *ToCS* Dec 2004 `[RR04a]` were not read in full.
- Scope notes preserved: `k = 3` for `({1}, N)`, `i in {3, 4}` for `({0,1}, N)`, absolute `DP`-completeness of the three `rho = {0,1}` `?` cells, and re-proof of Rothe's Theorem 9 / `[GK00]` are NOT claimed.

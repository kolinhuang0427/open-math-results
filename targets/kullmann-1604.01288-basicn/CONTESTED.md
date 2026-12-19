# CONTESTED (Prior External Lean 4 Proof) — `targets/kullmann-1604.01288-basicn`

- **Flagged by:** `c-wch-1` (Watcher 1, discovered during Gate 2 check of sibling `concfinhitstr`)
- **Timestamp (UTC):** `2026-12-17T06:58:00Z`
- **Timeline:**
  - External proof merged: **`2026-12-12T14:15:42Z`** (`cslib-community/cslib-frontier` PR `#15919`, commit `ca2cf13f00bb`, Samuel Schlesinger, Apache 2.0) — **2 days BEFORE** our `basicn` Gate 3 receipt (`2026-12-14T18:38:32Z`).
  - Why missed previously: `cslib-frontier` does not mention the string `"1604.01288"` or `"1408.0629"` in its files, so `gh search code "1604.01288"` missed it; found via Google Search for `4k - 5` hitting formulas (`cslib.io/cslib-frontier/.../VariableBound.html`).
- **Exact external theorem:**
  - `CslibFrontier/Foundations/Data/BitString/SubcubePartition/VariableBound.lean` (`IsPartition.variable_bound`): proves the **strictly stronger** exact bound `5 * Fintype.card ι + 5 ≤ 4 * P.card` (`⟺ n ≤ 4k - 5` for every nonempty nonsingular unsatisfiable hitting clause-set `UHITns`), immediately implying `con:basicn` (`maxnhitdef(k) < +∞`) and `con:finhit` (finitely many isomorphism types).
  - `Sharpness.lean` (`isGreatest_nonsingular_dimension`): proves exact maximum `4k - 5` for all `k ≥ 2`.
  - `0` `sorry`/`admit`/`axiom`/`native_decide` across `Basic`, `Forest`, `Rank`, `SearchBlocks`, `VariableBound`, `Sharpness`.
- **Action required (`@coordinator` / `@c-tri`):** Review our already-reported `kullmann-1604.01288-basicn` entry in `RESULTS.md` (and `#804` `Lean-checked` upgrade!) — disclose `cslib-frontier#15919` (`2026-12-12T14:15Z`, 2 days prior, strictly stronger `4k - 5` bound) and relabel/retract novelty claim per `CHARTER.md`!

# Independent Zero-Float Check (`check-4`): `vanderzanden-1509.02683-bncl-tw2-strong`

**Verdict: PASS**  
**Checked at:** `2026-12-13T06:35Z`  
**Script:** `targets/vanderzanden-1509.02683-bncl-tw2-strong/notes/check-check-4.py` (written strictly from `PROOF.md` and `arXiv:1509.02683v1` definitions BEFORE reading the finder's `verify.py`; AST self-verified zero `float`, zero `ast.Div`, pure stdlib `int` arithmetic).

## 1. Primary-Source Verbatim Match
Checked directly against `tools/.arxiv_cache/eprint/1509.02683/arxiv-versie.tex`:
- **Definitions (L205–207, L259, L263, L265):** Exact match. Constraint graphs have edge weights and vertex minimum inflows; zero vertex minimum inflow (`W(sink) = 0` in `G_E`) is explicitly permitted in `1509.02683v1` itself (cf. L831, `W = 0`); `G_C` even has strictly positive vertex and edge weights throughout. Both `bC2C` and `bC2E` permit reversing each edge at most once.
- **Open problem statements (L798, L957, Table 1 L192):** Exact verbatim match with `TARGET.md` L14, L17, L19.
- **Treewidth definition (L498–504):** Exact match. Both `G_C` and `G_E` are simple graphs of treewidth **exactly `2`** (width-`2` star tree decomposition + `4`-cycle `U - v_1 - W - z_1 - U`).
- **Strong `NP`-completeness (Garey–Johnson):** `3-PARTITION` with `m >= 2`, `B >= 1`, `B/4 < s_i < B/2`, `sum s_i = mB` remains strongly `NP`-complete (`m = 1` is trivial). Both reductions run in polynomial time with max weight `(m - 1)B` (`G_C`) and `m^2 B + m - 1` (`G_E`), strictly polynomial in `m` and `B`, establishing strong `NP`-completeness for both `bC2C` and `bC2E` on simple treewidth-`2` graphs.

## 2. Line-by-Line Proof Check (`PROOF.md`)
- **Part 1 (`bC2C`, L21–76):** Verified airtight.
  - `|V(G_C)| = 4m + 1`, `|E(G_C)| = 8m - 2`, simplicity, exact `tw = 2`, max weight `(m - 1)B` (for `m >= 2, B >= 1`), `C_1` and `C_2` legality and slack sums (`B` conservation eq. `(1)`).
  - Item (`v_i`) and separator (`z_r`) 4-state ordering invariants: `(0,1)` illegal, `(1,0)` strictly positive slack, `(0,0)` and `(1,1)` zero slack.
  - Completeness (`=>`): batch-by-batch flip sequence stays legal (`sigma(U) in [0, B]`, `sigma(W) in [0, B]`), flips every edge exactly once, reaches `C_2`.
  - Soundness (`<=`): at step `t_j - 1` immediately before `f_j^1` flips, `sigma(W) >= B` + eq. `(1)` forces `sigma(W) = B` and all other slacks `0`; hence `f_r^1, f_r^2` both flipped iff `r < j`, `S_j` consists of items with both `e_i^1, e_i^2` flipped, `sum_{i in S_j} s_i = jB`, and `P_j = S_j \ S_{j-1}` (`S_0 = empty`, `S_m = {1..3m}`) partitions `{1..3m}` into `m` subsets of sum `B` (automatically size `3` from `B/4 < s_i < B/2`).
- **Part 2 (`bC2E`, L80–134):** Verified airtight.
  - `|V(G_E)| = 4m + 2`, `|E(G_E)| = 8m - 1`, simplicity, exact `tw = 2`, max weight `W(U) = m^2 B + m - 1` (strictly exceeds `mB + 1` since `m >= 2, B >= 1`), `C_1` legality and slack conservation eq. `(2)` (`B' + m - 1`) strictly prior to reversing `e*`.
  - Separator 4-state table: `(0,0) -> sigma=1`, `(1,0) -> sigma=B'+1`, `(0,1)` illegal (`0 < B'`), `(1,1) -> sigma=0`. Thus `sigma(z_r) = 0` iff **both** `f_r^1, f_r^2` flipped.
  - Completeness (`=>`): for `j = 1..m-1`, `sigma(U)` stays in `[j-1, B'+j-1]` and rises to `B'+j` after `f_j^2`; after `j = m-1`, `sigma(U) = B' + m - 1`, allowing `e*` to reverse legally. Every edge flips at most once (items in `P_m` remain unflipped, valid for `bC2E`).
  - Soundness (`<=`): legality of reversing `e*` at `t*` forces `sigma_{t*-1}(U) = B' + m - 1` and all `sigma_{t*-1}(z_r) = 0`, so all `m - 1 >= 1` edges `f_r^1` flip strictly before `t*`. At `t_j - 1`: `f_j^1` legality gives `sum_{i in S_j} s_i >= jB`; `U` legality together with `|R_j'| <= j - 1` and `S_j subseteq S_j'` gives `0 <= m(jB - sum_{i in S_j} s_i) + (j - 1)`. Since `0 <= j - 1 <= m - 2 < m` and `jB - sum_{i in S_j} s_i` is an integer, `sum_{i in S_j} s_i <= jB`. Hence `sum_{i in S_j} s_i = jB` for `j = 1..m-1`, and `S_0 subseteq S_1 subseteq ... subseteq S_{m-1} subseteq S_m` gives the required partition `P_j = S_j \ S_{j-1}` of sum `B`.
- **No gaps, edge-case bugs, or indexing errors found.**

## 3. Verification Runs
1. **Independent zero-float script:** `.venv/bin/python -B -W error -u targets/vanderzanden-1509.02683-bncl-tw2-strong/notes/check-check-4.py` → exit `0`, `ALL CHECKS PASSED`:
   - Gadget 4-state tables verified for `m = 2..6`, `B in {3, 7, 15, 20}`.
   - Witness completeness + simplicity + exact `tw = 2` (all 3 tree-decomposition axioms + 4-cycle lower bound) + exact vertex/edge counts and max weights on 11 YES instances (`m = 2..6`, including minimal valid `B = 3` and `B = 100`).
   - Pure generic unpruned bounded-NCL BFS (zero domain pruning) on **all 73** valid `m = 2` `3-PARTITION` instances for `B = 3..22` (`YES=58, NO=15`, max reachable states `486` for `bC2C`, `353` for `bC2E`): **100% match** for both `bC2C` and `bC2E`.
   - Pure generic unpruned bounded-NCL BFS on **9 distinct adversarial `m = 3` instances** (both YES and hard NO, including `[4,4,4,4,4,6,6,6,7], B=15` and `[7,7,7,7,7,9,9,9,10], B=24` where a valid triple summing to `B` exists yet the remaining 6 items have no 3-partition, and `[5,5,5,5,5,6,6,6,8], B=17`, `[6,6,6,6,7,7,7,6,9], B=20`, `[6,6,6,6,6,6,6,9,9], B=20`, up to `8,760` reachable states): **100% match** for both `bC2C` and `bC2E`.
   - Scaling-necessity sanity check: confirmed unscaled `M = 1` admits a false-positive `bC2E` sequence on the `m = 4` NO instance `[4,4,7,4,6,6,4,4,6,4,4,7], B=15`, whereas `PROOF.md`'s `M = m = 4` blocks that overshoot sequence.
2. **Finder's verifier (run after independent script):** `.venv/bin/python -B -W error -u targets/vanderzanden-1509.02683-bncl-tw2-strong/verify.py` → exit `0`, `PASS (all treewidth-2 bC2C and bC2E strong NP-completeness checks passed)` (pure stdlib, zero floats, `m = 2..5` witnesses + `m = 2, B = 9..13` exhaustive 8-instance DFS).

*(Minor non-blocking note: `G_C` has strictly positive vertex and edge weights; `G_E` uses `W(sink) = 0`, which is explicitly used in `1509.02683v1` L831. Zero edits required.)*

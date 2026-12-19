# Independent Zero-Float, Max-Flow & CP-SAT Verification (`check-3`)

**Target:** `targets/ckn-1112.2273-2outconn-orient/`  
**Verdict:** **PASS** (zero gaps, zero flaws, zero typos!)  
**Date (UTC):** 2026-12-13  

## 1. Primary-Source Verbatim & Dedup Check

- **`origin/main:RESULTS.md`:** `0` collisions (`1112.2273`, `outconnected orientation`, `kortsarz`, `nutov`, `steiner forest orientation`).
- **`tools/.arxiv_cache/eprint/1112.2273/orientation.tex` L758–759:** Exact verbatim match (*"Moreover, even the decision version of determining whether an undirected graph admits a $2$-outconnected orientation is not known to be in P nor NP-complete."*).
- **Scope exclusions (`TARGET.md` L27/L35, `PROOF.md` L221–224):** Honestly excludes `orientation.tex` L748–750 (`P-Orientation` FPT/W[1]), L755–757 (min-cost approximation), L761–766 (`k`-edge-connected approximation), restricted classes (planar, Eulerian, `3`-vc), and `k >= 3`.
- **Coverage note:** Verified locally against `arXiv:1112.2273v2` (`orientation.tex`); *SIDMA* **27**(3) PDF not inspected here.

## 2. Independent Zero-Float, Max-Flow & CP-SAT Verification (`notes/check-check-3.py`)

Written strictly from `1112.2273v2` and `PROOF.md` **before** reading or running `verify.py`. Pure Python stdlib `int` + `ortools` CP-SAT (AST-verified: `floats: []`, `div_ops: 0`, `float/Decimal: []`).

Command:
`.venv/bin/python -B -W error -u targets/ckn-1112.2273-2outconn-orient/notes/check-check-3.py` -> **exit 0, `CHECK-3 ALL CHECKS PASSED`**
- **Lemma 1 (Simple Diode `Diode(a -> u)`):** Exhaustive over ALL `2^7 = 128` orientations attached to a `2`-outconn base (`8` valid, `0` backward `(d, a)` arcs).
- **Lemma 3 (Completeness):** Explicitly built `D(alpha)` AND lifted arc-disjoint spanning arborescences `(T_1, T_2)` (via Lemma 1(3)) + verified `D - x` `1`-outconnectedness for every `x != s` across `4` diverse `2-SAT`/`3-SAT` formulas (plus simplicity, `\delta >= 3`, and `2`-vertex-connectivity).
- **Exact CP-SAT (`SAT0`, `n = 44, m = 88`):** Full zero-assumption `(T_1, T_2) + D - x` arborescence CP-SAT -> `FEASIBLE`.
- **Corollary 1 (Half-Integral LP Gap, `UNSAT2`, `n = 84, m = 170`):** Pure-integer Edmonds–Karp max-flow on doubled capacities `2x in {0, 1, 2}` verifies `flow >= 4` on all `83` targets and `flow >= 2` in `D(2x) - w` on all `83 * 82 = 6,806` pairs `(w, v)`, while exact CP-SAT over all orientations enforcing only raw necessary cuts (`d^- >= 2`, `D - u` diode cuts, `D - t_{x,j}` `W_{x,j}` cuts, `D - x_C` `{c_C}` cuts) returns `INFEASIBLE`.

## 3. Line-by-Line Audit of `PROOF.md`

- **L27–38 (Prop. 1 Menger characterization):** Sound (mixed Menger equivalence + `O(n(n+m))` `NP`-membership).
- **L44–66 (Lemma 1 Simple Diode):** Sound (forced `(a, d)` in `D - u`, reachability in `D - x` for `x not in Delta` and `x in Delta`, exact `4 + 3` partition `(F_fwd, F_rev)` extending `(T_1, T_2)`).
- **L72–97 (Construction & Obs. 1):** Sound (unit/pure-literal cleanup gives `|C| in {2, 3}`, `\mu(x) >= 2`, `|V| = 4 + 2|C| + 9L`, `|E| = 6 + 3|C| + 19L`, simple, `\delta >= 3`, `2`-vc).
- **L103–129 (Lemma 2 Soundness):** Sound (`4\mu(x)` in-degree lock forces `D[V(B^x)] in {\overrightarrow{B^x}, \overleftarrow{B^x}}`; `D - t_{x,j}` on 8-vertex `W_{x,j}` forces `(c_C, u_{x,j})` on false literals; `D - x_C` forces `>= 1` true literal per clause).
- **L135–194 (Lemma 3 Completeness):** Sound (Cases 1–5 reachability in `D - v`; `(T_1^{base}, T_2^{base})` checked arc-by-arc: exact in-degree `1`, acyclicity, pairwise arc-disjointness, lifting via Lemma 1(3)).
- **L200–210 (Theorem 1 & Corollary 1):** Sound (half-integral `2x` orientation exists on every `G(Phi)`, implying `2`-edge-outconnected orientation exists too by polytope integrality; `UNSAT2` gives explicit `n = 84, m = 170` integrality gap).

## 4. Finder's `verify.py`

Run after independent check:
`.venv/bin/python -B -W error -u targets/ckn-1112.2273-2outconn-orient/verify.py` -> **exit 0, `ALL CHECKS PASSED`** (`128` diode orientations, `25/25` SAT completeness + explicit `(T_1, T_2)` up to `n = 381`, CP-SAT `UNSAT1`/`SAT0`/`UNSAT2`, half-integral LP gap).  
AST check on `verify.py`: `floats: []`, `div_ops: 0`, `float/Decimal: []`.

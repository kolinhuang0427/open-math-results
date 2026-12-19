# Independent Zero-Float & Raw Graph `Star Colouring` Check (`check-3`)

**Target:** `targets/lyons2011-split-star-coloring/`  
**Verdict:** **PASS** (zero blocking gaps, zero flaws; 1 tiny harmless 1-word typo nit at `PROOF.md` L51: writes `A_0 \cap A_1 = {0}` instead of `f(3) \in A_0 \cap (A_1 \cap A_3) = (A_0 \cap A_1) \cap A_3 = {0} \cap A_3 = \emptyset`)  
**Date (UTC):** 2026-12-13  

## 1. Dedup & Scope Check

- **`origin/main:RESULTS.md`:** `0` collisions (`lyons`, `star colouring`, `2008.09415`, `split star`).
- **Scope disclosures (`TARGET.md` L20–25, `PROOF.md` L5):** Unconditionally resolves `Star Colouring` ($\chi_\star(G) \stackrel{?}{\le} \omega(G)$) on simple, connected, unweighted split graphs (and hence $2P_2$-free graphs), closing the unique missing graph $H = 2P_2$ in `arXiv:2008.09415` [rev. Jan. 29, 2026] Theorem 2(i) (`P` iff `H <=_i P_4`, `NP`-complete otherwise). Honestly excludes fixed-$k$ `Star k-Colouring` on split graphs and `Acyclic Colouring` on general non-split $2P_2$-free graphs.

## 2. Independent Zero-Float & Raw Graph SAT Verification (`notes/check-check-3.py`)

Written strictly from `PROOF.md` **before** reading or running `verify.py`. Pure Python stdlib `int` + `ortools` CP-SAT / `pysat` `Cadical195` (AST-verified: `floats: []`, `div_ops: 0`, `float/Decimal: []`).

Command:
`.venv/bin/python -B -W error -u targets/lyons2011-split-star-coloring/notes/check-check-3.py` -> **exit 0, `CHECK-3 ALL CHECKS PASSED`**
- **Lemma 1 (`T_M` exact dichotomy & unique rigidity):** CP-SAT verified `INFEASIBLE` for any non-identity valid assignment across ALL `M = 7..25`!
- **Direct raw graph `Star Colouring` (`Cadical195`, zero Proposition 1 / zero Lemma 2 assumptions — directly forbidding every bicoloured `P_4 = (u, k_2, k_1, v)`):** **`15/15`** exact matches vs `3-SAT` (`13 SAT`, `2 UNSAT`: `UNSAT_1v`, `SAT_1v_taut`, `SAT_XOR2`, `UNSAT_2v`, `SAT_3v`, and `10` random `n = 2..4, m = 3..8` instances; every `SAT` solution independently checked for properness + star-forest on every pair of colour classes).
- **Remark (`2P_2`-free co-bipartite `r <= 3` inequality):** Verified `r^2(r^2 - 1) <= 4 r^2(r - 1) <=> r <= 3` for `r = 1..10`.

## 3. Line-by-Line Audit of `PROOF.md`

- **L15–25 (Prop. 1 exact characterization):** Sound (`K` unique max clique, bicoloured `P_4` <=> violation of `(M2)`).
- **L31–70 (Lemma 1 rigid tournament `T_M`, `M >= 7`):** Sound (`A_0 \cap A_1 = {0}`, `A_a \cap A_{a+3} = {a-1, a+3} \cap V_M`, `A_a \cap A_{a+1}`, `A_1 \cap A_3`, `A_2 \cap A_3` all verified; Step 1 `f(0)=0` [harmless L51 typo `A_0 \cap A_1` actually means `A_0 \cap A_1 \cap A_3 = {0} \cap A_3 = \emptyset` using `f(3) \in A_1 \cap A_3` from L50!]; Step 2 `f(1)=1`; Step 3 `f(3,6,2,5,4)` + induction `j >= 7`).
- **L84–176 (Theorem 1, Lemma 2, Soundness, Completeness):** Sound (connected simple split graph `|K| = 6n + M + 2`, `|V| = 8n + m + 2M + 4`; Lemma 2 locks `f(p_d)=d, f(r_q)=u_q, f(p_g)=g`; variable rows `f(v_i^1) in {t_i, a_i}, f(v_i^2) in {f_i, b_i}` forbidding `(a_i, b_i)`; clause rows `w_j` enforce satisfied literal even on tautological/repeated clauses; all `15/15` unordered group pairs verified for `(M2)`).
- **L180–184 (Corollary 1):** Sound (pending Gate 2/audit confirmation of `2008.09415` Thm. 2(i)).
- **L188–190 (Remark, `O(|V|^6)`):** Sound (`C_4`-freeness + Cauchy–Schwarz gives `e(e-r)/(2r) <= r(r-1)/2 => r <= 3`).

## 4. Finder's `verify.py`

Run after independent check:
`.venv/bin/python -B -W error -u targets/lyons2011-split-star-coloring/verify.py` -> **exit 0, `ALL CHECKS PASSED`** (`Lemma 1` `M = 7..22`, `Remark` `r <= 3` + `C_6`, `19 SAT + 3 UNSAT`, `0 mismatches, 0 cheats`).  
AST check on `verify.py`: `floats: []`, `div_ops: 0`, `float/Decimal: [344]` (line 344 is `isinstance(node.value, float)` inside `check_ast_zero_float_div()` itself).

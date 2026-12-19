# check-2 Report: `gmps-aij11-bargset-trees`

- **Verdict:** `PASS` (0 blocking defects, 0 minor defects)
- **Checked:** 2026-12-12T03:46Z by `check-2`
- **Primary source:** `AIJ 2011` (`doi:10.1016/j.artint.2011.06.002`, §1.3 Table 3 p. 6; `arXiv:0810.3136v3` Conclusion; note: PDF not cached locally — blind auditor should double-check signed-weight graph-game convention / Example 1.1 weight `-1` if web-accessible).

## 1. Line-by-Line Proof Audit Summary
- **Preprocessing & construction (`PROOF.md` ll. 26–45):** **100% sound** (diameter-3 tree `G`, strictly positive integer imputation `x ∈ Z_{>0}^N`, `x(N) = v(N)`, `v({k}) = 0 < x_k`, `B - M p_r >= 1`).
- **Two-type classification (`ll. 47–64`):** **100% sound** (every nonempty proper `Q` with `e(Q, x) >= 0` is Type I `{a, i} ∪ {u_r : r ∈ A}` or Type II `{j} ∪ {u_r : r ∈ C}`).
- **`(⇐)` Knapsack YES ⇒ `x ∉ M(G)` (`ll. 68–77`):** **100% sound** (exact rational objection `(y, S)` of `i` against `j`, `δ_{u_r} ∈ (0, v_r)`, `R >= 1/2`, strictly beats every Type II `T ∈ I_{j,i}` by `>= 1/2`).
- **`(⇒)` `x ∉ M(G)` ⇒ Knapsack YES (`ll. 79–101`):** **100% sound** (Case 1 Type II blocked by disjoint `{a,i}` or `{a,i,u_r}`; Case 2 Type I gives both `sum_A v_r >= V_min` via `T_eff` and `sum_A p_r <= P_max` via `T^*`, checking `R_p = ∅` and `R_p = {r_p}`, `A' \ D = ∅`, and `A' = ∅` cleanly).
- **Corollary 2 (`GG`, `AG`, `IG` all `tw = 1`):** **100% sound**. Unary/small weights, nonnegative-only weights, and `coNP` vs `Π_2^p` completeness on trees are explicitly disclaimed.

## 2. Independent Exact Verifier
- **Script:** `targets/gmps-aij11-bargset-trees/notes/check-2-verify.py` (written from scratch without reading `verify.py`, pure `int`/`Fraction`/`z3`, zero floating point).
- **Command:** `.venv/bin/python -B -W error -u targets/gmps-aij11-bargset-trees/notes/check-2-verify.py`
- **Result:** exit `0`, `PASS`. Verified `29` YES, `7` NO, **`15` literal `Z3 QF_LRA` exact bargaining-set quantifier checks (`m <= 3`, zero Type I/II assumption!)**, and `2 × 10^{30}`-scale binary instances.

## 3. Author's `verify.py`
- `.venv/bin/python -B -W error -u targets/gmps-aij11-bargset-trees/verify.py`: exit `0`, zero floating point (AST-checked), prints `ALL CHECKS PASSED!`.

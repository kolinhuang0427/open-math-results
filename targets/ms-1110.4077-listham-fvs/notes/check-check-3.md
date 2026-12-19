# Independent Zero-Float & CP-SAT Verification (`check-3`)

**Target:** `targets/ms-1110.4077-listham-fvs/`  
**Verdict:** **PASS** (zero mathematical gaps, zero flaws, zero typos!)  
**Date (UTC):** 2026-12-13  

## 1. Primary-Source Verbatim & Dedup Check

- **`origin/main:RESULTS.md`:** `0` collisions (`1110.4077`, `meeks`, `list hamilton`, `listham`).
- **`tools/.arxiv_cache/eprint/1110.4077/arXiv_ListProblems_Revised2.tex` L531:** Exact verbatim match (*"A natural open question is whether \textsc{List Hamilton Path} may belong to FPT with respect to other parameters, such as the feedback vertex set size or the vertex cover number of the graph."*).
- **Scope exclusions (`TARGET.md` L24–28, `PROOF.md` L17):** Honestly notes Theorem 1 does not establish exact `W`-hierarchy membership, close the `sqrt(k)` vs `k` `ETH` exponent gap, or construct an `XP` algorithm for `fvs(H)`, nor address the paper's general remark on other treewidth-`FPT` list problems.
- **Coverage note:** Verified locally against `arXiv:1110.4077v3` (`arXiv_ListProblems_Revised2.tex`).

## 2. Independent Zero-Float & CP-SAT Verification (`notes/check-check-3.py`)

Written strictly from `1110.4077v3` and `PROOF.md` definitions **before** reading or running `verify.py`. Pure Python stdlib `int` + `ortools` CP-SAT (AST-verified: `floats: []`, `div_ops: 0`, `float/Decimal: []`).

Command:
`.venv/bin/python -B -W error -u targets/ms-1110.4077-listham-fvs/notes/check-check-3.py` -> **exit 0, `CHECK-3 ALL CHECKS PASSED`**
- **Construction invariants:** Exact `|V| = M(2N^2 + 4N + 12) + 1`, exact `|S| = 12M + 1`, `H - S` verified strictly to be a disjoint union of `6M` induced simple paths (`deg <= 2`, `|E| = |V| - 1` per component).
- **Completeness (Section 3.2):** Validated explicit list-Hamiltonian path witnesses on all YES instances (`r=2, N=2,3`; `r=3, N=2,3`; `r=4, N=3` with `|V|=253, |S|=73`).
- **Zero-assumption global exact CP-SAT on raw `(H, L)` (position-indexed Bool vars `x[v, t]`, `sum_t x = 1`, `sum_v x = 1`, exact adjacency constraints):** **`12/12`** exact `YES`/`NO` match (`r2_N2_NO/YES_00/YES_10`, `r2_N3_NO/YES_21`, `r3_N2_NO_empty/C6/miss1`, `r3_N2_YES_010/111`, `r3_N3_NO_dense/YES_021` up to `|V|=127, |S|=37`), with every returned path validated verbatim against `edges` and `lists`.

## 3. Line-by-Line Audit of `PROOF.md`

- **L21–31 (Theorem 2, `vc(H)`):** Sound (`|I| <= |C| + 1 => n <= 2k + 1`, `O^*(2^k)` branching + `O(k^2 4^k)` Held–Karp DP = `O^*(4^k)`).
- **L45–120 (Theorem 1 construction):** Sound (exact `D_1, D_{2A}, D_{2B}`, `|S| = 12M + 1`, `|V| = M(2N^2+4N+12)+1`, `C'_e` upper endpoint `B_e + N^2 + 2N + 5 >= B_e + N^2 + N + 7` for all `N >= 2`, Phase-2A handles `r = 2` [`q^+ = q = 0`] and `r >= 3` identically).
- **L124–152 (Completeness):** Sound (every position formula exact, all boundary cases `b, c in {0, N-1}` handled via direct hub-to-hub edges).
- **L156–194 (Soundness & `ETH`):** Sound (singleton boundary hubs isolate all `4M` blocks; base-`(N+1)` uniqueness at `z_e, w_e, y_{1,e}, y_{2,e}` locks `k_C = k_P = c_e`, `{v_{i,b_e}, v_{j,c_e}} in E_0`, `b'_e = b_e`, `c'_e = c_e`, `t_e = N^2 - 1 - Nc_e`; Phase-2A counting `(N-1-a_L)+1+a_R = N => a_R = a_L` locks global color consistency; `ETH` `f(O(r^2))(O(r^2 N^2))^{o(r)} = g(r) N^{o(r)}`).

## 4. Finder's `verify.py`

Run after independent check:
`.venv/bin/python -B -W error -u targets/ms-1110.4077-listham-fvs/verify.py` -> **exit 0, `ALL CHECKS PASSED`** (`13/13` global exact CP-SAT + `r=4, N=3` completeness).  
AST check on `verify.py`: `floats: []`, `div_ops: 0`, `float/Decimal: [22]` (line 22 is `isinstance(node.value, float)` inside `check_ast_zero_float()` itself).

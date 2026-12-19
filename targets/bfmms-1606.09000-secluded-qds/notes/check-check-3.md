# Independent Zero-Float & CP-SAT Verification (`check-3`)

**Target:** `targets/bfmms-1606.09000-secluded-qds/`  
**Verdict:** **PASS** (zero gaps, zero flaws, zero typos!)  
**Date (UTC):** 2026-12-13  

## 1. Primary-Source Verbatim & Dedup Check

- **`origin/main:RESULTS.md`:** `0` collisions (`1606.09000`, `secluded`, `fluschnik`, `mertzios`, `molter`).
- **`tools/.arxiv_cache/eprint/1606.09000/secluded-arxiv-final-clean.tex`:**
  - L317 (Table 1): literal `?` cell for `q-Dom. Set, 2p > q`, `Small Secl.` parameterized by `\ell`.
  - L1149–1151: exact definition of `Small p-Secluded q-Dominating Set` (`V = N^q_G[S]`, `|S| <= k`, `|N^p_G(S)| <= \ell`).
  - L2349 (`sec:summary`): exact verbatim match (*"In the case of `$q$-Dominating Set`, we leave as an open question the parameterized complexity of `Small p-Secluded q-Dominating Set`, with $2p>q$, when parameterized by~$\ell$."*).
- **Scope exclusions (`TARGET.md` L28–31, `PROOF.md` L102–103):** Honestly notes `W[1]`-membership / `XP` status and other Table 1 `?` cells are untouched.
- **Coverage note:** Verified locally against `arXiv:1606.09000v5` TeX source; *Discrete Optimization* **30** (2018) PDF not inspected here.

## 2. Independent Zero-Float & CP-SAT Verification (`notes/check-check-3.py`)

Written strictly from `1606.09000v5` and `PROOF.md` definitions **before** reading or running `verify.py`. Pure Python stdlib `int` + `ortools` CP-SAT (AST-verified: `floats: []`, `div_ops: 0`, `float/Decimal: []`).

Command:
`.venv/bin/python -B -W error -u targets/bfmms-1606.09000-secluded-qds/notes/check-check-3.py` -> **exit 0, `CHECK-3 ALL CHECKS PASSED`**
- **Construction sanity:** Simplicity, connectedness, exact `|V| = (q+2)(\ell+1) + |U| + (p-1+M)|E_H|`, `k >= 0`, and exact true-twin closed neighborhoods for every `A_j` and `Z_e` (verifying symmetry-breaking `x[c_i] >= x[c_{i+1}]` is 100% lossless).
- **Global exact CP-SAT (all `2^{n_v}` subsets `S` of `G`, zero reduction assumptions):** **`32/32`** exact `YES`/`NO` match across `(p, q) in {(1,2), (2,3), (3,4), (3,5)}` x `{K2_r2, P3_r2, K3_r3, P4_r3, K1,3_r3, C4_r3, paw_r3, C5_r3}`, with every YES witness verified by raw BFS `check_solution_raw` and explicit completeness check on `S_comp`.
- **Larger completeness check (`K_4, r = 4`):** `(p, q) in {(2,3), (3,5), (4,5)}` all verified by raw BFS `check_solution_raw`.

## 3. Line-by-Line Audit of `PROOF.md`

- **L21–38 (Theorem 1 & Construction):** Sound (`1 <= p < q`, `r >= 2`, `\ell = r + (p-1)\binom{r}{2}`, `M = \ell + 1`, `P_e` has `p - 1` vertices for `p >= 2` and `empty` for `p = 1`, `k >= 0`, simple connected poly-time).
- **L42–59 (Completeness):** Sound (`|D| = \ell + M\binom{r}{2}`, `d_G(z, S) >= p + 1` for all `z in Z_e` [`e in E(X)`], `N^p_G(S) = X \cup \bigcup P_e` of size `\ell`, `d_G(z, A_0) = p + 1 <= q`).
- **L63–97 (Soundness & `ETH`):** Sound (Claim 1 anchor chain `A_j \cap S != empty`, Claim 2 escaping cliques `|E'| >= \binom{r}{2}`, `|X| + (p-1)|E'| <= \ell => |X| <= r` and `\binom{|X|}{2} >= |E'| >= \binom{r}{2} => |X| = r`, exact `ETH` bounds `f(\ell)|V|^{o(\sqrt{\ell})}` for `p >= 2` and `f(\ell)|V|^{o(\ell)}` for `p = 1`).

## 4. Finder's `verify.py`

Run after independent check:
`.venv/bin/python -B -W error -u targets/bfmms-1606.09000-secluded-qds/verify.py` -> **exit 0, `ALL CHECKS PASSED`** (`32/32` global CP-SAT up to `nG = 135`, `4/4` large completeness & Claim 1 checks).  
AST check on `verify.py`: `floats: []`, `div_ops: 0`, `float/Decimal: []`.

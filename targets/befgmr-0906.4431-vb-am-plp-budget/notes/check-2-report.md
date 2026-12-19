# Independent Verification Report (`check-2`): `befgmr-0906.4431-vb-am-plp-budget`

**Verdict: PASS** (0 blocking defects; 4 minor non-blocking citation/exposition notes).

## 1. Primary-Source & `CHARTER.md` L15 Verification

Source inspected directly: `tools/.arxiv_cache/eprint/0906.4431.src` extracted to `main-nc.tex` (`arXiv:0906.4431v4`, 4,212 lines).

- **Table 1 (`tab:plp`, L1599):** `$\plp{\textsc{VB}}{\textsc{AM}}$ & $\np$-complete & ? & $\wtwo$-hard & $\FPT$ & \ref{thm:plpnp}, \ref{cor:plpw2-a}, \ref{thm:plp3j-FPT}` (column 3 = parameterized by **Budget**). Exact match with `TARGET.md` and `PROOF.md`.
- **Table 2 (`tab:plpiw`, L2286):** `$\plpiw{VB}{AM}$ & $\np$-complete & ? & $\wtwo$-hard & $\FPT$ & \ref{cor:plpnp}, \ref{cor:wiw-wtwo-hard}, \ref{cor:vb-sm-plp-wiw-vb-am-plp-wiw-budget-and-disc-level}` (column 3 = parameterized by **Budget**). Exact match.
- **Conclusions (L4160–4165):** Explicitly identifies both open questions (voter bribery under average majority, with and without issue weighting, parameterized by the budget). Exact match.
- **Definitions verified verbatim:**
  - Discretization & cost matrix (L648–738): `k in N` with `k+1` a common multiple of probability denominators; explicit `(m * n) x (k + 2)` cost table `C_P`; `--` for `l < l_0` (agenda `1^n`); `c_{i,j}[l] = 0 <=> l = l_0` (L722–723); weak monotonicity `c_{i,j}(a) <= c_{i,j}(b)` for `p_{i,j} <= a <= b` (L689–691).
  - `VB` update rule (L881–889, L962–970): donations are multiples `x_i * n` (`x_i in N`), applying microbribery amount `x_i` to every issue `j` of voter `i`, replacing `c[l]` by `--` if `c[l] == --` or `c[l] - x_i <= 0` else `c[l] - x_i`, then setting `T = argmax{l | c'[l] == --}`, `c'[T] := 0`, `p'_{i,j} := T / (k + 1)`. Sequential additivity holds identically (verified both algebraically and exhaustively below).
  - `AM` criterion (L1060–1068): strict inequality `\overline{p_j} > t`.
  - `VB-AM-PLP` (L1121–1142) and `VB-AM-PLP-WIW` (L1260–1281): `t in Q_{[0,1[}` (input threshold), `W in N_{>0}^n`, `O in N_{>0}`, integer budget `B`.
- **`CHARTER.md` L15:** Complete exact-statement settlement of both open `?` entries (`W[1]`-completeness under parameterized many-one reductions parameterized by `B`, covering arbitrary `t in Q_{[0,1[}`, `k in N`, `W in N_{>0}^n`, `O in N_{>0}`, and `B in N`; Section 1 even establishes hardness for fixed `t = 1/2` with costs in `{0, 1, r_0 + 1}`, valid under either unary or binary cost encoding; Section 2 establishes membership in `W[1]` via `f(B) * poly(|I|)` reduction to `p-WSat(3-CNF^-)`, valid under either unary or binary encoding of `B`, `W`, `O`, and `t`). **PASS.**

## 2. Independent Zero-Float Verification

Script written strictly from `main-nc.tex` and `PROOF.md` (before reading author's `verify.py`):
`/Users/kolin/.gemini/antigravity/brain/ee5b971c-dce2-45ce-b284-81c6dd79bd07/scratch/check2_befgmr.py`

Command: `.venv/bin/python -B -W error -u /Users/kolin/.gemini/antigravity/brain/ee5b971c-dce2-45ce-b284-81c6dd79bd07/scratch/check2_befgmr.py` → **exit `0`**.
Self-AST check: `floats=[], divs=[], forbidden_imports=[]`.

1. **`VB` update semantics:** Tested exact sequential additivity `apply(apply(row, d1), d2) == apply(row, d1 + d2)` across `d1, d2 in [0..11]` on 4 edge cost tables, `d = 0` identity, and exact reproduction of `main-nc.tex` Example `exa:runex-300dollars` (L972–1022: `c_{2,1}, c_{2,2}, c_{2,3}` with `d = 100`, updated probabilities `0.7, 1.0, 0.7`). **PASS.**
2. **Section 1 (`Multicolored r-Clique -> VB-AM-PLP`):** 12 test cases covering `r = 1, 2, 3`, empty color class, intra-color-only edges, unbalanced class sizes (`N = 3` vs `1`), triangle-free `r = 3` (`m=14, n=18, B=108`), single-triangle `r = 3` (`m=10`), `r = 3` NO with every pair non-empty (`m=11`), and `r = 3, N = 3` injectivity & edge-addition flip (`(1, 5, 7)`). Checked instance legality, exact parameter `B = r_0 n`, gain independence over all `x_i in [1..r_0]`, `S_{j,0} = 2mN - 2N + 1`, direct brute-force `VB-AM-PLP` on `r <= 2`, and exhaustive `|S| <= r_0` subset search on `r = 3` (all matching `Multicolored r-Clique` identically, with `x_i = 1` clique witnesses verified via full table update). **PASS.**
3. **Section 2 (`VB-AM-PLP-WIW -> p-WSat(3-CNF^-)`):** 25 test cases covering `n=0`, `m=0, n=0`, `B < n` (YES/NO), `B = 0` tie, `t = 0` (exact/no-cost/autopass), unreduced `t = 5/10`, mixed `T_j < 0` and `T_j >= 0` in one subset `J`, filtered `T_j >= r(k+1)`, empty `J_family`, multi-step `x_i = 2` with base-`M` carry `c = 1` (YES/NO), `r < m` with `p_{i,j} = 1`, exact strict-boundary `T_j = 3` vs `sum Delta = 3, 4`, negative `u`, and Section 1 `r = 1` outputs fed into Section 2. Verified every clause is purely anti-monotone with 1–3 distinct literals, every block has complete pairwise mutexes, `K = 2r + nr + 1 <= B^2 + 2B + 1`, and 25/25 match brute-force `VB-AM-PLP-WIW` (including 5 completely naive `C(|V|, K)` subset-enumeration checks without block shortcut). **PASS.**

## 3. Author `verify.py` & External AST Check

- `.venv/bin/python -B -W error -u targets/befgmr-0906.4431-vb-am-plp-budget/verify.py` → **exit `0`**, `ALL VERIFICATION SUITES PASSED (ZERO FLOATS)` (Suites 1–4, including `r3_N2_unequal_classes_yes` `EXHAUSTIVE(8008)`, `cross_r2_N1_yes` `vars=283, clauses=29022, K=28`, and 3 tamper/negative controls).
- External AST check on `verify.py`: `{'floats': [], 'divs': [], 'bad_names': [], 'bad_imp': []}`.

## 4. Minor Non-Blocking Notes (Exposition / Citation Only)

1. **Section & theorem numbering in `arXiv:0906.4431v4` (`main-nc.tex`):** `\section{Parameterized Complexity Results}` is **Section 5** and `\section{Conclusions}` is **Section 7**; `thm:plp31-FPT` (L2592) is **Theorem 5.2** and `cor:vb-sm-plp-wiw-vb-am-plp-wiw-budget-and-disc-level` (L3211) is **Corollary 5.7**. (`TARGET.md` L2 cites `Section 6 'Conclusions'`, and `PROOF.md` L10 cites `Theorem 4.2` and `Corollary 4.7`.)
2. **`m = 0` boundary (`PROOF.md` L134):** For `m = 0, n >= 1`, the average probability `(\sum_{i=1}^0 p_{i,j})/0` is undefined anyway; the `n = 0` case is already handled cleanly at L133.
3. **Negative `B`:** `main-nc.tex` L712 writes "integer-valued budget `B`"; both `TARGET.md` and `PROOF.md` restrict to standard `B in N` (for `B < 0`, returning NO directly avoids L135 accepting on `x = 0`).
4. **Runtime bound aside (`PROOF.md` L184):** `O(mn(b+1)M) <= O(B^2 |I|^2)` is valid (since `n, b <= B` and `m, M <= |I|`; also `<= O(B |I|^3)`).

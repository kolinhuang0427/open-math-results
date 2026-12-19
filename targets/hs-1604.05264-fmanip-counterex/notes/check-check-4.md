# Independent Zero-Float Check (`check-4`): `hs-1604.05264-fmanip-counterex`

**Verdict: PASS** *(0 blocking math flaws; 2 tiny 1-line text cleanups noted below matching `@triage-2` `#894` before blind Pro audit)*  
**Checked at:** `2026-12-13T11:13Z`  
**Script:** `targets/hs-1604.05264-fmanip-counterex/notes/check-check-4.py` (written strictly from `PROOF.md` and `arXiv:1604.05264v1` BEFORE reading `verify.py`; AST self-verified zero `float`, zero `ast.Div`, pure stdlib `int` + `ortools` CP-SAT).

## 1. Primary-Source Verbatim Match
Checked directly against `tools/.arxiv_cache/eprint/1604.05264/2016-04-15-corr.tex`:
- **Generator model & `Theorem man-p` (L176–213):** Exact match (`f(m) = (0^{m-r(m)}, -1, ..., -r(m))` with `r(m) = floor(log_2 log_2 m)` for `m >= 4` is integer, weakly decreasing, pure, `O(m)`-uniform from unary `m`, and has `r(m) + 1 -> inf` distinct coefficients even modulo positive affine equivalence).
- **Open Questions (L815–822):** Exact verbatim match; not a padding loophole (note Hemaspaandra–Schnoor's DP takes `m(k+1)^{r(m)}`, superpolynomial at `k = m`, whereas `n`-fold IP removes `k` from the exponent).

## 2. Line-by-Line Proof Check & Exact Published `n`-Fold IP Bounds
- **§2 Generator Properties (L34–45):** Airtight (`m - r(m) >= 2` for `m >= 4`, `r(m+1) - r(m) in {0, 1}`, purity, `O(m)` uniformity, non-equivalence to constant-coefficient generators).
- **§3 Lemma 1 & König's Theorem (L57–69):** Airtight (`m - 1 - r` remaining candidates match `m - r - 1` zero-score slots `{2..m-r}`; self-contained Kempe-swap proof works on bipartite multigraphs for both co-winner and unique-winner, unary or binary `k`).
- **§4 `n`-Fold IP Formulation & Runtime (L77–99):** Airtight (`A_1 = [I_r | 0 | 0]`, `A_2 = [[1..1, 1, 0], [1..r, 0, -1]]`, `r_1 = r, r_2 = 2, t_br = r + 2, Delta = r, n_br = m - 1, u^{(i)} = (k..k, k, rk)`, `L = O(log N)`). Confirmed published bounds via `google_search`:
  - `HOR13` (*Math. Program.* 137:325–341, 2013): `O(n^3 phi) * Delta^{O(t(rs + st))} = r^{O(r^2)} * m^3 L` (strictly stronger than `PROOF.md` L90's `r^{O(r^3)} * m^3 r^3 L`).
  - `EHKLO19` (`arXiv:1904.01361` / *JACM* 2022): `(r s Delta)^{O(r^2 s + s^2)} L^2 n t log^{O(1)}(n t) = (2r^2)^{O(r^2)} L^2 m r log^{O(1)}(m r)` (strictly stronger than `PROOF.md` L91's `r_1^2 r_2 + r_1 r_2^2`).
  - Since `r(m) = floor(log_2 log_2 m)`, `r^{C r^A} = m^{o(1)}` for every fixed constant `A > 0` (`100 * r^4 * bitlen(r+1) <= log_2 m` checked directly for `m = 2^{2^t}, t = 29..34`).

## 3. Two Tiny Pre-Audit Text Cleanups (matching `#894`)
1. `PROOF.md` L51: `"(or k = 0 with p unique)"` — when `m in {2, 3}`, `f(m)` is all-zeros, so `p` is *never* a unique winner even if `k = 0`; change to `"iff m = 1"`.
2. `TARGET.md` L34: remove `"Let's use..."` scratch note and harmonize `HOR13` exponent with `PROOF.md` L90 (`r^{O(r^2)}` / `r^{O(r^3)}`).

## 4. Verification Runs
1. **Independent zero-float + CP-SAT script:** `.venv/bin/python -B -W error -u targets/hs-1604.05264-fmanip-counterex/notes/check-check-4.py` → exit `0`, `ALL CHECKS PASSED` (purity/monotonicity/unboundedness `m = 1..500` + jumps `m = 4, 16, 65536`; `100 r^4 bitlen(r+1) <= log_2 m` at `t = 29..34`; `30/30` exact `n`-fold IP + König reconstruction == raw ballot-level CP-SAT, `YES=13, NO=17`, `r in {1,2,3}`, co-winner + unique-winner).
2. **Finder's verifier (run after independent script):** `.venv/bin/python -B -W error -u targets/hs-1604.05264-fmanip-counterex/verify.py` → exit `0`, `ALL CHECKS PASSED` (`60` trials `30 YES, 30 NO`, large König `r=5, m=20, k=10`, AST zero float/div).

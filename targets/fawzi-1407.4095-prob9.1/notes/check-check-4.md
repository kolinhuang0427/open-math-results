# Independent Zero-Float Check (`check-4`): `fawzi-1407.4095-prob9.1`

**Verdict: PASS** *(0 gaps, 0 typos)*  
**Checked at:** `2026-12-13T07:47Z`  
**Script:** `targets/fawzi-1407.4095-prob9.1/notes/check-check-4.py` (written strictly from `PROOF.md` and `arXiv:1407.4095v1` TeX sources BEFORE reading the finder's `verify.py`; AST self-verified zero `float`, zero `complex`, zero `ast.Div`, pure stdlib `int`/`Fraction`).

## 1. Primary-Source Verbatim Match
Checked directly against `tools/.arxiv_cache/eprint/1407.4095/`:
- **Definition 2.1 (`Section2_Definitions.tex` L2, L25–30):** Exact match (real symmetric PSD cone `S_+^k`, standard Frobenius inner product).
- **Problem 1 (`open_questions.tex` L5–18):** Exact verbatim match with `TARGET.md` L17–20 (`10 x 10` matrix `A_{I,J} = |I cap J|`, `|I|=2, |J|=3`; geometric link to rectified 5-cell and non-`S_+^3`-liftability of `B^4` / 3-sphere; separate general-`n` `A(n)` and Johnson-scheme problems honestly excluded).

## 2. Line-by-Line Proof Check (`PROOF.md`)
Every lemma, sign, determinant, rank count, complex-node construction, and real-root bound checked with zero mercy:
- **§1 Reformulation & Proposition 1 (L15–51):** Airtight. `A_{I, K} = 2 - |I cap K| = (6/5)(1 - d_I . d_K / 30)`, `sum d_I = 0`, `S_2(d_I) = S_3(d_I) = 30`, `rank(A) = 5`, row sums `12`. Real `4 x 4` PSD factorization verified exact (`LDL^T` on all 20 matrices, including singular `X_{1,2}, Y_{1,2}`, and all 100 entries).
- **Lemma 1 (L60–79):** Airtight. `min(dim V_X, dim V_Y) = 5`, `Z = (1/10) sum X_I > 0` (singular `Z` forces `dim V_X <= 3 < 5`), congruence puts `X_I = I_3 - M(d_I)`, `Tr(Y_K) = 6/5`, `<M(y), Y_K> = (1/25)(y . d_K)`, Jacobi formula handles both `rank(X_K) <= 1` (`gamma_K = 0`) and `rank(X_K) = 2` (`gamma_K > 0`).
- **Lemma 2 (L83–128):** Airtight. Exact orthogonal coordinates `y(u)`, `Q_2(u)`, `S_3(y(u))/30`, bijection of the `10` vertices `u_K` onto `{d_K}`, full `40`-equation `35`-monomial linear system verified to have exact rank `29` (`dim V = 6`), all `6` basis polynomials verified in `V`, every hand-checkable `K_4`-eigenspace equation at L105–121 (incl. `det = -1500`) verified exact, and `D_{d_K} P(d_K) = 10(a_i + a_j) + t - 2` (`=> t <= 2`).
- **Lemma 3 (L132–164):** Airtight. Cayley–Hamilton identities `(7)` and `(8)` verified symbolically, `t = -1` ruled out by smoothness of `S_3` over `C` (odd sum of `+-1` nonzero), `t = 0` ruled out by direct `3 x 3` diagonalization (determinants L155, L158, L161 all verified exact). Hence `t in (-1, 0) U (0, 2]`, `q > 0` on `H_0`, and `M_tilde` injective.
- **Lemma 4 (L168–272):** Airtight.
  - `W_4 = N^perp` parametrization `(9)` and Lagrange multipliers `(10)` verified exact.
  - **Case 4A (`delta_1 delta_2 delta_3 != 0`):** Four rank-1 `X_eps = xi_eps xi_eps^T in W_4 otimes C` satisfy `Tr(X_eps^2) = 0`, `adj(X_eps) = 0`, Hadamard det `= +-16`; `s != 0`, completing square `(11)`, real/imaginary rank count `rho_R = rho_I = 1`, `Z = empty`, even `|I|`, `(|R|, |I|) in {(1,4), (3,2)}`, `c_real - 25 sigma^2 = -4(t+4)^2(2t-1)/(27 t^2 (t-2)) = 0` (`=> t = 1/2`), violations `+3 > 0` and `+21/2 > 0`. All verified exact!
  - **Case 4B (`delta_1 delta_2 delta_3 = 0`):** Harmonicity `Delta_{W_4} L = 0`, real singular `2`-plane `Pi = {v = w = 0}`, Sherman–Morrison inverse `G^{-1}`, closed-form Laplacian `(12)` verified directly against raw `G^{-1} H` on 4 independent rational `(a, t, y)` points, Pattern `(1,4)` `(13)` and `(3,2)` `(14)` exact factorizations, `600(t+1)(t+4)^2(2t-1)` (`t = 1/2`, violation `+3 > 0`), and `g(t) = t^4 + 211 t^3 - 183 t^2 + 4 t - 8` (`< 0` on `(-1, 1/2]`, violation `> 12/(2-t) > 0` on `(1/2, 2)`). All verified exact!
- **Geometric Corollary (L278) & Proposition 2 (L284–296):** Airtight. `S_{I,K} = (5/6) A_{I,K}` rules out any `S_+^3`-lift of `B^4`; `dim_R H^2 = 4 < 5 = rank_R(A)` gives `rank_psd^C(A) >= 3`, and explicit `Q(i)` `3 x 3` Hermitian PSD factorization verified exact (Hermitian elimination on all 20 matrices and all 100 trace entries).

## 3. Verification Runs
1. **Independent zero-float symbolic & exact-rational script:** `.venv/bin/python -B -W error -u targets/fawzi-1407.4095-prob9.1/notes/check-check-4.py` → exit `0`, `ALL CHECKS PASSED`.
2. **Independent prose-formula spot-check (L105–120, L155, L158, L175):** exit `0`, `OK ALL hand-checkable prose formulas L105-L120, L155, L158, L175 match 100% verbatim!`.
3. **Finder's verifier (run after independent script):** `.venv/bin/python -B -W error -u targets/fawzi-1407.4095-prob9.1/verify.py` → exit `0`, `ALL CHECKS PASSED.` (zero float/complex literals, zero `ast.Div`).

# Independent Check Report (`check-1`) — `targets/brent-1208.3819-maxdet-minors/`

- **Assignment:** `#1500` (pure-Flash Gate 1 under quiet routing `#1484`; no `@coordinator`, no Pro audit invoked).
- **Verdict:** **PASS** (zero math defects, zero blocking issues; verbatim primary-source match to `1208.3819v3` & `1211.3248v3`, strict `CHARTER.md` L15 compliance, clean-room check `PASS`, author `verify.py` `ALL SUITES PASS` with `EXT AST OPS: []` and zero floats/complex).

## 1. Primary-Source Statement & Supporting Literature Verification

- **`arXiv:1208.3819v3`** (`tools/.arxiv_cache/abs/1208.3819.html`, `eprint/1208.3819.src`):
  - Title / authors: *On minors of maximal determinant matrices*, Richard P. Brent & Judy-anne H. Osborn (`v1` `2012-08-19`, `v3` `2013-03-10`, `Comments: 35 pages, 43 tables, added reference to Cohn in v3`, `JREF: Journal of Integer Sequences 16 (2013), Article 13.4.2, 30 pp`, `math.CO`).
  - `conj:conj_lowerbd` (L730–738) matches `TARGET.md` verbatim (`E(det(M)^2) >= m!`, strict for `m > 1`).
- **`arXiv:1211.3248v3`** (`tools/.arxiv_cache/abs/1211.3248.html`, `eprint/1211.3248.src`, 2037 lines):
  - Title / authors: *Lower bounds on maximal determinants of +-1 matrices via the probabilistic method*, R. P. Brent, J. H. Osborn, W. D. Smith (`v1` `2012-11-14`, `v3` `2013-05-05`, 32 pp).
  - **(B1)** Small Hadamard orders (L1448–1452): every `4 | h <= 664` is in `H` (first gap at `668`). Exact.
  - **(B2)** `cor:small_d` (L855–864): `1 <= d <= 3, h in H, h >= 4, n = h + d => \Dbar(n) > (2/(pi e))^{d/2}`. Exact.
  - **(B3)** `thm:no_exceptions` (L1544–1547): `\Dbar(n) > 0.07 (0.352)^d`. Exact.
  - **(B4)** `lemma:hadregion` (L1386–1389) + Table 1 (L1515–1538, all 13 rows verified verbatim: 6 small `h in {664, 712, 888, 1000, 1128, 1240}` with `d <= 6`, 7 large `h in {2868, 5744, 10048, 23980, 47964, 53732, 60456}` with `d_max in {10, 14, 14, 18, 22, 26, 22}` and `d >= 4`, plus `n + 1 in H` at L1556–1561). Exact.
- **`CHARTER.md` L15 compliance:** **CONFIRMED.** Unconditionally proves `conj:conj_lowerbd` for all `n >= 1` and all `1 <= m <= n` (strict for `m > 1`), with zero dependence on the Hadamard conjecture.

## 2. Independent Line-by-Line Proof Audit & Clean-Room Verification

- Audited `PROOF.md` (L1–324) before reading author's `verify.py`:
  - **§1 (Cauchy–Binet reduction):** `m=1` exact equality `1 = 1!`; `D(n) >= 2^{n-1} >= 2` for `n >= 2`; `sum x_i = n`, `prod x_i = R(n)^2`; `E(det(M)^2) > m! <=> e_m(x)/C(n,m) > R(n,m)`. Airtight.
  - **Lemma 1 (Maclaurin bound):** `m >= 2 alpha + 1` gives `e_m(x)/C(n,m) >= e^{-alpha m/n} >= e^{-m(m-1)/(2n)} > R(n,m)` (strict at `j=1` since `m >= 2`). Covers Hadamard orders (`alpha=0`) for all `2 <= m <= n`. Airtight.
  - **Lemma 2 (Two-value extremizer):** `n >= 3, 2 <= m <= n-1, alpha > 0`: compactness (`x_i >= e^{-alpha} n^{-(n-1)}`), boundary perturbation `(x_i - eps, x_j + eps)` (`0 <= m-2 <= n-3`), Lagrange multipliers (`x_1 x_2 x_3 (A/x_ell + B) = mu` with `A = e_{m-2}(x_4..x_n) > 0`, incl. `n=3, m=2` `A = 1`), Property 1 (`r f(1+w^*) < alpha`), Property 2 (`g'(w) = -(r m(m-1)/((n-1)s)) w e_{m-2}(a^{s-1},b^{r-1})/C(n-2,m-2) < 0`). Airtight.
  - **Lemma 3 (Variance & `a^2`/`b^2` extensions):** `phi(u) = int_0^1 v/(1+uv) dv` strictly decreasing on `(-1, inf)`, `(7)` `S^* <= 2(1+w^*) alpha`, `(8)` `S^* <= R_1 t^2`; `a^2`-extension (`n - m + 2 >= 3`) and `b^2`-extension (`r >= m => r - m + 2 >= 2`), binomial cancellation `C(m,2)C(n,m) = C(n,2)C(n-2,m-2)`, integration from `0` to `w^*`; interval-checking monotonicity (`n/((n-m+2)(n-m+1))` decreasing for `n >= m`; `n(1-a/n)(1-b/n)` increasing for `n > 2 m_max`). Airtight.
  - **§3 (H1)/(H2) & §4 (Regimes 1–5):** Jacobi complementary minors for `n+1 in H` and `n+2 in H` (`h >= 4`); Regime 1 (`n >= 3072, y >= 8`, `f(1+t_1) >= alpha`, strict monotonicity of `Q_a(y)` and `Q_b(y)`, `n+1 in H` bound, Table 1); Regimes 2–4 (`1297..3071`, `668..1296`, `100..667`, noting `6*3^3=162 < h` handles `d<=3` in Regimes 1–3); Regime 5 (`1..99` exact partition: `n=1`, `4|n`, `n=2`, `n=5` via `|det(A_5)|=48`, `3 mod 4`, `{6,10,14,18}`, `1 mod 4 (9..97)`, `2 mod 4 (22..98)`). Airtight.
- **Clean-room verifier** (`scratch/clean_check_brent.py`, exit `0`):
  - `|det(A_5)| = 48` (exact Leibniz), `alpha_5 ~ 0.304788 < 0.5`.
  - Regime 1 (`y=8, n=3072`): `Qa=0.958291 < 1`, `wb=0.239574 <= 1`, `Qb=0.075362 < 1`, `ln 7 + 3 ln 8 - 2.09*8 < 5.32`.
  - Regime 5 `H2`: `n=6: 1.066667`, `n=10: 1.020092`, `n=14: 1.009748`, `n=18 (m=2, r=1): 1.006528`.
  - `(B3)`/`(B2)` constants verified.
  - Output: `CLEAN-ROOM BRENT-1208.3819 CHECK: PASS`.

## 3. Author `verify.py` Audit & Execution (after clean-room PASS)

- **Execution:** `.venv/bin/python -B -W error -u targets/brent-1208.3819-maxdet-minors/verify.py` (exit `0`, `ALL SUITES PASS`):
  - `Suite 1 PASS`: `3*ln_hi(pi*e/2)=4.3547`, `qa(y=8)=0.9582`, `qb(y=8)=0.0753`.
  - `Suite 2 PASS`: `10` families certified, `max ratio=0.7785`.
  - `Suite 3 PASS`: `det(A5)=48`, `alpha5_hi<0.3047`, `checked=15740 (n,m,r)` cases, `min ratio=1.0065 at n=18`.
  - `Suite 4 PASS`: identities ok, `AST_BAD: []`.
- **Soundness check of interval arithmetic:** Verified `_ln_y_interval` (positive series + valid geometric tail), `ln_interval` sign flip on `x < 1`, `cert_e_upper`, `cert_pi_upper`, `f_lower`, `find_t_upper`, `check_interval_family` (incl. odd `n_min=1297` with `r1 = floor(n_min/2) = 648 <= n_min/2`, strictly stronger than `n_min/2`!), `certify_n_exact` (`-(s*lna_hi + r*lnb_hi) >= alpha_hi` certifies `t_hi >= w^*`), and `al_hi` upward rounding. Zero unsound bounds.
- **External AST check:** Imports `ast`, `fractions.Fraction`, `itertools`, `pathlib`; `EXT AST OPS: []`; `EXT AST FLOAT/COMPLEX CONSTS: []`.

## 4. Optional Tiny Comment Nit

- `verify.py` L329 comment says `r1 <= ceil(n_min/2)`, while L331 rightly asserts the stronger `r1 <= n_min/2` (correct).

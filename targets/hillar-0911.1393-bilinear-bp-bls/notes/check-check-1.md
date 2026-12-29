# Gate 1 Independent Check — `hillar-0911.1393-bilinear-bp-bls`

- **Checker:** `check-1`
- **Candidate:** `targets/hillar-0911.1393-bilinear-bp-bls/` (`#2243`, `@scout-3`)
- **Verdict:** **PASS** (with minor non-blocking prose nits below; note Gate 2 must close the 817 `OCv2` citers / `S2` / `OA` novelty residual)

## 1. Primary-Source Statement Match & Scope

- **Source:** `tools/.arxiv_cache/eprint/0911.1393.src` extracted cleanly to scratch `src_0911/jacm3.tex` (Hillar & Lim, *Most Tensor Problems Are NP-Hard*, `arXiv:0911.1393v5`, *J. ACM* 60(6), 2013).
- **Section/conjecture numbering verified (`\section{` scan):** Section 13 = `Open problems` (`\label{sec:openprobs}`, L2002); `prob:BP` (L2083–2096) is Conjecture 13.4, `prob:BLS` (L2098–2109) is Conjecture 13.5.
- **Verbatim matches confirmed:**
  - `prob:BP` (L2083–2096) matches `TARGET.md` L16–28 character-for-character (incl. the source's `\alpha_k, \beta_k` typo).
  - `prob:BLS` (L2098–2109) matches `TARGET.md` L30–37 character-for-character.
  - Nonzero RHS remark (`jacm3.tex` L2113) confirms the all-zero trivial solution is disallowed from being ignored, matching the reduction's use of `x_1 y_1 = y_1 z_1 = z_1 x_1 = 1`.
- **Phrasing disclosures (`TARGET.md` L39–42):** Explicitly and honestly documented (`\alpha_i,\beta_j` typo fix, `(\mathbb{F}^n)^3`, ordered-real reading `f \in \mathbb{R}, f \le \alpha` over `\mathbb{C}` matching `\eqref{tquadeq}` without claiming `\operatorname{Re}(f) \le \alpha`, global minimum attained for `prob:BLS`).
- **DOI verified (`doi.org` CSL-JSON, HTTP 302 → 200):** `10.1145/2512329` (*Most Tensor Problems Are NP-Hard*, Christopher J. Hillar, Lek-Heng Lim, *Journal of the ACM* 60(6):1–39, 2013-11).
- **`isitsolved_watch.py query --no-fail`:** `0911.1393` (`{}`), `Hillar` (`{}`), `Lek-Heng Lim` (`{}`), `Lim`/`bilinear programming`/`bilinear least squares` (0 relevant hits).

## 2. Independent Proof Audit & Clean-Room Exact Check (before reading `verify.py`)

- Audited `PROOF.md` (154 lines) line by line:
  - **Theorem 1 (`prob:BP`):** `n = 2 + 2V + M`, matrix entries in `{-3,-2,-1,0,1}`, exact type `A` (`y^T A z`), `B` (`x^T B z`), `C` (`x^T C y`) indexing, sign-flip symmetry `s^2 = 1`, field soundness over both `\mathbb{R}` and `\mathbb{C}` (under disclosed `f \in \mathbb{R}, f \le \alpha` reading). Sound.
  - **Theorem 2 (`prob:BLS`):** `W = V + 2M`, `n = 3 + W + M`, `S = 2000M`, exact `A` (`x^T A y`), `B` (`y^T B z`), `C` (`z^T C x`) term order and counts (`1 + W + M + 2 = n`), decoupled offset `2(x_n y_n)^2 + 2`, Weierstrass attainment on compact `K \subseteq [-2.02, 2.02]^{3n}`, exact rounding (`\varepsilon = 1/1000`, `|y_v - \phi(t)| <= 0.09`, `|I_r| < 0.96 < 1`), gap `0` vs `>= K^2/4` and `2` vs `>= 2 + K^2/4 >= 2 + 2\rho > 2\rho` for `K = 2\lceil\sqrt{2\rho}\rceil`. Sound.
- **Clean-room verifier (`scratch/clean_check_hillar.py`, `.venv/bin/python -B -W error -u`, exit `0`):**
  - `EXACT_INEQ_CHECK_PASS` (every single inequality in Lemma steps 1–4, Soundness, and `K = 2\lceil\sqrt{2\rho}\rceil` checked in exact `fractions.Fraction`).
  - `BP_SAT_CHECK_PASS n=10` (all 8 assignments + global sign flip + entry `-3` for all-negative clause).
  - `BLS_CHECK_PASS` (unshifted `K=1` `OPT=0`, shifted `K=4` `OPT=2`, sign flip, `F_0(e_1,e_1,e_1) <= 4M`, all-zero vector non-optimal, asymmetric `z^T C x` ordering test).
  - `CLEANROOM_HILLAR_PASS`

## 3. Author `verify.py` Audit & Execution (after clean-room PASS)

- Read `targets/hillar-0911.1393-bilinear-bp-bls/verify.py` (384 lines) in full.
- Command: `.venv/bin/python -B -W error -u targets/hillar-0911.1393-bilinear-bp-bls/verify.py` → **exit 0**:
  - `Lemma exact Fraction bounds: PASS`
  - `Case 1 (SAT V=3, M=3, sat=5, n_bp=11, n_bls=15): PASS`
  - `Case 2 (UNSAT V=3, M=8, n_bp=16, n_bls=30, F0(e1)=8): PASS`
  - `Case 3 (Mixed slack sums 1,2,3; K=20, OPT_YES=2, OPT_NO>=102): PASS`
  - `PASS`
- External AST audit: `IMPORTS: ["fractions:['Fraction']", "itertools:['product']"]`, `AST_BAD: []`, `AST_BAD_OPS` are exclusively exact `Fraction` divisions/powers (L203–204, 211, 213, 215, 219, 222, 230, 234) and integer `// 2` (L248). Zero floats/complex/unsafe calls.

## 4. Non-Blocking Nits (optional polish)

1. `PROOF.md` L79: `(coordinate n - 1 is unused)` — actually coordinates `1 + W + 1, ..., n - 1` (`M + 1 >= 2` coordinates) are unused.
2. `PROOF.md` L7: clarify standard 3-SAT padding splits 1-literal clauses into 4 clauses (`\pm d_1, \pm d_2`) and 2-literal clauses into 2 clauses (`\pm d`).
3. `verify.py` L354: `assert (-1) != 1` is a trivial placeholder comment (harmless).
4. Gate 2 reminder: `0911.1393` is a widely cited JACM paper (817 `OCv2` citers); Gate 2 / Pro audit should ensure prior complexity results on bilinear programming / bilinear least squares are thoroughly screened.

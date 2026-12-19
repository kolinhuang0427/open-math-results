# `check-1` Independent Verification Report — `arvind-vijayaraghavan-tr08-052-orbit-gapl`

- **Verifier:** `check-1` (Flash, independent mechanical & statement verification)
- **Date (UTC):** `2026-12-19`
- **Target:** `targets/arvind-vijayaraghavan-tr08-052-orbit-gapl`
- **Primary source:** V. Arvind and T. C. Vijayaraghavan, *"The Orbit problem is in the GapL hierarchy"*, `ECCC TR08-052` rev. 1 (2008) / *COCOON 2008* / *J. Comb. Optim.* **21**(1):124–137 (2011), §4 (p. 10)
- **Verdict:** **`PASS`** (with 3 minor non-blocking prose/wording typos logged in §4 for optional cleanup during audit/revision)

---

## 1. Statement, Primary-Source & `CHARTER.md` L15 Compliance

1. **Exact Open Question & Scope:** `PROOF.md` quotes `ECCC TR08-052` rev. 1 §4 (*"The main open question here is to reduce the $\mathsf{AC}^0(\mathsf{GapL})$ upper bound shown above."*) and defines $\mathsf{Orbit}$ over $\mathbb{Q}$ for all $i \in \mathbb{Z}_{\ge 0}$.
   - **Source-access transparency:** Weizmann's ECCC web server returned a maintenance page during verification (not bypassed). `TARGET.md` and `PROOF.md` §4 transparently disclose this and document cross-checking via indexed snippets, OpenAlex/S2 citers, and coauthor T. C. Vijayaraghavan's 2nd-edition monograph (`arXiv:2507.23563`, `tcv_LSBCC_FINAL.tex`, `2026-03-15`).
2. **Class Definitions Cross-Checked Against `arXiv:2507.23563` (`tcv_LSBCC_FINAL.tex`):**
   - `functionoracleaccess2` (L459–460): bit-query model `(y # j # b #)` matches `PROOF.md` L60.
   - `chap1-NOTM` (L462–464): RST oracle access matches `PROOF.md` L72.
   - `lgaplequalsllgapl` / `lgaplequalslsharpl` (L1166–1170): $\mathsf{L}^{\mathsf{L}^{\mathsf{GapL}}} = \mathsf{L}^{\mathsf{GapL}} = \mathsf{L}^{\mathsf{\#L}}$ matches `PROOF.md` L22, L60, L72, L299.
   - `composeFLsharpLGapL` (L1177–1181): $\mathsf{FL}$-precomposition closure of $\mathsf{GapL}$ matches `PROOF.md` L53, L304.
   - `modldefn` / `AV2010-lemma` (L1991–2050): $\mathsf{ModL}$ uses unary prime power $1^{p^e}$ and $f \in \mathsf{GapL}$ (equivalent to $f \in \mathsf{\#L}$ per L2060), and $\mathsf{FL}^{\mathsf{ModL}} = \mathsf{FL}^{\mathsf{GapL}}$ matches `PROOF.md` L58, L60, L299.
   - `aczeroC-defn` & `#LH_i` (L2826–2828, L2868–2871): `PROOF.md` L61 cleanly extends the notation to `GapL` integer-function oracle gates, and Lemma 1.1(4) places $\chi_{\mathsf{Orbit}} \in \mathsf{\#LH}_2 \subseteq \mathsf{GapLH}_2$.
3. **External Quantitative Constants Independently Confirmed:**
   - **Blanksby–Montgomery (1971)**, *Acta Arith.* 18:355–369 (`PROOF.md` L199–200): $M(f) > 1 + \frac{1}{52 e \ln(6e)}$ confirmed via web search for non-cyclotomic algebraic integers of degree $e \ge 2$.
   - **Rosser–Schoenfeld (1962)**, *Illinois J. Math.* 6:64–94 (`PROOF.md` L301): $\pi(X) > X / \ln X$ for all $X \ge 17$ confirmed via web search.
   - **Mahajan–Vinay (1997)** (`Chicago J. Theor. Comput. Sci.`, Art. 5), **Ogihara (1998)** (*SIAM J. Comput.* 27(5):1430–1437), **`HAB02`** (*JCSS* 65(4):695–716), and **`ABO99`** (*Comput. Complex.* 8(2):99–126): accurately cited; `PROOF.md` correctly states $\mathrm{U_L}\text{-}\mathsf{TC}^0(\mathsf{C_=L}) \subseteq \mathsf{PL}$ (NOT equality).
4. **`CHARTER.md` L15:** Complete exact-statement settlement — collapses $\mathsf{AC}^0(\mathsf{GapL}) = \mathsf{GapLH}$ to a single non-adaptive layer $\mathrm{U_L}\text{-}\mathsf{TC}^0 \circ \mathsf{GapL}$ (yielding $\mathsf{L}^{\mathsf{GapL}}$, $\mathsf{DET}$, $\mathrm{U_L}\text{-}\mathsf{AC}^0(\mathsf{GapL}, 2)$, $\chi_{\mathsf{Orbit}} \in \mathsf{\#LH}_2 \subseteq \mathsf{GapLH}_2$), proves matching $\mathsf{L}^{\mathsf{GapL}}$- and $\mathrm{U_L}\text{-}\mathsf{TC}^0^{\|\mathsf{Orbit}}$-completeness, upgrades $\mathsf{C_=L}$-hardness to $\mathsf{PL}$-/$\mathsf{co\text{-}ModL}$-/$\mathsf{co\text{-}Mod}_m\mathsf{L}$-/$\mathsf{Mod}_p\mathsf{L}$-/$\mathsf{PosDivGapL}$-/$\mathsf{DivGapL}$-hardness even for ternary $A$ with $\|x\|_1 = 2, \|y\|_1 = 1$, and proves sharp barrier equivalences. Not a partial case.

---

## 2. Independent Zero-Float Verification

Script written **before** reading `verify.py`, purely from `PROOF.md` definitions:
- **Path:** `/Users/kolin/.gemini/antigravity/brain/1253c663-3382-45b0-b794-47ba4e1b0948/scratch/check1_orbit_gapl.py`
- **Command:** `.venv/bin/python -W error .../scratch/check1_orbit_gapl.py`
- **Result:** **Exit code `0`** (`self_ast_check()` passed with zero float constants, zero `/` true division, zero `float` references outside the AST checker itself):
  - `[1] Binary-doubling DAG B(q): PASS (34 unsigned + 68 signed checks)` — verified literal `5b' - 3 = 5b + 2` vertices, depth `2b' - 1`, strict layer `+1`, zero parallel edges, all `b ∈ {1,2,3,4}`, `q ∈ [0, 2^b]`, signed `±q`.
  - `[2] Mahajan-Vinay clow DAG + B(q) composition: PASS (47 checks)` — independent clow-sequence DP DAG for `r = 1..5`, plus actual macro-edge substitution with `B(q)` gadgets on `r = 2, 3` matrices.
  - `[3] Totient bound phi(j)^2 >= j/2, d(j) <= 2*sqrt(j), beta bound: PASS (j=1..10000)` — exact integer `2*phi(j)^2 >= j`, `d(j)^2 <= 4*j`, and `n * j^{2(d(j)-1)} <= (2n^2)^{2n^2}` for `n = 1..8, j <= 2n^2`.
  - `[4] Cyclotomic DAGs & beta & P^(m),Q^(m),T': PASS (j=1..30, 5601 beta, 582 PQT)` — literal layered DAGs for `C_j(t)` and `C_j(t)^{-1} mod t^j` (validating simplicity/layers/weights `±1`), palindromic identity for `j = 2..30` (and `C_1` non-palindromic), reversal formula for `beta_{j,l,c}`, and falling-factorial formulas for `P^{(m)}, Q^{(m)}, T'`.
  - `[5] Lemma 2.4 height bounds, BM constants & Newton polygon sign check: PASS (72 (n,b) pairs)` — exact integer power-of-2 checks of `H_v`, `H_0`, `L_0`, `H_f`, `log_2(n H_0 (2 H_f)^{n-1}) <= n L_0 + 2n^2 + n - 2 <= n L_0 + 3n^2`, `20^n > 6n`, `(2718/1000)^3 > 20`, subcases (i)/(ii) dominated by `B(n,b)`, and explicit `p`-adic Newton polygon slope verification (see §4 item 1).
  - `[6] End-to-end single-layer GapL+TC^0 Orbit: PASS (71 adversarial + 30 rand + 2 extra)` — covers `x = 0`, `n = 1, b = 1`, `s = k`, `s < k` (`i < s`, `i = s`, `M_low != 0`), Case 1 (subcases i/ii/iii, mixed `(t-1)(2t-1)`), Case 2 (`C_1 C_2`, compatible & incompatible `C_4 C_6`, `C_5` no-match, `C_1 C_2 C_3` at `i=0`), Case 3 (`C_1^2, C_1^3, C_1^4` incl. `m > i'`, `i'=-1`, `i'=1/2`, bad `m=2`, `C_2^2, C_2^3, C_3^2, C_4^2, C_6^2` incl. `c_0 = 1` where `beta_{6,1,0} = 0`, `C_6^2` bad & `i'=-1`, mixed `C_1^2 C_4`, `C_1^2 C_2^2`, `t C_1^2`, and non-companion rational similarity transform of `C_6^2` at `i'=11`), plus 30 random rational matrices with nontrivial denominators.
  - `[7] Cycle-gadget PosDivGapL & Theorem 2(1)-(4): PASS (77 (f,g) traces + Thm 2 checks)` — literal graph `H` verified for `A ∈ {-1,0,1}^{N×N}`, simple graph with unique self-loop at `z`, `||x||_1 = 2, ||y||_1 = 1`, `N = |V(G_f)| + |V(G_g)| + ell + 2`, step-by-step vector trace `i = 0..4L` across `g ∈ {0, ±1, ±2, ±3}` and `f ∈ {0, ±1, ±2, ±3, ±4, ±6}`, plus `W^{ell-1} < 2^M` (`ell, W = 1..10`), `co-Mod_m L` (`f + 2^M m >= 1`), `Mod_p L` (`f^{p-1} - 1` for `p = 2, 3, 5, 7`), and `DivGapL` (`g^2 | (fg + 2^M g^2)` including `g = 0`).
  - `[8] Theorem 3(1) Rosser-Schoenfeld bounds & CRR recovery: PASS (P=0..40)` — `2^{4R} > 4R^2`, `pi(max(17, 4R^2)) > R`, `prod p_r >= 2^R > 2^{P+1}`, and exact CRR recovery of `F^+ = F + 2^P` on boundary values (`P = 1..8`).

---

## 3. Author `verify.py` Audit & Run

- **AST zero-float audit:** `lines=1167, floats=0, divs=0, float_names=0`.
- **Command:** `.venv/bin/python -W error targets/arvind-vijayaraghavan-tr08-052-orbit-gapl/verify.py`
- **Result:** **Exit code `0`** (`11s`):
  ```
  [Suite 1 PASS] Binary-doubling DAG (72 integers) & Mahajan-Vinay det (25 matrices).
  [Suite 2 PASS] phi(j)^2 >= j/2 (j<=5000) & GapL cyclotomic DAGs (j=1..36, 666 t^ell mod C_j checks).
  [Suite 3 PASS] End-to-end single-layer GapL + TC^0 algorithm verified on 89 adversarial & random instances.
  [Suite 4 PASS] Cycle-gadget reductions verified: 19 PosDivGapL corners, 40 random (PosDivGapL/PL/C_=L), 105 co-Mod_m L / Mod_p L, 49 DivGapL (all A in {-1,0,1}, ||x||_1=2, ||y||_1=1).
  ALL SUITES PASSED (EXACT ZERO-FLOAT ARITHMETIC).
  ```

---

## 4. Non-Blocking Minor Prose / Wording Notes (No Mathematical Errors Found)

1. **`PROOF.md` L191 & L195 (`Lemma 2.4`, $p$-adic Newton polygon slope sign):** Under the standard Newton polygon convention (lower convex hull of $\{(i, v_p(c_i))\}$), a segment of slope $\lambda$ gives roots of valuation $v_p(\beta) = -\lambda$.
   - In Subcase (i) (L191), the rightmost segment has slope **$\ge \frac{v_p(c_e)}{e - r_0} \ge \frac{1}{e}$** (not $\le -\frac{1}{e}$), yielding a root with $v_p(\beta) = -\lambda \le -\frac{1}{e} < 0$.
   - In Subcase (ii) (L195), the leftmost segment has slope **$\le -\frac{v_p(c_0)}{e} \le -\frac{1}{e}$** (not $\ge \frac{1}{e}$), yielding a root with $v_p(\beta) = -\lambda \ge \frac{1}{e}$. (For monic $f \in \mathbb{Z}[t]$ this also follows directly from $\sum v_p(\gamma) = v_p(c_0) \ge 1$ with all $v_p(\gamma) \ge 0$.)
   - Both deduced valuation bounds $v_p(\beta) \le -1/e$ and $v_p(\beta) \ge 1/e$ are **100% correct**.
2. **`PROOF.md` L292 (`Theorem 2(3)`, `Mod_p L`):** *"minus a $-1$ path"* is a sign-phrasing typo for **"plus a $-1$ path"** (or *"minus a $+1$ path"*). Also clarify that $p$ is fixed (or unary) so $p-1$ copies of $G_f$ in series remain polynomial size (matching L57 and Theorem 3(3)).
3. **`PROOF.md` L72 (`Lemma 1.1(4)`):** Minor clarity note — pack $f_+, f_- \in \mathsf{\#L}$ into a single $\mathsf{\#L}$ oracle $g(0, \cdot) = f_+, g(1, \cdot) = f_-$, with deterministic logspace bit-wise subtraction; and in L71 (`U_L-AC^0(GapL, 2)`), tag `0#` / `1#` if a single shared $\mathsf{GapL}$ oracle function is required, and note 1 accept / 1 reject path gives gap $0$ on NO if every path must halt accepting or rejecting.

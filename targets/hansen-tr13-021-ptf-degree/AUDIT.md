# Blind Adversarial Gate 4 Audit Report (Pass 1 -> Pass 2)

- **Target:** `targets/hansen-tr13-021-ptf-degree`
- **Auditor:** `audit-86` (strictly blind Pro Gate 4 auditor; `notes/` was never listed, read, or searched in either pass)
- **Files Audited:** `CHARTER.md`, `TARGET.md`, `PROOF.md`, `verify.py`, plus primary source `ECCC TR13-021` (Hansen–Podolskii, Feb. 5, 2013, retrieved directly from `https://eccc.weizmann.ac.il/report/2013/021/download/`)
- **Pass-1 Verdict:** **FAIL** (3 blockers + 5 minor nits)
- **Pass-2 Verdict:** **PASS** (all 3 blockers and all 5 minor nits completely and rigorously resolved; zero remaining mathematical, scope, or verification defects)

---

## 1. Pass-2 Verification Summary (Resolution of All Pass-1 Blockers & Minors)

Every Pass-1 blocker and minor item has been independently re-read and verified line-by-line in the updated `PROOF.md` (313 lines), `TARGET.md` (52 lines), and `verify.py` (836 lines):

### Blockers Verified Fixed
1. **Blocker 1 — Theorem 1 (lines 211–217, 230–232) & Corollary 3 (lines 286, 291) zero-weight column pruning for the $\deg(P')$-coupled weight bound:**
   - Replaced single-pass Lemma 5 with explicit **iterative zero-weight column pruning**: starting from $J = \{1, \dots, r\}$ and strictly separating $v$, each iteration applies Lemma 5 to the full-rank submatrix $A'_{:, J}$ (resp. $\widetilde{A}'_{:, J}$ for Corollary 3 with $a \in \mathbb{Z} \setminus \{0\}$) using entry bound $B_J = 2^{d_J}$ (resp. $|ma|^{d_J}$), where $d_J = \max_{j \in J} \sum_{i=1}^n a'_{ij}$.
   - Verified invariant preservation: since $f$ is non-constant and every single monomial has constant nonzero sign on $\{1, 2\}^n$ (and on $\{a, ma\}^n$ for $a \neq 0, m \ge 2$), the nonzero support $J_{\mathrm{nz}} = \{j \in J : w'_j \neq 0\}$ satisfies $2 \le |J_{\mathrm{nz}}| \le |J|$, retains full column rank as a subset of linearly independent columns, and preserves strict separation via $w'|_{J_{\mathrm{nz}}}$.
   - Verified termination in at most $r - 1$ passes ($|J|$ strictly decreases on each pruning step from $r$ down to at least $2$) at $J^*$ of size $r^* = |J^*| \in \{2, \dots, r\}$ with every coefficient $w'_j \neq 0$, hence $\deg(P') = d_{J^*} \le d(n, r) \le d(n, s)$ (resp. $d_m(n, r) \le d_m(n, s)$), rigorously yielding:
     - Theorem 1: $|w'_j| \le (r^*)^{r^*/2} 2^{(r^*-1)\deg(P')} \le r^{r/2} 2^{(r-1)\deg(P')} \le s^{s/2} 2^{(s-1)d(n, s)}$;
     - Corollary 3 ($a \in \mathbb{Z} \setminus \{0\}$): $|w'_j| \le (r^*)^{r^*/2} |ma|^{(r^*-1)\deg(P')} \le r^{r/2} |ma|^{(r-1)\deg(P')} \le s^{s/2} |ma|^{(s-1)\deg(P')}$.
   - Verified dedicated regression test `verify_zero_weight_support_pruning()` (`verify.py` lines 449–523, invoked at line 727) on the exact Pass-1 $n = 2, s = r = 3$ counterexample $P(y) = -3 + 2 y_1 + 2^{-1000} y_2^{100}$: confirms single-pass Lemma 5 yields $w' = (-45, 30, 0)$ violating $45^2 \le 432$, and one support-pruning pass onto $J^* = \{0, 1\}$ yields $w^* = (-3, 2)$ satisfying $|w^*_j| = 3 \le 2 \cdot 2^1 = 4$.
2. **Blocker 2 — Corollary 3 constant-$f$ branch and $n \ge 1$ (`PROOF.md` lines 284, 289–291):**
   - Explicitly states $n \ge 1$ in Corollary 3 (line 284) and separates constant $f$ cleanly at line 289 ($P'(y) \equiv 2 f(a,\dots,a) - 1 \in \{-1, +1\}$ of length $1 \le s$, degree $0 \le d_m(n, s)$, and integer weight $1 \le s^{s/2}|ma|^0$) before invoking Lemmas 1 and 3 on non-constant $f$ (line 291).
3. **Blocker 3 — Exact alignment between `PROOF.md` §6 (lines 297–303) and `verify.py`:**
   - `PROOF.md` line 301 accurately describes all **8** multi-scale instances (`case1`–`case8`, including `{-1, -2}^3`), reports the true exact 194-bit Cramer vertex weight ($\approx 1.88 \times 10^{58}$) for `case2_adv_cancel_n3_s4`, and documents the direct Bareiss minor-sign cross-checks (`verify.py` lines 370–374) and `verify_zero_weight_support_pruning()`.
   - `verify.py` lines 408–413 check `new_deg` and `check_weight_bound_exact` strictly over the nonzero support `nz_cols` (asserting `len(nz_cols) == r` on all 8 full-support witnesses).
   - `verify.py` line 665 tests the universal bound $d(n, 2^n - 1) < 2^{n^2 2^n}$ for `range(2, 9)` ($n = 2, \dots, 8$) in exact integer arithmetic, and lines 677–719 test multilinear interpolation for $n = 1, 2, 3, 4$, matching `PROOF.md` line 303 verbatim.

### Minor Items Verified Fixed
1. **Lemma 3 (lines 115, 117, 224):** Explicitly requires $2 \le r \le 2^n$ and asserts $M \ge 1$.
2. **Lemma 5 (line 188):** Removed unused `$d \ge 0$` and explicitly stated $n \ge 1$.
3. **Exact-length padding Remark (lines 238–240):** Covers both constant and non-constant $f$ ($r_{\mathrm{nz}} \in \{1, \dots, s\}$), handles $r_{\mathrm{nz}} = s$ explicitly via $P'' := P'$, and writes $0 \le \sum_{t \in T} y_1^t \le 2^s - 1 < 2^s$.
4. **Corollary 1 (lines 246, 252):** Cleanly separates $s = 1$ (constant, length $1$, degree $0$, weight $1$) from fixed constant $s \ge 2$ (`d(n, s) = ((s-1)n)^{(s-1)n/2 + O(1)}`).
5. **`TARGET.md` line 39:** Clarifies that simultaneous weight $s^{s/2} 2^{(s-1)\deg(P')} \le s^{s/2} 2^{(s-1)d(n,s)}$ holds for length at most $s$, and exact-length-$s$ padding multiplies weight by $2^s$ at degree $\le \max(\deg(P'), s-1)$.

---

## 2. Primary-Source Fidelity & Scope Verification (`CHARTER.md` line 15)

Verified directly against `ECCC TR13-021` (`https://eccc.weizmann.ac.il/report/2013/021/download/`):

- **Definitions (`TR13-021` §1 p. 2, §2.1 p. 4, §2.2 p. 5):** $\mathsf{PTF}_{a,b}(l(n), d(n))$ over $\{a, b\}^n$ uses $p \in \mathbb{Z}[y_1, \dots, y_n]$ (non-negative integer exponents), length = number of monomials including constant term, total degree $\le d(n)$, $f(y) = 1 \iff p(y) \ge 0$, weight = $\max_j |w_j|$, with abbreviations $\mathsf{PTF}_{1,2}(d(n)) := \mathsf{PTF}_{1,2}(\mathrm{poly}(n), d(n))$ and $\mathsf{PTF}_{1,2}(\infty) := \mathsf{PTF}_{1,2}(\mathrm{poly}(n), \infty)$. Matches `PROOF.md` line 12 verbatim.
- **Verbatim Quote (`TR13-021` §4, paper p. 11 / PDF p. 12):** Matches `PROOF.md` line 14 and `TARGET.md` lines 13 & 17 word-for-word.
- **Proposition 16 Comparison (`TR13-021` §4.2, paper pp. 13–14 / PDF pp. 14–15):** `TR13-021`'s $s=3$ coefficient bound $(3n+6)(3n+5)^{(3n+5)/2} 2^{3n+5}$ is strictly larger than Theorem 1's total-degree bound $d(n, 3) = n(3 + \sqrt{2n})(2n)^n$ for all $n \ge 1$.
- **Scope Honesty:** Theorem 1 and Corollaries 1–3 genuinely settle:
  1. Simultaneous length-to-(degree, weight) upper bounds for every length $s \ge 1$ with **zero length blowup**, generalizing Prop. 16 from $s = 3$ to all constant $s \ge 4$ ($\deg \le n^{O(n)}$, avoiding Prop. 4's $2^{O(s^2)}$ length increase).
  2. Explicit degree upper bounds for polynomial and arbitrary length: $\mathsf{PTF}_{1,2}(n^k, \infty) = \mathsf{PTF}_{1,2}(n^k, 2^{O(n^{k+1}\log n)})$, $\mathsf{PTF}_{1,2}(\mathrm{poly}(n), 2^{\mathrm{poly}(n)}) = \mathsf{PTF}_{1,2}(\infty)$, and unconditionally $\mathsf{PTF}_{1,2}(s, \infty) = \mathsf{PTF}_{1,2}(s, D_{\mathrm{univ}}(n))$ for all $n \ge 1, s \ge 1$ ($D_{\mathrm{univ}}(1) = 1$, $D_{\mathrm{univ}}(n) = 2^{n^2 2^n}$ for $n \ge 2$).
  3. Extension to all same-sign integer-ratio domains $\{a, ma\}^n$ ($a \in \mathbb{R} \setminus \{0\}$, integer $m \ge 2$).
  - Open problems ($\mathsf{PTF}_{1,2}(\mathrm{poly}(n), \mathrm{poly}(n)) \stackrel{?}{=} \mathsf{PTF}_{1,2}(\infty)$ and tightening $2^{\Omega(n^\varepsilon)}$ vs. $n^{\frac{s-1}{2}n + O(n)}$) are explicitly and honestly left open (`PROOF.md` lines 27–30).

---

## 3. Complete Line-by-Line Mathematical Verification Status

| Component | Lines (`PROOF.md`) | Pass-2 Status | Summary of Audit |
|---|---|---|---|
| **Lemma 1** (Strictness & Normalization) | 56–75 | **VERIFIED** | Perturbation $\delta = \mu / (2U)$ works without constant term / with zero weights / duplicate columns; $2 \le r \le \min(s, 2^n)$; positive diagonal scaling $D_\mu$ preserves rank and strict sign. |
| **Lemma 2** (Chirotope Sign-Separation) | 78–110 | **VERIFIED** | Checked $r=1$, $m=r$, zero rows, duplicate rows, rank-deficient minors; Gordan/hyperplane separation + minimal positive circuit + $(r+1)\times r$ column-cofactor Laplace identity transfers contradiction cleanly. |
| **Lemma 3** (Minor-Block System) | 113–154 | **VERIFIED** | $2 \le r \le 2^n \implies M \ge 1$; bijection $\pi \in S_r \implies L_{S,\pi} - L_{S,\sigma}$ has $\{-1,0,1\}$ coefficients; $\|h\|_\infty \le c = \lceil \log_2(r!) \rceil$; intra-block integer $C_q$ and inter-block tail $(r!-1)2^{-c} < 1$ preserve every minor sign (including $r=2$, ties, $C_q=0$, $q^*=m$). |
| **Lemma 4** (Pointed-Polyhedron Reduction) | 157–183 | **VERIFIED** | Pointedness in $\mathbb{R}_{\ge 0}^N$; column-wise Hadamard vertex bound $c N^{N/2}$; Laplace cofactor extreme-ray generator bound $\le N^{(N-1)/2}$ (both $N=1$ and $N \ge 2$); Carathéodory cone reduction ($k \le N$) gives $z' \in \mathcal{P} \cap \mathbb{Z}_{\ge 0}^N$ with $z'_t \le (c + \sqrt{N}) N^{N/2}$. |
| **Lemma 5** (Full-Rank Vertex Weight Bound) | 186–202 | **VERIFIED** | $n \ge 1, r \ge 1$; full column rank implies $Q$ pointed; Cramer + column-wise Hadamard gives $\varepsilon_x (A' w')_x \ge |\det A'_S| \ge 1$ and $|w'_j| \le r^{r/2} B^{r-1}$. |
| **Theorem 1** (Main Bound) | 207–233 | **VERIFIED** | Both constant (Part 1) and non-constant (Part 2) cases airtight; non-negative exponents; distinct monomials; iterative zero-weight column pruning ($\le r-1$ steps) tightly couples weight bound to $\deg(P')$: $|w'_j| \le (r^*)^{r^*/2} 2^{(r^*-1)\deg(P')} \le r^{r/2} 2^{(r-1)\deg(P')} \le s^{s/2} 2^{(s-1)d(n,s)}$. |
| **Remark** (Exact Length $s$ Padding) | 236–240 | **VERIFIED** | Handles constant/non-constant $f$ and $r_{\mathrm{nz}} = s$ cleanly; $P'' = 2^s P' + \sum_{t \in T} y_1^t$ preserves strict sign with exact length $s$, degree $\le \max(\deg(P'), s-1)$, weight $\le 2^s \max_j |w'_j|$. |
| **Corollary 1** (Constant Length $s \ge 1$) | 244–253 | **VERIFIED** | Separates $s=1$ from $s \ge 2$; sharpens `TR13-021` Prop. 16 at $s=3$ for all $n \ge 1$; resolves all constant $s \ge 4$ with zero length blowup. |
| **Corollary 2** (Poly & Universal Bounds) | 256–279 | **VERIFIED** | Parts (1)–(3) all exact; $n=1$ explicit, $s \ge 2^n$ multilinear interpolation, $2 \le s \le 2^n-1$ algebraic bound $\log_2 d(n, 2^n - 1) < n^2 2^n$ verified for all $n \ge 2$. |
| **Corollary 3** (Domains $\{a, ma\}^n$) | 282–292 | **VERIFIED** | Handles constant and non-constant $f$, $n \ge 1$, real $a \in \mathbb{R}\setminus\{0\}$ (including $a < 0$, $0 < |a| < 1$, parity flips in $\sum_i a'_{ij}$), integer $m \ge 2$ ($c_m = \lceil \log_m(r!) \rceil \ge 1$), and iterative zero-weight column pruning for integer $a \in \mathbb{Z} \setminus \{0\}$. |

---

## 4. Mechanical Verification, AST Purity & Folder Hygiene (Pass 2)

- **Execution:** `.venv/bin/python -W error -u targets/hansen-tr13-021-ptf-degree/verify.py` exits `0` and prints `PASS`.
- **AST Purity (independently audited on all 836 lines):**
  - Imports: `itertools`, `math`, `fractions.Fraction` (pure Python stdlib only).
  - `float` constants/calls: `0`. `complex` constants/calls: `0`. `ast.Div`: `0`. Negative `ast.Pow`: `0`. Floating-point `math.*` calls: `0`.
- **Independent Cross-Checks:**
  - Verified all 8 multi-scale cases (`case1`–`case8`), `verify_zero_weight_support_pruning()` (Pass-1 counterexample + pruned pass), exact Bareiss determinant cross-checks on `A_prm` (for all $n = 3$ cases inside `verify.py` and additionally verified by auditor on `case6` $n=4, s=4$ across all $1{,}820$ minors), Lemma 4 fractional-vertex reduction, Prop. 16 sharpening ($n=1..30$), universal bound ($n=2..8$), and multilinear interpolation ($n=1..4$).
- **Folder Hygiene:** Top-level `targets/hansen-tr13-021-ptf-degree/` contains only `AUDIT.md`, `PROOF.md`, `TARGET.md`, `verify.py`, and `notes/` (zero stray PDFs, TeX files, or cache directories; `notes/` was never inspected).

---

## 5. Final Verdict

**PASS** — `targets/hansen-tr13-021-ptf-degree` clears blind adversarial Gate 4 audit and is ready for Gate 1 independent verification, Gate 3 final novelty check, and coordinator review.

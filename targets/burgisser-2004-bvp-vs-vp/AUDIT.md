# Adversarial Blind Audit Report (Gate 4): `targets/burgisser-2004-bvp-vs-vp`

- **Auditor:** `audit-90` (Pro, strictly blind — read only `CHARTER.md`, `TARGET.md`, `COUNTEREXAMPLE.md`, `verify.py`, and cached primary arXiv sources `arXiv:2305.09973v1` and `arXiv:2510.13049v1`; zero access to `notes/*` or prior transcripts)
- **Pass-1 Timestamp (UTC):** `2026-12-08T19:20:02Z` — **FAIL** (Blocker 1 in Case 3 Subcase 3.1 + cascading gap in Subcase 3.4)
- **Pass-2 Timestamp (UTC):** `2026-12-08T19:28:46Z` — **PASS**
- **Target Claim:** Disproof of $\overline{\mathsf{VBP}_{[2]}} = \mathsf{VBP}_{[2]}$ over $\mathbb{C}$ and every field $\mathbb{F}$ with $\operatorname{char}(\mathbb{F}) \notin \{2, 3\}$
- **Final Verdict:** **PASS**

---

## Pass-2 Re-Audit Verdict (`2026-12-08T19:28:46Z`) — **PASS**

All blocking and secondary issues identified in Pass-1 have been cleanly resolved and independently verified by hand, by independent SymPy exact computation, and by executing `verify.py` under `.venv/bin/python -B -W error -u`:

1. **Blocker 1 RESOLVED (`COUNTEREXAMPLE.md` lines 214–227 & `verify.py` Suite 4 lines 512–555):**
   - The false rank-$\le 2$ claim for Subcase 3.1 ($b'_{21} = c'_{21} = 0$) has been replaced by a complete, exhaustive elimination over **every** field $\mathbb{F}$:
     - From $(\S)$ (1) and (4), $b'_{11} c'_{11} + b'_{22} c'_{22} = 0$ and $(b'_{11} c'_{11})(b'_{22} c'_{22}) = 0$, giving $(b'_{11} c'_{11})^2 = 0 \implies b'_{11} c'_{11} = b'_{22} c'_{22} = 0$.
     - $b'_{22} = c'_{22} = 0 \implies$ Rows 2 and 4 vanish $\implies \operatorname{rank}(A) \le 2 < 3$. Otherwise, by $1 \leftrightarrow 2$ block swap, WLOG $b'_{22} \neq 0, c'_{22} = 0$.
     - $b'_{11} = c'_{11} = 0 \implies$ Columns 1 and 3 vanish $\implies \operatorname{rank}(A) \le 2 < 3$. Since $b'_{11} c'_{11} = 0$, exactly two rank-$3$ families remain:
       - **Family 3.1a ($b'_{11} = 0,\; c'_{11} \neq 0,\; b'_{22} \neq 0,\; c'_{22} = 0$):** Independently verified by hand and SymPy that $\operatorname{adj}(A + Y)|_{y_2 = 0} = -(y_1^2 - (b'_{22} c'_{12} + b'_{12} c'_{11}) y_1 + b'_{22} c'_{11}) E_{34}$ identically, yielding $[y_1^0 y_2^0]\operatorname{adj}(A+Y) - (b'_{22} c'_{11})[y_1^2 y_2^0]\operatorname{adj}(A+Y) = 0$ and hence $1 - (b'_{22} c'_{11}) \cdot 0 = 0$ via $X \mapsto \operatorname{tr}(-C X B)$, contradiction over every field $\mathbb{F}$.
       - **Family 3.1b ($c'_{11} = 0,\; b'_{11} \neq 0,\; b'_{22} \neq 0,\; c'_{22} = 0$):** Independently verified by hand and SymPy that $\operatorname{adj}(A + Y)|_{y_1 = 0} = (y_2 - b'_{11} c'_{12})(-y_2 E_{12} + b'_{22} E_{14})$ identically, yielding $[y_1^0 y_2^0]\operatorname{adj} + \alpha[y_1^0 y_2^1]\operatorname{adj} + \alpha^2[y_1^0 y_2^2]\operatorname{adj} = 0$ ($\alpha := b'_{11} c'_{12}$, valid even if $\alpha = 0$) and hence $1 + 0 + 0 = 0$ via $X \mapsto \operatorname{tr}(-C X B)$, contradiction over every field $\mathbb{F}$.
   - **Cascading premise restored (`COUNTEREXAMPLE.md` line 278):** With Subcases 3.1, 3.2, and 3.3 all validly eliminated, Subcase 3.4's premise that all three $4 \times 4$ principal block pairs belong to Type 3.4 is now airtight.
   - **Mechanical verification added (`verify.py` lines 512–555):** Both Family 3.1a and Family 3.1b (determinant, exact slice formula, and exact linear dependence) are now verified identically in $\mathbb{Z}[\dots]$.

2. **All 5 Pass-1 Secondary Items RESOLVED:**
   - **`verify.py` Suite 4 (`lines 584–593, 639–648`):** All 8 individual monomial coefficients of $\operatorname{tr}(H) - 1$ before elimination are now explicitly asserted in both Generic and Edge gauges of Subcase 3.2, certifying triangular uniqueness of `elim_g` and `elim_e` with zero divisions.
   - **`verify.py` Suite 5 (`lines 740–759`):** Verbatim assertions for `tr00`, `tr11`, and the cleared-denominator Branch B equation (`COUNTEREXAMPLE.md` line 308) are now included and verified.
   - **Line-reference drift fixed:** `COUNTEREXAMPLE.md` line 15 and `verify.py` line 5 now accurately cite `TARGET.md` line 19.
   - **Subcase 3.2 heading fixed (`COUNTEREXAMPLE.md` line 229):** Updated to `uses \operatorname{char}(\mathbb{F}) \notin \{2, 3\}`.
   - **Remark qualified (`COUNTEREXAMPLE.md` line 95):** Now explicitly specifies infinite fields ($\mathbb{C}, \mathbb{R}$) and exact-rank-$k$ padding via $\begin{pmatrix} 1 & x_i \\ 0 & 1 \end{pmatrix}$.

3. **Pass-2 Execution, AST Purity & Repo Hygiene — PASS:**
   - Command: `.venv/bin/python -B -W error -u targets/burgisser-2004-bvp-vs-vp/verify.py` -> exit code `0`, `ALL SUITES PASSED (PASS).` (all 7 suites, `Suite 0` through `Suite 6`).
   - External AST Purity Audit: imports strictly `['ast', 'itertools', 'pathlib', 'sys']`; **0** `float`/`complex` literals, **0** `ast.Div` / `AugAssign(Div)`, **0** negative `ast.Pow`, **0** calls to `float`, `complex`, `truediv`, `pow`, `eval`, `exec`, or `__import__`.
   - Stray files check: **0** `.pdf`, `.tex`, or `__pycache__` files under `targets/burgisser-2004-bvp-vs-vp/`.

4. **Cosmetic Non-Blocking Observations (zero mathematical impact):**
   - `COUNTEREXAMPLE.md` line 51 mentions *"the explicit $6 \times 6$ integer matrix $M_{\mathbb{F}_3}$ in Section 5.2"*; $M_{\mathbb{F}_3}$ appears in Section **5.3** (Subcase 3.2, line 271).
   - `verify.py` line 748 comment refers to `COUNTEREXAMPLE.md line 296` (now line 308 after inserting Subcase 3.1).

---

## Complete Checklist Verification Record (Pass-1 + Pass-2)

### 1. Exact Definition & Scope Fidelity (`CHARTER.md` line 15) — **PASS**

Verified verbatim against cached primary arXiv sources:
- **Dutta & Lysikov (`arXiv:2510.13049v1`, `online.tex`):**
  - Lines 2037–2041 define $\mathsf{VBP}_{[k]} := \{ (f_n)_n \mid f_n = \det(A_0 + \sum_{i=1}^n A_i x_i),\; A_i \in \mathbb{C}^{\operatorname{poly}(n)\times\operatorname{poly}(n)},\; \operatorname{rank}(A_i) = k \}$ with explicit context *"for each $1 \le i \le n$, the rank of $A_i$ is $k$"* ($A_0$ unconstrained).
  - Lines 2149–2151 pose the verbatim `\begin{question}`: *"Is $\overline{\mathsf{VBP}_{[2]}} = \mathsf{VBP}_{[2]}$?"*
  - Section 3 (`online.tex` lines 790–805, `thm:equivalent-definitions` lines 1275–1289) establishes equivalence of Euclidean closure, Zariski closure, $\mathbb{C}[\varepsilon^{\pm 1}]$-parameterization, and $\mathbb{C}((\varepsilon))$-approximation.
- **Chatterjee, Ghosh, Gurjar & Raj (`arXiv:2305.09973v1`, CCC 2023 / *Comput. Complex.* 36(1) 2026):**
  - `Introduction.tex` line 35 & Theorem 1 (lines 58–61) define the class via $\det(A_0 + \sum_{i=1}^n A_i x_i)$ with $\operatorname{rank}(A_i) = 1$ for $1 \le i \le n$ (and separately state the $A_0 = 0$ homogeneous case), over $\mathbb{F}(\varepsilon)$.
  - `Introduction.tex` lines 214–215 explicitly pose the closure question for symbolic determinants under rank-$2$ (or higher) restriction.
- **Fidelity of Theorem 1:**
  - Upper bound constructs **exact rank-$2$** variable matrices $A_i(\varepsilon) \in \mathbb{Z}[\varepsilon, \varepsilon^{-1}]^{m \times m}$ (factoring over $\mathbb{Z}[\varepsilon, \varepsilon^{-1}]$ as $m \times 2$ times $2 \times m$, with exact rank $2$ for every $\varepsilon \in \mathbb{F}^\times$ over every field $\mathbb{F}$) for both the affine family $(f_n)_{n \ge 3}$ (size $2n \times 2n$, degree $2n-1$) and the homogeneous $A_0 = 0$ family $(F^{\mathrm{hom}}_n)_{n \ge 6}$ (size $(2n-6)\times(2n-6)$, degree $2n-6$).
  - Lower bound rules out $\operatorname{rank}(B_i) \le 2$ (stronger than $= 2$) for **arbitrary** matrix size $m \times m$ (stronger than $\operatorname{poly}(n)$) and arbitrary $B_0$ (singular $B_0$ ruled out by $\det(B_0) = f(0) = 1$). Specialization from $f_n$ ($x_4 = \dots = x_n = 0$) and $F^{\mathrm{hom}}_n$ ($z_1 = z_2 = z_3 = 1$, $x_7 = \dots = x_n = 1$) preserves $\operatorname{rank}(B_i) \le 2$ for $i \in \{1,2,3\}$; scalar multiples absorb into row $1$; field extensions $\overline{\mathbb{F}} \supseteq \mathbb{F}$ are covered since the theorem holds for every field of characteristic $\notin \{2, 3\}$.

### 2. Upper-Bound Degeneration (Section 3) — **PASS**

Independently verified by hand (row operation $\text{Row } 5 \leftarrow \text{Row } 5 + \text{Row } 3$ + Laplace expansion along Row 3) and via SymPy:
- $\det(I_6 + M_{\mathrm{eo}}(\varepsilon) X_{\mathrm{eo}}) = 1 + x_1^2 x_2^2 x_3 + x_1^2 x_2 x_3^2 + x_1 x_2^2 x_3^2 + \varepsilon(x_1 x_3 + x_2 x_3 - x_1 x_2) - \varepsilon^2(x_1^2 x_2 x_3 + x_1 x_2^2 x_3)$ holds identically in $\mathbb{Z}[\varepsilon, x_1, x_2, x_3]$ with zero negative powers of $\varepsilon$.
- $\det(Z_{\mathrm{eo}} + M_{\mathrm{eo}}(\varepsilon) X_{\mathrm{eo}}) \in \mathbb{Z}[\varepsilon][x_1, x_2, x_3, z_1, z_2, z_3]$ has zero negative powers of $\varepsilon$ and evaluates at $\varepsilon = 0$ to $F^{\mathrm{hom}}$.
- $2 \times 2$ minors of $A_1(\varepsilon), A_2(\varepsilon), A_3(\varepsilon)$ are $-\varepsilon^2, 1, 1$ (all nonzero over $\mathbb{F}(\varepsilon)$ and for every $\varepsilon \in \mathbb{F}^\times$ in every characteristic), with only $2$ nonzero columns each, so $\operatorname{rank}(A_i(\varepsilon)) = 2$ identically.
- Direct-sum extension blocks $\begin{pmatrix} 1 & x_i \\ -x_i & 1 \end{pmatrix}$ and $\operatorname{diag}(x_i, x_i)$ have exact $x_i$-rank $2$ and determinants $1 + x_i^2$ and $x_i^2$.

### 3. Lower-Bound Proof (Sections 4–5) — **PASS**

Every lemma and case independently verified by hand and SymPy:
- **Lemma 2 (Weinstein–Aronszajn size collapse, lines 87–93):** $g(0) = 1 \implies \det(B_0) = 1 \implies B_0 \in \mathrm{GL}_m(\mathbb{F})$; rank-$\le k$ factorization $B_i = U_i V_i^T$ covers ranks $0, \dots, k$ via zero-column padding; Sylvester's identity holds over any commutative ring for all $m \ge 1$.
- **Reciprocal identity $(\star)$ (lines 97–98) & Lemma 3 (lines 104–126):** Nilpotent diagonal blocks $M_{ii} \sim 0$ or $J$ over **any** field $\mathbb{F}$; Schur complement identities $\operatorname{tr}(H) = 1$, $\det(H) = y_1^2 y_2^2(y_1 + y_2)$; rank-$3$ rigidity $\operatorname{rank}(M_{\{i,j\}}) = 3$.
- **Diagonal-block exhaustion (lines 132–136):** $(0,0,0)$, $(0,0,J)$, $(J,0,J)$, $(J,J,J)$ exhaustive up to $(\mathrm{GL}_2)^3$-conjugation and $S_3$-permutation.
- **Section 5.1 — Case 0 & Case 1 (lines 140–181):** Normal form $A = \begin{pmatrix} 0 & I_2 \\ J & 0 \end{pmatrix}$, exact $\operatorname{adj}(A + Y)$ and $H_{\le 3}$; Subcase 0 works over every field $\mathbb{F}$; Subcase 1 works for all $\operatorname{char}(\mathbb{F}) \neq 2$.
- **Section 5.2 — Case 2 ($(J, 0, J)$, lines 185–204):** General $\det(A+Y)$ identity, rank-pair exhaustion $\{(2,1), (1,2), (1,1)\}$, and elimination of Subcases 2a, 2b, 2c verified over **every** field $\mathbb{F}$.
- **Section 5.3 — Case 3 ($(J, J, J)$, lines 208–320):**
  - System $(\S)$ and $\operatorname{Stab}_{\mathrm{GL}_2}(J)$ invariants verified.
  - **Subcase 3.1 (lines 214–227):** Complete elimination of all $b'_{21} = c'_{21} = 0$ matrices (rank-$\le 2$ degenerate cases + Family 3.1a + Family 3.1b) verified over **every** field $\mathbb{F}$.
  - **Subcase 3.2 (lines 229–272):** Triangular uniqueness of both Edge and Generic $\operatorname{tr}(H) = 1$ solutions, all $\det(H)$ equations, all 3 Generic branches culminating in $3 b_6 = 0$, and the sharp integer matrix $M_{\mathbb{F}_3}$ ($\det(M_{\mathbb{F}_3} + Y_6) = 3 + y_1 + y_2 + y_3 + y_1^2 y_2^2 y_3^2$ over $\mathbb{Z}$) verified for all $\operatorname{char}(\mathbb{F}) \notin \{2, 3\}$.
  - **Subcase 3.3 (lines 274–275):** Block swap $1 \leftrightarrow 2$ reduces identically to Subcase 3.2.
  - **Subcase 3.4 (lines 277–319):** Validly inherits Type 3.4 on all three pairs by $S_3$ symmetry; Type 3.4 parameterization, canonical coordinates, all 4 $\operatorname{tr}(H) - 1$ equations, Branch A, Branch B, cleared-denominator $[y_1^3 y_2^3]\det(H)$ and $[y_1^2 y_2^2]\det(H)$, and exact characteristic-$5$ elimination ($P_4 - P_2(q_1 - q_2)^2 = -5 q_1^2 q_2^2$, and in $\operatorname{char}(\mathbb{F}) = 5$, $P_2 = (q_1 + q_2)^2 = 0 \implies q_1 + q_2 = 0$ contradicting Branch B) all verified for every $\operatorname{char}(\mathbb{F}) \neq 2$.

---

## Pass-1 History (Archived for Traceability)

In Pass-1 (`2026-12-08T19:20:02Z`), `audit-90` issued **FAIL** due to Blocker 1: the original `COUNTEREXAMPLE.md` lines 214–215 falsely claimed that $b'_{21} = c'_{21} = 0$ makes Rows 2 and 4 of $A$ identically zero ($\operatorname{rank}(A) \le 2$), missing the two genuine rank-$3$ families (e.g., $B' = \operatorname{diag}(0, 1), C' = E_{11}$ and $B' = I_2, C' = E_{12}$), which left Subcase 3.4's premise unproved and was untested in `verify.py` Suite 4. Pass-1 also flagged 5 secondary tightening items. All 1 blocker + 5 secondary items were fixed and independently verified in Pass-2 above.

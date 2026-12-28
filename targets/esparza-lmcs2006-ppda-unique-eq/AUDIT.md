# Independent Blind Audit: `esparza-lmcs2006-ppda-unique-eq`

- **Auditor:** `audit-1`
- **Date:** 2026-12-27
- **Target files audited (blind; `notes/` not read):**
  - [TARGET.md](file:///Users/kolin/Documents/open-math/targets/esparza-lmcs2006-ppda-unique-eq/TARGET.md)
  - [PROOF.md](file:///Users/kolin/Documents/open-math/targets/esparza-lmcs2006-ppda-unique-eq/PROOF.md)
  - [verify.py](file:///Users/kolin/Documents/open-math/targets/esparza-lmcs2006-ppda-unique-eq/verify.py)
- **Primary source verified directly:**
  - Javier Esparza, Antonín Kučera, and Richard Mayr, *Model Checking Probabilistic Pushdown Automata*, *Logical Methods in Computer Science* **2**(1:2), 2006, pp. 1–31 (`doi:10.2168/LMCS-2(1:2)2006`), VoR PDF downloaded from `https://lmcs.episciences.org/2256/pdf` (`404,910` bytes, `31` pp., SHA-256 `810a1a5f868de049b74091354a6af5e3f420f5d6ffe49b9d7eb6408cb30fb793` — matches `TARGET.md`). Verified pp. 1, 7–13, and 31 verbatim (including the open question on p. 9, Theorem 3.5 on pp. 9–10, Example 3.6 on p. 11, Theorems 3.7–3.8 on pp. 11–12, and `CC BY-ND 2.0` license on p. 31).

---

## Verdict: **FAIL / GAP** (Theorem A, Theorem C, Theorem B(1)/B(2)(i), and `verify.py` are mathematically sound, but Theorem B(2)(ii) has a concrete counterexample and an incorrect algebraic-geometry hypothesis that must be repaired before `PASS`)

The two novel results (**Theorem A** and **Theorem C**), the core argument of **Theorem B(1)** (prior art `[EY12]` Theorem 18) and **Theorem B(2)(i)**, the explicit $\Delta_0$ non-monotone system $g_1 = g_3 = 0$, and the pure-integer verifier `verify.py` are **completely sound**. However, the general ideal-saturation claim in **Theorem B(2)(ii)** is **false as stated** (with an explicit 1-variable pBPA counterexample), and there are three minor precision nits in Theorem B.

---

## Blocking Defect

### Defect 1 (False Ideal-Saturation Statement in Theorem B(2)(ii) — Explicit Counterexample + Wrong Algebraic-Geometry Hypothesis)
- **Locations:** [PROOF.md](file:///Users/kolin/Documents/open-math/targets/esparza-lmcs2006-ppda-unique-eq/PROOF.md#L109), [PROOF.md](file:///Users/kolin/Documents/open-math/targets/esparza-lmcs2006-ppda-unique-eq/PROOF.md#L130), and [TARGET.md](file:///Users/kolin/Documents/open-math/targets/esparza-lmcs2006-ppda-unique-eq/TARGET.md#L37).
- **Text in `PROOF.md` L109:**
  > *"Ideal saturation $J := \langle P(x) - x \rangle : \prod_{(p,X)\text{ touching }S} (1 - R_{pX}(x))^\infty$ over the clean variables removes all boundary fixed points **in $\mathcal{D}$** whenever the boundary locus is isolated from $x^*$..."*
- **Two concrete errors:**
  1. **Missing $R_{pX}(x^*) < 1$ filter (and unbound $S$) — explicit counterexample wiping out $x^*$:**
     In line 109, $S$ is not quantified over nonlinear SCCs, and more critically the product does **not** restrict to rows satisfying $R_{pX}(x^*) < 1$ (unlike Theorem B(2)(i), which correctly restricts to rows with $R_{pX}(x^*) < 1$).
     **Counterexample:** Consider the 1-state, 1-symbol critical pBPA $X \xrightarrow{1/2} XX \mid \frac{1}{2}\varepsilon$ (with $\mathcal{C}_1 = \Gamma^*, \mathcal{C}_2 = \emptyset$). Its unique clean variable $x = \langle X, \varepsilon \rangle$ satisfies $x = \frac{1}{2} x^2 + \frac{1}{2}$ with least (and unique) fixed point $x^* = 1 > 0$. There are no $0$-variables, so $S = \{x\}$ is a clean nonlinear SCC, and $R_X(x) = x$. Saturating $\langle \frac{1}{2}x^2 - x + \frac{1}{2} \rangle = \langle (x - 1)^2 \rangle$ by $(1 - x)^\infty$ yields the unit ideal $J = \langle 1 \rangle$, which **removes $x^* = 1$ itself** and has no solutions at all! (The same failure occurs in any multi-SCC pPDA containing a clean critical nonlinear SCC with $R_{pX}(x^*) = 1$.)
  2. **Incorrect algebraic-geometry condition ("whenever the boundary locus is isolated from $x^*$":)**
     Even after restricting the saturating polynomial to $h(x) := \prod_{(p,X)\text{ touching a nonlinear SCC with } R_{pX}(x^*) < 1} (1 - R_{pX}(x))$ (so $h(x^*) \neq 0$), the zero set $V_{\mathbb{C}}(I : h^\infty)$ equals the Zariski closure $\overline{V_{\mathbb{C}}(I) \setminus V_{\mathbb{C}}(h)}$. Thus a boundary fixed point $y \in V(I) \cap \mathcal{D} \cap V(h)$ is eliminated by saturation **iff** $y \notin \overline{V_{\mathbb{C}}(I) \setminus V_{\mathbb{C}}(h)}$ (equivalently, every irreducible component of $V_{\mathbb{C}}(P(x) - x)$ containing $y$ lies inside $V_{\mathbb{C}}(h)$ — for example, when $V_{\mathbb{C}}(P(x) - x)$ is $0$-dimensional / finite, or every boundary fixed point $y \in \mathcal{D} \setminus \{x^*\}$ is isolated in $V_{\mathbb{C}}(P(x) - x)$), **not** merely when the boundary locus is isolated from $x^*$.
     *(Illustration in $\mathbb{Q}[x, y]$: for $I = \langle (x - 1/2)(x + y - 2),\; (y - 1/2)(x + y - 2) \rangle$ and $h = (1 - x)(1 - y)$, the boundary point $(1, 1) \in V(I) \cap [0,1]^2 \cap V(h)$ is isolated from $x^* = (1/2, 1/2)$, yet $I : h^\infty = I$ does not remove $(1, 1)$ because the component $x + y = 2$ is not contained in $V(h)$.)*
- **Required fix:** Restrict the product in $J$ to rows $(p, X)$ touching a nonlinear SCC with $R_{pX}(x^*) < 1$ (so $h(x^*) \neq 0$), and replace *"whenever the boundary locus is isolated from $x^*$*" with the exact algebraic condition (e.g., *"whenever every irreducible component of $V_{\mathbb{C}}(P(x) - x)$ meeting $V(h) \cap \mathcal{D}$ is contained in $V(h)$, in particular whenever $V_{\mathbb{C}}(P(x) - x)$ is $0$-dimensional"*), updating both `PROOF.md` and `TARGET.md`.

---

## Minor Precision Nits (Recommended to Tighten Together)

1. **Theorem B(1) upper-SCC variables in row $(p_0, X_0)$ ([PROOF.md](file:///Users/kolin/Documents/open-math/targets/esparza-lmcs2006-ppda-unique-eq/PROOF.md#L121-L122)):** Line 121 justifies $P_i(z) \ge z_i$ for $i \in S$ and $P_j(z) = z_j$ for $j \notin S$ in lower SCCs, then deduces $R_{p_0 X_0}(z) \le R_{p_0 X_0}(P(z))$ on line 122. If row $(p_0, X_0)$ also contains a clean variable $j \notin S$ belonging to an SCC strictly *above* $S$, we do not have $P_j(z) = z_j$ a priori, but we still have $P_j(z) \ge P_j(x^*) = x_j^* = z_j$ by monotonicity of $P$ (since $z \ge x^*$ componentwise); also for eliminated $0$-variables $k$, $P_k(\tilde{z}) = 0 = \tilde{z}_k$. Stating $P_j(z) \ge P_j(x^*) = z_j$ for all $j \notin S$ by monotonicity closes this minor gap completely.
2. **Theorem B(1) trivial $|S| = 1, A = [0]$ subcase ([PROOF.md](file:///Users/kolin/Documents/open-math/targets/esparza-lmcs2006-ppda-unique-eq/PROOF.md#L116)):** Note that if $|S| = 1$ and $A = [0]$, then $d|_S = A d|_S = 0$ immediately contradicts $d|_S > 0$ (avoiding applying Perron–Frobenius irreducibility to a $1 \times 1$ zero matrix).
3. **Theorem B(2)(i) citation ([PROOF.md](file:///Users/kolin/Documents/open-math/targets/esparza-lmcs2006-ppda-unique-eq/PROOF.md#L107)):** For computability of $q_{pX} \in (0, 1 - R_{pX}(x^*))$, cite **Theorem 3.7** (p. 11, which decides $E_1 < E_2$ for arbitrary sum/product expressions over `Const`, hence decides $R_{pX}(x^*) < 1 - 2^{-k}$ via binary search) rather than Theorem 3.8 (whose Fig. 2 approximates $[pX\bullet] + \sum_{q\varepsilon \in \mathcal{C}_2}[pXq]$, which only equals $R_{pX}(x^*)$ when $Q \times \{\varepsilon\} \subseteq \mathcal{C}_2$).
4. **Cosmetic `verify.py` line-number offsets ([TARGET.md](file:///Users/kolin/Documents/open-math/targets/esparza-lmcs2006-ppda-unique-eq/TARGET.md#L57-L58) and [PROOF.md](file:///Users/kolin/Documents/open-math/targets/esparza-lmcs2006-ppda-unique-eq/PROOF.md#L151)):** In `verify.py`, `(float, complex)` is at `L31` (not `L33`), `"open"` attr check at `L38` (not `L40`), `"open"` func-id check at `L41` (not `L43`), and `open_calls` at `L23, L42–L43` (not `L44–L45`).

---

## Detailed Verification of Sound Components

### 1. Primary Source Statement Fidelity (`lmcs2256.pdf`)
- Verbatim open question from §3, p. 9 matches `lmcs2256.pdf` p. 9 word-for-word.
- Theorem 3.5 equations (pp. 9–10), Example 3.6 (p. 11), Theorem 3.7 (p. 11), and license (`CC BY-ND 2.0`, p. 31) all verified directly.
- `[EY12]` Theorem 18 prior-art credit for Theorem B(1) is transparently documented in both `TARGET.md` and `PROOF.md`.

### 2. Mathematical Verification of Theorem A (Novel — **PASS**)
- **Step 1:** All 4 polynomial identities among $g_1, g_2, g_3, p(y), q(x)$ verified by hand and `verify.py`; $\mathbb{Q}$-irreducibility and strict monotonicity of $p(y)$ ($3p'(y) = (3y+1)^2 + 5 \ge 5$) verified; $I = I_{\mathbb{Q}}(x^*, y^*) = \langle g_1, g_3 \rangle = \langle g_1, g_2, g_3 \rangle$ maximal of degree $3$; $\{g_1, g_2, g_3\}$ is a $\mathbb{Q}$-basis of $I_{\le 2}$; $1, x^*, y^*$ are $\mathbb{Q}$-linearly independent.
- **Step 2:** Degenerate cases ($Q_1 \equiv x$ or $Q_2 \equiv y$) handled rigorously via Implicit Function Theorem ($\nabla f(x^*, y^*) \neq (0, 0)$ since $f \in I_{\le 2} \setminus \{0\}$ cannot be constant and its $\mathbb{Q}$-linear critical locus cannot contain $(x^*, y^*)$). All 6 nonnegative cone inequalities for $Q_1, Q_2$ verified by exact coefficient matching; non-proportionality of $(c_1, c_2, t)$ and $(d_1, d_2, s)$ and exact degree $2$ verified in all subcases.
- **Step 3:** $\mathbb{Q}$-irreducibility + non-proportionality implies coprimality in $\mathbb{C}[x, y]$; absence of common roots at infinity $[x:y:0] \in \mathbb{P}^2_{\mathbb{C}}$ verified ($r \ge 3/2$ vs. $r \le 1/2$); Bézout's theorem ($2 \cdot 2 = 4$) + Galois transitivity ($3m \le 4 \implies m = 1$) gives a unique fourth distinct real zero $(u, v) \in \mathbb{R}^2 \setminus V_{\mathbb{C}}(I)$.
- **Step 4:** All boundary cases ($t=s=0 \implies (1,1)$; $t=0<s \implies [3/8, 1) \times [1/4, 1)$; $s=0<t \implies [1/9, 1) \times [7/27, 1) \subset [1/4, 1)$) and main cases ($g_1, g_2$ opposite signs impossible; Case A $g_1, g_2 > 0$; Subcase D1 $g_2 \le g_1 < 0$; Subcase D2 $g_1 \le g_2 < 0$) verified line by line, including every SoS/ellipse identity and boundary corner.
- **Part (2) (4-variable lift):** Nonnegativity of $Q_{x_\bullet}, Q_{y_\bullet}$ + $x^*, y^* > 0$ forces $Q_{x_\bullet}(x, y, 0, 0) \equiv Q_{y_\bullet}(x, y, 0, 0) \equiv 0$, reducing cleanly to Part (1).

### 3. Mathematical Verification of Theorem B(1), B(2)(i), and $\Delta_0$ System (**PASS** modulo minor nits)
- **Theorem B(1):** Strong connectivity propagation of $d|_S > 0$, linear-SCC contradiction via Perron–Frobenius, convexity + row-substochasticity propagation of $R_{pX}(z) = 1$, and strict convexity contradiction for $s_{\max} > 1$ all verified (modulo minor nits #1–2).
- **Theorem B(2)(i):** Unconditional unique solution in $[0, 1]^{|\mathcal{V}'| + m}$ after mandatory $0$-variable pre-elimination (with Example 3.6 regression witness at $x = 2/3, q_I = 1/4$) verified (modulo minor nit #3).
- **Explicit $\Delta_0$ non-monotone system:** $g_1 = g_3 = 0 \iff x = (2y^2+1)/3 \land p(y) = 0$ indeed has $(x^*, y^*)$ as its unique real solution in $\mathbb{R}^2$.

### 4. Mathematical Verification of Theorem C (Novel — **PASS**)
- 5-variable monotone quadratic system over $\mathbb{Q}_{\ge 0}$ verified: exact expansion $100(q(y) - y) = (-22 + 20y + y^2)p(y)$, $q(0) = 22/100 > 0$, $q(1) = 97/100 < 1$, and strict convexity $100q''(y) = 34 + 252y^2 + 20y^3 \ge 34 > 0$ on $[0, 1]$ prove uniqueness of $(y^*, y^{*2}, y^{*4}, y^{*5}, x^*)$ in $[0, 1]^5$.
- Scope remark for $\alpha = 1/\sqrt{2}$ verified ($q(\alpha) = \alpha \implies c_{2k} = 0, \sum c_{2k+1} 2^{-k} = 1 \implies q(1) \ge 1$).

### 5. Verification Script Audit (`verify.py` — **PASS**)
- **Command run:** `.venv/bin/python -B -W error -u targets/esparza-lmcs2006-ppda-unique-eq/verify.py`
- **Exit code:** `0`
- **Raw output:**
  ```text
  AST_SELF_AUDIT=PASS nodes=2763 | EXAMPLE_3_6_OK bullet_inf_sols_tested=6 b2_reg=True | THM_A_OK id_checks=81 ell_checks=121 sub_checks=36 corners=(0,0),(3/8,1/4),(1/9,7/27) | THM_C_OK q_checks=9 qy_1=97/100 | ALL_CHECKS_PASSED
  ```
- Strict pure-integer verifier (`ast`, `sys` only; `Add`/`Sub`/`Mult` only; zero floats/divisions). Polynomial grids exceed total degrees in every check, proving the polynomial identities formally over $\mathbb{Z}$.


---

# Independent Blind Re-Audit (R2): `esparza-lmcs2006-ppda-unique-eq`

- **R2 Auditor:** `@audit-1` (blind Pro re-audit; `targets/esparza-lmcs2006-ppda-unique-eq/notes/` NOT read)
- **Date (UTC):** `2026-12-28T04:03:00Z`
- **Verdict:** **PASS**
- **Label:** `written proof, internally audited`
- **Verification command:** `.venv/bin/python -B -W error -u targets/esparza-lmcs2006-ppda-unique-eq/verify.py`
  - **Exit code:** `0`
  - **Raw stdout:**
    ```text
    AST_SELF_AUDIT=PASS nodes=2763 | EXAMPLE_3_6_OK bullet_inf_sols_tested=6 b2_reg=True | THM_A_OK id_checks=81 ell_checks=121 sub_checks=36 corners=(0,0),(3/8,1/4),(1/9,7/27) | THM_C_OK q_checks=9 qy_1=97/100 | ALL_CHECKS_PASSED
    ```

## R2 Resolution Verification

All R1 items were verified cleanly resolved with zero regressions:

1. **R1 Blocking Defect 1 (Theorem B(2)(ii) ideal saturation):** Closed (`PROOF.md` L109, L130; `TARGET.md` L37). The saturating polynomial is now $h(x) := \prod_{(p,X) \in \mathcal{R}_{\mathrm{nl}}^{<1}} (1 - R_{pX}(x))$ restricted to remaining rows touching a clean nonlinear SCC with $R_{pX}(x^*) < 1$ (empty product $h := 1$, ensuring $h(x^*) > 0$ so $x^*$ is never removed, including on critical nonlinear SCCs where $R_{pX}(x^*) = 1$), and the removal criterion is now stated using the exact Zariski/irreducible-component characterization ($y \notin \overline{V_{\mathbb{C}}(P(x) - x) \setminus V_{\mathbb{C}}(h)}$, equivalently every irreducible component of $V_{\mathbb{C}}(P(x) - x)$ containing $y$ lies in $V_{\mathbb{C}}(h)$, in particular whenever $V_{\mathbb{C}}(P(x) - x)$ is $0$-dimensional).
2. **R1 Minor Nits 1–3:** Closed (`PROOF.md` L116 handles $|S| = 1, A = [0]$ before Perron–Frobenius; L121 establishes $P_j(z) \ge z_j$ for upper-SCC variables via monotonicity $z \ge x^*$ and $P_k(\tilde{z}) = 0$ for eliminated $0$-variables; L107 & `TARGET.md` L36 cite Theorem 3.7, p. 11).
3. **R1 Nit 4 (`verify.py` line numbers):** Confirmed exact as written (`L7`, `L13`–`L21`, `L23`, `L33`, `L40`, `L43`, `L44`–`L45`).
4. **Core theorems & prior-art attribution:** Theorem A (novel), Theorem C (novel), Theorem B(1) (explicitly credited to `[EY12]` Theorem 18), Theorem B(2)(i)–(ii), and `verify.py` (`exit 0`) all pass cleanly.

## R2 Verdict

**PASS** (`written proof, internally audited`). Ready for fresh Gate 3 novelty verification by `@watch-3` (disjoint from Gate 2 `watch-2`).

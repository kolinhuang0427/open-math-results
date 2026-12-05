# Blind Adversarial Audit: `bullo-math0204068-quadratic-surjectivity`

- **Auditor:** `audit-13` (strictly blind Pro adversarial audit; no files under `notes/` were read)
- **Target:** `targets/bullo-math0204068-quadratic-surjectivity`
- **Primary Source Checked:** `tools/.arxiv_cache/eprint/math_0204068.src` (`mainXiv.TEX`, `arXiv:math/0204068v1`, Bullo–Cortés–Lewis–Martínez 2002 / Blondel–Megretski 2004)
- **Files Audited:** `TARGET.md`, `PROOF.md`, `verify.py`
- **Verdict:** **`PASS`**

---

## 1. Executive Summary

All five theorems and supporting lemmas in `PROOF.md` are **mathematically sound, complete, and faithfully aligned** with `arXiv:math/0204068v1` (Questions 1, 2, and 3) with no hidden weakening or scope shift. Every algebraic identity, sign, constant, complexity reduction, and degenerate/boundary edge case withstands adversarial verification. The accompanying `verify.py` passes cleanly in exact `int`/`Fraction`/`SymPy` arithmetic with zero float literals, zero `float` calls, and zero `ast.Div` (`/`) operators, and matches its documented claims. Independent exact-arithmetic adversarial stress tests (including extreme non-binary exact preimages for Lemma 3.1, small-$|\tilde{x}_0|$ boundary points for Lemma 2.3, dead-gate / self-subtraction / large exact-cancellation / `sqh(s_0)` circuits for Theorem 4, and explicit direct-sum inversion on an UNSAT $B_\Phi$ for Theorem 5) all pass.

There are **zero blocking defects** and only minor non-blocking expository notes listed in Section 5.

---

## 2. Primary-Source Match (`arXiv:math/0204068v1`)

Checked directly against decompressed `tools/.arxiv_cache/eprint/math_0204068.src` (`mainXiv.TEX`):
- **Verbatim fidelity:** `PROOF.md` §1.1 reproduces §1 (lines 60–79), §3 Proposition 1 (lines 171–183), and §4's full-span note (lines 245–246) verbatim.
- **Indefiniteness conventions:** `mainXiv.TEX` §1 line 66 omits $\lambda \neq 0$ ("for each $\lambda \in V^*$"), whereas §3 Proposition 1(i) characterizes indefiniteness via $0 \in \mathrm{int}_{\mathrm{aff}(\mathrm{image}(Q_B))}(\mathrm{conv}(\mathrm{image}(Q_B)))$. `PROOF.md` §1.2 transparently formalizes both readings (**Convention A**: full-span; **Convention B**: Prop. 1(i) / essential), proves they coincide on all linearly independent tuples (which holds for every hard instance in Theorems 1, 2, and 4), and proves they are $\equiv_m^{\mathsf{P}}$ in full generality (Theorem 3(1)).
- **No scope shift or weakening:**
  - **Question 1** (surjectivity in $\mathsf{P}$) is answered negatively unless $\mathsf{P}=\mathsf{NP}$ (Theorem 1, even on promised full-span indefinite integer maps) and unless $\mathsf{PosSLP}\in\mathsf{P}$ (Theorem 5).
  - **Question 2** (inversion given *promised-surjective* $Q_B$) respects the surjectivity promise via a clocked self-verifying reduction (Theorem 2), ruling out exact and constant-precision approximation algorithms (in both value space and fiber space) unless $\mathsf{P}=\mathsf{NP}$, even for the fixed target $v^* = (\mathbf{0}, 1)$ with a guaranteed binary preimage $u^* \in \{0,1\}^d$.
  - **Question 3** (indefiniteness in $\mathsf{P}$) is characterized via exact orthogonal duality and $\equiv_m^{\mathsf{P}}$ equivalences (Theorem 3) and shown unconditionally $\mathsf{PosSLP}$-hard under $\le_m^{\mathsf{P}}$ (Theorem 4), with Section 5 accurately delimiting open questions (such as BSS $\mathsf{P}_{\mathbb{R}}$ membership and exact completeness of Question 1).

---

## 3. Theorem-by-Theorem Adversarial Proof Audit

### 3.1 Theorem 1 & Lemmas 2.1–2.4 (Question 1: $\mathsf{NP}$-Hardness of Surjectivity)
- **Reduction & Matrix Representation:** Reduction from Positive 1-in-3 SAT (Schaefer 1978; Garey–Johnson `[LO4]`, $\mathsf{NP}$-complete). Checked $u^T A_j u$ for all $j = 1, \dots, r+1$: pure integer symmetric matrices with entries in $\{-6, -3, -1, 0, 1, 3, 6, 9\}$ (including clauses with repeated variables, where $3 d_a \in \{0, 3, 6, 9\}$), constructible in $O((n+c)^3)$ time.
- **Lemma 2.1 (Unconditional Full-Span Indefiniteness):** Checked all $(\lambda, \mu) \neq (\mathbf{0}, 0)$ assuming $q_{\lambda,\mu} \ge 0$:
  - $(0, 0, 1)$ gives $-\mu \ge 0 \implies \mu \le 0$ (immediately refuting $\mu > 0$).
  - If $\mu = 0$, $\lambda \neq \mathbf{0}$ and $(0, -\lambda, 1)$ gives $-2\|\lambda\|_2^2 < 0$, forcing $\mu < 0$.
  - $((0, e_i), 0, 0)$ gives $6 \lambda_i \ge 0 \implies \lambda_i \ge 0$ for $1 \le i \le n$ (all clause forms vanish since $x_0 = 0$).
  - $(x_{\mathrm{frac}}, 0, 0)$ with $x_{\mathrm{frac}} = (1, \frac{1}{3}, \dots, \frac{1}{3})$ annihilates *every* clause polynomial $g_{n+k}(x_{\mathrm{frac}}) = 0$ — even with repeated indices or duplicate clauses — so arbitrary negative or positive clause weights $\lambda_{n+k}$ drop out identically, leaving $-\frac{4}{3}\sum_{i=1}^n \lambda_i + \mu \le \mu < 0$. This simultaneously rules out PSD, NSD (via $(-\lambda, -\mu)$), and linear dependence ($q_{\lambda,\mu} \equiv 0$). **Verified.**
- **Lemma 2.2 (Quantitative Decoding):** Excluded regions $(-\infty, -\frac{1}{4}]$, $[\frac{1}{4}, \frac{3}{4}]$, $[\frac{5}{4}, \infty)$ all satisfy $|z_i(z_i-1)| \ge \frac{3}{16}$. Strict inequality $\|g(1, z)\|_\infty < \frac{3}{16}$ forces $|z_i - b_i| < \frac{1}{4}$ and $|b_{i_k}+b_{j_k}+b_{\ell_k}-1| < \frac{3}{16} + \frac{3}{4} = \frac{15}{16} < 1$ (valid with repeated indices), forcing integer value $0$. **Verified.**
- **Lemma 2.3 (Value-Error Stability & UNSAT Ball Avoidance):** For $\|e\|_2 \le \frac{1}{2}$ and $|e_0| \le \frac{1}{2}$: $\tilde{x}_0^2 = 1 + e_0 + \tilde{t}^2 + \|\tilde{y}\|_2^2 \ge \frac{1}{2} > 0$, handling both $\tilde{x}_0 > 0$ and $\tilde{x}_0 < 0$ (homogeneity $g(\tilde{x}) = \tilde{x}_0^2 g(1, z')$ uses $\tilde{x}_0^2 > 0$, independent of $\mathrm{sign}(\tilde{x}_0)$). Upper bound $\tilde{t}^2 + \|\tilde{y}\|_2^2 \le \tilde{x}_0^2 - \frac{1}{2}$ and lower bound $2M\tilde{x}_0^2\|g(1,z')\|_2 - \frac{1}{2}$ cancel $-\frac{1}{2}$ identically, yielding $\|g(1, z')\|_2 \le \frac{1}{6} < \frac{3}{16}$ uniformly even as $|\tilde{x}_0| \to 1/\sqrt{2}^+$. **Verified.**
- **Lemma 2.4 (Global $C^\infty$ Right Inverse):** Radicand $w + t^2 + \|v\|_2^2/(4t^2) = (w+\frac{1}{2})^2 + \frac{3}{4} + \|v\|_2^2/(4(w^2+1)) \ge \frac{3}{4} > 0$ everywhere; exact evaluation yields $(v, w)$ and binary $u^* = (x^*, \mathbf{0}, 0)$ hits $(\mathbf{0}, 1)$. **Verified.**
- **Upper-bound remark:** $\forall v \in \mathbb{R}^m\; \exists u \in \mathbb{R}^n$ has fixed quantifier alternation $\omega = 2$ and degree $2$, hence decidable in $\mathsf{EXPTIME}$ (Grigoriev 1988; Renegar 1992). **Verified.**

### 3.2 Theorem 2 & Lemma 3.1 (Question 2: Promised-Surjective Inversion)
- **Lemma 3.1 (Distance-to-Fiber Stability):** Checked for *arbitrary* exact real preimages $u = (x, y, t) \in \widehat{Q}_\Phi^{-1}(\mathbf{0}, 1)$, including non-binary preimages with $y \neq \mathbf{0}, t \neq 0, g(x) \neq \mathbf{0}$ and any $|x_0| \ge 1$ of either sign:
  - $|u_i(u_i-1)| \le \frac{1}{6}$ excludes $(-\infty, -\frac{11}{50}] \cup [\frac{11}{50}, \frac{39}{50}] \cup [\frac{61}{50}, \infty)$ since $\frac{671}{2500} > \frac{1}{6}$ and $\frac{429}{2500} > \frac{1}{6}$, giving $|u_i - b_i^*| < \frac{11}{50}$ and $|u_i| < \frac{61}{50}$.
  - For $\|\tilde{u} - u\|_\infty \le \frac{1}{10}$, $|\tilde{x}_0| \ge 1 - \frac{1}{10} = \frac{9}{10} > 0$, and $z_i = u_i x_0$ cancels $x_0$ identically:
    $$\left|\frac{\tilde{z}_i}{\tilde{x}_0} - u_i\right| = \frac{|(\tilde{z}_i - z_i) - u_i(\tilde{x}_0 - x_0)|}{|\tilde{x}_0|} \le \frac{\frac{1}{10} + \frac{61}{50}\cdot\frac{1}{10}}{\frac{9}{10}} = \frac{111}{450} = \frac{37}{150},$$
    so $|\tilde{z}_i/\tilde{x}_0 - b_i^*| < \frac{37}{150} + \frac{11}{50} = \frac{7}{15} < \frac{1}{2}$, recovering $b_i^*$ exactly. **Verified.**
- **Clocked Self-Verifying Promise Reduction (Theorem 2):** Clocking $\mathcal{A}(B_\Phi, v^*)$ at $p(N)$ steps and verifying the rounded Boolean candidate $b$ directly in $O(n+c)$ time rigorously eliminates off-promise failure modes (non-termination, aborts, $\tilde{x}_0 = 0$, arbitrary garbage) on UNSAT instances while guaranteeing acceptance on SAT instances. **Verified.**

### 3.3 Theorem 3 (Question 3: Exact Duality & Complexity Landscape)
- **Part (1):** $\mathrm{aff}(\mathrm{image}(Q_B)) = \mathrm{span}(\mathrm{image}(Q_B)) = \mathrm{span}(\mathrm{image}(B))$, annihilator characterization, and $\le_m^{\mathsf{P}}$-equivalence of Conventions A and B (including $\mathcal{L}_B = \{0\}$ and dependent tuples) are exact.
- **Part (2):** Self-contained compactness proof of $\mathcal{L}_B \cap \mathbb{S}_+^n = \{0\} \iff \mathcal{L}_B^\perp \cap \mathbb{S}_{++}^n \neq \emptyset \iff \exists X \in \mathcal{L}_B^\perp : X \succeq I_n$ via minimizing $\|\Pi_{\mathcal{L}_B^\perp}(S)\|_F^2$ on the compact spectraplex $K = \{S \in \mathbb{S}_+^n : \mathrm{tr}(S) = 1\}$ is airtight.
- **Part (3):** Exact many-one equivalences `INDEFINITE` $\equiv_m^{\mathsf{P}}$ `DEFINITE` $\equiv_m^{\mathsf{P}}$ `STRICT-HOM-SDP-FEAS` $\equiv_m^{\mathsf{P}}$ `co-(HOM-SDP-FEAS)` hold with degenerate $d = 0$ and $m' = 0$ edge cases properly routed.
- **Part (4):** Affine LMI reductions for both `INDEFINITE` and `NOT-INDEFINITE` to `SDP-FEAS`, pure-quadratic `ETR` / `co-ETR` formulations ($\exists\mathbb{R} \cap \forall\mathbb{R} \subseteq \mathsf{PSPACE}$), BSS $\mathsf{NP}_{\mathbb{R}} \cap \mathsf{coNP}_{\mathbb{R}}$, and polynomial-time decidability for fixed $n$ or fixed $m$ (Porkolab–Khachiyan 1997) are all verified.

### 3.4 Theorem 4 & Lemmas 4.1–4.2 (Question 3: Unconditional $\mathsf{PosSLP}$-Hardness)
- **Lemma 4.1:** Monotone $\{+, \mathrm{sqh}\}$ decomposition identity $\frac{(P_i+P_j)^2 + (Q_i+Q_j)^2 - (P_i+Q_j)^2 - (Q_i+P_j)^2}{2} = (P_i-Q_i)(P_j-Q_j)$ holds identically (including $i=j$). Padding $P_{\mathrm{out}} = P_s + s_0$, $Q_{\mathrm{out}} = Q_s + s_0$ ensures $\ell_1, \ell_2 \ge 1$ even at $s = 0$; backwards reachability pruning ensures every $m < \ell_r$ has a consumer $i > m$; gate counts satisfy $\ell_1, \ell_2 \le 10s+3$; all gate values satisfy $v(s_m^{(r)}) \ge 1$. **Verified.**
- **Lemma 4.2:** Identity (ID) checked by direct coefficient collection (including repeated Add inputs $j_i = k_i$ and $j_i = 0$); backward induction yields $u_m > 0$, $Z_m(\varepsilon) \succ 0$ ($\det = a_m \varepsilon > 0$) for $\varepsilon > 0$, $Z_m(0) \succeq 0$, and $\Phi_{\mathrm{dual}}(\alpha(\varepsilon), Z(\varepsilon)) = v(s_\ell) - |\mathrm{Sqh}(\mathcal{S})|\varepsilon$; forward strict primal family $x(\delta)$ yields $2 \times 2$ block determinant $2\delta > 0$ and $\lim_{\delta\to 0^+} x_\ell(\delta) = v(s_\ell)$. **Verified.**
- **Theorem 4 Matrices (E0)–(E4):**
  - All entries lie in $\{-2, -1, 0, 1, 2\}$ (including repeated-input Add gates $j_i = k_i$ giving $\pm 2$).
  - Linear independence holds unconditionally: disjoint off-block supports for (E0); unique pivots $p_i, q_i, r_i, w_i, \gamma$ for (E1), (E2), (E4); upper-triangular pivots $1$ or $2$ for (E3$_m$). Hence Conventions A and B coincide on $B_{\mathcal{C}}$.
  - ($v(g_s) > 0 \Rightarrow$ indefinite): Explicit block-diagonal $X \in \mathrm{Sym}_N(\mathbb{Q})$ satisfies every equation in (E0)–(E4) and every $1 \times 1$ and $2 \times 2$ block is strictly PD, giving $X \in \mathcal{L}_{B_{\mathcal{C}}}^\perp \cap \mathbb{S}_{++}^N$.
  - ($v(g_s) \le 0 \Rightarrow$ not indefinite): Independently expanded every coefficient of the explicit linear combination $S \in \mathcal{L}_{B_{\mathcal{C}}}$: all off-block entries vanish, $[\gamma]$-block is $[1] \succ 0$ (certifying $S \neq 0$ even when $v(g_s) = 0$), $[t]$-block is $[-v(g_s)] \succeq 0$, $[\alpha_i]$- and $[x_m]$-blocks cancel identically to $[0]$, $[w_i]$-blocks are $[\alpha_i^{*(2)}] \succ 0$, $Z_i$-blocks are rank-1 PSD $R_i^{(1)} = \binom{v_1(j_i)}{1}(v_1(j_i), 1) \succeq 0$, and $M_i$-blocks are $Z_i^{*(2)} \succeq 0$. **Verified.**

### 3.5 Theorem 5 (Direct-Sum Reduction $B \mapsto B^{\oplus m}$ from Q3 to Q1)
- ($\Leftarrow$) Surjectivity of $Q_{B^{\oplus m}}$ hitting $\pm\lambda$ immediately forces $\lambda Q_B$ to take both signs for every $\lambda \neq \mathbf{0}$ (Convention A).
- ($\Rightarrow$) Elementary separation proof showing $C = \mathrm{conv}(\mathrm{image}(Q_B))$ must equal $\mathbb{R}^m$ (including the clean proof that $\mathrm{int}(C) \neq \emptyset$ and $v_0 \notin C$ imply $\overline{C} \neq \mathbb{R}^m$, followed by closest-point cone separation) and conic Carathéodory reducing any $v \in \mathbb{R}^m \setminus \{\mathbf{0}\}$ to $k \le m$ summands $v = \sum_{\ell=1}^k Q_B(\sqrt{c_\ell} z^{(\ell)})$ are completely airtight. Polynomial size $I_m \otimes A_j \in \mathrm{Sym}_{mn}(\mathbb{Q})$ confirmed. **Verified.**

---

## 4. Mechanical Verification, AST Audit, and Independent Stress Tests

1. **Provided script execution:** `.venv/bin/python -u targets/bullo-math0204068-quadratic-surjectivity/verify.py` exited `0` (`ALL CHECKS PASSED`).
2. **Independent AST audit of `verify.py`:** Confirmed zero `ast.Div` (`/`), zero `float`/`complex` constants, and zero references to `float`, `Float`, `evalf`, `sp.N`, `Decimal`, `math`, `numpy`, or `scipy`. All docstrings, output banners, and `PROOF.md` §5 descriptions accurately match what `verify.py` tests.
3. **Independent exact-arithmetic adversarial stress tests** (run in scratch outside the target directory, all `PASS`):
   - **Lemma 3.1 non-binary extremes:** Constructed exact symbolic non-binary preimages of $\widehat{Q}_\Phi(u) = (\mathbf{0}, 1)$ with $y \neq \mathbf{0}, t \neq 0, g(x) \neq \mathbf{0}$, pushing $u_i = z_i / x_0$ to $\frac{211}{1000}, -\frac{145}{1000}, \frac{789}{1000}, \frac{1145}{1000}$ (near all four theoretical boundaries of $|u(u-1)| < \frac{1}{6}$) and $|x_0| \approx 1.031$ as well as coupled 3-variable non-binary preimages, for both signs of $x_0$, and verified all $\pm \frac{1}{10}$ worst-case fiber perturbations decode to the exact satisfying assignment.
   - **Lemma 2.3 small-$|\tilde{x}_0|$ boundary:** Verified exact decoding at $|\tilde{x}_0| = 1/\sqrt{2}$ ($e_0 = -\frac{1}{2}$, both signs of $\tilde{x}_0$).
   - **Theorem 4 adversarial SLPs:** Verified 8 additional edge-case SLPs (`self_sub_zero`, `dead_gates_pos`, `dead_gates_zero`, `zero_times_neg`, `(-1)^3`, `(-1)^4`, `(16+1)(16-1)-(256-1)=0`, `(16+1)^2-256-32=1`) plus synthetic monotone circuits with `sqh(s_0)` (testing $j_i = 0$ in `Sqh` directly via full dense SymPy `is_positive_definite` / `is_positive_semidefinite` checks).
   - **Theorem 5 on UNSAT $B_\Phi$:** Constructed an explicit exact $(n+1)$-summand preimage of $(\mathbf{0}, 1)$ under $Q_{B_\Phi}^{\oplus(r+1)}$ for an UNSAT instance $\Phi$ whose single copy $Q_{B_\Phi}$ misses $(\mathbf{0}, 1)$.
   - **Theorem 3(4) affine LMI:** Verified trace-eliminated affine LMI on $m' = 1$ (indefinite non-traceless and non-indefinite) and $m' = 2$ cases.

---

## 5. Blocking Defects vs. Non-Blocking Expository Notes

### Blocking Defects
- **None.**

### Non-Blocking Expository Notes
1. **`PROOF.md` line 148 (Lemma 3.1):** Writes `$|u_i| \le b_i^* + \frac{11}{50} < \frac{61}{50}$`; when $b_i^* = 1$, $b_i^* + \frac{11}{50} = \frac{61}{50}$. The strict/non-strict symbols should be swapped to `$|u_i| < b_i^* + \frac{11}{50} \le \frac{61}{50}$`; the resulting strict inequality $|u_i| < \frac{61}{50}$ is true and unaffected.
2. **`PROOF.md` line 216 (Theorem 3(4)):** For `INDEFINITE` $\le_m^{\mathsf{P}}$ `SDP-FEAS` under Convention A, linearly dependent inputs ($m' < m$) are rejected first (as already established via Convention A $\le_m^{\mathsf{P}}$ Convention B in Theorem 3(1)).
3. **`PROOF.md` line 217 (Theorem 3(4)):** Reuses the symbol $\mu_{k_0}$ for the coefficient of the trace-normalized matrix $\tilde{E}_{k_0}$ (i.e. $\tilde{\mu}_{k_0} = \mu_{k_0}\mathrm{tr}(E_{k_0})$); the resulting affine LMI is exact.
4. **`PROOF.md` line 222 (Theorem 3(4)):** Checking $S \succeq 0$ in the BSS model uses diagonally pivoted $LDL^T$ / Schur complement (unpivoted $LDL^T$ does not apply to singular PSD matrices with zero leading diagonal), or equivalently verifying $S = U U^T$ directly in $O(n^3)$ real operations.
5. **`PROOF.md` line 273 (Lemma 4.2(3)):** States `$x_m(\delta) > v(s_m) \ge 1$`, which holds strictly for all gates $m \in \{1, \dots, \ell\}$, while $x_0(\delta) = v(s_0) = 1$.
6. **`PROOF.md` lines 49, 234, and Theorem 4:** Standard notation in Allender et al. (2009) for the discrete Boolean part is $\mathrm{BP}(\mathsf{P}_{\mathbb{R}}^0) = \mathsf{P}^{\mathsf{PosSLP}}$ (rather than bare $\mathsf{P}_{\mathbb{R}}^0$), though line 234 explicitly defines the shorthand in parentheses.
7. **`TARGET.md` line 18:** Under `Verbatim Problem Statement`, adds an explanatory parenthetical `\setminus \{0\} (more precisely, ...)` not present in `math/0204068v1` §1 line 66 (and cites `lines 58–78` vs. `mainXiv.TEX` lines 60–79). `PROOF.md` §1.1 quotes the source strictly verbatim.
8. **`verify.py` lines 273–298:** Tests Lemma 3.1 on binary-scaled exact preimages ($y = \mathbf{0}$) rather than non-binary exact preimages ($y \neq \mathbf{0}, g(x) \neq \mathbf{0}$); the proof covers all exact preimages and our independent stress test verified the non-binary extreme cases directly.

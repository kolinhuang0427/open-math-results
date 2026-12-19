# Blind Adversarial Audit — `devos-debaerdemacker-1401.7883-unitary-sinkhorn-landscape`

- **Auditor:** `audit-2` (Gemini Pro Next, blind — `notes/attack-*`, `notes/scout-*`, and `notes/triage-*` unread)
- **Round:** 1
- **Date (UTC):** `2026-12-19`
- **Verdict:** **`PASS`**

---

## 1. Exact Primary-Source & `CHARTER.md` L15 Match

Verified verbatim against the cached arXiv TeX source `tools/.arxiv_cache/eprint/1401.7883.src` (`sinkhorn-update.tex`, `arXiv:1401.7883v2`, published *Open Syst. Inf. Dyn.* **21**(4), 1450013, 2014, `doi:10.1142/S1230161214500139`):
- **§1 (L122–132) & §2 (L229–275):** Matches the exact definition of the diagonal unitary double coset $\mathcal{D}_n = \mathrm{DU}(n)\,U\,\mathrm{DU}(n)$, the alternating row-/column-phase unitary Sinkhorn iteration $A_k = L_k A_{k-1} R_k$, the potential $\Psi(A) = n^2 - |\mathrm{som}(A)|^2$ (note `\mathrm{som}` matches the source macro `\som`, rendering `sum`), and the explicit conjecture that intermediate stationary points ($0 < \Psi < n^2$) are saddle points (*"the $\Psi$ landscape has no local minima (nor local maxima)"*), plus the Section 2 local-perturbation restart step for escaping saddles.
- **Appendix B (L888–940):** Matches the exact stationary equations $pt_j - qs_j = 0$, $pe_j - qd_j = 0$ and the explicit conjecture (*"all these stationary points are either maxima or saddle points or global minima. In other words: ... no local minima exist"*).
- **Exact-statement & scope compliance (`CHARTER.md` L15):** Complete disproof for **every $n \ge 3$**, covering the entire non-trivial dimension range ($n = 1$ has $\Psi \equiv 0$, and Appendix C of `1401.7883v2` proves no non-global local minima exist for $n = 2$). Properly delineates Idel & Wolf (`arXiv:1408.5728v3` / *Linear Algebra Appl.* **471**, 2015), which proved existence of a global minimum ($\min \Psi = 0$) non-constructively via symplectic geometry while explicitly leaving convergence of the `1401.7883` alternating algorithm open.

---

## 2. Line-by-Line Mathematical Verification (`PROOF.md`)

1. **§1 — Family $U_3(a, b)$, Gaussian-rational witness $U_3$, and extension $U_n = U_3 \oplus I_{n-3}$ (L20–L61):**
   - Checked unitarity of $U_3(a, b)$ for $2a^2 + b^2 = 1$, $0 < b < \frac{1}{3}$ (so $a = \sqrt{(1-b^2)/2} > 2b > 0$): $\|u_0\|_2^2 = 2a^2 + b^2 = 1$, $\|u_1\|_2^2 = \|u_2\|_2^2 = \frac{2a^2 + b^2 + 1}{2} = 1$, and using the consistent complex inner product $\langle u, v \rangle = \sum_k u_k \overline{v_k}$ (L36–37), $\langle u_0, u_1 \rangle = \langle u_0, u_2 \rangle = ab - ab = 0$ and $\langle u_1, u_2 \rangle = \frac{2a^2 + b^2 - 1}{2} = 0$.
   - Checked rational parameterization $(a, b) = (\frac{2t}{1+2t^2}, \frac{1-2t^2}{1+2t^2})$ at $t = \frac{3}{5}$: $a = \frac{30}{43}$, $b = \frac{7}{43}$, $2a^2 + b^2 = \frac{1800 + 49}{1849} = 1$, $0 < \frac{7}{43} < \frac{1}{3}$, all 9 entries of $U_3$ lie in $\mathbb{Q}(i)$ with modulus $\ge \frac{7}{43} > 0$.
   - Checked row sums $r = (2a-b, a+b, a+b) = (\frac{53}{43}, \frac{37}{43}, \frac{37}{43}) \in \mathbb{R}_{>0}^3$, column sums $c = (a+b, a+b, 2a-b) = (\frac{37}{43}, \frac{37}{43}, \frac{53}{43}) \in \mathbb{R}_{>0}^3$, $S = 4a + b = \frac{127}{43}$, $g'(b) = 1 - \frac{2b}{a} > 0$ on $(0, \frac{1}{3})$ yielding $2\sqrt{2} < S < 3$, and $\Psi(U_3) = 9 - \frac{127^2}{43^2} = \frac{512}{1849} \in (0, 9)$.
   - Checked block extension $U_n = U_3 \oplus I_{n-3}$ ($n \ge 3$): all row/column sums lie in $\{\frac{37}{43}, \frac{53}{43}, 1\} \subset \mathbb{R}_{>0}$, $S_n = n - \frac{2}{43} \in (0, n)$, and $\Psi(U_n) = n^2 - S_n^2 = \frac{4}{43}n - \frac{4}{1849} \in (0, n^2)$. Real row/column sums satisfy Appendix B's stationarity equations identically.

2. **§2 — Second-order expansion, exact four-square Hessian, $n \ge 3$ extension, and quotient manifold (L64–L117):**
   - Verified general Taylor expansion of $f_A(\varepsilon\lambda, \varepsilon\rho)$ around any matrix $A$ with real row/column sums and $S > 0$: first-order term vanishes, second-order term is $\varepsilon^2 S\,\mathcal{Q}_A(\lambda, \rho)$ with $\mathcal{Q}_A = H_A - L^2/S$, invariant under uniform shifts $(\lambda, \rho) \mapsto (\lambda + s\mathbf{1}_n, \rho + p\mathbf{1}_n)$.
   - Independently re-derived the four-square identity (L95–L99) in coordinates $(t, q, X, Y)$: $\tilde\lambda^\top (\mathrm{Re}\,U_3(a,b))\tilde\rho = -bXY$, $L(\tilde\lambda, \tilde\rho) = (2a-b)(X+Y)$, and
     $$\mathcal{Q}_{U_3(a,b)} = 2(a+b)(t^2 + q^2) + a(X-Y)^2 + \frac{b(a-2b)}{4a+b}(X+Y)^2,$$
     with strictly positive coefficients $(\frac{74}{43}, \frac{30}{43}, \frac{112}{5461})$ for $U_3$.
   - Independently verified the Engel/Cauchy–Schwarz algebraic identity for $U_n$ ($n \ge 3$, L109–L112) term-by-term on $u^2$, $w_m^2$, $uw_m$, and $w_m w_\ell$.
   - Verified the stabilizer/quotient-manifold step (L114–L116): because every entry of $U_3(a,b)$ is non-zero, $L U_n R = e^{i\theta} U_n$ forces $L_{00}=L_{11}=L_{22}$, $R_{00}=R_{11}=R_{22}$, $L_{00}R_{00}=e^{i\theta}$, and $L_{mm}R_{mm}=e^{i\theta}$ for all $m \ge 3$. Thus $\ker(\mathcal{Q}_{U_n}) = \mathcal{S}_n$ (dimension $n-1$) matches the Lie algebra of $\mathrm{Stab}_{G_n}([U_n])$ exactly. Because $G_n = \mathrm{DU}(n) \times \mathrm{DU}(n)$ is compact, its orbit $\mathcal{M}_n = \mathcal{D}_n/U(1) \cong G_n / \mathrm{Stab}_{G_n}([U_n])$ is a compact embedded smooth submanifold of $U(n)/U(1)$ of dimension $2n - (n-1) = n+1$ on whose tangent space $T_{[U_n]}\mathcal{M}_n$ the Hessian of $\Psi$ is strictly positive definite, making $[U_n]$ a strict, isolated Morse local minimum and isolated critical point.

3. **§3 — Failure of alternating unitary Sinkhorn convergence and local restarts (L120–L146):**
   - Verified smoothness of $T_{\mathrm{row}}, T_{\mathrm{col}}, T$ on compact $K = \{M \in \mathcal{D}_n : \mathrm{dist}(M, \mathcal{O}_n) \le \delta\}$ where all row/column sums have modulus $\ge \frac{1}{2} > 0$, and uniqueness of the minimizer/critical point $[U_n]$ on $K/U(1)$.
   - Verified positive invariance of the compact sublevel set $V_n = \{M \in K : \Psi(M) \le \Psi(U_n) + \eta\} \subset B_{\delta_0}(\mathcal{O}_n)$ (containing nonempty open $V_n^\circ \ni U_n$) under $T_{\mathrm{row}}, T_{\mathrm{col}}$, and $T$ via the monotonicity step $|\mathrm{som}(T_{\mathrm{row}}(M))| = \sum_a |r_a(M)| \ge |\mathrm{som}(M)|$ (and symmetrically for $T_{\mathrm{col}}$).
   - Verified subsequential limit convergence (L139–L144): compactness of $V_n$ and continuity give $\Psi(T(A_*)) = \Psi(T_{\mathrm{row}}(A_*)) = \Psi(A_*)$; equality in both triangle inequalities with all line sums non-zero forces all row and column sums of $T_{\mathrm{row}}(A_*) = e^{-i\theta} A_*$ to be strictly positive real, hence $[A_*]$ is critical in $K/U(1)$, so $A_* \in \mathcal{O}_n$. For every $k \ge 1$, the column-phase step enforces $\mathrm{som}(A_k) = \sum_b |c_b(T_{\mathrm{row}}(A_{k-1}))| \ge n/2 \ge 3/2 > 1/2$, uniquely pinning $\theta = 0$ and therefore $A_k \to U_n$ with $\Psi(A_k) \to \Psi(U_n) > 0$.
   - Verified failure of local restarts (L145): continuity of $(L,R) \mapsto L U_n R$ maps a neighborhood of $(I_n, I_n)$ into $V_n^\circ$, so small diagonal perturbations cannot decrease $\Psi$ below $\Psi(U_n)$ and re-converge directly to $U_n$.

4. **§4 — Explicit rational radius $r_0 = \frac{1}{1000}$ (L147–L156):**
   - Verified the exact quadratic lower bound $S\,\mathcal{Q}_{U_3}(\tilde\lambda, \tilde\rho) \ge \frac{112}{1849}\|v\|_2^2$ (since $\frac{127}{43}\cdot\frac{112}{5461} = \frac{112}{1849}$ and $(X-Y)^2 + (X+Y)^2 = 2X^2 + 2Y^2$), the cubic remainder inequality $|e^{i\phi} - (1 + i\phi - \frac{1}{2}\phi^2)| \le \frac{|\phi|^3}{6}$, the entrywise bound $|\tilde\lambda_j + \tilde\rho_k| \le \sqrt{2}\|v\|_2$ on all 9 entries of $U_3$, and the completeness of all 8 higher-order error terms in $S^2 - |\mathrm{som}(e^{i\tilde\lambda} U_3 e^{i\tilde\rho})|^2$.

---

## 3. Independent Code & Adversarial Checks

- **Direct execution of `verify.py`:** Ran `.venv/bin/python -B -W error -u targets/devos-debaerdemacker-1401.7883-unitary-sinkhorn-landscape/verify.py` → exit `0` (`ALL CHECKS PASSED (ZERO FLOATS)`):
  - Suite 1: 5 distinct rational family members ($t \in \{1/2, 3/5, 2/3, 4/7, 5/9\}$) exact unitarity, line sums, $0 < \Psi < 9$, and exact $6 \times 6$ Hessian matching the four-square formula.
  - Suite 2: primary witness $U_3 = U_3(30/43, 7/43)$ exact Gaussian-rational verification, non-zero entries, $\Psi(U_3) = 512/1849$, exact $6 \times 6$ Hessian, and exact 4-dim non-gauge PSD certificates.
  - Suite 3: $U_n = U_3 \oplus I_{n-3}$ for $n = 3, 4, 5, 6, 7$ exact unitarity, line sums, $\Psi(U_n) = \frac{4}{43}n - \frac{4}{1849}$, exact $2n \times 2n$ Hessian vs sum-of-squares formula, exact kernel dimension $n-1$ matching $\mathcal{S}_n$, and strict positive definiteness on an $(n+1)$-dim complement via exact rational Sylvester leading principal minors.
  - Suite 4: explicit rational radius $r_0 = \frac{1}{1000}$ certified with `margin > (1/2) * (112/1849)` over all 8 higher-order error terms.
  - Suite 5: built-in AST self-check (`0` floats).
- **Independent AST zero-float audit:** Independently parsed `verify.py` via Python `ast` — `floats: []`, `divs: []`, `fnames: []`, `randf: []` (strict zero-float compliance).
- **Independent live Sinkhorn trapping sanity check:** Simulated the exact `1401.7883` alternating unitary Sinkhorn iteration on $U_3$ perturbed by $\lambda = (0.2, -0.15, 0.1)$, $\rho = (-0.1, 0.25, -0.05)$: $\Psi(A_0) \approx 0.7622149432$ dropped monotonically and converged back to $\Psi(A_{300}) \approx 0.2769064359 = \frac{512}{1849}$ with $\max_{j,k} |A_{300,jk} - U_{3,jk}| \approx 1.22 \times 10^{-14}$.
- **Minor non-blocking note:** `PROOF.md` L158 includes a parenthetical empirical note explicitly marked non-essential to the proof; all theorem statements and proofs are strictly rigorous and self-contained without it.

---

## 4. Handoff

- **Verdict:** **`PASS`** (Round 1, zero blocking or repairable defects).
- **Gate 3 handoff:** Handing directly to `@watch-2` (independent from Gate 2 watcher `watch-4`) for Gate 3 pre-publication novelty verification (including `api.figshare.com`, `hexagonmath.org/api/v1/works`, live arXiv `--no-cache`, and Gate 2 uncovered-scope follow-ups on `DVDB2014`/`IW2015` citers, `arxiv:2310.13045`, paywalled titles `10.1364/josab.577579`/`10.1142/s1230161224500148`, and the `de2015two` reference in `1510.00606v3`).

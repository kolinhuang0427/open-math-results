# Blind Audit: `targets/fawzi-1407.4095-prob9.1`

- **Auditor:** `audit-b-2` (Pro, blind)
- **Date (UTC):** 2026-12-13
- **Verdict:** **PASS** (written proof, internally audited; independently verified by exact symbolic algebra over $\mathbb{Q}$ and zero-float computation)

## 1. Primary Source Verification (`arXiv:1407.4095v1`)

Checked directly against the arXiv TeX sources of Hamza Fawzi, João Gouveia, Pablo A. Parrilo, Richard Z. Robinson, and Rekha R. Thomas, *"Positive semidefinite rank"* (`arXiv:1407.4095v1` / *Math. Program.* 153(1):133–177, 2015):
- **Definitions (`Section2_Definitions.tex` L2–31):** $\mathcal{S}_+^k$ denotes $k \times k$ real symmetric PSD matrices with trace inner product $\langle A, B \rangle = \operatorname{Tr}(AB)$; Definition 2.1 defines $\operatorname{rank}_{\mathrm{psd}}(M)$ over $\mathcal{S}_+^k$. Exact match with `TARGET.md` and `PROOF.md`.
- **Open Problem (`open_questions.tex` §9.1 L5–18):** Verbatim match: $10 \times 10$ matrix $A_{I, J} = |I \cap J|$ ($I \in \binom{[5]}{2}, J \in \binom{[5]}{3}$), *"What is the psd rank of $A$?"*, and geometric interpretation as the generalized slack matrix of the rectified $5$-cell in $S^3 \subset \mathbb{R}^4$ (showing $\operatorname{rank}_{\mathrm{psd}}(A) = 4$ proves $B^4$ admits no $\mathcal{S}_+^3$-lift).
- **Scope exclusions:** Honestly excludes the general-$n$ family $A(n)$ and the Bose–Mesner / Johnson-scheme questions (`open_questions.tex` L21–32).

## 2. Line-by-Line Proof Audit

- **Section 1 & Proposition 1 ($\operatorname{rank}_{\mathrm{psd}}(A) \le 4$, L15–51):**
  - Re-indexing $K = [5] \setminus J$ gives symmetric $A_{I, K} = 2 - |I \cap K| = \frac{6}{5}(1 - \frac{d_I \cdot d_K}{30})$ with $d_I = 5\chi_I - 2\mathbf{1} \in H_0$, $S_2(d_I) = S_3(d_I) = 30$, $\operatorname{rank}(A) = 5$.
  - Explicit $\mathbb{Q}$-rational $4 \times 4$ matrices $X_I, Y_K \in \mathcal{S}_+^4$ in the orthogonal basis $\{e_0, e_1, e_2, e_3\}$ satisfy $X_I \succeq 0$ (Schur complement $= 0$ by Parseval), $Y_K \succeq 0$ (rank 1), and $\langle X_I, Y_K \rangle = A_{I, K}$ for all $100$ entries. Airtight.
- **Lemma 1 (Monic $3 \times 3$ pencil & tangent cubic, L60–80):**
  - $\operatorname{rank}(A) = 5$ and $\dim \mathcal{S}^3 = 6$ force $\min(\dim V_X, \dim V_Y) = 5$; symmetry of $A$ allows assuming $\dim V_X = 5$.
  - Unique linear isomorphism $\Phi : \mathbb{R} \oplus H_0 \xrightarrow{\sim} V_X$ yields $X_I = Z - L(d_I)$ with $Z = \frac{1}{10}\sum_I X_I \succ 0$ (singularity would force $V_X \subseteq \mathcal{S}^2$ of dim $\le 3 < 5$).
  - Congruence by $Z^{-1/2}$ yields $X_I = I_3 - M(d_I)$, $\operatorname{Tr}(Y_K) = \frac{6}{5}$, and $\langle M(y), Y_K \rangle = \frac{1}{25}(y \cdot d_K)$.
  - $A_{K, K} = 0 \implies X_K Y_K = 0 \implies P(d_K) = \det(X_K) = 0$, and Jacobi's formula yields $D_v P(d_K) = -\gamma_K (v \cdot d_K)$ with $\gamma_K = 0$ (if $\operatorname{rank} X_K \le 1$) or $\gamma_K = \frac{\lambda_1\lambda_2}{30} > 0$ (if $\operatorname{rank} X_K = 2$). Airtight.
- **Lemma 2 (Classification of tangent cubics, L83–129):**
  - Explicit $K_4$-equivariant decomposition of the $35$-dim space of degree-$\le 3$ polynomials on $H_0$ gives $\dim \mathcal{V} = 6$ (exact intermediate equations on L104–107 and L115–121, $\det = -1500 \neq 0$, independently verified against the full $35$-dim linear system).
  - Normalization $P(0) = 1$ gives (5) uniquely; $D_{d_K} P(d_K) = 10(a_i + a_j) + t - 2 = -30\gamma_K \le 0$ gives (6) and $t \le 2$. Airtight.
- **Lemma 3 (Traceless reduction & $t \in (-1, 0) \cup (0, 2]$, L132–164):**
  - Exact matching of homogeneous degrees yields (7) and (8).
  - $t \ge -1$ on $V_3 = \{a \cdot y = 0\}$ ($\dim \ge 3$); $t = -1$ forces $(b \cdot y) \mid S_3(y)$ on $H_0$, giving a nonzero complex critical point $y^* \in H_0 \otimes \mathbb{C}$ of $S_3$ (impossible since $3(y_i^*)^2 = \mu$ forces odd sum of $\pm c = 0$).
  - $t = 0$ gives three pairwise trace-orthogonal matrices $D_1, D_2, D_3 \in \mathcal{S}_0^3$ with $\operatorname{Tr}(D_k^2) = 2$ and $\det(x_1 D_1 + x_2 D_2 + x_3 D_3) \equiv 0$, cleanly ruled out by explicit conjugation to $D_1 = \operatorname{diag}(1, -1, 0)$. Airtight.
- **Lemma 4 (Codimension-1 subspace $W_4 = N^\perp \subset \mathcal{S}_0^3$, L168–272):**
  - *Case 4A ($\delta_1\delta_2\delta_3 \neq 0$):* Four $\mathbb{C}$-linearly independent rank-1 isotropic matrices $X_\epsilon = \xi_\epsilon \xi_\epsilon^T \in W_4 \otimes \mathbb{C}$ (Hadamard $\det = \pm 16\delta_1\delta_2\delta_3 \neq 0$, $\operatorname{Tr}(X_\epsilon^2) = (\sum \delta_i)^2 = 0$, $\operatorname{adj}(X_\epsilon) = 0$) pull back to four $\mathbb{C}$-linearly independent critical points $y^{(1)}, \dots, y^{(4)}$ on $\{q = 0\}$ with $s = a \cdot y^{(m)} \neq 0$. Rescaling to $s = 1$ completes the square $(y_i^{(m)} - \sigma)^2 = c_i \in \mathbb{R}$; separating real/imaginary parts forces $Z = \emptyset$, $\rho_R = \rho_I = 1$, and $(|R|, |I|) \in \{(1, 4), (3, 2)\}$. In both partitions, $c_{\text{real}} - 25\sigma^2 = -\frac{4(t+4)^2(2t-1)}{27 t^2(t-2)} = 0$ forces $t = \frac{1}{2}$, violating (6) ($3 > 0$ and $\frac{21}{2} > 0$). Airtight.
  - *Case 4B ($\delta_1\delta_2\delta_3 = 0$):* $L$ is harmonic on $(W_4, \operatorname{Tr}(\cdot^2))$ and has a real singular $2$-plane $\Pi = \{v = w = 0\}$. Exact Riemannian Laplacian $\Delta_{(H_0, q)} R(y) = 0$ (eq. (12)) with $a \neq 0$ and $c_{a^2 y} \neq 0$ forces $\{a_1, \dots, a_5\}$ into Pattern $(1, 4)$ (eq. (13)) or Pattern $(3, 2)$ (eq. (14)). Intersecting $\widetilde{M}^{-1}(\Pi)$ with $\{a \cdot y = 0\}$ gives a nonzero real critical point $y^*$ with $s = 0$, pinning $\kappa$ in terms of $t$ ($t \neq 2$). Pattern $(1, 4)$ yields $600(t+1)(t+4)^2(2t-1) = 0 \implies t = \frac{1}{2}$, violating (6); Pattern $(3, 2)$ yields $g(t) = t^4 + 211 t^3 - 183 t^2 + 4t - 8 = 0$, proved strictly negative on $(-1, \frac{1}{2}]$ and violating (6) via $\frac{40t - t^2 - 4}{2 - t} > \frac{12}{2 - t} > 0$ on $(\frac{1}{2}, 2)$. Airtight.
- **Proposition 2 (Complex Hermitian separation $\operatorname{rank}_{\mathrm{psd}}^{\mathbb{C}}(A) = 3$, L284–296):** $\dim_{\mathbb{R}} \mathcal{H}^2 = 4 < 5 = \operatorname{rank}(A)$ gives $\ge 3$; explicit $\mathbb{Q}(i)$ matrices $H_I, G_K \in \mathcal{H}_+^3$ satisfy $\operatorname{Tr}(H_I G_K) = A_{I, K}$ for all $100$ entries. Airtight.

## 3. Independent Symbolic & Zero-Float Verification

Written and executed from scratch (`sympy` exact over $\mathbb{Q}$ / $\mathbb{Q}(i)$ + `fractions.Fraction`, BEFORE inspecting `verify.py`):
1. **Propositions 1 & 2:** Verified all $100$ real $4 \times 4$ and $100$ complex $3 \times 3$ inner products, all principal PSD minors $\ge 0$, and $\operatorname{rank}(A) = 5$.
2. **Lemma 2:** Solved the full $35$-variable degree-$\le 3$ tangency linear system over $\mathbb{Q}$ directly (confirmed $\dim \mathcal{V} = 6$ spanned by the $6$ explicit polynomials), plus checked all written intermediate equations (L104–107, L115–121, $\det = -1500$).
3. **Lemma 4 (Cases 4A & 4B):** Verified symbolically in $\mathbb{Q}(t, \kappa, a_1..a_4, y_1..y_4)$: L213 rational identity, exact $4 \times 4$ Riemannian Laplacian eq. (12) across all 4 coordinates via verified Sherman–Morrison inverse, Pattern $(1, 4)$ eq. (13) & L259 factorization, Pattern $(3, 2)$ eq. (14) & L264 quartic $100 g(t)$, and L269 rational identity.
4. **Target `verify.py` (inspected post-audit):** Pure stdlib, AST zero-float / zero-complex / zero-`ast.Div` script; ran `.venv/bin/python -B -W error -u targets/fawzi-1407.4095-prob9.1/verify.py` -> `ALL CHECKS PASSED.`

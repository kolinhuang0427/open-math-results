# Disproof of the De Vos–De Baerdemacker (2014) $\Psi$-Landscape and Unitary Sinkhorn Convergence Conjectures

**Target:** `arXiv:1401.7883v2` (*Open Syst. Inf. Dyn.* **21**, 1450013 (2014), `doi:10.1142/S1230161214500139`), Section 2 & Appendix B.

## Main Theorem

For every $n \ge 3$, there exists an explicit Gaussian-rational unitary matrix $U_n \in U(n) \cap \mathbb{Q}(i)^{n \times n}$ whose double coset $\mathcal{D}_n := \mathrm{DU}(n)\, U_n\, \mathrm{DU}(n)$ satisfies:

1. **(Strict intermediate local minimum of $\Psi$):** All row and column sums of $U_n$ are strictly positive rationals, so $U_n$ is a stationary point of $\Psi(\lambda, \rho) = n^2 - |\mathrm{som}(e^{i\lambda} U_n e^{i\rho})|^2$ with
   $$0 < \Psi(U_n) = n^2 - \left(n - 3 + \frac{127}{43}\right)^2 < n^2.$$
   Moreover, $U_n$ is a **strict, non-degenerate (Morse) local minimum** of $\Psi$ on the matrix quotient manifold $\mathcal{D}_n / U(1)$: there exists an explicit neighborhood of $U_n$ in $\mathcal{D}_n$ in which $\Psi(M) > \Psi(U_n)$ for every $M \notin \{e^{i\theta} U_n : \theta \in \mathbb{R}\}$.
   In particular, **both** Section 2's conjecture (*"the third class [$0 < \Psi < n^2$] consists of saddle points. In other words: ... the $\Psi$ landscape has no local minima (nor local maxima)"*) and Appendix B's conjecture (*"all these stationary points are either maxima or saddle points or global minima. In other words: ... no local minima exist"*) are **false** for every $n \ge 3$.

2. **(Failure of alternating unitary Sinkhorn convergence, even with local restarts):** There exists a non-empty open neighborhood $V_n^\circ$ of $U_n$ in $\mathcal{D}_n$ such that for every starting matrix $A_0 \in V_n^\circ$, the De Vos–De Baerdemacker iteration $A_k = L_k A_{k-1} R_k$ stays inside a compact neighborhood of $e^{i\mathbb{R}} U_n$ and converges to $U_n$ itself (not to any unit line-sum matrix), with $\Psi(A_k) \to \Psi(U_n) > 0$. Furthermore, no perturbation $(L, R) \in \mathrm{DU}(n)^2$ sufficiently close to $(I_n, I_n)$ yields $\Psi(L U_n R) < \Psi(U_n)$, so the Section 2 local-perturbation restart step cannot escape $U_n$.

*(Note: The separate existence claim that $\min_{\mathcal{D}_n} \Psi = 0$ — proved non-constructively by Idel & Wolf, `arXiv:1408.5728v3` — is completely consistent with this refutation.)*

---

## 1. Explicit One-Parameter Family and Gaussian-Rational Witness

For any real $a, b$ satisfying $2a^2 + b^2 = 1$ and $0 < b < \frac{1}{3}$ (equivalently $a = \sqrt{(1-b^2)/2} \in (\frac{2}{3}, \frac{1}{\sqrt{2}})$, so $a > 2b > 0$), define
$$U_3(a, b) := \begin{pmatrix} a & a & -b \\ \frac{b + i}{2} & \frac{b - i}{2} & a \\ \frac{b - i}{2} & \frac{b + i}{2} & a \end{pmatrix}.$$

**Concrete Gaussian-rational choice:** Setting $a = \frac{2t}{1+2t^2}$, $b = \frac{1-2t^2}{1+2t^2}$ at $t = \frac{3}{5}$ yields $a = \frac{30}{43}$, $b = \frac{7}{43}$ (note $2a^2 + b^2 = \frac{1800 + 49}{1849} = 1$ and $0 < \frac{7}{43} < \frac{1}{3}$):
$$U_3 := U_3\!\left(\frac{30}{43}, \frac{7}{43}\right) = \frac{1}{86}\begin{pmatrix} 60 & 60 & -14 \\ 7 + 43i & 7 - 43i & 60 \\ 7 - 43i & 7 + 43i & 60 \end{pmatrix} \in \mathbb{Q}(i)^{3\times 3}.$$

For every $n \ge 3$, define the block-diagonal extension
$$U_n := U_3 \oplus I_{n-3} \in \mathbb{Q}(i)^{n\times n}.$$

### Unitarity of $U_3(a, b)$ (and hence $U_n$)

Denoting rows of $U_3(a, b)$ by $u_0, u_1, u_2$:
- $\|u_0\|_2^2 = a^2 + a^2 + b^2 = 2a^2 + b^2 = 1$.
- $\|u_1\|_2^2 = \|u_2\|_2^2 = \frac{b^2+1}{4} + \frac{b^2+1}{4} + a^2 = \frac{2a^2+b^2+1}{2} = 1$.
- $\langle u_0, u_1 \rangle = \langle u_0, u_2 \rangle = a\cdot \frac{b-i}{2} + a\cdot \frac{b+i}{2} - ba = ab - ab = 0$.
- $\langle u_1, u_2 \rangle = \frac{b+i}{2}\cdot\frac{b+i}{2} + \frac{b-i}{2}\cdot\frac{b-i}{2} + a^2 = \frac{(b^2-1+2bi)+(b^2-1-2bi)}{4} + a^2 = \frac{2a^2+b^2-1}{2} = 0$.

Hence $U_3(a, b) \in U(3)$, and $U_n = U_3 \oplus I_{n-3} \in U(n)$.

### Line Sums, Stationarity, and Potential Value

For $U_3(a, b)$:
- Row sums: $r = (r_0, r_1, r_2) = (2a - b,\, a + b,\, a + b) \in \mathbb{R}_{>0}^3$ (since $a > 2b > 0$).
- Column sums: $c = (c_0, c_1, c_2) = (a + b,\, a + b,\, 2a - b) \in \mathbb{R}_{>0}^3$.
- Matrix sum: $S := \mathrm{som}(U_3(a, b)) = 4a + b > 0$.

We verify $0 < S < 3$: since $b > 0$ and $a > 0$, $S > 0$. For the upper bound, define $g(b) := 4\sqrt{(1-b^2)/2} + b$ on $[0, 1/3]$. Its derivative is
$$g'(b) = 1 - \frac{2b}{\sqrt{(1-b^2)/2}} = 1 - \frac{2b}{a} > 0 \qquad \text{for } b \in (0, 1/3),$$
because $2b < a \iff 4b^2 < \frac{1-b^2}{2} \iff 9b^2 < 1 \iff b < \frac{1}{3}$. Since $g(1/3) = 4\cdot\frac{2}{3} + \frac{1}{3} = 3$ and $g$ is strictly increasing on $[0, 1/3]$, we have $2\sqrt{2} < S < 3$, and thus $0 < \Psi(U_3(a, b)) = 9 - S^2 < 1 < 9$.

For $U_3 = U_3(\frac{30}{43}, \frac{7}{43})$:
$$r = \left(\frac{53}{43}, \frac{37}{43}, \frac{37}{43}\right), \quad c = \left(\frac{37}{43}, \frac{37}{43}, \frac{53}{43}\right), \quad S = \frac{127}{43}, \quad \Psi(U_3) = 9 - \frac{127^2}{43^2} = \frac{512}{1849} \in (0, 9).$$

For $U_n = U_3 \oplus I_{n-3}$ ($n \ge 3$):
- All row sums lie in $\{\frac{53}{43}, \frac{37}{43}, 1\} \subset \mathbb{R}_{>0}$, and all column sums lie in $\{\frac{37}{43}, \frac{53}{43}, 1\} \subset \mathbb{R}_{>0}$.
- Matrix sum: $S_n := S + (n - 3) = n - \frac{2}{43} \in (0, n)$ (since $n \ge 3 > \frac{2}{43}$).
- Potential: $\Psi(U_n) = n^2 - S_n^2 = \frac{4}{43}n - \frac{4}{1849} \in (0, n^2)$.

Because all row and column sums are real (so $t_j = e_j = 0$ for all $j$ in Appendix B's notation), $U_n$ satisfies the first-order stationarity equations $pt_j - qs_j = 0$ and $pe_j - qd_j = 0$.

---

## 2. Exact Second-Order Expansion and Strict Positive-Definite Hessian

Let $A \in U(n)$ have all real row sums $r_j \in \mathbb{R}$, all real column sums $c_k \in \mathbb{R}$, and matrix sum $S = \sum_j r_j = \sum_k c_k > 0$. For $(\lambda, \rho) \in \mathbb{R}^n \times \mathbb{R}^n$, define
$$f_A(\lambda, \rho) := \Psi(\lambda, \rho) = n^2 - \left|\sum_{j,k=0}^{n-1} e^{i(\lambda_j + \rho_k)} A_{jk}\right|^2.$$

### General Hessian Formula

For fixed $(\lambda, \rho) \in \mathbb{R}^{2n}$ and $\varepsilon \in \mathbb{R}$, expand $e^{i\varepsilon(\lambda_j+\rho_k)} = 1 + i\varepsilon(\lambda_j+\rho_k) - \frac{\varepsilon^2}{2}(\lambda_j+\rho_k)^2 + O(\varepsilon^3)$:
$$\mathrm{som}(e^{i\varepsilon\lambda} A e^{i\varepsilon\rho}) = S + i\varepsilon L(\lambda, \rho) - \frac{\varepsilon^2}{2} \sum_{j,k} (\lambda_j + \rho_k)^2 A_{jk} + O(\varepsilon^3),$$
where $L(\lambda, \rho) := \sum_j r_j \lambda_j + \sum_k c_k \rho_k \in \mathbb{R}$. Since $S, L(\lambda, \rho) \in \mathbb{R}$, taking the squared modulus yields
$$\left|\mathrm{som}(e^{i\varepsilon\lambda} A e^{i\varepsilon\rho})\right|^2 = S^2 + \varepsilon^2 \Big(L(\lambda, \rho)^2 - S\, H_A(\lambda, \rho)\Big) + O(\varepsilon^3),$$
where
$$H_A(\lambda, \rho) := \mathrm{Re}\sum_{j,k} (\lambda_j + \rho_k)^2 A_{jk} = \sum_j r_j \lambda_j^2 + \sum_k c_k \rho_k^2 + 2\sum_{j,k} \lambda_j (\mathrm{Re}\,A_{jk}) \rho_k.$$
Hence $f_A(\varepsilon\lambda, \varepsilon\rho) = (n^2 - S^2) + \varepsilon^2 S\, \mathcal{Q}_A(\lambda, \rho) + O(\varepsilon^3)$, where
$$\mathcal{Q}_A(\lambda, \rho) := H_A(\lambda, \rho) - \frac{L(\lambda, \rho)^2}{S}.$$

Notice that $\mathcal{Q}_A$ is invariant under uniform phase shifts $\lambda \mapsto \lambda + s\mathbf{1}_n$, $\rho \mapsto \rho + p\mathbf{1}_n$, because $e^{i(s+p)} B$ has the same $|\mathrm{som}|$ as $B$.

### Exact Four-Square Formula for $U_3(a, b)$

For any $(\lambda, \rho) \in \mathbb{R}^3 \times \mathbb{R}^3$, set
$$s := \frac{\lambda_1 + \lambda_2}{2}, \quad p := \frac{\rho_0 + \rho_1}{2}, \quad X := \lambda_0 - s, \quad Y := \rho_2 - p, \quad t := \frac{\lambda_1 - \lambda_2}{2}, \quad q := \frac{\rho_0 - \rho_1}{2}.$$
Shifting by $(-s\mathbf{1}_3, -p\mathbf{1}_3)$ yields $\tilde\lambda = (X, t, -t)$ and $\tilde\rho = (q, -q, Y)$. Computing each term directly:
- $\sum_j r_j \tilde\lambda_j^2 = (2a-b)X^2 + (a+b)t^2 + (a+b)t^2 = (2a-b)X^2 + 2(a+b)t^2$.
- $\sum_k c_k \tilde\rho_k^2 = (a+b)q^2 + (a+b)q^2 + (2a-b)Y^2 = 2(a+b)q^2 + (2a-b)Y^2$.
- Using $\mathrm{Re}\,U_3(a, b) = \begin{pmatrix} a & a & -b \\ b/2 & b/2 & a \\ b/2 & b/2 & a \end{pmatrix}$:
  $$\tilde\lambda^\top (\mathrm{Re}\,U_3(a, b)) \tilde\rho = X(aq - aq - bY) + t\!\left(\frac{b}{2}q - \frac{b}{2}q + aY\right) - t\!\left(\frac{b}{2}q - \frac{b}{2}q + aY\right) = -bXY.$$
- $L(\tilde\lambda, \tilde\rho) = (2a-b)X + (a+b)(t-t) + (a+b)(q-q) + (2a-b)Y = (2a-b)(X+Y)$.

Substituting these four terms into $\mathcal{Q}_{U_3(a,b)}$ and applying $X^2 + Y^2 = \frac{1}{2}((X-Y)^2 + (X+Y)^2)$, $2XY = \frac{1}{2}((X+Y)^2 - (X-Y)^2)$:
$$\begin{aligned}
\mathcal{Q}_{U_3(a,b)}(\lambda, \rho) &= 2(a+b)(t^2+q^2) + (2a-b)(X^2+Y^2) - 2bXY - \frac{(2a-b)^2}{4a+b}(X+Y)^2 \\
&= 2(a+b)(t^2+q^2) + a(X-Y)^2 + \left(a - b - \frac{(2a-b)^2}{4a+b}\right)(X+Y)^2 \\
&= 2(a+b)(t^2+q^2) + a(X-Y)^2 + \frac{b(a-2b)}{4a+b}(X+Y)^2,
\end{aligned}$$
since $(a-b)(4a+b) - (2a-b)^2 = (4a^2 - 3ab - b^2) - (4a^2 - 4ab + b^2) = b(a-2b)$.

For $0 < b < \frac{1}{3}$ (so $a > 2b > 0$), all three coefficients are strictly positive:
$$2(a+b) > 0, \qquad a > 0, \qquad \frac{b(a-2b)}{4a+b} > 0.$$
For $U_3 = U_3(\frac{30}{43}, \frac{7}{43})$, they are $\frac{74}{43}, \frac{30}{43}, \frac{112}{5461}$ (times $S = \frac{127}{43}$ for $\frac{1}{2}D^2 f_{U_3}$). Moreover, $(t, q, X, Y) = 0 \iff \lambda_0=\lambda_1=\lambda_2=s$ and $\rho_0=\rho_1=\rho_2=p \iff e^{i\lambda} U_3 e^{i\rho} = e^{i(s+p)} U_3$.

### Extension to All $n \ge 3$

For $U_n = U_3(a, b) \oplus I_{n-3}$ ($n \ge 3$), keep $s, p, X, Y, t, q$ as above and define $w_m := (\lambda_m - s) + (\rho_m - p)$ for $m = 3, \dots, n-1$, $u := (2a-b)(X+Y)$, and $S_n := S + (n-3)$. Shifting by $(-s\mathbf{1}_n, -p\mathbf{1}_n)$ leaves the $3\times 3$ block contribution unchanged, while each diagonal entry $(U_n)_{mm} = 1$ ($m \ge 3$) contributes $(\tilde\lambda_m + \tilde\rho_m)^2 = w_m^2$ to $H_{U_n}$ and $w_m$ to $L$. Therefore:
$$\begin{aligned}
\mathcal{Q}_{U_n}(\lambda, \rho) &= \mathcal{Q}_{U_3(a,b)}(\lambda_{0..2}, \rho_{0..2}) + \frac{u^2}{S} + \sum_{m=3}^{n-1} w_m^2 - \frac{\left(u + \sum_{m=3}^{n-1} w_m\right)^2}{S + n - 3} \\
&= \mathcal{Q}_{U_3(a,b)}(\lambda_{0..2}, \rho_{0..2}) + \frac{1}{S(S+n-3)}\sum_{m=3}^{n-1} (u - S w_m)^2 + \frac{1}{S+n-3}\sum_{3 \le m < \ell \le n-1} (w_m - w_\ell)^2.
\end{aligned}$$
The algebraic identity holds term-by-term (coefficients of $u^2$, $w_m^2$, $uw_m$, $w_mw_\ell$ are $\frac{n-3}{S(S+n-3)} = \frac{1}{S}-\frac{1}{S+n-3}$, $\frac{S+n-4}{S+n-3} = 1-\frac{1}{S+n-3}$, $-\frac{2}{S+n-3}$, $-\frac{2}{S+n-3}$).

Hence $\mathcal{Q}_{U_n}(\lambda, \rho) \ge 0$ for all $(\lambda, \rho) \in \mathbb{R}^{2n}$, with equality iff $t = q = X = Y = 0$ (which forces $u = 0$) and $u - S w_m = 0$ (hence $w_m = 0$ for all $m \ge 3$). Let $\mathcal{S}_n := \{(\lambda, \rho) \in \mathbb{R}^{2n} : \lambda_0=\lambda_1=\lambda_2, \rho_0=\rho_1=\rho_2, \lambda_m + \rho_m = \lambda_0 + \rho_0\ \forall m \ge 3\}$. Then $\ker(\mathcal{Q}_{U_n}) = \mathcal{S}_n$, which is **precisely** the Lie algebra of the stabilizer of the projective matrix $[U_n] \in U(n)/U(1)$ under the smooth action of $G_n := \mathrm{DU}(n) \times \mathrm{DU}(n)$ given by $(L, R) \cdot [M] = [LMR]$ (since all entries of $U_3(a, b)$ are non-zero — for $U_3$, every entry has modulus $\ge \frac{7}{43} > 0$ — so $L U_n R = e^{i\theta} U_n$ iff $L_{00}=L_{11}=L_{22}$, $R_{00}=R_{11}=R_{22}$, $L_{00}R_{00}=e^{i\theta}$, and $L_{mm}R_{mm}=e^{i\theta}$ for all $m \ge 3$).

Consequently, the matrix double coset quotient $\mathcal{M}_n := \mathcal{D}_n / U(1)$ is a compact embedded smooth submanifold of $U(n)/U(1)$ of dimension $2n - (n - 1) = n + 1$, and $\Psi : \mathcal{M}_n \to \mathbb{R}$ is a smooth function whose differential vanishes at $[U_n]$ and whose Hessian at $[U_n]$ is **strictly positive definite** on the entire $(n+1)$-dimensional tangent space $T_{[U_n]}\mathcal{M}_n$. By Taylor's theorem (the second-derivative test for non-degenerate critical points on a manifold), $[U_n]$ is a **strict, isolated local minimum** of $\Psi$ on $\mathcal{M}_n$ and an **isolated critical point** of $\Psi$ on $\mathcal{M}_n$.

---

## 3. Failure of Alternating Unitary Sinkhorn Convergence (All $n \ge 3$)

Let $\mathcal{O}_n := \{e^{i\theta} U_n : \theta \in \mathbb{R}\} \subset \mathcal{D}_n$ denote the global-phase orbit of $U_n$, and let $T_{\mathrm{row}}(M) := L(M) M$, $T_{\mathrm{col}}(M) := M R(M)$, and $T(M) := T_{\mathrm{col}}(T_{\mathrm{row}}(M))$ denote the exact De Vos–De Baerdemacker row-phase step, column-phase step, and full iteration on $\mathcal{D}_n$.

1. **Smoothness and fixed point:** Every row and column sum of $U_n$ is strictly positive (at least $\frac{37}{43} > 0$). Thus there exists $\delta > 0$ such that on the compact neighborhood $K := \{M \in \mathcal{D}_n : \mathrm{dist}(M, \mathcal{O}_n) \le \delta\}$ (using Frobenius distance $\mathrm{dist}(M, \mathcal{O}_n) := \min_\theta \|M - e^{i\theta} U_n\|_F$):
   - Every row sum and every column sum of every $M \in K$ has modulus $\ge \frac{1}{2} > 0$, so $T_{\mathrm{row}}$, $T_{\mathrm{col}}$, and $T$ are smooth (hence continuous) on $K$ and satisfy $T_{\mathrm{row}}(e^{i\theta} U_n) = U_n$ and $T_{\mathrm{col}}(U_n) = U_n$;
   - $[U_n]$ is the **unique** minimizer of $\Psi$ on $K/U(1)$ and the **unique** critical point of $\Psi$ on $K/U(1)$ (by Section 2, shrinking $\delta$ if needed).

2. **Positively invariant trapping neighborhood:** Since $T_{\mathrm{row}}(\mathcal{O}_n) = \{U_n\} \subset \mathcal{O}_n$ and $T_{\mathrm{col}}(\mathcal{O}_n) = \{U_n\} \subset \mathcal{O}_n$, continuity yields $\delta_0 \in (0, \delta)$ such that
   $$M \in B_{\delta_0}(\mathcal{O}_n) \implies T_{\mathrm{row}}(M) \in K \quad \text{and} \quad T_{\mathrm{col}}(M) \in K,$$
   where $B_{\delta_0}(\mathcal{O}_n) := \{M \in \mathcal{D}_n : \mathrm{dist}(M, \mathcal{O}_n) < \delta_0\}$.
   Since $K \setminus B_{\delta_0}(\mathcal{O}_n)$ is compact and disjoint from $\mathcal{O}_n$, we have
   $$\eta_0 := \min_{M \in K \setminus B_{\delta_0}(\mathcal{O}_n)} \big(\Psi(M) - \Psi(U_n)\big) > 0.$$
   Set $\eta := \eta_0 / 2 > 0$ and define the compact neighborhood
   $$V_n := \{M \in K : \Psi(M) \le \Psi(U_n) + \eta\}.$$
   Then $V_n \subset B_{\delta_0}(\mathcal{O}_n)$ (since every point of $K \setminus B_{\delta_0}(\mathcal{O}_n)$ has $\Psi \ge \Psi(U_n) + \eta_0 > \Psi(U_n) + \eta$), and $V_n$ contains the non-empty open neighborhood $V_n^\circ := \{M \in \mathrm{int}(K) : \Psi(M) < \Psi(U_n) + \eta\}$ of $U_n$ in $\mathcal{D}_n$.

   For any $M \in V_n$: since $M \in B_{\delta_0}(\mathcal{O}_n)$, we have $T_{\mathrm{row}}(M) \in K$; by the triangle inequality, $|\mathrm{som}(T_{\mathrm{row}}(M))| = \sum_a |r_a(M)| \ge |\sum_a r_a(M)| = |\mathrm{som}(M)|$, so $\Psi(T_{\mathrm{row}}(M)) \le \Psi(M) \le \Psi(U_n) + \eta$; hence $T_{\mathrm{row}}(M) \in V_n \subset B_{\delta_0}(\mathcal{O}_n)$. Applying the exact same argument to $T_{\mathrm{col}}$ gives $T(M) = T_{\mathrm{col}}(T_{\mathrm{row}}(M)) \in V_n$. Thus $V_n$ is positively invariant under $T_{\mathrm{row}}$, $T_{\mathrm{col}}$, and $T$.

3. **Convergence to $U_n$ with $\Psi(U_n) > 0$:** Take any starting matrix $A_0 \in V_n^\circ$. By positive invariance, $A_k = T^k(A_0) \in V_n$ for all $k \ge 0$, and the non-increasing sequence $\Psi(A_k)$ is bounded below by $\Psi(U_n)$, so $\Psi(A_k) \to \psi_* \ge \Psi(U_n)$. Let $A_* \in V_n$ be any subsequential limit of $(A_k)$ (which exists by compactness of $V_n$). By continuity of $T_{\mathrm{row}}, T_{\mathrm{col}}, \Psi$ on $V_n$:
   $$\psi_* = \Psi(T(A_*)) \le \Psi(T_{\mathrm{row}}(A_*)) \le \Psi(A_*) = \psi_*,$$
   so both inequalities are equalities. Since every row sum $r_a(A_*)$ is non-zero, $\sum_a |r_a(A_*)| = |\sum_a r_a(A_*)|$ forces all row sums of $A_*$ to share a single argument $\theta \in \mathbb{R}$, so $L(A_*) = e^{-i\theta} I_n$ and $T_{\mathrm{row}}(A_*) = e^{-i\theta} A_*$ has strictly positive real row sums and strictly positive real matrix sum $\mathrm{som}(T_{\mathrm{row}}(A_*)) > 0$. Likewise, equality in $\sum_b |c_b(T_{\mathrm{row}}(A_*))| = |\sum_b c_b(T_{\mathrm{row}}(A_*))|$ with all column sums non-zero forces all column sums of $T_{\mathrm{row}}(A_*)$ to share a single argument $\phi$; since their sum is strictly positive real, $\phi = 0$. Therefore all row and column sums of $T_{\mathrm{row}}(A_*) = e^{-i\theta} A_*$ are strictly positive real, so all row and column sums of $A_*$ share argument $\theta$, making $[A_*]$ a critical point of $\Psi$ in $K/U(1)$.

   By uniqueness of the critical point in $K/U(1)$, $A_* \in \mathcal{O}_n$, hence $\psi_* = \Psi(U_n)$ and $\mathrm{dist}(A_k, \mathcal{O}_n) \to 0$. Since for every $k \ge 1$ the column-phase step guarantees $\mathrm{som}(A_k) = \sum_b |c_b(T_{\mathrm{row}}(A_{k-1}))| \in \mathbb{R}_{>0}$, every subsequential limit $A_*$ also satisfies $\mathrm{som}(A_*) \ge \frac{1}{2} > 0$, uniquely fixing $\theta = 0$ and thus $A_* = U_n$. Hence $A_k \to U_n$ in matrix norm with $\Psi(A_k) \to \Psi(U_n) > 0$.

4. **Failure of local perturbation restarts:** Since $\Psi(M) > \Psi(U_n)$ for all $M \in K \setminus \mathcal{O}_n$, and the map $(L, R) \mapsto L U_n R$ is continuous with $I_n U_n I_n = U_n$, there exists $\gamma > 0$ such that for every $L, R \in \mathrm{DU}(n)$ with $\|L - I_n\| < \gamma$ and $\|R - I_n\| < \gamma$, we have $L U_n R \in V_n^\circ$ — so $\Psi(L U_n R) \ge \Psi(U_n)$ (strictly unless $L U_n R \in \mathcal{O}_n$), and restarting the iteration from $L U_n R$ converges right back to $U_n$.

## 4. Explicit Effective Radius (Verification Note)

For $U_3 = U_3(\frac{30}{43}, \frac{7}{43})$ and any nonzero non-gauge perturbation $(\tilde\lambda, \tilde\rho) = ((X, t, -t), (q, -q, Y))$ with $v := (t, q, X, Y) \in \mathbb{R}^4$:
- Exact lower bound on the quadratic term:
  $$S\, \mathcal{Q}_{U_3}(\tilde\lambda, \tilde\rho) \ge \frac{127}{43} \cdot \frac{112}{5461}\big(t^2 + q^2 + (X-Y)^2 + (X+Y)^2\big) = \frac{112}{1849}(t^2 + q^2 + 2X^2 + 2Y^2) \ge \frac{112}{1849}\|v\|_2^2.$$
- Exact upper bound on the cubic+ remainder of $S\,\mathcal{Q}_{U_3}(v) - (\Psi(\tilde\lambda, \tilde\rho) - \Psi(0, 0))$: using $|e^{i\phi} - (1 + i\phi - \frac{1}{2}\phi^2)| \le \frac{|\phi|^3}{6}$, writing $\mathrm{som}(e^{i\tilde\lambda} U_3 e^{i\tilde\rho}) - S = iL - \frac{1}{2}(Z_r + iI_2) + R_3$ with $|R_3| \le \frac{1}{6}\sum_{j,k} |\tilde\lambda_j + \tilde\rho_k|^3 |U_{3,jk}|$, and bounding all 8 higher-order terms
  $$2S|R_3| + |L||I_2| + 2|L||R_3| + \tfrac{1}{4}Z_r^2 + \tfrac{1}{4}I_2^2 + |Z_r||R_3| + |I_2||R_3| + |R_3|^2$$
  gives an explicit rational ball $\|v\|_2 \le r_0 = \frac{1}{1000}$ (verified completely without floats in `verify.py`) on which $\Psi(\tilde\lambda, \tilde\rho) - \Psi(0, 0) > \frac{1}{2}\cdot\frac{112}{1849}\|v\|_2^2 > 0$.

Thus the strict local minimum at $U_3$ is even certified with an explicit rational radius $r_0 = \frac{1}{1000}$!

*(Empirical supplement — not needed for the proof: floating-point experiments in `notes` indicate that for $U_3$, $200/200$ random phase perturbations of radius $\varepsilon \in \{0.05, 0.1, 0.2, 0.3, 0.5\}$, $158/200$ of radius $1.0$, single-entry perturbations $(L_0)_{00} = e^{i\alpha}$ for $\alpha \in \{0.1, 0.3, 0.5, 0.8, 1.0\}$, and $355/2000$ (`17.8%`) of Haar-random initializations on $\mathcal{D}_3$ converge to $U_3$ with $\Psi = \frac{512}{1849}$, confirming a large macroscopic basin of attraction.)*

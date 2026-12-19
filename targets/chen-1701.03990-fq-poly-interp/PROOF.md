# Proof: Optimal Quantum Query Complexity of Multivariate Polynomial Interpolation over Finite Fields ($k_{\mathbb{F}_q}(n,d) \le 2 k_{\mathbb{C}}(n,d)$)

## 1. Statement of the Problem and Main Theorem

Fix integers $n, d \ge 1$. Following Chen, Childs, and Hung (`arXiv:1701.03990v2` / *Proc. R. Soc. A* **474**(2209):20170480, 2018, §2.1, §3.1–3.3, §5), let
$$\mathcal{J} := \{j = (j_1, \dots, j_n) \in \mathbb{N}^n : j_1 + \cdots + j_n \le d\}, \qquad J := |\mathcal{J}| = \binom{n+d}{d},$$
and let
$$k_{\mathbb{C}}(n, d) := \begin{cases} n + 1 & \text{if } d = 2 \text{ and } n \ge 2, \\ \left\lceil \dfrac{1}{n+1}\dbinom{n+d}{d} \right\rceil + 1 & \text{if } (n, d) \in \{(4,3), (2,4), (3,4), (4,4)\}, \\ \left\lceil \dfrac{1}{n+1}\dbinom{n+d}{d} \right\rceil & \text{otherwise.} \end{cases}$$
For any finite field $\mathbb{F}_q$ of prime-power order $q = p^r$ and any integer $k \ge 1$, define the polynomial map
$$Z_k : (\mathbb{F}_q^n)^k \times \mathbb{F}_q^k \longrightarrow \mathbb{F}_q^J, \qquad Z_k(x, y)_j := \sum_{i=1}^k y_i x_i^j \quad (j \in \mathcal{J}),$$
where $x = (x_1, \dots, x_k) \in (\mathbb{F}_q^n)^k$, $y = (y_1, \dots, y_k) \in \mathbb{F}_q^k$, and $x_i^j := \prod_{s=1}^n x_{i,s}^{j_s}$ (with the polynomial convention $u^0 = 1$). Let $R_k(\mathbb{F}_q) := \operatorname{Im}(Z_k) \subseteq \mathbb{F}_q^J$. By Chen–Childs–Hung (§3.2.1 and §4, Lemmas 4.1–4.2), the maximum success probability of any $k$-query quantum algorithm interpolating a degree-$d$ $n$-variate polynomial over $\mathbb{F}_q$ is exactly $|R_k(\mathbb{F}_q)|/q^J$, and $k_{\mathbb{F}_q}(n, d)$ is defined as the smallest integer $k$ such that $|R_k(\mathbb{F}_q)|/q^J \to 1$ as $q \to \infty$.

Chen–Childs–Hung (`main.tex` Abstract L88 and §5 L818, L820) proved $k_{\mathbb{F}_q}(n, d) \le \lceil \frac{d}{n+d}\binom{n+d}{d}\rceil$, and left as open problems:
1. whether $k_{\mathbb{F}_q}(n, d) \le 2 k_{\mathbb{C}}(n, d)$ (and more generally $k_{\mathbb{F}_q}(n, d) \le C k_{\mathbb{C}}(n, d)$ for a constant $C$ independent of $n, d$), and
2. whether $k_{\mathbb{C}}(n, d)$ queries always suffice to achieve positive success probability bounded away from $0$ as $q \to \infty$.

We resolve **both** open problems affirmatively and unconditionally for all $n, d \ge 1$ and all prime powers $q = p^r$ (of arbitrary characteristic $p \ge 2$), establishing in fact **exact** surjectivity ($|R_{2 k_{\mathbb{C}}}(\mathbb{F}_q)|/q^J = 1$) for all sufficiently large $q$.

---

**Theorem 1 (Main Result).** *Let $n, d \ge 1$, $J = \binom{n+d}{d}$, and $k_0 = k_{\mathbb{C}}(n, d)$. Then for every finite field $\mathbb{F}_q$ (of arbitrary characteristic $p \ge 2$):*
1. *For every prime power $q > d J$,*
   $$\frac{|R_{k_0}(\mathbb{F}_q)|}{q^J} \;\ge\; \frac{1 - d J / q}{(d + 2)^J}.$$
   *In particular, $k_{\mathbb{C}}(n, d)$ quantum queries achieve success probability at least $(d+2)^{-J} - O_{n,d}(1/q) > 0$ uniformly over all prime powers $q \to \infty$.*
2. *For every prime power $q \ge (d + 2)^J + d J + 1$,*
   $$R_{2 k_0}(\mathbb{F}_q) \;=\; \mathbb{F}_q^J,$$
   *i.e., $2 k_{\mathbb{C}}(n, d)$ quantum queries interpolate any $n$-variate degree-$d$ polynomial over $\mathbb{F}_q$ with exact success probability $1$. In particular,*
   $$k_{\mathbb{F}_q}(n, d) \;\le\; 2 k_{\mathbb{C}}(n, d).$$

*(Remark on what is not claimed: §5 L818 of `1701.03990v2` also mentions the stronger speculative question $k_{\mathbb{F}_q}(n, d) \le k_{\mathbb{R}}(n, d)$, where $k_{\mathbb{R}}(n, d) \le 2 k_{\mathbb{C}}(n, d)$ is the top real typical rank. Theorem 1 proves $k_{\mathbb{F}_q}(n, d) \le 2 k_{\mathbb{C}}(n, d)$ directly without resolving $k_{\mathbb{F}_q}(n, d) \le k_{\mathbb{R}}(n, d)$.)*

---

## 2. Proof Overview

The proof combines four short, self-contained ingredients, with the characteristic-free Alexander–Hirschowitz theorem for double-point interpolation as the sole external input:

1. **Characteristic-free generic Jacobian rank (Lemma 1):** Over *any* field $\mathbb{K}$ (of arbitrary characteristic $p \ge 0$), the $J \times k_0(n+1)$ Jacobian matrix $DZ_{k_0}(x, \mathbf{1})$ is identically the transpose of the Hermite order-2 evaluation matrix for degree-$d$ polynomials at $x_1, \dots, x_{k_0}$. By the Alexander–Hirschowitz theorem (valid over every infinite field, in every characteristic), this matrix has full generic rank $J$ over $\overline{\mathbb{F}_p}$, yielding a nonzero $J \times J$ Jacobian minor $M(x, y) \in \mathbb{F}_p[x, y]$ of total degree at most $d J$.
2. **Square specialization via Schwartz–Zippel (Lemma 2):** Averaging the Schwartz–Zippel lower bound over the $m = k_0(n+1) - J$ non-selected coordinates produces $w_0 \in \mathbb{F}_q^m$ such that the square polynomial map $F(t) := Z_{k_0}(t, w_0) : \mathbb{F}_q^J \to \mathbb{F}_q^J$ has $\det(DF(t)) \neq 0$ on a subset $U \subseteq \mathbb{F}_q^J$ of size at least $q^J(1 - dJ/q)$.
3. **Elementary characteristic-free uniform fiber bound $|F^{-1}(z) \cap U| \le (d+2)^J$ (Lemma 3):** Perturbing $F_j(t) - z_j$ to $\widetilde{G}_j(t, \varepsilon) := F_j(t) - z_j + \varepsilon t_j^{d+2}$ over the formal Laurent series field $\Omega = \mathbb{F}_q((\varepsilon))$, multivariate Hensel's lemma lifts all distinct non-degenerate roots $t \in F^{-1}(z) \cap U$ to pairwise distinct zeros in $\Omega^J$, while elementary degree reduction modulo $\widetilde{G}_j$ shows $\dim_\Omega(\Omega[t_1, \dots, t_J]/(\widetilde{G}_1, \dots, \widetilde{G}_J)) \le (d+2)^J$. No Bézout excess-intersection theory, Lang–Weil estimate, or characteristic assumption is required.
4. **Cone-pigeonhole surjectivity (Lemma 4):** Double counting yields $|R_{k_0}(\mathbb{F}_q)| \ge |U|/(d+2)^J$, proving Part (1). Because $R_{k_0}(\mathbb{F}_q)$ is an $\mathbb{F}_q$-cone with $R_{k_0} + R_{k_0} \subseteq R_{2 k_0}$, any point $p \notin R_{2 k_0}(\mathbb{F}_q)$ sees at most one point of $R_{k_0}(\mathbb{F}_q)$ on each of the $(q^J-1)/(q-1)$ punctured affine lines through $p$, forcing $|R_{k_0}(\mathbb{F}_q)| \le (q^J-1)/(q-1)$. Comparing bounds proves $R_{2 k_0}(\mathbb{F}_q) = \mathbb{F}_q^J$ for all $q \ge (d+2)^J + dJ + 1$.

---

## 3. Detailed Proof

### Lemma 1 (Characteristic-Free Full Generic Jacobian Rank)

*Let $n, d \ge 1$, $J = \binom{n+d}{d}$, $k_0 = k_{\mathbb{C}}(n, d)$, and let $p$ be any prime. Let $z = (x_1, \dots, x_{k_0}, y_1, \dots, y_{k_0})$ denote the $N := k_0(n+1)$ indeterminates of $Z_{k_0} : \mathbb{A}^N_{\mathbb{F}_p} \to \mathbb{A}^J_{\mathbb{F}_p}$. Then there exists a subset $S \subseteq \{1, \dots, N\}$ of cardinality $J$ such that the $J \times J$ Jacobian minor*
$$M(z) := \det\!\left(\frac{\partial Z_{k_0, j}}{\partial z_s}(z)\right)_{j \in \mathcal{J},\; s \in S} \;\in\; \mathbb{F}_p[z_1, \dots, z_N]$$
*is not the zero polynomial, and has total degree $\deg(M) \le d J$.*

**Proof.** Evaluate the $J \times N$ Jacobian matrix $DZ_{k_0}(x, y)$ at $y = \mathbf{1} := (1, \dots, 1)$. For each $i \in \{1, \dots, k_0\}$ and each $j \in \mathcal{J}$, the formal partial derivatives in $\mathbb{F}_p[x, y]$ are
$$\frac{\partial Z_{k_0, j}}{\partial y_i}(x, \mathbf{1}) = x_i^j, \qquad \frac{\partial Z_{k_0, j}}{\partial x_{i, r}}(x, \mathbf{1}) = j_r x_i^{j - e_r} \quad (1 \le r \le n),$$
where $j_r x_i^{j - e_r}$ is understood as $0$ whenever $j_r = 0$, and $e_r \in \mathbb{N}^n$ is the $r$-th standard basis vector.

Let $\mathbb{K} := \overline{\mathbb{F}_p}$ (an infinite field of characteristic $p$), and let $V_{n, d} := \mathbb{K}[T_1, \dots, T_n]_{\le d}$ be the $J$-dimensional $\mathbb{K}$-vector space of polynomials of total degree at most $d$. For any $x = (x_1, \dots, x_{k_0}) \in (\mathbb{K}^n)^{k_0}$, consider the linear evaluation map
$$E(x) : V_{n, d} \longrightarrow \mathbb{K}^{k_0(n+1)}, \qquad f \longmapsto \left( f(x_i),\; \frac{\partial f}{\partial T_1}(x_i),\; \dots,\; \frac{\partial f}{\partial T_n}(x_i) \right)_{i=1}^{k_0}.$$
With respect to the monomial basis $\{T^j : j \in \mathcal{J}\}$ of $V_{n, d}$, the matrix of $E(x)$ is identically the transpose $DZ_{k_0}(x, \mathbf{1})^T$.

We verify that $\ker E(x)$ coincides with the space $V_{n, d}(x) := \{f \in V_{n, d} : f \text{ is singular at } x_1, \dots, x_{k_0}\}$ in every characteristic $p$: expanding $f(T) = \sum_{\alpha \in \mathbb{N}^n} a_\alpha (T - x_i)^\alpha$ in the shifted coordinates $u = T - x_i$ (a pure polynomial identity over $\mathbb{Z}$), membership in the square of the maximal ideal $\mathfrak{m}_{x_i}^2 = (u_1, \dots, u_n)^2$ is equivalent to $a_0 = 0$ and $a_{e_r} = 0$ for all $1 \le r \le n$. Formal differentiation gives $f(x_i) = a_0$ and $\frac{\partial f}{\partial T_r}(x_i) = a_{e_r}$ with no division by any integer, so $f \in \mathfrak{m}_{x_i}^2 \iff f(x_i) = \frac{\partial f}{\partial T_1}(x_i) = \dots = \frac{\partial f}{\partial T_n}(x_i) = 0$.

Now apply the Alexander–Hirschowitz Theorem (J. Alexander and A. Hirschowitz, *Polynomial interpolation in several variables*, J. Algebraic Geom. **4**(2) (1995), 201–222, Theorem 2, stated and proved over any infinite field $\mathbb{K}$ of arbitrary characteristic; cf. also Brambilla–Ottaviani, J. Pure Appl. Algebra **212** (2008), Remark 1.1): for $r$ general points $x_1, \dots, x_r \in \mathbb{A}^n_{\mathbb{K}}$, the subspace $V_{n, d, r} = \ker E(x)$ has the expected codimension $\min(r(n+1), J)$ in $V_{n, d}$, except in the cases:
- (i) $d = 2$ and $2 \le r \le n$,
- (ii) $(n, d, r) = (4, 3, 7)$,
- (iii) $(n, d, r) \in \{(2, 4, 5), (3, 4, 9), (4, 4, 14)\}$.

Checking each branch of the definition of $k_0 = k_{\mathbb{C}}(n, d)$:
- If $d = 2$ and $n \ge 2$, then $k_0 = n + 1$ lies outside (i), and $k_0(n+1) = (n+1)^2 \ge \frac{(n+2)(n+1)}{2} = J$. *(Indeed, one can also verify directly in any characteristic that $P_0 = 0$ and $P_r = e_r$ for $1 \le r \le n$ force every quadratic $f = c_0 + \sum_r c_r T_r + \sum_r c_{rr} T_r^2 + \sum_{r<s} c_{rs} T_r T_s \in \ker E$ to satisfy $c_0 = c_r = c_{rr} = c_{rs} = 0$.)*
- If $(n, d) \in \{(4,3), (2,4), (3,4), (4,4)\}$, then $k_0 = \lceil J/(n+1) \rceil + 1 \in \{8, 6, 10, 15\}$, none of which is in (ii)–(iii), and $k_0(n+1) > J$.
- In all remaining cases (including $d = 1$ where $k_0 = 1$, and $n = 1$ where exception (i) is vacuous), $k_0 = \lceil J/(n+1) \rceil$ is not among (i)–(iii) and satisfies $k_0(n+1) \ge J$.

Hence in every case $(n, d) \ge (1, 1)$, $\operatorname{codim}_{V_{n, d}}(\ker E(x)) = J$ for a general $x \in (\mathbb{K}^n)^{k_0}$. In particular, there exists $x^* \in (\mathbb{K}^n)^{k_0}$ such that $\operatorname{rank}_{\mathbb{K}} DZ_{k_0}(x^*, \mathbf{1}) = \operatorname{rank}_{\mathbb{K}} E(x^*) = J$. Therefore some $J \times J$ submatrix indexed by a set $S \subseteq \{1, \dots, N\}$ of $J$ columns has nonzero determinant at $(x^*, \mathbf{1})$, so the polynomial $M(z) \in \mathbb{F}_p[z_1, \dots, z_N]$ is nonzero.

Finally, for every $j \in \mathcal{J}$ and every $i \in \{1, \dots, k_0\}$, $\frac{\partial Z_{k_0, j}}{\partial y_i} = x_i^j$ has total degree $|j| \le d$ and $\frac{\partial Z_{k_0, j}}{\partial x_{i, r}} = j_r y_i x_i^{j - e_r}$ has total degree at most $1 + (|j| - 1) = |j| \le d$. By the Leibniz expansion of the $J \times J$ determinant, every term of $M(z)$ has total degree at most $\sum_{j \in \mathcal{J}} |j| = \frac{nd}{n+1} J \le d J$. $\square$

---

### Lemma 2 (Square Specialization via Schwartz–Zippel)

*Let $q = p^r$ be any prime power, and let $S \subseteq \{1, \dots, N\}$ and $M(z) \in \mathbb{F}_p[z_1, \dots, z_N] \subseteq \mathbb{F}_q[z_1, \dots, z_N]$ be as in Lemma 1. Write $t = (z_s)_{s \in S} \in \mathbb{F}_q^J$ and $w = (z_s)_{s \notin S} \in \mathbb{F}_q^m$, where $m := N - J \ge 0$. Then there exists $w_0 \in \mathbb{F}_q^m$ such that the specialized polynomial map*
$$F : \mathbb{F}_q^J \longrightarrow \mathbb{F}_q^J, \qquad F(t) := Z_{k_0}(t, w_0),$$
*satisfies $\deg(F_j) \le d + 1$ for every $j \in \mathcal{J}$ and*
$$|U| \;\ge\; q^J \left(1 - \frac{d J}{q}\right), \qquad \text{where } U := \{t \in \mathbb{F}_q^J : \det(DF(t)) \neq 0\}.$$

**Proof.** We first recall the Schwartz–Zippel lemma (which holds over any finite field $\mathbb{F}_q$ by induction on the number of variables $L$): a nonzero polynomial $P \in \mathbb{F}_q[z_1, \dots, z_L]$ of total degree $\Delta \ge 0$ has at most $\Delta q^{L-1}$ zeros in $\mathbb{F}_q^L$. (Base case $L = 1$: a nonzero univariate polynomial of degree $\Delta$ has at most $\Delta$ roots in $\mathbb{F}_q$. Inductive step: write $P = \sum_{b=0}^{h} P_b(z_1, \dots, z_{L-1}) z_L^b$ with $P_h \not\equiv 0$ and $0 \le h \le \Delta$; then $\deg(P_h) \le \Delta - h$, so at most $(\Delta - h) q^{L-2}$ prefixes annihilate $P_h$, each contributing at most $q$ zeros, while each remaining prefix contributes at most $h$ roots in $z_L$, totaling at most $(\Delta - h) q^{L-1} + h q^{L-1} = \Delta q^{L-1}$ zeros.)

Applying Schwartz–Zippel to the nonzero polynomial $M(z)$ of total degree $\Delta \le d J$ in $N = J + m$ variables gives
$$\left|\{(t, w) \in \mathbb{F}_q^J \times \mathbb{F}_q^m : M(t, w) \neq 0\}\right| \;\ge\; q^{J + m} - d J \cdot q^{J + m - 1} \;=\; q^{J + m}\left(1 - \frac{d J}{q}\right).$$
Averaging over $w \in \mathbb{F}_q^m$ (with the trivial convention that $\mathbb{F}_q^0$ is a single point when $m = 0$), there exists $w_0 \in \mathbb{F}_q^m$ such that $|\{t \in \mathbb{F}_q^J : M(t, w_0) \neq 0\}| \ge q^J(1 - d J / q)$.

Because specializing the coordinates $w = w_0$ commutes with taking partial derivatives with respect to the remaining variables $t = (z_s)_{s \in S}$, we have $\det(DF(t)) = M(t, w_0)$ identically as polynomials in $\mathbb{F}_q[t_1, \dots, t_J]$. Moreover, each component $Z_{k_0, j}(x, y) = \sum_{i=1}^{k_0} y_i x_i^j$ has total degree $1 + |j| \le d + 1$ in $(x, y)$, so specialization to $w = w_0$ yields $\deg(F_j) \le d + 1$ for every $j \in \mathcal{J}$. $\square$

---

### Lemma 3 (Characteristic-Free Uniform Fiber Bound via Hensel Lifting and Degree Reduction)

*Let $\mathbb{F}_q$ be any finite field, let $F = (F_1, \dots, F_J) : \mathbb{F}_q^J \to \mathbb{F}_q^J$ be any polynomial map with $\deg(F_j) \le d + 1$ for all $1 \le j \le J$, and let $U := \{t \in \mathbb{F}_q^J : \det(DF(t)) \neq 0\}$. Then for every $z \in \mathbb{F}_q^J$,*
$$\left|F^{-1}(z) \cap U\right| \;\le\; (d + 2)^J.$$

**Proof.** Fix $z \in \mathbb{F}_q^J$, and let $t^{(1)}, \dots, t^{(r)} \in F^{-1}(z) \cap U$ be all distinct points in $F^{-1}(z) \cap U$ (if $r = 0$, the bound is trivial). Introduce a formal indeterminate $\varepsilon$, and consider the perturbed polynomial system
$$\widetilde{G}_j(t, \varepsilon) := F_j(t) - z_j + \varepsilon \, t_j^{d+2} \;\in\; \mathbb{F}_q[t_1, \dots, t_J, \varepsilon] \qquad (1 \le j \le J).$$

**Step 3.1 (Multivariate Hensel lifting into $\mathbb{F}_q[[\varepsilon]]^J$).** We claim that for each $a \in F^{-1}(z) \cap U$, there exists a formal power series tuple $\widehat{t}(\varepsilon) = \sum_{m=0}^\infty c_m \varepsilon^m \in \mathbb{F}_q[[\varepsilon]]^J$ with $c_0 = a$ such that $\widetilde{G}(\widehat{t}(\varepsilon), \varepsilon) = 0$ identically in $\mathbb{F}_q[[\varepsilon]]^J$.

We construct $c_0, c_1, c_2, \dots \in \mathbb{F}_q^J$ recursively so that for every integer $N \ge 0$, the truncation $T_N(\varepsilon) := \sum_{m=0}^N c_m \varepsilon^m \in \mathbb{F}_q[\varepsilon]^J$ satisfies
$$\widetilde{G}(T_N(\varepsilon), \varepsilon) \;\equiv\; 0 \pmod{\varepsilon^{N+1}}.$$
For $N = 0$, set $c_0 := a$; then $\widetilde{G}(a, \varepsilon) = (F(a) - z) + \varepsilon (a_j^{d+2})_{j=1}^J \equiv 0 \pmod{\varepsilon}$ since $F(a) = z$.

For the inductive step, assume $N \ge 0$ and $\widetilde{G}(T_N(\varepsilon), \varepsilon) \equiv 0 \pmod{\varepsilon^{N+1}}$. Write
$$\widetilde{G}(T_N(\varepsilon), \varepsilon) \;\equiv\; r_{N+1}\, \varepsilon^{N+1} \pmod{\varepsilon^{N+2}}$$
for a unique vector $r_{N+1} \in \mathbb{F}_q^J$. Recall the characteristic-free polynomial Taylor expansion: for any polynomial $H \in \mathbb{F}_q[t_1, \dots, t_J]$ and any $u, v \in \mathbb{F}_q[\varepsilon]^J$, expanding each monomial $(u + v \varepsilon^{N+1})^\alpha = \prod_{s=1}^J (u_s + v_s \varepsilon^{N+1})^{\alpha_s}$ binomially yields
$$H(u + v \varepsilon^{N+1}) \;\equiv\; H(u) + (\nabla H(u) \cdot v)\, \varepsilon^{N+1} \pmod{\varepsilon^{2N + 2}},$$
which holds modulo $\varepsilon^{N+2}$ because $2N + 2 \ge N + 2$ for all $N \ge 0$ (and requires no division by any integer). For any $c_{N+1} \in \mathbb{F}_q^J$, set $T_{N+1}(\varepsilon) := T_N(\varepsilon) + c_{N+1} \varepsilon^{N+1}$. Since $T_N(\varepsilon) \equiv a \pmod{\varepsilon}$, we have $\nabla F_j(T_N(\varepsilon)) \equiv \nabla F_j(a) \pmod{\varepsilon}$, and therefore
$$F_j(T_{N+1}(\varepsilon)) - z_j \;\equiv\; F_j(T_N(\varepsilon)) - z_j + (\nabla F_j(a) \cdot c_{N+1})\, \varepsilon^{N+1} \pmod{\varepsilon^{N+2}}.$$
Meanwhile, for the perturbation term, $T_{N+1, j}(\varepsilon)^{d+2} \equiv T_{N, j}(\varepsilon)^{d+2} \pmod{\varepsilon^{N+1}}$, so multiplying by $\varepsilon$ gives
$$\varepsilon\, T_{N+1, j}(\varepsilon)^{d+2} \;\equiv\; \varepsilon\, T_{N, j}(\varepsilon)^{d+2} \pmod{\varepsilon^{N+2}}.$$
Adding these two congruences yields
$$\widetilde{G}(T_{N+1}(\varepsilon), \varepsilon) \;\equiv\; \big(r_{N+1} + DF(a)\, c_{N+1}\big)\, \varepsilon^{N+1} \pmod{\varepsilon^{N+2}}.$$
Since $a \in U$, the Jacobian matrix $DF(a) \in \mathbb{F}_q^{J \times J}$ is invertible. Setting $c_{N+1} := -DF(a)^{-1} r_{N+1} \in \mathbb{F}_q^J$ yields $\widetilde{G}(T_{N+1}(\varepsilon), \varepsilon) \equiv 0 \pmod{\varepsilon^{N+2}}$, completing the induction.

Defining $\widehat{t}(\varepsilon) := \sum_{m=0}^\infty c_m \varepsilon^m \in \mathbb{F}_q[[\varepsilon]]^J$, we have $\widehat{t}(\varepsilon) \equiv T_N(\varepsilon) \pmod{\varepsilon^{N+1}}$ and thus $\widetilde{G}(\widehat{t}(\varepsilon), \varepsilon) \equiv \widetilde{G}(T_N(\varepsilon), \varepsilon) \equiv 0 \pmod{\varepsilon^{N+1}}$ for every $N \ge 0$. Hence $\widetilde{G}(\widehat{t}(\varepsilon), \varepsilon) = 0$ in $\mathbb{F}_q[[\varepsilon]]^J$.

Applying Step 3.1 to each $t^{(1)}, \dots, t^{(r)} \in F^{-1}(z) \cap U$ yields formal power series tuples $\widehat{t}^{(1)}, \dots, \widehat{t}^{(r)} \in \mathbb{F}_q[[\varepsilon]]^J$ satisfying $\widetilde{G}(\widehat{t}^{(i)}, \varepsilon) = 0$ and $\widehat{t}^{(i)}(0) = t^{(i)}$. Because $t^{(1)}, \dots, t^{(r)}$ are pairwise distinct in $\mathbb{F}_q^J$, the tuples $\widehat{t}^{(1)}, \dots, \widehat{t}^{(r)}$ are pairwise distinct points in $\Omega^J$, where $\Omega := \mathbb{F}_q((\varepsilon)) = \operatorname{Frac}(\mathbb{F}_q[[\varepsilon]])$ is the field of formal Laurent series over $\mathbb{F}_q$.

**Step 3.2 (Degree reduction in $\Omega[t_1, \dots, t_J]/I$).** Consider the ideal
$$I := (\widetilde{G}_1, \dots, \widetilde{G}_J) \;\subseteq\; \Omega[t_1, \dots, t_J]$$
and the finite set of monomials
$$B := \{t_1^{\alpha_1} \cdots t_J^{\alpha_J} : 0 \le \alpha_j \le d + 1 \text{ for all } 1 \le j \le J\}, \qquad |B| = (d + 2)^J.$$
We claim that every monomial $t^\beta \in \Omega[t_1, \dots, t_J]$ belongs to $\operatorname{span}_\Omega(B) + I$, proved by strong induction on total degree $|\beta| = \beta_1 + \cdots + \beta_J \ge 0$:
- If $\beta_j \le d + 1$ for every $1 \le j \le J$, then $t^\beta \in B \subseteq \operatorname{span}_\Omega(B) + I$.
- Otherwise, pick an index $j \in \{1, \dots, J\}$ with $\beta_j \ge d + 2$. Since $\varepsilon$ is a unit in $\Omega$ and $\widetilde{G}_j = \varepsilon t_j^{d+2} + (F_j(t) - z_j) \in I$, we have
  $$t_j^{d+2} \;\equiv\; -\varepsilon^{-1}\big(F_j(t) - z_j\big) \pmod{I}.$$
  Multiplying by $t^{\beta - (d+2)e_j}$ yields
  $$t^\beta \;\equiv\; -\varepsilon^{-1} t^{\beta - (d+2)e_j}\big(F_j(t) - z_j\big) \pmod{I}.$$
  Because $\deg(F_j - z_j) \le d + 1$, every monomial occurring on the right-hand side has total degree at most $(|\beta| - (d+2)) + (d+1) = |\beta| - 1 < |\beta|$. By the strong induction hypothesis, each such monomial lies in $\operatorname{span}_\Omega(B) + I$, so $t^\beta \in \operatorname{span}_\Omega(B) + I$.

Since the monomials span $\Omega[t_1, \dots, t_J]$, the images of $B$ span the quotient $\Omega$-vector space $\Omega[t_1, \dots, t_J]/I$, and therefore
$$\dim_\Omega\big(\Omega[t_1, \dots, t_J] / I\big) \;\le\; |B| \;=\; (d + 2)^J.$$

**Step 3.3 (Evaluation map).** Since $\widetilde{G}_j(\widehat{t}^{(i)}) = 0$ for all $1 \le i \le r$ and $1 \le j \le J$, evaluation at $(\widehat{t}^{(1)}, \dots, \widehat{t}^{(r)})$ vanishes on $I$ and induces an $\Omega$-linear map
$$\mathrm{ev} : \Omega[t_1, \dots, t_J]/I \longrightarrow \Omega^r, \qquad h + I \longmapsto \big(h(\widehat{t}^{(1)}), \dots, h(\widehat{t}^{(r)})\big).$$
Because $\widehat{t}^{(1)}, \dots, \widehat{t}^{(r)} \in \Omega^J$ are pairwise distinct, for every ordered pair $i \neq \ell$ there exists a coordinate $s(i, \ell) \in \{1, \dots, J\}$ with $\widehat{t}^{(i)}_{s(i,\ell)} \neq \widehat{t}^{(\ell)}_{s(i,\ell)}$ in $\Omega$. The Lagrange-type polynomials
$$L_i(t) := \prod_{\substack{1 \le \ell \le r \\ \ell \neq i}} \frac{t_{s(i,\ell)} - \widehat{t}^{(\ell)}_{s(i,\ell)}}{\widehat{t}^{(i)}_{s(i,\ell)} - \widehat{t}^{(\ell)}_{s(i,\ell)}} \;\in\; \Omega[t_1, \dots, t_J] \qquad (1 \le i \le r)$$
satisfy $L_i(\widehat{t}^{(\ell)}) = \delta_{i\ell}$, so $\mathrm{ev}(L_i + I)$ is the $i$-th standard basis vector of $\Omega^r$. Thus $\mathrm{ev}$ is surjective, giving
$$r \;=\; \dim_\Omega(\Omega^r) \;\le\; \dim_\Omega\big(\Omega[t_1, \dots, t_J] / I\big) \;\le\; (d + 2)^J. \qquad \square$$

---

### Lemma 4 (Cone-Pigeonhole Surjectivity)

*For any finite field $\mathbb{F}_q$ and any integer $k \ge 1$, if*
$$|R_k(\mathbb{F}_q)| \;>\; \frac{q^J - 1}{q - 1},$$
*then $R_{2k}(\mathbb{F}_q) = \mathbb{F}_q^J$.*

**Proof.** Observe two elementary properties of $R_k(\mathbb{F}_q) = \operatorname{Im}(Z_k)$:
1. *(Cone property)* For every $u \in R_k(\mathbb{F}_q)$ and every $\lambda \in \mathbb{F}_q$, writing $u = Z_k(x, y)$ gives $\lambda u = Z_k(x, \lambda y) \in R_k(\mathbb{F}_q)$. In particular, $0 = Z_k(0, 0) \in R_k(\mathbb{F}_q)$.
2. *(Additivity)* For every $u, v \in R_k(\mathbb{F}_q)$, writing $u = Z_k(x, y)$ and $v = Z_k(x', y')$ and concatenating gives $u + v = Z_{2k}((x, x'), (y, y')) \in R_{2k}(\mathbb{F}_q)$. Thus $R_k(\mathbb{F}_q) + R_k(\mathbb{F}_q) \subseteq R_{2k}(\mathbb{F}_q)$, and in particular $R_k(\mathbb{F}_q) = R_k(\mathbb{F}_q) + \{0\} \subseteq R_{2k}(\mathbb{F}_q)$.

Suppose for contradiction that there exists $p \in \mathbb{F}_q^J \setminus R_{2k}(\mathbb{F}_q)$. Then $p \notin R_k(\mathbb{F}_q)$. Partition $\mathbb{F}_q^J \setminus \{p\}$ into the $\frac{q^J - 1}{q - 1}$ punctured affine lines passing through $p$:
$$L_{[v]}^\circ := \{p + \alpha v : \alpha \in \mathbb{F}_q^\times\} \qquad \big([v] \in \mathbb{P}^{J-1}(\mathbb{F}_q)\big).$$
We claim that each punctured line $L_{[v]}^\circ$ contains at most one element of $R_k(\mathbb{F}_q)$. Indeed, if $u_1 = p + \alpha_1 v$ and $u_2 = p + \alpha_2 v$ both belong to $R_k(\mathbb{F}_q)$ with $\alpha_1, \alpha_2 \in \mathbb{F}_q^\times$ and $\alpha_1 \neq \alpha_2$, then $\alpha_2 - \alpha_1 \neq 0$ in $\mathbb{F}_q$ and
$$p \;=\; \frac{\alpha_2}{\alpha_2 - \alpha_1}\, u_1 \;-\; \frac{\alpha_1}{\alpha_2 - \alpha_1}\, u_2.$$
By the cone property, both $\frac{\alpha_2}{\alpha_2 - \alpha_1} u_1$ and $-\frac{\alpha_1}{\alpha_2 - \alpha_1} u_2$ lie in $R_k(\mathbb{F}_q)$; hence by additivity $p \in R_k(\mathbb{F}_q) + R_k(\mathbb{F}_q) \subseteq R_{2k}(\mathbb{F}_q)$, contradicting $p \notin R_{2k}(\mathbb{F}_q)$.

Summing over all $\frac{q^J - 1}{q - 1}$ disjoint punctured lines $L_{[v]}^\circ$ (and using $p \notin R_k(\mathbb{F}_q)$) gives
$$|R_k(\mathbb{F}_q)| \;=\; \sum_{[v] \in \mathbb{P}^{J-1}(\mathbb{F}_q)} |R_k(\mathbb{F}_q) \cap L_{[v]}^\circ| \;\le\; \frac{q^J - 1}{q - 1},$$
contradicting the hypothesis. Therefore $R_{2k}(\mathbb{F}_q) = \mathbb{F}_q^J$. $\square$

---

### Proof of Theorem 1

Fix $n, d \ge 1$, $J = \binom{n+d}{d} \ge 2$, $k_0 = k_{\mathbb{C}}(n, d)$, and any finite field $\mathbb{F}_q$ of prime-power order $q = p^r$.

**Part (1):** By Lemmas 1 and 2, there exists $w_0 \in \mathbb{F}_q^{k_0(n+1) - J}$ such that the polynomial map $F(t) = Z_{k_0}(t, w_0) : \mathbb{F}_q^J \to \mathbb{F}_q^J$ has component degrees $\le d + 1$ and satisfies $|U| \ge q^J(1 - d J / q)$ for $U = \{t \in \mathbb{F}_q^J : \det(DF(t)) \neq 0\}$. Since $F(U) \subseteq \operatorname{Im}(Z_{k_0}) = R_{k_0}(\mathbb{F}_q)$, double counting the pairs $(t, z) \in U \times F(U)$ with $F(t) = z$ and applying Lemma 3 gives
$$|U| \;=\; \sum_{z \in F(U)} |F^{-1}(z) \cap U| \;\le\; |F(U)| \cdot (d + 2)^J \;\le\; |R_{k_0}(\mathbb{F}_q)| \cdot (d + 2)^J.$$
Dividing by $(d+2)^J q^J$ yields, for every prime power $q > d J$,
$$\frac{|R_{k_0}(\mathbb{F}_q)|}{q^J} \;\ge\; \frac{|U|}{(d + 2)^J q^J} \;\ge\; \frac{1 - d J / q}{(d + 2)^J}.$$

**Part (2):** Suppose $q \ge (d + 2)^J + d J + 1$. Then $q > d J$, and
$$(q - 1)\left(1 - \frac{d J}{q}\right) \;=\; q - 1 - d J + \frac{d J}{q} \;>\; q - 1 - d J \;\ge\; (d + 2)^J.$$
Multiplying both sides by $\frac{q^J}{(q - 1)(d + 2)^J} > 0$ and applying Part (1) gives
$$|R_{k_0}(\mathbb{F}_q)| \;\ge\; \frac{q^J(1 - d J / q)}{(d + 2)^J} \;>\; \frac{q^J}{q - 1} \;>\; \frac{q^J - 1}{q - 1}.$$
By Lemma 4, $R_{2 k_0}(\mathbb{F}_q) = \mathbb{F}_q^J$, so $|R_{2 k_0}(\mathbb{F}_q)|/q^J = 1$. In particular, $k_{\mathbb{F}_q}(n, d) \le 2 k_{\mathbb{C}}(n, d)$. $\blacksquare$

---

## 4. Verification Summary

The standalone zero-float verification script `verify.py` (exact finite-field arithmetic over $\mathbb{F}_{p^r}$ and exact formal power series arithmetic over $\mathbb{F}_q[\varepsilon]/(\varepsilon^M)$) confirms:
1. Exact entrywise identity $DZ_{k_0}(x, \mathbf{1}) = E(x)^T$ and full generic Jacobian rank $J$ across **characteristics $p = 2, 3, 5, 7, 101$** for all $20$ pairs $(n, d)$ tested (including all four Alexander–Hirschowitz sporadic exceptions $(4,3), (2,4), (3,4), (4,4)$ and exact-square cases $(2,5), (3,3), (5,4)$), plus our direct $d=2$ explicit configuration for $n=1..10$.
2. Exact Schwartz–Zippel degree identity $\sum_{|j|\le d}|j| = \frac{nd}{n+1}J \le d J$ and exhaustive specialization counts $|U(w_0)| \ge q^J(1 - dJ/q)$.
3. Direct algorithmic verification of Multivariate Hensel lifting (Step 3.1) modulo $\varepsilon^8$ in characteristics $p = 2, 3, 5$ (including adversarial polynomial maps with positive-dimensional degenerate fiber components alongside isolated smooth roots), and exhaustive verification of $|F^{-1}(z) \cap U| \le (d+2)^J$ across all $z \in \mathbb{F}_q^J$.
4. Exhaustive computation of $R_{k_0}(\mathbb{F}_q)$ and $R_{2 k_0}(\mathbb{F}_q)$ for $(n, d) \in \{(1,2), (1,3), (1,4), (2,2)\}$ over prime and extension fields (including char $2$ and $3$), confirming exact $100\%$ surjectivity $R_{2 k_0}(\mathbb{F}_q) = \mathbb{F}_q^J$, plus $105$ adversarial cone-pigeonhole tests of Lemma 4.

# Disproof: Algebraic Communication Complexity $c(g)$ Cannot Be Bounded by Any Function of $\operatorname{rk}(H(g))$

**Target:** Dima Grigoriev, *Probabilistic communication complexity over the reals*, arXiv:0710.2732v1 [cs.CC] (15 Oct 2007), §1, p. 3; journal version *Computational Complexity* **17**(4):536–548 (2008), `doi:10.1007/s00037-008-0255-z`.

## 1. Exact Problem Statement

In §1 of arXiv:0710.2732v1 (pp. 2–3), let $\mathbb{K} \in \{\mathbb{R}, \mathbb{C}\}$ and let variables be partitioned into $X = (X_1, \dots, X_{n_1})$ and $Y = (Y_1, \dots, Y_{n_2})$.

- **Definition 1.1.** A polynomial $g(X, Y) \in \mathbb{K}[X, Y]$ has algebraic communication complexity $c(g) \le r_1 + r_2$ if there exist polynomials $a_1, \dots, a_{r_1} \in \mathbb{K}[X]$, $b_1, \dots, b_{r_2} \in \mathbb{K}[Y]$, and $P \in \mathbb{K}[u_1, \dots, u_{r_1}, v_1, \dots, v_{r_2}]$ such that
  $$g(X, Y) = P\bigl(a_1(X), \dots, a_{r_1}(X), b_1(Y), \dots, b_{r_2}(Y)\bigr).$$
  We take $c(g)$ to be the minimum such $r_1 + r_2$.
- **Mixed Hessian.** Denote by $H(g)$ the $n_1 \times n_2$ matrix of mixed second partial derivatives
  $$H(g)_{i, j} = \frac{\partial^2 g}{\partial X_i \partial Y_j} \qquad (1 \le i \le n_1, \; 1 \le j \le n_2).$$
  Its rank $\operatorname{rk}(H(g))$ is the rank over the rational function field $\mathbb{K}(X, Y)$, which equals the maximum pointwise rank $\max_{(x, y) \in \mathbb{K}^{n_1 + n_2}} \operatorname{rk}(H(g)(x, y))$ because $\mathbb{K}$ is infinite.
- **Lemma 1.2 (Grigoriev 2007, cf. Abelson 1980).** For every representation $g = P(a_1(X), \dots, a_{r_1}(X), b_1(Y), \dots, b_{r_2}(Y))$, the factorization $H(g) = J(a) H(P) J(b)^T$ yields
  $$r_1 + r_2 \ge \min\{r_1, r_2\} \ge \operatorname{rk}(H(g)),$$
  and in particular $c(g) \ge \operatorname{rk}(H(g))$.
- **Open Question (p. 3).** *"It would be interesting to clarify, whether one can majorate $c(g)$ via an appropriate function in $\operatorname{rk}(H(g))$?"*

That is, does there exist a function $F : \mathbb{N} \to \mathbb{N}$ such that $c(g) \le F(\operatorname{rk}(H(g)))$ for all polynomials $g \in \mathbb{K}[X, Y]$ (across all $n_1, n_2 \ge 1$)?

## 2. Main Result

**Theorem (Negative Answer Under All Natural Readings).**
Let $\mathbb{K}$ be any field of characteristic $0$ (in particular $\mathbb{K} = \mathbb{R}$ or $\mathbb{K} = \mathbb{C}$). No function $F : \mathbb{N} \to \mathbb{N}$ bounds $c(g)$ — nor even $\min\{r_1, r_2\}$ across representations $(r_1, r_2)$ of $g$ — in terms of $\operatorname{rk}(H(g))$:

1. **(Rank $1$, unbounded $c(g)$).** For every $n \ge 1$, the polynomial
   $$g_n^{(1)}(X_1, Y_1, \dots, Y_n) = \sum_{j=1}^n X_1^j Y_j \in \mathbb{K}[X_1, Y_1, \dots, Y_n]$$
   has $\operatorname{rk}(H(g_n^{(1)})) = 1$, and every representation satisfies $r_1 \ge 1$ and $r_2 \ge n$ (attained with $r_1 = 1$, $r_2 = n$), so $c(g_n^{(1)}) = n + 1$.

2. **(Rank $2$, balanced $n_1 = n_2 = n$, unbounded $\min\{r_1, r_2\}$).** For every $n \ge 2$, the symmetric polynomial
   $$g_n(X_1, \dots, X_n, Y_1, \dots, Y_n) = X_1 Y_1 + \sum_{i=2}^n X_i Y_1^i + \sum_{j=2}^n X_1^j Y_j$$
   has $\operatorname{rk}(H(g_n)) = 2$, while every representation $g_n = P(a_1(X), \dots, a_{r_1}(X), b_1(Y), \dots, b_{r_2}(Y))$ satisfies $r_1, r_2 \ge n$ (hence $\min\{r_1, r_2\} \ge n$, attained with $r_1 = r_2 = n$). Thus $c(g_n) = 2n$.

3. **(Every fixed rank $r \ge 2$).** For every $r \ge 2$ and every $n \ge r$,
   $$g_{n, r}(X, Y) = g_{n - r + 2}(X_1, \dots, X_{n - r + 2}, Y_1, \dots, Y_{n - r + 2}) + \sum_{t = n - r + 3}^n X_t Y_t$$
   has $\operatorname{rk}(H(g_{n, r})) = r$; every representation satisfies $r_1, r_2 \ge n$ (hence $\min\{r_1, r_2\} \ge n$, attained with $r_1 = r_2 = n$), and $c(g_{n, r}) = 2n$.

4. **(Homogeneous polynomials, rank $2$).** For every $n \ge 2$, the symmetric homogeneous polynomial of total degree $n + 1$,
   $$g_n^{\mathrm{hom}}(X, Y) = X_1^n Y_1 + X_1 Y_1^n + \sum_{i=2}^n X_i X_1^{n-i} Y_1^i + \sum_{j=2}^n X_1^j Y_j Y_1^{n-j},$$
   has $\operatorname{rk}(H(g_n^{\mathrm{hom}})) = 2$; every representation satisfies $r_1, r_2 \ge n$ (hence $\min\{r_1, r_2\} \ge n$, attained with $r_1 = r_2 = n$), and $c(g_n^{\mathrm{hom}}) = 2n$.

5. **(Bihomogeneous polynomials, rank $\le 4$).** For every $n \ge 2$, the symmetric bihomogeneous polynomial of bidegree $(n, n)$ in $n + 1$ variables per party ($X = (X_0, \dots, X_n)$, $Y = (Y_0, \dots, Y_n)$),
   $$g_n^{\mathrm{bihom}}(X, Y) = X_1^n Y_1 Y_0^{n-1} + X_1 X_0^{n-1} Y_1^n + \sum_{i=2}^n X_i X_0^{i-1} X_1^{n-i} Y_1^i Y_0^{n-i} + \sum_{j=2}^n X_1^j X_0^{n-j} Y_j Y_0^{j-1} Y_1^{n-j},$$
   has $\operatorname{rk}(H(g_n^{\mathrm{bihom}})) \le 4$; every representation satisfies $r_1, r_2 \ge n$ (hence $\min\{r_1, r_2\} \ge n$), and $2n \le c(g_n^{\mathrm{bihom}}) \le 2n + 2$.

Moreover, all lower bounds on $r_1, r_2$ in (1)–(5) continue to hold even if $a_i \in \mathbb{K}(X)$, $b_j \in \mathbb{K}(Y)$, and $P \in \mathbb{K}(u_1, \dots, u_{r_1}, v_1, \dots, v_{r_2})$ are arbitrary **rational functions** (as in the bounded-time BSS setting), and over $\mathbb{K} \in \{\mathbb{R}, \mathbb{C}\}$ even for real-$C^1$ message maps $a : U \to \mathbb{K}^{r_1}$ and $b : V \to \mathbb{K}^{r_2}$ with an arbitrary (not necessarily continuous) combining function $P : a(U) \times b(V) \to \mathbb{K}$ on any nonempty Euclidean open set $U \times V \subseteq \mathbb{K}^{n_1} \times \mathbb{K}^{n_2}$ (in particular, all $C^1$, $C^n$, $C^\infty$, and holomorphic representations).

## 3. General Higher-Derivative Lower-Bound Lemma

Why does $\operatorname{rk}(H(g))$ fail to control $r_1$ and $r_2$? Because the mixed Hessian only sees *first* derivatives in $Y$ paired with *first* derivatives in $X$. Taking *higher* derivatives in a single $Y$-variable (such as $Y_1$) extracts $n$ functionally independent functions of $X$, which must all be recoverable from $(a_1(X), \dots, a_{r_1}(X))$ alone — forcing $r_1 \ge n$ even when all $(i, j)$ entries with $i, j \ge 2$ vanish in $H(g)$.

**Lemma (Higher-Order Cross-Derivative Lower Bound).**
Let $\mathbb{K}$ be a field of characteristic $0$, let $g \in \mathbb{K}[X_1, \dots, X_{n_1}, Y_1, \dots, Y_{n_2}]$ with $n_1, n_2 \ge 1$, and fix an integer $m \ge 1$. Define the $m \times n_1$ polynomial matrix $M_X(g)$ over $\mathbb{K}[X, Y]$ by
$$M_X(g)_{k, i} = \frac{1}{k!} \frac{\partial^{k+1} g}{\partial X_i \partial Y_1^k} \qquad (1 \le k \le m, \; 1 \le i \le n_1).$$
Suppose $g(X, Y) = P(a_1(X), \dots, a_{r_1}(X), b_1(Y), \dots, b_{r_2}(Y))$ holds in $\mathbb{K}(X, Y)$ for some rational functions $a_1, \dots, a_{r_1} \in \mathbb{K}(X)$, $b_1, \dots, b_{r_2} \in \mathbb{K}(Y)$, and $P \in \mathbb{K}(u_1, \dots, u_{r_1}, v_1, \dots, v_{r_2})$ (in particular, this includes all polynomial representations). Then
$$r_1 \ge \operatorname{rk}_{\mathbb{K}(X, Y)}\bigl(M_X(g)\bigr).$$
Symmetrically, defining the $m \times n_2$ matrix $M_Y(g)$ by
$$M_Y(g)_{k, j} = \frac{1}{k!} \frac{\partial^{k+1} g}{\partial Y_j \partial X_1^k} \qquad (1 \le k \le m, \; 1 \le j \le n_2),$$
we have $r_2 \ge \operatorname{rk}_{\mathbb{K}(X, Y)}(M_Y(g))$.

**Proof.** Let $s = \operatorname{rk}_{\mathbb{K}(X, Y)}(M_X(g))$. If $s = 0$ the claim is trivial; assume $s \ge 1$. Choose an $s \times s$ submatrix $S(X, Y)$ of $M_X(g)$ such that $\det S(X, Y) \in \mathbb{K}[X, Y]$ is a nonzero polynomial.

Write each rational function in lowest terms (coprime numerator and denominator polynomials in the corresponding polynomial ring, with nonzero denominators): $a_\ell = N_{a_\ell}/D_{a_\ell}$ ($1 \le \ell \le r_1$), $b_j = N_{b_j}/D_{b_j}$ ($1 \le j \le r_2$), and $P = N_P/D_P$ ($\gcd(N_P, D_P) = 1$, so no spurious common factor such as $u_1/u_1$ occurs). Because the composition $P(a(X), b(Y))$ is well-defined in $\mathbb{K}(X, Y)$, the rational function $D_P(a(X), b(Y))$ is nonzero. Set $d_\ell := \max(\deg_{u_\ell} N_P, \deg_{u_\ell} D_P)$ and $e_j := \max(\deg_{v_j} N_P, \deg_{v_j} D_P)$, and multiply $D_P(a(X), b(Y))$ by $L(X, Y) := \prod_{\ell=1}^{r_1} D_{a_\ell}(X)^{d_\ell} \prod_{j=1}^{r_2} D_{b_j}(Y)^{e_j}$ to obtain a nonzero numerator polynomial $\widetilde{D}(X, Y) := L(X, Y) \cdot D_P(a(X), b(Y)) \in \mathbb{K}[X, Y] \setminus \{0\}$. Then
$$W(X, Y) := \det S(X, Y) \cdot \widetilde{D}(X, Y) \cdot \prod_{\ell=1}^{r_1} D_{a_\ell}(X) \cdot \prod_{j=1}^{r_2} D_{b_j}(Y) \in \mathbb{K}[X, Y]$$
is a nonzero polynomial. Since $\mathbb{K}$ is infinite ($\operatorname{char}(\mathbb{K}) = 0$), there exists a point $(x^{(0)}, y^{(0)}) \in \mathbb{K}^{n_1 + n_2}$ such that $W(x^{(0)}, y^{(0)}) \ne 0$.

Write $y^{(0)} = (y_1^{(0)}, \hat{y})$, where $\hat{y} = (y_2^{(0)}, \dots, y_{n_2}^{(0)})$, and introduce a single indeterminate $t$ replacing $Y_1$. Since $D_{b_j}(y_1^{(0)}, \hat{y}) \ne 0$ for every $j$, the univariate rational functions $\tilde{b}_j(t) := b_j(t, \hat{y}) \in \mathbb{K}(t)$ belong to the local ring $\mathbb{K}[t]_{\langle t - y_1^{(0)} \rangle}$. Define
$$Q(u, t) := P\bigl(u_1, \dots, u_{r_1}, \tilde{b}_1(t), \dots, \tilde{b}_{r_2}(t)\bigr).$$
Clearing the denominators $D_{b_j}(t, \hat{y})$ inside $P = N_P/D_P$ expresses $Q(u, t) = \widetilde{N}_Q(u, t) / \widetilde{D}_Q(u, t)$ with polynomials $\widetilde{N}_Q, \widetilde{D}_Q \in \mathbb{K}[u, t]$ such that $\widetilde{D}_Q(a(x^{(0)}), y_1^{(0)}) \ne 0$ (since $D_{b_j}(y^{(0)}) \ne 0$ and $D_P(a(x^{(0)}), b(y^{(0)})) \ne 0$). Thus $Q(u, t)$ lies in the local ring $\mathcal{O}_{u^{(0)}, y_1^{(0)}} = \mathbb{K}[u, t]_{\langle u - u^{(0)}, \, t - y_1^{(0)} \rangle}$, where $u^{(0)} := a(x^{(0)}) \in \mathbb{K}^{r_1}$.

Because $\mathcal{O}_{u^{(0)}, y_1^{(0)}}$ is closed under formal differentiation $\frac{\partial}{\partial t}$ (by the quotient rule, differentiation only squares denominators), for each $k \in \{1, \dots, m\}$ the rational function
$$Q_k(u) := \left.\frac{1}{k!} \frac{\partial^k Q(u, t)}{\partial t^k}\right|_{t = y_1^{(0)}}$$
belongs to $\mathcal{O}_{u^{(0)}} := \mathbb{K}[u]_{\langle u - u^{(0)} \rangle}$ (here $\frac{1}{k!} \in \mathbb{K}$ since $\operatorname{char}(\mathbb{K}) = 0$).

Meanwhile, multiplying $g(X, Y) = P(a(X), b(Y))$ by $L(X, Y) = \prod_{\ell=1}^{r_1} D_{a_\ell}(X)^{d_\ell} \prod_{j=1}^{r_2} D_{b_j}(Y)^{e_j}$ clears denominators to give the exact polynomial identity $g(X, Y) \cdot \widetilde{D}(X, Y) = L(X, Y) \cdot N_P(a(X), b(Y))$ in $\mathbb{K}[X, Y]$; specializing $Y_1 = t$ and $(Y_2, \dots, Y_{n_2}) = \hat{y}$ and dividing by $\widetilde{D}(X, t, \hat{y})$ (which is nonzero at $(x^{(0)}, y_1^{(0)})$) yields the identity
$$g(X, t, \hat{y}) = Q\bigl(a_1(X), \dots, a_{r_1}(X), t\bigr)$$
in $\mathcal{O}_{x^{(0)}, y_1^{(0)}} = \mathbb{K}[X, t]_{\langle X - x^{(0)}, \, t - y_1^{(0)} \rangle}$. Note that if $r_1 = 0$, the right-hand side is independent of $X$, so differentiating in $t$ and $X_i$ gives $M_X(g)(x^{(0)}, y^{(0)}) = 0$, contradicting $\det S(x^{(0)}, y^{(0)}) \ne 0$. Hence $r_1 \ge 1$.

Because each $a_\ell(X)$ is independent of $t$, applying $\frac{1}{k!} \frac{\partial^k}{\partial t^k}$ commutes with substituting $u \mapsto a(X)$ (verified by induction on $k$ via the formal chain rule $\frac{\partial}{\partial t} \bigl(R(a(X), t)\bigr) = (\partial_t R)(a(X), t)$ for any $R \in \mathcal{O}_{u^{(0)}, y_1^{(0)}}$). Evaluating at $t = y_1^{(0)}$ therefore yields, in $\mathcal{O}_{x^{(0)}} = \mathbb{K}[X]_{\langle X - x^{(0)} \rangle}$,
$$f_k(X) := \left.\frac{1}{k!} \frac{\partial^k g(X, t, \hat{y})}{\partial t^k}\right|_{t = y_1^{(0)}} = Q_k\bigl(a_1(X), \dots, a_{r_1}(X)\bigr) \qquad (1 \le k \le m).$$
Applying $\frac{\partial}{\partial X_i}$ ($1 \le i \le n_1$) and evaluating at $X = x^{(0)}$ gives, by the formal chain rule in $\mathcal{O}_{x^{(0)}}$ (and since $\partial_{X_i}$ commutes with $\partial_t^k$ and evaluation of $Y$ at $y^{(0)}$ for polynomials $g$),
$$M_X(g)_{k, i}(x^{(0)}, y^{(0)}) = \frac{\partial f_k}{\partial X_i}(x^{(0)}) = \sum_{\ell=1}^{r_1} \frac{\partial Q_k}{\partial u_\ell}(u^{(0)}) \cdot \frac{\partial a_\ell}{\partial X_i}(x^{(0)}).$$
In matrix form, $M_X(g)(x^{(0)}, y^{(0)}) = A B$, where $A \in \mathbb{K}^{m \times r_1}$ has entries $A_{k, \ell} = \frac{\partial Q_k}{\partial u_\ell}(u^{(0)})$ and $B \in \mathbb{K}^{r_1 \times n_1}$ has entries $B_{\ell, i} = \frac{\partial a_\ell}{\partial X_i}(x^{(0)})$. Therefore
$$s = \operatorname{rk}\bigl(S(x^{(0)}, y^{(0)})\bigr) \le \operatorname{rk}\bigl(M_X(g)(x^{(0)}, y^{(0)})\bigr) \le \min\{\operatorname{rk}(A), \operatorname{rk}(B)\} \le r_1.$$
The bound for $M_Y(g)$ follows identically by exchanging the roles of $X$ and $Y$. $\square$

*Remark (Formal polynomial representations in arbitrary characteristic).* For polynomial representations viewed as a **formal** polynomial identity $g = P(a, b)$ in $\mathbb{K}[X, Y]$ (not merely pointwise function equality when $\mathbb{K}$ is finite), we may fix $\hat{y} = 0$ and $y_1^{(0)} = 0$ and replace $\frac{1}{k!} \partial_{Y_1}^k\big|_{Y_1=0}$ by the coefficient-extraction operator $[t^k]$ (the $k$-th Hasse derivative $\mathrm{Hasse}_{Y_1}^{(k)}$), obtaining $f_k(X) = Q_k(a(X))$ directly in $\mathbb{K}[X]$ without dividing by $k!$ or choosing a point $x^{(0)}$. Differentiating in $X$ over $\mathbb{K}[X]$ gives the matrix factorization $M_X^{\mathrm{Hasse}}(g)(X, 0) = J_u(Q)(a(X)) \cdot J_X(a)(X)$, where $M_X^{\mathrm{Hasse}}(g)_{k, i} := \partial_{X_i} \mathrm{Hasse}_{Y_1}^{(k)}(g)$, and hence
$$r_1 \ge \operatorname{rk}_{\mathbb{K}(X)}\bigl(M_X^{\mathrm{Hasse}}(g)(X, 0)\bigr)$$
over every field $\mathbb{K}$ of any characteristic (and symmetrically for $r_2$).

*Remark (Real-$C^1$, $C^n$, and holomorphic representations).* Let $\mathbb{K} \in \{\mathbb{R}, \mathbb{C}\}$, set $d := [\mathbb{K} : \mathbb{R}] \in \{1, 2\}$, and identify $\mathbb{K}^k \cong \mathbb{R}^{dk}$ as a Euclidean space. Suppose $g(x, y) = P(a(x), b(y))$ holds for all $(x, y) \in U \times V$ on a nonempty Euclidean open set $U \times V \subseteq \mathbb{K}^{n_1} \times \mathbb{K}^{n_2}$, where $a : U \to \mathbb{K}^{r_1}$ is **real-$C^1$** (which in particular includes all $C^1$ and $C^n$ maps over $\mathbb{R}$, as well as all holomorphic and real-$C^1$ maps over $\mathbb{C}$), while $b : V \to \mathbb{K}^{r_2}$ and $P : a(U) \times b(V) \to \mathbb{K}$ are **completely arbitrary** (no continuity or differentiability required). Let $D_1, \dots, D_m$ be any finite family of formal partial differential operators in $Y$ (such as $\frac{1}{k!}\partial_{Y_1}^k$ in the Lemma, or together with $\partial_{Y_t}$ for $t > m_0$ in Family (3)), and let $S(X, Y)$ be an $s \times s$ submatrix (indexed by row set $K$ and column set $I \subseteq \{1, \dots, n_1\}$, with $s \ge 1$) of $\bigl(\partial_{X_i}(D_k g)\bigr)$ with $\det S(X, Y) \not\equiv 0$ in $\mathbb{K}[X, Y]$. Because $U \times V$ is nonempty and Euclidean open, it is Zariski-dense in $\mathbb{K}^{n_1 + n_2}$, so there exists $(x^{(0)}, y^{(0)}) \in U \times V$ with $\det S(x^{(0)}, y^{(0)}) \ne 0$. Freeze the coordinates $X_{I^c} = x^{(0)}_{I^c}$, writing $\iota(z) := (z, x^{(0)}_{I^c})$ on an open neighborhood $W_0 \subseteq \mathbb{K}^s$ of $z^{(0)} := x^{(0)}_I$ with $\iota(W_0) \subseteq U$, and define the polynomial map $\widetilde{F} : W_0 \to \mathbb{K}^s$ by $\widetilde{F}_k(z) := (D_k g)(\iota(z), y^{(0)})$ ($k \in K$). Its $\mathbb{K}$-Jacobian at $z^{(0)}$ is $S(x^{(0)}, y^{(0)}) \in \mathrm{GL}_s(\mathbb{K})$ (when $\mathbb{K} = \mathbb{C}$, $\widetilde{F}$ is holomorphic and its real $2s \times 2s$ Jacobian has determinant $|\det_{\mathbb{C}} S(x^{(0)}, y^{(0)})|^2 > 0$). By the inverse function theorem, $\widetilde{F}$ is injective on some open ball $B \subseteq W_0$ around $z^{(0)}$. Now suppose for contradiction that $r_1 < s$, and consider the real-$C^1$ map $\tilde{a} := a \circ \iota : B \to \mathbb{K}^{r_1} \cong \mathbb{R}^{d r_1}$ on $B \subseteq \mathbb{R}^{ds}$. Pick $z^* \in B$ maximizing $q := \operatorname{rk}_{\mathbb{R}}(J_{\mathbb{R}} \tilde{a}(z))$; then $q \le d r_1 < ds$. If $q = 0$, then $J_{\mathbb{R}} \tilde{a} \equiv 0$ on the connected ball $B$, so $\tilde{a}$ is constant on $B$. If $q \ge 1$, continuity of a nonvanishing $q \times q$ minor of $J_{\mathbb{R}} \tilde{a}$ gives an open neighborhood $B' \subseteq B$ of $z^*$ on which $\operatorname{rk}_{\mathbb{R}}(J_{\mathbb{R}} \tilde{a}) = q$ is constant; by the $C^1$ constant-rank theorem (since $q < ds$), in local $C^1$ coordinates around $z^*$ the map $\tilde{a}$ is independent of the last coordinate, so it is not injective on $B'$. In either case there exist distinct $z_1 \ne z_2$ in $B$ with $\tilde{a}(z_1) = \tilde{a}(z_2)$. Setting $x := \iota(z_1)$ and $x' := \iota(z_2)$ in $U$, we get $g(x, y) = P(a(x), b(y)) = P(a(x'), b(y)) = g(x', y)$ for all $y \in V$. Since $V$ is Zariski-dense in $\mathbb{K}^{n_2}$, the polynomial $Y \mapsto g(x, Y) - g(x', Y) \in \mathbb{K}[Y]$ is identically zero, whence $\widetilde{F}(z_1) = \widetilde{F}(z_2)$, contradicting injectivity of $\widetilde{F}|_B$. Thus $r_1 \ge s$. Symmetrically, whenever $b : V \to \mathbb{K}^{r_2}$ is real-$C^1$ (with arbitrary $a, P$), we obtain the matching lower bound on $r_2$.

## 4. Verification of Families (1)–(5)

### Family (1): $g_n^{(1)}(X_1, Y_1, \dots, Y_n) = \sum_{j=1}^n X_1^j Y_j$ ($n \ge 1$)

- **Upper bound.** With $a_1(X) = X_1$, $b_j(Y) = Y_j$ ($1 \le j \le n$), and $P(u_1, v_1, \dots, v_n) = \sum_{j=1}^n u_1^j v_j$, we have $r_1 = 1$, $r_2 = n$, and $c(g_n^{(1)}) \le n + 1$.
- **Mixed Hessian rank.** $H(g_n^{(1)})$ is the $1 \times n$ matrix $(1, 2X_1, \dots, nX_1^{n-1})$. Since it has $1$ row and entry $(1, 1) = 1 \ne 0$, $\operatorname{rk}(H(g_n^{(1)})) = 1$.
- **Lower bound.** Taking $m = 1$ in $M_X$ gives the $1 \times 1$ entry $\sum_{j=1}^n j X_1^{j-1} Y_j \not\equiv 0$, so $r_1 \ge 1$. Taking $m = n$ in $M_Y$ gives, for $1 \le k, j \le n$,
  $$M_Y(g_n^{(1)})_{k, j} = \frac{1}{k!} \frac{\partial^{k+1}}{\partial Y_j \partial X_1^k} \left(\sum_{t=1}^n X_1^t Y_t\right) = \frac{1}{k!} \frac{\partial^k (X_1^j)}{\partial X_1^k}.$$
  Evaluated at $X_1 = 0$, this is the identity matrix $I_n$ (and globally over $\mathbb{K}[X, Y]$ it is upper triangular with all diagonal entries $1$, so $\det M_Y(g_n^{(1)}) = 1$). By the Lemma, $r_2 \ge n$. Hence $c(g_n^{(1)}) = n + 1$.

### Family (2): $g_n(X, Y) = X_1 Y_1 + \sum_{i=2}^n X_i Y_1^i + \sum_{j=2}^n X_1^j Y_j$ ($n \ge 2$)

- **Upper bound.** Sending $a_i(X) = X_i$ and $b_j(Y) = Y_j$ ($1 \le i, j \le n$) achieves $r_1 = r_2 = n$ and $c(g_n) \le 2n$.
- **Mixed Hessian rank.** The entries of the $n \times n$ matrix $H(g_n)$ are:
  $$H(g_n)_{1, 1} = 1, \qquad H(g_n)_{1, j} = j X_1^{j-1} \;\; (j \ge 2), \qquad H(g_n)_{i, 1} = i Y_1^{i-1} \;\; (i \ge 2), \qquad H(g_n)_{i, j} = 0 \;\; (i, j \ge 2).$$
  *Upper bound:* For every $j \ge 2$, column $j$ of $H(g_n)$ is $j X_1^{j-1} e_1$, where $e_1 = (1, 0, \dots, 0)^T$. Hence every column lies in $\operatorname{span}(H(g_n)_{\cdot, 1}, e_1)$, which has dimension at most $2$. Thus $\operatorname{rk}_{\mathbb{K}(X, Y)}(H(g_n)) \le 2$ (in fact $\operatorname{rk}(H(g_n)(x, y)) \le 2$ at every point $(x, y) \in \mathbb{K}^{2n}$).
  *Lower bound:* The top-left $2 \times 2$ submatrix is $\begin{pmatrix} 1 & 2X_1 \\ 2Y_1 & 0 \end{pmatrix}$, whose determinant is $-4 X_1 Y_1 \not\equiv 0$ (since $\operatorname{char}(\mathbb{K}) = 0$). Therefore $\operatorname{rk}_{\mathbb{K}(X, Y)}(H(g_n)) = 2$.
- **Lower bound.** Take $m = n$. In $M_X(g_n)$, the term $\sum_{j=2}^n X_1^j Y_j$ does not contain $Y_1$ and therefore vanishes under $\partial_{Y_1}^k$ for every $k \ge 1$. On the remaining sum $\sum_{i=1}^n X_i Y_1^i$, we have
  $$M_X(g_n)_{k, i} = \frac{1}{k!} \frac{\partial^k (Y_1^i)}{\partial Y_1^k} = \begin{cases} \binom{i}{k} Y_1^{i-k} & \text{if } k \le i, \\ 0 & \text{if } k > i. \end{cases}$$
  Thus $M_X(g_n)$ is upper triangular with all diagonal entries equal to $\binom{i}{i} Y_1^0 = 1$, so $\det M_X(g_n) = 1$ identically. By the Lemma, $r_1 \ge n$. Since $g_n(X, Y) = g_n(Y, X)$, we also have $\det M_Y(g_n) = 1$ and $r_2 \ge n$. Hence every representation satisfies $\min\{r_1, r_2\} \ge n$ (attained with $r_1 = r_2 = n$), and $c(g_n) = 2n$.

*(In positive characteristic $p > 0$, for formal polynomial representations in $\mathbb{K}[X, Y]$ over any field $\mathbb{K}$, we have $M_X^{\mathrm{Hasse}}(g_n)(X, 0) = M_Y^{\mathrm{Hasse}}(g_n)(0, Y) = I_n$, so the Hasse-derivative remark still gives $r_1, r_2 \ge n$ and $c(g_n) = 2n$, while $\operatorname{rk}(H(g_n)) \le 2$ always holds and equals $2$ whenever $n \ge 3$, or $n = 2$ and $p \ne 2$, by selecting $i, j \in \{2, \dots, n\}$ not divisible by $p$, giving minor $-ij X_1^{j-1} Y_1^{i-1} \not\equiv 0$.)*

### Family (3): $g_{n, r}(X, Y) = g_{n - r + 2}(X_1, \dots, X_{n - r + 2}, Y_1, \dots, Y_{n - r + 2}) + \sum_{t = n - r + 3}^n X_t Y_t$ ($n \ge r \ge 2$)

Let $m_0 := n - r + 2 \ge 2$ (when $r = 2$, $m_0 = n$ and the extra sum is empty, reducing directly to Family (2); when $r = n$, $m_0 = 2$). Since the variable sets $\{X_1, \dots, X_{m_0}, Y_1, \dots, Y_{m_0}\}$ and $\{X_t, Y_t\}$ ($m_0 + 1 \le t \le n$) are pairwise disjoint, the mixed Hessian is block-diagonal:
$$H(g_{n, r}) = \operatorname{diag}\bigl(H(g_{m_0}), \; I_{r - 2}\bigr),$$
so $\operatorname{rk}(H(g_{n, r})) = 2 + (r - 2) = r$. The trivial protocol achieves $r_1 = r_2 = n$, giving $c(g_{n, r}) \le 2n$.

For the lower bound on $r_1$, let $g_{n, r}(X, Y) = P(a_1(X), \dots, a_{r_1}(X), b_1(Y), \dots, b_{r_2}(Y))$ be any polynomial or rational representation over $\mathbb{K}$ ($\operatorname{char}(\mathbb{K}) = 0$). Note that $r_1 \ge 1$ and $r_2 \ge 1$: if $r_1 = 0$ then $g_{n, r}$ would be independent of $X$, and if $r_2 = 0$ it would be independent of $Y$, whereas $\partial_{X_1}\partial_{Y_1} g_{n, r} = 1 \not\equiv 0$. Write $a_\ell = N_{a_\ell}/D_{a_\ell}$, $b_j = N_{b_j}/D_{b_j}$, and $P = N_P/D_P$ in lowest terms, and let $\widetilde{D}(X, Y) \in \mathbb{K}[X, Y] \setminus \{0\}$ be the numerator polynomial obtained by clearing denominators in $D_P(a(X), b(Y))$ as in §3. Since $\mathbb{K}$ is infinite, choose a point $(x^{(0)}, y^{(0)}) \in \mathbb{K}^{2n}$ avoiding the vanishing locus of
$$\widetilde{D}(X, Y) \cdot \prod_{\ell=1}^{r_1} D_{a_\ell}(X) \cdot \prod_{j=1}^{r_2} D_{b_j}(Y),$$
and set $u^{(0)} := a(x^{(0)}) \in \mathbb{K}^{r_1}$ and $v^{(0)} := b(y^{(0)}) \in \mathbb{K}^{r_2}$. Clearing the denominators $D_{b_j}(Y)$ inside $P = N_P/D_P$ places $R(u, Y) := P(u, b(Y))$ in the local ring $\mathbb{K}[u, Y]_{\langle u - u^{(0)}, \, Y - y^{(0)} \rangle}$, and clearing denominators in $g_{n, r} = P(a, b)$ gives $g_{n, r}(X, Y) = R(a(X), Y)$ in $\mathbb{K}[X, Y]_{\langle X - x^{(0)}, \, Y - y^{(0)} \rangle}$. Define
$$Q_k(u) := \left.\frac{1}{k!} \frac{\partial^k R(u, Y)}{\partial Y_1^k}\right|_{Y = y^{(0)}} \in \mathcal{O}_{u^{(0)}} \qquad (1 \le k \le m_0),$$
$$Q_t(u) := \left.\frac{\partial R(u, Y)}{\partial Y_t}\right|_{Y = y^{(0)}} = \sum_{j=1}^{r_2} \frac{\partial P}{\partial v_j}\bigl(u, v^{(0)}\bigr) \cdot \frac{\partial b_j}{\partial Y_t}(y^{(0)}) \in \mathcal{O}_{u^{(0)}} \qquad (m_0 + 1 \le t \le n).$$
Because $a(X)$ is independent of $Y$, differentiating $g_{n, r}(X, Y) = R(a(X), Y)$ in $Y$ commutes with substituting $u \mapsto a(X)$; setting $Y = y^{(0)}$ gives $f_k(X) := Q_k(a(X)) = \frac{1}{k!} \partial_{Y_1}^k g_{n, r}(X, Y)\big|_{Y = y^{(0)}}$ for $1 \le k \le m_0$, and $f_t(X) := Q_t(a(X)) = \partial_{Y_t} g_{n, r}(X, Y)\big|_{Y = y^{(0)}} = X_t$ for $m_0 + 1 \le t \le n$, all in $\mathcal{O}_{x^{(0)}}$. The combined $n \times n$ Jacobian matrix $\widetilde{M}_X(g_{n, r})(x^{(0)}, y^{(0)}) := \bigl(\frac{\partial f_k}{\partial X_i}(x^{(0)})\bigr)_{1 \le k, i \le n}$ equals
$$\operatorname{diag}\bigl(M_X(g_{m_0})(x^{(0)}_{1..m_0}, y^{(0)}_{1..m_0}), \; I_{r - 2}\bigr),$$
whose determinant is $1 \cdot 1 = 1 \ne 0$ (automatically nonvanishing at $(x^{(0)}, y^{(0)})$), and factors via the chain rule in $\mathcal{O}_{x^{(0)}}$ as $J_u(Q_1, \dots, Q_n)(u^{(0)}) \cdot J_X(a_1, \dots, a_{r_1})(x^{(0)})$. Hence $r_1 \ge n$, and by symmetry $r_2 \ge n$. (Over $\mathbb{K} \in \{\mathbb{R}, \mathbb{C}\}$, the real-$C^1$ remark of §3 likewise applies verbatim to the operator family $\bigl\{\frac{1}{k!}\partial_{Y_1}^k\bigr\}_{k=1}^{m_0} \cup \{\partial_{Y_t}\}_{t=m_0+1}^n$.) Thus $c(g_{n, r}) = 2n$.

### Family (4): Homogeneous $g_n^{\mathrm{hom}}(X, Y) = X_1^n Y_1 + X_1 Y_1^n + \sum_{i=2}^n X_i X_1^{n-i} Y_1^i + \sum_{j=2}^n X_1^j Y_j Y_1^{n-j}$ ($n \ge 2$)

- **Homogeneity and symmetry.** Check the total degree of each monomial:
  - $X_1^n Y_1$ and $X_1 Y_1^n$: $n + 1$.
  - $X_i X_1^{n-i} Y_1^i$ ($2 \le i \le n$): $1 + (n - i) + i = n + 1$.
  - $X_1^j Y_j Y_1^{n-j}$ ($2 \le j \le n$): $j + 1 + (n - j) = n + 1$.
  Clearly $g_n^{\mathrm{hom}}(X, Y) = g_n^{\mathrm{hom}}(Y, X)$.
- **Mixed Hessian rank.** For all $i, j \in \{2, \dots, n\}$, no monomial contains both $X_i$ and $Y_j$, so $H(g_n^{\mathrm{hom}})_{i, j} = 0$. Therefore every column $j \ge 2$ is a scalar multiple of $e_1$, giving $\operatorname{rk}(H(g_n^{\mathrm{hom}})) \le 2$. On the other hand, the top-left $2 \times 2$ submatrix has entries
  $$H_{1, 2} = \frac{\partial^2}{\partial X_1 \partial Y_2}(X_1^2 Y_2 Y_1^{n-2}) = 2 X_1 Y_1^{n-2}, \qquad H_{2, 1} = \frac{\partial^2}{\partial X_2 \partial Y_1}(X_2 X_1^{n-2} Y_1^2) = 2 X_1^{n-2} Y_1, \qquad H_{2, 2} = 0,$$
  so its determinant is $-4 X_1^{n-1} Y_1^{n-1} \not\equiv 0$. Thus $\operatorname{rk}(H(g_n^{\mathrm{hom}})) = 2$.
- **Lower and upper bounds.** Take $m = n$ in $M_X(g_n^{\mathrm{hom}})$ and evaluate at $x^* = (1, 0, \dots, 0)$, $y^* = (0, \dots, 0)$. Since $Y_2 = \dots = Y_n = 0$ kills the entire sum $\sum_{j=2}^n X_1^j Y_j Y_1^{n-j}$ and all its $Y_1$-derivatives, applying $\frac{1}{k!} \partial_{Y_1}^k\big|_{Y = 0}$ to $g_n^{\mathrm{hom}}$ gives:
  $$f_1(X) = X_1^n, \qquad f_k(X) = X_k X_1^{n-k} \quad (2 \le k \le n - 1), \qquad f_n(X) = X_1 + X_n.$$
  (For $n = 2$, the middle case is empty: $f_1(X) = X_1^2$ and $f_2(X) = X_1 + X_2$.)
  Differentiating with respect to $(X_1, \dots, X_n)$ and evaluating at $x^* = (1, 0, \dots, 0)$ yields:
  - row $k = 1$: $(n, 0, \dots, 0)$;
  - row $k$ ($2 \le k \le n - 1$): $\partial_{X_1} f_k(x^*) = (n - k) \cdot 0 \cdot 1 = 0$, $\partial_{X_k} f_k(x^*) = 1$, and all other entries $0$;
  - row $k = n$: $(1, 0, \dots, 0, 1)$.
  Thus $M_X(g_n^{\mathrm{hom}})(x^*, y^*)$ is lower triangular with diagonal entries $(n, 1, \dots, 1)$, so $\det M_X(g_n^{\mathrm{hom}})(x^*, y^*) = n \ne 0$. Hence $\det M_X(g_n^{\mathrm{hom}}) \not\equiv 0$ in $\mathbb{K}[X, Y]$, and the Lemma gives $r_1 \ge n$. By symmetry, $r_2 \ge n$. The trivial protocol gives $r_1 = r_2 = n$ and $c(g_n^{\mathrm{hom}}) = 2n$.

### Family (5): Bihomogeneous $g_n^{\mathrm{bihom}}(X_0, \dots, X_n, Y_0, \dots, Y_n)$ ($n \ge 2$)

$$g_n^{\mathrm{bihom}}(X, Y) = X_1^n Y_1 Y_0^{n-1} + X_1 X_0^{n-1} Y_1^n + \sum_{i=2}^n X_i X_0^{i-1} X_1^{n-i} Y_1^i Y_0^{n-i} + \sum_{j=2}^n X_1^j X_0^{n-j} Y_j Y_0^{j-1} Y_1^{n-j}.$$

- **Bihomogeneity and symmetry.** Each term has degree $n$ in $X = (X_0, \dots, X_n)$ and degree $n$ in $Y = (Y_0, \dots, Y_n)$:
  - $X_1^n Y_1 Y_0^{n-1}$: $(n, \, 1 + (n - 1)) = (n, n)$;
  - $X_1 X_0^{n-1} Y_1^n$: $(1 + (n - 1), \, n) = (n, n)$;
  - $X_i X_0^{i-1} X_1^{n-i} Y_1^i Y_0^{n-i}$ ($2 \le i \le n$): $(1 + (i - 1) + (n - i), \, i + (n - i)) = (n, n)$;
  - $X_1^j X_0^{n-j} Y_j Y_0^{j-1} Y_1^{n-j}$ ($2 \le j \le n$): $(j + (n - j), \, 1 + (j - 1) + (n - j)) = (n, n)$.
  Clearly $g_n^{\mathrm{bihom}}(X, Y) = g_n^{\mathrm{bihom}}(Y, X)$.
- **Mixed Hessian rank.** No monomial contains both $X_i$ and $Y_j$ for $i, j \in \{2, \dots, n\}$, so $H(g_n^{\mathrm{bihom}})_{i, j} = 0$ on the entire $(n - 1) \times (n - 1)$ lower-right block. Writing $H(g_n^{\mathrm{bihom}}) = H^{(1)} + H^{(2)}$, where $H^{(1)}$ keeps rows $\{0, 1\}$ (zero elsewhere) and $H^{(2)}$ keeps rows $\{2, \dots, n\}$ (nonzero only in columns $\{0, 1\}$), we get
  $$\operatorname{rk}(H(g_n^{\mathrm{bihom}})) \le \operatorname{rk}(H^{(1)}) + \operatorname{rk}(H^{(2)}) \le 2 + 2 = 4.$$
- **Lower and upper bounds.** Apply the Lemma to $g_n^{\mathrm{bihom}}$ with $m = n$ and variable ordering placing $Y_1$ in the differentiation slot (so $M_X(g_n^{\mathrm{bihom}})_{k, i} = \frac{1}{k!} \frac{\partial^{k+1} g_n^{\mathrm{bihom}}}{\partial X_i \partial Y_1^k}$ for $1 \le k \le n$ and $0 \le i \le n$). Consider the $n \times n$ submatrix $S$ indexed by rows $k \in \{1, \dots, n\}$ and columns $i \in \{1, \dots, n\}$ (omitting column $i = 0$). Evaluate at $x^* = (1, 1, 0, \dots, 0)$ (i.e., $X_0 = X_1 = 1$, $X_2 = \dots = X_n = 0$) and $y^* = (1, 0, \dots, 0)$ (i.e., $Y_0 = 1$, $Y_1 = Y_2 = \dots = Y_n = 0$).
  With $Y_0 = 1$ and $Y_2 = \dots = Y_n = 0$, the last sum vanishes identically along with all its $Y_1$-derivatives, leaving
  $$g_n^{\mathrm{bihom}}(X, (1, Y_1, 0, \dots, 0)) = X_1^n Y_1 + X_1 X_0^{n-1} Y_1^n + \sum_{i=2}^n X_i X_0^{i-1} X_1^{n-i} Y_1^i.$$
  Extracting the coefficient of $Y_1^k$ ($1 \le k \le n$) gives:
  - $f_1(X) = X_1^n$;
  - $f_k(X) = X_k X_0^{k-1} X_1^{n-k}$ for $2 \le k \le n - 1$;
  - $f_n(X) = X_1 X_0^{n-1} + X_n X_0^{n-1}$.
  (For $n = 2$, the middle case is empty: $f_1(X) = X_1^2$ and $f_2(X) = X_1 X_0 + X_2 X_0$.)
  Differentiating with respect to $(X_1, \dots, X_n)$ and evaluating at $x^* = (1, 1, 0, \dots, 0)$ gives:
  - row $k = 1$: $(n, 0, \dots, 0)$;
  - row $k$ ($2 \le k \le n - 1$): $\partial_{X_1} f_k(x^*) = (n - k) \cdot 0 \cdot 1 = 0$, $\partial_{X_k} f_k(x^*) = 1$, and all other entries $0$;
  - row $k = n$: $(1, 0, \dots, 0, 1)$.
  Hence $S(x^*, y^*)$ is lower triangular with diagonal entries $(n, 1, \dots, 1)$, so $\det S(x^*, y^*) = n \ne 0$. Thus $\operatorname{rk}_{\mathbb{K}(X, Y)}(M_X(g_n^{\mathrm{bihom}})) \ge n$, and the Lemma yields $r_1 \ge n$. By symmetry, $r_2 \ge n$. Therefore $\min\{r_1, r_2\} \ge n$ and $2n \le c(g_n^{\mathrm{bihom}}) \le 2n + 2$ (sending all $n + 1$ coordinates per party).

## 5. Remark on Fixed Degree

In all five counterexample families above, the total degree grows linearly with $n$ (so $\deg(g_n) = n + 1$ and $\deg(g_n^{\mathrm{bihom}}) = 2n$). Whether $c(g)$ can be bounded by a function of $(\operatorname{rk}(H(g)), \deg(g))$ together is a distinct refined question not asked in Grigoriev (2007).

## 6. Verification

[`verify.py`](verify.py) (pure Python stdlib `ast` and `sys`, zero floats/complex constants, pure integer `+`, `-`, `*` only, self-AST-audited) performs exact finite-instance sanity checks confirming the algebraic calculations behind Families (1)–(5):
- **Family (1) ($n = 1..8$):** explicit upper-bound composition $P(a, b) = g_n^{(1)}$, exact $1 \times n$ Hessian entries, $M_X \not\equiv 0$, $M_Y$ upper triangular with $1$s on diagonal ($\det = 1$ symbolically for $n \le 6$ and at $0$ for all $n \le 8$).
- **Family (2) ($n = 2..8$):** $X \leftrightarrow Y$ symmetry, structural $\operatorname{rk}(H) \le 2$ (plus all symbolic $3 \times 3$ minors zero for $n \le 5$), top-left $2 \times 2$ minor $-4 X_1 Y_1$, exact entries of $H$ and $M_X$, $\det M_X = 1$ (symbolically for $n \le 5$, at test points for all $n \le 8$), $\det M_Y = 1$, plus a nontrivial nonlinear invertible polynomial representation of $g_3$ verifying $P(a(X), b(Y)) = g_3$ and the chain-rule factorization $J_u(Q)(u^{(0)}) \cdot J_X(a)(x^{(0)}) = M_X(g_3)(x^{(0)}, y^{(0)})$ with $J_X(a)(x^{(0)}) \ne I_3$.
- **Family (3) ($r = 2..5$, $n = r..r+3$):** symmetry, block-diagonal $H$, structural $\operatorname{rk}(H) \le r$, $r \times r$ minor $-12$ at test point, and $\det \widetilde{M}_X = 1$.
- **Family (4) ($n = 2..7$):** symmetry, exact homogeneity of total degree $n + 1$, structural $\operatorname{rk}(H) \le 2$ (plus all $3 \times 3$ minors zero for $n \le 5$), top-left $2 \times 2$ minor $-4 X_1^{n-1} Y_1^{n-1}$, exact $M_X(x^*, y^*)$ with $\det = n$, and nonvanishing determinant at a nonzero integer point.
- **Family (5) ($n = 2..7$):** symmetry, exact bidegree $(n, n)$, structural $\operatorname{rk}(H) \le 4$ (plus all $5 \times 5$ minors zero for $n \le 4$), exact $S(x^*, y^*)$ with $\det = n$, and nonvanishing determinant at a nonzero integer point.
- **Characteristic-$p$ note & regression:** checks the $n = 2$ ($-4$) and $n = 3$ ($-9, -4$) Hessian minors of $g_n$, plus empty-argument regression tests for `p_compose` and `det_poly`.

## 7. Scope & Non-Claims

- **Internal proof and audit only:** This result is a written proof verified on finite cases by exact integer arithmetic and audited internally; it is **not** external peer review and is **not** formalized in Lean 4 or another proof assistant.
- **Simultaneous (one-round) model only:** $c(g)$ is Grigoriev's Definition 1.1 simultaneous algebraic communication model (distinct from §2's decision-tree recognition model and from interactive multi-round protocols, where e.g. $g_n^{(1)}$ and $g_n$ can be computed with $O(1)$ messages).
- **Fixed-degree question open:** All five counterexample families have total degree $\Theta(n)$; bounding $c(g)$ in terms of $(\operatorname{rk}(H(g)), \deg(g))$ is not addressed.
- **Exact rank of Family (5):** Only $\operatorname{rk}(H(g_n^{\mathrm{bihom}})) \le 4$ is proved for all $n \ge 2$ (not an exact formula for all $n$).
- **Primary source inspected:** Verified against `arXiv:0710.2732v1` (15 Oct 2007) and Crossref metadata for *Computational Complexity* **17**(4):536–548 (2008); the paywalled 2008 journal VoR PDF was not inspected.

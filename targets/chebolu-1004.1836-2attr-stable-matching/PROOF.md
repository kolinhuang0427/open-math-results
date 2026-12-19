# `#P`-Completeness of Counting Stable Matchings in the 1-Euclidean and 2-Attribute Models

## 1. Main Theorem

Recall the two models of Chebolu, Goldberg, and Martin [*Theoretical Computer Science* 437:35–68, 2012; `arXiv:1004.1836v4`], with $N$ men $M$ and $N$ women $W$:
- **`#SM(1-Euclidean)`:** Each man $m \in M$ has a preference point $\hat{m} \in \mathbb{Q}$ and a position point $\bar{m} \in \mathbb{Q}$; each woman $w \in W$ has a preference point $\hat{w} \in \mathbb{Q}$ and a position point $\bar{w} \in \mathbb{Q}$. Man $m$ strictly prefers $w_1$ to $w_2$ iff $|\hat{m} - \bar{w}_1| < |\hat{m} - \bar{w}_2|$; woman $w$ strictly prefers $m_1$ to $m_2$ iff $|\hat{w} - \bar{m}_1| < |\hat{w} - \bar{m}_2|$. (All instances constructed below have strictly distinct pairwise distances — no ties — and polynomial-size integer coordinates.)
- **`#SM(2-attribute)`:** Each man $m$ has $\hat{m}, \bar{m} \in \mathbb{Q}^2$ and each woman $w$ has $\hat{w}, \bar{w} \in \mathbb{Q}^2$; man $m$ prefers $w_1$ to $w_2$ iff $\hat{m} \cdot \bar{w}_1 > \hat{m} \cdot \bar{w}_2$, and analogously for women.

> **Theorem 1.** Counting the exact number of stable matchings is **$\#\mathrm{P}$-complete** in both:
> 1. the **1-Euclidean** model (`#SM(1-Euclidean)`), and
> 2. the **2-attribute dot-product** model (`#SM(2-attribute)`),
>
> even with tie-free integer coordinates of bit-length $O(N)$ (both for 1-Euclidean and for 2-attribute).

*(Context: Chebolu–Goldberg–Martin 2012 proved `#SM(1-attribute) ∈ FP`, while `#SM(k-attribute)` for $k \ge 3$ and `#SM(k-Euclidean)` for $k \ge 2$ are `#BIS`-equivalent [and exact `#P`-complete via Provan–Ball 1983's exact `#P`-completeness of `#BIS`]. Theorem 1 closes the **exact counting** complexity of both missing boundary dimensions, establishing a sharp dichotomy $k = 1 \in \mathrm{FP}$ vs. $k \ge 2$ exact `#P`-complete for dot-product and exact `#P`-complete for all $k \ge 1$ Euclidean. Note that the **approximate counting** complexity [`#BIS`-hardness vs. FPRAS] of both boundary models remains open, directly tied to approximate counting of independent sets in induced subgraphs of $\mathbb{Z}^2$ / planar bipartite graphs.)*

---

## 2. Reduction Overview

We chain three elementary, self-contained reductions:
$$
\#\mathrm{IS}(\text{3-regular planar bipartite}) \;\le_T\; \#\mathrm{IS}(\text{induced subgraphs of }\mathbb{Z}^2) \;\le_{\text{pars}}\; \#\mathrm{SM}(1\text{-Euclidean}) \;\le_{\text{pars}}\; \#\mathrm{SM}(2\text{-attribute}).
$$
1. **Lemma 1 (`#Grid-IS` is $\#\mathrm{P}$-complete):** Exact counting of independent sets in induced subgraphs of the 2D square grid $\mathbb{Z}^2$ is $\#\mathrm{P}$-complete, by a polynomial-time Turing reduction from counting independent sets in 3-regular planar bipartite graphs (which is $\#\mathrm{P}$-complete by Xia, Zhang, and Zhao, *TCS* 384:111–125, 2007, Theorem 9).
2. **Lemma 2 (`#Grid-IS` $\le_{\text{pars}}$ `#SM(1-Euclidean)`):** Every finite induced subgraph $H = (V, E)$ of $\mathbb{Z}^2$ reduces parsimoniously (`#SM = #IS(H)` identically!) to a tie-free integer-coordinate 1-Euclidean instance on $2|V|$ men and $2|V|$ women with $O(|V|)$-bit coordinates.
3. **Lemma 3 (`#SM(1-Euclidean)` $\le_{\text{pars}}$ `#SM(2-attribute)`):** The standard parabola lift embeds every 1-Euclidean instance identically into a 2-attribute dot-product instance.

Membership of both problems in $\#\mathrm{P}$ is immediate: a candidate bijection $\mu : M \to W$ can be verified stable in $O(N^2)$ rational comparisons (computing squared distances or dot products exactly).

---

## 3. Proof of Lemma 1 (`#Grid-IS` is $\#\mathrm{P}$-Complete)

Let $G = (A \sqcup B, E)$ be a 3-regular planar bipartite graph with $n = |A \sqcup B|$ vertices and $m = |E| = 3n/2$ edges. We assume $m \ge 1$ (else $\#\mathrm{IS}(G) = 2^n$).

### Step 1: Induced odd-length grid subdivisions $G^{(L)}$

By Valiant [*IEEE Trans. Comput.* C-30:135–140, 1981], $G$ admits a polynomial-time-computable orthogonal grid embedding in an $O(n) \times O(n)$ integer grid, with vertices at distinct grid points and edges drawn as internally vertex-disjoint grid paths of total length $O(n^2)$. Let $\ell_{\max}^{\mathrm{raw}} = O(n^2)$ be the maximum number of grid edges in any edge path of this embedding.

Fix an even scaling factor $S := 8 \ell_{\max}^{\mathrm{raw}} + 8 m + 32 = O(n^2)$. Scale every coordinate by $S$, so every vertex $v \in V(G)$ sits at $(S x_v, S y_v)$ (even coordinate sum) and every edge path consists of straight segments of length $S$ staying at $\ell_\infty$-distance $\ge S$ from all non-incident segments and vertices.

- **Bipartite parity shift:** For every vertex $v \in B$ (all of degree $3$), shift $v$ from $(S x_v, S y_v)$ to $(S x_v + 1, S y_v)$ (odd coordinate sum), and reroute its three incident grid rays inside the empty radius-$4$ box $[S x_v - 4, S x_v + 4] \times [S y_v - 4, S y_v + 4]$ (using relative coordinates centered at $(S x_v, S y_v)$ and target $v' = (1, 0)$):
  - incoming ray from `E` $(4, 0)$: $(4,0)-(3,0)-(2,0)-(1,0)$;
  - incoming ray from `W` $(-4, 0)$: $(-4,0)-(-3,0)-(-2,0)-(-1,0)-(0,0)-(1,0)$;
  - incoming ray from `N` $(0, 4)$: $(0,4)-(0,3)-(1,3)-(1,2)-(1,1)-(1,0)$;
  - incoming ray from `S` $(0, -4)$: $(0,-4)-(0,-3)-(1,-3)-(1,-2)-(1,-1)-(1,0)$.

  Every pair of non-consecutive vertices among any three of these four paths has $\ell_1$-distance $\ge 2$ (for instance, $(0,0)$ is at distance $2$ from $(1,1)$ and $(1,-1)$; $(-1,0)$ is at distance $3$ from $(1,1)$ and $(1,-1)$; $(2,0)$ is at distance $2$ from $(1,1)$ and $(1,-1)$; $(1,1)$ is at distance $2$ from $(1,-1)$). Thus all three rerouted rays are induced and mutually non-adjacent except at their common endpoint $(1, 0)$.
  Similarly, at every $u \in A$ (unshifted at $(S x_u, S y_u)$), the rays leave along the four cardinal directions $(\pm 1, 0), (0, \pm 1)$ whose pairwise distances are $\ge 2$, and every path corner at a scaled bend $(S x, S y)$ has two perpendicular rays at distance $\ge 2$ between non-consecutive vertices.

  Hence the resulting graph $H_0$ is an **induced subgraph of $\mathbb{Z}^2$** in which every original edge $e = (u, v) \in E$ is replaced by an induced grid path $P_e$ of some length $\ell_e$. Because $u \in A$ has even coordinate sum and $v \in B$ has odd coordinate sum, **every $\ell_e$ is odd**, and $L_0 := \max_{e \in E} \ell_e \le S \ell_{\max}^{\mathrm{raw}} + 4$.

- **Exact uniform odd padding:** Pick one original unit grid segment of each edge $e$ in the unscaled drawing. After scaling by $S$, its interior subsegment of length $S - 8$ is at $\ell_\infty$-distance $\ge S$ from all other edges and vertices (and $\ge 4$ from the ends of that scaled unit segment). On one side of this subsegment lies an empty rectangle of length $S - 8$ and depth $H := \lfloor S/2 \rfloor - 4$. Placing $K := \lfloor (S - 8)/4 \rfloor$ disjoint rectangular U-detours of width $2$ (spaced by $2$ units along the subsegment, so consecutive detours stay at $\ell_1$-distance $\ge 2$) and individual heights $h_1, \dots, h_K \in \{0, 1, \dots, H\}$ adds **exactly** $2 \sum_{i=1}^K h_i$ to $\ell_e$ while remaining an induced subgraph of $\mathbb{Z}^2$. Since $S = 8 \ell_{\max}^{\mathrm{raw}} + 8m + 32 \ge 48$ (as $\ell_{\max}^{\mathrm{raw}}, m \ge 1$), we have
  $$2 K H \;\ge\; 2 \cdot \frac{S - 11}{4} \cdot \frac{S - 10}{2} \;=\; \frac{S^2 - 21 S + 110}{4} \;>\; \frac{S^2}{8} \;>\; S \ell_{\max}^{\mathrm{raw}} + 2m + 4 \;\ge\; L_0 + 2m$$
  (using $S^2/8 - 21S/4 = S(S - 42)/8 > 0$ and $S\ell_{\max}^{\mathrm{raw}} + 2m + 4 = S(S/8 - m - 4) + 2m + 4 < S^2/8$).

  Therefore, for **every** $j \in \{0, 1, \dots, m\}$, setting $L_j := L_0 + 2j$ (odd!) and writing $(L_j - \ell_e)/2 = q H + r$ ($0 \le q \le K - 1$, $0 \le r < H$, since $(L_j - \ell_e)/2 < KH$) yields an explicit induced subgraph $G^{(L_j)}$ of $\mathbb{Z}^2$ of size $O(m L_j) = O(n^5)$ in which **every** edge $e \in E(G)$ is replaced by an induced path of the **exact same odd length $L_j$**.

### Step 2: Exact Binet interpolation over $\mathbb{Q}(\sqrt{5})$

Let $F_0 = 0, F_1 = 1, F_{k+2} = F_{k+1} + F_k$ be the Fibonacci numbers. For a path $u = z_0 - z_1 - \dots - z_L = v$ of length $L \ge 1$, the number of independent sets on the internal vertices $\{z_1, \dots, z_{L-1}\}$ compatible with boundary values $(x_u, x_v) \in \{0, 1\}^2$ is:
- $(0, 0)$: free path on $L - 1$ vertices $\implies F_{L+1}$ (check: $L = 1 \Rightarrow 1 = F_2$; $L = 2 \Rightarrow 2 = F_3$);
- $(0, 1)$ or $(1, 0)$: free path on $L - 2$ vertices $\implies F_L$ (check: $L = 1 \Rightarrow 1 = F_1$; $L = 2 \Rightarrow 1 = F_2$);
- $(1, 1)$: free path on $L - 3$ vertices (or $0$ if $L = 1$) $\implies F_{L-1}$ (check: $L = 1 \Rightarrow 0 = F_0$; $L = 2 \Rightarrow 1 = F_1$; $L = 3 \Rightarrow 1 = F_2$).

Hence, denoting by $e_{ab}(x)$ the number of edges $(u, v) \in E$ with $\{x_u, x_v\} = \{a, b\}$ (so $e_{00} + e_{01} + e_{11} = m$),
$$\#\mathrm{IS}(G^{(L)}) \;=\; \sum_{x \in \{0, 1\}^V} F_{L+1}^{e_{00}(x)} F_L^{e_{01}(x)} F_{L-1}^{e_{11}(x)}.$$

Let $\varphi := \frac{1 + \sqrt{5}}{2}$ and $\psi := \frac{\sqrt{5} - 1}{2} = \varphi^{-1}$. For every **odd** integer $L \ge 1$, Binet's formula gives (since $(-\psi)^L = -\psi^L$ and $(-\psi)^{L\pm 1} = +\psi^{L\pm 1}$):
$$F_L = \frac{\varphi^L + \psi^L}{\sqrt{5}} = \frac{\varphi^L}{\sqrt{5}}(1 + u), \qquad F_{L+1} = \frac{\varphi^{L+1} - \psi^{L+1}}{\sqrt{5}} = \frac{\varphi^{L+1}}{\sqrt{5}}(1 - \psi^2 u), \qquad F_{L-1} = \frac{\varphi^{L-1} - \psi^{L-1}}{\sqrt{5}} = \frac{\varphi^{L-1}}{\sqrt{5}}(1 - \varphi^2 u),$$
where $u := \psi^{2L} = \varphi^{-2L} \in \mathbb{Q}(\sqrt{5})$. Substituting into $\#\mathrm{IS}(G^{(L)})$ yields
$$(\sqrt{5})^m \psi^{L m}\, \#\mathrm{IS}(G^{(L)}) \;=\; Q(\psi^{2L}),$$
where $Q(u) \in \mathbb{Q}(\sqrt{5})[u]$ is the univariate polynomial **independent of $L$** given by
$$Q(u) \;:=\; \sum_{x \in \{0, 1\}^V} \varphi^{e_{00}(x) - e_{11}(x)}\, (1 - \psi^2 u)^{e_{00}(x)} (1 + u)^{e_{01}(x)} (1 - \varphi^2 u)^{e_{11}(x)}.$$
Observe that:
1. $\deg Q \le m$ (since $e_{00} + e_{01} + e_{11} = m$).
2. At $L = 1$ ($u = \psi^2$), the identity holds identically, giving $Q(\psi^2) = (\sqrt{5})^m \psi^m \#\mathrm{IS}(G^{(1)}) = (\sqrt{5})^m \psi^m \#\mathrm{IS}(G)$.
3. The $m + 1$ points $u_j := \psi^{2(L_0 + 2j)}$ ($j = 0, 1, \dots, m$) are pairwise distinct (as $0 < \psi < 1$).

Query `#Grid-IS` on $G^{(L_j)}$ for $j = 0, 1, \dots, m$ to obtain $y_j := (\sqrt{5})^m \psi^{L_j m} \#\mathrm{IS}(G^{(L_j)}) = Q(u_j) \in \mathbb{Q}(\sqrt{5})$. Exact Lagrange interpolation in the quadratic field $\mathbb{Q}(\sqrt{5})$ (representing $a + b\sqrt{5}$ with $a, b \in \mathbb{Q}$) computes
$$Q(\psi^2) \;=\; \sum_{j=0}^m y_j \prod_{i \ne j} \frac{\psi^2 - u_i}{u_j - u_i}, \qquad \#\mathrm{IS}(G) \;=\; Q(\psi^2)\, \frac{\varphi^m}{(\sqrt{5})^m}.$$
Every field element $\psi^{2L_j}$ has numerator/denominator bit-length $O(L_j) = O(n^4)$ (since $\varphi^k = \frac{L_k + F_k \sqrt{5}}{2}$ with Lucas/Fibonacci numbers $F_k, L_k \le 2^k$), and $\#\mathrm{IS}(G^{(L_j)}) \le 2^{|V(G^{(L_j)})|} = 2^{O(n^5)}$. Thus all Lagrange numerators, denominators, and intermediate products have bit-length $\operatorname{poly}(n)$, so the entire Turing reduction runs in $\operatorname{poly}(n)$ time. $\square$

---

## 4. Proof of Lemma 2 (`#Grid-IS` $\le_{\text{pars}}$ `#SM(1-Euclidean)`)

Let $H = (V, E)$ be any finite induced subgraph of $\mathbb{Z}^2$ with $n = |V| \ge 1$. Partition $V$ by checkerboard parity into
$$L := \{(i, j) \in V : i + j \equiv 0 \pmod 2\}, \qquad R := \{(i, j) \in V : i + j \equiv 1 \pmod 2\}.$$
For each vertex $z = (i, j) \in V$, define its rotated coordinates
$$U(z) := i + j, \qquad V_c(z) := i - j.$$
Notice:
- For every $u \in L$, $U(u)$ and $V_c(u)$ are both **even**; for every $v \in R$, $U(v)$ and $V_c(v)$ are both **odd**.
- Consequently, for every $u \in L$ and $v \in R$, **both $|U(u) - U(v)|$ and $|V_c(u) - V_c(v)|$ are positive odd integers** ($\in \{1, 3, 5, \dots\}$)!
- Moreover, $uv \in E(H) \iff |i_u - i_v| + |j_u - j_v| = 1 \iff \bigl(|U(u) - U(v)| = 1 \text{ and } |V_c(u) - V_c(v)| = 1\bigr)$!

### Construction of the integer 1-Euclidean instance

Label $L = \{u_0, \dots, u_{n_L - 1}\}$ and $R = \{v_0, \dots, v_{n_R - 1}\}$. Set positive integers (all of bit-length $O(n)$):
$$\delta := 10, \qquad S := 1000 \cdot 7^{2n}, \qquad R_{\mathrm{rad}} := \frac{6}{5} S = 1200 \cdot 7^{2n},$$
$$Y_0 := 100 S \bigl(1 + \max_{z \in V} |V_c(z)|\bigr), \qquad \alpha_p := 100 \cdot 7^p \;\; (0 \le p < n_L), \qquad \beta_q := 100 \cdot 7^{n + q} \;\; (0 \le q < n_R).$$
Note that $\alpha_p + \beta_q + \delta \le 100(7^{n-1} + 7^{2n-1}) + 10 < 200 \cdot 7^{2n-1} < S / 30 < S / 10$, and $S$ is divisible by $100$ (and $R_{\mathrm{rad}}$ is divisible by $100$ and equals $\frac{6}{5} S$).

Create $2|V|$ men and $2|V|$ women — two men and two women for each vertex:
- For each $u_p \in L$ (with $U_p = U(u_p) S$, $V_p = Y_0 + V_c(u_p) S$): men $m_p, m'_p$ and women $w_p, w'_p$, with
  $$\begin{aligned}
  \bar{w}_p &= U_p + \alpha_p, & \bar{w}'_p &= \bar{w}_p + \delta, & \hat{m}_p &= \bar{w}_p - 1, & \hat{m}'_p &= \bar{w}'_p + 1, \\
  \hat{w}_p &= V_p + \alpha_p, & \bar{m}'_p &= \hat{w}_p + 1, & \bar{m}_p &= \hat{w}_p + R_{\mathrm{rad}}, & \hat{w}'_p &= \bar{m}_p + 1.
  \end{aligned}$$
- For each $v_q \in R$ (with $U_q = U(v_q) S$, $V_q = Y_0 + V_c(v_q) S$): men $m_q, m'_q$ and women $w_q, w'_q$, with
  $$\begin{aligned}
  \hat{m}_q &= U_q - \beta_q, & \bar{w}_q &= \hat{m}_q + 1, & \bar{w}'_q &= \hat{m}_q + R_{\mathrm{rad}}, & \hat{m}'_q &= \bar{w}'_q + 1, \\
  \bar{m}_q &= V_q - \beta_q, & \bar{m}'_q &= \bar{m}_q + \delta, & \hat{w}_q &= \bar{m}'_q + 1, & \hat{w}'_q &= \bar{m}_q - 1.
  \end{aligned}$$

### Strict tie-freeness (3-line base-7 argument)

Write every position or preference point on the $x$-axis as $k S + 100 \sigma \cdot 7^r + s$, where $k \in \mathbb{Z}$, $\sigma \in \{+1, -1\}$, $r \in \{0, \dots, 2n - 1\}$, and $s \in \{-1, 0, 1, 10, 11\}$ (noting that $R_{\mathrm{rad}} = \frac{6}{5} S = S + 200 \cdot 7^{2n}$ contributes $+2 \cdot 7^{2n}$ modulo $10 \cdot 7^{2n}$ on $W'_R := \{w'_q : v_q \in R\}$ and $M'_R := \{m'_q : v_q \in R\}$).
For any fixed man $m$ and two distinct women $w_1, w_2$:
- All $\bar{w}$ are pairwise distinct (their coefficients of $100 \cdot 7^r$ for $r \le 2n - 1$ are unique except within $(w_p, w'_p)$ where $s \in \{0, 10\}$ and $(w_q, w'_q)$ where $s \in \{1, 0\}$).
- Thus $|\hat{m} - \bar{w}_1| = |\hat{m} - \bar{w}_2|$ holds iff $\bar{w}_1 + \bar{w}_2 = 2 \hat{m}$. Writing $d := s_1 + s_2 - 2 s_m$, we have $|d| \le |11 + 11 - 2(-1)| = 24 < 100$ (in fact $s_1, s_2 \in \{0, 1, 10\}$ and $s_m \in \{-1, 0, 1, 11\}$, so $d \in [-22, 22]$), so $100 \mid d$ forces **$d = 0$** AND exact vanishing of the integer combination
  $$E \;:=\; \bigl(\sigma_1 7^{r_1} + \sigma_2 7^{r_2} - 2 \sigma_m 7^{r_m}\bigr) \;+\; \bigl(2 \mathbf{1}_{w_1 \in W'_R} + 2 \mathbf{1}_{w_2 \in W'_R} - 4 \mathbf{1}_{m \in M'_R}\bigr) \cdot 7^{2n} \;=\; 0 \pmod{10 \cdot 7^{2n}}.$$
  Look at the residue modulo $7^{2n}$! Every coefficient of $7^r$ ($0 \le r < 2n$) in $E_0 := \sigma_1 7^{r_1} + \sigma_2 7^{r_2} - 2 \sigma_m 7^{r_m}$ lies in $\{-4, \dots, 4\}$. Since $|E_0| \le 4 \cdot 7^{2n - 1} < 7^{2n}$, we have $7^{2n} \mid E_0 \iff E_0 = 0$.
  And if $E_0 \ne 0$, let $r^* \in \{0, \dots, 2n - 1\}$ be the largest index appearing with nonzero coefficient $c_{r^*} \in \{-4, \dots, 4\} \setminus \{0\}$; then
  $$|E_0| \;\ge\; |c_{r^*}| 7^{r^*} - \sum_{r=0}^{r^*-1} 3 \cdot 7^r \;=\; |c_{r^*}| 7^{r^*} - \frac{7^{r^*} - 1}{2} \;>\; \frac{7^{r^*}}{2} \;>\; 0.$$
  (Note: the sum of absolute values of all remaining coefficients is at most $3$ because the total $\ell_1$-norm of $(1, 1, -2)$ is $4$ and $|c_{r^*}| \ge 1$!)
  Hence $E_0 = 0$, which forces $r_1 = r_2 = r_m$ and $\sigma_1 = \sigma_2 = \sigma_m$ (as the only way to cancel $\sigma_1, \sigma_2, -2\sigma_m$ at $r^*$ is $\sigma_1 = \sigma_2 = \sigma_m$!). Thus $\{w_1, w_2\} = \{w_p, w'_p\}$ (giving $s_1 + s_2 = 10$ while $2 s_m \in \{-2, 22\}$, so $d \ne 0$!) or $\{w_1, w_2\} = \{w_q, w'_q\}$ (giving $s_1 + s_2 = 1$ while $2 s_m \in \{0, 2\}$, so $d \ne 0$!).

The exact same base-$7$ argument holds on the $y$-axis for every woman $w$ and two distinct men $m_1, m_2$ (with $R_{\mathrm{rad}}$ contributing $+2 \cdot 7^{2n}$ only on $m_p, w'_p$, and $|d| \le 22 < 100$ since $s_{m_1}, s_{m_2} \in \{0, 1, 10\}$ and $s_w \in \{-1, 0, 1, 11\}$, again leaving $E_0 \equiv 0 \pmod{7^{2n}}$ and forcing $r_1 = r_2 = r_w$ and $\sigma_1 = \sigma_2 = \sigma_w$). Then $\{m_1, m_2\} = \{m_p, m'_p\}$ gives $s_1 + s_2 = 0 + 1 = 1 \notin \{0, 2\} \ni 2 s_w$ (for $w_p: s_w = 0$, $w'_p: s_w = 1$, so $d \ne 0$), and $\{m_1, m_2\} = \{m_q, m'_q\}$ gives $s_1 + s_2 = 0 + 10 = 10 \notin \{-2, 22\} \ni 2 s_w$ (for $w_q: s_w = 11$, $w'_q: s_w = -1$, so $d \ne 0$). Hence **all** preference lists are strictly ordered with **zero ties** for every $H$!

### Proof of exact bijection `#SM = #IS(H)`

Note that the distances within each gadget (and to every non-gadget agent) satisfy:
- For $u_p \in L$:
  - $d(m_p, w_p) = 1$, $d(m_p, w'_p) = \delta + 1 = 11$. For any woman $w_{p'}, w'_{p'}$ ($p' \ne p$) of $L$: if $U(u_{p'}) = U(u_p)$, then $d \ge |\alpha_{p'} - \alpha_p| - \delta - 1 \ge 100(7 - 1) - 11 = 589 > 11$; if $U(u_{p'}) \ne U(u_p)$, then $d \ge 2S - S/10 > 11$. For any woman $w_q, w'_q$ of $R$: $d \ge \min(S, |R_{\mathrm{rad}} - S|) - S/10 - 1 = S/10 - 1 > 4898 > 11$ (since $R_{\mathrm{rad}} = \frac{6}{5} S$, $S \ge 49{,}000$, and $\alpha_p + \beta_q + \delta < S/10$).
  - $d(m'_p, w'_p) = 1$, $d(m'_p, w_p) = \delta + 1 = 11$, and every other woman likewise lies at distance $\ge \min(589, S/10 - 1) > 11$.
  - $d(w_p, m'_p) = 1$, $d(w_p, m_p) = R_{\mathrm{rad}}$; $d(w'_p, m_p) = 1$, $d(w'_p, m'_p) = R_{\mathrm{rad}}$ (since $\hat{w}'_p = \hat{w}_p + R_{\mathrm{rad}} + 1$ and $\bar{m}'_p = \hat{w}_p + 1$).
- For $v_q \in R$:
  - $d(w_q, m'_q) = 1$, $d(w_q, m_q) = \delta + 1 = 11$. For any man $m_{q'}, m'_{q'}$ ($q' \ne q$) of $R$: if $V_c(v_{q'}) = V_c(v_q)$, then $d \ge |\beta_{q'} - \beta_q| - \delta - 1 \ge 100 \cdot 7^n (7 - 1) - 11 \ge 4189 > 11$; otherwise $d \ge 2S - S/10 > 11$. For any man $m_p, m'_p$ of $L$: $d \ge \min(S, |R_{\mathrm{rad}} - S|) - S/10 - 1 = S/10 - 1 > 4898 > 11$.
  - $d(w'_q, m_q) = 1$, $d(w'_q, m'_q) = \delta + 1 = 11$, and every other man likewise lies at distance $\ge \min(4189, S/10 - 1) > 11$.
  - $d(m_q, w_q) = 1$, $d(m_q, w'_q) = R_{\mathrm{rad}}$; $d(m'_q, w'_q) = 1$, $d(m'_q, w_q) = R_{\mathrm{rad}}$ (since $\hat{m}'_q = \hat{m}_q + R_{\mathrm{rad}} + 1$ and $\bar{w}_q = \hat{m}_q + 1$).

**Claim 1 (Forced gadget structure).** Every stable matching $\mu$ satisfies $\{\mu(m_p), \mu(m'_p)\} = \{w_p, w'_p\}$ for all $u_p \in L$ and $\{\mu(w_q), \mu(w'_q)\} = \{m_q, m'_q\}$ for all $v_q \in R$.

*Proof.* Run men-proposing Gale–Shapley: every man ($m_p, m'_p, m_q, m'_q$) proposes to his unique #1 woman ($w_p, w'_p, w_q, w'_q$ respectively, each at distance $1$). Since these $2|V|$ women are pairwise distinct, all proposals are accepted immediately, giving the man-optimal stable matching $M_0$ in which $m_p \leftrightarrow w_p$, $m'_p \leftrightarrow w'_p$, $m_q \leftrightarrow w_q$, $m'_q \leftrightarrow w'_q$.

Symmetrically, run women-proposing Gale–Shapley: every woman ($w_p, w'_p, w_q, w'_q$) proposes to her unique #1 man ($m'_p, m_p, m'_q, m_q$ respectively, each at distance $1$). These $2|V|$ men are pairwise distinct, giving the woman-optimal stable matching $M_z$ in which $m_p \leftrightarrow w'_p$, $m'_p \leftrightarrow w_p$, $m_q \leftrightarrow w'_q$, $m'_q \leftrightarrow w_q$.

By the lattice property of stable matchings, in **every** stable matching $\mu$, every man $m$ weakly prefers $\mu(m)$ to $M_z(m)$ (his partner in $M_z$), and every woman $w$ weakly prefers $\mu(w)$ to $M_0(w)$.
- For every $u_p \in L$: the only women whom $m_p$ weakly prefers to $M_z(m_p) = w'_p$ (distance $11$) are $\{w_p, w'_p\}$ (since all other women are at distance $\ge 589 > 11$). Likewise for $m'_p$. Hence $\{\mu(m_p), \mu(m'_p)\} = \{w_p, w'_p\}$.
- For every $v_q \in R$: the only men whom $w_q$ weakly prefers to $M_0(w_q) = m_q$ (distance $11$) are $\{m_q, m'_q\}$ (since all other men are at distance $\ge 4189 > 11$). Likewise for $w'_q$. Hence $\{\mu(w_q), \mu(w'_q)\} = \{m_q, m'_q\}$. $\square$

**Claim 2 (Exact correspondence with independent sets of $H$).** Given any gadget configuration $(x, y) \in \{0, 1\}^L \times \{0, 1\}^R$ (where $x_p = 0$ means $m_p \leftrightarrow w_p, m'_p \leftrightarrow w'_p$ and $x_p = 1$ means $m_p \leftrightarrow w'_p, m'_p \leftrightarrow w_p$; and $y_q = 0$ means $m_q \leftrightarrow w_q, m'_q \leftrightarrow w'_q$ and $y_q = 1$ means $m_q \leftrightarrow w'_q, m'_q \leftrightarrow w_q$), the corresponding matching $\mu_{x, y}$ is stable **if and only if** the set
$$I(x, y) \;:=\; \{u_p \in L : x_p = 0\} \;\cup\; \{v_q \in R : y_q = 1\}$$
is an independent set of $H$ (i.e., there is no edge $u_p v_q \in E(H)$ with $x_p = 0$ and $y_q = 1$).

*Proof.* Every agent is in a matched pair of his/her own gadget; inspect all possible blocking pairs $(m, w)$:
1. **Internal pairs (same gadget):** Each gadget's states `0` and `1` are its $M_0$ and $M_z$ restrictions, hence internally stable.
2. **Men $m \in \{m_p, m'_p\}$ ($u_p \in L$) with any woman $w \notin \{w_p, w'_p\}$:** $m$ is matched within distance $11$, whereas $w$ is at distance $\ge 589 > 11$. Never blocks.
3. **Women $w \in \{w_q, w'_q\}$ ($v_q \in R$) with any man $m \notin \{m_q, m'_q\}$:** $w$ is matched within distance $11$, whereas $m$ is at distance $\ge 4189 > 11$. Never blocks.
4. **Remaining pairs: $m \in \{m_q, m'_q\}$ ($v_q \in R$) with $w \in \{w_p, w'_p\}$ ($u_p \in L$):**
   Let $\Delta U := |U(u_p) - U(v_q)| \in \{1, 3, 5, \dots\}$ and $\Delta V := |V_c(u_p) - V_c(v_q)| \in \{1, 3, 5, \dots\}$. Notice that $\alpha_p + \beta_q + \delta < S / 10$, while $R_{\mathrm{rad}} = \frac{6}{5} S$:
   - **If $\Delta U \ge 3$:** Then on the $x$-side,
     $$d(m, w) \;\ge\; 3S - (\alpha_p + \beta_q + \delta + R_{\mathrm{rad}} + 1) \;>\; \frac{17}{10} S - 1 \;>\; \frac{6}{5} S \;=\; R_{\mathrm{rad}} \;\ge\; d(m, \mu_{x,y}(m)).$$
     Thus $m$ strictly prefers $\mu_{x,y}(m)$ to $w$. Never blocks.
   - **If $\Delta V \ge 3$:** Then on the $y$-side,
     $$d(w, m) \;\ge\; 3S - (\alpha_p + \beta_q + \delta + R_{\mathrm{rad}} + 1) \;>\; \frac{17}{10} S - 1 \;>\; R_{\mathrm{rad}} \;\ge\; d(w, \mu_{x,y}(w)).$$
     Thus $w$ strictly prefers $\mu_{x,y}(w)$ to $m$. Never blocks.
   - **If $\Delta U = 1$ and $\Delta V = 1$ (i.e., $u_p v_q \in E(H)$):**
     - If $y_q = 0$: both $m_q$ and $m'_q$ are matched at distance $1$. Here $d(m_q, w_p) \ge S - \alpha_p - \beta_q - \delta > \frac{9}{10} S > 1$, and $d(m'_q, w_p) \ge |R_{\mathrm{rad}} + 1 \pm S| - \alpha_p - \beta_q - \delta \ge \frac{1}{5} S - \frac{1}{10} S = \frac{1}{10} S > 1$ (and identically for $w'_p$, differing by $\delta = 10$). Never blocks.
     - If $x_p = 1$: both $w_p$ and $w'_p$ are matched at distance $1$ ($w_p \leftrightarrow m'_p$ and $w'_p \leftrightarrow m_p$). Identically, $d(w_p, m) \ge S - \alpha_p - \beta_q - \delta > 1$ and $d(w'_p, m) \ge |R_{\mathrm{rad}} + 1 \pm S| - \alpha_p - \beta_q - \delta > \frac{1}{10} S > 1$ for both $m \in \{m_q, m'_q\}$. Never blocks.
     - If $x_p = 0$ and $y_q = 1$: consider the pair $(m_q, w_p)$.
       - Man $m_q$ is matched to $w'_q$ at distance $R_{\mathrm{rad}} = \frac{6}{5} S$, whereas $d(m_q, w_p) \le S + \alpha_p + \beta_q < \frac{11}{10} S < R_{\mathrm{rad}}$. So $m_q$ strictly prefers $w_p$ to $w'_q$.
       - Woman $w_p$ is matched to $m_p$ at distance $R_{\mathrm{rad}} = \frac{6}{5} S$, whereas $d(w_p, m_q) \le S + \alpha_p + \beta_q < \frac{11}{10} S < R_{\mathrm{rad}}$. So $w_p$ strictly prefers $m_q$ to $m_p$.
       - Hence $(m_q, w_p)$ blocks $\mu_{x, y}$.

Therefore $\mu_{x, y}$ is stable iff $I(x, y)$ is an independent set of $H$. Since $(x, y) \mapsto I(x, y)$ is a bijection between $\{0, 1\}^L \times \{0, 1\}^R$ and $2^V$, we get $\#\mathrm{SM} = \#\mathrm{IS}(H)$ identically. $\square$

---

## 5. Proof of Lemma 3 (`#SM(1-Euclidean)` $\le_{\text{pars}}$ `#SM(2-attribute)`)

Given any 1-Euclidean instance $(\hat{m}, \bar{m}, \hat{w}, \bar{w})_{m \in M, w \in W}$ with integer coordinates, define 2D vectors:
$$\hat{m}^{(2)} := (2\hat{m},\; 1), \qquad \bar{m}^{(2)} := (\bar{m},\; -\bar{m}^2), \qquad \hat{w}^{(2)} := (2\hat{w},\; 1), \qquad \bar{w}^{(2)} := (\bar{w},\; -\bar{w}^2).$$
Then for every man $m \in M$ and woman $w \in W$,
$$\hat{m}^{(2)} \cdot \bar{w}^{(2)} \;=\; 2 \hat{m} \bar{w} - \bar{w}^2 \;=\; \hat{m}^2 - (\hat{m} - \bar{w})^2.$$
Since $\hat{m}^2$ does not depend on $w$, we have $\hat{m}^{(2)} \cdot \bar{w}_1^{(2)} > \hat{m}^{(2)} \cdot \bar{w}_2^{(2)} \iff |\hat{m} - \bar{w}_1| < |\hat{m} - \bar{w}_2|$. Symmetrically, $\hat{w}^{(2)} \cdot \bar{m}_1^{(2)} > \hat{w}^{(2)} \cdot \bar{m}_2^{(2)} \iff |\hat{w} - \bar{m}_1| < |\hat{w} - \bar{m}_2|$. Thus every agent's strict preference list is preserved identically, so the sets of stable matchings coincide identically. All coordinates are integers of at most twice the bit-length of the 1-Euclidean coordinates ($O(n)$ bits). $\square$

*(Combined with Lemmas 1–2 and membership in $\#\mathrm{P}$, this proves Theorem 1! $\square$)*

---

## 6. Verification Receipt

- `targets/chebolu-1004.1836-2attr-stable-matching/verify.py` (strict zero-float `int`/`Fraction`, run with `.venv/bin/python -B -W error -u`):
  - **Check 1 (Lemma 1):** Exact Binet $\mathbb{Q}(\sqrt{5})$ interpolation recovering `#IS(G)` from `#IS(G^{(L_0+2j)})` ($j = 0..m$) on $C_4$, $C_6$, $K_{3,3}$, 3-prism, and $K_4$, plus explicit verification of the parity-shift rerouting (all 4 subsets of 3 cardinal rays) and U-detour inducedness in $\mathbb{Z}^2$.
  - **Check 2 (Lemma 2):** Exact integer tie-free 1-Euclidean instance (base-7 offsets $\alpha_p = 100 \cdot 7^p$, $\beta_q = 100 \cdot 7^{n+q}$, $S = 1000 \cdot 7^{2n}$, $R_{\mathrm{rad}} = \frac{6}{5} S$, $\delta = 10$): verifies **zero ties** and exact equality **TRUE `#SM` (via Gale–Shapley + full rotation enumeration) `==` `#IS(H)`** on $2 \times 2$ (`7`), $3 \times 3$ (`63`), $4 \times 4$ (`1,234`), and 15 random induced subgraphs of the $5 \times 5$ and $6 \times 6$ grids!
  - **Check 3 (Lemma 3):** Verifies exact preference-list identity between 1-Euclidean and 2-attribute dot-product coordinates on $2 \times 2$, $3 \times 3$, and $4 \times 4$ grids.

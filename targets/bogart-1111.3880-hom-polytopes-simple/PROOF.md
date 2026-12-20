# Refutation of Conjecture 6.4 of Bogart–Contois–Gubeladze (*Hom-polytopes*, `arXiv:1111.3880v3`)

## Theorem

Let $d, e, m, n$ be integers with $2 \le d < e$, $m \ge d + 2$, and $n \ge e + 1$. Then there exists a nonempty open subset $\Omega_{d,e,m,n} \subseteq R_{d,m} \times R'_{e,n}$ such that for every $(M, M') \in \Omega_{d,e,m,n}$, the polytope $\operatorname{Hom}(P(M), Q(M'))$ possesses a vertex map $f_{M,M'}: P(M) \to Q(M')$ of full rank $\operatorname{rank} f_{M,M'} = d = \min(d, e)$ that lies on at least
$$e(d+1) + (e - d)(m - d - 1) \ge e(d+1) + 1 = \dim \operatorname{Hom}(P(M), Q(M')) + 1$$
distinct facets of $\operatorname{Hom}(P(M), Q(M'))$, and is therefore **not** a simple vertex.

Consequently, no dense open subset $U_{d,e,m,n} \subseteq R_{d,m} \times R'_{e,n}$ satisfies the conclusion of Conjecture 6.4 of `arXiv:1111.3880v3` (*Math. Z.* **273**(3–4):1267–1296, 2013). In particular, the conjecture fails at the minimal dimension/size tuple $(d, e, m, n) = (2, 3, 4, 4)$.

*(Scope note: $R_{1,m} = \emptyset$ for $m \ge 3$, and for $d < e$ with $m = d + 1$ we have $P \cong \Delta^d$ so $\operatorname{Hom}(P, Q) \cong Q^{d+1}$, whose vertices are simple when $Q$ is simple. The case $d \ge e$ is not addressed here.)*

---

## Proof

Fix integers $d, e, m, n$ with $2 \le d < e$, $m \ge d + 2$, and $n \ge e + 1$. Write $r := m - d - 2 \ge 0$ and $s := n - e - 1 \ge 0$. Note that $e \ge 3$.

Let $e_1, \dots, e_d$ be the standard basis of $\mathbb{R}^d$, and let $\Delta^k := \{z \in \mathbb{R}^k : z_1, \dots, z_k \ge 0,\ \sum_{l=1}^k z_l \le 1\}$ denote the standard $k$-simplex.

### Step 1: Explicit source polytope $P_0 = P(M_0)$ with $M_0 \in R_{d,m}$

Define $p_1, \dots, p_m \in \mathbb{R}^d$ (the columns of $M_0 \in \mathbb{R}^{d \times m}$) as follows:
- $p_1 := 0$,
- $p_{k+1} := e_k$ for $k = 1, \dots, d - 1$,
- $p_{d+1} := \tfrac{1}{2}(e_{d-1} + e_d)$,
- $p_{d+2} := \sum_{k=1}^{d-2} \tfrac{1}{4d} e_k + \tfrac{1}{2} e_d$ (with empty sum $0$ when $d = 2$, so $p_4 = (0, \tfrac{1}{2})$),
- If $r \ge 1$, set $\varepsilon := \tfrac{1}{64 d r^2}$ and $c_1 := \tfrac{1}{8}$ (if $d = 2$) or $c_1 := \tfrac{1}{16d}$ (if $d \ge 3$). For each $j = 1, \dots, r$, define $p_{d+2+j} \in \mathbb{R}^d$ by:
  $$(p_{d+2+j})_1 := c_1 + \varepsilon j, \qquad (p_{d+2+j})_k := \tfrac{1}{16d}\ (2 \le k \le d - 2),$$
  $$(p_{d+2+j})_{d-1} := \tfrac{1}{8}\ (\text{when } d \ge 3), \qquad (p_{d+2+j})_d := \tfrac{3}{4} - \tfrac{\varepsilon}{16 r} j^2.$$
  *(When $d = 2$, coordinate $d - 1 = 1$ takes the value $c_1 + \varepsilon j = \tfrac{1}{8} + \varepsilon j$, and there are no indices $2 \le k \le d - 2$. When $d = 3$, there are no indices $2 \le k \le d - 2$.)*

We verify three properties of $p_1, \dots, p_m$:

1. **Containment in $\Delta^d$ (and strict interiority of $p_{d+2+j}$):**
   Clearly $p_1, \dots, p_{d+2} \in \Delta^d$: for $p_{d+2}$, all coordinates are nonnegative and $\sum_{k=1}^d (p_{d+2})_k = \tfrac{d-2}{4d} + \tfrac{1}{2} < \tfrac{1}{4} + \tfrac{1}{2} = \tfrac{3}{4} < 1$.
   For $r \ge 1$ and $1 \le j \le r$:
   - Every coordinate of $p_{d+2+j}$ is strictly positive (since $\tfrac{\varepsilon}{16 r} j^2 \le \tfrac{1}{1024 d r} < \tfrac{1}{4}$, so $(p_{d+2+j})_d > \tfrac{1}{2}$).
   - If $d = 2$, $\sum_{k=1}^2 (p_{4+j})_k = \tfrac{7}{8} + \varepsilon j - \tfrac{\varepsilon}{16 r} j^2 < \tfrac{7}{8} + \tfrac{1}{128 r} < 1$.
   - If $d \ge 3$, $\sum_{k=1}^d (p_{d+2+j})_k = \tfrac{d-2}{16d} + \tfrac{1}{8} + \tfrac{3}{4} + \varepsilon j - \tfrac{\varepsilon}{16 r} j^2 < \tfrac{1}{16} + \tfrac{7}{8} + \tfrac{1}{64 d r} < 1$.
   Hence $p_{d+2+j} \in \operatorname{int}(\Delta^d)$ for all $1 \le j \le r$.

2. **Full dimension ($p_1, \dots, p_{d+1}$ are affinely independent):**
   The vectors $p_2 - p_1, \dots, p_{d+1} - p_1$ are $e_1, \dots, e_{d-1}, \tfrac{1}{2}(e_{d-1} + e_d)$, whose matrix is upper triangular with diagonal entries $(1, \dots, 1, \tfrac{1}{2})$ and determinant $\tfrac{1}{2} \ne 0$. Hence $\dim P_0 = d$.

3. **Convex position (all $m$ points are distinct vertices of $P_0$):**
   For each $i \in \{1, \dots, m\}$, we exhibit a linear functional $L_i: \mathbb{R}^d \to \mathbb{R}$ strictly maximized among $\{p_1, \dots, p_m\}$ uniquely at $p_i$:
   - $L_1(x) := -\sum_{k=1}^d x_k$: $L_1(p_1) = 0$, while $L_1(p_i) \le -\tfrac{1}{2}$ for all $i \ge 2$ (as $(p_i)_d \ge \tfrac{1}{2}$ for $i \ge d+1$, and $L_1(p_i) = -1$ for $2 \le i \le d$).
   - $L_{k+1}(x) := x_k$ ($1 \le k \le d - 2$): $L_{k+1}(p_{k+1}) = 1$, while $(p_i)_k \le \max(\tfrac{1}{4d}, \tfrac{1}{16d} + \tfrac{1}{64 d r}) = \tfrac{1}{4d} < 1$ for all $i \ne k + 1$.
   - $L_d(x) := x_{d-1}$: $L_d(p_d) = 1$, while $(p_i)_{d-1} \le \tfrac{1}{2} < 1$ for all $i \ne d$ (noting for $r \ge 1$ that $(p_{d+2+j})_{d-1} \le \tfrac{1}{8} + \tfrac{1}{128 r} < \tfrac{1}{2}$).
   - $L_{d+1}(x) := x_{d-1} + \tfrac{9}{8} x_d$: $L_{d+1}(p_{d+1}) = \tfrac{1}{2} + \tfrac{9}{16} = \tfrac{17}{16}$. By contrast, $L_{d+1}(p_i) = 0$ for $i \le d - 1$; $L_{d+1}(p_d) = 1 < \tfrac{17}{16}$; $L_{d+1}(p_{d+2}) = \tfrac{9}{16} < \tfrac{17}{16}$; and for $r \ge 1$, $(p_{d+2+j})_{d-1} \le \tfrac{1}{8} + \tfrac{1}{128 r} \le \tfrac{17}{128}$ and $(p_{d+2+j})_d < \tfrac{3}{4}$, so $L_{d+1}(p_{d+2+j}) < \tfrac{17}{128} + \tfrac{27}{32} = \tfrac{125}{128} < \tfrac{136}{128} = \tfrac{17}{16}$.
   - $L_{d+2}(x) := -x_{d-1} + \tfrac{1}{4} x_d$: $L_{d+2}(p_{d+2}) = \tfrac{1}{8}$. By contrast, $L_{d+2}(p_i) = 0$ for $i \le d - 1$; $L_{d+2}(p_d) = -1$; $L_{d+2}(p_{d+1}) = -\tfrac{3}{8}$; and for $r \ge 1$, $(p_{d+2+j})_{d-1} \ge \tfrac{1}{8}$ and $(p_{d+2+j})_d < \tfrac{3}{4}$, so $L_{d+2}(p_{d+2+j}) < -\tfrac{1}{8} + \tfrac{3}{16} = \tfrac{1}{16} < \tfrac{1}{8}$.
   - $L_{d+2+j}(x) := x_d + \tfrac{j}{8 r} x_1$ ($1 \le j \le r$): For $1 \le k \le r$,
     $$L_{d+2+j}(p_{d+2+k}) = \tfrac{3}{4} + \tfrac{j c_1}{8 r} + \tfrac{\varepsilon}{16 r}(2jk - k^2) = \tfrac{3}{4} + \tfrac{j c_1}{8 r} + \tfrac{\varepsilon}{16 r}\bigl(j^2 - (k - j)^2\bigr),$$
     which is strictly maximized among $k \in \{1, \dots, r\}$ uniquely at $k = j$, with value strictly exceeding $\tfrac{3}{4}$. Meanwhile, for $i \le d$, $x_d = 0$ and $x_1 \le 1$ give $L_{d+2+j}(p_i) \le \tfrac{j}{8r} \le \tfrac{1}{8} < \tfrac{3}{4}$; for $i \in \{d+1, d+2\}$, $x_d = \tfrac{1}{2}$ and $x_1 \le \tfrac{1}{2}$ give $L_{d+2+j}(p_i) \le \tfrac{1}{2} + \tfrac{1}{16} = \tfrac{9}{16} < \tfrac{3}{4}$.

Since every $p_i$ uniquely maximizes $L_i$ over $\{p_1, \dots, p_m\}$, all $m$ columns of $M_0$ are distinct vertices of $P_0$. Thus $M_0 \in R_{d,m}$.

### Step 2: Explicit target polytope $Q_0 = Q(M'_0)$ with $M'_0 \in R'_{e,n}$

First define an $e$-polytope $\widehat{Q}_0 \subseteq \Delta^e$ by $n$ linear inequalities $\ell_j(y) \le b_j$ ($j = 1, \dots, n$):
- For $j = 1, \dots, e - d$: $-y_{d+j} \le 0$ (i.e., $y_{d+j} \ge 0$).
- For $j = e - d + k$ ($k = 1, \dots, d$): $-y_k \le 0$ (i.e., $y_k \ge 0$).
- For $j = e + 1$: $\sum_{l=1}^e y_l \le 1$.
- If $s \ge 1$, set $\alpha := \tfrac{1}{16 s^2}$. For $t = 1, \dots, s$ and $j = e + 1 + t$:
  $$y_e + \alpha(2 t y_1 - y_2) \le \tfrac{3}{4} + \alpha^2 t^2.$$
  *(Because $e \ge 3$, the coordinate indices $1, 2, e$ are pairwise distinct.)*

We verify three properties of $\widehat{Q}_0$:

1. **Boundedness:** The first $e + 1$ inequalities define $\Delta^e$, so $\widehat{Q}_0 \subseteq \Delta^e$ is bounded.

2. **Strict interior point:** Let $y_0 := \tfrac{1}{4e}(1, \dots, 1) \in \mathbb{R}^e$. Then $\ell_j(y_0) = -\tfrac{1}{4e} < 0 = b_j$ for $1 \le j \le e$; $\ell_{e+1}(y_0) = \tfrac{1}{4} < 1 = b_{e+1}$; and for $s \ge 1$ and $1 \le t \le s$,
   $$\ell_{e+1+t}(y_0) = \tfrac{1}{4e} + \alpha \tfrac{2t - 1}{4e} \le \tfrac{1}{4e}\!\left(1 + \tfrac{1}{8s}\right) \le \tfrac{3}{32} < \tfrac{3}{4} < b_{e+1+t}.$$
   Thus $y_0 \in \operatorname{int}(\widehat{Q}_0)$. Translating by $-y_0$ puts each inequality into the normalized form
   $$a_j^0 \cdot \hat{y} \le 1, \qquad a_j^0 := \frac{c_j}{b_j - c_j \cdot y_0},$$
   where $\ell_j(y) = c_j \cdot y$ and $b_j - c_j \cdot y_0 > 0$. Let $M'_0 \in \mathbb{R}^{n \times e}$ have rows $(a_1^0)^T, \dots, (a_n^0)^T$, and set $Q_0 := Q(M'_0) = \widehat{Q}_0 - y_0$.

3. **All $n$ inequalities are irredundant facets of $\widehat{Q}_0$ (hence of $Q_0$):**
   For each $j \in \{1, \dots, n\}$, we exhibit a point $q_j \in \widehat{Q}_0$ satisfying $\ell_j(q_j) = b_j$ and $\ell_{j'}(q_j) < b_{j'}$ for all $j' \ne j$ (note that when $s \ge 1$, for any $y \in \Delta^e$ with $y_e \le \tfrac{1}{4}$ we have $\ell_{e+1+t}(y) \le \tfrac{1}{4} + 2\alpha s = \tfrac{1}{4} + \tfrac{1}{8s} \le \tfrac{3}{8} < \tfrac{3}{4} < b_{e+1+t}$):
   - For $j = e - d$ (the facet $y_e = 0$): set $(q_j)_e := 0$ and all other $e - 1$ coordinates to $\tfrac{1}{2e}$. Then $\sum_{l=1}^e (q_j)_l = \tfrac{e-1}{2e} < 1$, all other coordinates are $> 0$, and $y_e = 0 < \tfrac{1}{4}$.
   - For $j \in \{1, \dots, e\} \setminus \{e - d\}$ (a facet $y_k = 0$ with $k \ne e$): set $(q_j)_k := 0$, $(q_j)_e := \tfrac{1}{4}$, and all remaining $e - 2$ coordinates to $\tfrac{1}{4e}$. Then $\sum_{l=1}^e (q_j)_l = \tfrac{1}{4} + \tfrac{e-2}{4e} < \tfrac{1}{2} < 1$, all other coordinates are $> 0$, and $y_e = \tfrac{1}{4}$.
   - For $j = e + 1$ (the facet $\sum_{l=1}^e y_l = 1$): set $(q_{e+1})_e := \tfrac{1}{4}$ and $(q_{e+1})_l := \tfrac{3}{4(e-1)}$ for $1 \le l \le e - 1$. Then all coordinates are $> 0$, the sum is $1$, and $y_e = \tfrac{1}{4}$.
   - For $j = e + 1 + t$ ($1 \le t \le s$): define $q_{e+1+t}$ by $(q_{e+1+t})_1 := \alpha t$, $(q_{e+1+t})_2 := \alpha t^2$, $(q_{e+1+t})_e := \tfrac{3}{4}$, and $(q_{e+1+t})_l := \tfrac{1}{16e}$ for $3 \le l \le e - 1$ (empty when $e = 3$). Then all coordinates are strictly positive, and $\sum_{l=1}^e (q_{e+1+t})_l = \alpha(t + t^2) + \tfrac{e-3}{16e} + \tfrac{3}{4} \le 2\alpha s^2 + \tfrac{1}{16} + \tfrac{3}{4} = \tfrac{15}{16} < 1$, so $q_{e+1+t} \in \operatorname{int}(\Delta^e)$. For every $t' \in \{1, \dots, s\}$,
     $$\ell_{e+1+t'}(q_{e+1+t}) = \tfrac{3}{4} + \alpha^2(2t't - t^2) = b_{e+1+t'} - \alpha^2(t - t')^2,$$
     which equals $b_{e+1+t'}$ for $t' = t$ and is strictly smaller for $t' \ne t$.

   Since $q_j - y_0$ lies in the relative interior of the $j$-th defining hyperplane intersected with $Q_0$ and satisfies all other inequalities strictly, every row of $M'_0$ defines a distinct facet of $Q_0$. Thus $M'_0 \in R'_{e,n}$.

### Step 3: Base vertex map $f_0$ and nonsingular system of $e(d+1)$ tight facets

Define the affine map $f_0: \mathbb{R}^d \to \mathbb{R}^e$ by
$$f_0(x) := (x_1, \dots, x_d, \underbrace{0, \dots, 0}_{e - d}) - y_0.$$
Clearly $\operatorname{rank} f_0 = \dim \operatorname{Im}(f_0) = d = \min(d, e)$. Since $p_i \in \Delta^d$, the unshifted image $\widehat{f}_0(p_i) := (p_i, 0)$ lies in $\Delta^e$; moreover, for any $s \ge 1$ and $1 \le t \le s$, since $(\widehat{f}_0(p_i))_e = 0$ and $(\widehat{f}_0(p_i))_1, (\widehat{f}_0(p_i))_2 \in [0, 1]$,
$$\ell_{e+1+t}(\widehat{f}_0(p_i)) = \alpha\bigl(2t (p_i)_1 - (p_i)_2\bigr) \le 2\alpha s = \tfrac{1}{8s} \le \tfrac{1}{8} < \tfrac{3}{4} < b_{e+1+t}.$$
Hence $f_0(p_i) \in Q_0$ for all $i = 1, \dots, m$, so $f_0 \in \operatorname{Hom}(P_0, Q_0)$.

Let $T \subseteq \{1, \dots, m\} \times \{1, \dots, n\}$ be the following set of index pairs, partitioned as $T = T_1 \sqcup T_2$:
- **$T_1$** (size $(e - d)(d + 1)$): all pairs $(i, j)$ with $1 \le i \le d + 1$ and $1 \le j \le e - d$.
- **$T_2$** (size $d(d + 1)$):
  - $(1, e - d + l)$ for $1 \le l \le d$ ($d$ pairs),
  - $(k + 1, e - d + l)$ for $1 \le k \le d - 1$ and $l \in \{1, \dots, d\} \setminus \{k\}$, together with $(k + 1, e + 1)$ ($d(d - 1)$ pairs),
  - $(d + 1, e - d + l)$ for $1 \le l \le d - 2$, together with $(d + 1, e + 1)$ ($d - 1$ pairs),
  - $(d + 2, e - 1)$ (i.e., $l = d - 1$, $1$ pair).

Also define the set of **forced extra pairs**:
$$T_{\mathrm{extra}} := \{(i, j) : d + 2 \le i \le m,\ 1 \le j \le e - d\}, \qquad |T_{\mathrm{extra}}| = (e - d)(m - d - 1).$$

By direct evaluation of $\widehat{f}_0(p_i) = (p_i, 0)$ against $\ell_j(y) \le b_j$:
- Every $(i, j) \in T \cup T_{\mathrm{extra}}$ holds with **equality** ($\ell_j(\widehat{f}_0(p_i)) = b_j$, i.e., $a_j^0 \cdot f_0(p_i) = 1$).
- Every $(i, j) \notin T \cup T_{\mathrm{extra}}$ holds **strictly** ($\ell_j(\widehat{f}_0(p_i)) < b_j$, i.e., $a_j^0 \cdot f_0(p_i) < 1$):
  - For $j \in \{e - d + 1, \dots, e + 1\}$: $p_1$ has $\sum x_l = 0 < 1$; $p_{k+1} = e_k$ ($1 \le k \le d-1$) has $x_k = 1 > 0$; $p_{d+1}$ has $x_{d-1} = x_d = \tfrac{1}{2} > 0$; $p_{d+2}$ has $x_l = \tfrac{1}{4d} > 0$ ($1 \le l \le d-2$), $x_d = \tfrac{1}{2} > 0$, and $\sum x_l < \tfrac{3}{4} < 1$; and $p_{d+2+j} \in \operatorname{int}(\Delta^d)$ by Step 1.1.
  - For $j \in \{e + 2, \dots, n\}$: already verified above ($\ell_j(\widehat{f}_0(p_i)) \le \tfrac{1}{8} < b_j$).

**Claim (Nonsingularity of the linear system $T$ at $(M_0, M'_0)$):**
Write $f(x) = A x + c$ with $(A, c) \in \mathbb{R}^{e \times d} \times \mathbb{R}^e \cong \mathbb{R}^{e(d+1)}$. The $|T| = e(d+1)$ equations
$$a_j^0 \cdot f(p_i) = 1 \qquad ((i, j) \in T)$$
form a nonsingular square linear system in the $e(d+1)$ coordinates of $(A, c)$.

*Proof of Claim.* It suffices to show that the corresponding homogeneous system $a_j^0 \cdot g(p_i) = 0$ ($(i, j) \in T$) for an affine map $g: \mathbb{R}^d \to \mathbb{R}^e$ has only the zero solution $g \equiv 0$.
- For each $j \in \{1, \dots, e - d\}$, $a_j^0$ is a nonzero scalar multiple of $-e_{d+j}$, so the equations in $T_1$ give $g(p_i)_{d+j} = 0$ for all $i = 1, \dots, d + 1$. Since $p_1, \dots, p_{d+1}$ are affinely independent in $\mathbb{R}^d$ (Step 1.2), the affine function $x \mapsto g(x)_{d+j}$ vanishes identically on $\mathbb{R}^d$. Thus $g(x) = (\tilde{g}(x), 0)$ for an affine map $\tilde{g}: \mathbb{R}^d \to \mathbb{R}^d$.
- Because each $a_j^0$ with $j \in \{e - d + 1, \dots, e + 1\}$ is a positive multiple of the corresponding normal $c_j$ of $\Delta^d$ (embedded in the first $d$ coordinates), the equations in $T_2$ yield:
  1. From $i = 1$: $\tilde{g}(0)_l = 0$ for all $1 \le l \le d$, so $\tilde{g}(0) = 0$ and $\tilde{g}$ is linear.
  2. From $i = k + 1$ ($1 \le k \le d - 1$): $\tilde{g}(e_k)_l = 0$ for all $l \ne k$, and $\sum_{l=1}^d \tilde{g}(e_k)_l = 0$; hence $\tilde{g}(e_k)_k = 0$ as well, so $\tilde{g}(e_k) = 0$. Therefore $\tilde{g}(x) = x_d v$ for a single vector $v = \tilde{g}(e_d) \in \mathbb{R}^d$.
  3. From $i = d + 1$: $\tilde{g}(p_{d+1})_l = \tfrac{1}{2} v_l = 0$ for $1 \le l \le d - 2$ (so $v_1 = \dots = v_{d-2} = 0$), and $\sum_{l=1}^d \tilde{g}(p_{d+1})_l = \tfrac{1}{2}(v_{d-1} + v_d) = 0$ (so $v_d = -v_{d-1}$).
  4. From $i = d + 2$: $\tilde{g}(p_{d+2})_{d-1} = \tfrac{1}{2} v_{d-1} = 0$ (so $v_{d-1} = 0$, hence $v_d = 0$).
Thus $v = 0$, $\tilde{g} \equiv 0$, and $g \equiv 0$. $\square$

### Step 4: Nonempty open neighborhood $\Omega_{d,e,m,n} \subseteq R_{d,m} \times R'_{e,n}$

For any $(M, M') \in \mathbb{R}^{d \times m} \times \mathbb{R}^{n \times e}$ with columns $p_i(M)$ and rows $a_j(M')^T$, let $J(M, M')$ denote the $e(d+1) \times e(d+1)$ coefficient matrix of the linear system
$$a_j(M') \cdot (A p_i(M) + c) = 1 \qquad ((i, j) \in T).$$
The entries of $J(M, M')$ are polynomials in $(M, M')$, and $\det J(M_0, M'_0) \ne 0$ by Step 3. Since $R_{d,m}$ and $R'_{e,n}$ are open subsets of $\mathbb{R}^{d \times m}$ and $\mathbb{R}^{n \times e}$ respectively (verified directly from Steps 1–2: strict maximization of each $L_i$, nonvanishing of $\det[p_2-p_1, \dots, p_{d+1}-p_1]$, strict boundedness/positivity of the cone of the first $e+1$ rows of $M'_0$, and irredundancy of all $n$ rows via $q_j - y_0$), and since the unique solution $f_{M,M'} = (A_{M,M'}, c_{M,M'}) := J(M, M')^{-1} \mathbf{1}$ is a continuous (in fact rational) function of $(M, M')$ wherever $\det J(M, M') \ne 0$ with $f_{M_0, M'_0} = f_0$, there exists a nonempty open ball $\Omega_{d,e,m,n} \subseteq R_{d,m} \times R'_{e,n}$ centered at $(M_0, M'_0)$ such that for every $(M, M') \in \Omega_{d,e,m,n}$:

1. $\det J(M, M') \ne 0$, so $f_{M,M'}$ is the unique affine map $\mathbb{R}^d \to \mathbb{R}^e$ satisfying $a_j(M') \cdot f_{M,M'}(p_i(M)) = 1$ for all $(i, j) \in T$.
2. $\det[p_2(M) - p_1(M), \dots, p_{d+1}(M) - p_1(M)] \ne 0$, so $p_1(M), \dots, p_{d+1}(M)$ are affinely independent in $\mathbb{R}^d$.
3. The leading $d \times d$ minor of $A_{M,M'}$ is nonzero (it equals $\det I_d = 1$ at $(M_0, M'_0)$), so $\operatorname{rank} f_{M,M'} = d = \min(d, e)$.
4. For every $(i, j) \notin T \cup T_{\mathrm{extra}}$, $a_j(M') \cdot f_{M,M'}(p_i(M)) < 1$ (strict at $(M_0, M'_0)$ by Step 3).

Now fix any $(M, M') \in \Omega_{d,e,m,n}$ and check every $(i, j) \in T_{\mathrm{extra}}$: take any $i \in \{d + 2, \dots, m\}$ and $j \in \{1, \dots, e - d\}$. By (2), there exist scalars $\lambda_1, \dots, \lambda_{d+1} \in \mathbb{R}$ with $\sum_{u=1}^{d+1} \lambda_u = 1$ and $p_i(M) = \sum_{u=1}^{d+1} \lambda_u p_u(M)$. Since $f_{M,M'}$ is affine and $(u, j) \in T_1 \subseteq T$ for all $1 \le u \le d + 1$,
$$a_j(M') \cdot f_{M,M'}(p_i(M)) = \sum_{u=1}^{d+1} \lambda_u \bigl(a_j(M') \cdot f_{M,M'}(p_u(M))\bigr) = \sum_{u=1}^{d+1} \lambda_u \cdot 1 = 1.$$

Combining (1), (4), and the equality on $T_{\mathrm{extra}}$:
- $a_j(M') \cdot f_{M,M'}(p_i(M)) \le 1$ for all $(i, j) \in \{1, \dots, m\} \times \{1, \dots, n\}$, so $f_{M,M'} \in \operatorname{Hom}(P(M), Q(M'))$.
- By (1), $f_{M,M'}$ is the unique point of $\operatorname{aff}(P(M), Q(M'))$ satisfying the $|T| = e(d+1)$ facet equations in $T$, so $f_{M,M'}$ is a **vertex** of the $e(d+1)$-dimensional polytope $\operatorname{Hom}(P(M), Q(M'))$ (Proposition 2.1 of `arXiv:1111.3880v3`).
- By Proposition 2.1(1) of `arXiv:1111.3880v3`, the $mn$ subsets $H(p_i(M), F_j(M')) = \{f \in \operatorname{Hom}(P(M), Q(M')) : a_j(M') \cdot f(p_i(M)) = 1\}$ are **distinct facets** of $\operatorname{Hom}(P(M), Q(M'))$. Since $f_{M,M'}$ belongs to $H(p_i(M), F_j(M'))$ for every $(i, j) \in T \sqcup T_{\mathrm{extra}}$, the number of facets of $\operatorname{Hom}(P(M), Q(M'))$ containing $f_{M,M'}$ equals
  $$|T| + |T_{\mathrm{extra}}| = e(d+1) + (e - d)(m - d - 1) \ge e(d+1) + 1 > e(d+1) = \dim \operatorname{Hom}(P(M), Q(M')),$$
  since $e - d \ge 1$ and $m - d - 1 \ge 1$.
- Hence $f_{M,M'}$ is **not** a simple vertex of $\operatorname{Hom}(P(M), Q(M'))$, while having full rank $\operatorname{rank} f_{M,M'} = d = \min(d, e)$ by (3).

Finally, if $U_{d,e,m,n} \subseteq R_{d,m} \times R'_{e,n}$ were any dense open subset, then $U_{d,e,m,n} \cap \Omega_{d,e,m,n}$ would be nonempty, contradicting Conjecture 6.4. $\blacksquare$

---

## Verification

[`verify.py`](verify.py) (pure stdlib, exact `Fraction` arithmetic, zero-float, zero-complex, zero-`ast.Div`, zero-`ast.Pow`, zero-`pow`, with built-in AST self-audit) checks the explicit construction $(M_0, M'_0, f_0)$ and every single claim of Steps 1–3—all strict vertex-maximizing functionals $L_i$, containment in $\Delta^d$, strict interior point $y_0$, irredundancy witnesses $q_j$ for all $n$ facets of $Q_0$, exact tight-pair count $|T| + |T_{\mathrm{extra}}| = e(d+1) + (e-d)(m-d-1)$ and strict inequalities on all remaining pairs, exact rank $e(d+1)$ of the Jacobian $J(M_0, M'_0)$, exact affine independence of $p_1, \dots, p_{d+1}$, and full rank $d$ of $f_0$—across all tuples $(d, e, m, n)$ with $2 \le d < e \le 6$, $d + 2 \le m \le d + 5$, and $e + 1 \le n \le e + 4$, plus an explicit perturbed nearby rational pair $(M_1, M'_1) \in \Omega_{2,3,4,4}$ (simplicial $P$, simple $Q$, non-axis-aligned) confirming that the solved vertex map $f_{M_1, M'_1}$ remains in $\operatorname{Hom}(P(M_1), Q(M'_1))$ with rank $2$ and lies on $10 > 9$ distinct facets.

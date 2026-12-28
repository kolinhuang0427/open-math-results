# Proof: Exact FPT Evaluation of $R_2(G; q, \mu)$ and $R'_2(G; \lambda, \mu)$ on Bounded Tree-Width Graphs

**Theorem 1.** Let $G = (V, E)$ be a simple graph with $n = |V|$ vertices, $m = |E|$ edges, and tree-width $\operatorname{tw}(G) \le k$ (given a tree decomposition of width $k$, or finding one in $2^{O(k^3)} n$ time via Bodlaender's algorithm). Then:
1. The full bivariate polynomial $R_2(G; q, \mu) = \sum_{S \subseteq E} q^{\operatorname{rk}_2(S)} \mu^{|S|} \in \mathbb{Z}[q, \mu]$ can be computed **exactly** in time $O\!\left((k+2)^4 \cdot 2^{2(k+1)^2} \cdot \operatorname{poly}(n, m, k)\right)$ (specifically, at most $2^{2(k+1)^2 + o(k^2)} \cdot (n + m) \cdot n^2 m^2$ bit operations up to logarithmic factors in $n, m$, since every coefficient satisfies $0 \le c_{r,s} \le \binom{m}{s} \le 2^m$).
2. If $G = (U \cup W, E)$ is bipartite, the full bivariate polynomial $R'_2(G; \lambda, \mu) = \sum_{S \subseteq E} \lambda^{\operatorname{rk}_2(S)} \mu^{|S|} \in \mathbb{Z}[\lambda, \mu]$ can be computed **exactly** in time $O\!\left((k+2)^4 \cdot 2^{(k+1)^2/2} \cdot \operatorname{poly}(n, m, k)\right)$ (with the same polynomial factor in $n, m$).
3. Consequently, for any fixed $k$, exact evaluation of $R_2(G; q, \mu)$ and $R'_2(G; \lambda, \mu)$ at any rational point $(q, \mu) \in \mathbb{Q}^2$ (resp. $(\lambda, \mu) \in \mathbb{Q}^2$) is solvable in **polynomial time** in $n$, $m$, and the bit-length of the rational arguments.

*(Remark: The same proof works verbatim over any fixed finite field $\mathbb{F}_p$, replacing $2$ by $p$, and also handles graphs with self-loops or parallel edges toggled over $\mathbb{F}_2$.)*

---

## 1. Bordered Block-Matrix Rank Normal Form

Fix a field $\mathbb{F}$ (we apply this with $\mathbb{F} = \mathbb{F}_2$). For finite disjoint row index sets $I_1, B_1$ and finite disjoint column index sets $I_2, B_2$, consider a block matrix
$$A = \begin{pmatrix} A_{II} & A_{IB} \\ A_{BI} & A_{BB} \end{pmatrix} \in \mathbb{F}^{(I_1 \cup B_1) \times (I_2 \cup B_2)}.$$

### Definition 1 (Canonical signature)
A **signature** over $(B_1, B_2)$ is a triple $\sigma = (V_R, V_C, M_0)$ where:
- $V_R \subseteq \mathbb{F}^{B_2}$ is a linear subspace (with unique reduced row-echelon basis matrix $B_R \in \mathbb{F}^{d_R \times B_2}$ and pivot column set $P_R \subseteq B_2$, $|P_R| = d_R$, satisfying $B_R[:, P_R] = I_{d_R}$),
- $V_C \subseteq \mathbb{F}^{B_1}$ is a linear subspace (with unique reduced column-echelon basis matrix $B_C \in \mathbb{F}^{B_1 \times d_C}$ and pivot row set $P_C \subseteq B_1$, $|P_C| = d_C$, satisfying $B_C[P_C, :] = I_{d_C}$),
- $M_0 \in \mathbb{F}^{B_1 \times B_2}$ has all entries in rows $P_C$ and all entries in columns $P_R$ equal to $0$ (i.e., $M_0$ is supported on $(B_1 \setminus P_C) \times (B_2 \setminus P_R)$).

*(Here we fix arbitrary linear orderings on $B_1$ and $B_2$ so RREF and reduced column-echelon form are unique.)*

Let $\mathcal{S}(B_1, B_2)$ denote the set of all signatures over $(B_1, B_2)$. Define the subspace
$$\mathcal{N}(V_R, V_C) := \bigl\{ Y_1 B_R + B_C Y_2 \;\big|\; Y_1 \in \mathbb{F}^{B_1 \times d_R},\; Y_2 \in \mathbb{F}^{d_C \times B_2} \bigr\} \subseteq \mathbb{F}^{B_1 \times B_2},$$
i.e., sums of a matrix whose rows lie in $V_R$ and a matrix whose columns lie in $V_C$.

### Lemma 1 (Unique canonical representative)
For any subspaces $V_R \subseteq \mathbb{F}^{B_2}$ and $V_C \subseteq \mathbb{F}^{B_1}$ and any matrix $M \in \mathbb{F}^{B_1 \times B_2}$, there exists a **unique** matrix $\operatorname{canon}_{V_R, V_C}(M) \in \mathbb{F}^{B_1 \times B_2}$ such that:
1. $\operatorname{canon}_{V_R, V_C}(M) - M \in \mathcal{N}(V_R, V_C)$, and
2. $\operatorname{canon}_{V_R, V_C}(M)$ vanishes on all rows in $P_C$ and all columns in $P_R$.

Moreover, $\operatorname{canon}_{V_R, V_C}(M)$ is computed in $O(|B_1| |B_2| (|B_1| + |B_2|))$ field operations by:
1. setting $M_1 := M - B_C M[P_C, :]$ (which zeroes out all rows in $P_C$), then
2. setting $M_0 := M_1 - M_1[:, P_R] B_R$.

**Proof.**
*Existence and algorithm:* Since $B_C[P_C, :] = I_{d_C}$, $M_1[P_C, :] = M[P_C, :] - I_{d_C} M[P_C, :] = 0$, and $M_1 - M = -B_C M[P_C, :] \in \mathcal{N}(V_R, V_C)$. Since $B_R[:, P_R] = I_{d_R}$, $M_0[:, P_R] = M_1[:, P_R] - M_1[:, P_R] I_{d_R} = 0$. Moreover, since $M_1[P_C, :] = 0$, its submatrix $M_1[P_C, P_R]$ is also $0$, so $(M_1[:, P_R] B_R)[P_C, :] = M_1[P_C, P_R] B_R = 0$; hence $M_0[P_C, :] = M_1[P_C, :] = 0$. Finally $M_0 - M = -M_1[:, P_R] B_R - B_C M[P_C, :] \in \mathcal{N}(V_R, V_C)$.

*Uniqueness:* Suppose $X = Y_1 B_R + B_C Y_2 \in \mathcal{N}(V_R, V_C)$ satisfies $X[P_C, :] = 0$ and $X[:, P_R] = 0$. Write $\bar{P}_C = B_1 \setminus P_C$, $\bar{P}_R = B_2 \setminus P_R$, $B_R' = B_R[:, \bar{P}_R]$, and $B_C' = B_C[\bar{P}_C, :]$. Then:
- $X[P_C, P_R] = 0 \implies Y_1[P_C, :] + Y_2[:, P_R] = 0 \implies Y_2[:, P_R] = -Y_1[P_C, :]$.
- $X[P_C, \bar{P}_R] = 0 \implies Y_1[P_C, :] B_R' + Y_2[:, \bar{P}_R] = 0 \implies Y_2[:, \bar{P}_R] = -Y_1[P_C, :] B_R'$.
- $X[\bar{P}_C, P_R] = 0 \implies Y_1[\bar{P}_C, :] + B_C' Y_2[:, P_R] = 0 \implies Y_1[\bar{P}_C, :] = -B_C' Y_2[:, P_R] = B_C' Y_1[P_C, :]$.

Substituting into the remaining block gives
$$X[\bar{P}_C, \bar{P}_R] = Y_1[\bar{P}_C, :] B_R' + B_C' Y_2[:, \bar{P}_R] = B_C' Y_1[P_C, :] B_R' - B_C' Y_1[P_C, :] B_R' = 0.$$
Thus $X = 0$. $\square$

### Lemma 2 (Signature count bound over $\mathbb{F}_2$)
Let $\mathbb{F} = \mathbb{F}_2$, $|B_1| = a$, and $|B_2| = b$. Then:
$$|\mathcal{S}(B_1, B_2)| \le 16(a+1)(b+1) \cdot 2^{(a+b)^2/4}.$$
In particular:
- For general $R_2$ ($a = b \le k + 1$): $|\mathcal{S}(B, B)| \le 16(b+1)^2 \cdot 2^{b^2} \le 16(k+2)^2 \cdot 2^{(k+1)^2}$.
- For bipartite $R'_2$ ($a + b \le k + 1$): $|\mathcal{S}(B_1, B_2)| \le 16(k+2)^2 \cdot 2^{(k+1)^2/4}$.

**Proof.** For any $m \ge 0$ and $0 \le d \le m$, the number of $d$-dimensional subspaces of $\mathbb{F}_2^m$ is the Gaussian binomial coefficient
$$\binom{m}{d}_2 = \prod_{i=0}^{d-1} \frac{2^m - 2^i}{2^d - 2^i} = 2^{d(m-d)} \prod_{i=0}^{d-1} \frac{1 - 2^{-(m-i)}}{1 - 2^{-(d-i)}} \le 2^{d(m-d)} \prod_{j=1}^{d} \frac{1}{1 - 2^{-j}}.$$
By induction on $t \ge 2$, $\prod_{j=2}^t (1 - 2^{-j}) \ge 1 - \sum_{j=2}^t 2^{-j} > 1/2$ (since $(1 - s)(1 - x) = 1 - s - x + sx \ge 1 - s - x$ for $s, x \ge 0$). Multiplying by $1 - 2^{-1} = 1/2$ gives $\prod_{j=1}^d (1 - 2^{-j}) \ge 1/4$ for all $d \ge 0$, so $\binom{m}{d}_2 \le 4 \cdot 2^{d(m-d)}$.

For a fixed choice of $V_R$ of dimension $y \in \{0, \dots, b\}$ and $V_C$ of dimension $x \in \{0, \dots, a\}$, there are exactly $2^{(a-x)(b-y)}$ canonical matrices $M_0$ supported on $(B_1 \setminus P_C) \times (B_2 \setminus P_R)$. Hence
$$|\mathcal{S}(B_1, B_2)| = \sum_{x=0}^a \sum_{y=0}^b \binom{a}{x}_2 \binom{b}{y}_2 2^{(a-x)(b-y)} \le 16 \sum_{x=0}^a \sum_{y=0}^b 2^{f(x, y)},$$
where $f(x, y) = x(a - x) + y(b - y) + (a - x)(b - y)$.
- For arbitrary $a, b \ge 0$:
  $$\frac{(a+b)^2}{4} - f(x, y) = \left(y - x - \frac{b-a}{2}\right)^2 + xy \ge 0$$
  (check by expansion: $y^2 + x^2 - 2xy + \frac{(b-a)^2}{4} - (b-a)(y-x) + xy = x^2 + y^2 - xy - by + bx + ay - ax + \frac{a^2 - 2ab + b^2}{4}$, and adding $f(x,y) = ax - x^2 + by - y^2 + ab - ay - bx + xy$ gives $ab + \frac{a^2 - 2ab + b^2}{4} = \frac{(a+b)^2}{4}$). Thus $f(x, y) \le (a+b)^2/4$.
- For $a = b$: $f(x, y) = b^2 - \frac{x^2 + y^2 + (x-y)^2}{2} \le b^2$ (note $(a+b)^2/4 = b^2$ agrees!).

Summing over the $(a+1)(b+1)$ pairs $(x, y)$ yields $|\mathcal{S}(B_1, B_2)| \le 16(a+1)(b+1) \cdot 2^{(a+b)^2/4}$. $\square$

### Definition 2 (Valid reduction)
Let $r \in \mathbb{Z}_{\ge 0}$ and $\sigma = (V_R, V_C, M_0) \in \mathcal{S}(B_1, B_2)$ with canonical basis matrices $B_R \in \mathbb{F}^{d_R \times B_2}$ and $B_C \in \mathbb{F}^{B_1 \times d_C}$. We say $(r, \sigma)$ is a **valid reduction** of $A = \begin{pmatrix} A_{II} & A_{IB} \\ A_{BI} & A_{BB} \end{pmatrix}$ if there exist:
- invertible matrices $L_{II} \in \mathrm{GL}_{|I_1|}(\mathbb{F})$ and $R_{II} \in \mathrm{GL}_{|I_2|}(\mathbb{F})$,
- matrices $L_{BI} \in \mathbb{F}^{B_1 \times I_1}$ and $R_{IB} \in \mathbb{F}^{I_2 \times B_2}$, and
- partitions of the transformed internal rows into sizes $(r, d_R, s_R)$ and columns into sizes $(r, d_C, s_C)$ (for some $s_R, s_C \ge 0$),

such that
$$\begin{pmatrix} L_{II} & 0 \\ L_{BI} & I_{B_1} \end{pmatrix} \begin{pmatrix} A_{II} & A_{IB} \\ A_{BI} & A_{BB} \end{pmatrix} \begin{pmatrix} R_{II} & R_{IB} \\ 0 & I_{B_2} \end{pmatrix} = \begin{pmatrix} I_r & 0 & 0 & 0 \\ 0 & 0 & 0 & B_R \\ 0 & 0 & 0 & 0 \\ 0 & B_C & 0 & M_0 \end{pmatrix},$$
where the three block-rows on the right have sizes $(r, d_R, s_R)$ in the internal part followed by $B_1$, and the three block-columns have sizes $(r, d_C, s_C)$ in the internal part followed by $B_2$. (If $s_R = 0$ or $s_C = 0$, the corresponding zero row/column block is simply absent.)

Notice two immediate facts:
- When $B_1 = B_2 = \emptyset$, a valid reduction $(r, (\{0\}, \{0\}, ()))$ satisfies $L_{II} A_{II} R_{II} = \operatorname{diag}(I_r, 0)$ with $L_{II}, R_{II}$ invertible, so **$r = \operatorname{rk}(A)$** automatically.
- For any valid reduction, we can absorb any matrix $E = Y_1 B_R + B_C Y_2 \in \mathcal{N}(V_R, V_C)$ into the $(B_1, B_2)$ block by replacing $L_{BI}$ with $L_{BI} + (0, Y_1, 0) L_{II}$ and $R_{IB}$ with $R_{IB} + R_{II} (0, Y_2^T, 0)^T$! Check explicitly:
  $$\begin{pmatrix} I_r & 0 & 0 & 0 \\ 0 & I_{d_R} & 0 & 0 \\ 0 & 0 & I_{s_R} & 0 \\ 0 & Y_1 & 0 & I_{B_1} \end{pmatrix} \begin{pmatrix} I_r & 0 & 0 & 0 \\ 0 & 0 & 0 & B_R \\ 0 & 0 & 0 & 0 \\ 0 & B_C & 0 & M \end{pmatrix} \begin{pmatrix} I_r & 0 & 0 & 0 \\ 0 & I_{d_C} & 0 & Y_2 \\ 0 & 0 & I_{s_C} & 0 \\ 0 & 0 & 0 & I_{B_2} \end{pmatrix} = \begin{pmatrix} I_r & 0 & 0 & 0 \\ 0 & 0 & 0 & B_R \\ 0 & 0 & 0 & 0 \\ 0 & B_C & 0 & M + Y_1 B_R + B_C Y_2 \end{pmatrix},$$
  and the left/right multiplier matrices preserve the required block-triangular form with $I_{B_1}, I_{B_2}$ on the boundary diagonal and $L_{II}, R_{II}$ unchanged.

### Lemma 3 (Gauss–Jordan reduction helper)
Given any matrix $H = \begin{pmatrix} H_{11} & H_{12} \\ H_{21} & H_{22} \end{pmatrix} \in \mathbb{F}^{(p + |B_1|) \times (q + |B_2|)}$, let $\Delta r = \operatorname{rk}(H_{11})$. There exists a valid reduction $(\Delta r, \sigma)$ of $H$ (with $I_1$ of size $p$ and $I_2$ of size $q$), computable in $O((p + |B_1|)(q + |B_2|)(p + q + |B_1| + |B_2|))$ field operations.

**Proof.** Perform Gauss–Jordan elimination on $H_{11}$ using row operations within the first $p$ rows and column operations within the first $q$ columns to obtain $L_1 H_{11} R_1 = \operatorname{diag}(I_{\Delta r}, 0)$ with $L_1 \in \mathrm{GL}_p(\mathbb{F})$, $R_1 \in \mathrm{GL}_q(\mathbb{F})$. Apply $L_1$ to $H_{12}$ to obtain $\binom{U}{R}$ ($U$ has $\Delta r$ rows, $R$ has $p - \Delta r$ rows) and $R_1$ to $H_{21}$ to obtain $(L, C)$ ($L$ has $\Delta r$ columns, $C$ has $q - \Delta r$ columns).
Next apply left multiplication by $\begin{pmatrix} I_{\Delta r} & 0 & 0 \\ 0 & I_{p-\Delta r} & 0 \\ -L & 0 & I_{B_1} \end{pmatrix}$ and right multiplication by $\begin{pmatrix} I_{\Delta r} & 0 & -U \\ 0 & I_{q-\Delta r} & 0 \\ 0 & 0 & I_{B_2} \end{pmatrix}$ (note both stay within the block-triangular form of Definition 2). This transforms the matrix into
$$\begin{pmatrix} I_{\Delta r} & 0 & 0 \\ 0 & 0 & R \\ 0 & C & H_{22} - L U \end{pmatrix}.$$
Let $V_R = \operatorname{rowspace}(R)$ with unique RREF basis $B_R \in \mathbb{F}^{d_R \times B_2}$, and let $V_C = \operatorname{colspace}(C)$ with unique reduced column-echelon basis $B_C \in \mathbb{F}^{B_1 \times d_C}$. There exist invertible matrices $P_R \in \mathrm{GL}_{p - \Delta r}(\mathbb{F})$ and $P_C \in \mathrm{GL}_{q - \Delta r}(\mathbb{F})$ such that $P_R R = \binom{B_R}{0}$ and $C P_C = (B_C, 0)$. Applying $\operatorname{diag}(I_{\Delta r}, P_R, I_{B_1})$ on the left and $\operatorname{diag}(I_{\Delta r}, P_C, I_{B_2})$ on the right, and finally absorbing $M_0 - (H_{22} - LU) \in \mathcal{N}(V_R, V_C)$ via Lemma 1 and the remark after Definition 2, produces a valid reduction $(\Delta r, (V_R, V_C, M_0))$ of $H$. All steps are standard linear algebra over $\mathbb{F}$ in the stated time. $\square$

---

## 2. Nice Tree Decomposition with Edge Introduction

Given a graph $G = (V, E)$ with a tree decomposition $(T, \{X_t\}_{t \in V_T})$ of width $k$ (so $|X_t| \le k + 1$ for all $t$), by standard preprocessing (adding empty leaf/root bags, splitting degree-$>2$ nodes, inserting single-vertex introduce/forget transitions, and attaching each edge $e = \{u, v\} \in E$ as an `IntroduceEdge(e)` node immediately above a single chosen node $t$ with $\{u, v\} \subseteq X_t$, chaining multiple edges above $t$ with unchanged bag $X_t$), we obtain in $O(k n + m)$ time a rooted **nice tree decomposition** $\mathcal{T}$ of width at most $k$ with $O(k n + m)$ nodes, each of one of five types:
1. **Leaf:** no children, $X_t = \emptyset$.
2. **IntroduceVertex($v$):** one child $t'$, $X_t = X_{t'} \sqcup \{v\}$.
3. **IntroduceEdge($e = \{u, v\}$):** one child $t'$, $X_t = X_{t'}$, and $u, v \in X_t$. Every edge $e \in E$ appears at **exactly one** `IntroduceEdge` node.
4. **ForgetVertex($v$):** one child $t'$, $X_{t'} = X_t \sqcup \{v\}$.
5. **Join:** two children $t_1, t_2$, $X_t = X_{t_1} = X_{t_2}$.

The root $r_{\mathcal{T}}$ has $X_{r_{\mathcal{T}}} = \emptyset$. For every node $t$, let $V_t$ be the union of bags in the subtree rooted at $t$, let $I_t = V_t \setminus X_t$ be the **internal** vertices, and let $E_t$ be the set of edges introduced in the subtree rooted at $t$. Then:
- Every edge in $E_t$ has both endpoints in $V_t$ (so for every $S \subseteq E_t$, we have a well-defined prefix adjacency matrix $A_t(S)$ on $V_t$).
- At a **Join** node $t$ with children $t_1, t_2$: $V_{t_1} \cap V_{t_2} = X_t$ (hence $I_{t_1} \cap I_{t_2} = \emptyset$), and $E_t = E_{t_1} \sqcup E_{t_2}$.
- At the **Root** $r_{\mathcal{T}}$: $V_{r_{\mathcal{T}}} = V$, $X_{r_{\mathcal{T}}} = \emptyset$, and $E_{r_{\mathcal{T}}} = E$.

For general $R_2(G; q, \mu)$, set $(I_{1,t}, B_{1,t}) = (I_t, X_t)$ and $(I_{2,t}, B_{2,t}) = (I_t, X_t)$, and for $S \subseteq E_t$ let $A_t(S) \in \mathbb{F}_2^{V_t \times V_t}$ be the adjacency matrix of $(V_t, S)$, so adding an edge $e = \{u, v\}$ adds $\Delta_e = E_{u,v} + E_{v,u}$ over $\mathbb{F}_2$ (if $G$ has a self-loop $e = \{u, u\}$, $\Delta_e = E_{u,u}$).

For bipartite $R'_2(G; \lambda, \mu)$, compute a bipartition $V = U \sqcup W$ in $O(n + m)$ time via BFS, set $(I_{1,t}, B_{1,t}) = (I_t \cap U, X_t \cap U)$ and $(I_{2,t}, B_{2,t}) = (I_t \cap W, X_t \cap W)$, and for $S \subseteq E_t$ let $A_t(S) \in \mathbb{F}_2^{(V_t \cap U) \times (V_t \cap W)}$ be the bipartite adjacency matrix of $(V_t, S)$, so adding $e = \{u, v\}$ ($u \in U, v \in W$) adds $\Delta_e = E_{u,v}$.

---

## 3. Dynamic Programming Transitions and Invariant

Fix $\mathbb{F} = \mathbb{F}_2$ and write $x$ for the rank variable ($x = q$ for $R_2$, $x = \lambda$ for $R'_2$). At each node $t$, maintain a table $T_t : \mathcal{S}_t \to \mathbb{Z}[x, \mu]$ (where $\mathcal{S}_t = \mathcal{S}(B_{1,t}, B_{2,t})$), initially all $0$.

**Invariant ($\star$).** For every node $t$, there exist a partition $2^{E_t} = \bigsqcup_{\sigma \in \mathcal{S}_t} \mathcal{E}_t[\sigma]$ and integers $r_t(S) \in \mathbb{Z}_{\ge 0}$ for all $S \subseteq E_t$ such that:
1. For every $\sigma \in \mathcal{S}_t$ and every $S \in \mathcal{E}_t[\sigma]$, $(r_t(S), \sigma)$ is a valid reduction of $A_t(S)$.
2. For every $\sigma \in \mathcal{S}_t$,
   $$T_t[\sigma] = \sum_{S \in \mathcal{E}_t[\sigma]} x^{r_t(S)} \mu^{|S|}.$$

We verify the five transitions by structural induction on $\mathcal{T}$ (using the general case $B_1 = B_2 = X_t$ and noting the bipartite specialization inline):

1. **Leaf ($E_t = \emptyset$, $I_{1,t} = I_{2,t} = B_{1,t} = B_{2,t} = \emptyset$).**
   Set $T_t[\sigma_\emptyset] := 1$ for the unique empty signature $\sigma_\emptyset = (\{0\}, \{0\}, ())$. Setting $\mathcal{E}_t[\sigma_\emptyset] = \{\emptyset\}$ and $r_t(\emptyset) = 0$ satisfies ($\star$).

2. **IntroduceVertex($v$) with child $t'$.**
   Here $E_t = E_{t'}$, $I_{i,t} = I_{i,t'}$, and either both $B_{1,t}, B_{2,t}$ gain $v$ (for $R_2$), or exactly one of $B_{1,t}, B_{2,t}$ gains $v$ according as $v \in U$ or $v \in W$ (for $R'_2$). For each $\sigma' = (V'_R, V'_C, M'_0) \in \mathcal{S}_{t'}$, form $\sigma = (V_R, V_C, M_0) \in \mathcal{S}_t$ by padding every vector of $V'_R$ (resp. $V'_C$) with $0$ in coordinate $v$ (if $v$ is added to $B_2$, resp. $B_1$), and padding $M'_0$ with a $0$ row/column for $v$ (preserving canonical form since $v$ is not a pivot row or column). Set $T_t[\sigma] := T_{t'}[\sigma']$ (and $0$ for unreachable signatures). Since $v$ is isolated in $(V_t, S)$ for every $S \subseteq E_t$, extending $L, R$ by $1$ on the new coordinate(s) yields a valid reduction $(r_{t'}(S), \sigma)$ of $A_t(S)$. This maps distinct $\sigma'$ to distinct $\sigma$, so ($\star$) holds.

3. **IntroduceEdge($e = \{u, v\}$) with child $t'$.**
   Here $E_t = E_{t'} \sqcup \{e\}$, $I_{i,t} = I_{i,t'}$, and $B_{i,t} = B_{i,t'}$. For each $\sigma' = (V_R, V_C, M'_0) \in \mathcal{S}_{t'}$:
   - *(exclude $e$):* add $T_{t'}[\sigma']$ to $T_t[\sigma']$;
   - *(include $e$):* let $\sigma'' = (V_R, V_C, \operatorname{canon}_{V_R, V_C}(M'_0 + \Delta_e))$, and add $\mu \cdot T_{t'}[\sigma']$ to $T_t[\sigma'']$.

   Every $S \subseteq E_t$ uniquely decomposes as either $S \subseteq E_{t'}$ ($e \notin S$, placed in the bucket of $\sigma'$ with $r_t(S) = r_{t'}(S)$) or $S = S_0 \sqcup \{e\}$ with $S_0 \subseteq E_{t'}$ ($e \in S$, placed in the bucket of $\sigma''$ with $r_t(S) = r_{t'}(S_0)$). For $e \notin S$, $A_t(S) = A_{t'}(S)$, so $(r_{t'}(S), \sigma')$ remains valid. For $e \in S$, $A_t(S) = A_{t'}(S_0) + \begin{pmatrix} 0 & 0 \\ 0 & \Delta_e \end{pmatrix}$; multiplying by the valid-reduction matrices $(L, R)$ of $A_{t'}(S_0)$ yields
   $$\begin{pmatrix} I_r & 0 & 0 & 0 \\ 0 & 0 & 0 & B_R \\ 0 & 0 & 0 & 0 \\ 0 & B_C & 0 & M'_0 + \Delta_e \end{pmatrix}$$
   (since the boundary diagonal blocks of $L, R$ are $I_{B_1}, I_{B_2}$), and absorbing $\operatorname{canon}_{V_R, V_C}(M'_0 + \Delta_e) - (M'_0 + \Delta_e) \in \mathcal{N}(V_R, V_C)$ via Lemma 1 gives a valid reduction $(r_{t'}(S_0), \sigma'')$ of $A_t(S)$. Since $|S| = |S_0| + 1$, multiplying by $\mu$ preserves ($\star$).

4. **ForgetVertex($v$) with child $t'$.**
   Here $E_t = E_{t'}$, $B_{i,t} = B_{i,t'} \setminus \{v\}$, and $I_{i,t} = I_{i,t'} \sqcup (\{v\} \cap B_{i,t'})$. For each $\sigma' = (V'_R, V'_C, M'_0) \in \mathcal{S}_{t'}$ with canonical bases $B'_R, B'_C$:
   Form the residual block matrix
   $$K(\sigma') := \begin{pmatrix} 0 & 0 & B'_R \\ 0 & 0 & 0 \\ B'_C & 0 & M'_0 \end{pmatrix}$$
   (omitting the zero residual blocks $s_R, s_C$ which remain zero), and repartition row $v$ (if $v \in B_{1,t'}$) and column $v$ (if $v \in B_{2,t'}$) from the boundary into the internal block:
   - For $R_2$ ($v \in B_{1,t'}$ and $v \in B_{2,t'}$): let $H_{11} = \begin{pmatrix} 0 & B'_R[:, v] \\ B'_C[v, :] & M'_0[v, v] \end{pmatrix}$ of size $(d_R + 1) \times (d_C + 1)$, $H_{12} = \begin{pmatrix} B'_R[:, B_2] \\ M'_0[v, B_2] \end{pmatrix}$, $H_{21} = \begin{pmatrix} B'_C[B_1, :] & M'_0[B_1, v] \end{pmatrix}$, $H_{22} = M'_0[B_1, B_2]$.
   - For $R'_2$ with $v \in U$ ($v \in B_{1,t'}$ only): $H_{11} = \begin{pmatrix} 0 \\ B'_C[v, :] \end{pmatrix}$ of size $(d_R + 1) \times d_C$, $H_{12} = \begin{pmatrix} B'_R \\ M'_0[v, B_2] \end{pmatrix}$, $H_{21} = B'_C[B_1, :]$, $H_{22} = M'_0[B_1, B_2]$.
   - For $R'_2$ with $v \in W$ ($v \in B_{2,t'}$ only): $H_{11} = \begin{pmatrix} 0 & B'_R[:, v] \end{pmatrix}$ of size $d_R \times (d_C + 1)$, $H_{12} = B'_R[:, B_2]$, $H_{21} = \begin{pmatrix} B'_C & M'_0[B_1, v] \end{pmatrix}$, $H_{22} = M'_0[B_1, B_2]$.

   Apply Lemma 3 to $H(\sigma') = \begin{pmatrix} H_{11} & H_{12} \\ H_{21} & H_{22} \end{pmatrix}$ to obtain $(\Delta r(\sigma'), \sigma)$ with $\Delta r(\sigma') = \operatorname{rk}(H_{11})$. Since the top-left $d_R \times d_C$ submatrix of $H_{11}$ is zero, $\Delta r(\sigma') \in \{0, 1, 2\}$ for $R_2$ (one new row and one new column) and $\Delta r(\sigma') \in \{0, 1\}$ for $R'_2$ (one new row or one new column). Add $x^{\Delta r(\sigma')} \cdot T_{t'}[\sigma']$ to $T_t[\sigma]$.

   *Correctness:* For any $S \in \mathcal{E}_{t'}[\sigma']$, let $(L', R')$ witness the valid reduction $(r, \sigma')$ of $A_{t'}(S)$. Splitting $B_{i,t'} = \{v\} \sqcup B_{i,t}$ (with $\{v\}$ possibly empty on one side for $R'_2$), the reduced matrix is $\operatorname{diag}(I_r, \widetilde{H}(\sigma'))$, where $\widetilde{H}(\sigma')$ is $H(\sigma')$ padded with the untouched zero blocks of sizes $s_R, s_C$ (which do not affect the rank of $H_{11}$ or the subspaces $V_R, V_C$ or $M_0$). Notice $L'$ already has the block-lower-triangular form required for $(I_t, B_t)$: writing $L' = \begin{pmatrix} L'_{II} & 0 & 0 \\ L'_{vI} & I_{\{v\}} & 0 \\ L'_{BI} & 0 & I_{B} \end{pmatrix}$, the upper-left $2 \times 2$ block is lower-triangular with invertible diagonal blocks, hence invertible, and the lower-right block is $I_B$! Symmetrically, $R'$ has the block-upper-triangular form required for $(I_t, B_t)$. Multiplying on the left by $\operatorname{diag}(I_r, L'')$ and on the right by $\operatorname{diag}(I_r, R'')$ — where $(L'', R'')$ are the Lemma 3 matrices for $H(\sigma')$ (extended by identity on the $s_R, s_C$ zero rows/columns) — preserves the block-triangular form for $(I_t, B_t)$ and yields a valid reduction $(r + \Delta r(\sigma'), \sigma)$ of $A_t(S) = A_{t'}(S)$. Setting $r_t(S) = r_{t'}(S) + \Delta r(\sigma')$ and placing $\mathcal{E}_{t'}[\sigma']$ into $\mathcal{E}_t[\sigma]$ preserves ($\star$).

5. **Join node $t$ with children $t_1, t_2$ ($X_t = X_{t_1} = X_{t_2}$, $I_t = I_{t_1} \sqcup I_{t_2}$, $E_t = E_{t_1} \sqcup E_{t_2}$).**
   For every pair $(\sigma_1, \sigma_2) \in \mathcal{S}_{t_1} \times \mathcal{S}_{t_2}$ with $\sigma_j = (V_{R,j}, V_{C,j}, M_{0,j})$:
   - Compute $V_R := V_{R,1} + V_{R,2}$ (via its unique RREF basis $B_R$),
   - Compute $V_C := V_{C,1} + V_{C,2}$ (via its unique reduced column-echelon basis $B_C$),
   - Compute $M_0 := \operatorname{canon}_{V_R, V_C}(M_{0,1} + M_{0,2})$,
   - Let $\sigma := (V_R, V_C, M_0)$, and add $T_{t_1}[\sigma_1] \cdot T_{t_2}[\sigma_2]$ to $T_t[\sigma]$.

   *Correctness:* Every $S \subseteq E_t$ uniquely decomposes as $S = S_1 \sqcup S_2$ with $S_1 \subseteq E_{t_1}$, $S_2 \subseteq E_{t_2}$. Since $I_{t_1} \cap I_{t_2} = \emptyset$, no edge in $E_t$ joins $I_{t_1}$ to $I_{t_2}$, and $E_{t_1} \cap E_{t_2} = \emptyset$, we have (ordering $I_t = I_{t_1} \sqcup I_{t_2}$)
   $$A_t(S_1 \sqcup S_2) = \begin{pmatrix} A^{(1)}_{II} & 0 & A^{(1)}_{IB} \\ 0 & A^{(2)}_{II} & A^{(2)}_{IB} \\ A^{(1)}_{BI} & A^{(2)}_{BI} & A^{(1)}_{BB} + A^{(2)}_{BB} \end{pmatrix}.$$
   Let $(L^{(j)}, R^{(j)})$ witness valid reductions $(r_j, \sigma_j)$ of $A_{t_j}(S_j)$ for $j \in \{1, 2\}$. Define
   $$L := \begin{pmatrix} L^{(1)}_{II} & 0 & 0 \\ 0 & L^{(2)}_{II} & 0 \\ L^{(1)}_{BI} & L^{(2)}_{BI} & I_{B_1} \end{pmatrix}, \qquad R := \begin{pmatrix} R^{(1)}_{II} & 0 & R^{(1)}_{IB} \\ 0 & R^{(2)}_{II} & R^{(2)}_{IB} \\ 0 & 0 & I_{B_2} \end{pmatrix}.$$
   Direct block multiplication gives:
   - $A_t(S) R = \begin{pmatrix} A^{(1)}_{II} R^{(1)}_{II} & 0 & A^{(1)}_{II} R^{(1)}_{IB} + A^{(1)}_{IB} \\ 0 & A^{(2)}_{II} R^{(2)}_{II} & A^{(2)}_{II} R^{(2)}_{IB} + A^{(2)}_{IB} \\ A^{(1)}_{BI} R^{(1)}_{II} & A^{(2)}_{BI} R^{(2)}_{II} & A^{(1)}_{BI} R^{(1)}_{IB} + A^{(2)}_{BI} R^{(2)}_{IB} + A^{(1)}_{BB} + A^{(2)}_{BB} \end{pmatrix}$, and
   - $L A_t(S) R$ has $(1,1)$-block $L^{(1)}_{II} A^{(1)}_{II} R^{(1)}_{II}$, $(2,2)$-block $L^{(2)}_{II} A^{(2)}_{II} R^{(2)}_{II}$, $(1,2)$ and $(2,1)$ blocks $0$, $(1,3)$-block $L^{(1)}_{II}(A^{(1)}_{II} R^{(1)}_{IB} + A^{(1)}_{IB})$, $(2,3)$-block $L^{(2)}_{II}(A^{(2)}_{II} R^{(2)}_{IB} + A^{(2)}_{IB})$, $(3,1)$-block $(L^{(1)}_{BI} A^{(1)}_{II} + A^{(1)}_{BI}) R^{(1)}_{II}$, $(3,2)$-block $(L^{(2)}_{BI} A^{(2)}_{II} + A^{(2)}_{BI}) R^{(2)}_{II}$, and $(3,3)$-block
     $$\sum_{j=1}^2 \Bigl[L^{(j)}_{BI}(A^{(j)}_{II} R^{(j)}_{IB} + A^{(j)}_{IB}) + A^{(j)}_{BI} R^{(j)}_{IB} + A^{(j)}_{BB}\Bigr] = M_{0,1} + M_{0,2}.$$
   Permuting the two $I_{r_j}$ blocks together yields $I_{r_1 + r_2}$ in the top-left corner, residual row block $\binom{B_{R,1}}{B_{R,2}}$ (plus zero rows), residual column block $(B_{C,1}, B_{C,2})$ (plus zero columns), and boundary block $M_{0,1} + M_{0,2}$. Invertible row operations on the residual rows reduce $\binom{B_{R,1}}{B_{R,2}}$ to $\binom{B_R}{0}$; invertible column operations on the residual columns reduce $(B_{C,1}, B_{C,2})$ to $(B_C, 0)$; absorbing $M_0 - (M_{0,1} + M_{0,2}) \in \mathcal{N}(V_R, V_C)$ via Lemma 1 gives a valid reduction $(r_1 + r_2, \sigma)$ of $A_t(S)$. Since $x^{r_1 + r_2} \mu^{|S_1| + |S_2|} = (x^{r_1} \mu^{|S_1|})(x^{r_2} \mu^{|S_2|})$, setting $r_t(S) = r_{t_1}(S_1) + r_{t_2}(S_2)$ preserves ($\star$).

### Conclusion at the Root
At the root $r_{\mathcal{T}}$, $B_{1, r_{\mathcal{T}}} = B_{2, r_{\mathcal{T}}} = \emptyset$, $E_{r_{\mathcal{T}}} = E$, and there is a unique signature $\sigma_\emptyset = (\{0\}, \{0\}, ())$. By Invariant ($\star$), $\mathcal{E}_{r_{\mathcal{T}}}[\sigma_\emptyset] = 2^E$, and for every $S \subseteq E$, $(r_{r_{\mathcal{T}}}(S), \sigma_\emptyset)$ is a valid reduction of $A_{r_{\mathcal{T}}}(S) = A(S)$, forcing $r_{r_{\mathcal{T}}}(S) = \operatorname{rk}_2(A(S))$. Therefore:
$$T_{r_{\mathcal{T}}}[\sigma_\emptyset] = \sum_{S \subseteq E} x^{\operatorname{rk}_2(S)} \mu^{|S|},$$
which is identically $R_2(G; q, \mu)$ (for $x = q$) and $R'_2(G; \lambda, \mu)$ (for $x = \lambda$, $G$ bipartite).

---

## 4. Complexity Analysis

Let $n = |V|$, $m = |E|$, and let $\mathcal{T}$ have $N = O(k n + m)$ nodes of width at most $k$ (bag size $\le k + 1$). Note $m \le (k+1) n$ for any graph of tree-width $\le k$ (since every vertex can be charged to the edges to earlier-forgotten neighbors, of which there are at most $k$ when it is forgotten).

- **Table size:** By Lemma 2, $|\mathcal{S}_t| \le S_{\max}$ where
  $$S_{\max} = \begin{cases} 16(k+2)^2 \cdot 2^{(k+1)^2} & \text{for general } R_2, \\ 16(k+2)^2 \cdot 2^{(k+1)^2/4} & \text{for bipartite } R'_2. \end{cases}$$
- **Polynomial arithmetic:** Every stored polynomial $T_t[\sigma] = \sum_{r=0}^n \sum_{s=0}^m c_{r,s} x^r \mu^s$ has nonnegative integer coefficients satisfying $0 \le c_{r,s} \le \binom{m}{s} \le 2^m$, hence each coefficient uses at most $m + 1$ bits. Multiplying two such polynomials takes $\tilde{O}(n m^2)$ bit-operations via Kronecker substitution and fast integer multiplication (or $O(n^2 m^3)$ schoolbook); adding two takes $O(nm)$ integer operations on $O(m)$-bit integers.
- **Per-node time:**
  - `Leaf`, `IntroduceVertex`, `IntroduceEdge`, `ForgetVertex`: $O(S_{\max} \cdot (k+1)^3)$ $\mathbb{F}_2$-operations (Lemma 1 and Lemma 3) plus $O(S_{\max})$ polynomial additions/shifts (time $O(S_{\max} \cdot n m^2)$ bit operations, or even faster with lookup tables).
  - `Join`: $O(S_{\max}^2 \cdot (k+1)^3)$ $\mathbb{F}_2$-operations plus $O(S_{\max}^2)$ polynomial multiplications and additions, which takes $S_{\max}^2 \cdot \operatorname{poly}(n, m, k)$ bit operations.
- **Total time:**
  - General $R_2(G; q, \mu)$: $O(N \cdot S_{\max}^2) \cdot \operatorname{poly}(n, m, k) = 2^{2(k+1)^2 + o(k^2)} \cdot \operatorname{poly}(n, m)$.
  - Bipartite $R'_2(G; \lambda, \mu)$: $O(N \cdot S_{\max}^2) \cdot \operatorname{poly}(n, m, k) = 2^{(k+1)^2/2 + o(k^2)} \cdot \operatorname{poly}(n, m)$.
  - If a width-$k$ tree decomposition is not supplied as input, Bodlaender's algorithm (1996) computes one in $2^{O(k^3)} n$ time.
- **Exact rational evaluation:** Given $(q, \mu) = (a_1/b_1, a_2/b_2) \in \mathbb{Q}^2$ (with $b_1, b_2 > 0$, reduced), computing $b_1^n b_2^m R_2(G; a_1/b_1, a_2/b_2) = \sum_{r=0}^n \sum_{s=0}^m c_{r,s} a_1^r b_1^{n-r} a_2^s b_2^{m-s} \in \mathbb{Z}$ and dividing by $b_1^n b_2^m$ (using exact integer GCD to reduce) runs in time polynomial in $n, m$ and the bit-lengths of $a_1, b_1, a_2, b_2$ (and handles $a_1 = 0$ or $a_2 = 0$ directly using $0^0 = 1$). Alternatively, one may directly store the single scaled integer $b_1^{|V_t|} b_2^{|E_t|} T_t[\sigma](a_1/b_1, a_2/b_2)$ per DP state, avoiding bivariate polynomial multiplication altogether.

Thus Question 4 of Ge and Štefankovič (*FSTTCS 2010*, p. 249) has an affirmative answer: exact evaluation of both $R_2$ and $R'_2$ is polynomial-time for bounded tree-width (and FPT parameterized by tree-width). $\square$

---

## References
- Qi Ge and Daniel Štefankovič, *"A graph polynomial for independent sets of bipartite graphs"*, *FSTTCS 2010*, LIPIcs 8:240–250, `doi:10.4230/LIPIcs.FSTTCS.2010.240`.
- Hans L. Bodlaender, *"A linear-time algorithm for finding tree-decompositions of small treewidth"*, *SIAM J. Comput.* 25(6):1305–1317, 1996.

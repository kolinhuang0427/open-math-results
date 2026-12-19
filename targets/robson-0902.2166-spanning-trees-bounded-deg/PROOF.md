# Complete Resolution of Robson's Conjecture 2 (`arXiv:0902.2166v1`, 2009) for All $1 \le c \le d$, and Computer-Free Cut Bounds

**Primary source:** John Michael Robson, *Spanning Trees of Bounded Degree Graphs*, `arXiv:0902.2166v1` [cs.DM], 12 Feb 2009 (`hal-00360110`), §3.2 p. 3 (Conjecture 2), §3.3 pp. 4–5 (Cut Lemma), §3.5 p. 7 ($\beta_3 = 16^{1/3}$), and §4 p. 7 (Conclusions bullets 2–3).

All notation follows standard spectral graph theory. For a finite connected multigraph $G = (V, E)$, let $\tau(G)$ (written $SP(G)$ in Robson 2009) denote the number of spanning trees of $G$, and let $L_G \in \mathbb{R}^{V \times V}$ be its combinatorial Laplacian: $(L_G)_{xx} = \deg_G(x)$ (counting no self-loops; self-loops do not affect $\tau(G)$) and $(L_G)_{xy} = -m_G(x, y)$ for $x \ne y$, where $m_G(x, y)$ is the edge multiplicity. We write $\mathbf{1}_k \in \mathbb{R}^k$ for the all-ones vector, $I_k$ for the $k \times k$ identity, $J_k = \mathbf{1}_k \mathbf{1}_k^T$, and $A \preceq B$ for the Loewner order ($B - A$ positive semidefinite).

---

## 1. Main Theorem: Full Proof of Conjecture 2 for All $1 \le c \le d$

**Theorem 1 (Robson 2009, Conjecture 2 / §4 bullet 2).**
Let $d \ge 1$ and $1 \le c \le d$ be integers. Let $G = (V(G), E(G))$ be a finite connected graph (possibly with parallel edges outside $U$, but no loops) with $c$ distinct distinguished vertices $U = \{u_1, \dots, u_c\} \subseteq V(G)$ such that:
1. the induced subgraph $H := G[U]$ is simple, and
2. $\deg_G(u_i) \le d - 1$ for every $1 \le i \le c$.

(No degree bound is required on $R := V(G) \setminus U$.) Form $G'$ from $G$ by adding a new vertex $v \notin V(G)$ and the $c$ edges $\{v, u_1\}, \dots, \{v, u_c\}$. Then
$$\frac{\tau(G')}{\tau(G)} \;\ge\; f_{c,d} \;:=\; c \left(\frac{d+1}{d}\right)^{c-1}.$$
Moreover, equality holds **if and only if** $H \cong K_c$ and the Schur complement $M$ of $L_G$ onto $U$ (defined below) equals $d I_c - \frac{d}{c} J_c$. In particular:
- $G = K_d$ (with any $c$-subset $U$) attains exact equality;
- for simple $G$ with $c \ge 2$ and $\deg_G(u_i) \le d - 1$, equality holds if and only if $H \cong K_c$, $\deg_G(u_i) = d - 1$ for all $i \in \{1,\dots,c\}$, and every vertex in $R$ is adjacent to either all $c$ vertices of $U$ or none of them (so exactly $d - c$ vertices of $R$ are adjacent to all of $U$, with arbitrary edges inside $R$ preserving connectedness); for $c = 1$, equality holds for every connected $G$ with $\deg_G(u_1) \le d - 1$.

### 1.1. Exact Schur-Complement Formula (Lemma 1)

Partition $V(G) = U \sqcup R$ with $|U| = c$ and $|R| = r \ge 0$, and write $L_G$ in block form
$$L_G = \begin{pmatrix} L_H + D_{\mathrm{ext}} & -B_{UR} \\ -B_{RU} & L_{RR} \end{pmatrix},$$
where $L_H$ is the Laplacian of $H = G[U]$, $D_{\mathrm{ext}} = \mathrm{diag}_{u \in U}(\deg_G(u) - \deg_H(u))$, $B_{UR} \in \mathbb{Z}_{\ge 0}^{U \times R}$ records edge multiplicities between $U$ and $R$, $B_{RU} = B_{UR}^T$, and $L_{RR}$ is the principal submatrix of $L_G$ on $R$. (If $R = \emptyset$, omit the $R$-block and set $M := L_H$.)

**Claim 1a ($L_{RR} \succ 0$ when $r \ge 1$).**
Since $G$ is connected and $U \ne \emptyset$, for every nonzero $y \in \mathbb{R}^R$ we have
$$y^T L_{RR} y = \begin{pmatrix} 0 \\ y \end{pmatrix}^T L_G \begin{pmatrix} 0 \\ y \end{pmatrix} = \sum_{\{x, z\} \in E(G)} (w_x - w_z)^2 > 0,$$
where $w|_U = 0$ and $w|_R = y$. Indeed, equality to $0$ would force $w$ to be constant on $V(G)$ (by connectedness of $G$), hence $w = 0$ since $w|_U = 0$, contradicting $y \ne 0$. Thus $L_{RR}$ is symmetric positive definite (hence invertible, with $L_{RR}^{-1} \succ 0$).

Define the $c \times c$ symmetric Schur complement
$$M := \begin{cases} L_H & \text{if } r = 0, \\ L_H + D_{\mathrm{ext}} - B_{UR} L_{RR}^{-1} B_{RU} & \text{if } r \ge 1. \end{cases}$$

**Claim 1b ($\ker(M) = \mathrm{span}(\mathbf{1}_c)$ and $M \succeq 0$).**
For any $x \in \mathbb{R}^c$, define $y(x) := L_{RR}^{-1} B_{RU} x \in \mathbb{R}^R$ (empty if $r = 0$). Direct expansion gives
$$\begin{pmatrix} x \\ y(x) \end{pmatrix}^T L_G \begin{pmatrix} x \\ y(x) \end{pmatrix} = x^T (L_H + D_{\mathrm{ext}}) x - 2 x^T B_{UR} y(x) + y(x)^T L_{RR} y(x) = x^T M x.$$
Since $L_G \succeq 0$, this implies $M \succeq 0$. Moreover, $x^T M x = 0$ if and only if $(x, y(x))$ lies in $\ker(L_G) = \mathrm{span}(\mathbf{1}_{c+r})$ (by connectedness of $G$), which holds if and only if $x \in \mathrm{span}(\mathbf{1}_c)$ (for $x = \mathbf{1}_c$, $L_G \mathbf{1}_{c+r} = 0$ gives $L_{RR} \mathbf{1}_r = B_{RU} \mathbf{1}_c$, so $y(\mathbf{1}_c) = \mathbf{1}_r$ and $M \mathbf{1}_c = 0$).

Hence $M$ is symmetric positive semidefinite of rank $c - 1$, and its restriction to the $(c-1)$-dimensional subspace $V := \mathbf{1}_c^\perp \subset \mathbb{R}^c$ is symmetric positive definite with eigenvalues $0 < \mu_1 \le \mu_2 \le \cdots \le \mu_{c-1}$.

**Lemma 1.**
$$\frac{\tau(G')}{\tau(G)} = c \prod_{j=1}^{c-1} \left(1 + \frac{1}{\mu_j}\right),$$
with the empty product understood as $1$ when $c = 1$.

*Proof.*
If $c = 1$, $v$ is a leaf attached to $u_1$ in $G'$, so $\tau(G') = \tau(G)$ and both sides equal $1$. Assume $c \ge 2$.

Order $V(G') = U \sqcup R \sqcup \{v\}$. Deleting the row and column of $v$ from $L_{G'}$ yields
$$L_{G'}^{(v)} = \begin{pmatrix} L_H + D_{\mathrm{ext}} + I_c & -B_{UR} \\ -B_{RU} & L_{RR} \end{pmatrix}.$$
By Kirchhoff's Matrix-Tree Theorem and the Schur complement determinant identity (with $\det(L_{RR}) := 1$ if $r = 0$),
$$\tau(G') = \det\bigl(L_{G'}^{(v)}\bigr) = \det(L_{RR}) \cdot \det(M + I_c).$$
Since $M$ is symmetric with eigenvalue $0$ on $\mathrm{span}(\mathbf{1}_c)$ and eigenvalues $\mu_1, \dots, \mu_{c-1}$ on $V$, the eigenvalues of $M + I_c$ are $1, \mu_1 + 1, \dots, \mu_{c-1} + 1$, so
$$\det(M + I_c) = \prod_{j=1}^{c-1} (\mu_j + 1).$$

Similarly, deleting the row and column of $u_1 \in U$ from $L_G$ and taking the Schur complement with respect to $L_{RR}$ (which lies entirely in the remaining block!) gives
$$\tau(G) = \det\bigl(L_G^{(u_1)}\bigr) = \det(L_{RR}) \cdot \det\bigl(M^{(u_1)}\bigr),$$
where $M^{(u_1)}$ is obtained from $M$ by deleting row and column $u_1$. Note that because $M$ is symmetric with $\ker(M) = \mathrm{span}(\mathbf{1}_c)$ of dimension $1$, its adjugate $\mathrm{adj}(M)$ is symmetric and satisfies $M\,\mathrm{adj}(M) = (\det M) I_c = 0$, so every column of $\mathrm{adj}(M)$ lies in $\mathrm{span}(\mathbf{1}_c)$; by symmetry, all entries of $\mathrm{adj}(M)$ are equal. In particular, all $c$ principal $(c-1) \times (c-1)$ cofactors $\det(M^{(u_i)})$ are equal to $\det(M^{(u_1)})$. Comparing the coefficient of $(-\lambda)$ in the characteristic polynomial
$$\det(M - \lambda I_c) = -\lambda \prod_{j=1}^{c-1} (\mu_j - \lambda)$$
gives
$$\sum_{i=1}^c \det\bigl(M^{(u_i)}\bigr) = \prod_{j=1}^{c-1} \mu_j, \qquad\text{so}\qquad \det\bigl(M^{(u_1)}\bigr) = \frac{1}{c} \prod_{j=1}^{c-1} \mu_j.$$
(Notice $\det(L_{RR}) > 0$ and $\prod_{j=1}^{c-1} \mu_j > 0$, so $\tau(G) > 0$.) Dividing the two expressions yields
$$\frac{\tau(G')}{\tau(G)} = \frac{\det(L_{RR}) \prod_{j=1}^{c-1} (\mu_j + 1)}{\det(L_{RR}) \cdot \frac{1}{c} \prod_{j=1}^{c-1} \mu_j} = c \prod_{j=1}^{c-1} \left(1 + \frac{1}{\mu_j}\right). \qquad\square$$

### 1.2. Loewner Upper Bound and Trace Bound (Lemma 2)

Let $B_H \in \{0, 1\}^{c \times c}$ be the adjacency matrix of the simple graph $H = G[U]$, and define
$$A := (d - 1) I_c - B_H.$$
Note that $L_H + D_{\mathrm{ext}} = \mathrm{diag}_{u \in U}(\deg_G(u)) - B_H$.

**Lemma 2.** We have $M \preceq A$, and consequently $0 < \mu_j \le \lambda_j$ for every $j = 1, \dots, c - 1$, where $\lambda_1 \le \cdots \le \lambda_{c-1}$ are the eigenvalues of $A|_V := Q^T A Q$ for any matrix $Q \in \mathbb{R}^{c \times (c-1)}$ whose columns form an orthonormal basis of $V = \mathbf{1}_c^\perp$. Furthermore,
$$\sum_{j=1}^{c-1} \lambda_j = (c - 1)(d - 1) + \frac{2|E(H)|}{c} \;\le\; (c - 1) d,$$
with equality if and only if $H \cong K_c$.

*Proof.*
For any $x \in \mathbb{R}^c$:
1. If $r \ge 1$, since $L_{RR}^{-1} \succ 0$, we have $x^T (B_{UR} L_{RR}^{-1} B_{RU}) x = (B_{RU} x)^T L_{RR}^{-1} (B_{RU} x) \ge 0$, so $M \preceq L_H + D_{\mathrm{ext}}$. (If $r = 0$, $M = L_H = L_H + D_{\mathrm{ext}}$ with equality.)
2. Since $\deg_G(u_i) \le d - 1$ for every $1 \le i \le c$, the diagonal matrix $(d - 1) I_c - \mathrm{diag}_{u \in U}(\deg_G(u))$ has nonnegative diagonal entries, hence is positive semidefinite. Therefore $L_H + D_{\mathrm{ext}} \preceq (d - 1) I_c - B_H = A$.

Combining (1) and (2) gives $M \preceq A$, so $Q^T M Q \preceq Q^T A Q$. By Weyl's monotonicity theorem (or the Courant–Fischer min-max theorem), $0 < \mu_j \le \lambda_j$ for all $1 \le j \le c - 1$ (in particular, $\lambda_j > 0$ for all $j$, so $Q^T A Q \succ 0$ even when $A$ itself has a zero eigenvalue on $\mathbf{1}_c$, as happens for $c = d, H = K_d$).

Finally, since $Q Q^T = P := I_c - \frac{1}{c} J_c$ is the orthogonal projection onto $V$,
$$\sum_{j=1}^{c-1} \lambda_j = \mathrm{tr}(Q^T A Q) = \mathrm{tr}(A P) = \mathrm{tr}(A) - \frac{1}{c}\,\mathbf{1}_c^T A \mathbf{1}_c.$$
Because $(B_H)_{ii} = 0$, we have $\mathrm{tr}(A) = c(d - 1)$ and $\mathbf{1}_c^T A \mathbf{1}_c = c(d - 1) - \mathbf{1}_c^T B_H \mathbf{1}_c = c(d - 1) - 2|E(H)|$. Substituting gives
$$\sum_{j=1}^{c-1} \lambda_j = c(d - 1) - (d - 1) + \frac{2|E(H)|}{c} = (c - 1)(d - 1) + \frac{2|E(H)|}{c}.$$
Since $H$ is a simple graph on $c$ vertices, $|E(H)| \le \binom{c}{2} = \frac{c(c-1)}{2}$ with equality iff $H \cong K_c$, so
$$\sum_{j=1}^{c-1} \lambda_j \;\le\; (c - 1)(d - 1) + (c - 1) = (c - 1) d,$$
with equality iff $H \cong K_c$. $\square$

### 1.3. Completion of the Proof via Jensen's Inequality

For $c = 1$, Theorem 1 holds with equality since $\tau(G')/\tau(G) = 1 = 1 \cdot ((d+1)/d)^0$ (and $H \cong K_1$, $M = (0) = d I_1 - d J_1$).

Assume $c \ge 2$, and define $g(x) := \ln\!\bigl(1 + \frac{1}{x}\bigr) = \ln(x + 1) - \ln x$ on $(0, \infty)$. Differentiating twice gives
$$g'(x) = \frac{1}{x+1} - \frac{1}{x} = -\frac{1}{x(x+1)} < 0, \qquad g''(x) = \frac{2x + 1}{x^2(x+1)^2} > 0$$
for all $x > 0$. Thus $g$ is **strictly decreasing** and **strictly convex** on $(0, \infty)$.

By Lemma 1, Lemma 2 (strict monotonicity of $g$ on $0 < \mu_j \le \lambda_j$), Jensen's inequality (strict convexity of $g$), and Lemma 2 again (trace bound $\bar{\lambda} := \frac{1}{c-1}\sum_{j=1}^{c-1}\lambda_j \le d$, monotonicity of $g$):
$$\ln\!\left(\frac{\tau(G')}{c\,\tau(G)}\right) = \sum_{j=1}^{c-1} g(\mu_j) \;\ge\; \sum_{j=1}^{c-1} g(\lambda_j) \;\ge\; (c - 1)\,g(\bar{\lambda}) \;\ge\; (c - 1)\,g(d) = (c - 1)\ln\!\left(\frac{d+1}{d}\right).$$
Exponentiating and multiplying by $c$ yields
$$\frac{\tau(G')}{\tau(G)} \;\ge\; c \left(\frac{d+1}{d}\right)^{c-1}. \qquad\square$$

### 1.4. Exact Equality Characterization

For $c = 1$, equality always holds and $H \cong K_1$, $M = (0) = d I_1 - \frac{d}{1} J_1$. For $c \ge 2$, equality holds iff all three inequalities above are equalities:
1. By strict monotonicity of $g$ on $0 < \mu_j \le \lambda_j$, $\mu_j = \lambda_j$ for all $j = 1, \dots, c - 1$. Since $Q^T(A - M)Q \succeq 0$ and $\mathrm{tr}(Q^T(A - M)Q) = \sum_{j=1}^{c-1}(\lambda_j - \mu_j) = 0$, we obtain $Q^T M Q = Q^T A Q$.
2. By strict monotonicity of $g$ on $\bar{\lambda} \le d$, $\sum_{j=1}^{c-1}\lambda_j = (c - 1)d$, which by Lemma 2 holds iff $H \cong K_c$.
3. When $H \cong K_c$, $B_H = J_c - I_c$, so $A = d I_c - J_c$ and $Q^T A Q = d I_{c-1}$ (which also makes Jensen's inequality tight since all $\lambda_j = d$). Since $Q^T M Q = d I_{c-1}$ and $M \mathbf{1}_c = 0$ with $M$ symmetric, $M = d I_c - \frac{d}{c} J_c$.

Conversely, if $H \cong K_c$ and $M = d I_c - \frac{d}{c} J_c$, then $\mu_1 = \cdots = \mu_{c-1} = d$, so Lemma 1 gives $\tau(G')/\tau(G) = c((d+1)/d)^{c-1}$.

*Check on Robson's graph condition (pp. 3–4):* Let $G$ be connected with $H \cong K_c$ and $\deg_G(u_i) \le d - 1$.
- Writing $D := A - M \succeq 0$, the condition $Q^T D Q = 0$ holds iff $x^T D x = 0$ for all $x \in V$, which by PSDness holds iff $D x = 0$ for all $x \in V$; by symmetry, $\mathrm{im}(D) \subseteq V^\perp = \mathrm{span}(\mathbf{1}_c)$, so $D = \alpha J_c$ for some $\alpha \ge 0$.
- Compute $D = A - M = \mathrm{diag}_{u \in U}(d - 1 - \deg_G(u)) + B_{UR} L_{RR}^{-1} B_{RU}$ (when $r \ge 1$; if $r = 0$, $D = (d - c) I_c$, so $D = \alpha J_c$ forces $c = d$ since $c \ge 2$!).
- For $c \ge 2$ and $r \ge 1$: for any $i \ne j$, $D_{ij} = (B_{UR} L_{RR}^{-1} B_{RU})_{ij} = \alpha$. Meanwhile, writing $s_i := d - 1 - \deg_G(u_i) \ge 0$ and letting $b_i \in \mathbb{R}_{\ge 0}^R$ be the $i$-th row of $B_{UR}$, we have $D_{ii} = s_i + b_i^T L_{RR}^{-1} b_i = \alpha$.
- Now observe: for any $x \in V$, $0 = x^T D x = \sum_{i=1}^c s_i x_i^2 + \bigl(\sum_{i=1}^c x_i b_i\bigr)^T L_{RR}^{-1} \bigl(\sum_{i=1}^c x_i b_i\bigr)$. Since $s_i \ge 0$ and $L_{RR}^{-1} \succ 0$, **both** terms vanish identically for every $x \in V$!
  - Taking $x = \mathbf{e}_i - \mathbf{e}_j \in V$ ($i \ne j$): $s_i + s_j = 0 \implies s_i = 0$ for all $i$ (so $\deg_G(u_i) = d - 1$ for all $i$!), AND $(b_i - b_j)^T L_{RR}^{-1} (b_i - b_j) = 0 \implies b_i = b_j$ for all $i, j$!
  - Therefore, every vertex in $R$ sends the **exact same** number of edges to every $u_i \in U$! For simple $G$, every vertex in $R$ is adjacent to either **all** $c$ vertices of $U$ or **none** of them, and since $\deg_G(u_i) = d - 1$ and $\deg_H(u_i) = c - 1$, there are **exactly $d - c$** vertices in $R$ adjacent to all of $U$ (and arbitrary edges inside $R$ preserving connectedness). This recovers Robson's pp. 3–4 characterization verbatim and proves it for all $d \ge 1$!
- (For $c = 1$: equality holds for every connected $G$ with $\deg_G(u_1) \le d - 1$, since $f_{1,d} = 1$.)

---

## 2. Theorem 2 & Corollary 3: All-$d$ Cut Bounds and Computer-Free Proof of $\beta_3 = 16^{1/3}$

**Theorem 2 (Generalization of Robson §3.3 Cut Lemma to all $d \ge c$).**
Let $d \ge 1$ and $1 \le c \le d$ be integers. Let $G$ be a finite connected simple graph with $\Delta(G) \le d$, and let $C$ be an edge-cut of size $|C| = c$ partitioning $V(G)$ into $V_1 \sqcup V_2$ such that $G_1 := G[V_1]$ and $G_2 := G[V_2]$ are connected. Then
$$\tau(G) \;\ge\; f_{c,d}\,\tau(G_1)\,\tau(G_2) \;=\; c \left(\frac{d+1}{d}\right)^{c-1} \tau(G_1)\,\tau(G_2)$$
holds whenever **either**:
- **(a)** all $c$ edges of $C$ have distinct endpoints in $V_1$, or all $c$ edges of $C$ have distinct endpoints in $V_2$ (this includes every star cut $K_{1,c}$, every matching cut, and every forest of stars centered on one side), **or**
- **(b)** $c \in \{1, 2, 3, 4\}$ (with no restriction on the cut topology, and allowing $c = d$!).

*Proof.*
Let $U \subseteq V_1$ and $W \subseteq V_2$ be the sets of endpoints of $C$ in $V_1$ and $V_2$, and write $C$ as a simple bipartite graph on $(U, W)$ with $c$ edges. Every vertex in $U \cup W$ is incident to at least one edge of $C$, so $\deg_{G_1}(u) \le d - 1$ for all $u \in U$ and $\deg_{G_2}(v) \le d - 1$ for all $v \in W$.

**Part (a).** By symmetry assume $|U| = c$, so the $c$ edges of $C$ meet $c$ distinct vertices $u_1, \dots, u_c \in V_1$. Let $G_1^+$ be obtained from $G_1$ by adding a new vertex $v$ joined to $u_1, \dots, u_c$ (i.e., contracting $V_2$ to a single vertex $v$). For every pair $(T_1^+, T_2)$ where $T_1^+$ is a spanning tree of $G_1^+$ and $T_2$ is a spanning tree of $G_2$, replacing each edge $\{v, u_i\} \in E(T_1^+)$ with the unique edge $e_i \in C$ incident to $u_i$ produces a spanning tree $T = (T_1^+ \setminus \{v\}) \cup \{e_i : \{v, u_i\} \in E(T_1^+)\} \cup T_2$ of $G$ (since $|E(T)| = |V_1| + |V_2| - 1$, $T_2$ is connected, and contracting $V_2$ recovers the connected tree $T_1^+$). The map $(T_1^+, T_2) \mapsto T$ is injective (since $T_1^+$ is recovered by contracting $V_2$ and $T_2 = T \cap E(G_2)$). Hence by Theorem 1,
$$\tau(G) \;\ge\; \tau(G_1^+)\,\tau(G_2) \;\ge\; f_{c,d}\,\tau(G_1)\,\tau(G_2).$$

*Remark (tighter count for a disjoint pair).* If $e_1 = (u_1, v_1)$ and $e_2 = (u_2, v_2)$ are vertex-disjoint ($u_1 \ne u_2, v_1 \ne v_2$), let $\mathcal{F}_1(e_1, e_2)$ be the set of spanning trees $T$ of $G$ with $T \cap C = \{e_1, e_2\}$ such that $T \cap E(G_1)$ is a spanning tree of $G_1$ (hence $T \cap E(G_2)$ is a $2$-component spanning forest of $G_2$ separating $v_1$ and $v_2$), and define $\mathcal{F}_2(e_1, e_2)$ symmetrically. Note $\mathcal{F}_1(e_1, e_2) \cap \mathcal{F}_2(e_1, e_2) = \emptyset$ (as $|T \cap E(G_1)|$ equals $|V_1| - 1$ vs $|V_1| - 2$). By bijection with spanning trees of $G_2 + v$ ($v$ joined to $v_1, v_2$) having $\deg(v) = 2$ — there are $\tau(G_2 + v) - 2\tau(G_2)$ such trees — Theorem 1 gives $|\mathcal{F}_1(e_1, e_2)| \ge (f_{2,d} - 2)\tau(G_1)\tau(G_2) = \frac{2}{d}\tau(G_1)\tau(G_2)$, and identically for $\mathcal{F}_2(e_1, e_2)$. Thus the number of spanning trees $T$ of $G$ with $T \cap C = \{e_1, e_2\}$ is at least
$$2(f_{2,d} - 2)\,\tau(G_1)\,\tau(G_2) = \frac{4}{d}\,\tau(G_1)\,\tau(G_2).$$

*Remark (shared-endpoint pair).* If $e_1 = (u, v_1)$ and $e_2 = (u, v_2)$ share $u \in U$ (so $v_1 \ne v_2$ as $G$ is simple), then the spanning trees $T$ of $G$ with $T \cap C = \{e_1, e_2\}$ are in bijection with pairs $(T_1, T_2^+)$ where $T_1$ is a spanning tree of $G_1$ and $T_2^+$ is a spanning tree of $G_2 + u$ (joined to $v_1, v_2$) with $\deg_{T_2^+}(u) = 2$. By Theorem 1, their count is at least $(f_{2,d} - 2)\tau(G_1)\tau(G_2) = \frac{2}{d}\tau(G_1)\tau(G_2)$. Symmetrically when $e_1, e_2$ share an endpoint in $W$.

**Part (b).** Note that $f_{1,d} = 1$, $f_{2,d} = 2 + \frac{2}{d}$, $f_{3,d} = 3 + \frac{6}{d} + \frac{3}{d^2}$, and $f_{4,d} = 4 + \frac{12}{d} + \frac{12}{d^2} + \frac{4}{d^3}$.

- *$c = 1, 2$:* Every simple bipartite graph with $1$ or $2$ edges has $\max(|U|, |W|) = c$, covered by Part (a). (For $c = 2$ matching, the remarks above even give $\tau(G) \ge (2 + \frac{4}{d})\tau(G_1)\tau(G_2)$.)
- For *$c \in \{3, 4\}$* with $|U| < c$ and $|W| < c$, pick vertices $u^* \in U$ and $v^* \in W$ of maximum degrees $a := \deg_C(u^*) \ge 2$ and $b := \deg_C(v^*) \ge 2$ in $C$. Consider four families of spanning trees $T$ of $G$, normalized by $\Pi := \tau(G_1)\tau(G_2)$:
  1. $|T \cap C| = 1$: exactly $c$ (each edge of $C$ paired with any $T_1$ and $T_2$).
  2. $|T \cap C| \ge 2$ and $T \cap C \subseteq \delta_C(u^*)$: by bijection with $(T_1, T_2^+)$ where $T_2^+$ spans $G_2 + u^*$ (joined to the $a$ distinct neighbors $N_C(u^*) \subseteq V_2$, each of degree $\le d - 1$ in $G_2$) with $\deg_{T_2^+}(u^*) \ge 2$, Theorem 1 gives at least $f_{a,d} - a$.
  3. $|T \cap C| \ge 2$ and $T \cap C \subseteq \delta_C(v^*)$: symmetrically at least $f_{b,d} - b$.
  4. $|T \cap C| = 2$ with $T \cap C$ contained in neither $\delta_C(u^*)$ nor $\delta_C(v^*)$: each shared-endpoint pair contributes at least $f_{2,d} - 2 = \frac{2}{d}$, and each vertex-disjoint pair contributes at least $2(f_{2,d} - 2) = \frac{4}{d}$.

  Families 1–4 are pairwise disjoint: Families 1, 2–3, and 4 have different intersections $T \cap C$ (Family 4 pairs cannot lie inside $\delta_C(u^*)$ or $\delta_C(v^*)$, and Family 2 is disjoint from Family 3 because $C$ is simple so $|\delta_C(u^*) \cap \delta_C(v^*)| \le 1 < 2$). Let $s$ be the number of shared-endpoint pairs and $t$ the number of disjoint pairs in Family 4. Then $\tau(G)/\Pi \ge c + (f_{a,d} - a) + (f_{b,d} - b) + (s + 2t)\frac{2}{d}$.

- *$c = 3$ ($d \ge 3$):* Since $|U|, |W| \le 2$ and $C$ is simple with $3$ edges, the unique isomorphism type is the path $P_4 = \{(u_0, v_0), (u_0, v_1), (u_1, v_1)\}$, with $a = b = 2$, $s = 0$, $t = 1$ (the disjoint pair $\{(u_0, v_0), (u_1, v_1)\}$). Hence
  $$\frac{\tau(G)}{\Pi} \;\ge\; 3 + \frac{2}{d} + \frac{2}{d} + \frac{4}{d} = 3 + \frac{8}{d},$$
  and
  $$\left(3 + \frac{8}{d}\right) - f_{3,d} = \frac{2}{d} - \frac{3}{d^2} = \frac{2d - 3}{d^2} > 0 \qquad (\forall\, d \ge 2).$$

- *$c = 4$ ($d \ge 4$):* Since $|U|, |W| \le 3$, $C$ is a $4$-edge subgraph of $K_{3,3}$ with no side of size $4$. Up to isomorphism (and swapping $U, W$), there are **exactly $5$** such graphs (enumerated by degree sequences $(d_U; d_W)$ summing to $4$ with parts $\ge 1$, length $\le 3$, and $d_U^{\max} \le |W|$, $d_W^{\max} \le |U|$):
  1. $(3, 1;\, 2, 1, 1)$: $C = \{(u_0,v_0),(u_0,v_1),(u_0,v_2),(u_1,v_0)\}$. Here $a = 3, b = 2$; remaining pairs: $\{(u_0,v_1),(u_1,v_0)\}$ (disjoint), $\{(u_0,v_2),(u_1,v_0)\}$ (disjoint), so $s = 0, t = 2$.
     $$\text{LB} = 4 + \left(\frac{6}{d} + \frac{3}{d^2}\right) + \frac{2}{d} + \frac{8}{d} = 4 + \frac{16}{d} + \frac{3}{d^2}.$$
     Diff from $f_{4,d}$: $\frac{4}{d} - \frac{9}{d^2} - \frac{4}{d^3} = \frac{4d^2 - 9d - 4}{d^3} \ge \frac{24}{d^3} > 0$ for all $d \ge 4$ (at $d=4$: $64 - 36 - 4 = 24$; derivative $8d - 9 > 0$).
  2. $(2, 2;\, 2, 2)$: $C = K_{2,2} = \{(u_0,v_0),(u_0,v_1),(u_1,v_0),(u_1,v_1)\}$. Here $a = b = 2$; picking $u^* = u_0, v^* = v_0$, the $4$ remaining pairs are $\{(u_0,v_1),(u_1,v_1)\}$ (shared $v_1$), $\{(u_1,v_0),(u_1,v_1)\}$ (shared $u_1$), $\{(u_0,v_1),(u_1,v_0)\}$ (disjoint), $\{(u_0,v_0),(u_1,v_1)\}$ (disjoint), so $s = 2, t = 2$.
     $$\text{LB} = 4 + \frac{2}{d} + \frac{2}{d} + (2 + 4)\frac{2}{d} = 4 + \frac{16}{d}.$$
     Diff from $f_{4,d}$: $\frac{4}{d} - \frac{12}{d^2} - \frac{4}{d^3} = \frac{4(d^2 - 3d - 1)}{d^3} \ge \frac{12}{d^3} > 0$ for all $d \ge 4$ (at $d=4$: $16 - 12 - 1 = 3$; derivative $2d - 3 > 0$).
  3. $(2, 2;\, 2, 1, 1)$: $C = P_5 = \{(u_0,v_0),(u_0,v_1),(u_1,v_0),(u_1,v_2)\}$. Here $a = b = 2$; picking $u^* = u_0, v^* = v_0$, remaining pairs: $\{(u_1,v_0),(u_1,v_2)\}$ (shared $u_1$), plus $3$ disjoint pairs ($\{(u_0,v_0),(u_1,v_2)\}, \{(u_0,v_1),(u_1,v_0)\}, \{(u_0,v_1),(u_1,v_2)\}$), so $s = 1, t = 3$.
     $$\text{LB} = 4 + \frac{2}{d} + \frac{2}{d} + (1 + 6)\frac{2}{d} = 4 + \frac{18}{d} > 4 + \frac{16}{d} > f_{4,d}.$$
  4. $(2, 1, 1;\, 2, 1, 1)$ with shared edge $(u_0, v_0)$: $C = \{(u_0,v_0),(u_0,v_1),(u_1,v_0),(u_2,v_2)\}$ ($P_4 \sqcup K_2$). Here $a = b = 2$; picking $u^* = u_0, v^* = v_0$, all $4$ remaining pairs are disjoint, so $s = 0, t = 4$.
     $$\text{LB} = 4 + \frac{2}{d} + \frac{2}{d} + \frac{16}{d} = 4 + \frac{20}{d} > 4 + \frac{16}{d} > f_{4,d}.$$
  5. $(2, 1, 1;\, 2, 1, 1)$ without shared edge $(u_0, v_0)$: $C = \{(u_0,v_0),(u_0,v_1),(u_1,v_2),(u_2,v_2)\}$ ($P_3 \sqcup P_3$). Here $a = b = 2$; picking $u^* = u_0, v^* = v_2$, all $4$ remaining pairs are disjoint, so $s = 0, t = 4$.
     $$\text{LB} = 4 + \frac{2}{d} + \frac{2}{d} + \frac{16}{d} = 4 + \frac{20}{d} > 4 + \frac{16}{d} > f_{4,d}.$$

*(Completeness of the 5 shapes for $c = 4$:* The partitions of $4$ into $2$ or $3$ positive parts are $(3,1), (2,2), (2,1,1)$. Since $d_U^{\max} \le |W|$ and $d_W^{\max} \le |U|$, $(3,1)$ can only pair with $(2,1,1)$ [unique graph: Case 1]; $(2,2)$ can pair with $(2,2)$ [unique graph $K_{2,2}$: Case 2] or $(2,1,1)$ [unique graph $P_5$: Case 3]; $(2,1,1)$ paired with $(2,1,1)$ has its two degree-$2$ vertices either adjacent [unique graph $P_4 \sqcup K_2$: Case 4] or non-adjacent [unique graph $P_3 \sqcup P_3$: Case 5] — note if they were non-adjacent and shared a neighbor, then one part would have $\le 3$ vertices: $u_0$ connects to $\{v_0, v_1\}$, $v_2$ connects to $\{u_1, u_2\}$ — unique since $|U|=|W|=3$ forces the two neighborhoods to be disjoint!)*

This completes the proof of Theorem 2. $\square$

**Corollary 3 (Computer-Free Proof of $\beta_3 = 16^{1/3}$).**
Every connected simple graph $G$ with $\Delta(G) \le 3$ and cyclomatic number $\mu(G) = |E(G)| - |V(G)| + 1$ satisfies $\tau(G) \ge 16^{\mu(G)/3}$, with equality for $K_4$.

*Proof.*
We prove simultaneously by induction on $|V(G)|$ that for every connected simple graph $G$ with $\Delta(G) \le 3$:
- **(i)** $\tau(G) \ge 16^{\mu(G)/3}$ (with equality for $K_4$); and
- **(ii)** if $\mu(G) \ge 1$ and $\delta(G) \le 2$, then $\tau(G) \ge \frac{3}{16^{1/3}} \cdot 16^{\mu(G)/3}$.

Note first that $\frac{8}{3} > 16^{1/3}$ since $8^3 = 512 > 432 = 27 \cdot 16$, and that $\frac{3}{16^{1/3}} > 1$ since $27 > 16$.

**Base cases:** If $\mu(G) = 0$ ($G$ is a tree), then $\tau(G) = 1 = 16^0$ and (ii) is vacuous. If $\mu(G) = 1$ ($G$ is unicyclic with cycle length $\ell \ge 3$), then $\tau(G) = \ell \ge 3 = \frac{3}{16^{1/3}} \cdot 16^{1/3} > 16^{1/3}$, proving both (i) and (ii). If $G \cong K_4$, then $\mu(K_4) = 3$, $\tau(K_4) = 16 = 16^{3/3}$, and $\delta(K_4) = 3$, proving both (i) and (ii).

**Inductive step:** Assume $\mu(G) \ge 2$ and $G \not\cong K_4$. Let $C$ be a minimum edge-cut of $G$ (so $|C| \le \delta(G) \le 3$). By minimality, $G - C$ consists of exactly two connected components $G_1$ and $G_2$, both with strictly fewer vertices than $G$.

- **Case $|C| = 1$:** Then $\mu(G) = \mu(G_1) + \mu(G_2)$ and $\tau(G) = \tau(G_1)\tau(G_2)$. By (i) on $G_1$ and $G_2$, $\tau(G) \ge 16^{\mu(G)/3}$. Moreover, since $\mu(G) \ge 2$, without loss of generality $\mu(G_1) \ge 1$; the endpoint of $C$ in $G_1$ has degree $\le 3 - 1 = 2$ in $G_1$, so (ii) on $G_1$ and (i) on $G_2$ give $\tau(G) \ge \frac{3}{16^{1/3}} \cdot 16^{(\mu(G_1)+\mu(G_2))/3} = \frac{3}{16^{1/3}} \cdot 16^{\mu(G)/3}$.
- **Case $|C| = 2$:** Then $\mu(G) = \mu(G_1) + \mu(G_2) + 1$, and Theorem 2(b) gives $\tau(G) \ge f_{2,3}\,\tau(G_1)\tau(G_2) = \frac{8}{3}\,\tau(G_1)\tau(G_2)$. Since $\mu(G) \ge 2$, we have $\mu(G_1) + \mu(G_2) \ge 1$; without loss of generality $\mu(G_1) \ge 1$. At least one endpoint of $C$ in $G_1$ loses $\ge 1$ incident edge, so $\delta(G_1) \le 2$. Applying (ii) to $G_1$ and (i) to $G_2$ yields
  $$\tau(G) \;\ge\; \frac{8}{3} \cdot \frac{3}{16^{1/3}} \cdot 16^{(\mu(G_1)+\mu(G_2))/3} \;=\; \frac{8}{3 \cdot 16^{1/3}} \cdot \frac{3}{16^{1/3}} \cdot 16^{\mu(G)/3} \;>\; \frac{3}{16^{1/3}} \cdot 16^{\mu(G)/3} \;>\; 16^{\mu(G)/3},$$
  proving both (ii) and (i).
- **Case $|C| = 3$:** Then $3 = |C| \le \delta(G) \le \Delta(G) \le 3$, so $G$ is $3$-regular (hence (ii) is vacuous) and $3$-edge-connected. Pick any vertex $x \in V(G)$ and set $G_1 := \{x\}$, $G_2 := G - x$. Since $G$ is $3$-edge-connected, $G_2$ is connected, has $|V(G_2)| = |V(G)| - 1$, $\mu(G_2) = \mu(G) - 2$, and three vertices of degree $2$ (the neighbors of $x$), so $\delta(G_2) \le 2$. Since $G$ is simple, $3$-regular, and $G \not\cong K_4$, we have $|V(G)| \ge 6$, so $\mu(G) = \frac{|V(G)|}{2} + 1 \ge 4$ and $\mu(G_2) \ge 2$. Applying Theorem 1 (with $c = d = 3$, $U = N_G(x)$) and (ii) to $G_2$ gives
  $$\tau(G) \;\ge\; f_{3,3}\,\tau(G_2) \;\ge\; \frac{16}{3} \cdot \frac{3}{16^{1/3}} \cdot 16^{(\mu(G)-2)/3} \;=\; 16^{2/3} \cdot 16^{(\mu(G)-2)/3} \;=\; 16^{\mu(G)/3}. \qquad\square$$

---

## 3. Verification Summary

`verify.py` (strictly zero-float, zero-`numpy`, using exact `int` / `fractions.Fraction` / Bareiss integer determinants under `.venv/bin/python -B -W error -u`) independently verifies:
1. Exact Lemma 1 identity $\tau(G')/\tau(G) = c \cdot \det(M + I_c) / (c \cdot \det(M^{(u_1)}))$ and Theorem 1 bound $\tau(G')/\tau(G) \ge c ((d+1)/d)^{c-1}$ across:
   - exact $K_d$ equality for all $1 \le c \le d \le 8$;
   - exact non-$K_d$ equality graphs ($H \cong K_c$, $d - c$ common neighbors in $R$ with arbitrary edges in $R$) for $(c, d) = (2, 4), (3, 5), (4, 6)$;
   - all non-isomorphic connected graphs on $n \le 6$ vertices for all $c$-subsets $U$ and $d = 1 + \max_{u \in U} \deg_G(u)$;
   - multigraphs with parallel edges between $U$ and $R$ (confirming Lemma 1 & Theorem 1 hold verbatim).
2. Exact Theorem 2(b) verification: exhaustive enumeration of all non-isomorphic simple bipartite cuts with $c \in \{1, 2, 3, 4\}$ edges and $|U|, |W| < c$ (confirming exact counts $0, 0, 1, 5$), exact symbolic polynomial positivity of $\mathrm{LB} - f_{c,d}$ for all $d \ge c$, and direct Bareiss-determinant verification on concrete graphs with $c = 3, 4$ cuts.
3. Exact Corollary 3 verification: exhaustive check of $\tau(G) \ge 16^{\mu(G)/3}$ and the Claim $\tau(H) \ge \frac{3}{16^{1/3}} 16^{\mu(H)/3}$ (in exact integer cubes: $16\,\tau(H)^3 \ge 27 \cdot 16^{\mu(H)}$) on all connected graphs on $n \le 6$ vertices with $\Delta \le 3$, plus Petersen ($n = 10, \mu = 6, \tau = 2000$), cube ($n = 8, \mu = 5, \tau = 384$), and $K_{3,3}$ ($n = 6, \mu = 4, \tau = 81$).

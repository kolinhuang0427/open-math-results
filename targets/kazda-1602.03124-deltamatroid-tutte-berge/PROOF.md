# Generalized Tutte–Berge Min-Max Theorem for Edge-CSPs with Even $\Delta$-Matroid Constraints

## Target Open Problem and Exact Primary-Source Citation

**Primary Source:** Alexandr Kazda, Vladimir Kolmogorov, and Michal Rolínek, *"Even Delta-Matroids and the Complexity of Planar Boolean CSPs"*, `arXiv:1602.03124` (`acm-revised-submission2.tex`, Section 1, lines 299–310); conference version in *Proceedings of the 28th Annual ACM–SIAM Symposium on Discrete Algorithms (SODA 2017)*, pp. 307–326 (`doi:10.1137/1.9781611974782.20`); journal version in *ACM Transactions on Algorithms* **15**(2), Article 22, pp. 22:1–22:33 (online Dec. 2018 / print Apr. 2019, `doi:10.1145/3230649`).

**Verbatim Open Problem (`arXiv:1602.03124`, `acm-revised-submission2.tex`, Section 1, L299–310):**

> One notable problem that our paper leaves open is how to generalize the Tutte-Berge formula \cite{tutte-matchings,berge-graph-theory}. By this formula, the size of a maximum matching in a graph $G$ is $1/2 \cdot \min_{U\subset V(G)}(|V(G)|+|U|-\mathrm{odd}(G-U))$ where $\mathrm{odd}(G-U)$ counts the number of odd components of the graph we obtain from $G$ by removing all vertices in $U$. Since edge CSPs generalize graph matchings, it would be satisfying to obtain a similar formula for, say, the minimal number of inconsistent variables in a solution of an edge CSP with even $\Delta$-matroid constraints. However, we believe that obtaining such a formula will require expanding our toolbox (particularly when it comes to situations involving several blossoms at once), so we leave generalization of Tutte-Berge formula to even $\Delta$-matroids as an open problem.

---

## Preliminaries and Notation

We follow the exact definitions of Kazda–Kolmogorov–Rolínek (KKR, Sections 2 and 4.1).

1. **Even $\Delta$-matroids.** For a finite ground set $E$ and tuples $\alpha, \beta \in \{0, 1\}^E$, we identify $\alpha$ interchangeably with its support $\{e \in E : \alpha(e) = 1\} \subseteq E$; let $\alpha \triangle \beta := \{e \in E : \alpha(e) \neq \beta(e)\}$, and for $S \subseteq E$ let $\alpha \oplus S$ flip $\alpha$ on all coordinates in $S$ (writing $\alpha \oplus u \oplus v$ for $\alpha \oplus \{u, v\}$). A nonempty relation $R \subseteq \{0, 1\}^E$ is an **even $\Delta$-matroid** if:
   - *(Constant parity)* $|\alpha| \equiv |\beta| \pmod 2$ for all $\alpha, \beta \in R$, and
   - *(Symmetric exchange)* for all $\alpha, \beta \in R$ and every $v \in \alpha \triangle \beta$, there exists $u \in (\alpha \triangle \beta) \setminus \{v\}$ such that $\alpha \oplus u \oplus v \in R$.

2. **Edge-CSP instances.** An **Edge-CSP instance** with even $\Delta$-matroid constraints is a pair $I = (V, \mathcal{C})$, where $V$ is a finite set of Boolean variables and $\mathcal{C}$ is a finite set of constraints. Each constraint $C \in \mathcal{C}$ is a pair $(\sigma(C), R_C)$ with scope $\sigma(C) \subseteq V$ and an even $\Delta$-matroid relation $R_C \subseteq \{0, 1\}^{\sigma(C)}$. Every variable $v \in V$ appears in the scope of **exactly two distinct** constraints $A_v, B_v \in \mathcal{C}$ (and at most once in any single scope). Two distinct variables may share the same pair of constraints (parallel variables are allowed). The bipartite **constraint graph** is $G_I = (V \cup \mathcal{C}, \mathcal{E})$, where $\mathcal{E} := \{ (v, C) : C \in \mathcal{C},\, v \in \sigma(C) \}$ is the set of half-edges; thus $|\mathcal{E}| = 2|V|$. The explicit input size is $|I| := |V| + |\mathcal{C}| + \sum_{C \in \mathcal{C}} |R_C| \cdot |\sigma(C)|$.

3. **Edge labelings and minimum defect.** An **edge labeling** of $I$ is a map $f : \mathcal{E} \to \{0, 1\}$. For $C \in \mathcal{C}$, $f(C) \in \{0, 1\}^{\sigma(C)}$ denotes the restriction $f(C)(v) := f(v, C)$ for $v \in \sigma(C)$. The labeling $f$ is **valid** if $f(C) \in R_C$ for all $C \in \mathcal{C}$. A variable $v \in V$ is **inconsistent** in $f$ if $f(v, A_v) \neq f(v, B_v)$, and **consistent** otherwise. Write $\mathrm{inc}_v(f) := \mathbf{1}[f(v, A_v) \neq f(v, B_v)]$, $\mathrm{inc}_S(f) := \sum_{v \in S} \mathrm{inc}_v(f)$ for $S \subseteq V$, and $\mathrm{inc}(f) := \mathrm{inc}_V(f)$. The **minimum defect** of $I$ is
   $$\mathrm{def}(I) := \min_{f \text{ valid}} \mathrm{inc}(f).$$

---

## 1. Main Theorem: The Generalized Tutte–Berge Min-Max Formula

### Definition 1 (Tutte–Berge Dual Certificate)
Let $I = (V, \mathcal{C})$ be an Edge-CSP instance with even $\Delta$-matroid constraints. A **Tutte–Berge dual certificate** for $I$ is a triple $(y, \mathcal{S}, p)$ consisting of:
1. A **balanced signed potential** $y : \mathcal{E} \to \{-1, 0, +1\}$ such that
   $$y(v, A_v) + y(v, B_v) = 0 \qquad \forall v \in V.$$
2. A finite family of **pairwise disjoint variable subsets** $\mathcal{S} = \{S_1, \dots, S_q\}$ ($q \ge 0$, $S_j \subseteq V$) such that
   $$y(v, A_v) = y(v, B_v) = 0 \qquad \forall v \in \bigcup_{j=1}^q S_j.$$
3. **Odd-sum target parities** $p_{C, j} \in \{0, 1\}$ (for $C \in \mathcal{C}$ and $j \in \{1, \dots, q\}$) such that:
   - *(Support)* $p_{C, j} = 0$ whenever $S_j \cap \sigma(C) = \emptyset$, and
   - *(Odd parity sum)* $\sum_{C \in \mathcal{C}} p_{C, j} \equiv 1 \pmod 2$ for every $j \in \{1, \dots, q\}$.

For each constraint $C \in \mathcal{C}$ and each tuple $\alpha \in R_C$, define the **local constraint dual score**
$$\Phi_C(\alpha; y, \mathcal{S}, p) := -\sum_{v \in \sigma(C)} y(v, C)\,\alpha(v) - \sum_{j=1}^q \mathbf{1}\!\left[\sum_{v \in S_j \cap \sigma(C)} \alpha(v) \not\equiv p_{C, j} \pmod 2\right],$$
and define the **dual value** of $(y, \mathcal{S}, p)$ by
$$\mathrm{val}(y, \mathcal{S}, p) := q + \sum_{C \in \mathcal{C}} \min_{\alpha \in R_C} \Phi_C(\alpha; y, \mathcal{S}, p).$$

*(Note: By the support condition, if $S_j \cap \sigma(C) = \emptyset$, then $\sum_{v \in S_j \cap \sigma(C)} \alpha(v) = 0 = p_{C, j}$, so the $j$-th indicator in $\Phi_C(\alpha)$ is identically $0$. Also $S_j = \emptyset$ is impossible because the support condition would force $p_{C, j} = 0$ for all $C$, contradicting $\sum_C p_{C, j} \equiv 1 \pmod 2$; hence $q \le |V|$.)*

### Theorem 1 (Generalized Tutte–Berge Min-Max Theorem for Even $\Delta$-Matroids)
For every Edge-CSP instance $I = (V, \mathcal{C})$ with even $\Delta$-matroid constraints (including non-matching-realizable and non-linear even $\Delta$-matroids),
$$\mathrm{def}(I) = \max_{(y, \mathcal{S}, p)} \mathrm{val}(y, \mathcal{S}, p),$$
where the maximum ranges over all Tutte–Berge dual certificates $(y, \mathcal{S}, p)$ for $I$.

Moreover:
1. *(Compact, locally checkable certificate)* Every Tutte–Berge dual certificate $(y, \mathcal{S}, p)$ has sparse representation size $O(|V|)$, and its feasibility and exact value $\mathrm{val}(y, \mathcal{S}, p)$ are verifiable in $O(|I|)$ time purely locally (evaluating each constraint $C \in \mathcal{C}$ independently).
2. *(Polynomial-time constructibility)* Given $I$ with constraint relations listed explicitly (the KKR input model), an optimal valid labeling $f$ and an optimal dual certificate $(y, \mathcal{S}, p)$ achieving $\mathrm{val}(y, \mathcal{S}, p) = \mathrm{def}(I)$ can be computed in time polynomial in $|I|$.
3. *(Exact generalization of Tutte–Berge)* When $I = I_G$ is the graph-matching Edge-CSP of a simple graph $G = (W, E)$ without isolated vertices (KKR Example 1), the dual certificates $(y, \mathcal{S}, p)$ correspond directly to Tutte–Berge barriers $U \subseteq W$ (Theorem 3 below), recovering $|W| - 2\nu(G) = \max_{U \subseteq W}(\mathrm{odd}(G - U) - |U|)$ as an immediate corollary.

### Structural Remark: Multiple Interacting and Nested Blossoms
In classical graph matching, a vertex constraint $M_d = \{e_1, \dots, e_d\}$ can participate in at most one odd component of $G - U$. For general even $\Delta$-matroids, a **single constraint** $C \in \mathcal{C}$ can simultaneously participate in arbitrarily many pairwise disjoint blossoms—for example, $C_0$ with relation $M_2 \times M_2$ coupled to two disjoint triangles (Section 6 below), where $q = 2$ and both $S_1, S_2$ intersect $\sigma(C_0)$. In Theorem 1, shifting the parity certificates from *vertex/constraint partitions* to **pairwise disjoint variable subsets** $\mathcal{S} = \{S_1, \dots, S_q\}$ with additive local parity-violation indicators in $\Phi_C$ handles arbitrarily many blossoms intersecting the same constraint simultaneously, while arbitrarily deep hierarchies of *nested* blossoms flatten by merging into pairwise disjoint sets in $\mathcal{S}$.

---

## 2. Weak Duality and Exact Complementary Slackness

### Proposition 2 (Weak Duality and Slack Decomposition)
Let $I = (V, \mathcal{C})$ be an Edge-CSP instance, let $g : \mathcal{E} \to \{0, 1\}$ be any valid edge labeling of $I$, and let $(y, \mathcal{S}, p)$ be any Tutte–Berge dual certificate for $I$ with $\mathcal{S} = \{S_1, \dots, S_q\}$ and $U_{\mathcal{S}} := \bigcup_{j=1}^q S_j$. Define:
- For each $v \in V \setminus U_{\mathcal{S}}$,
  $$\delta_v(g) := \mathrm{inc}_v(g) + y(v, A_v)\,g(v, A_v) + y(v, B_v)\,g(v, B_v).$$
- For each $j \in \{1, \dots, q\}$,
  $$\gamma_j(g) := \mathrm{inc}_{S_j}(g) + \sum_{C \in \mathcal{C}} \mathbf{1}\!\left[\sum_{v \in S_j \cap \sigma(C)} g(v, C) \not\equiv p_{C, j} \pmod 2\right] - 1.$$
- For each $C \in \mathcal{C}$,
  $$\eta_C(g) := \Phi_C(g(C); y, \mathcal{S}, p) - \min_{\alpha \in R_C} \Phi_C(\alpha; y, \mathcal{S}, p).$$

Then $\delta_v(g) \ge 0$ for all $v \in V \setminus U_{\mathcal{S}}$, $\gamma_j(g) \ge 0$ for all $j \in [q]$, $\eta_C(g) \ge 0$ for all $C \in \mathcal{C}$, and
$$\mathrm{inc}(g) - \mathrm{val}(y, \mathcal{S}, p) = \sum_{v \in V \setminus U_{\mathcal{S}}} \delta_v(g) + \sum_{j=1}^q \gamma_j(g) + \sum_{C \in \mathcal{C}} \eta_C(g) \ge 0.$$
In particular, $\mathrm{def}(I) \ge \mathrm{val}(y, \mathcal{S}, p)$, and equality $\mathrm{inc}(g) = \mathrm{val}(y, \mathcal{S}, p)$ holds **if and only if** all three **Complementary Slackness** conditions hold:
- **(CS-1)** $\delta_v(g) = 0$ for every $v \in V \setminus U_{\mathcal{S}}$ (in particular, if $v$ is inconsistent in $g$, then $y(v, A_v) g(v, A_v) + y(v, B_v) g(v, B_v) = -1$).
- **(CS-2)** $\gamma_j(g) = 0$ for every $j \in [q]$; that is, for each $j$, either:
  - **(CS-2a)** $\mathrm{inc}_{S_j}(g) = 1$ and $g(C)$ satisfies $\sum_{v \in S_j \cap \sigma(C)} g(v, C) \equiv p_{C, j} \pmod 2$ at **every** $C \in \mathcal{C}$, or
  - **(CS-2b)** $\mathrm{inc}_{S_j}(g) = 0$ and **exactly one** constraint $C \in \mathcal{C}$ violates $\sum_{v \in S_j \cap \sigma(C)} g(v, C) \equiv p_{C, j} \pmod 2$.
- **(CS-3)** $\Phi_C(g(C); y, \mathcal{S}, p) = \min_{\alpha \in R_C} \Phi_C(\alpha; y, \mathcal{S}, p)$ for every $C \in \mathcal{C}$.

### Proof
1. **Nonnegativity of $\delta_v(g)$:** For $v \in V \setminus U_{\mathcal{S}}$, we have $y(v, A_v) + y(v, B_v) = 0$ and $y(v, \cdot) \in \{-1, 0, +1\}$. If $g(v, A_v) = g(v, B_v)$, then $\mathrm{inc}_v(g) = 0$ and $y(v, A_v) g(v, A_v) + y(v, B_v) g(v, B_v) = (y(v, A_v) + y(v, B_v)) g(v, A_v) = 0$, so $\delta_v(g) = 0$. If $g(v, A_v) \neq g(v, B_v)$, then $\mathrm{inc}_v(g) = 1$, while one of $g(v, A_v), g(v, B_v)$ is $1$ and the other is $0$, so $y(v, A_v) g(v, A_v) + y(v, B_v) g(v, B_v) \in \{-1, 0, +1\}$, giving $\delta_v(g) \in \{0, 1, 2\} \ge 0$.
2. **Nonnegativity of $\gamma_j(g)$:** Every variable $v \in S_j$ appears in exactly two constraints $A_v, B_v \in \mathcal{C}$, so
   $$\sum_{C \in \mathcal{C}} \sum_{v \in S_j \cap \sigma(C)} g(v, C) = \sum_{v \in S_j} \bigl(g(v, A_v) + g(v, B_v)\bigr) \equiv \sum_{v \in S_j} \mathrm{inc}_v(g) = \mathrm{inc}_{S_j}(g) \pmod 2.$$
   Meanwhile $\sum_{C \in \mathcal{C}} p_{C, j} \equiv 1 \pmod 2$. Therefore, if $\mathrm{inc}_{S_j}(g) = 0$, the two sums differ modulo $2$, so at least one constraint $C \in \mathcal{C}$ must satisfy $\sum_{v \in S_j \cap \sigma(C)} g(v, C) \not\equiv p_{C, j} \pmod 2$. In both cases ($\mathrm{inc}_{S_j}(g) \ge 1$ or $\mathrm{inc}_{S_j}(g) = 0$), the sum of the two nonnegative integers is at least $1$, so $\gamma_j(g) \ge 0$.
3. **Nonnegativity of $\eta_C(g)$:** Immediate since $g$ is valid ($g(C) \in R_C$).
4. **Exact algebraic identity:** Because $S_1, \dots, S_q$ are pairwise disjoint, $\sum_{v \in V \setminus U_{\mathcal{S}}} \mathrm{inc}_v(g) + \sum_{j=1}^q \mathrm{inc}_{S_j}(g) = \mathrm{inc}(g)$. Because $y(v, A_v) = y(v, B_v) = 0$ for all $v \in U_{\mathcal{S}}$,
   $$\sum_{v \in V \setminus U_{\mathcal{S}}} \bigl(y(v, A_v) g(v, A_v) + y(v, B_v) g(v, B_v)\bigr) = \sum_{C \in \mathcal{C}} \sum_{v \in \sigma(C)} y(v, C) g(v, C).$$
   Summing $\delta_v(g)$, $\gamma_j(g)$, and $\eta_C(g)$, the linear terms $\pm \sum_{C} \sum_{v \in \sigma(C)} y(v, C) g(v, C)$ cancel identically, the indicator terms $\pm \sum_{j=1}^q \sum_{C \in \mathcal{C}} \mathbf{1}[\sum_{v \in S_j \cap \sigma(C)} g(v, C) \not\equiv p_{C, j}]$ cancel identically, and what remains is
   $$\mathrm{inc}(g) - q - \sum_{C \in \mathcal{C}} \min_{\alpha \in R_C} \Phi_C(\alpha; y, \mathcal{S}, p) = \mathrm{inc}(g) - \mathrm{val}(y, \mathcal{S}, p).$$
   Since every summand is nonnegative, $\mathrm{inc}(g) \ge \mathrm{val}(y, \mathcal{S}, p)$ with equality iff every summand is $0$. $\square$

---

## 3. Exact Recovery of the Classical Tutte–Berge Formula

Let $G = (W, E)$ be a simple graph with no isolated vertices, and let $\nu(G)$ be the maximum cardinality of a matching in $G$. As in KKR Example 1 (`ex:instance`), define the Edge-CSP $I_G = (E, \{C_w : w \in W\})$ whose variables are the edges $e \in E$ and whose constraint $C_w$ at each vertex $w \in W$ has scope $\sigma(C_w) = \delta_G(w)$ (the edges incident to $w$, nonempty of degree $d_w \ge 1$) and perfect-matching relation $R_{C_w} = M_{d_w} := \{ \alpha \in \{0, 1\}^{\delta_G(w)} : \sum_{e \ni w} \alpha(e) = 1 \}$ (an even $\Delta$-matroid).

### Theorem 3 (Exact Bidirectional Equivalence with Classical Tutte–Berge)
For every simple graph $G = (W, E)$ without isolated vertices:
1. $\mathrm{def}(I_G) = |W| - 2\nu(G)$.
2. *(Classical $\implies$ Generalized)* For every $U \subseteq W$, there is a Tutte–Berge dual certificate $(y, \mathcal{S}, p)$ on $I_G$ with $\mathrm{val}(y, \mathcal{S}, p) \ge \mathrm{odd}(G - U) - |U|$.
3. *(Generalized $\implies$ Classical)* For every Tutte–Berge dual certificate $(y, \mathcal{S}, p)$ on $I_G$, there is an explicit subset $U \subseteq W$ with $\mathrm{odd}(G - U) - |U| \ge \mathrm{val}(y, \mathcal{S}, p)$.

Consequently, $\max_{(y, \mathcal{S}, p)} \mathrm{val}(y, \mathcal{S}, p) = \max_{U \subseteq W} (\mathrm{odd}(G - U) - |U|)$, and the classical Tutte–Berge formula $|W| - 2\nu(G) = \max_{U \subseteq W} (\mathrm{odd}(G - U) - |U|)$ follows immediately from Theorem 1.

*(Isolated vertices of an arbitrary graph $G$ contribute $+1$ to both $|W| - 2\nu(G)$ and $\mathrm{odd}(G - U)$ for optimal $U$, reducing any graph immediately to its non-isolated part.)*

### Proof
**Part 1 ($\mathrm{def}(I_G) = |W| - 2\nu(G)$).**
Given any valid edge labeling $f$ of $I_G$, let $M_f := \{ e = \{u, w\} \in E : f(e, u) = f(e, w) = 1 \}$. Since each vertex $w \in W$ has $\sum_{e \ni w} f(e, w) = 1$, $M_f$ is a matching in $G$. Counting all $1$-labeled half-edges across all $w \in W$ yields $|W| = 2|M_f| + \mathrm{inc}(f)$, so $\mathrm{inc}(f) = |W| - 2|M_f| \ge |W| - 2\nu(G)$. Conversely, given a maximum matching $M$ of size $\nu(G)$, set $f(e, u) = f(e, w) = 1$ for $e = \{u, w\} \in M$; for each of the $|W| - 2\nu(G)$ unmatched vertices $w$, choose an arbitrary incident edge $e_w$ (which exists since $d_w \ge 1$) and set $f(e_w, w) = 1$, setting all remaining half-edges to $0$. Because $M$ is maximum, no edge joins two unmatched vertices, so every $e_w$ has its other endpoint matched and therefore labeled $0$ there. Hence the inconsistent edges are precisely the $|W| - 2\nu(G)$ distinct edges $e_w$, proving $\mathrm{def}(I_G) = |W| - 2\nu(G)$.

**Part 2 (Barrier $U \implies$ Dual Certificate).**
Fix any $U \subseteq W$. Let $B_1, \dots, B_q$ be the odd components of $G - U$ with $|B_j| \ge 3$, and let $B'_1, \dots, B'_s$ be the singleton odd components ($\{w\}$) of $G - U$; then $\mathrm{odd}(G - U) = q + s$. Set:
- $S_j := E(B_j)$ (edges with both endpoints in $B_j$) for $j \in [q]$ (pairwise disjoint subsets of $E$);
- for $e = \{u, w\} \in E$: $y(e, u) := +1, y(e, w) := -1$ if $u \in U$ and $w \notin U$, and $y(e, u) = y(e, w) = 0$ otherwise (so $y = 0$ on every $E(B_j)$ and $y$ is balanced);
- $p_{w, j} := 1$ if $w \in B_j$ and $0$ otherwise. Since each $B_j$ is connected with $|B_j| \ge 3$, every $w \in B_j$ is incident to at least one edge in $E(B_j)$ (support holds), and $\sum_{w \in W} p_{w, j} = |B_j| \equiv 1 \pmod 2$.

Evaluating $\Phi_{C_w}$ on each unit vector $\alpha = \mathbf{1}_e$ ($e \ni w$):
- If $w \in U$: $y(e, w) \in \{0, +1\}$ and $p_{w, j} = 0$ for all $j$, so $\Phi_{C_w}(\mathbf{1}_e) = -y(e, w) \ge -1$.
- If $w \in B'_i$ (singleton): every edge $e \ni w$ goes to $U$, so $y(e, w) = -1$ and $p_{w, j} = 0$, giving $\Phi_{C_w}(\mathbf{1}_e) = +1$.
- If $w \in B_j$: every $e \ni w$ either lies in $E(B_j)$ ($y = 0$, parity matches $p_{w, j} = 1$, $\Phi = 0$) or goes to $U$ ($y = -1$, parity violates $p_{w, j} = 1$, $\Phi = +1 - 1 = 0$), so $\min \Phi_{C_w} = 0$.
- If $w$ lies in an even component of $G - U$: $y(e, w) \in \{-1, 0\}$ and $p_{w, j} = 0$, so $\min \Phi_{C_w} \ge 0$.

Therefore $\mathrm{val}(y, \mathcal{S}, p) \ge q + s - |U| = \mathrm{odd}(G - U) - |U|$.

**Part 3 (Any Dual Certificate $\implies$ Barrier $U$).**
Let $(y, \mathcal{S}, p)$ be any Tutte–Berge dual certificate on $I_G$ with $\mathcal{S} = \{S_1, \dots, S_q\}$. For each $w \in W$, let $c_w := \sum_{j=1}^q p_{w, j}$. For any edge $e \ni w$ (representing the tuple $\mathbf{1}_e \in M_{d_w}$):
- If $e \notin \bigcup_{j=1}^q S_j$: the indicator for $j$ fires iff $p_{w, j} = 1$, so $\Phi_{C_w}(\mathbf{1}_e) + c_w = -y(e, w) \in \{-1, 0, +1\}$.
- If $e \in S_{j_0}$ (unique $j_0$): $y(e, w) = 0$, the indicator for $j_0$ is $1 - p_{w, j_0}$, and for $j \neq j_0$ it is $p_{w, j}$, so
  $$\Phi_{C_w}(\mathbf{1}_e) + c_w = 2 p_{w, j_0} - 1 \in \{-1, +1\}.$$

Since $d_w \ge 1$, $\mu_w := \min_{e \ni w} (\Phi_{C_w}(\mathbf{1}_e) + c_w) \in \{-1, 0, +1\}$. Partition $W = U \sqcup W_0 \sqcup W_1$, where $U := \{w : \mu_w = -1\}$, $W_0 := \{w : \mu_w = 0\}$, and $W_1 := \{w : \mu_w = +1\}$. Let $P_j := \{ w \in W : p_{w, j} = 1 \}$ for $j \in [q]$ (so $|P_j|$ is odd, hence $|P_j| \ge 1$). Then $\sum_{w \in W} c_w = \sum_{j=1}^q |P_j|$, and
$$\mathrm{val}(y, \mathcal{S}, p) = q + \sum_{w \in W} (\mu_w - c_w) = -|U| + |W_1| - \sum_{j=1}^q (|P_j| - 1).$$

Observe a key edge property: if $e = \{w, u\} \in E$ has $w \in W_1$ and $u \in W \setminus U$, then $\Phi_{C_w}(\mathbf{1}_e) + c_w = +1$ and $\Phi_{C_u}(\mathbf{1}_e) + c_u \ge 0$. Could $e \notin \bigcup S_j$? If so, $-y(e, w) = +1 \implies y(e, w) = -1 \implies y(e, u) = +1 \implies \Phi_{C_u}(\mathbf{1}_e) + c_u = -1$, contradicting $u \notin U$. Therefore $e \in S_j$ for some unique $j \in [q]$, and $\Phi_{C_w}(\mathbf{1}_e) + c_w = +1$ together with $\Phi_{C_u}(\mathbf{1}_e) + c_u \neq -1$ forces $p_{w, j} = p_{u, j} = 1$, i.e., $w, u \in P_j$.

Now consider the bipartite graph $\mathcal{B}$ on vertex set $W_1 \sqcup [q]$ with an edge $(w, j)$ iff $w \in W_1 \cap P_j$. Let $K_1, \dots, K_r$ be the connected components of $\mathcal{B}$ meeting $W_1$, with $V_i := K_i \cap W_1 \neq \emptyset$, $J_i := K_i \cap [q]$, and edge set $E_i$, and let $J_{\mathrm{rem}} := [q] \setminus \bigcup_{i=1}^r J_i$. Since every $j \in J_{\mathrm{rem}}$ has $|P_j| - 1 \ge 0$, we have
$$\mathrm{val}(y, \mathcal{S}, p) = -|U| + \sum_{i=1}^r \left(|V_i| - \sum_{j \in J_i} (|P_j| - 1)\right) - \sum_{j \in J_{\mathrm{rem}}} (|P_j| - 1).$$
Fix any component $K_i$:
- Because $K_i$ is connected, $|E_i| \ge |V_i| + |J_i| - 1$, and $|E_i| = \sum_{j \in J_i} |P_j \cap W_1| \le \sum_{j \in J_i} |P_j|$. Therefore
  $$|V_i| - \sum_{j \in J_i} (|P_j| - 1) \le |V_i| + |J_i| - |E_i| \le 1.$$
- Moreover, equality $= 1$ can hold **only if** $P_j \subseteq W_1$ for every $j \in J_i$ (so $|P_j| = |P_j \cap W_1|$) AND $|V_i| = 1 + \sum_{j \in J_i} (|P_j| - 1)$. In this case:
  1. Since every $|P_j|$ is odd, $|P_j| - 1$ is even, so $|V_i|$ is **odd**.
  2. For any $w \in V_i$ and any neighbor $u$ of $w$ in $G - U$, the edge property above gives a $j \in [q]$ with $w, u \in P_j$. Since $w \in V_i \cap P_j$, we have $(w, j) \in E(\mathcal{B})$, hence $j \in J_i$; since $P_j \subseteq W_1$, we then have $u \in P_j \cap W_1$, hence $(u, j) \in E(\mathcal{B})$, so $u \in V_i$. (When $J_i = \emptyset$, $V_i = \{w\}$ has $c_w = 0$, so $w$ has no neighbor in $G - U$ at all.)
  3. Thus $V_i$ has no edges to $(W \setminus U) \setminus V_i$ in $G - U$, meaning $V_i$ is a union of connected components of $G - U$. Because $|V_i|$ is odd, $V_i$ contains at least one odd component of $G - U$.

Because $V_1, \dots, V_r$ are pairwise disjoint, each $K_i$ contributing $+1$ accounts for a distinct odd component of $G - U$, while every other $K_i$ contributes $\le 0$ and every $j \in J_{\mathrm{rem}}$ contributes $\le 0$. Summing gives $\mathrm{val}(y, \mathcal{S}, p) \le \mathrm{odd}(G - U) - |U|$. $\square$

---

## 4. Four Self-Contained Structural Lemmas on Even $\Delta$-Matroids

We first note two elementary closure properties of even $\Delta$-matroids $R \subseteq 2^E$:
- **Twisting:** For any $T \subseteq E$, $R \triangle T := \{ F \triangle T : F \in R \}$ is an even $\Delta$-matroid (since $(F \triangle T) \triangle (G \triangle T) = F \triangle G$ and $|F \triangle T| \equiv |F| + |T| \pmod 2$).
- **Restriction (deletion):** For any $X \subseteq E$, if $R_X := \{ F \in R : F \subseteq X \}$ is nonempty, then $R_X$ is an even $\Delta$-matroid on $X$ (for $F, G \in R_X$, $F \triangle G \subseteq X$, so $F \triangle \{e, f\} \subseteq X$).

### Lemma 4 (2-Flip Optimality for $\{-1, 0, +1\}$ Linear Weights)
Let $R \subseteq 2^E$ be an even $\Delta$-matroid with $\emptyset \in R$, and let $w : E \to \{-1, 0, +1\}$. If $w_u + w_v \le 0$ for every $2$-element set $\{u, v\} \in R$, then $\sum_{x \in X} w_x \le 0$ for every $X \in R$.

### Proof
Suppose for contradiction that $\{ X \in R : \sum_{x \in X} w_x \ge 1 \}$ is nonempty, and choose $X \in R$ with $w(X) := \sum_{x \in X} w_x \ge 1$ of minimum cardinality $|X|$. For every $x \in X = X \triangle \emptyset$, symmetric exchange on $X$ and $\emptyset$ in $R$ yields $f \in X \setminus \{x\}$ with $X \setminus \{x, f\} \in R$. By minimality of $|X|$, $w(X \setminus \{x, f\}) \le 0$, so
$$w_x + w_f = w(X) - w(X \setminus \{x, f\}) \ge 1.$$
Since $w_f \le 1$, we cannot have $w_x = -1$ (which would force $w_x + w_f \le 0$). Thus $w_x \ge 0$ for every $x \in X$. Because $w(X) \ge 1$, there exists $u \in X$ with $w_u = +1$. Applying symmetric exchange on $\emptyset$ and $X$ at $u \in \emptyset \triangle X$ produces $v \in X \setminus \{u\}$ such that $\{u, v\} \in R$. Since $v \in X$, we have $w_v \ge 0$, whence $w_u + w_v \ge 1 > 0$, contradicting the hypothesis. $\square$

---

### Lemma 5 (Even-Parity Projection / Composition with $\mathrm{EVEN}(M)$)
Let $R \subseteq 2^{U \sqcup M}$ be an even $\Delta$-matroid on a disjoint union $U \sqcup M$. If
$$R_0 := \{ A \subseteq U : \exists T \subseteq M \text{ with } |T| \text{ even and } A \cup T \in R \}$$
is nonempty, then $R_0$ is an even $\Delta$-matroid on $U$.

### Proof
1. **Constant parity:** For any $A \in R_0$ witnessed by $T \subseteq M$ of even size with $A \cup T \in R$, we have $|A| \equiv |A| + |T| = |A \cup T| \pmod 2$, which is constant since $R$ is even.
2. **Symmetric exchange:** Let $A_1, A_2 \in R_0$ and $e \in A_1 \triangle A_2$. Pick witnesses $T_1, T_2 \subseteq M$ of even cardinality with $F_1 := A_1 \cup T_1 \in R$ and $F_2 := A_2 \cup T_2 \in R$. Since $e \in A_1 \triangle A_2 \subseteq F_1 \triangle F_2$, symmetric exchange in $R$ yields $f_1 \in (F_1 \triangle F_2) \setminus \{e\}$ such that $F_1 \triangle \{e, f_1\} \in R$.
   - If $f_1 \in A_1 \triangle A_2$, then $F_1 \triangle \{e, f_1\} = (A_1 \triangle \{e, f_1\}) \cup T_1 \in R$ with $|T_1|$ even, so $A_1 \triangle \{e, f_1\} \in R_0$ and we are done.
   - Otherwise $f_1 \in T_1 \triangle T_2$. Define $T^{(0)} := T_1 \triangle \{f_1\}$ and $F^{(0)} := F_1 \triangle \{e, f_1\} = (A_1 \triangle \{e\}) \cup T^{(0)} \in R$. Notice that $|T^{(0)}|$ is odd, $|T_2|$ is even, and
     $$F^{(0)} \triangle F_2 = \bigl((A_1 \triangle A_2) \setminus \{e\}\bigr) \sqcup \bigl(T^{(0)} \triangle T_2\bigr).$$
   Repeat for $k = 0, 1, \dots$ while maintaining $F^{(k)} = (A_1 \triangle \{e\}) \cup T^{(k)} \in R$ with $|T^{(k)}|$ odd:
   - Because $|T^{(k)}|$ is odd and $|T_2|$ is even, $|T^{(k)} \triangle T_2|$ is odd and therefore at least $1$. Pick any $g \in T^{(k)} \triangle T_2 \subseteq F^{(k)} \triangle F_2$.
   - By symmetric exchange on $F^{(k)}$ and $F_2$ in $R$ at $g$, there exists $h \in (F^{(k)} \triangle F_2) \setminus \{g\}$ such that $F^{(k)} \triangle \{g, h\} \in R$.
   - If $h \in (A_1 \triangle A_2) \setminus \{e\}$, then $F^{(k)} \triangle \{g, h\} = (A_1 \triangle \{e, h\}) \cup (T^{(k)} \triangle \{g\}) \in R$, and $|T^{(k)} \triangle \{g\}|$ is even; hence $A_1 \triangle \{e, h\} \in R_0$ and we stop.
   - Otherwise $h \in (T^{(k)} \triangle T_2) \setminus \{g\}$. Set $T^{(k+1)} := T^{(k)} \triangle \{g, h\}$ and $F^{(k+1)} := F^{(k)} \triangle \{g, h\} = (A_1 \triangle \{e\}) \cup T^{(k+1)} \in R$. Then $|T^{(k+1)}|$ remains odd, while $T^{(k+1)} \triangle T_2 = (T^{(k)} \triangle T_2) \setminus \{g, h\}$, so $|T^{(k+1)} \triangle T_2| = |T^{(k)} \triangle T_2| - 2$.
   Since $|T^{(k)} \triangle T_2|$ is a strictly decreasing sequence of positive odd integers, the loop must terminate in the first branch, yielding $h \in (A_1 \triangle A_2) \setminus \{e\}$ with $A_1 \triangle \{e, h\} \in R_0$. $\square$

---

### Lemma 6 (No-Mixed-2-Flip Lemma)
Let $R \subseteq 2^U$ be an even $\Delta$-matroid with $\emptyset \in R$, and let $U = A \sqcup C$ be a partition of $U$. Suppose that $\{a, c\} \notin R$ for all $a \in A$ and $c \in C$. Then $|F \cap A|$ is even for every $F \in R$.

### Proof
We first establish that twisting by a monochromatic $2$-element set preserves the hypothesis.

**Claim.** *If $P = \{x_1, x_2\} \in R$ satisfies $P \subseteq A$ (or $P \subseteq C$), then $R' := R \triangle P$ is an even $\Delta$-matroid with $\emptyset \in R'$ and $\{a, c\} \notin R'$ for all $a \in A, c \in C$.*

*Proof of Claim.* By symmetry between $A$ and $C$, assume $P \subseteq A$. Clearly $\emptyset = P \triangle P \in R'$, and twisting preserves the even $\Delta$-matroid axioms. Suppose for contradiction that $\{a, c\} \in R'$ for some $a \in A$ and $c \in C$. Then $H := \{a, c\} \triangle P \in R$. Because $P \subseteq A$ and $A \cap C = \emptyset$, we have $c \notin P$, so $c \in H$ and $H \setminus \{c\} \subseteq A$ (specifically $H \setminus \{c\} = \{a'\}$ if $P = \{a, a'\}$, or $H \setminus \{c\} = \{x_1, x_2, a\}$ if $a \notin P$). Applying symmetric exchange to $\emptyset \in R$ and $H \in R$ at $c \in \emptyset \triangle H$ produces $x \in H \setminus \{c\} \subseteq A$ such that $\{c, x\} \in R$, contradicting the hypothesis on $R$. $\blacksquare$

We now prove that $|F \cap A|$ is even for every $F \in R$ by induction on $|F|$ (simultaneously over all even $\Delta$-matroids $R$ satisfying the hypothesis).
- *Base case $|F| = 0$:* $F = \emptyset$, so $|F \cap A| = 0$ is even.
- *Inductive step $|F| \ge 2$:* Pick any $e_1 \in F = \emptyset \triangle F$. By symmetric exchange on $\emptyset$ and $F$ in $R$, there exists $e_2 \in F \setminus \{e_1\}$ such that $P := \{e_1, e_2\} \in R$. By hypothesis, $P$ cannot intersect both $A$ and $C$, so either $P \subseteq A$ or $P \subseteq C$; in particular $|P \cap A| \in \{0, 2\}$ is even. By the Claim, $R' := R \triangle P$ satisfies the same hypothesis as $R$. Moreover, $F' := F \triangle P = F \setminus P \in R'$ has $|F'| = |F| - 2 < |F|$. By the induction hypothesis applied to $(R', F')$, $|F' \cap A|$ is even. Since $P \subseteq F$, $|F \cap A| = |F' \cap A| + |P \cap A|$ is even. $\square$

---

### Lemma 7 (Mixed-Sign Master Lifting Lemma)
Let $R \subseteq 2^E$ be an even $\Delta$-matroid with $\emptyset \in R$. Let $S_1, S_2, \dots, S_q \subseteq E$ ($q \ge 1$) be pairwise disjoint subsets, let $B \subseteq S_1$, let $s_1 = +1$ and $s_2, \dots, s_q \in \{+1, -1\}$, and let $w : E \to \{-1, 0, +1\}$ satisfy $w_e = 0$ for all $e \in \bigcup_{j=1}^q S_j$. Define for $X \subseteq E$:
$$\Psi(X) := \sum_{x \in X} w_x + \sum_{j=1}^q s_j \bigl(|X \cap S_j| \bmod 2\bigr).$$
If $\Psi(Y) \le 0$ for every $Y \in R$ with $|Y \cap B| \le 1$, then $\Psi(X) \le 0$ for every $X \in R$.

*(Sharpness note: The requirement $s_1 = +1$ is essential. On the even $\Delta$-matroid $R = \{\emptyset, \{1, 3\}, \{2, 4\}, \{1, 2, 3, 4\}\}$ with $B = S_1 = \{1, 2\}$, $s_1 = -1$, and $w_3 = w_4 = +1$, we have $\Psi(Y) \le 0$ whenever $|Y \cap B| \le 1$, yet $\Psi(\{1, 2, 3, 4\}) = 2 > 0$. In our proof of Theorem 1, Complementary Slackness at $N$ guarantees $s_1 = +1$ unconditionally.)*

### Proof
Suppose for contradiction that $\{ X \in R : \Psi(X) \ge 1 \}$ is nonempty, and choose $X \in R$ with $\Psi(X) \ge 1$ of **minimum cardinality $|X|$**.

1. **Cardinality lower bound on $X \cap S_1$.** Because $\Psi(X) \ge 1$, the hypothesis forces $|X \cap B| \ge 2$. Since $B \subseteq S_1$, we have $|X \cap S_1| \ge |X \cap B| \ge 2$.
2. **Restriction to $X$.** Let $R_X := \{ Y \in R : Y \subseteq X \}$. Since $\emptyset, X \in R_X$, $R_X$ is an even $\Delta$-matroid on ground set $X$. By minimality of $|X|$, every **proper** subset $Y \subsetneq X$ with $Y \in R_X$ satisfies $\Psi(Y) \le 0$. Set $S'_j := S_j \cap X$ for $j \in [q]$ and $W := X \setminus \bigcup_{j=1}^q S'_j$. For every $Y \subseteq X$, $\Psi(Y) = \sum_{y \in Y \cap W} w_y + \sum_{j=1}^q s_j (|Y \cap S'_j| \bmod 2)$.
3. **Marginal drops.** For each $x \in X$, define $\mu(x) \in \{-1, 0, +1\}$ by
   $$\mu(x) := \begin{cases} w_x & \text{if } x \in W, \\ +s_j & \text{if } x \in S'_j \text{ and } |S'_j| \text{ is odd}, \\ -s_j & \text{if } x \in S'_j \text{ and } |S'_j| \text{ is even}. \end{cases}$$
   For any two distinct elements $e, f \in X$:
   - If $e, f \in S'_j$ for the same $j$, then $|(X \setminus \{e, f\}) \cap S'_j| = |S'_j| - 2 \equiv |S'_j| \pmod 2$ and $w_e = w_f = 0$, so $\Psi(X) - \Psi(X \setminus \{e, f\}) = 0$.
   - Otherwise, $e$ and $f$ affect disjoint terms of $\Psi$, so $\Psi(X) - \Psi(X \setminus \{e, f\}) = \mu(e) + \mu(f)$.
4. **Nonnegativity of all marginal drops.** For any $x \in X = X \triangle \emptyset$, symmetric exchange on $X$ and $\emptyset$ in $R_X$ yields $f \in X \setminus \{x\}$ with $X \setminus \{x, f\} \in R_X$. Because $X \setminus \{x, f\} \subsetneq X$, we have $\Psi(X \setminus \{x, f\}) \le 0$, so $\Psi(X) - \Psi(X \setminus \{x, f\}) \ge 1$. If $\mu(x) = -1$, then the drop would be either $0$ (if $x, f \in S'_j$) or $\mu(x) + \mu(f) \le -1 + 1 = 0$, a contradiction. Therefore $\mu(x) \in \{0, +1\}$ for **every** $x \in X$.
5. **Forced parities and signs on $X$.** Set $W_+ := \{x \in W : w_x = +1\}$, $J_+ := \{j \in [q] : S'_j \neq \emptyset,\, s_j = +1\}$, and $J_- := \{j \in [q] : S'_j \neq \emptyset,\, s_j = -1\}$. By Step 4:
   - Every $x \in W$ satisfies $w_x \in \{0, +1\}$.
   - Every $j \in J_+$ has $|S'_j|$ **odd** (otherwise $\mu(x) = -s_j = -1$ for $x \in S'_j$). In particular, since $|S'_1| \ge 2$ (Step 1) and $s_1 = +1$, we have $1 \in J_+$, so $|S'_1|$ is odd and $\ge 2$, hence **$|S'_1| \ge 3$**.
   - Every $j \in J_-$ has $|S'_j|$ **even** (otherwise $\mu(x) = +s_j = -1$ for $x \in S'_j$).
6. **Eliminating all negative-sign sets via Even-Parity Projection.** Let $U := X \setminus \bigcup_{j \in J_-} S'_j = W \sqcup \bigsqcup_{j \in J_+} S'_j$, and define
   $$\widehat{R} := \bigl\{ Y \cap U \;:\; Y \in R_X,\; |Y \cap S'_j| \text{ is even for every } j \in J_- \bigr\} \subseteq 2^U.$$
   Enumerating $J_- = \{j_1, \dots, j_m\}$, we obtain $\widehat{R}$ by applying Lemma 5 $m$ times in succession (projecting out $S'_{j_1}, \dots, S'_{j_m}$ one by one). At every stage $t \in \{0, \dots, m\}$, both $\emptyset$ (witnessed by $\emptyset \in R_X$) and $U_t := X \setminus \bigcup_{i=1}^t S'_{j_i}$ (witnessed by $X \in R_X$, since $|X \cap S'_{j_i}| = |S'_{j_i}|$ is even for every $j_i \in J_-$) survive; hence every intermediate relation is nonempty. By Lemma 5, $\widehat{R}$ is an even $\Delta$-matroid on $U$ with $\emptyset \in \widehat{R}$ and $U \in \widehat{R}$.
7. **Every proper subset $A \subsetneq U$ in $\widehat{R}$ has $|A \cap S'_1|$ even.** Take any $A \in \widehat{R}$ with $A \subsetneq U$, and let $Y \in R_X$ be a witness with $Y \cap U = A$ and $|Y \cap S'_j|$ even for all $j \in J_-$. Because $Y \cap U = A \subsetneq U = X \cap U$, we have $Y \subsetneq X$, so $\Psi(Y) \le 0$. On the other hand, $w_y \in \{0, +1\}$ for all $y \in Y \cap W$, $w_y = 0$ outside $W$, $Y \cap S'_j = \emptyset$ for $j \notin J_+ \cup J_-$, and $|Y \cap S'_j|$ is even for all $j \in J_-$, so all negative-sign terms vanish:
   $$0 \ge \Psi(Y) = |A \cap W_+| + \sum_{j \in J_+} \bigl(|A \cap S'_j| \bmod 2\bigr).$$
   Every term on the right is a nonnegative integer, so every term must be $0$; in particular, $|A \cap S'_1|$ is even.
8. **Contradiction via Lemma 6.** Because $S'_1 \subseteq U$ and $|S'_1| \ge 3$ (Step 5), we have $|U| \ge 3$. Consequently, every $2$-element set $\{u, v\} \in \widehat{R}$ is a strict subset of $U$ ($\{u, v\} \subsetneq U$), and hence by Step 7 has $|\{u, v\} \cap S'_1|$ even. Thus $\widehat{R}$ contains no $2$-element set $\{u, v\}$ with $u \in S'_1$ and $v \in U \setminus S'_1$. Applying Lemma 6 to $\widehat{R}$ with partition $U = S'_1 \sqcup (U \setminus S'_1)$, every $F \in \widehat{R}$ must have $|F \cap S'_1|$ even. Taking $F = U \in \widehat{R}$ yields $|S'_1| = |U \cap S'_1|$ even, contradicting that $|S'_1|$ is odd! $\square$

---

## 5. Proof of Strong Duality (Theorem 1)

Weak duality ($\mathrm{def}(I) \ge \max_{(y, \mathcal{S}, p)} \mathrm{val}(y, \mathcal{S}, p)$) is Proposition 2. It remains to show that for every Edge-CSP instance $I = (V, \mathcal{C})$ with even $\Delta$-matroid constraints, there exists a Tutte–Berge dual certificate $(y, \mathcal{S}, p)$ with $\mathrm{val}(y, \mathcal{S}, p) = \mathrm{def}(I)$.

**Trivial cases.** If a constraint $C \in \mathcal{C}$ has empty scope $\sigma(C) = \emptyset$, then $R_C = \{\emptyset\}$ contributes $0$ to both $\mathrm{def}(I)$ and $\mathrm{val}(y, \mathcal{S}, p)$ (with $p_{C, j} = 0$ by the support condition), so deleting empty-scope constraints leaves both sides unchanged. If $V = \emptyset$, then $\mathrm{def}(I) = 0 = \mathrm{val}(\emptyset, \emptyset, \emptyset)$. Assume henceforth that every constraint $C \in \mathcal{C}$ has $|\sigma(C)| \ge 1$ and $|V| \ge 1$.

Because every variable has degree $2$ in $G_I$ and every constraint has $|\sigma(C)| \ge 1$,
$$|\mathcal{C}| \le \sum_{C \in \mathcal{C}} |\sigma(C)| = 2|V|,$$
so the integer potential $\pi(I) := 2|V| - |\mathcal{C}|$ satisfies $\pi(I) \ge 0$.

We prove by **strong induction on $\pi(I) \ge 0$** that for every Edge-CSP instance $I = (V, \mathcal{C})$ with even $\Delta$-matroid constraints and nonempty scopes, and every optimal valid edge labeling $f$ of $I$ ($\mathrm{inc}(f) = \mathrm{def}(I)$), there exists a Tutte–Berge dual certificate $(y, \mathcal{S}, p)$ for $I$ with $\mathrm{val}(y, \mathcal{S}, p) = \mathrm{inc}(f)$.

Fix $(I, f)$ with $f$ optimal for $I$, and execute **KKR Algorithm 1** (`alg:Improve`, Section 4.2 of `arXiv:1602.03124`) on input $(I, f)$. Because $f$ is optimal, by KKR Theorem `thm:correctness`(1) (`claimAugment`), Algorithm 1 never reaches Step 4(c) (which would output a valid labeling with strictly fewer inconsistencies). Therefore Algorithm 1 terminates in one of two ways: either directly at Step 2 (`LEAF_NO`, with no blossom contraction), or by entering Step 4(d) (`BLOSSOM_NO`, contracting a blossom $b$ to obtain $(I^b, f^b)$).

---

### Case 1 (Base Case — `LEAF_NO`: Termination at Step 2 with Forest $T$)

Suppose Algorithm 1 terminates at Step 2 with directed forest $T = (V(T) \cup \mathcal{C}(T), E(T))$. Following KKR Lemma `lemma:reach` (Section 5.5, lines 1805–1818), define the timestamp-stripped directed edge set
$$\overline{E}(T) := \{ Cv : C^t v \in E(T) \text{ for some } t \} \cup \{ vC : vC^t \in E(T) \text{ for some } t \}.$$
By direct inspection of Steps 1–4 of Algorithm 1 (KKR `lemma:reach`, properties 1–4):
1. If $v \in V$ is inconsistent in $f$ and $(v, C) \in \mathcal{E}$, then $vC \in \overline{E}(T)$ (and $Cv \notin \overline{E}(T)$, as roots have no incoming edges).
2. If $v \in V$ is consistent in $f$ and $v \in V(T)$, then $v$ enters $T$ via a unique parent edge $A_v^s v \in E(T)$ and Step 2 eventually processes the other incident edge $(v, B_v)$, so $A_v v \in \overline{E}(T)$ and $v B_v \in \overline{E}(T)$ (and neither $v A_v$ nor $B_v v$ lies in $\overline{E}(T)$).
3. If $v \in V$ is consistent in $f$ and $v \notin V(T)$, then none of $v A_v, A_v v, v B_v, B_v v$ belongs to $\overline{E}(T)$.
4. If $vC \in \overline{E}(T)$ and $f(C) \oplus v \oplus w \in R_C$ for distinct $v, w \in \sigma(C)$, then $Cw \in \overline{E}(T)$ (since Step 4(a) adds $C^t w$ if $w \notin V(T)$, Step 4(b) requires $w$ to already have parent $C^s$, and Steps 4(c)/(d) were never triggered).

In particular, $vC$ and $Cv$ are never both in $\overline{E}(T)$, so we may define $\operatorname{dir} : \mathcal{E} \to \{-1, 0, +1\}$ by
$$\operatorname{dir}(v, C) := \begin{cases} +1 & \text{if } vC \in \overline{E}(T), \\ -1 & \text{if } Cv \in \overline{E}(T), \\ 0 & \text{otherwise.} \end{cases}$$
Construct the certificate $(y, \emptyset, \emptyset)$ (with $q = 0$) by setting
$$y(v, C) := \operatorname{dir}(v, C) \cdot \bigl(1 - 2 f(v, C)\bigr) \in \{-1, 0, +1\} \qquad \forall (v, C) \in \mathcal{E}.$$

**Check balance and score at $f$:**
- If $v$ is inconsistent in $f$: $\operatorname{dir}(v, A_v) = \operatorname{dir}(v, B_v) = +1$, while $\{f(v, A_v), f(v, B_v)\} = \{0, 1\}$, so $y(v, A_v) + y(v, B_v) = (+1)(1) + (+1)(-1) = 0$ and $-y(v, A_v) f(v, A_v) - y(v, B_v) f(v, B_v) = -(-1)(1) - (+1)(0) = +1 = \mathrm{inc}_v(f)$.
- If $v$ is consistent in $f$ and $v \in V(T)$: $\operatorname{dir}(v, A_v) + \operatorname{dir}(v, B_v) = (-1) + (+1) = 0$, while $f(v, A_v) = f(v, B_v)$, so $y(v, A_v) + y(v, B_v) = 0$ and $-y(v, A_v) f(v, A_v) - y(v, B_v) f(v, B_v) = 0 = \mathrm{inc}_v(f)$.
- If $v$ is consistent in $f$ and $v \notin V(T)$: $y(v, A_v) = y(v, B_v) = 0$, so both sums equal $0 = \mathrm{inc}_v(f)$.

Thus $(y, \emptyset, \emptyset)$ is a valid Tutte–Berge dual certificate, and
$$\sum_{C \in \mathcal{C}} \Phi_C(f(C); y, \emptyset, \emptyset) = -\sum_{v \in V} \bigl(y(v, A_v) f(v, A_v) + y(v, B_v) f(v, B_v)\bigr) = \mathrm{inc}(f).$$

**Check local optimality at every $C \in \mathcal{C}$:**
Fix $C \in \mathcal{C}$ and consider the twisted even $\Delta$-matroid $R := R_C \oplus f(C) \subseteq 2^{\sigma(C)}$, which contains $\emptyset$. For any $\alpha = f(C) \oplus X \in R_C$ ($X \in R$), since $\alpha(v) - f(v, C) = 1 - 2f(v, C)$ for $v \in X$ and $0$ otherwise, we have
$$\Phi_C(f(C)) - \Phi_C(f(C) \oplus X) = \sum_{v \in X} y(v, C)\bigl(1 - 2f(v, C)\bigr) = \sum_{v \in X} \operatorname{dir}(v, C).$$
For any $2$-element set $\{u, v\} \in R$ (i.e., $f(C) \oplus u \oplus v \in R_C$ with $u \neq v$), if $\operatorname{dir}(u, C) = +1$, then $uC \in \overline{E}(T)$, so Property 4 forces $Cv \in \overline{E}(T)$, hence $\operatorname{dir}(v, C) = -1$ and $\operatorname{dir}(u, C) + \operatorname{dir}(v, C) = 0$. If neither $\operatorname{dir}(u, C)$ nor $\operatorname{dir}(v, C)$ equals $+1$, then both lie in $\{-1, 0\}$, so $\operatorname{dir}(u, C) + \operatorname{dir}(v, C) \le 0$. By **Lemma 4** applied to $R$ with weights $w_v := \operatorname{dir}(v, C) \in \{-1, 0, +1\}$, we obtain $\sum_{v \in X} \operatorname{dir}(v, C) \le 0$ for every $X \in R$, i.e., $\Phi_C(\alpha) \ge \Phi_C(f(C))$ for every $\alpha \in R_C$.

Hence $\mathrm{val}(y, \emptyset, \emptyset) = \sum_{C \in \mathcal{C}} \Phi_C(f(C)) = \mathrm{inc}(f)$.

---

### Case 2 (Inductive Step — `BLOSSOM_NO`: Blossom Contraction at Step 4(d))

Suppose Algorithm 1 enters Step 4(d) and finds a blossom. Following KKR Section 4.2 (`section:contracting`, lines 1020–1119):
- In contracting case (1) ($\alpha = r \in V(T)$), set $\tilde{f} := f$.
- In contracting case (2) ($\alpha = R^s \in \mathcal{C}(T)$), let $r$ be the child of $R^s$ in $T$ that is an ancestor of $v$, and set $\tilde{f} := f \oplus \mathrm{walk}(r)$. By KKR Lemma `lemma:stem`(1), $\tilde{f}$ is a valid edge labeling of $I$. Moreover, $\mathrm{walk}(r)$ is a simple path in $T$ from an inconsistent root $v_0$ to the consistent variable $r$ whose intermediate variables are consistent and have both incident half-edges flipped; thus flipping $\mathrm{walk}(r)$ makes $v_0$ consistent and $r$ inconsistent while preserving consistency of all other variables, so $\mathrm{inc}(\tilde{f}) = \mathrm{inc}(f) = \mathrm{def}(I)$.

In both cases, KKR Section 4.2 produces an $\tilde{f}$-blossom $b = b_0 C_1 b_1 \dots C_k b_k$ ($b_0 = b_k$) where:
- $B_V := \{b_1, \dots, b_k\}$ consists of $k$ pairwise distinct variables, with $b_k = b_0$ **inconsistent** in $\tilde{f}$ and $b_1, \dots, b_{k-1}$ **consistent** in $\tilde{f}$; hence $\mathrm{inc}_{B_V}(\tilde{f}) = 1$.
- $L := \{C_1, \dots, C_k\} \subseteq \mathcal{C}$ is the set of distinct constraints visited by $b$ ($|L| \le k$; a constraint $D \in L$ may appear multiple times in $b$). Because every $b_i \in B_V$ has both its incident constraints in $L$, defining
  $$p^{\mathrm{bloss}}_D := \sum_{v \in B_V \cap \sigma(D)} \tilde{f}(D)(v) \bmod 2 \in \{0, 1\} \qquad (D \in L)$$
  yields the exact parity sum
  $$\sum_{D \in L} p^{\mathrm{bloss}}_D \equiv \sum_{v \in B_V} \bigl(\tilde{f}(v, A_v) + \tilde{f}(v, B_v)\bigr) \equiv \mathrm{inc}_{B_V}(\tilde{f}) = 1 \pmod 2.$$

KKR constructs the contracted instance $I^b = (V^b, \mathcal{C}^b)$ and valid edge labeling $f^b$:
- $V^b = (V \setminus B_V) \sqcup \{v_D : D \in L\}$, and $\mathcal{C}^b = (\mathcal{C} \setminus L) \sqcup \{D^b : D \in L\} \sqcup \{N\}$.
- Constraint $N$ has scope $\sigma(N) = \{v_D : D \in L\}$ and perfect-matching relation $R_N = \{ e_D : D \in L \}$, where $e_D(v_D) = 1$ and $e_D(v_{D'}) = 0$ for $D' \neq D$.
- Each $D \in L$ is replaced by $D^b$ with scope $\sigma(D^b) = (\sigma(D) \setminus B_V) \sqcup \{v_D\}$ and relation $R_{D^b}$ consisting of all $\beta \in \{0, 1\}^{\sigma(D^b)}$ for which there exists $\alpha \in R_D$ agreeing with $\beta$ on $\sigma(D) \setminus B_V$ and differing from $\tilde{f}(D)$ on **exactly $\beta(v_D) \in \{0, 1\}$** variables of $B_V \cap \sigma(D)$.
- $f^b(C) = \tilde{f}(C)$ for $C \notin L$; for $D \in L$, $f^b(D^b)(v) = \tilde{f}(D)(v)$ on $\sigma(D) \setminus B_V$ and $f^b(D^b)(v_D) = 0$; and $f^b(N) = e_{C_1}$. Hence $v_{C_1}$ is inconsistent in $f^b$, every $v_D$ ($D \neq C_1$) is consistent in $f^b$, and $\mathrm{inc}(f^b) = \mathrm{inc}(\tilde{f}) = \mathrm{def}(I)$.

By KKR Theorem `thm:correctness`(2, 4), $I^b$ is an Edge-CSP with even $\Delta$-matroid constraints (all with nonempty scopes, since $v_D \in \sigma(D^b)$ and $\sigma(N) \neq \emptyset$), and since $\tilde{f}$ is optimal for $I$, **$f^b$ is optimal for $I^b$**. Furthermore, $|V^b| = |V| - k + |L| \le |V|$ (as $k \ge |L|$) and $|\mathcal{C}^b| = |\mathcal{C}| + 1$, so
$$\pi(I^b) = 2|V^b| - |\mathcal{C}^b| \le 2|V| - |\mathcal{C}| - 1 = \pi(I) - 1 < \pi(I).$$

By the **induction hypothesis**, there exists a Tutte–Berge dual certificate $(y^b, \mathcal{S}^b, p^b)$ for $I^b$, with $\mathcal{S}^b = \{S_1^b, \dots, S_m^b\}$, such that
$$\mathrm{val}(y^b, \mathcal{S}^b, p^b) = \mathrm{inc}(f^b).$$

---

#### Step 2.1: Exact Complementary Slackness Analysis at $N$

Let $T := \{ j \in [m] : S_j^b \cap \sigma(N) \neq \emptyset \}$ be the set of indices of dual sets touching $\sigma(N)$, let $r := |T|$, let $T^c := [m] \setminus T$, and let $U_{\mathrm{free}} := \sigma(N) \setminus \bigcup_{j \in T} S_j^b$. Set $c_N := \sum_{j \in T} p^b_{N, j}$. (For $j \in T^c$, $S_j^b \cap \sigma(N) = \emptyset$, so $p^b_{N, j} = 0$ by the support condition.)

Evaluating $\Phi_N(e_D; y^b, \mathcal{S}^b, p^b)$ for any $D \in L$:
- If $v_D \in U_{\mathrm{free}}$, then $e_D$ has sum $0$ on every $S_j^b \cap \sigma(N)$, so $\Phi_N(e_D) = -y^b(v_D, N) - c_N$.
- If $v_D \in S_j^b \cap \sigma(N)$ for the unique $j \in T$, then $y^b(v_D, N) = 0$, the indicator for $j$ is $1 - p^b_{N, j}$, and for $j' \in T \setminus \{j\}$ it is $p^b_{N, j'}$, so $\Phi_N(e_D) = -c_N + (2 p^b_{N, j} - 1)$.

Because $\mathrm{val}(y^b, \mathcal{S}^b, p^b) = \mathrm{inc}(f^b)$, Proposition 2 guarantees (CS-1), (CS-2), and (CS-3) at $f^b$. We claim that the following three properties hold unconditionally:
- **(N1)** For every $v_D \in U_{\mathrm{free}}$, $y^b(v_D, N) = -1$ and $y^b(v_D, D^b) = +1$.
- **(N2)** For every $j \in T$, $p^b_{N, j} = 1$, and for every constraint $C' \in \mathcal{C}^b \setminus \{N\}$, $f^b(C')$ has **zero** parity violation for $j$: $\sum_{v \in S_j^b \cap \sigma(C')} f^b(C')(v) \equiv p^b_{C', j} \pmod 2$.
- **(N3)** $\min_{\alpha \in R_N} \Phi_N(\alpha; y^b, \mathcal{S}^b, p^b) = 1 - r$.

*Proof of (N1)–(N3).* Consider the two possible locations of the inconsistent variable $v_{C_1}$ (recall $f^b(v_{C_1}, N) = 1$, $f^b(v_{C_1}, C_1^b) = 0$):
- *Subcase I ($v_{C_1} \in U_{\mathrm{free}}$):* By (CS-1) at $v_{C_1}$, $y^b(v_{C_1}, N) \cdot 1 + y^b(v_{C_1}, C_1^b) \cdot 0 = -1$, so $y^b(v_{C_1}, N) = -1$ and $\Phi_N(f^b(N)) = \Phi_N(e_{C_1}) = 1 - c_N$. By (CS-3) at $N$, every $D \in L$ satisfies $\Phi_N(e_D) \ge 1 - c_N$:
  - For every $v_D \in U_{\mathrm{free}}$, $-y^b(v_D, N) - c_N \ge 1 - c_N \implies y^b(v_D, N) \le -1$, forcing $y^b(v_D, N) = -1$ and $y^b(v_D, D^b) = +1$ (proving (N1)).
  - For every $j \in T$, picking any $v_D \in S_j^b \cap \sigma(N)$ gives $-c_N + (2 p^b_{N, j} - 1) \ge 1 - c_N$, forcing $p^b_{N, j} = 1$. Hence $c_N = |T| = r$ and $\min \Phi_N = 1 - r$ (proving (N3)).
  - Finally, for every $j \in T$, since $v_{C_1} \notin S_j^b$, we have $\sum_{v \in S_j^b \cap \sigma(N)} f^b(N)(v) = 0 \not\equiv 1 = p^b_{N, j} \pmod 2$, so $j$ already has a parity violation at $N$. By (CS-2), $N$ is the unique constraint violating $j$ at $f^b$, so every $C' \in \mathcal{C}^b \setminus \{N\}$ has zero violation for $j$ (proving (N2)).
- *Subcase II ($v_{C_1} \in S_{j^*}^b \cap \sigma(N)$ for a unique $j^* \in T$):* Because $v_{C_1} \in S_{j^*}^b$ is inconsistent in $f^b$, $\mathrm{inc}_{S_{j^*}^b}(f^b) \ge 1$. By (CS-2) for $j^*$, (CS-2a) must hold: $j^*$ has **zero** parity violations at **all** constraints $C' \in \mathcal{C}^b$ (including $N$ and every $C' \neq N$). At $N$, $\sum_{v \in S_{j^*}^b \cap \sigma(N)} f^b(N)(v) = f^b(N)(v_{C_1}) = 1$, so zero violation forces $p^b_{N, j^*} = 1$. Therefore $\Phi_N(f^b(N)) = \Phi_N(e_{C_1}) = -c_N + (2 \cdot 1 - 1) = 1 - c_N$. By (CS-3) at $N$, exactly as in Subcase I, every $v_D \in U_{\mathrm{free}}$ has $y^b(v_D, N) = -1$ and $y^b(v_D, D^b) = +1$ (proving (N1)), every $j \in T$ has $p^b_{N, j} = 1$, $c_N = r$, and $\min \Phi_N = 1 - r$ (proving (N3)). For every $j \in T \setminus \{j^*\}$, $v_{C_1} \notin S_j^b$ means $j$ has a parity violation at $N$, so (CS-2) forces zero violation at every $C' \in \mathcal{C}^b \setminus \{N\}$; combined with $j^*$, this proves (N2). $\blacksquare$

---

#### Step 2.2: Construction and Feasibility of the Lifted Dual Certificate $(y, \mathcal{S}, p)$

Write $C^b := C$ for $C \in \mathcal{C} \setminus L$ (so $C \mapsto C^b$ is a bijection between $\mathcal{C}$ and $\mathcal{C}^b \setminus \{N\}$). Construct $(y, \mathcal{S}, p)$ on $I$ as follows:

1. **Disjoint variable sets $\mathcal{S}$:** Retain $S_j := S_j^b \subseteq V \setminus B_V$ for each $j \in T^c$, and merge the $r$ sets $\{S_j^b : j \in T\}$ together with $B_V$ into **one** new set:
   $$S_{\mathrm{new}} := B_V \cup \bigcup_{j \in T} \bigl(S_j^b \setminus \sigma(N)\bigr) \subseteq V.$$
   Set $\mathcal{S} := \{S_j : j \in T^c\} \cup \{S_{\mathrm{new}}\}$. Since $B_V$ is disjoint from $V^b \setminus \sigma(N) = V \setminus B_V$ and $S_1^b, \dots, S_m^b$ are pairwise disjoint in $V^b$, the sets in $\mathcal{S}$ are pairwise disjoint subsets of $V$, and their cardinality is
   $$q := |\mathcal{S}| = |T^c| + 1 = m + 1 - r.$$
2. **Balanced signed potential $y$:** For every $C \in \mathcal{C}$ and $v \in \sigma(C)$, define
   $$y(v, C) := \begin{cases} 0 & \text{if } v \in B_V, \\ y^b(v, C^b) & \text{if } v \in \sigma(C) \setminus B_V. \end{cases}$$
   Clearly $y \in \{-1, 0, +1\}^{\mathcal{E}}$, $y(v, A_v) + y(v, B_v) = 0$ for all $v \in V$ (from $0 + 0 = 0$ on $B_V$ and balance of $y^b$ on $V \setminus B_V$), and $y = 0$ on $\bigcup \mathcal{S}$ (since $y = 0$ on $B_V$ and $y^b = 0$ on $\bigcup_{j=1}^m S_j^b$).
3. **Target parities $p$:**
   - For $j \in T^c$ and $C \in \mathcal{C}$, set $p_{C, j} := p^b_{C^b, j}$. Since $S_j \cap \sigma(C) = S_j^b \cap \sigma(C^b)$ and $p^b_{N, j} = 0$, both the support condition and the odd-sum condition $\sum_{C \in \mathcal{C}} p_{C, j} = \sum_{C' \in \mathcal{C}^b} p^b_{C', j} \equiv 1 \pmod 2$ hold immediately.
   - For $S_{\mathrm{new}}$ and $C \in \mathcal{C}$, set
     $$p_{C, \mathrm{new}} := \left(\sum_{j \in T} p^b_{C^b, j} + \mathbf{1}[C \in L] \cdot p^{\mathrm{bloss}}_C\right) \bmod 2.$$
     - *Support check:* If $S_{\mathrm{new}} \cap \sigma(C) = \emptyset$, then $B_V \cap \sigma(C) = \emptyset$ (so $C \notin L$, since every constraint in $L$ meets $B_V$), and hence for every $j \in T$, $S_j^b \cap \sigma(C^b) = (S_j^b \setminus \sigma(N)) \cap \sigma(C) \subseteq S_{\mathrm{new}} \cap \sigma(C) = \emptyset$, forcing $p^b_{C^b, j} = 0$. Thus $p_{C, \mathrm{new}} = 0$.
     - *Odd-sum check:* By (N2), $p^b_{N, j} = 1$ for every $j \in T$, so $\sum_{C \in \mathcal{C}} p^b_{C^b, j} = (\sum_{C' \in \mathcal{C}^b} p^b_{C', j}) - p^b_{N, j} \equiv 1 - 1 = 0 \pmod 2$. Summing over $C \in \mathcal{C}$ therefore gives
       $$\sum_{C \in \mathcal{C}} p_{C, \mathrm{new}} \equiv \sum_{j \in T} \underbrace{\sum_{C \in \mathcal{C}} p^b_{C^b, j}}_{\equiv\, 0 \pmod 2} + \underbrace{\sum_{D \in L} p^{\mathrm{bloss}}_D}_{\equiv\, 1 \pmod 2} \equiv 1 \pmod 2.$$

Thus $(y, \mathcal{S}, p)$ is a valid Tutte–Berge dual certificate for $I$.

---

#### Step 2.3: Preservation of Local Minima and Final Value Accounting

We first check that at $\tilde{f}$, the merged set $S_{\mathrm{new}}$ has **zero** parity violation at every $C \in \mathcal{C}$, and that $\Phi_C(\tilde{f}(C); y, \mathcal{S}, p) = \Phi_{C^b}(f^b(C^b); y^b, \mathcal{S}^b, p^b)$:
- For any $C \in \mathcal{C}$ and $j \in T$: since $f^b(C^b)(v) = \tilde{f}(C)(v)$ on $\sigma(C) \setminus B_V$ and (if $C \in L$) $f^b(C^b)(v_C) = 0$, Property (N2) yields
  $$\sum_{v \in (S_j^b \setminus \sigma(N)) \cap \sigma(C)} \tilde{f}(C)(v) = \sum_{v \in S_j^b \cap \sigma(C^b)} f^b(C^b)(v) \equiv p^b_{C^b, j} \pmod 2.$$
  Summing over $j \in T$ and adding $\mathbf{1}[C \in L] \cdot \sum_{v \in B_V \cap \sigma(C)} \tilde{f}(C)(v) \equiv \mathbf{1}[C \in L] \cdot p^{\mathrm{bloss}}_C \pmod 2$ gives
  $$\sum_{v \in S_{\mathrm{new}} \cap \sigma(C)} \tilde{f}(C)(v) \equiv p_{C, \mathrm{new}} \pmod 2.$$
  Hence $S_{\mathrm{new}}$ has zero violation at $\tilde{f}(C)$, matching the zero violation of every $j \in T$ at $f^b(C^b)$ (Property (N2)).
- All linear terms coincide at $\tilde{f}(C)$ and $f^b(C^b)$ (since $y = 0$ on $B_V$ and $f^b(C^b)(v_C) = 0$ for $C \in L$), and all parity indicators for $j \in T^c$ are identical. Therefore, by (CS-3) for $(y^b, \mathcal{S}^b, p^b)$ at $f^b$,
  $$\Phi_C(\tilde{f}(C); y, \mathcal{S}, p) = \Phi_{C^b}(f^b(C^b); y^b, \mathcal{S}^b, p^b) = \min_{\beta \in R_{C^b}} \Phi_{C^b}(\beta; y^b, \mathcal{S}^b, p^b) \qquad \forall C \in \mathcal{C}.$$

We now prove $\Phi_C(\alpha; y, \mathcal{S}, p) \ge \Phi_C(\tilde{f}(C); y, \mathcal{S}, p)$ for every $C \in \mathcal{C}$ and every $\alpha \in R_C$.

**Subcase A: $C \in \mathcal{C} \setminus L$.**
Here $C^b = C$, $R_C = R_{C^b}$, $y(\cdot, C) = y^b(\cdot, C)$, and the indicators for $j \in T^c$ are identical. For any $\alpha \in R_C$, setting $a_j := \mathbf{1}[\sum_{v \in S_j^b \cap \sigma(C)} \alpha(v) \not\equiv p^b_{C, j} \pmod 2] \in \{0, 1\}$ for $j \in T$, we have
$$\sum_{v \in S_{\mathrm{new}} \cap \sigma(C)} \alpha(v) - p_{C, \mathrm{new}} \equiv \sum_{j \in T} a_j \pmod 2.$$
By subadditivity of mod-$2$ indicators ($\mathbf{1}[(\sum_{j \in T} a_j) \text{ odd}] \le \sum_{j \in T} a_j$),
$$\Phi_C(\alpha; y, \mathcal{S}, p) - \Phi_{C^b}(\alpha; y^b, \mathcal{S}^b, p^b) = \sum_{j \in T} a_j - \mathbf{1}\!\left[\left(\sum_{j \in T} a_j\right) \text{ odd}\right] \ge 0.$$
Thus $\Phi_C(\alpha) \ge \Phi_{C^b}(\alpha) \ge \Phi_{C^b}(f^b(C^b)) = \Phi_C(\tilde{f}(C))$.

**Subcase B: $D \in L$.**
Twist the constraint $R_D$ by $\tilde{f}(D)$: let $E := \sigma(D)$ and $R := R_D \oplus \tilde{f}(D) \subseteq 2^E$, an even $\Delta$-matroid with $\emptyset \in R$. Set $B := B_V \cap \sigma(D)$ and $S_1 := S_{\mathrm{new}} \cap \sigma(D)$ (note $B \subseteq S_1$), and list $\{S_j \cap \sigma(D) : j \in T^c\}$ as $S_2, \dots, S_{q'}$ (pairwise disjoint from $S_1$ and each other). For any $X \subseteq E$, setting $\alpha := \tilde{f}(D) \oplus X$, compute the drop $\Psi(X) := \Phi_D(\tilde{f}(D); y, \mathcal{S}, p) - \Phi_D(\tilde{f}(D) \oplus X; y, \mathcal{S}, p)$:
- The linear term contributes $\sum_{v \in X} w_v$, where $w_v := y(v, D)(1 - 2\tilde{f}(v, D)) \in \{-1, 0, +1\}$, with $w_v = 0$ for all $v \in \bigcup_{j=1}^{q'} S_j$ (since $y = 0$ on $\bigcup \mathcal{S}$).
- Because $S_{\mathrm{new}}$ has **zero** parity violation at $\tilde{f}(D)$, flipping $X$ changes its violation from $0$ to $|X \cap S_1| \bmod 2$; thus $S_1$ contributes **$+1 \cdot (|X \cap S_1| \bmod 2)$**, i.e., **$s_1 = +1$**.
- For each $j \in \{2, \dots, q'\}$ (corresponding to a set in $T^c$): flipping $X$ changes its violation by $+1 \cdot (|X \cap S_j| \bmod 2)$ if $\tilde{f}(D)$ had zero violation for it ($s_j := +1$), or by $-1 \cdot (|X \cap S_j| \bmod 2)$ if $\tilde{f}(D)$ had a violation for it ($s_j := -1$, which can occur under Case (CS-2b)).

Hence $\Psi(X) = \sum_{v \in X} w_v + \sum_{j=1}^{q'} s_j (|X \cap S_j| \bmod 2)$ has the exact form of **Lemma 7** with $s_1 = +1$.

We verify the hypothesis of Lemma 7: let $Y \in R$ satisfy $|Y \cap B| \le 1$, and set $\alpha := \tilde{f}(D) \oplus Y \in R_D$. Because $\alpha$ differs from $\tilde{f}(D)$ on $Y \cap B$ of cardinality $|Y \cap B| \in \{0, 1\}$, by KKR's definition of $R_{D^b}$ the tuple $\beta \in \{0, 1\}^{\sigma(D^b)}$ defined by $\beta(v) := \alpha(v)$ for $v \in \sigma(D) \setminus B$ and $\beta(v_D) := |Y \cap B|$ belongs to $R_{D^b}$. Observe that $\sum_{v \in B} \alpha(v) \equiv \sum_{v \in B} \tilde{f}(D)(v) + |Y \cap B| \equiv p^{\mathrm{bloss}}_D + |Y \cap B| \pmod 2$. Compare $\Phi_D(\alpha; y, \mathcal{S}, p)$ and $\Phi_{D^b}(\beta; y^b, \mathcal{S}^b, p^b)$:
- The linear terms on $\sigma(D) \setminus B$ are identical, and all indicators for $j \in T^c$ are identical (as $v_D \notin S_j^b$ for $j \in T^c$).
- Let $a_j := \mathbf{1}[\sum_{v \in S_j^b \cap \sigma(D^b)} \beta(v) \not\equiv p^b_{D^b, j} \pmod 2] \in \{0, 1\}$ for each $j \in T$.
  - *If $v_D \in U_{\mathrm{free}}$:* By (N1), $y^b(v_D, D^b) = +1$, so the $v_D$-linear term in $\Phi_{D^b}(\beta)$ is $-|Y \cap B|$, while $y = 0$ on $B$ in $\Phi_D(\alpha)$. Moreover, since $v_D \notin S_j^b$ for all $j \in T$,
    $$\sum_{v \in S_{\mathrm{new}} \cap \sigma(D)} \alpha(v) - p_{D, \mathrm{new}} \equiv |Y \cap B| + \sum_{j \in T} a_j \pmod 2.$$
    Because $|Y \cap B| \in \{0, 1\}$, subadditivity gives $\mathbf{1}[(|Y \cap B| + \sum_{j \in T} a_j) \text{ odd}] \le |Y \cap B| + \sum_{j \in T} a_j$, whence
    $$\Phi_D(\alpha) - \Phi_{D^b}(\beta) = \left(|Y \cap B| + \sum_{j \in T} a_j\right) - \mathbf{1}\!\left[\left(|Y \cap B| + \sum_{j \in T} a_j\right) \text{ odd}\right] \ge 0.$$
  - *If $v_D \in S_{j_0}^b \cap \sigma(N)$ for a unique $j_0 \in T$:* Then $y^b(v_D, D^b) = 0$ (matching $y = 0$ on $B$). For $j = j_0$, $\sum_{v \in S_{j_0}^b \cap \sigma(D^b)} \beta(v) = \beta(v_D) + \sum_{v \in (S_{j_0}^b \setminus \{v_D\}) \cap \sigma(D)} \alpha(v) = |Y \cap B| + \sum_{v \in (S_{j_0}^b \setminus \{v_D\}) \cap \sigma(D)} \alpha(v)$, so the $|Y \cap B|$ bit is already absorbed into $a_{j_0}$! Therefore
    $$\sum_{v \in S_{\mathrm{new}} \cap \sigma(D)} \alpha(v) - p_{D, \mathrm{new}} \equiv \sum_{j \in T} a_j \pmod 2,$$
    and subadditivity yields
    $$\Phi_D(\alpha) - \Phi_{D^b}(\beta) = \sum_{j \in T} a_j - \mathbf{1}\!\left[\left(\sum_{j \in T} a_j\right) \text{ odd}\right] \ge 0.$$

In both cases, $\Phi_D(\alpha) \ge \Phi_{D^b}(\beta) \ge \Phi_{D^b}(f^b(D^b)) = \Phi_D(\tilde{f}(D))$, i.e., $\Psi(Y) \le 0$ for every $Y \in R$ with $|Y \cap B| \le 1$. By **Lemma 7**, $\Psi(X) \le 0$ for **every** $X \in R$, proving $\Phi_D(\alpha) \ge \Phi_D(\tilde{f}(D))$ for every $\alpha \in R_D$.

**Final value accounting:** Combining Subcases A and B with Property (N3) ($\min_{\alpha \in R_N} \Phi_N(\alpha) = 1 - r$) and $q = m + 1 - r$,
$$\begin{aligned}
\mathrm{val}(y, \mathcal{S}, p) &= q + \sum_{C \in \mathcal{C}} \min_{\alpha \in R_C} \Phi_C(\alpha; y, \mathcal{S}, p) \\
&= (m + 1 - r) + \sum_{C \in \mathcal{C}} \min_{\beta \in R_{C^b}} \Phi_{C^b}(\beta; y^b, \mathcal{S}^b, p^b) \\
&= m + \min_{\alpha \in R_N} \Phi_N(\alpha; y^b, \mathcal{S}^b, p^b) + \sum_{C' \in \mathcal{C}^b \setminus \{N\}} \min_{\beta \in R_{C'}} \Phi_{C'}(\beta; y^b, \mathcal{S}^b, p^b) \\
&= \mathrm{val}(y^b, \mathcal{S}^b, p^b) = \mathrm{inc}(f^b) = \mathrm{inc}(\tilde{f}) = \mathrm{inc}(f) = \mathrm{def}(I).
\end{aligned}$$
This completes the induction and proves the min-max equality in Theorem 1.

**Certificate size, verification time, and polynomial-time constructibility:**
- Because $S_1, \dots, S_q$ are pairwise disjoint subsets of $V$ and each $v \in V$ appears in two constraints, the number of pairs $(C, j)$ with $S_j \cap \sigma(C) \neq \emptyset$ is at most $2 \sum_{j=1}^q |S_j| \le 2|V|$. Storing $y$ ($2|V|$ entries), the variable-to-set map ($\le |V|$ entries), and the nonzero entries of $p$ ($\le 2|V|$ entries) takes $O(|V|)$ space.
- Checking all feasibility conditions takes $O(|V| + |\mathcal{C}|)$ time, and evaluating $\Phi_C(\alpha)$ across all $\alpha \in R_C$ takes $O(|R_C| \cdot |\sigma(C)|)$ time per constraint (since each variable belongs to at most one $S_j$), for $O(|I|)$ total verification time.
- Finding an optimal labeling $f$ via KKR's algorithm takes $\mathrm{poly}(|I|)$ time, and running Algorithm 1 once on $(I, f)$ performs at most $O(|V|)$ contractions (KKR `Corollary cor:recursion`). Unwinding the $O(|V|)$ contraction frames executes Step 2.2 in $O(|V| + |\mathcal{C}|)$ time per frame, computing an optimal dual certificate $(y, \mathcal{S}, p)$ in total time $\mathrm{poly}(|I|)$. $\square$

---

## 6. Worked Multi-Blossom Example and Computational Verification

### Worked Example: Two Disjoint Blossoms Sharing One Constraint (`M2xM2 + 2 K3s`)
Consider $I = (V, \mathcal{C})$ with $V = \{0, 1, 2, 3, 4, 5\}$ and five constraints:
- $C_0$ on scope $(0, 1, 2, 3)$ with relation $M_2 \times M_2 = \{1010, 1001, 0110, 0101\}$ (two independent $M_2$ constraints fused into a single $4$-ary even $\Delta$-matroid),
- $C_1$ on $(0, 4)$, $C_2$ on $(4, 1)$, $C_3$ on $(2, 5)$, $C_4$ on $(5, 3)$, each with relation $M_2 = \{10, 01\}$.

Here $C_0$ participates simultaneously in two odd triangles $\{C_0, C_1, C_2\}$ and $\{C_0, C_3, C_4\}$. Any single-block constraint-partition formula cannot assign $C_0$ to both triangles at once. Our Theorem 1 certificate sets $y \equiv 0$, $q = 2$, $S_1 = \{0, 1, 4\}$, $S_2 = \{2, 3, 5\}$ (pairwise disjoint!), with $p_{C_0, 1} = p_{C_1, 1} = p_{C_2, 1} = 1$ and $p_{C_0, 2} = p_{C_3, 2} = p_{C_4, 2} = 1$ (all other $p_{C, j} = 0$). Then:
- At $C_0$: every $\alpha \in M_2 \times M_2$ has $\alpha(0) + \alpha(1) = 1 \equiv p_{C_0, 1}$ AND $\alpha(2) + \alpha(3) = 1 \equiv p_{C_0, 2}$, so $\Phi_{C_0}(\alpha) = 0$ for all $\alpha \in R_{C_0}$.
- At $C_1, C_2, C_3, C_4$: every $\alpha \in M_2$ has sum $1$, matching its target parity, so $\Phi_{C_i}(\alpha) = 0$.
- Hence $\mathrm{val}(y, \mathcal{S}, p) = 2 + 0 = 2 = \mathrm{def}(I)$!

### Exact Zero-Float Verification Summary
The companion script [verify.py](file:///Users/kolinhuang/Documents/open-math/targets/kazda-1602.03124-deltamatroid-tutte-berge/verify.py) (pure Python standard library, exact integer arithmetic only, zero floating point) implements KKR Algorithm 1, our constructive dual extractor, an independent $O(|I|)$ dual certificate verifier, and both directions of Theorem 3, and verifies:
1. **Core Algebraic Lemmas:** KKR Appendix A's $M_6$ is non-matching-realizable; $632$ instances of Lemma 5 (Even-Parity Projection on $M_6$, twisted $M_6$, Vámos $V_8$, twisted $V_8$); Lemma 6 (No-Mixed-2-Flip); $2{,}965$ valid mixed-sign configs of Lemma 7 on $M_6$, $V_8$, $M_2 \times M_2$; and sharpness of $s_1 = +1$.
2. **Classical Tutte–Berge (Theorem 3):** $9$ named graphs (including Petersen, $K_3$-of-$K_3$s with depth-$2$ nested blossoms, and multi-barrier graphs), $50$ random graphs (brute-forced over all $2^{|W|}$ subsets $U$ for $|W| \le 10$), plus $500$ arbitrary non-optimal dual certificates verifying Direction 2.
3. **Multi-Blossom & Non-Matching-Realizable $M_6$:** `M2xM2 + 2 K3s` ($q = 2, \mathrm{def} = 2$), `M2xM2xM2 + 3 K3s` ($q = 3, \mathrm{def} = 3$), exhaustive weak-duality check across all valid labelings of `M6 + 3 K3s`, and $50$ randomized $M_6$/arity-$3$ instances.
4. **Non-Linear Vámos Matroid $V_8$:** $V_8 + 4 K_3$s, twisted $V_8 + 4 K_3$s, coupled two-$V_8$ blossom instances, and $37$ randomized $V_8$ instances exercising blossom contraction depths up to $19$, both Case-1 and Case-2 contractions, and $r = 0, 1, \ge 2$ touching-set merges at $N$.
5. **Edge Cases & Randomized Stress:** Arity-$1$ constraints, $4$-parallel and $8$-parallel ($V_8$) variable bundles, $180$ deep mixed-case instances (depth up to $11$, $19$ merges with $r \ge 2$), and $183$ additional randomized stress instances ($152$ brute-force verified). All checks print `PASS`.

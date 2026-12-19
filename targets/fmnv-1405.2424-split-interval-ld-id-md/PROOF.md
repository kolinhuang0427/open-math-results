# $\mathsf{NP}$-Completeness of `Locating-Dominating Set`, `Open Locating-Dominating Set`, and `Metric Dimension` on Diameter-$2$ Split $\cap$ Interval Graphs

## Primary Source & Verbatim Open Question

Florent Foucaud, George B. Mertzios, Reza Naserasr, Aline Parreau, and Petru Valicov, *"Identification, location-domination and metric dimension on interval and permutation graphs. II. Algorithms and complexity"*, `arXiv:1405.2424v3` (July 11, 2016; v1 May 10, 2014) / *WG 2015* / *Algorithmica* **78**(3):914–944 (2017), §Conclusion (`Idperfectgraph-algo.tex`, L1407–1409):

> *"Similarly, it could be interesting to determine their complexity for graphs that are both split graphs and interval graphs, or split graphs and permutation graphs."*

All three definitions follow `Idperfectgraph-algo.tex` L87–111 verbatim for a finite simple undirected graph $G = (V, E)$:
- **`Locating-Dominating Set` (`LD`):** $S \subseteq V$ such that $N[v] \cap S \neq \emptyset$ for all $v \in V$ and $N(u) \cap S \neq N(v) \cap S$ for all distinct $u, v \in V \setminus S$. Minimum size denoted $\mathrm{LD}(G)$.
- **`Open Locating-Dominating Set` (`OLD`):** $S \subseteq V$ such that $N(v) \cap S \neq \emptyset$ for all $v \in V$ and $N(u) \cap S \neq N(v) \cap S$ for all distinct $u, v \in V$. Minimum size denoted $\mathrm{OLD}(G)$.
- **`Metric Dimension` (`MD`):** $S \subseteq V$ such that for all distinct $u, v \in V$, there exists $s \in S$ with $d_G(s, u) \neq d_G(s, v)$. Minimum size denoted $\mathrm{MD}(G)$.

(All three decision problems ask whether $\mathrm{LD}(G) \le k$, $\mathrm{OLD}(G) \le k$, or $\mathrm{MD}(G) \le k$, and are trivially in $\mathsf{NP}$.)

---

## Main Theorem

**Theorem 1.** The decision versions of `Locating-Dominating Set`, `Open Locating-Dominating Set`, and `Metric Dimension` are **$\mathsf{NP}$-complete** when restricted to **diameter-$2$ graphs that are simultaneously split graphs and interval graphs** (and admit an explicit closed integer interval model with pairwise distinct endpoints).

**Proof Strategy.** We give a single completely self-contained polynomial-time Karp reduction from **`Minimum Vertex Cover`** (given a simple graph $H = (V_H, E_H)$ with $n_H = |V_H| \ge 1$, $m_H = |E_H| \ge 1$, and budget $t \ge 0$, decide whether $\tau(H) \le t$; $\mathsf{NP}$-complete by Karp 1972). First associate to $H$ the `2-SAT` formula $\Phi_H$ on $n = 2n_H$ variables $\{x_v, z_v : v \in V_H\}$ and $m = m_H + 2n_H$ clauses (every clause having two distinct variables):
- one positive **edge clause** $C_e = (x_u \vee x_v)$ for each edge $e = \{u, v\} \in E_H$;
- two **vertex-penalty clauses** $C_{v,0} = (\neg x_v \vee \neg z_v)$ and $C_{v,1} = (\neg x_v \vee z_v)$ for each vertex $v \in V_H$.

We then construct from $\Phi_H$ a diameter-$2$ split $\cap$ interval graph $G(\Phi_H)$ and an explicit integer $\mathrm{BASE}(\Phi_H)$ such that
$$\mathrm{LD}(G(\Phi_H)) = \mathrm{OLD}(G(\Phi_H)) = \mathrm{MD}(G(\Phi_H)) = \mathrm{BASE}(\Phi_H) + 4n_H + m_H + \tau(H).$$
The private gadget variables $z_v$ make double-buying both $F_{x_v}$ and $T_{x_v}$ strictly non-advantageous (cost $5$, identical to placing $v$ in the vertex cover), eliminating double-buying without any degree bound or external `OCC-MAX-2SAT` citation.

---

## 1. Split $\cap$ Interval Graphs from 2D Point-and-Cut Systems

A **point-and-cut system** $\mathcal{S} = (P, X, Y)$ consists of a finite multiset $P$ of integer points $(x_u, y_u) \in \mathbb{Z}^2$ (allowing duplicate coordinates, which produce true twins) and finite sets of distinct integer cuts $X, Y \subset \mathbb{Z}$. Its associated graph $G(\mathcal{S}) = (K \sqcup L \sqcup R, E)$ has:
- a clique $K$ with one vertex $u$ for each point $(x_u, y_u) \in P$;
- an independent set $L = \{\ell_c : c \in X\}$ with $N(\ell_c) = \{u \in K : x_u \le c\}$;
- an independent set $R = \{r_d : d \in Y\}$ with $N(r_d) = \{u \in K : y_u \le d\}$;
- no edges between $L$ and $R$.

**Lemma 1 (Structure and Diameter).**
1. $G(\mathcal{S})$ is a **split graph** (clique $K$, independent set $L \cup R$).
2. $G(\mathcal{S})$ is an **interval graph** admitting a closed integer interval model with pairwise distinct endpoints, computable in polynomial time.
3. If there exists $u_0 \in K$ satisfying $x_{u_0} \le \min X$ and $y_{u_0} \le \min Y$, and if $X, Y \neq \emptyset$ and $|K| \ge 2$, then $G(\mathcal{S})$ has **diameter exactly $2$**, and hence $d(x, y) = 2 - \mathbf{1}_{xy \in E}$ for all distinct $x, y \in V(G(\mathcal{S}))$.

*Proof.* (1) holds by definition. For (2), let $X_{\max} = \max(\{x_u : u \in K\} \cup X) + 2$ and $Y_{\max} = \max(\{y_u : u \in K\} \cup Y) + 2$, and define closed integer intervals:
$$I(u) = \bigl[10(-X_{\max} + x_u),\; 10(Y_{\max} - y_u)\bigr] \quad (u \in K),$$
$$I(\ell_c) = \bigl[10(-X_{\max} + c) + 1,\; 10(-X_{\max} + c) + 2\bigr] \quad (c \in X),$$
$$I(r_d) = \bigl[10(Y_{\max} - d) - 2,\; 10(Y_{\max} - d) - 1\bigr] \quad (d \in Y).$$
Every $I(u)$ contains $0$, so $K$ is a clique. All $I(\ell_c)$ lie in $(-\infty, -18]$ and are pairwise disjoint since distinct $c, c' \in X$ differ by at least $1$, so their intervals are at least $10$ apart. Similarly all $I(r_d)$ lie in $[18, +\infty)$ and are pairwise disjoint, and disjoint from every $I(\ell_c)$. For $u \in K$ and $c \in X$:
- if $x_u \le c$, then $10(-X_{\max} + x_u) \le 10(-X_{\max} + c) + 1 < 0 < 10(Y_{\max} - y_u)$, so $I(u) \cap I(\ell_c) \neq \emptyset$;
- if $x_u \ge c + 1$, then $10(-X_{\max} + x_u) \ge 10(-X_{\max} + c) + 10 > 10(-X_{\max} + c) + 2$, so $I(u) \cap I(\ell_c) = \emptyset$.

Symmetrically, for $u \in K$ and $d \in Y$, $I(u) \cap I(r_d) \neq \emptyset \iff y_u \le d$. To obtain pairwise distinct endpoints, sort the $2|V|$ endpoint events $(l(v), 0, v)$ and $(r(v), 1, v)$ lexicographically and replace each endpoint by its rank in $\{0, \dots, 2|V| - 1\}$. Because two closed intervals $[l_1, r_1], [l_2, r_2]$ intersect iff $\max(l_1, l_2) \le \min(r_1, r_2)$, placing all left-endpoint events before right-endpoint events at equal coordinates preserves every intersection and non-intersection while making all $2|V|$ endpoints strictly distinct (and $l'(v) < r'(v)$ since $l(v) < r(v)$).

For (3), $K$ is a clique, every vertex of $L \cup R$ is adjacent to $u_0 \in K$, and $L \cup R$ is nonempty and independent (so two vertices in $L \cup R$ have distance $2$ via $u_0$, and every non-adjacent pair $(u, \ell_c)$ or $(u, r_d)$ has distance $2$ via $u_0$). Thus $\mathrm{diam}(G(\mathcal{S})) = 2$. $\square$

---

## 2. Construction of $G(\Phi)$

Let $\Phi$ be any `2-SAT` formula on variables $w_0, \dots, w_{n-1}$ ($n \ge 1$) and clauses $C_0, \dots, C_{m-1}$ ($m \ge 1$), where each clause is $C_j = (\ell_{j,0} \vee \ell_{j,1})$ with two distinct variables $v_{j,0} \neq v_{j,1}$ and polarities $p_{j,0}, p_{j,1} \in \{\mathrm{TRUE}, \mathrm{FALSE}\}$. (For Theorem 1 we apply this construction to $\Phi = \Phi_H$ defined above, indexing the variables $\{x_v, z_v : v \in V_H\}$ as $w_0, \dots, w_{2n_H - 1}$ and the clauses $\{C_e : e \in E_H\} \cup \{C_{v,0}, C_{v,1} : v \in V_H\}$ as $C_0, \dots, C_{m_H + 2n_H - 1}$.)

Set
$$M_0 := m + 4, \qquad q_x := m + 2, \qquad q_y := M_0 + n + 2m.$$
Every cell index $t \in \mathbb{Z}_{\ge 0}$ corresponds to the coordinate block $[10t, 10t + 9]$, with forced cut $f_t^x = 10t + 9$ (in $X$) and $f_t^y = 10t + 9$ (in $Y$). Define the **active cells**:
$$A := \{1, \dots, m\} \cup \{M_0, \dots, M_0 + n - 1\}.$$

### 2.1 Non-forced cuts ($X_{\mathrm{nf}}, Y_{\mathrm{nf}}$) and Gadget Points ($Q_1$)

1. **Variable gadgets ($0 \le i < n$):** Put two non-forced $y$-cuts in cell $i_y = M_0 + i$ (with $y_b = 10 i_y$):
   $$F_i := y_b + 2, \qquad T_i := y_b + 5 \quad \text{into } Y_{\mathrm{nf}}.$$
   Add **two pairwise-disjoint variable forcing pairs** in the distinct forced $x$-cells $0$ and $m + 1$:
   $$a_{i,0} = (4, y_b + 1),\; b_{i,0} = (4, y_b + 7), \qquad a_{i,1} = (10(m+1) + 4, y_b + 1),\; b_{i,1} = (10(m+1) + 4, y_b + 7).$$
   Notice that for each $s \in \{0, 1\}$, the unique cuts in $X \cup Y$ separating $a_{i,s}$ from $b_{i,s}$ are $\{F_i, T_i\}$.

2. **Clause gadgets ($0 \le j < m$):** Put two non-forced $x$-cuts in cell $i_x = 1 + j$ (with $x_b = 10 i_x$):
   $$u_{j,0} := x_b + 2, \qquad u_{j,1} := x_b + 5 \quad \text{into } X_{\mathrm{nf}}.$$
   For each literal index $r \in \{0, 1\}$ with variable $v = v_{j,r}$, polarity $p = p_{j,r}$, and $y_b = 10(M_0 + v)$, add a literal pair $P_{j,r} = \{P_{j,r,0}, P_{j,r,1}\}$:
   - if $p = \mathrm{TRUE}$: $(y_{\mathrm{lo}}, y_{\mathrm{hi}}) = (y_b + 4, y_b + 6)$ (separated among $Y$ solely by $T_v$);
   - if $p = \mathrm{FALSE}$: $(y_{\mathrm{lo}}, y_{\mathrm{hi}}) = (y_b + 1, y_b + 3)$ (separated among $Y$ solely by $F_v$);
   - $(x_{\mathrm{lo}}, x_{\mathrm{hi}}) = (x_b + 1, x_b + 3)$ if $r = 0$, or $(x_b + 4, x_b + 6)$ if $r = 1$ (separated among $X$ solely by $u_{j,r}$).

   Thus $P_{j,r}$ is separated among all cuts in $X \cup Y$ solely by $\{u_{j,r},\, h(\ell_{j,r})\}$, where $h(\ell_{j,r}) = T_v$ if $p = \mathrm{TRUE}$ and $F_v$ if $p = \mathrm{FALSE}$.

   In addition, add **two pairwise-disjoint clause pairs** $Q_{j,0}, Q_{j,1}$ in the distinct forced $y$-cells $M_0 + n + 2j$ and $M_0 + n + 2j + 1$:
   $$Q_{j,s,0} = (x_b + 1,\; 10(M_0 + n + 2j + s) + 4), \qquad Q_{j,s,1} = (x_b + 7,\; 10(M_0 + n + 2j + s) + 4) \quad (s \in \{0, 1\}).$$
   Each $Q_{j,s}$ is separated among all cuts in $X \cup Y$ solely by $\{u_{j,0}, u_{j,1}\}$.

Every point of $Q_1$ lies in an $x$-cell $i_x \in \{0, \dots, m + 1\}$ and a $y$-cell $i_y \in \{M_0, \dots, M_0 + n + 2m - 1\}$, so **$i_y - i_x \ge M_0 - (m + 1) = 3$**.

### 2.2 Gap-Separating Twin Pairs ($Q_2, Q_4$)

Let $X_{Q_1} = \{10t + 9 : 0 \le t < q_x\} \cup X_{\mathrm{nf}}$ and $Y_{Q_1} = \{10s + 9 : 0 \le s < q_y\} \cup Y_{\mathrm{nf}}$, sorted as $c_0 < c_1 < \dots < c_{\alpha - 1}$ and $d_0 < d_1 < \dots < d_{\beta - 1}$. Define gap representatives:
$$X_{\mathrm{rep}} := [c_0 - 1, c_1, c_2, \dots, c_{\alpha - 1}], \qquad Y_{\mathrm{rep}} := [d_0 - 1, d_1, d_2, \dots, d_{\beta - 1}].$$
(Thus the $0$-th representative lies strictly in $(-\infty, c_0]$, and the $k$-th lies in $(c_{k-1}, c_k]$ for $k \ge 1$; note $c_0 - 1 = 8 \ge 0$ and $d_0 - 1 = 8 \ge 0$.)

Set $Y_{\mathrm{start}} := q_y + 2$, $X_{\mathrm{start}} := q_y + 2$, and
$$F := \max\bigl(Y_{\mathrm{start}} + |X_{\mathrm{rep}}|,\; X_{\mathrm{start}} + |Y_{\mathrm{rep}}|\bigr) + 1.$$
- For each $0 \le k < |X_{\mathrm{rep}}|$, place a **true-twin pair** $\mathrm{TX}_k$ (two points with identical coordinates) at $(X_{\mathrm{rep}}[k],\; 10(Y_{\mathrm{start}} + k) + 4)$. (Its cell satisfies $i_y - i_x \ge (q_y + 2) - q_x \ge 3$.)
- For each $0 \le r < |Y_{\mathrm{rep}}|$, place a **true-twin pair** $\mathrm{TY}_r$ at $(10(X_{\mathrm{start}} + r) + 4,\; Y_{\mathrm{rep}}[r])$. (Its cell satisfies $i_x - i_y \ge (q_y + 2) - q_y + 1 = 3$.)
- Place two **boundary true-twin pairs** $T_X^{\mathrm{last}}$ at $(10F + 4, 4)$ and $T_Y^{\mathrm{last}}$ at $(4, 10F + 4)$. (Since $F \ge 5$, $|i_y - i_x| = F \ge 5 \ge 3$.)

### 2.3 Locked Forced-Cut Staircase ($\mathrm{ST}$)

Set the forced cuts $F_x := \{10t + 9 : 0 \le t < F\}$ and $F_y := \{10s + 9 : 0 \le s < F\}$, and set
$$X := F_x \cup X_{\mathrm{nf}}, \qquad Y := F_y \cup Y_{\mathrm{nf}}.$$
For each $t \in \{0, \dots, F - 1\}$, define
$$\ell_t := \begin{cases} 10t + 8 & \text{if } t = 0 \text{ or } t \in A, \\ 10(t - 1) + 10 & \text{otherwise}, \end{cases} \qquad h_t := 10t + 10,$$
and the $2 \times 2$ block $B_t := \{(\ell_t, \ell_t), (h_t, \ell_t), (\ell_t, h_t), (h_t, h_t)\}$. Let $\mathrm{ST}_{\mathrm{raw}} := \bigcup_{t=0}^{F-1} B_t$. Promote each distinct lower-left diagonal corner $(\ell_t, \ell_t)$ ($0 \le t < F$) to a **true-twin pair** (keeping all remaining points of $\mathrm{ST}_{\mathrm{raw}}$, including the final upper-right corner $(h_{F-1}, h_{F-1})$, as single points).

Let $\mathcal{T}$ be the set of all true-twin pairs (all diagonal staircase twins, all $\mathrm{TX}_k$, all $\mathrm{TY}_r$, $T_X^{\mathrm{last}}$, and $T_Y^{\mathrm{last}}$), and define:
$$G(\Phi) := G(P, X, Y), \qquad \mathrm{BASE}(\Phi) := 2F + |\mathcal{T}|.$$

**Size and polynomial-time constructibility.** We have $F = O(n + m)$, $|X| = F + 2m = O(n + m)$, $|Y| = F + 2n = O(n + m)$, $|K| = O(n + m)$, and $|\mathcal{T}| = O(n + m)$, so $G(\Phi)$ has $O(n + m)$ vertices and is constructed in polynomial time. Moreover, every point of $\mathrm{ST}_{\mathrm{raw}}$ lies in forced-cut cells $(i_x, i_y)$ with $|i_y - i_x| \le 1$, whereas every point of $Q_1, Q_2, Q_4$, and $\{T_X^{\mathrm{last}}, T_Y^{\mathrm{last}}\}$ satisfies $|i_y - i_x| \ge 3$; hence $\mathrm{ST}_{\mathrm{raw}}$ is strictly separated from all other points by $F_x \cup F_y$. Also $(\ell_0, \ell_0) = (8, 8)$ satisfies $8 \le \min X = 9$ and $8 \le \min Y = 9$, so $\mathrm{diam}(G(\Phi)) = 2$ by Lemma 1(3).

---

## 3. Exact Lower Bound ($\ge \mathrm{BASE}(\Phi_H) + 4n_H + m_H + \tau(H)$)

**Lemma 2 (Locked Staircase Forcing Lemma).** Let $S_L \subseteq X$, $S_R \subseteq Y$, and $D \subseteq \mathrm{ST}_{\mathrm{raw}}$ be such that every pair of distinct points in $\mathrm{ST}_{\mathrm{raw}} \setminus D$ is separated by some cut in $S_L \cup S_R$. Let $r = |F_x \setminus S_L|$ and $s = |F_y \setminus S_R|$. Then
$$|S_L \cap F_x| + |S_R \cap F_y| + |D| \ge 2F,$$
with **strict inequality $\ge 2F + 1$** whenever $r + s \ge 1$.

*Proof.* Partition $\{0, \dots, F - 1\}$ into maximal contiguous runs $[a, b]$ such that $\{a+1, \dots, b\} \cap A = \emptyset$ (so $a \in \{0\} \cup A$). For any two distinct runs $[a, b], [a', b']$ with $b < a'$, we have $a' \in A$, so $\ell_{a'} = 10a' + 8 > 10b + 10 = h_b$. Thus the sets $C_{[a,b]} = \bigcup_{t=a}^b B_t$ are pairwise disjoint.

Inside a single run $[a, b]$, the $x$-coordinates appearing in $C = C_{[a,b]}$ are strictly increasing: $x_a = \ell_a < x_{a+1} = h_a < x_{a+2} = h_{a+1} < \dots < x_{b+1} = h_b$, and the $y$-coordinates are identical ($y_j = x_j$). For every $t \in [a, b]$:
- if $t = a$, then $(x_t, x_{t+1}) = (10a + 8, 10a + 10)$;
- if $t > a$, then $t \notin A$, so $(x_t, x_{t+1}) = (10(t - 1) + 10, 10t + 10)$.

Every non-forced cut in $X_{\mathrm{nf}} \cup Y_{\mathrm{nf}}$ has coordinate $10c + 2$ or $10c + 5$ for some active cell $c \in A$, so **zero** cuts in $X_{\mathrm{nf}} \cup Y_{\mathrm{nf}}$ lie in $(x_t, x_{t+1})$ for any $t \in [a, b]$. Consequently, two points of $C$ sharing a row $y_j$ (resp. column $x_j$) with consecutive indices $t, t+1$ are separated by $S_L \cup S_R$ if and only if $f_t^x \in S_L$ (resp. $f_t^y \in S_R$).

For each run $C = C_{[a,b]}$, let $r_C = |\{t \in [a, b] : f_t^x \notin S_L\}|$, $s_C = |\{t \in [a, b] : f_t^y \notin S_R\}|$, and $D_C = D \cap C$. Write $M_x = \{t \in [a, b] : f_t^x \notin S_L\}$ and $M_y = \{t \in [a, b] : f_t^y \notin S_R\}$.
For each $j \in \{a, \dots, b + 1\}$, the points of $C$ in row $y_j$ form a contiguous sequence of indices $\{j-1, j, j+1\} \cap [a, b+1]$; deleting from $D_C \cap \mathrm{row}_j$ must break every adjacent pair merged by a missing cut, giving
$$|D_C \cap \mathrm{row}_j| \ge \mathbf{1}_{j-1 \in M_x} + \mathbf{1}_{j \in M_x}.$$
(This holds for $0, 1$, or $2$ missing cuts among $\{j-1, j\}$: $1$ missing cut forces a merged pair needing $\ge 1$ deletion; $2$ missing cuts force all $3$ points $(x_{j-1}, y_j), (x_j, y_j), (x_{j+1}, y_j)$ into the same cell, needing $\ge 2$ deletions.) Summing over all $j \in \{a, \dots, b + 1\}$ counts each $t \in M_x$ twice (in rows $t$ and $t+1$), so $\sum_j |D_C \cap \mathrm{row}_j| \ge 2 r_C$. Symmetrically, $\sum_j |D_C \cap \mathrm{col}_j| \ge 2 s_C$. Since each point of $C$ belongs to exactly one row and one column,
$$2|D_C| = \sum_j |D_C \cap \mathrm{row}_j| + \sum_j |D_C \cap \mathrm{col}_j| \ge 2r_C + 2s_C \implies |D_C| \ge r_C + s_C.$$

We now show $|D_C| \ge r_C + s_C + 1$ whenever $r_C + s_C \ge 1$. Suppose for contradiction that $|D_C| = r_C + s_C$ with $r_C + s_C \ge 1$. Then equality holds in every row and every column:
$$|D_C \cap \mathrm{row}_j| = \mathbf{1}_{j-1 \in M_x} + \mathbf{1}_{j \in M_x}, \qquad |D_C \cap \mathrm{col}_j| = \mathbf{1}_{j-1 \in M_y} + \mathbf{1}_{j \in M_y} \qquad \forall j \in [a, b+1].$$
Let $p := \min(M_x \cup M_y) \in [a, b]$, so $p - 1 \notin M_x \cup M_y$.
- **Case 1: $p \in M_x \setminus M_y$.** Then $|D_C \cap \mathrm{col}_p| = 0$, so $(x_p, y_p), (x_p, y_{p+1}) \notin D_C$. Since $p \in M_x$, $(x_p, y_p)$ merges with $(x_{p+1}, y_p)$ and $(x_p, y_{p+1})$ merges with $(x_{p+1}, y_{p+1})$, forcing $(x_{p+1}, y_p), (x_{p+1}, y_{p+1}) \in D_C$. Hence $|D_C \cap \mathrm{col}_{p+1}| \ge 2$, contradicting $\mathbf{1}_{p \in M_y} + \mathbf{1}_{p+1 \in M_y} \le 0 + 1 = 1$.
- **Case 2: $p \in M_y \setminus M_x$.** Symmetric (exchange rows and columns).
- **Case 3: $p \in M_x \cap M_y$.** Then $|D_C \cap \mathrm{row}_p| = 1$ and $|D_C \cap \mathrm{col}_p| = 1$. Because $p \in M_x \cap M_y$, all $4$ points of $B_p = \{(x_p, y_p), (x_{p+1}, y_p), (x_p, y_{p+1}), (x_{p+1}, y_{p+1})\}$ lie in the same cell, so $|D_C \cap B_p| \ge 3$. If $(x_p, y_p) \in D_C$, then the row/column budgets of $1$ exclude both $(x_{p+1}, y_p)$ and $(x_p, y_{p+1})$, leaving $|D_C \cap B_p| \le 2$, impossible. Thus $(x_p, y_p) \notin D_C$ and $(x_{p+1}, y_p), (x_p, y_{p+1}), (x_{p+1}, y_{p+1}) \in D_C$. Now $(x_p, y_{p+1}), (x_{p+1}, y_{p+1}) \in D_C$ gives $|D_C \cap \mathrm{row}_{p+1}| \ge 2$, forcing $p + 1 \le b$, $p + 1 \in M_x$, and $(x_{p+2}, y_{p+1}) \notin D_C$. Symmetrically, $|D_C \cap \mathrm{col}_{p+1}| \ge 2$ forces $p + 1 \in M_y$ and $(x_{p+1}, y_{p+2}) \notin D_C$. Since $p + 1 \in M_x \cap M_y$, the two surviving points $(x_{p+2}, y_{p+1})$ and $(x_{p+1}, y_{p+2})$ lie in the same cell — contradiction!

Summing over all runs $C$ (note $r = \sum_C r_C$, $s = \sum_C s_C$, $|D| = \sum_C |D_C|$) yields $|S_L \cap F_x| + |S_R \cap F_y| + |D| = 2F - (r + s) + |D| \ge 2F$, with strict inequality whenever $r + s \ge 1$. $\square$

---

**Lemma 3 (Soundness for `LD`, `OLD`, and `MD`).** When $\Phi = \Phi_H$ arises from a simple graph $H = (V_H, E_H)$ ($n_H = |V_H| \ge 1$, $m_H = |E_H| \ge 1$, $n = 2n_H$, $m = m_H + 2n_H$), any valid `LD`, `OLD`, or `MD` set $S$ of $G(\Phi_H)$ satisfies
$$|S| \ge \mathrm{BASE}(\Phi_H) + 4n_H + m_H + \tau(H).$$

*Proof.* Write $S = S_K \sqcup S_L \sqcup S_R$ with $S_K \subseteq K$, $S_L \subseteq X$, $S_R \subseteq Y$.

**Step 1 (Twin pairs).** Let $\{u, v\} \in \mathcal{T}$ be any true-twin pair ($uv \in E$ and $N[u] = N[v]$).
- Under `LD`: if $u, v \notin S$, then $N(u) \cap S = (N[u] \setminus \{u, v\}) \cap S = (N[v] \setminus \{u, v\}) \cap S = N(v) \cap S$, contradiction.
- Under `OLD`: if $u, v \notin S$, then $N(u) \cap S = N(v) \cap S$, contradiction.
- Under `MD`: by Lemma 1(3), $d(w, u) = 2 - \mathbf{1}_{wu \in E} = 2 - \mathbf{1}_{wv \in E} = d(w, v)$ for every $w \in V \setminus \{u, v\}$, so $u$ and $v$ cannot be resolved unless $\{u, v\} \cap S \neq \emptyset$.

Thus $|S_K \cap \{u, v\}| \ge 1$ for every $\{u, v\} \in \mathcal{T}$. Pick one vertex $u_\tau \in S_K \cap \tau$ from each twin pair $\tau \in \mathcal{T}$, and let $T_{\mathrm{chosen}} = \{u_\tau : \tau \in \mathcal{T}\}$ ($|T_{\mathrm{chosen}}| = |\mathcal{T}|$) and $D := S_K \setminus T_{\mathrm{chosen}}$.

**Step 2 (Point separation of $P_{\mathrm{rep}} := K \setminus T_{\mathrm{chosen}}$).** Notice that $P_{\mathrm{rep}}$ contains all points of $Q_1$, all non-diagonal points of $\mathrm{ST}_{\mathrm{raw}}$, and the remaining copy of every diagonal corner twin in $\mathrm{ST}_{\mathrm{raw}}$ — hence an exact bijection with all of $Q_1 \sqcup \mathrm{ST}_{\mathrm{raw}}$ (plus copies of $\mathrm{TX}, \mathrm{TY}, T_X^{\mathrm{last}}, T_Y^{\mathrm{last}}$). Let $u, v \in P_{\mathrm{rep}} \setminus D = K \setminus S_K$ be distinct.
- Since $K$ is a clique, every $w \in S_K$ is adjacent to both $u$ and $v$ (and at distance $1$ from both).
- Therefore, under `LD`, `OLD`, and `MD` alike (using Lemma 1(3) for `MD`), $u$ and $v$ must be distinguished by some vertex in $S_L \cup S_R$, i.e., some cut in $S_L \cup S_R$ separates $(x_u, y_u)$ from $(x_v, y_v)$.

**Step 3 (Disjoint cost accounting, immune to double-buying).** Define the pairwise-disjoint subsets of $S_L \cup S_R \cup D$ (identifying each diagonal twin in $\mathrm{ST}_{\mathrm{raw}}$ with its unique copy in $P_{\mathrm{rep}}$):
- $S_{\mathrm{st}} = (S_L \cap F_x) \cup (S_R \cap F_y) \cup (D \cap \mathrm{ST}_{\mathrm{raw}})$, so $|S_{\mathrm{st}}| \ge 2F$ by Lemma 2;
- for each variable $w$ of $\Phi_H$ (i.e., $w \in \{x_v, z_v : v \in V_H\}$): $S_w^{\mathrm{var}} = (S_R \cap \{F_w, T_w\}) \cup (D \cap \{a_{w,0}, b_{w,0}, a_{w,1}, b_{w,1}\})$;
- for each clause $C$ of $\Phi_H$: $S_C^{\mathrm{cl}} = (S_L \cap \{u_{C,0}, u_{C,1}\}) \cup (D \cap (P_{C,0} \cup P_{C,1} \cup Q_{C,0} \cup Q_{C,1}))$.

Note the basic lower bounds for every variable $w$ and every clause $C = (\ell_0 \vee \ell_1)$:
- **Variable bound:** $\{a_{w,0}, b_{w,0}\}$ and $\{a_{w,1}, b_{w,1}\}$ are two pairwise vertex-disjoint pairs each separated solely by $\{F_w, T_w\}$. Hence **$|S_w^{\mathrm{var}}| \ge 1$ always**, and **$|S_w^{\mathrm{var}}| \ge 2$ whenever $|S_R \cap \{F_w, T_w\}| \in \{0, 2\}$** (if size $0$, both pairs require deletions; if size $2$, both $F_w$ and $T_w$ lie in $S_R$).
- **Clause bound:** $Q_{C,0}$ is separated solely by $\{u_{C,0}, u_{C,1}\}$, so **$|S_C^{\mathrm{cl}}| \ge 1$ always**. Moreover, if neither $h(\ell_0)$ nor $h(\ell_1)$ lies in $S_R$, then the three **pairwise vertex-disjoint** pairs $P_{C,0}, P_{C,1}, Q_{C,0}$ must all be hit by $S_C^{\mathrm{cl}}$ ($P_{C,0}$ by $\{u_{C,0}\} \cup (D \cap P_{C,0})$, $P_{C,1}$ by $\{u_{C,1}\} \cup (D \cap P_{C,1})$, $Q_{C,0}$ by $\{u_{C,0}, u_{C,1}\} \cup (D \cap Q_{C,0})$). No single element of $S_C^{\mathrm{cl}}$ hits all three (each deletion hits at most one pair; $u_{C,0}$ misses $P_{C,1}$; $u_{C,1}$ misses $P_{C,0}$). Hence **$|S_C^{\mathrm{cl}}| \ge 2$ whenever $h(\ell_0), h(\ell_1) \notin S_R$**.

Now define a vertex subset $C_0 := \{v \in V_H : T_{x_v} \in S_R\} \subseteq V_H$, and group the variable and penalty-clause blocks by vertex $v \in V_H$:
$$S_v^{\mathrm{blk}} := S_{x_v}^{\mathrm{var}} \sqcup S_{z_v}^{\mathrm{var}} \sqcup S_{C_{v,0}}^{\mathrm{cl}} \sqcup S_{C_{v,1}}^{\mathrm{cl}}.$$
All $S_{\mathrm{st}}$, $S_v^{\mathrm{blk}}$ ($v \in V_H$), and $S_{C_e}^{\mathrm{cl}}$ ($e \in E_H$) are **pairwise disjoint**. We verify the exact bounds:
1. **For every $v \in V_H$: $|S_v^{\mathrm{blk}}| \ge 4 + \mathbf{1}_{v \in C_0}$.**
   - If $v \notin C_0$: the four basic bounds give $|S_v^{\mathrm{blk}}| \ge 1 + 1 + 1 + 1 = 4$.
   - If $v \in C_0$ (so $T_{x_v} \in S_R$):
     - if $F_{x_v} \in S_R$, then $|S_R \cap \{F_{x_v}, T_{x_v}\}| = 2 \implies |S_{x_v}^{\mathrm{var}}| \ge 2$, giving $|S_v^{\mathrm{blk}}| \ge 2 + 1 + 1 + 1 = 5$;
     - if $|S_R \cap \{F_{z_v}, T_{z_v}\}| \in \{0, 2\}$, then $|S_{z_v}^{\mathrm{var}}| \ge 2$, giving $|S_v^{\mathrm{blk}}| \ge 1 + 2 + 1 + 1 = 5$;
     - otherwise, $F_{x_v} \notin S_R$ and **exactly one** of $F_{z_v}, T_{z_v}$ lies in $S_R$:
       - if $S_R \cap \{F_{z_v}, T_{z_v}\} = \{T_{z_v}\}$, then for $C_{v,0} = (\neg x_v \vee \neg z_v)$ both $h(\neg x_v) = F_{x_v}$ and $h(\neg z_v) = F_{z_v}$ are absent from $S_R$, forcing $|S_{C_{v,0}}^{\mathrm{cl}}| \ge 2$ and $|S_v^{\mathrm{blk}}| \ge 1 + 1 + 2 + 1 = 5$;
       - if $S_R \cap \{F_{z_v}, T_{z_v}\} = \{F_{z_v}\}$, then for $C_{v,1} = (\neg x_v \vee z_v)$ both $h(\neg x_v) = F_{x_v}$ and $h(z_v) = T_{z_v}$ are absent from $S_R$, forcing $|S_{C_{v,1}}^{\mathrm{cl}}| \ge 2$ and $|S_v^{\mathrm{blk}}| \ge 1 + 1 + 1 + 2 = 5$.
2. **For every edge $e = \{u, v\} \in E_H$: $|S_{C_e}^{\mathrm{cl}}| \ge 1 + \mathbf{1}_{u \notin C_0 \wedge v \notin C_0}$.**
   - Since $C_e = (x_u \vee x_v)$ has $h(\ell_0) = T_{x_u}$ and $h(\ell_1) = T_{x_v}$, if $u, v \notin C_0$ then $T_{x_u}, T_{x_v} \notin S_R$, forcing $|S_{C_e}^{\mathrm{cl}}| \ge 2$.

Finally, let $U := \{e \in E_H : e \cap C_0 = \emptyset\}$ be the edges uncovered by $C_0$. Forming $C_1$ by adding one arbitrary endpoint of each edge in $U$ to $C_0$ yields a valid vertex cover of $H$ with $\tau(H) \le |C_1| \le |C_0| + |U|$. Summing over all disjoint groups gives
$$|S| \ge |\mathcal{T}| + 2F + \sum_{v \in V_H} (4 + \mathbf{1}_{v \in C_0}) + \sum_{e \in E_H} (1 + \mathbf{1}_{e \in U}) = \mathrm{BASE}(\Phi_H) + 4n_H + m_H + |C_0| + |U| \ge \mathrm{BASE}(\Phi_H) + 4n_H + m_H + \tau(H). \quad \square$$

---

## 4. Exact Completeness ($\le \mathrm{BASE}(\Phi_H) + 4n_H + m_H + \tau(H)$)

**Lemma 4 (Completeness for `LD`, `OLD`, and `MD`).** Given any truth assignment $\sigma$ to any `2-SAT` formula $\Phi$ (on $n$ variables and $m$ clauses with distinct variables per clause) satisfying $s = \mathrm{sat}(\sigma)$ clauses, define $S(\sigma) = S_K \sqcup S_L \sqcup S_R$ by:
- $S_K$: exactly one vertex (the first copy) from each true-twin pair in $\mathcal{T}$ ($|S_K| = |\mathcal{T}|$);
- $S_L$: all of $F_x$, plus for each clause $j$: $\{u_{j,1}\}$ if $\ell_{j,0}$ is true; $\{u_{j,0}\}$ if $\ell_{j,0}$ is false and $\ell_{j,1}$ is true; $\{u_{j,0}, u_{j,1}\}$ if both are false;
- $S_R$: all of $F_y$, plus for each variable $i$: $\{T_i\}$ if $\sigma(x_i) = \mathrm{TRUE}$, and $\{F_i\}$ if $\sigma(x_i) = \mathrm{FALSE}$.

Then $|S(\sigma)| = \mathrm{BASE}(\Phi) + n + 2m - s$, and $S(\sigma)$ is simultaneously a valid **`LD`**, **`OLD`**, and **`MD`** set of $G(\Phi)$. In particular, for $\Phi = \Phi_H$ and any vertex cover $C \subseteq V_H$ of size $|C| = \tau(H)$, setting $\sigma(x_v) := (v \in C)$ and $\sigma(z_v) := \mathrm{TRUE}$ satisfies all $m_H$ edge clauses and all $n_H$ clauses $C_{v,1}$, plus all $C_{v,0}$ with $v \notin C$ — i.e., $s = m - \tau(H)$ clauses — yielding size
$$\mathrm{BASE}(\Phi_H) + 2n_H + 2(m_H + 2n_H) - (m_H + 2n_H - \tau(H)) = \mathrm{BASE}(\Phi_H) + 4n_H + m_H + \tau(H).$$

*Proof.* First observe that because $\mathrm{diam}(G(\Phi)) = 2$ (Lemma 1(3)), any **`OLD`** set $S$ is automatically both an **`LD`** set (since $N(v) \cap S \subseteq N[v] \cap S$ for domination, and `OLD` separates all of $V$, hence $V \setminus S$) and an **`MD`** set (for distinct $u, v \in V$: if $u \in S$ then $d(u, u) = 0 \neq d(u, v)$; if $u, v \notin S$, then $N(u) \cap S \neq N(v) \cap S$ gives some $w \in S$ adjacent to exactly one of $u, v$, so $\{d(w, u), d(w, v)\} = \{1, 2\}$). Thus it suffices to verify that $S = S(\sigma)$ is a valid **`OLD`** set, i.e., the open neighborhoods $O(v) := N(v) \cap S$ are **nonempty** and **pairwise distinct** for all $v \in V$.

Recall that $S = S_K \sqcup S_L \sqcup S_R$, and write each signature as $O(v) = (O_K(v), O_L(v), O_R(v)) \in 2^{S_K} \times 2^{S_L} \times 2^{S_R}$.

1. **Every $O(v)$ is nonempty:**
   - Every $u \in K$ has $O_K(u) = S_K \setminus \{u\}$; since $|\mathcal{T}| \ge 2$, $|S_K| \ge 2$, so $O_K(u) \neq \emptyset$.
   - Every $\ell_c \in L$ sees at least one element of $S_K$: for $c \in X_{Q_1}$, $\ell_c$ sees $\mathrm{TX}_0$ (since $X_{\mathrm{rep}}[0] = c_0 - 1 < c_0 \le c$); for $c = f_t^x$ ($t \ge q_x$), $\ell_c$ sees the diagonal twin $(\ell_t, \ell_t)$ (since $\ell_t < f_t^x = c$).
   - Symmetrically, every $r_d \in R$ sees $\mathrm{TY}_0$ (if $d \in Y_{Q_1}$) or $(\ell_s, \ell_s)$ (if $d = f_s^y$, $s \ge q_y$).

2. **Separating vertices in $K$ from vertices in $K$:**
   - If $u \in S_K$ and $v \in K \setminus \{u\}$, then $O_K(u) = S_K \setminus \{u\} \neq O_K(v)$ (as $u \in O_K(v) \setminus O_K(u)$).
   - If $u, v \in K \setminus S_K$ are distinct, then $(x_u, y_u)$ and $(x_v, y_v)$ are separated by $S_L \cup S_R$ (so $(O_L(u), O_R(u)) \neq (O_L(v), O_R(v))$):
     - Points in $Q_1, Q_2, Q_4, \{T_X^{\mathrm{last}}, T_Y^{\mathrm{last}}\}$ satisfy $|i_y - i_x| \ge 3$ while points in $\mathrm{ST}_{\mathrm{raw}}$ satisfy $|i_y - i_x| \le 1$, so $F_x \cup F_y \subseteq S_L \cup S_R$ separates $\mathrm{ST}_{\mathrm{raw}}$ from all other groups, and separates $Q_1, Q_2, Q_4, \{T_X^{\mathrm{last}}, T_Y^{\mathrm{last}}\}$ from each other (they occupy disjoint forced-cut cells: $Q_1$ has $i_x < q_x, i_y < q_y$; $Q_2$ has $i_x < q_x, i_y \ge q_y + 2$; $Q_4$ has $i_x \ge q_y + 2, i_y < q_y$; $T_X^{\mathrm{last}}$ has $i_x = F, i_y = 0$; $T_Y^{\mathrm{last}}$ has $i_x = 0, i_y = F$).
     - Distinct points of $\mathrm{ST}_{\mathrm{raw}}$ occupy distinct forced-cut cells $(i_x, i_y)$ of $F_x \cup F_y$ (every corner $(\ell_t, \ell_t)$ has at most one copy in $K \setminus S_K$; when $t + 1 \notin A$, $\ell_{t+1} = h_t$ is shared, so all points of $\mathrm{ST}_{\mathrm{raw}}$ map injectively to distinct cells of $F_x \cup F_y$; and when $t + 1 \in A$, $h_t = 10t + 10$ and $\ell_{t+1} = 10(t+1) + 8$ are separated by the chosen cut in cell $t + 1$, since $S_L$ picks at least one of $\{u_{j,0}, u_{j,1}\}$ for every clause cell $t+1 \in \{1,\dots,m\}$ and $S_R$ picks one of $\{F_i, T_i\}$ for every variable cell $t+1 \in \{M_0,\dots,M_0+n-1\}$).
     - Distinct $\mathrm{TX}_k$ occupy distinct forced $y$-cells $Y_{\mathrm{start}} + k$; distinct $\mathrm{TY}_r$ occupy distinct forced $x$-cells $X_{\mathrm{start}} + r$.
     - Distinct points inside $Q_1$: $F_x \cup F_y$ separates all distinct gadget types and indices ($a_{i,0}$ in cell $(0, M_0+i)$, $a_{i,1}$ in cell $(m+1, M_0+i)$, $Q_{j,s}$ in cell $(1+j, M_0+n+2j+s)$, $P_{j,0}, P_{j,1}$ in cell $(1+j, M_0+v_{j,r})$ with $v_{j,0} \neq v_{j,1}$ so they lie in distinct $y$-cells). Inside each single pair:
       - $a_{i,s}, b_{i,s}$ are separated by the chosen cut in $\{F_i, T_i\} \cap S_R$;
       - $Q_{j,s,0}, Q_{j,s,1}$ are separated by the chosen cut(s) in $\{u_{j,0}, u_{j,1}\} \cap S_L$;
       - $P_{j,r,0}, P_{j,r,1}$ are separated either by $h(\ell_{j,r}) \in S_R$ (if $\ell_{j,r}$ is true) or by $u_{j,r} \in S_L$ (which is always added when $\ell_{j,r}$ is false).

3. **Separating vertices in $L$ from vertices in $L$, and $R$ from $R$:**
   - All vertices of $L \cup R$ have $O_L(v) = O_R(v) = \emptyset$, so we only need $O_K(v)$ pairwise distinct over $L \cup R$.
   - For two distinct cuts $c < c'$ in $X$:
     - If $c \in X_{Q_1}$: let $c'_{\mathrm{next}} \in X_{Q_1}$ be the immediate successor of $c$ in $X_{Q_1}$ (so $c < c'_{\mathrm{next}} \le c'$). Then the twin vertex of $\mathrm{TX}$ at coordinate $x = c'_{\mathrm{next}}$ lies in $S_K$, is adjacent to $\ell_{c'}$, and is non-adjacent to $\ell_c$.
     - If $c = f_t^x$ with $t \ge q_x$: then $t + 1 \le F$, so the diagonal corner twin $(\ell_{t+1}, \ell_{t+1})$ (if $t + 1 < F$) or boundary twin $T_X^{\mathrm{last}} = (10F + 4, 4)$ (if $t = F - 1$) lies in $S_K$, has $x > f_t^x = c$, and has $x \le f_{t+1}^x \le c'$ (since $t + 1 \ge q_x + 1$ is inactive, $\ell_{t+1} = 10t + 10 \le 10(t+1) + 9 = f_{t+1}^x$, and for $t = F - 1$ no $c' > f_{F-1}^x$ exists).
   - Symmetrically, for any two distinct cuts $d < d'$ in $Y$, either a $\mathrm{TY}_r$ twin (if $d \in Y_{Q_1}$) or a diagonal twin $(\ell_{s+1}, \ell_{s+1})$ (if $d = f_s^y, s \ge q_y$) lies in $S_K$ and separates $r_d$ from $r_{d'}$.

4. **Separating vertices in $L$ from vertices in $R$:**
   - Every $\ell_c \in L$ is non-adjacent to $T_X^{\mathrm{last}} = (10F + 4, 4)$ (since $c \le 10F - 1 < 10F + 4$) and adjacent to $T_Y^{\mathrm{last}} = (4, 10F + 4)$ (since $4 \le 9 \le c$).
   - Every $r_d \in R$ is adjacent to $T_X^{\mathrm{last}} = (10F + 4, 4)$ (since $4 \le 9 \le d$) and non-adjacent to $T_Y^{\mathrm{last}} = (4, 10F + 4)$ (since $d \le 10F - 1 < 10F + 4$).
   - Hence the chosen vertices of $T_X^{\mathrm{last}}, T_Y^{\mathrm{last}} \in S_K$ separate every $\ell_c \in L$ from every $r_d \in R$.

5. **Separating vertices in $K$ from vertices in $L \cup R$:**
   - Any $u \in K \setminus S_K$ has $O_K(u) = S_K$ (contains both $T_X^{\mathrm{last}}$ and $T_Y^{\mathrm{last}}$), whereas every $\ell_c \in L$ misses $T_X^{\mathrm{last}}$ and every $r_d \in R$ misses $T_Y^{\mathrm{last}}$.
   - Any $u \in S_K$ has $O_K(u) = S_K \setminus \{u\}$:
     - If $u$ is not the chosen copy of $T_X^{\mathrm{last}}$, then $T_X^{\mathrm{last}} \in O_K(u)$ while $T_X^{\mathrm{last}} \notin O_K(\ell_c)$ for all $\ell_c \in L$; if $u$ is the chosen copy of $T_X^{\mathrm{last}}$, then $r_{f_0^y} \in O_R(u)$ (since $y = 4 \le 9 = f_0^y$) while $O_R(\ell_c) = \emptyset$.
     - Symmetrically, if $u$ is not the chosen copy of $T_Y^{\mathrm{last}}$, then $T_Y^{\mathrm{last}} \in O_K(u) \setminus O_K(r_d)$; if $u$ is the chosen copy of $T_Y^{\mathrm{last}}$, then $\ell_{f_0^x} \in O_L(u)$ (since $x = 4 \le 9 = f_0^x$) while $O_L(r_d) = \emptyset$.

Therefore all $O(v)$ ($v \in V$) are nonempty and pairwise distinct, so $S(\sigma)$ is a valid `OLD` set — and hence also a valid `LD` set and `MD` set — of size $\mathrm{BASE}(\Phi) + n + 2m - s$. $\square$

---

## 5. Proof of Theorem 1

Combining Lemmas 1, 3, and 4: given any `Minimum Vertex Cover` instance $(H = (V_H, E_H), t)$ ($n_H \ge 1, m_H \ge 1$), form the `2-SAT` formula $\Phi_H$ ($n = 2n_H, m = m_H + 2n_H$), construct the diameter-$2$ split $\cap$ interval graph $G(\Phi_H)$ in polynomial time, and set $k := \mathrm{BASE}(\Phi_H) + 4n_H + m_H + t$. Then
$$\tau(H) \le t \iff \mathrm{LD}(G(\Phi_H)) \le k \iff \mathrm{OLD}(G(\Phi_H)) \le k \iff \mathrm{MD}(G(\Phi_H)) \le k.$$
Membership in $\mathsf{NP}$ is immediate for all three problems. $\square$

---

## Verification

Run:
```bash
.venv/bin/python -B -W error -u targets/fmnv-1405.2424-split-interval-ld-id-md/verify.py
```
`verify.py` uses pure Python `int` arithmetic plus `ortools` CP-SAT (AST-checked: zero floats, zero `ast.Div`) and certifies:
1. **Stage 1 (Lemma 2):** Exhaustively verifies the locked staircase bound and strict uniqueness across all $30$ configurations with $F \in \{1, 2, 3, 4\}$ and all active-cell subsets.
2. **Stage 2 (Lemmas 1 & 4):** Checks the split partition, explicit non-degenerate closed integer interval model, strict pairwise-distinct endpoint perturbation, strict diameter $2$, true-twin property, and all $2^n$ truth-assignment witnesses across all $3$ modes (`LD`, `OLD`, `MD`) on `SAT1`, `XOR2`, `UNSAT2`, `SAT3`, `MIX3`, and $3$ random $3$-variable instances.
3. **Stage 3 (Lemma 3):** Proves exact zero-prefix `INFEASIBLE(<= want_core - 1)` (all cuts in $X, Y$ and all point deletions completely free) on the compact $Q_1 \sqcup \mathrm{ST}_{\mathrm{raw}}$ core geometry across `SAT1`, `XOR2`, and `SAT2`.
4. **Stage 4:** Verifies exact optimal `LD`, `OLD`, and `MD` solving directly on a minimal raw diameter-$2$ split $\cap$ interval graph ($N = 36$).
5. **Stage 5 (Double-Buy Immunity):** Exhaustively checks all $3^{2n_H}$ choices of $S_R \cap \{F_w, T_w\} \in \{\{F_w\}, \{T_w\}, \{F_w, T_w\}\}$ (including arbitrary double-buying) on `K2`, `P3`, `C3`, `C4`, `K13`, and `K4`, verifies full end-to-end $G(\Phi_H)$ witnesses (`LD`, `OLD`, `MD`) on `K2`, `P3`, and `C3`, and verifies the explicit double-bought $\{F_1, T_1\}$ solution on $G(\Phi_{P_3})$ achieves exactly $\mathrm{BASE} + 15 = \mathrm{OPT}$ (never beats $\tau(P_3) = 1$).

## Honest Scope Exclusions

- **`Identifying Code` (`ID`)** on split $\cap$ interval graphs is not settled here (true twins make `ID` infeasible, requiring a different $S_K$-forcing argument).
- **`split` $\cap$ `permutation`**, **`interval` $\cap$ `permutation`** (retracted in `1405.2424v3` L1406–1407), **unit interval**, and **bipartite permutation** graphs (`Idperfectgraph-algo.tex` L1405–1409) are not settled here.

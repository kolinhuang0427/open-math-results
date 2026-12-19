# Exact Equivalence at Level 3: $p_{\mathrm{han}}^{(3)}(G, w) = \mathrm{sa}^{(3)}(G, w) = \mathrm{ls}^{(1)}(G, w) = \max_{x \in \mathrm{OH}(G)} w^T x$

This proof settles the exact level-3 link between Handelman's hierarchy and the Lovász–Schrijver hierarchy asked in Laurent and Sun (`arXiv:1305.7319v2`, §5.2, L1658), proves sharpness of both the order $t = 3$ and the graph (vs. hypergraph) restriction under condition `(\ref{wedge0})` ($w_{ij} \ge \min\{w_i, w_j\}$), and yields $\mathrm{rk}(G, w) \le 3$ for all weighted graphs of treewidth at most $2$ (partially answering §6, L1715). The proof is completely self-contained.

---

## 1. Definitions and Notation

Let $G = (V, E)$ be a finite simple graph with $V = [n] = \{1, \dots, n\}$, let $w \in \mathbb{R}^V$, and let $(w_{ij})_{ij \in E}$ be edge weights. Let $0 \notin V$ be a fresh root vertex, and write $\widetilde{V} = V \cup \{0\}$.

Let $\mathcal{P}_t(V) = \{S \subseteq V : |S| \le t\}$. For a linear functional $L_y : \mathbb{R}[x]_{\le t} \to \mathbb{R}$ defined on square-free polynomials via $L_y(x^S) = y_S$ (with $y_\emptyset = 1$), the dual cone $H_t^*(V)$ consists of all $y \in \mathbb{R}^{\mathcal{P}_t(V)}$ such that $L_y(x^I (1 - x)^{T \setminus I}) \ge 0$ for every $T \subseteq V$ of size $|T| = t$ and every $I \subseteq T$. (For $n < t$, take $T = V$.) Recall from `arXiv:1305.7319v2` §3 and §5:

- **Handelman bound (order $t$):** with $p_{G, w}(x) = \sum_{i \in V} w_i x_i - \sum_{ij \in E} w_{ij} x_i x_j$,
  $$p_{\mathrm{han}}^{(t)}(G, w) = \max\Big\{\sum_{i \in V} w_i y_i - \sum_{ij \in E} w_{ij} y_{ij} : y \in H_t^*(V),\ y_\emptyset = 1\Big\}.$$
  *(By Lemma 4 of `arXiv:1305.7319v2`, the primal $\min\{\lambda : \lambda - p_{G,w} \in H_t\}$ equals this bounded, feasible dual LP.)*
- **Edge-ideal Sherali–Adams bound (order $t \ge 2$):**
  $$\mathrm{sa}^{(t)}(G, w) = \max\Big\{\sum_{i \in V} w_i y_i : y \in H_t^*(V),\ y_\emptyset = 1,\ y_S = 0\ \forall S \in \mathcal{P}_t(V)\text{ with }E(S) \ne \emptyset\Big\},$$
  where $E(S)$ denotes the set of edges of $G$ with both endpoints in $S$. Let $\mathrm{SA}^{(t)}(G) \subseteq [0, 1]^V$ be the projection of this feasible set onto the singleton coordinates $(y_i)_{i \in V}$.
  *(Strong LP duality holds since the primal $\min\{\lambda : \lambda - w^T x \in H_t + \langle x_i x_j : ij \in E \rangle_t + \mathcal{I}\}$ and the dual are both feasible and bounded, e.g. $y = 0$ on all nonempty $S$ is dual-feasible and $\lambda = \sum_{i : w_i > 0} w_i$ is primal-feasible; moreover $\langle x_i x_j : ij \in E \rangle_t + \mathcal{I}$ modulo $\mathcal{I}$ is precisely $\mathrm{span}\{x^S : S \in \mathcal{P}_t(V), E(S) \ne \emptyset\}$.)*
- **Lovász–Schrijver bound (order $1$):** with $\mathcal{FR}(G) = \{x \in [0, 1]^V : x_i + x_j \le 1\ \forall ij \in E\}$, $\mathcal{C}(G) = \{\lambda \binom{1}{x} : x \in \mathcal{FR}(G), \lambda \ge 0\} \subseteq \mathbb{R}^{\widetilde{V}}$, and
  $$\mathcal{M}(G) = \{Y \in \mathcal{S}_{\widetilde{V}} : Y_{ii} = Y_{0i}\ \forall i \in V,\ Y e_i, Y(e_0 - e_i) \in \mathcal{C}(G)\ \forall i \in V\},$$
  let $N(\mathcal{FR}(G)) = \{x \in \mathbb{R}^V : \binom{1}{x} = Y e_0 \text{ for some } Y \in \mathcal{M}(G),\ Y_{00} = 1\}$ (note the normalization $Y_{00} = 1$ is enforced by $\binom{1}{x} = Y e_0$), and $\mathrm{ls}^{(1)}(G, w) = \max_{x \in N(\mathcal{FR}(G))} w^T x$.
- **Odd-cycle polytope:**
  $$\mathrm{OH}(G) = \Big\{x \in [0, 1]^V : x_i + x_j \le 1\ (\forall ij \in E),\quad \sum_{i \in V(C)} x_i \le \frac{|C| - 1}{2}\ (\forall \text{ simple odd cycle } C \subseteq G)\Big\}.$$
  Here $|C| = |E(C)| = |V(C)|$.

Note that the **metric polytope** $\mathrm{MET}_m$ on a finite set $U$ ($|U| = m$) consists of all symmetric $d \in \mathbb{R}^{U \times U}$ with zero diagonal satisfying, for every triple of distinct $p, q, r \in U$:
$$d_{pq} \le d_{pr} + d_{qr} \qquad\text{and}\qquad d_{pq} + d_{pr} + d_{qr} \le 2. \tag{M}$$
Note that (M) automatically implies $0 \le d_{pq} \le 1$ for all distinct $p, q \in U$ (whenever $m \ge 3$): choosing any third element $r$, we have $2 d_{pq} = (d_{pq} - d_{pr} + d_{qr}) + (d_{pq} + d_{pr} - d_{qr}) \ge 0$ and $2 d_{pq} \le d_{pq} + (d_{pr} + d_{qr}) \le 2$.

---

## 2. Main Theorems

**Theorem A (Exact level-3 equivalence).** *Let $G = (V, E)$ be any finite simple graph.*
1. *(Polytope identity.)* $\mathrm{SA}^{(3)}(G) = N(\mathcal{FR}(G)) = \mathrm{OH}(G)$.
2. *(Handelman equality under `(\ref{wedge0})`.)* *For every $w \in \mathbb{R}^V$ and every edge weights $(w_{ij})_{ij \in E}$ satisfying $w_{ij} \ge \max\{0, \min\{w_i, w_j\}\}$ (in particular, for every $w \in \mathbb{R}_+^V$ and every edge weights satisfying `(\ref{wedge0})`, $w_{ij} \ge \min\{w_i, w_j\}$),*
   $$p_{\mathrm{han}}^{(3)}(G, w) = \mathrm{sa}^{(3)}(G, w) = \mathrm{ls}^{(1)}(G, w) = \max_{x \in \mathrm{OH}(G)} w^T x.$$

**Corollary B (Treewidth at most $2$).** *For every finite simple graph $G = (V, E)$ with $\mathrm{tw}(G) \le 2$, every $w \in \mathbb{R}_+^V$, and every edge weights satisfying `(\ref{wedge0})`, we have $p_{\mathrm{han}}^{(3)}(G, w) = \alpha(G, w)$, i.e., $\mathrm{rk}(G, w) \le 3$.*

**Theorem C (Sharpness of $t = 3$ and graph structure).**
1. *(Failure of `p_han^(4) = sa^(4)` under `(\ref{wedge0})`.)* Let $G = K_5 + p(2)$ be the $6$-vertex graph on $\{0, 1, 2, 3, 4, 5\}$ with clique edges on $\{0, 1, 2, 3, 4\}$ plus edges $\{0, 5\}, \{1, 5\}$, node weights $w = (1, 1, 1, 1, 1, 1/4)$, and `(\ref{wedge0})` edge weights $w_{ij} = \min\{w_i, w_j\}$. Then
   $$p_{\mathrm{han}}^{(4)}(G, w) = \frac{11}{8} = 1.375 \;>\; \frac{43}{32} = 1.34375 = \mathrm{sa}^{(4)}(G, w).$$
2. *(Failure of `p_han^(3) = sa^(3)` for mixed hypergraphs under `(\ref{wedge1})` and $w = \mathbf{1}$.)* Let $H_2$ be the hypergraph on $\{0, 1, 2, 3\}$ with hyperedges $E(H_2) = \{\{0, 1\}, \{0, 2, 3\}, \{1, 2, 3\}\}$, unit node weights $w = (1, 1, 1, 1)$, and unit hyperedge weights $w_e = 1 = \max_{i \in e} w_i$. Then
   $$p_{\mathrm{han}}^{(3)}(H_2, \mathbf{1}) = \frac{7}{3} \;>\; 2 = \mathrm{sa}^{(3)}(H_2, \mathbf{1}).$$

---

## 3. Proofs

### Lemma 1 (Bijection between $H_3^*(V)$ and $\mathrm{MET}_{n+1}$)
Assume $n = |V| \ge 2$. The affine map
$$d_{0, i} = y_i \quad (i \in V), \qquad d_{i, j} = y_i + y_j - 2 y_{ij} \quad (i \ne j \in V)$$
(with inverse $y_i = d_{0, i}$ and $y_{ij} = \frac{1}{2}(d_{0, i} + d_{0, j} - d_{i, j})$) is a bijection between the projection of $\{y \in H_3^*(V) : y_\emptyset = 1\}$ onto coordinates $(y_i, y_{ij})$ and the metric polytope $\mathrm{MET}_{n+1}$ on $\widetilde{V} = \{0\} \cup V$.

*Proof.* When $n = 2$ ($V = \{1, 2\}$), $H_3^*(V) = H_2^*(V)$ consists of the four inequalities $y_{12} \ge 0$, $y_1 - y_{12} \ge 0$, $y_2 - y_{12} \ge 0$, $1 - y_1 - y_2 + y_{12} \ge 0$. Under $d_{01} = y_1, d_{02} = y_2, d_{12} = y_1 + y_2 - 2 y_{12}$, these become $d_{12} \le d_{01} + d_{02}$, $d_{02} \le d_{01} + d_{12}$, $d_{01} \le d_{02} + d_{12}$, and $d_{01} + d_{02} + d_{12} \le 2$, which is literally $\mathrm{MET}_3$.

When $n \ge 3$, fix a triple $T = \{i, j, k\} \subseteq V$. The eight nonnegativity constraints $L_y(x^I (1 - x)^{T \setminus I}) \ge 0$ for $I \subseteq T$ are equivalent to the following lower and upper bounds on the single variable $y_{ijk}$:
- Lower bounds ($\mathrm{LB}$):
  1. $0$ (from $I = T$),
  2. $y_{ij} + y_{ik} - y_i$ (from $I = \{i\}$),
  3. $y_{ij} + y_{jk} - y_j$ (from $I = \{j\}$),
  4. $y_{ik} + y_{jk} - y_k$ (from $I = \{k\}$).
- Upper bounds ($\mathrm{UB}$):
  1. $y_{ij}$ (from $I = \{i, j\}$),
  2. $y_{ik}$ (from $I = \{i, k\}$),
  3. $y_{jk}$ (from $I = \{j, k\}$),
  4. $1 - y_i - y_j - y_k + y_{ij} + y_{ik} + y_{jk}$ (from $I = \emptyset$).

*(Check: expanding $L_y((1-x_i)(1-x_j)(1-x_k)) = 1 - y_i - y_j - y_k + y_{ij} + y_{ik} + y_{jk} - y_{ijk} \ge 0$ gives UB 4; expanding $L_y(x_i(1-x_j)(1-x_k)) = y_i - y_{ij} - y_{ik} + y_{ijk} \ge 0$ gives LB 2; expanding $L_y(x_i x_j(1-x_k)) = y_{ij} - y_{ijk} \ge 0$ gives UB 1; expanding $L_y(x_i x_j x_k) = y_{ijk} \ge 0$ gives LB 1.)*

Since each variable $y_{ijk}$ appears **only** in the eight constraints for its own triple $T = \{i, j, k\}$, a valid choice of all $(y_{ijk})$ exists if and only if $\max(\mathrm{LB}) \le \min(\mathrm{UB})$ holds for every triple $T = \{i, j, k\}$. Checking all $4 \times 4 = 16$ pairs (up to permutation of $i, j, k$):
- $0 \le y_{ij} \iff d_{ij} \le d_{0i} + d_{0j}$;
- $0 \le 1 - y_i - y_j - y_k + y_{ij} + y_{ik} + y_{jk} \iff d_{ij} + d_{ik} + d_{jk} \le 2$;
- $y_{ij} + y_{ik} - y_i \le y_{ij} \iff y_{ik} \le y_i \iff d_{0k} \le d_{0i} + d_{ik}$ (and similarly $y_{ij} + y_{ik} - y_i \le y_{ik} \iff d_{0j} \le d_{0i} + d_{ij}$);
- $y_{ij} + y_{ik} - y_i \le y_{jk} \iff d_{jk} \le d_{ij} + d_{ik}$;
- $y_{ij} + y_{ik} - y_i \le 1 - y_i - y_j - y_k + y_{ij} + y_{ik} + y_{jk} \iff y_j + y_k - y_{jk} \le 1 \iff d_{0j} + d_{0k} + d_{jk} \le 2$.

These are precisely the four inequalities (M) for every triple in $\{0, i, j, k\}$. Taking the conjunction over all triples $T \subseteq V$ yields exactly $\mathrm{MET}_{n+1}$. Moreover, if $y_{ij} = 0$ for an edge $ij \in E$, then UB 1 and LB 1 force $0 \le y_{ijk} \le y_{ij} = 0$, so $y_{ijk} = 0$ automatically for every triple containing an edge. $\square$

---

### Lemma 2 (Metric Shrinking Lemma — `clip_d`)
Let $n \ge 2$, let $d \in \mathrm{MET}_{n+1}$ on $\widetilde{V} = \{0\} \cup [n]$, and let $y_i = d_{0, i}$, $y_{ij} = \frac{1}{2}(d_{0, i} + d_{0, j} - d_{i, j}) \ge 0$. Fix any distinct $a, b \in [n]$, and set
$$s_0 := d_{0, a} - y_{ab} = \frac{d_{0, a} - d_{0, b} + d_{a, b}}{2}, \qquad s_b := d_{a, b} + y_{ab} = s_0 + d_{0, b} = \frac{d_{0, a} + d_{0, b} + d_{a, b}}{2}.$$
Define a symmetric zero-diagonal function $d'$ on $\widetilde{V} \times \widetilde{V}$ by:
- $d'_{p, q} := d_{p, q}$ for all $p, q \in \widetilde{V} \setminus \{a\}$,
- $d'_{0, a} := s_0$ and $d'_{a, b} := s_b$,
- for every $k \in [n] \setminus \{a, b\}$,
  $$d'_{a, k} := \min\{U_k,\ M_k\},$$
  where
  $$U_k := \min\big\{d_{0, k} + s_0,\;\; 2 - d_{0, k} - s_0,\;\; d_{b, k} + s_b,\;\; 2 - d_{b, k} - s_b\big\},$$
  $$M_k := \max\big\{d_{a, k},\;\; |d_{0, k} - s_0|,\;\; |d_{b, k} - s_b|\big\}.$$

Then $d' \in \mathrm{MET}_{n+1}$, and the associated vector $y'$ satisfies:
1. $y'_a = y_a - y_{ab}$, and $y'_k = y_k$ for all $k \in [n] \setminus \{a\}$;
2. $y'_{ab} = 0$, and $y'_{ij} = y_{ij}$ for all distinct $i, j \in [n] \setminus \{a\}$;
3. $y'_{ak} \le y_{ak}$ for all $k \in [n] \setminus \{a, b\}$.

*Proof.* First observe from (M) on $\{0, a, b\}$ that $0 \le s_0 \le d_{0, a} \le 1$ (since $y_{ab} \ge 0$), $0 \le d_{0, b} \le 1$, $s_b = s_0 + d_{0, b} \ge 0$, and $s_b \le 1$ (by perimeter $\le 2$ on $\{0, a, b\}$). Also $s_0 + s_b = 2 s_b - d_{0, b} \le 2 - d_{0, b}$ and $s_0 + s_b \ge s_b - s_0 = d_{0, b}$.

**Verification of (1)–(3).** Properties (1) and (2) follow immediately from the definitions: $y'_a = d'_{0, a} = d_{0, a} - y_{ab} = y_a - y_{ab}$, $y'_k = d_{0, k} = y_k$ ($k \ne a$), $y'_{ij} = y_{ij}$ ($i, j \ne a$), and $y'_{ab} = \frac{1}{2}(s_0 + d_{0, b} - s_b) = 0$.

For (3), we have $y'_{ak} = \frac{1}{2}(s_0 + d_{0, k} - d'_{a, k}) = y_{ak} - \frac{1}{2}(y_{ab} + d'_{a, k} - d_{a, k})$, so $y'_{ak} \le y_{ak}$ is equivalent to $d'_{a, k} \ge d_{a, k} - y_{ab}$. Since $M_k \ge d_{a, k} \ge d_{a, k} - y_{ab}$ (as $y_{ab} \ge 0$), it suffices to check all four terms of $U_k$ are $\ge d_{a, k} - y_{ab}$:
- $(d_{0, k} + s_0) - (d_{a, k} - y_{ab}) = d_{0, k} + d_{0, a} - d_{a, k} \ge 0$ (triangle on $\{0, a, k\}$);
- $(2 - d_{0, k} - s_0) - (d_{a, k} - y_{ab}) = (2 - d_{0, k} - d_{0, a} - d_{a, k}) + 2 y_{ab} \ge 0$ (perimeter on $\{0, a, k\}$ and $y_{ab} \ge 0$);
- $(d_{b, k} + s_b) - (d_{a, k} - y_{ab}) = (d_{b, k} + d_{a, b} - d_{a, k}) + 2 y_{ab} \ge 0$ (triangle on $\{a, b, k\}$ and $y_{ab} \ge 0$);
- $(2 - d_{b, k} - s_b) - (d_{a, k} - y_{ab}) = 2 - d_{b, k} - d_{a, b} - d_{a, k} \ge 0$ (perimeter on $\{a, b, k\}$).

**Verification of $d' \in \mathrm{MET}_{n+1}$.** We check (M) on all four types of triples $\{p, q, r\} \subseteq \widetilde{V}$.

*Type 1: $a \notin \{p, q, r\}$.* All three entries equal those of $d$.

*Type 2: $\{p, q, r\} = \{0, a, b\}$.* We have $s_0, d_{0, b} \ge 0$, $s_b = s_0 + d_{0, b} \le 1$, hence all three triangle inequalities hold and $s_0 + d_{0, b} + s_b = 2 s_b \le 2$.

*Type 3: $\{p, q, r\} = \{u, a, k\}$ with $u \in \{0, b\}$ and $k \in [n] \setminus \{a, b\}$.* Writing $s_u = d'_{a, u}$, the inequalities $d'_{a, k} \le d_{u, k} + s_u$ and $d'_{a, k} + d_{u, k} + s_u \le 2$ hold by definition of $U_k$. For $d'_{a, k} \ge |d_{u, k} - s_u|$, since $M_k \ge |d_{u, k} - s_u|$ by definition, we check all four terms of $U_k$ against both $d_{u, k} - s_u$ and $s_u - d_{u, k}$. Let $v$ be the other element of $\{0, b\} \setminus \{u\}$:
- $d_{u, k} + s_u \ge |d_{u, k} - s_u|$ since $d_{u, k}, s_u \ge 0$;
- $2 - d_{u, k} - s_u \ge d_{u, k} - s_u$ (as $d_{u, k} \le 1$) and $2 - d_{u, k} - s_u \ge s_u - d_{u, k}$ (as $s_u \le 1$);
- $(d_{v, k} + s_v) - (d_{u, k} - s_u) = (s_0 + s_b) + (d_{v, k} - d_{u, k}) \ge d_{0, b} + d_{v, k} - d_{u, k} \ge 0$ (since $s_0 + s_b \ge d_{0, b}$ and triangle on $\{0, b, k\}$);
- $(d_{v, k} + s_v) - (s_u - d_{u, k}) = (d_{0, k} + d_{b, k}) + (s_v - s_u) \ge d_{0, b} + (s_v - s_u) \ge 0$ (triangle on $\{0, b, k\}$ and $s_v - s_u = \pm d_{0, b} \ge -d_{0, b}$);
- $(2 - d_{v, k} - s_v) - (d_{u, k} - s_u) = (2 - d_{0, k} - d_{b, k}) + (s_u - s_v) \ge d_{0, b} + (s_u - s_v) \ge 0$ (perimeter on $\{0, b, k\}$ and $s_u - s_v = \pm d_{0, b} \ge -d_{0, b}$);
- $(2 - d_{v, k} - s_v) - (s_u - d_{u, k}) = (2 - s_0 - s_b) + (d_{u, k} - d_{v, k}) \ge d_{0, b} + d_{u, k} - d_{v, k} \ge 0$ (since $2 - s_0 - s_b = 2 - 2 s_b + d_{0, b} \ge d_{0, b}$ and triangle on $\{0, b, k\}$).

*Type 4: $\{p, q, r\} = \{a, j, k\}$ with distinct $j, k \in [n] \setminus \{a, b\}$.* We check the three inequalities:

*(4a) $d'_{a, j} - d'_{a, k} \le d_{j, k}$ (and symmetrically with $j \leftrightarrow k$).* Each of the nine functions $x \mapsto d_{a, x}$, $d_{0, x} - s_0$, $s_0 - d_{0, x}$, $d_{b, x} - s_b$, $s_b - d_{b, x}$, $d_{0, x} + s_0$, $2 - d_{0, x} - s_0$, $d_{b, x} + s_b$, $2 - d_{b, x} - s_b$ satisfies $g(j) \le g(k) + d_{j, k}$ by the triangle inequality in $d$ on $\{a, j, k\}$, $\{0, j, k\}$, or $\{b, j, k\}$. Since pointwise $\max$ and $\min$ preserve this property, $d'_{a, j} \le d'_{a, k} + d_{j, k}$.

*(4b) $d'_{a, j} + d'_{a, k} \ge d_{j, k}$.* Since $d'_{a, x} = \min(U_x, M_x)$, it suffices to prove:
- $M_j + M_k \ge d_{j, k}$: indeed $M_j + M_k \ge d_{a, j} + d_{a, k} \ge d_{j, k}$ (triangle on $\{a, j, k\}$).
- $U_j + M_k \ge d_{j, k}$ (and symmetrically $M_j + U_k \ge d_{j, k}$): for each of the four terms in $U_j$, pair it with one term of $M_k$:
  - $(d_{0, j} + s_0) + (d_{0, k} - s_0) = d_{0, j} + d_{0, k} \ge d_{j, k}$ (triangle on $\{0, j, k\}$);
  - $(2 - d_{0, j} - s_0) + (s_0 - d_{0, k}) = 2 - d_{0, j} - d_{0, k} \ge d_{j, k}$ (perimeter on $\{0, j, k\}$);
  - $(d_{b, j} + s_b) + (d_{b, k} - s_b) = d_{b, j} + d_{b, k} \ge d_{j, k}$ (triangle on $\{b, j, k\}$);
  - $(2 - d_{b, j} - s_b) + (s_b - d_{b, k}) = 2 - d_{b, j} - d_{b, k} \ge d_{j, k}$ (perimeter on $\{b, j, k\}$).
- $U_j + U_k \ge d_{j, k}$: check all pairs of terms $f_{u, \sigma}(j) + f_{v, \tau}(k) \ge d_{j, k}$, where $f_{u, +}(x) = d_{u, x} + s_u$ and $f_{u, -}(x) = 2 - d_{u, x} - s_u$ for $u \in \{0, b\}$:
  - $u = v$, $(\sigma, \tau) = (+, +)$: $d_{u, j} + d_{u, k} + 2 s_u \ge d_{j, k}$ (triangle on $\{u, j, k\}$ and $s_u \ge 0$);
  - $u = v$, $(\sigma, \tau) = (-, -)$: $(2 - d_{u, j} - d_{u, k}) + 2(1 - s_u) \ge d_{j, k}$ (perimeter on $\{u, j, k\}$ and $s_u \le 1$);
  - $u = v$, $\sigma \ne \tau$: $2 + d_{u, j} - d_{u, k} \ge 2 - d_{j, k} \ge d_{j, k}$ (triangle on $\{u, j, k\}$ and $d_{j, k} \le 1$), and symmetrically with $j \leftrightarrow k$;
  - $u \ne v$, $(\sigma, \tau) = (+, +)$: $d_{u, j} + d_{v, k} + (s_0 + s_b) \ge d_{u, j} + d_{v, k} + d_{0, b} \ge d_{j, k}$ (as $s_0 + s_b \ge d_{0, b}$, and triangles on $\{u, j, k\}$ and $\{u, v, k\}$ give $d_{u, j} + d_{0, b} + d_{v, k} \ge d_{u, j} + d_{u, k} \ge d_{j, k}$);
  - $u \ne v$, $(\sigma, \tau) = (-, -)$: $(2 - s_0 - s_b) + (2 - d_{u, j} - d_{v, k}) \ge d_{0, b} + 2 - d_{u, j} - d_{v, k} \ge d_{j, k}$ (since $2 - s_0 - s_b \ge d_{0, b}$, and perimeter on $\{u, j, k\}$ plus triangle on $\{u, v, k\}$ give $d_{u, j} + d_{j, k} + d_{v, k} \le (d_{u, j} + d_{j, k} + d_{u, k}) + d_{0, b} \le 2 + d_{0, b}$);
  - $u \ne v$, $(\sigma, \tau) = (+, -)$: $(2 - d_{v, k}) + d_{u, j} + (s_u - s_v) \ge d_{j, k} + (d_{v, j} + d_{u, j}) + (s_u - s_v) \ge d_{j, k} + d_{0, b} + (s_u - s_v) \ge d_{j, k}$ (perimeter on $\{v, j, k\}$, triangle on $\{0, b, j\}$, and $s_u - s_v = \pm d_{0, b} \ge -d_{0, b}$), and symmetrically for $(-, +)$.

*(4c) $d'_{a, j} + d'_{a, k} + d_{j, k} \le 2$.* Let $m_j$ be a term of $M_j$ attaining $M_j$, and $m_k$ a term of $M_k$ attaining $M_k$, so $d'_{a, j} \le \min(U_j, m_j)$ and $d'_{a, k} \le \min(U_k, m_k)$.
- If $m_j = d_{a, j}$ and $m_k = d_{a, k}$: $d'_{a, j} + d'_{a, k} + d_{j, k} \le d_{a, j} + d_{a, k} + d_{j, k} \le 2$ (perimeter on $\{a, j, k\}$).
- If $m_j = d_{a, j}$ and $m_k \in \{d_{u, k} - s_u,\ s_u - d_{u, k}\}$ ($u \in \{0, b\}$), use the corresponding bound from $U_j$ on $d'_{a, j}$:
  - if $m_k = d_{u, k} - s_u$: $(d_{u, j} + s_u) + (d_{u, k} - s_u) + d_{j, k} = d_{u, j} + d_{u, k} + d_{j, k} \le 2$ (perimeter on $\{u, j, k\}$);
  - if $m_k = s_u - d_{u, k}$: $(2 - d_{u, j} - s_u) + (s_u - d_{u, k}) + d_{j, k} = 2 - (d_{u, j} + d_{u, k} - d_{j, k}) \le 2$ (triangle on $\{u, j, k\}$).
  The symmetric case $m_k = d_{a, k}$ is identical.
- If $m_j = \sigma_j (d_{u, j} - s_u)$ and $m_k = \sigma_k (d_{u, k} - s_u)$ for the same $u \in \{0, b\}$ and $\sigma_j, \sigma_k \in \{\pm 1\}$:
  - $(+, +)$: $(d_{u, j} + d_{u, k} + d_{j, k}) - 2 s_u \le 2 - 2 s_u \le 2$ (perimeter on $\{u, j, k\}$, $s_u \ge 0$);
  - $(-, -)$: $2 s_u - (d_{u, j} + d_{u, k} - d_{j, k}) \le 2 s_u \le 2$ (triangle on $\{u, j, k\}$, $s_u \le 1$);
  - $(+, -)$: $d_{u, j} - d_{u, k} + d_{j, k} \le 2 d_{u, j} \le 2$ (triangle on $\{u, j, k\}$, $d_{u, j} \le 1$), and symmetrically for $(-, +)$.
- If $m_j = \sigma_j (d_{0, j} - s_0)$ and $m_k = \sigma_k (d_{b, k} - s_b)$ (and symmetrically with $j \leftrightarrow k$):
  - $(+, +)$: $(d_{0, j} + d_{b, k} + d_{j, k}) - (s_0 + s_b) \le (d_{0, j} - d_{0, b}) + d_{b, k} + d_{j, k} \le d_{b, j} + d_{b, k} + d_{j, k} \le 2$ (as $s_0 + s_b \ge d_{0, b}$, triangle on $\{0, b, j\}$, perimeter on $\{b, j, k\}$);
  - $(-, -)$: $(s_0 + s_b) - d_{0, j} - d_{b, k} + d_{j, k} \le (2 - d_{0, b}) - d_{0, j} + (d_{j, k} - d_{b, k}) \le 2 + d_{b, j} - d_{0, b} - d_{0, j} \le 2$ (as $s_0 + s_b \le 2 - d_{0, b}$, triangles on $\{b, j, k\}$ and $\{0, b, j\}$);
  - $(+, -)$: $(s_b - s_0) + d_{0, j} + (d_{j, k} - d_{b, k}) \le d_{0, b} + d_{0, j} + d_{b, j} \le 2$ (as $s_b - s_0 = d_{0, b}$, triangle on $\{b, j, k\}$, perimeter on $\{0, b, j\}$);
  - $(-, +)$: $(s_0 - s_b) - d_{0, j} + d_{b, k} + d_{j, k} = -(d_{0, b} + d_{0, j}) + d_{b, k} + d_{j, k} \le -d_{b, j} + d_{b, k} + d_{j, k} \le 2 - 2 d_{b, j} \le 2$ (as $s_0 - s_b = -d_{0, b}$, triangle on $\{0, b, j\}$, perimeter on $\{b, j, k\}$).

This completes the proof that $d' \in \mathrm{MET}_{n+1}$. $\square$

---

### Lemma 3 (Self-Contained Metric Extension Lemma; cf. Barahona 1993)
Let $H = (U, E_H)$ be a finite simple graph, and let $x \in [0, 1]^{E_H}$. For any subgraph $S \subseteq H$ and any subset $F \subseteq E(S)$, define
$$\Phi_x(S, F) := \sum_{e \in F} (1 - x_e) + \sum_{e \in E(S) \setminus F} x_e \ge 0.$$
If $\Phi_x(C, F) \ge 1$ holds for every simple cycle $C$ of $H$ and every subset $F \subseteq E(C)$ of odd cardinality, then $x$ extends to a point $d \in \mathrm{MET}_{|U|}$ on $U$ (i.e., $d_e = x_e$ for all $e \in E_H$).

*Proof.* We induct on $\binom{|U|}{2} - |E_H|$. For the base case $E_H = \binom{U}{2}$, the hypothesis applied to each triangle $C = \{pq, pr, qr\}$ with $F = \{pq\}$ gives $(1 - x_{pq}) + x_{pr} + x_{qr} \ge 1$ (i.e., $x_{pq} \le x_{pr} + x_{qr}$), and with $F = C$ gives $(1 - x_{pq}) + (1 - x_{pr}) + (1 - x_{qr}) \ge 1$ (i.e., $x_{pq} + x_{pr} + x_{qr} \le 2$). Thus $x \in \mathrm{MET}_{|U|}$.

For the inductive step, pick a missing edge $f = uv \notin E_H$. Define
$$L := \max\Big\{0,\ \max_{(P, F_1)} \big(1 - \Phi_x(P, F_1)\big)\Big\}, \qquad U_0 := \min\Big\{1,\ \min_{(Q, F_2)} \Phi_x(Q, F_2)\Big\},$$
where $(P, F_1)$ runs over all simple $u$–$v$ paths $P$ in $H$ and all odd $F_1 \subseteq E(P)$, and $(Q, F_2)$ runs over all simple $u$–$v$ paths $Q$ in $H$ and all even $F_2 \subseteq E(Q)$ (with empty inner $\max$/$\min$ omitted if $u, v$ lie in different components).

Any value $x_f \in [L, U_0]$ keeps $x_f \in [0, 1]$ and satisfies every signed-cycle inequality in $H + f$: cycles avoiding $f$ are unchanged, while any simple cycle containing $f$ has the form $C = P \cup \{f\}$ for a simple $u$–$v$ path $P$ in $H$, and an odd subset $F \subseteq E(C)$ either satisfies $f \notin F$ (so $F$ is odd and $\Phi_x(C, F) = x_f + \Phi_x(P, F) \ge 1 \iff x_f \ge 1 - \Phi_x(P, F)$) or $f \in F$ (so $F \setminus \{f\}$ is even and $\Phi_x(C, F) = (1 - x_f) + \Phi_x(P, F \setminus \{f\}) \ge 1 \iff x_f \le \Phi_x(P, F \setminus \{f\})$).

Thus it suffices to prove $L \le U_0$. Since $\Phi_x \ge 0$, we immediately have $0 \le 1$, $0 \le \Phi_x(Q, F_2)$, and $1 - \Phi_x(P, F_1) \le 1$. For any $(P, F_1)$ ($|F_1|$ odd) and $(Q, F_2)$ ($|F_2|$ even), we need $\Phi_x(P, F_1) + \Phi_x(Q, F_2) \ge 1$. Consider the edge multiset $M = E(P) \uplus E(Q)$, calling a copy of an edge *flipped* if it comes from $F_1$ or $F_2$ (contributing $1 - x_e \ge 0$) and *unflipped* otherwise (contributing $x_e \ge 0$). The total number of flipped copies in $M$ is $|F_1| + |F_2|$, which is odd.
- If some edge $e \in E(P) \cap E(Q)$ has one flipped copy and one unflipped copy, those two copies contribute $(1 - x_e) + x_e = 1$, and all remaining copies contribute $\ge 0$, so $\Phi_x(P, F_1) + \Phi_x(Q, F_2) \ge 1$.
- Otherwise, every edge $e \in E(P) \cap E(Q)$ has two copies of the same label (both flipped or both unflipped). Removing all such duplicate pairs yields the simple graph $M'$ with edge set $E(P) \triangle E(Q)$, in which every vertex has even degree (since $P$ and $Q$ each have odd degree precisely at $u$ and $v$), and the number of flipped edges in $M'$ is $|F_1| + |F_2| - 2|F_1 \cap F_2|$, which is still odd. Decompose $M'$ into edge-disjoint simple cycles $C_1, \dots, C_m$ of $H$. By parity, at least one cycle $C_j$ contains an odd subset $F_j$ of flipped edges. Dropping all remaining nonnegative contributions gives $\Phi_x(P, F_1) + \Phi_x(Q, F_2) \ge \Phi_x(C_j, F_j) \ge 1$.

Hence $L \le U_0$, and picking any $x_f \in [L, U_0]$ completes the induction. $\square$

---

### Proof of Theorem A

First handle the trivial case $n = |V| \le 2$. If $n = 0$, all four quantities are $0$. If $n = 1$, $E = \emptyset$ and all four polytopes are $[0, 1]$, giving $\max(0, w_1)$. If $n = 2$ and $E = \emptyset$, $H_3^* = H_2^*$ contains independent product moments $y_{12} = y_1 y_2$, so all four polytopes are $[0, 1]^2$. If $n = 2$ and $E = \{\{1, 2\}\}$, $H_3^* = H_2^*$ satisfies Lemma 1, so Lemma 2 eliminates $y_{12}$ and all four polytopes are $\{x \in [0, 1]^2 : x_1 + x_2 \le 1\}$.

Assume now $n \ge 2$ (and use Lemma 1 for $n = 2$ as well).

#### Step 1: $p_{\mathrm{han}}^{(3)}(G, w) = \mathrm{sa}^{(3)}(G, w)$ for all $w \in \mathbb{R}^V$ with $w_{ij} \ge \max\{0, \min\{w_i, w_j\}\}$.
The inequality $\mathrm{sa}^{(3)}(G, w) \le p_{\mathrm{han}}^{(3)}(G, w)$ is immediate because every feasible $y$ for $\mathrm{sa}^{(3)}(G, w)$ satisfies $y_{ij} = 0$ for all $ij \in E$, so $\sum_i w_i y_i - \sum_{ij \in E} w_{ij} y_{ij} = \sum_i w_i y_i$.

For the reverse inequality, note that the feasible set $\{y \in H_3^*(V) : y_\emptyset = 1\}$ is a nonempty compact polytope, and the objective $f(y) = \sum_{i \in V} w_i y_i - \sum_{ij \in E} w_{ij} y_{ij}$ depends only on $(y_i, y_{ij})$. Let $M^* = p_{\mathrm{han}}^{(3)}(G, w)$, and among all maximizers of $f$ over this polytope, pick one, $y$, minimizing the number $|\{e \in E : y_e > 0\}|$ of strictly positive edge coordinates. (A maximizer exists because the polytope is compact; minimizing a finite integer count over the nonempty optimal face attains a minimum.)

Suppose for contradiction that some edge $e = \{a, b\} \in E$ satisfies $y_{ab} > 0$. Swapping the labels of $a$ and $b$ if necessary, assume $w_a \le w_b$, so $w_{ab} \ge \max\{0, w_a\}$. Let $d \in \mathrm{MET}_{n+1}$ correspond to $y$ via Lemma 1, apply Lemma 2 to $(a, b)$ to obtain $d' \in \mathrm{MET}_{n+1}$, and let $y' \in H_3^*(V)$ ($y'_\emptyset = 1$) be a corresponding dual vector via Lemma 1. By Lemma 2(1)–(3):
- $y'_{ab} = 0 < y_{ab}$;
- for every edge $e' \in E \setminus \{e\}$, $0 \le y'_{e'} \le y_{e'}$, so $y_{e'} = 0 \implies y'_{e'} = 0$;
- thus $|\{e' \in E : y'_{e'} > 0\}| < |\{e' \in E : y_{e'} > 0\}|$;
- and the objective change satisfies
  $$f(y') - f(y) = w_a (y'_a - y_a) - w_{ab}(y'_{ab} - y_{ab}) + \sum_{e' \in E \setminus \{e\}} w_{e'}(y_{e'} - y'_{e'}) = (w_{ab} - w_a) y_{ab} + \sum_{e' \in E \setminus \{e\}} w_{e'}(y_{e'} - y'_{e'}) \ge 0,$$
  since $w_{ab} - w_a \ge 0$, $y_{ab} > 0$, $w_{e'} \ge 0$, and $y_{e'} - y'_{e'} \ge 0$.

Hence $y'$ is also optimal for $f$ with strictly fewer positive edge coordinates, a contradiction! Therefore $y_{ij} = 0$ for all $ij \in E$. By Lemma 1, for every triple $\{i, j, k\}$ containing an edge $ij \in E$, $0 \le y_{ijk} \le y_{ij} = 0$, so $y_S = 0$ for every $S \in \mathcal{P}_3(V)$ with $E(S) \ne \emptyset$. Thus $y$ is feasible for $\mathrm{sa}^{(3)}(G, w)$ with objective $\sum_i w_i y_i = f(y) = p_{\mathrm{han}}^{(3)}(G, w)$, proving $p_{\mathrm{han}}^{(3)}(G, w) = \mathrm{sa}^{(3)}(G, w)$. $\square$

#### Step 2: $\mathrm{SA}^{(3)}(G) \subseteq N(\mathcal{FR}(G))$.
Let $x \in \mathrm{SA}^{(3)}(G)$, witnessed by $y \in H_3^*(V)$ with $y_\emptyset = 1$, $y_i = x_i$ ($i \in V$), and $y_S = 0$ whenever $E(S) \ne \emptyset$. Define the symmetric matrix $Y \in \mathcal{S}_{\widetilde{V}}$ by $Y_{00} = 1$, $Y_{0i} = Y_{ii} = y_i$ ($i \in V$), and $Y_{ij} = y_{ij}$ ($i \ne j \in V$). For each $k \in V$:
- The vector $Y e_k = (y_k, (y_{ik})_{i \in V})^T$ lies in $\mathcal{C}(G)$: $y_k \ge 0$, $0 \le y_{ik} \le y_k$ (from $L_y(x_i x_k) \ge 0$ and $L_y((1-x_i) x_k) \ge 0$; note $y_{kk} = y_k$), and for every edge $ij \in E$:
  - if $k \notin \{i, j\}$, $y_{ik} + y_{jk} \le y_k$ follows from $L_y(x_k(1 - x_i)(1 - x_j)) = y_k - y_{ik} - y_{jk} + y_{ijk} \ge 0$ and $y_{ijk} = 0$;
  - if $k = i$, $y_{ii} + y_{ji} = y_i + 0 = y_i$ (and symmetrically if $k = j$).
- The vector $Y(e_0 - e_k) = (1 - y_k, (y_i - y_{ik})_{i \in V})^T$ lies in $\mathcal{C}(G)$: $1 - y_k \ge 0$, $0 \le y_i - y_{ik} \le 1 - y_k$ (from $L_y(x_i(1-x_k)) \ge 0$ and $L_y((1-x_i)(1-x_k)) \ge 0$; note $y_k - y_{kk} = 0$), and for every edge $ij \in E$:
  - if $k \notin \{i, j\}$, $(y_i - y_{ik}) + (y_j - y_{jk}) \le 1 - y_k$ follows from $L_y((1-x_k)(1-x_i)(1-x_j)) = 1 - y_i - y_j - y_k + y_{ik} + y_{jk} + y_{ij} - y_{ijk} \ge 0$ and $y_{ij} = y_{ijk} = 0$;
  - if $k = i$, $(y_i - y_{ii}) + (y_j - y_{ji}) = y_j \le 1 - y_i$ (from $L_y((1-x_i)(1-x_j)) \ge 0$ and $y_{ij} = 0$; and symmetrically if $k = j$).

Thus $Y \in \mathcal{M}(G)$ with $Y e_0 = \binom{1}{x}$, so $x \in N(\mathcal{FR}(G))$. $\square$

#### Step 3: $N(\mathcal{FR}(G)) \subseteq \mathrm{OH}(G)$ (cf. Lovász–Schrijver 1991).
Let $x \in N(\mathcal{FR}(G))$, with $Y \in \mathcal{M}(G)$ satisfying $Y e_0 = \binom{1}{x}$. Note $Y_{ij} = 0$ for every edge $ij \in E$ (since $Y e_i \in \mathcal{C}(G)$ gives $Y_{ii} + Y_{ji} \le Y_{0i} = Y_{ii}$, so $Y_{ji} \le 0$, while $Y_{ji} \ge 0$). Also $x \in \mathcal{FR}(G)$ (from $Y e_i, Y(e_0 - e_i) \in \mathcal{C}(G)$: $0 \le x_i \le 1$, and $Y(e_0 - e_i) \in \mathcal{C}(G)$ on $ij \in E$ gives $x_j \le 1 - x_i$).

Let $C = (v_1, v_2, \dots, v_{2k+1})$ ($k \ge 1$) be any simple odd cycle of $G$.
- Since $Y e_{v_1} \in \mathcal{C}(G)$, we have $Y_{v_1, v_2} = Y_{v_1, v_{2k+1}} = 0$, $Y_{v_1, v_1} = x_{v_1}$, and $Y_{v_1, v_{2j-1}} + Y_{v_1, v_{2j}} \le x_{v_1}$ for each $j = 2, \dots, k$ (using edge $v_{2j-1} v_{2j} \in E$). Summing over $V(C)$ gives
  $$\sum_{i \in V(C)} Y_{v_1, i} = x_{v_1} + 0 + 0 + \sum_{j=2}^{k} (Y_{v_1, v_{2j-1}} + Y_{v_1, v_{2j}}) \le k\, x_{v_1}.$$
- Since $Y(e_0 - e_{v_1}) \in \mathcal{C}(G)$, setting $z_i = x_i - Y_{v_1, i}$, we have $z_{v_1} = 0$ and $z_{v_{2j}} + z_{v_{2j+1}} \le 1 - x_{v_1}$ for each $j = 1, \dots, k$ (using edge $v_{2j} v_{2j+1} \in E$). Summing over $V(C)$ gives
  $$\sum_{i \in V(C)} (x_i - Y_{v_1, i}) = 0 + \sum_{j=1}^{k} (z_{v_{2j}} + z_{v_{2j+1}}) \le k (1 - x_{v_1}).$$

Adding the two inequalities yields $\sum_{i \in V(C)} x_i \le k = \frac{|C| - 1}{2}$. Thus $x \in \mathrm{OH}(G)$. $\square$

#### Step 4: $\mathrm{OH}(G) \subseteq \mathrm{SA}^{(3)}(G)$.
Let $y \in \mathrm{OH}(G)$. Form the graph $H = K_1 \vee G$ on $\widetilde{V} = \{0\} \cup V$ with edge set $E_H = \{\{0, i\} : i \in V\} \cup E(G)$. Set $y_0 := 0$, and define $x \in \mathbb{R}^{E_H}$ by
$$x_{u, v} := y_u + y_v \qquad \text{for all } \{u, v\} \in E_H.$$
Thus $x_{0, i} = y_i$ for all $i \in V$ and $x_{i, j} = y_i + y_j$ for all $ij \in E(G)$. Since $y \in \mathrm{OH}(G) \subseteq \mathrm{FR}(G)$ and $y_0 = 0$, we have $0 \le y_u \le 1$ for all $u \in \widetilde{V}$ and $0 \le x_{u, v} = y_u + y_v \le 1$ for all $\{u, v\} \in E_H$.

We verify the hypothesis of Lemma 3 on $(H, x)$. Let $C$ be any simple cycle of $H$ and $F \subseteq E(C)$ any subset of odd cardinality. For each vertex $u \in V(C)$, its coefficient in $\Phi_x(C, F) = \sum_{e \in F}(1 - x_e) + \sum_{e \in E(C) \setminus F} x_e$ is $-2$ if both edges of $C$ incident to $u$ belong to $F$, $0$ if exactly one belongs to $F$, and $+2$ if neither belongs to $F$. Writing $V_{FF} = \{u \in V(C) : \deg_F(u) = 2\}$ and dropping the nonnegative $+2 y_u$ terms,
$$\Phi_x(C, F) \ge |F| - 2 \sum_{u \in V_{FF}} y_u.$$

- **Case 1: $F = E(C)$.** Then $|C| = |F|$ is odd and $V_{FF} = V(C)$.
  - If $0 \notin V(C)$, then $C$ is a simple odd cycle of $G$, so $\sum_{u \in V(C)} y_u \le \frac{|C| - 1}{2}$ because $y \in \mathrm{OH}(G)$, giving $\Phi_x(C, F) \ge |C| - (|C| - 1) = 1$.
  - If $0 \in V(C)$, then $C \setminus \{0\}$ is a path in $G$ on $|C| - 1$ (even) vertices, which partitions into $\frac{|C| - 1}{2}$ vertex-disjoint edges of $G$. Since $y_0 = 0$ and $y_i + y_j \le 1$ on each edge, $\sum_{u \in V(C)} y_u = \sum_{u \in V(C) \setminus \{0\}} y_u \le \frac{|C| - 1}{2}$, giving $\Phi_x(C, F) \ge 1$.

- **Case 2: $F \subsetneq E(C)$.** Then $(V(C), F)$ is a vertex-disjoint union of simple paths $R_1, \dots, R_s$ ($s \ge 1$) of edge lengths $\ell_1, \dots, \ell_s \ge 1$ with $\sum_{r=1}^s \ell_r = |F|$. For each $r$, write $R_r = (u_0, u_1, \dots, u_{\ell_r})$; the vertices of $R_r$ belonging to $V_{FF}$ are the $\ell_r - 1$ internal vertices $u_1, \dots, u_{\ell_r - 1}$, which form a path in $H$. Pairing them into disjoint edges $(u_1 u_2), (u_3 u_4), \dots$ (each contributing $y_{u_{2j-1}} + y_{u_{2j}} \le 1$) plus at most one leftover vertex when $\ell_r$ is even (contributing $y_{u_{\ell_r - 1}} \le 1$), we obtain
  $$\sum_{j=1}^{\ell_r - 1} y_{u_j} \le \left\lfloor \frac{\ell_r}{2} \right\rfloor.$$
  *(Indeed, if $\ell_r = 2k + 1$ then $2k$ vertices form $k$ edges, sum $\le k = \lfloor \ell_r/2 \rfloor$; if $\ell_r = 2k$ then $2k - 1$ vertices form $k - 1$ edges plus $1$ vertex, sum $\le k = \lfloor \ell_r/2 \rfloor$.)* Since $\sum_{r=1}^s \ell_r = |F|$ is odd, at least one $\ell_r$ is odd, for which $\lfloor \ell_r / 2 \rfloor = (\ell_r - 1)/2$. Therefore
  $$\sum_{u \in V_{FF}} y_u \le \sum_{r=1}^s \left\lfloor \frac{\ell_r}{2} \right\rfloor \le \frac{|F| - 1}{2},$$
  and hence $\Phi_x(C, F) \ge |F| - (|F| - 1) = 1$.

By Lemma 3, $x$ extends to a full metric $d \in \mathrm{MET}_{n+1}$ on $\widetilde{V}$ with $d_{0, i} = y_i$ ($i \in V$) and $d_{i, j} = y_i + y_j$ ($ij \in E(G)$). By Lemma 1, $d$ corresponds to a vector $\hat{y} \in H_3^*(V)$ with $\hat{y}_\emptyset = 1$, $\hat{y}_i = y_i$ ($i \in V$), and $\hat{y}_{ij} = \frac{1}{2}(d_{0, i} + d_{0, j} - d_{i, j}) = 0$ for all $ij \in E(G)$ (hence also $\hat{y}_S = 0$ for all $S \in \mathcal{P}_3(V)$ with $E(S) \ne \emptyset$). Therefore $y \in \mathrm{SA}^{(3)}(G)$. $\square$

Combining Steps 2–4 gives $\mathrm{SA}^{(3)}(G) = N(\mathcal{FR}(G)) = \mathrm{OH}(G)$. Optimizing $w^T x$ over these equal polytopes and combining with Step 1 proves all of Theorem A. $\square$

---

### Proof of Corollary B ($\mathrm{tw}(G) \le 2 \implies \mathrm{rk}(G, w) \le 3$)
Let $G = (V, E)$ have $\mathrm{tw}(G) \le 2$, and let $(T, \{B_u\}_{u \in V(T)})$ be a tree decomposition of $G$ of width at most $2$, so $|B_u| \le 3$ for every $u \in V(T)$. Take any $x \in \mathrm{SA}^{(3)}(G)$, witnessed by $y \in H_3^*(V)$ ($y_\emptyset = 1$, $y_S = 0$ if $E(S) \ne \emptyset$). For every bag $B_u$, define the local probability distribution $\mu_u(I) := L_y(x^I (1 - x)^{B_u \setminus I})$ for $I \subseteq B_u$. (If $|B_u| < 3$, this is the marginal of any size-$3$ superset $T \supseteq B_u$, or directly in $H_n^*$ if $n < 3$; in either case $\mu_u(I) \ge 0$ and $\sum_{I \subseteq B_u} \mu_u(I) = L_y(1) = 1$.) Whenever $I \subseteq B_u$ contains an edge $ij \in E$, every monomial $x^S$ in $x^I (1 - x)^{B_u \setminus I}$ satisfies $\{i, j\} \subseteq S$ and $|S| \le |B_u| \le 3$, so $y_S = 0$ and hence $\mu_u(I) = 0$. Thus every $\mu_u$ is supported on stable sets of $G[B_u]$.

For every edge $uv \in E(T)$ with separator $W = B_u \cap B_v$, the marginals of $\mu_u$ and $\mu_v$ on $W$ both equal $A \mapsto L_y(x^A (1 - x)^{W \setminus A})$ (since summing over $I \setminus W$ multiplies by $\prod_{j \in B_u \setminus W}(x_j + (1 - x_j)) = 1$). Root $T$ at an arbitrary node $r$, and sample a random subset $S \subseteq V$ top-down: first sample $S \cap B_r \sim \mu_r$; then, in BFS order, for each child $v$ of $u$, conditioned on $S \cap (B_u \cap B_v) = A$ (which has $\mu_v$-marginal probability $> 0$ almost surely by induction), sample $S \cap (B_v \setminus B_u)$ from the conditional distribution of $\mu_v$ given $I \cap (B_u \cap B_v) = A$. By the running-intersection property, $B_v \setminus B_u$ is disjoint from all previously sampled bags, so by induction the marginal of $S$ on every bag $B_u$ equals $\mu_u$. Since every edge of $G$ lies in some bag $B_u$, $S$ is almost surely a stable set of $G$, and $\mathbb{P}(i \in S) = y_i = x_i$ for all $i \in V$. Hence $x = \mathbb{E}[\chi^S] \in \mathrm{ST}(G)$.

Thus $\mathrm{SA}^{(3)}(G) = \mathrm{ST}(G)$ (this also recovers the $t$-perfection of series-parallel graphs, Boulala–Uhry 1979). By Theorem A, for every $w \in \mathbb{R}_+^V$ and every `(\ref{wedge0})` edge weighting, $p_{\mathrm{han}}^{(3)}(G, w) = \mathrm{sa}^{(3)}(G, w) = \alpha(G, w)$, i.e., $f_{G, w} = \alpha(G, w) - p_{G, w} \in H_3$, so $\mathrm{rk}(G, w) \le 3$. $\square$

*(Remark: the exact same junction-tree argument proves $\mathrm{SA}^{(k+1)}(G) = \mathrm{ST}(G)$ for every graph $G$ of treewidth $\le k$.)*

---

### Proof of Theorem C (Exact Rational Certificates of Sharpness)

#### Part 1: $G = K_5 + p(2)$, $t = 4$, $w = (1, 1, 1, 1, 1, 1/4)$, $w_{ij} = \min\{w_i, w_j\}$.
Here $V = \{0, 1, 2, 3, 4, 5\}$, $E = \binom{\{0,1,2,3,4\}}{2} \cup \{\{0,5\}, \{1,5\}\}$, with $w_{ij} = 1$ for $i, j \in \{0,1,2,3,4\}$ and $w_{05} = w_{15} = 1/4$.

**Lower bound $p_{\mathrm{han}}^{(4)}(G, w) \ge 11/8$.** Define $y \in \mathbb{R}^{\mathcal{P}_4(V)}$ by:
- $y_\emptyset = 1$;
- $y_i = 1/4$ for $i \in \{0, 1, 2, 3, 4\}$, and $y_5 = 1$;
- $y_{ij} = 0$ for all $i, j \in \{0, 1, 2, 3, 4\}$, and $y_{i5} = 1/4$ for all $i \in \{0, 1, 2, 3, 4\}$;
- $y_S = 0$ for all $|S| \in \{3, 4\}$.

We check $y \in H_4^*(V)$ directly on every $4$-subset $T \subseteq V$:
- If $5 \notin T$: $L_y(x^I(1-x)^{T\setminus I})$ equals $1/4$ for each of the $4$ singletons $I = \{i\}$ ($i \in T$), and $0$ for $I = \emptyset$ (since $1 - 4 \cdot \frac{1}{4} = 0$) and for all $|I| \ge 2$.
- If $5 \in T$: write $T = \{i_1, i_2, i_3, 5\}$. Then $L_y(x^I(1-x)^{T\setminus I})$ equals $1/4$ for $I = \{5\}$ (since $1 - 3 \cdot \frac{1}{4} = \frac{1}{4}$), $1/4$ for each pair $I = \{i_r, 5\}$ ($r = 1, 2, 3$), and $0$ for all other $I \subseteq T$.

All values are nonnegative (and sum to $1$ on every $T$), so $y \in H_4^*(V)$. (Note that $y \in H_4^*(V) \setminus H_5^*(V)$ since $\sum_{i=0}^4 y_i = 5/4 > 1$.) Its exact objective value is:
$$\sum_{i=0}^5 w_i y_i - \sum_{ij \in E} w_{ij} y_{ij} = \Big(5 \cdot \frac{1}{4} + \frac{1}{4} \cdot 1\Big) - \Big(0 + \frac{1}{4} \cdot \frac{1}{4} + \frac{1}{4} \cdot \frac{1}{4}\Big) = \frac{3}{2} - \frac{1}{8} = \frac{11}{8} = 1.375.$$
Exact equality $p_{\mathrm{han}}^{(4)}(G, w) = 11/8$ is certified by an explicit $44$-term rational $H_4$-representation of $\frac{11}{8} - p_{G, w}$ verified with zero-float exact `Fraction` arithmetic in `verify.py`.

**Exact value $\mathrm{sa}^{(4)}(G, w) = 43/32$.**
- *Lower bound $\mathrm{sa}^{(4)}(G, w) \ge 43/32$:* Define $y^{\mathrm{sa}} \in \mathbb{R}^{\mathcal{P}_4(V)}$ by $y^{\mathrm{sa}}_\emptyset = 1$, $y^{\mathrm{sa}}_i = 1/4$ ($i \in \{0,\dots,4\}$), $y^{\mathrm{sa}}_5 = 3/8$, $y^{\mathrm{sa}}_{j5} = 1/8$ ($j \in \{2, 3, 4\}$), and $y^{\mathrm{sa}}_S = 0$ for all other $S \in \mathcal{P}_4(V)$. Notice $y^{\mathrm{sa}}_S = 0$ whenever $S$ contains an edge of $G$. Check $y^{\mathrm{sa}} \in H_4^*(V)$ on every $4$-subset $T \subseteq V$:
  - $5 \notin T$: $1/4$ on each singleton $\{i\}$ ($i \in T$), $0$ elsewhere.
  - $T = \{0, 1, j, 5\}$ ($j \in \{2, 3, 4\}$): $1/4$ on $\{0\}, \{1\}$, $1/8$ on $\{j\}, \{j, 5\}$, $1/4$ on $\{5\}$ (since $3/8 - 1/8 = 1/4$), $0$ elsewhere.
  - $T = \{i, j, k, 5\}$ ($i \in \{0, 1\}$, $\{j, k\} \subset \{2, 3, 4\}$): $1/4$ on $\{i\}$, $1/8$ on $\{j\}, \{k\}, \{j, 5\}, \{k, 5\}, \{5\}$ (since $3/8 - 2/8 = 1/8$), $1/8$ on $\emptyset$ (since $1 - 1/4 - 1/4 - 1/4 - 3/8 + 2/8 = 1/8$), $0$ elsewhere.
  - $T = \{2, 3, 4, 5\}$: $1/8$ on $\{2\}, \{3\}, \{4\}, \{2, 5\}, \{3, 5\}, \{4, 5\}$, $1/4$ on $\emptyset$ (since $1 - 3/4 - 3/8 + 3/8 = 1/4$), $0$ elsewhere.
  All entries are nonnegative! Its objective is $5 \cdot \frac{1}{4} + \frac{1}{4} \cdot \frac{3}{8} = \frac{43}{32}$.
- *Upper bound $\mathrm{sa}^{(4)}(G, w) \le 43/32$:* Consider
  $$\begin{aligned}
  P(x) := &\ \frac{3}{32}\Big[\prod_{i \in \{0,1,2,3\}}(1-x_i) + \prod_{i \in \{0,1,2,4\}}(1-x_i) + \prod_{i \in \{0,1,3,4\}}(1-x_i)\Big] \\
  &+ \frac{4}{32}\Big[\prod_{i \in \{0,1,2,5\}}(1-x_i) + \prod_{i \in \{0,1,3,5\}}(1-x_i) + \prod_{i \in \{0,1,4,5\}}(1-x_i)\Big] \\
  &+ \frac{11}{32}\Big[\prod_{i \in \{0,2,3,4\}}(1-x_i) + \prod_{i \in \{1,2,3,4\}}(1-x_i)\Big] \\
  &+ \frac{4}{32}\, x_5 \prod_{i \in \{2,3,4\}}(1-x_i) \;\in\; H_4.
  \end{aligned}$$
  Expanding modulo $\langle x_i x_j : ij \in E \rangle_4 + \mathcal{I}$, the only surviving monomials correspond to the independent sets $\emptyset$, $\{i\}$ ($0 \le i \le 5$), and $\{j, 5\}$ ($j \in \{2, 3, 4\}$), with exact coefficients:
  - $\emptyset$: $\frac{1}{32}(3 \cdot 3 + 4 \cdot 3 + 11 \cdot 2) = \frac{43}{32}$;
  - $x_0, x_1$: $\frac{1}{32}(-3 \cdot 3 - 4 \cdot 3 - 11) = -1$;
  - $x_2, x_3, x_4$: $\frac{1}{32}(-3 \cdot 2 - 4 - 11 \cdot 2) = -1$;
  - $x_5$: $\frac{1}{32}(-4 \cdot 3 + 4) = -\frac{1}{4}$;
  - $x_2 x_5, x_3 x_5, x_4 x_5$: $\frac{1}{32}(+4 - 4) = 0$.
  Hence $\frac{43}{32} - w^T x \equiv P(x) \pmod{\langle x_i x_j : ij \in E \rangle_4 + \mathcal{I}}$, proving $\mathrm{sa}^{(4)}(G, w) = \frac{43}{32} < \frac{11}{8} = p_{\mathrm{han}}^{(4)}(G, w)$. $\square$

*(Remark: this directly refutes any level-$4$ analogue of Lemma 2: applying such a lemma repeatedly to every edge $e \in E$ with $y_e > 0$ — choosing $a$ with $w_a \le w_b$ — would convert $y \in H_4^*(V)$ into a vector feasible for $\mathrm{sa}^{(4)}(G, w)$ of objective $\ge 11/8 > 43/32 = \mathrm{sa}^{(4)}(G, w)$, a contradiction.)*

#### Part 2: $H_2 = \{\{0, 1\}, \{0, 2, 3\}, \{1, 2, 3\}\}$, $t = 3$, $w = \mathbf{1}$, $w_e = 1$.
Here $p_{H_2, \mathbf{1}}(x) = x_0 + x_1 + x_2 + x_3 - x_0 x_1 - x_0 x_2 x_3 - x_1 x_2 x_3$.

**Exact value $p_{\mathrm{han}}^{(3)}(H_2, \mathbf{1}) = 7/3$.**
- *Lower bound $\ge 7/3$:* Set $y_\emptyset = 1$, $y_i = 2/3$ ($i = 0,1,2,3$), $y_{ij} = 1/3$ ($i < j$), $y_{ijk} = 0$ ($i < j < k$). For every $3$-subset $T$, $L_y(x^I(1-x)^{T\setminus I})$ equals $1/3$ for each of the $3$ subsets $I \subset T$ of size $2$, and $0$ for all other $I \subseteq T$. Thus $y \in H_3^*(V)$, with objective $4 \cdot \frac{2}{3} - \frac{1}{3} - 0 - 0 = \frac{7}{3}$.
- *Upper bound $\le 7/3$:* Consider
  $$\begin{aligned}
  R(x) := &\ \frac{1}{3}\Big[2(1-x_0)(1-x_1)(1-x_2) + x_2(1-x_0)(1-x_1) + x_0 x_1 x_2 + (1-x_0)(1-x_1)(1-x_3) + x_0 x_1 x_3 \\
  &\quad + 4(1-x_0)(1-x_2)(1-x_3) + 4 x_0(1-x_2)(1-x_3) \\
  &\quad + x_2(1-x_0)(1-x_3) + x_3(1-x_0)(1-x_2) + x_0 x_2 x_3 \\
  &\quad + x_2(1-x_1)(1-x_3) + x_3(1-x_1)(1-x_2) + x_1 x_2 x_3\Big] \;\in\; H_3.
  \end{aligned}$$
  Expanding directly (verified identically in `verify.py`) yields $R(x) = \frac{7}{3} - p_{H_2, \mathbf{1}}(x)$. Hence $p_{\mathrm{han}}^{(3)}(H_2, \mathbf{1}) = \frac{7}{3}$.

**Exact value $\mathrm{sa}^{(3)}(H_2, \mathbf{1}) = 2$.**
- *Lower bound $\ge 2$:* $\{0, 2\}$ is an independent set of $H_2$ of size $2$ (so $y = \chi^{\{0, 2\}}$ is feasible with objective $2$).
- *Upper bound $\le 2$:* Consider
  $$Q(x) := (1-x_0)(1-x_1)(1-x_2) + (1-x_0)(1-x_1)(1-x_3) + x_0(1-x_2)(1-x_3) + x_1(1-x_2)(1-x_3) \;\in\; H_3.$$
  Expanding modulo $\langle x_0 x_1, x_0 x_2 x_3, x_1 x_2 x_3 \rangle_3 + \mathcal{I}$:
  $$(1 - x_0 - x_1 - x_2 + x_0 x_2 + x_1 x_2) + (1 - x_0 - x_1 - x_3 + x_0 x_3 + x_1 x_3) + (x_0 - x_0 x_2 - x_0 x_3) + (x_1 - x_1 x_2 - x_1 x_3) = 2 - x_0 - x_1 - x_2 - x_3.$$
  Hence $\mathrm{sa}^{(3)}(H_2, \mathbf{1}) = 2 < \frac{7}{3} = p_{\mathrm{han}}^{(3)}(H_2, \mathbf{1})$. $\square$


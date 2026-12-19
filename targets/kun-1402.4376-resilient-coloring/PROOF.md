# NP-Hardness of 2-Resilient `k`-Coloring (`k >= 3`)

**Target:** Cell `(3, 2)` — and hence all cells `(k, 2)` for `k >= 3` — of Kun and Reyzin, *"On Coloring Resilient Graphs"*, `arXiv:1402.4376v2` [cs.CC] (MFCS 2014, LNCS 8635, `doi:10.1007/978-3-662-44465-8_44`).

> **Theorem 1.** It is NP-hard to 3-color a 2-resiliently 3-colorable graph (equivalently, distinguishing 2-resiliently 3-colorable graphs from non-3-colorable graphs is NP-hard). Consequently, for every fixed integer `k >= 3`, it is NP-hard to `k`-color a 2-resiliently `k`-colorable graph.

*(This resolves the "question of 2-resilience" left open in Section 5 of `arXiv:1402.4376v2`, completing the classification of the `k = 3` row of Figure 1: `(3, 0), (3, 1), (3, 2)` are NP-hard while `(3, r)` for `r >= 3` is in `P` by Proposition 1.)*

---

## 1. The 23-Vertex `OR2NEQ` Gadget $S^*$

Let $B$ be the 21-vertex, 42-edge, 4-regular, 4-chromatic, girth-5 **Brinkmann graph** on vertex set $\{0, 1, \dots, 20\}$ with edge set:
- $\{i, (i+1) \bmod 7\}$ for $i \in \{0, \dots, 6\}$,
- $\{14+i, 14+((i+2) \bmod 7)\}$ for $i \in \{0, \dots, 6\}$,
- $\{7+i, (i+d) \bmod 7\}$ for $i \in \{0, \dots, 6\}$, $d \in \{0, 3\}$,
- $\{7+i, 14+((i+d) \bmod 7)\}$ for $i \in \{0, \dots, 6\}$, $d \in \{0, 1\}$.

In $B$, the sorted neighbor lists of $z_1 = 14$ and $z_2 = 10$ are:
- $N_B(14) = [7, 13, 16, 19]$,
- $N_B(10) = [3, 6, 17, 18]$.

Form the 23-vertex, 42-edge graph $S^*$ by splitting $z_1 = 14$ into $(u, v) = (14, 21)$ using assignment $(0, 1, 1, 0)$ (so $N_{S^*}(u) = \{7, 19\}$ and $N_{S^*}(v) = \{13, 16\}$) and splitting $z_2 = 10$ into $(x, y) = (10, 22)$ using assignment $(0, 0, 1, 1)$ (so $N_{S^*}(x) = \{3, 6\}$ and $N_{S^*}(y) = \{17, 18\}$). Let $T = \{u, v, x, y\}$ be the **terminals** and $I = V(S^*) \setminus T$ ($|I| = 19$) be the **internal vertices**.

Explicitly, $E(S^*)$ consists of the 42 edges:
```
(0,1), (0,6), (0,7), (0,11), (1,2), (1,8), (1,12), (2,3), (2,9), (2,13),
(3,4), (3,7), (3,10), (4,5), (4,8), (4,11), (5,6), (5,9), (5,12), (6,10),
(6,13), (7,14), (7,15), (8,15), (8,16), (9,16), (9,17), (11,18), (11,19),
(12,19), (12,20), (13,20), (13,21), (14,19), (15,17), (15,20), (16,18),
(16,21), (17,19), (17,22), (18,20), (18,22).
```

## 2. Verified Finite Lemmas on $S^*$

All lemmas below are verified exhaustively (with zero floating-point arithmetic) by [verify.py](verify.py) (`PASS`, using `Glucose3`). By $S_3$-symmetry of 3-colorings $\{0, 1, 2\}$, fixing $(c_u, c_v) = (0, 1)$ represents every pair with $c_u \ne c_v$, and fixing $(c_x, c_y) = (0, 1)$ represents every pair with $c_x \ne c_y$. We say a precoloring *extends* to a graph if there exists a proper 3-coloring agreeing with it.

- **Lemma 0 (Structure).** $S^*$ is a simple graph with $|V(S^*)| = 23$, $|E(S^*)| = 42$, girth $5$, no edges between any two terminals in $T$, and pairwise disjoint degree-2 neighborhoods $N_{S^*}(u) = \{7, 19\}$, $N_{S^*}(v) = \{13, 16\}$, $N_{S^*}(x) = \{3, 6\}$, $N_{S^*}(y) = \{17, 18\}$. Moreover $B$ has $21$ vertices, $42$ edges, girth $5$, is $4$-regular, and is not $3$-colorable.
- **Lemma 1 (Exact $\mathrm{OR2NEQ}$).** For all $81$ assignments $(c_u, c_v, c_x, c_y) \in \{0, 1, 2\}^4$, the precoloring $(u, v, x, y) \mapsto (c_u, c_v, c_x, c_y)$ extends to $S^*$ if and only if $(c_u \ne c_v) \lor (c_x \ne c_y)$.
- **Lemma 2 (Internal 2-resilience with one active pair).** For every pair of distinct non-edges $\{e_1, e_2\} \subseteq \binom{V(S^*)}{2} \setminus E(S^*)$ ($22{,}155$ pairs), both $(u, v) \mapsto (0, 1)$ and $(x, y) \mapsto (0, 1)$ extend to $S^* + \{e_1, e_2\}$. *(In particular, for any single non-edge $e_1$, both extend to $S^* + e_1$ by pairing $e_1$ with any second non-edge $e_2$.)*
- **Lemma 3 (Universal 1-color avoidance under arbitrary hub precoloring).** For every $(c_x, c_y) \in \{0, 1, 2\}^2$, every $w \in I$, and every $c \in \{0, 1, 2\}$ ($513$ cases), the precoloring $(u, v, x, y) \mapsto (0, 1, c_x, c_y)$ extends to $S^*$ with $c(w) \ne c$.
- **Lemma 4 (1-edge resilience under arbitrary hub precoloring).** For every $(c_x, c_y) \in \{0, 1, 2\}^2$ and every non-edge $e \in \binom{V(S^*)}{2} \setminus E(S^*)$ that does not join two terminals assigned the same color by $(u, v, x, y) \mapsto (0, 1, c_x, c_y)$ ($1{,}884$ cases), the precoloring extends to $S^* + e$.
- **Lemma 5 (1-edge plus 1-color avoidance).** For every non-edge $e$, every $w \in I$, and every $c \in \{0, 1, 2\}$ not directly ruled out by $e$ joining $w$ to $u$ (with $c \ne 0$) or $v$ (with $c \ne 1$) ($11{,}959$ cases), $(u, v) \mapsto (0, 1)$ extends to $S^* + e$ with $c(w) \ne c$. *(Used only as a cross-check; Lemma 3 and Lemma 2 suffice below.)*
- **Lemma 6 (Simultaneous 2-vertex color avoidance).** For every pair of distinct vertices $w_1, w_2 \in I \cup \{x, y\}$ and every $(c_1, c_2) \in \{0, 1, 2\}^2$ ($1{,}890$ cases), $(u, v) \mapsto (0, 1)$ extends to $S^*$ with $c(w_1) \ne c_1$ and $c(w_2) \ne c_2$.
- **Lemma 7 (Two-gadget 2-cross-edge extension).** Let $S_1, S_2$ be two copies of $S^*$ with terminals $(u_1, v_1, x_1, y_1)$ and $(u_2, v_2, x_2, y_2)$ and internal sets $I_1, I_2$ ($I_1 \cap I_2 = \emptyset$). Fix any $(c_{u_1}, c_{v_1})$ with $c_{u_1} \ne c_{v_1}$ and any $(c_{u_2}, c_{v_2})$ with $c_{u_2} \ne c_{v_2}$.
  - **(7a, no shared hub vertex):** Assume $\{x_1, y_1\} \cap \{x_2, y_2\} = \emptyset$ (allowing arbitrary overlap between $\{u_1, v_1\}$ and $\{u_2, v_2\}$). For any two pairs $(p_1, q_1), (p_2, q_2) \in (I_1 \cup \{x_1, y_1\}) \times (I_2 \cup \{x_2, y_2\})$ (possibly $p_1 = p_2$ or $q_1 = q_2$), the precoloring extends to $S_1 \cup S_2 + \{\{p_1, q_1\}, \{p_2, q_2\}\}$.
  - **(7b, one shared hub vertex):** Assume $|\{x_1, y_1\} \cap \{x_2, y_2\}| = 1$, identifying $t_1 \in \{x_1, y_1\}$ with $t_2 \in \{x_2, y_2\}$, and let $o_r$ be the remaining vertex of $\{x_r, y_r\} \setminus \{t_r\}$. For any two pairs $(p_1, q_1), (p_2, q_2) \in (I_1 \cup \{o_1\}) \times (I_2 \cup \{o_2\})$, the precoloring extends to $S_1 \cup S_2 + \{\{p_1, q_1\}, \{p_2, q_2\}\}$.
  *(Verified exhaustively via exact 9-bit and 27-bit feasibility masks over all $S_3$ permutations: $6{,}936$ and $1{,}801{,}824$ distinct mask/permutation pairs, respectively.)*

---

## 3. Polynomial-Time Reduction

Given a simple graph $G_0 = (V_0, E_0)$ as an instance of **3-Coloring** (if $|E_0| = 0$, output $K_1$, which is trivially 2-resiliently 3-colorable), construct a simple graph $G = G(G_0)$ as follows:

1. **Variable copies:** Take $6$ pairwise disjoint copies $V^{(1)}, \dots, V^{(6)}$ of $V_0$, with no edges inside $V := \bigsqcup_{i=1}^6 V^{(i)}$.
2. **Hubs and gadgets:** For every $6$-tuple $\vec{e} = (e_1, \dots, e_6) \in E_0^6$, where $e_i = \{u_i, v_i\} \subseteq V^{(i)}$ is the copy of $e_i$ in $V^{(i)}$ (oriented arbitrarily as $(u_i, v_i)$):
   - Add $4$ fresh hub vertices $A_{\vec{e}} = \{a, b, c, d\}$ with no edges among them.
   - Fix a bijection between $\{1, \dots, 6\}$ and $\binom{A_{\vec{e}}}{2}$, denoting the $i$-th pair (oriented arbitrarily) by $(x_i, y_i)$.
   - For each $i \in \{1, \dots, 6\}$, attach a fresh copy $S_{\vec{e}, i}$ of $S^*$ identifying its terminals $(u, v, x, y)$ with $(u_i, v_i, x_i, y_i)$, using $19$ brand-new internal vertices $I_{\vec{e}, i}$.

Let $A := \bigsqcup_{\vec{e} \in E_0^6} A_{\vec{e}}$ and $\mathcal{I} := \{I_{\vec{e}, i} : \vec{e} \in E_0^6,\; i \in \{1, \dots, 6\}\}$. By Lemma 0, $S^*$ has no edges between terminals, so all copies of $S^*$ are edge-disjoint and $G$ is a simple graph with:
$$|V(G)| = 6|V_0| + 118|E_0|^6, \qquad |E(G)| = 252|E_0|^6,$$
which is constructed in time polynomial in $|V_0|$. (In fact, since $\mathrm{girth}(S^*) = 5$ and $N_{S^*}(t)$ are pairwise disjoint, $G$ even has girth $5$.)

*(Remark on $K_4$-hub extension properties, also verified in `verify.py`: (K1) any graph on $4$ vertices with at most $4$ edges is $3$-colorable; (K2) any precoloring of $2$ vertices of a $4$-vertex set extends to a $3$-coloring satisfying any single edge not joining two equal-colored precolored vertices.)*

---

## 4. Soundness (`G_0` not 3-colorable $\implies$ `G` not 3-colorable)

Suppose for contradiction that $c : V(G) \to \{0, 1, 2\}$ is a proper $3$-coloring of $G$. Since $G_0$ is not $3$-colorable, for each $i \in \{1, \dots, 6\}$ there exists an edge $e_i = \{u_i, v_i\} \in E_0$ whose copy in $V^{(i)}$ satisfies $c(u_i) = c(v_i)$. Let $\vec{e} = (e_1, \dots, e_6) \in E_0^6$. For every $i \in \{1, \dots, 6\}$, Lemma 1 applied to $S_{\vec{e}, i}$ yields $c(x_i) \ne c(y_i)$. Because $\{ \{x_i, y_i\} : 1 \le i \le 6 \} = \binom{A_{\vec{e}}}{2}$, $c$ assigns pairwise distinct colors to all $4$ vertices of $A_{\vec{e}}$ using only $3$ colors, a contradiction.

---

## 5. Completeness / 2-Resilience (`G_0` 3-colorable $\implies$ `G` is 2-resiliently 3-colorable)

Let $c_0 : V_0 \to \{0, 1, 2\}$ be a proper $3$-coloring of $G_0$, and let $f_1, f_2 \in \binom{V(G)}{2} \setminus E(G)$ be any two distinct non-edges of $G$. We construct a proper $3$-coloring $c$ of $G + \{f_1, f_2\}$.

A copy $V^{(i)}$ is called *intact* under $c$ if $c|_{V^{(i)}} = \pi_i \circ c_0$ for some permutation $\pi_i \in S_3$ (so every edge $e_i = \{u_i, v_i\}$ in $V^{(i)}$ satisfies $c(u_i) \ne c(v_i)$), and *broken* otherwise. For any hub $\vec{e}$, call the edge $\{x_i, y_i\} \subseteq A_{\vec{e}}$ *forced* if $V^{(i)}$ is broken and $c(u_i) = c(v_i)$. Whenever a hub $\vec{e}$ has a coloring of $A_{\vec{e}}$ satisfying all its forced edges, every untouched gadget $S_{\vec{e}, i}$ (with no endpoint of $f_1, f_2$ in $I_{\vec{e}, i}$ and no added edge joining two vertices of $T_{\vec{e}, i}$) satisfies $(c(u_i) \ne c(v_i)) \lor (c(x_i) \ne c(y_i))$ and hence extends to $I_{\vec{e}, i}$ by **Lemma 1**. In particular, we omit stating this final extension step for untouched gadgets in each case.

### Case 1: Both $f_1, f_2$ have both endpoints in $V$.

Call a copy $V^{(i)}$ *self-hit* if some $f_r$ has both endpoints in $V^{(i)}$, and let $B \subseteq \{1, \dots, 6\}$ be the set of self-hit copies ($|B| \le 2$).
- For each $i \in B$, there are at most $2$ edges among $\{f_1, f_2\}$ with both endpoints in $V^{(i)}$; a graph with at most $2$ edges is bipartite and hence $2$-colorable (so $3$-colorable). Color $V^{(i)}$ to satisfy them.
- For each $i \notin B$, start with $c|_{V^{(i)}} = c_0$. Consider the remaining edges $E' \subseteq \{f_1, f_2\}$ (each joining two distinct copies, at least one outside $B$). Note $|E'| \le 2 - |B|$:
  - If $|B| = 2$, then $E' = \emptyset$.
  - If $|B| = 1$, then $|E'| \le 1$; if $E' = \{f_2\}$ joins $V^{(j)}$ ($j \notin B$) to another copy, pick $\pi_j \in S_3$ so that $\pi_j(c_0(f_2 \cap V^{(j)}))$ differs from the already chosen color of the other endpoint of $f_2$.
  - If $|B| = 0$ and $|E'| = 2$: if $f_1, f_2$ form a simple forest (distinct pairs of copies), orient each edge away from a root in each tree component and permute each non-root copy by $S_3$ to satisfy its incoming edge. If both $f_1, f_2$ join the same two copies $V^{(k_1)}$ and $V^{(k_2)}$, keep $c|_{V^{(k_1)}} = c_0$ and choose $\pi_{k_2} \in S_3$ avoiding the color of $f_1 \cap V^{(k_1)}$ at $f_1 \cap V^{(k_2)}$ ($2$ forbidden permutations) and the color of $f_2 \cap V^{(k_1)}$ at $f_2 \cap V^{(k_2)}$ ($2$ forbidden permutations); since $|S_3| = 6 > 2 + 2$, at least $2$ valid permutations exist.

Thus at most $|B| \le 2$ copies are broken. Every hub $A_{\vec{e}}$ therefore has at most $2$ forced edges, so it is $3$-colorable by (K1). All gadgets extend by Lemma 1.

### Case 2: $f_1$ has both endpoints in $V$, and $f_2 = \{p, q\}$ has $p \notin V$.

If $f_1$ joins two distinct copies $V^{(k_1)}$ and $V^{(k_2)}$, set $c = c_0$ on all $6$ copies and permute $V^{(k_2)}$ by an element of $S_3$ so $f_1$ is satisfied; then $0$ copies are broken, and we are strictly inside Case 3 Subcase A (with a single added edge $f_2$).

Otherwise, both endpoints of $f_1$ lie in a single copy $V^{(i_0)}$. Let $\vec{e}_1 \in E_0^6$ be the hub containing $p$ (so $p \in A_{\vec{e}_1}$ or $p \in I_{\vec{e}_1, i_1}$). Notice that $V^{(i_0)}$ contains a single edge $e_{i_0} = \{u_{i_0}, v_{i_0}\}$ participating in hub $\vec{e}_1$. Because the $2$-edge graph $\{f_1, e_{i_0}\}$ on $V^{(i_0)}$ is bipartite (even if $f_1 = e_{i_0}$, a $1$-edge graph is bipartite), we can color $V^{(i_0)}$ to satisfy $f_1$ **and** $c(u_{i_0}) \ne c(v_{i_0})$. Color all $V^{(k)}$ ($k \ne i_0$) with $c_0$. Then hub $\vec{e}_1$ has **$0$ forced edges** (all $6$ copies have $c(u_k) \ne c(v_k)$ in $\vec{e}_1$), and every hub $\vec{e}' \ne \vec{e}_1$ has at most $1$ forced edge (namely $\{x'_{i_0}, y'_{i_0}\}$).

Now place $q$:
- **2a. $q \in V$:** If $p \in A_{\vec{e}_1}$, color $A_{\vec{e}_1}$ with $c(p) \ne c(q)$ ($0$ forced edges). If $p \in I_{\vec{e}_1, i_1}$ and $q \in \{u_{i_1}, v_{i_1}\}$, extend $S_{\vec{e}_1, i_1} + f_2$ by **Lemma 2** (since $c(u_{i_1}) \ne c(v_{i_1})$) and color the remaining $2$ vertices of $A_{\vec{e}_1}$ arbitrarily. If $p \in I_{\vec{e}_1, i_1}$ and $q \notin \{u_{i_1}, v_{i_1}\}$, color $A_{\vec{e}_1}$ arbitrarily and extend $S_{\vec{e}_1, i_1}$ with $c(p) \ne c(q)$ by **Lemma 3**.
- **2b. $q \in A_{\vec{e}_2}$ ($\vec{e}_2 \ne \vec{e}_1$):** Color $A_{\vec{e}_2}$ satisfying its $\le 1$ forced edge (fixing $c(q)$). Then handle $p$ exactly as in 2a.
- **2c. $q \in A_{\vec{e}_1}$ (same hub):** If $p \in A_{\vec{e}_1}$, color $A_{\vec{e}_1}$ with $c(p) \ne c(q)$ ($0$ forced edges). If $p \in I_{\vec{e}_1, i_1}$ and $q \in \{x_{i_1}, y_{i_1}\}$, extend $S_{\vec{e}_1, i_1} + f_2$ by **Lemma 2** and color the other $2$ hub vertices arbitrarily. If $p \in I_{\vec{e}_1, i_1}$ and $q \notin \{x_{i_1}, y_{i_1}\}$, color $A_{\vec{e}_1}$ arbitrarily and extend $S_{\vec{e}_1, i_1}$ with $c(p) \ne c(q)$ by **Lemma 3**.
- **2d. $q \in I_{\vec{e}_2, j}$ ($\vec{e}_2 \ne \vec{e}_1$):** Color $A_{\vec{e}_2}$ satisfying its $\le 1$ forced edge (so $(c(u'_j) \ne c(v'_j)) \lor (c(x'_j) \ne c(y'_j))$ holds for $S_{\vec{e}_2, j}$), and extend $S_{\vec{e}_2, j}$ by **Lemma 1** (fixing $c(q)$). Then handle $p$ in hub $\vec{e}_1$ (which has $0$ forced edges!) exactly as in 2a.
- **2e. $q \in I_{\vec{e}_1, j}$ (same hub):** If $p \in A_{\vec{e}_1}$, swap the roles of $p$ and $q$ and apply 2c. If $p \in I_{\vec{e}_1, i_1}$ and $j = i_1$, extend $S_{\vec{e}_1, i_1} + f_2$ by **Lemma 2** and color the other $2$ hub vertices arbitrarily. If $p \in I_{\vec{e}_1, i_1}$ and $j \ne i_1$, color $A_{\vec{e}_1}$ arbitrarily, extend $S_{\vec{e}_1, i_1}$ by **Lemma 1** (fixing $c(p)$), and extend $S_{\vec{e}_1, j}$ with $c(q) \ne c(p)$ by **Lemma 3**.

Every remaining hub has $\le 1$ forced edge (hence $3$-colorable by (K1)), and all untouched gadgets extend by Lemma 1.

### Case 3: Both $f_1, f_2$ have at least one endpoint outside $V$.

Start with $c|_{V^{(i)}} = c_0$ for all $i \in \{1, \dots, 6\}$. Thus initially $0$ copies are broken, every hub has $0$ forced edges, and every gadget $S_{\vec{e}, i}$ has $c(u_i) \ne c(v_i)$. (In a few subcases below we selectively permute one intact copy by $S_3$ or recolor one copy $V^{(k)}$, explicitly coloring the remaining hubs afterwards.)

For each internal set $I_{\vec{e}, i} \in \mathcal{I}$, let $d(I_{\vec{e}, i}) \in \{0, 1, 2\}$ be the number of edges in $\{f_1, f_2\}$ with at least one endpoint in $I_{\vec{e}, i}$.

#### Subcase 3A: $d(I_{\vec{e}, i}) \le 1$ for every $I_{\vec{e}, i} \in \mathcal{I}$.

1. Color $V$ with $c_0$.
2. Color all hubs $A$ to satisfy whichever edges of $\{f_1, f_2\}$ have both endpoints in $V \cup A$ (at most $2$ edges on $A$ with $0$ forced edges: if an edge connects $a \in A$ to $v \in V$, pick $c(a) \ne c(v)$; if two edges hit the same $a \in A$ from $V$, $3 - 2 = 1$ color remains for $a$; if edges join vertices of $A$, a $\le 2$-edge graph is $2$-colorable; if one edge $\{a, b\}$ lies in $A$ and the other $\{a, v\}$ joins $a$ to $v \in V$, pick $c(a) \ne c(v)$ and then $c(b) \ne c(a)$).
3. Every $I_{\vec{e}, i}$ with $d(I_{\vec{e}, i}) = 1$ meets a unique added edge $f_r = \{p, q\}$ with $p \in I_{\vec{e}, i}$:
   - If $q \in I_{\vec{e}, i} \cup \{u_i, v_i, x_i, y_i\}$, then $f_r$ is a non-edge of $S_{\vec{e}, i}$ not joining two equal-colored terminals (since $p \in I_{\vec{e}, i}$ is not a terminal!), so $S_{\vec{e}, i} + f_r$ extends by **Lemma 4**.
   - If $q \in V \cup A \setminus \{u_i, v_i, x_i, y_i\}$, then $c(q)$ is already fixed, so $S_{\vec{e}, i}$ extends with $c(p) \ne c(q)$ by **Lemma 3**.
   - If $q \in I'$ for some $I' \ne I_{\vec{e}, i}$, then since $d(I') = 1$ as well, $f_r$ is the unique added edge touching either $I_{\vec{e}, i}$ or $I'$. Extend $S_{\vec{e}, i}$ by **Lemma 1** (fixing $c(p)$), then extend $S'$ with $c(q) \ne c(p)$ by **Lemma 3**.

#### Subcase 3B: Some $I_1 = I_{\vec{e}_1, i_1}$ has $d(I_1) = 2$.

Write $f_1 = \{p_1, q_1\}$ and $f_2 = \{p_2, q_2\}$ with $p_1, p_2 \in I_1$ (possibly $p_1 = p_2$). Let $S_1 = S_{\vec{e}_1, i_1}$ with terminals $(u_1, v_1, x_1, y_1)$, $A_{\mathrm{other}} = A \setminus \{x_1, y_1\}$, and $V_{\mathrm{other}} = V \setminus \{u_1, v_1\}$. Note that the sets $V(S_1)$, $\bigcup_{I_2 \ne I_1} I_2$, $A_{\mathrm{other}}$, and $V_{\mathrm{other}}$ partition $V(G)$, and every $q_r$ belongs to one of them:

1. **$q_1, q_2 \in V(S_1)$:** Color $V$ with $c_0$. Extend $S_1 + \{f_1, f_2\}$ by **Lemma 2** (fixing $c(x_1), c(y_1)$). Color all remaining vertices of $A$ arbitrarily.
2. **$q_1 \in V(S_1)$, $q_2 \notin V(S_1)$:** Color $V$ with $c_0$. Extend $S_1 + f_1$ by **Lemma 2** (fixing $c(p_2), c(x_1), c(y_1)$).
   - If $q_2 \in I_2$ ($I_2 \ne I_1$, gadget $S_2$): color all remaining vertices of $A$ arbitrarily (fixing $S_2$'s hub terminals, whether or not $S_2$ shares a hub vertex with $S_1$), and extend $S_2$ with $c(q_2) \ne c(p_2)$ by **Lemma 3**.
   - If $q_2 \in A_{\mathrm{other}}$: set $c(q_2) \ne c(p_2)$ and color all remaining vertices of $A$ arbitrarily.
   - If $q_2 \in V^{(k)}$ with $k \ne i_1$: apply an $S_3$-permutation to $V^{(k)}$ so that $c(q_2) \ne c(p_2)$, then color all remaining vertices of $A$ arbitrarily. (Since $k \ne i_1$, $c(u_1), c(v_1)$ are unchanged and all $6$ copies remain intact.)
   - If $q_2 \in V^{(i_1)} \setminus \{u_1, v_1\}$: recolor every vertex of $V^{(i_1)} \setminus \{u_1, v_1\}$ to a single color $c^* \ne c(p_2)$, then color the remaining vertices of $A_{\vec{e}_1}$ arbitrarily ($0$ forced edges, since $c(u_1), c(v_1)$ are unchanged) and color every other hub $A_{\vec{e}'}$ ($\vec{e}' \ne \vec{e}_1$) to satisfy its at most $1$ forced edge (from copy $i_1$, by (K1)).
3. **$q_1, q_2 \in I_2$ (same $I_2 \ne I_1$, gadget $S_2$):** Color $V$ with $c_0$. Since $S_1$ and $S_2$ correspond to distinct edges of $K_4$ (if $\vec{e}_1 = \vec{e}_2$) or belong to distinct hubs (if $\vec{e}_1 \ne \vec{e}_2$), we have $|\{x_1, y_1\} \cap \{x_2, y_2\}| \in \{0, 1\}$. Extend $S_1 \cup S_2 + \{f_1, f_2\}$ by **Lemma 7a** (if intersection size $0$) or **Lemma 7b** (if intersection size $1$), then color all remaining vertices of $A$ arbitrarily.
4. **$q_1 \in I_2$, $q_2 \in I_3$ (distinct $I_2, I_3$, both $\ne I_1$, gadgets $S_2, S_3$):** Color $V$ with $c_0$, color all hubs $A$ arbitrarily, extend $S_1$ by **Lemma 1** (fixing $c(p_1), c(p_2)$), extend $S_2$ with $c(q_1) \ne c(p_1)$ by **Lemma 3**, and extend $S_3$ with $c(q_2) \ne c(p_2)$ by **Lemma 3**.
5. **$q_1 \in I_2$ ($I_2 \ne I_1$, gadget $S_2$), $q_2 \in A_{\mathrm{other}}$:** Color $V$ with $c_0$, color all hubs $A$ arbitrarily (fixing $c(q_2)$), extend $S_1$ with $c(p_2) \ne c(q_2)$ by **Lemma 3** (fixing $c(p_1)$), and extend $S_2$ with $c(q_1) \ne c(p_1)$ by **Lemma 3**.
6. **$q_1 \in I_2$ ($I_2 \ne I_1$, gadget $S_2$), $q_2 \in V_{\mathrm{other}}$:** Color $V$ with $c_0$ (fixing $c(q_2)$), color all hubs $A$ arbitrarily, extend $S_1$ with $c(p_2) \ne c(q_2)$ by **Lemma 3** (fixing $c(p_1)$), and extend $S_2$ with $c(q_1) \ne c(p_1)$ by **Lemma 3**.
7. **$q_1, q_2 \in A_{\mathrm{other}}$:** Color $V$ with $c_0$. Recall $A$ is an independent set in $G$.
   - If $p_1 = p_2$: set $c(q_1) = c(q_2) = 0$, color all remaining vertices of $A$ arbitrarily, and extend $S_1$ with $c(p_1) \ne 0$ by **Lemma 3**.
   - If $p_1 \ne p_2$: color $A_{\mathrm{other}} = A \setminus \{x_1, y_1\}$ arbitrarily (fixing $c(q_1), c(q_2)$ while leaving $x_1, y_1$ free), and extend $S_1$ with $c(p_1) \ne c(q_1)$ and $c(p_2) \ne c(q_2)$ by **Lemma 6**, which also assigns $c(x_1), c(y_1)$ freely (note $0$ forced edges are created in any hub since all copies of $V$ are colored by $c_0$, and Lemma 6 holds whether $q_1 = q_2$ or $q_1 \ne q_2$).
8. **$q_1 \in A_{\mathrm{other}}$, $q_2 \in V_{\mathrm{other}}$:** Color $V$ with $c_0$ (fixing $c(q_2)$), color all vertices of $A \setminus \{q_1\}$ arbitrarily (this fixes $x_1, y_1$ since $q_1 \notin \{x_1, y_1\}$), extend $S_1$ with $c(p_2) \ne c(q_2)$ by **Lemma 3** (fixing $c(p_1)$), and set $c(q_1) \ne c(p_1)$.
9. **$q_1, q_2 \in V_{\mathrm{other}}$:** Let $q_1 \in V^{(k_1)}$ and $q_2 \in V^{(k_2)}$.
   - **9a ($k_1 \ne k_2$):** Without loss of generality $k_2 \ne i_1$. Color $V$ with $c_0$, color all hubs $A$ arbitrarily, extend $S_1$ with $c(p_1) \ne c(q_1)$ by **Lemma 3** (fixing $c(p_2)$), and apply an $S_3$-permutation to $V^{(k_2)}$ so that $c(q_2) \ne c(p_2)$. (Since $k_2 \notin \{i_1, k_1\}$, $c(u_1), c(v_1), c(q_1)$ are unchanged and all $6$ copies remain intact.)
   - **9b ($k_1 = k_2 = i_1$):** Color $V$ with $c_0$, color all vertices of $A_{\vec{e}_1}$ arbitrarily, and extend $S_1$ by **Lemma 1** (fixing $c(p_1), c(p_2)$). Recolor $V^{(i_1)} \setminus \{u_1, v_1\}$ so that $c(q_1) \ne c(p_1)$ and $c(q_2) \ne c(p_2)$ (if $q_1 = q_2$, choose a color in $\{0, 1, 2\} \setminus \{c(p_1), c(p_2)\}$, which is nonempty; otherwise choose $c(q_1)$ and $c(q_2)$ independently and set all other vertices of $V^{(i_1)} \setminus \{u_1, v_1\}$ to $0$). Hub $\vec{e}_1$ still has $0$ forced edges; color every other hub $A_{\vec{e}'}$ ($\vec{e}' \ne \vec{e}_1$) to satisfy its at most $1$ forced edge (from copy $i_1$, by (K1)).
   - **9c ($k_1 = k_2 = k \ne i_1$):** Color $V$ with $c_0$ and extend $S_1$ by **Lemma 1** (fixing $c(p_1), c(p_2), c(x_1), c(y_1)$). Since $k \ne i_1$, the pairs $\{x_1, y_1\}$ and $\{x_k, y_k\}$ in $A_{\vec{e}_1}$ are distinct; by (K2), extend $c|_{\{x_1, y_1\}}$ to $A_{\vec{e}_1}$ so that $c(x_k) \ne c(y_k)$. Recolor $V^{(k)}$ so that $c(q_1) \ne c(p_1)$ and $c(q_2) \ne c(p_2)$ (as in 9b, possible whether $q_1 = q_2$ or $q_1 \ne q_2$). Finally, color every other hub $A_{\vec{e}'}$ ($\vec{e}' \ne \vec{e}_1$) to satisfy its at most $1$ forced edge (from copy $k$, by (K1)).

In every subcase, all remaining untouched gadgets extend by **Lemma 1**. Hence $G$ is $2$-resiliently $3$-colorable. $\square$

---

## 6. Corollary for All `k >= 3`

By Observation 2 of Kun and Reyzin (`arXiv:1402.4376v2`), if $G$ is $2$-resiliently $k$-colorable, then adding a universal vertex adjacent to every vertex of $G$ produces a $2$-resiliently $(k+1)$-colorable graph $G'$ (and any $(k+1)$-coloring of $G'$ yields a $k$-coloring of $G$). By induction from $k = 3$, it is NP-hard to $k$-color a $2$-resiliently $k$-colorable graph for every fixed $k \ge 3$. $\square$

*(Remark: Combined with the post-2014 unconditional hardness of $(2m-1)$-coloring $m$-colorable graphs — Barto–Bulín–Krokhin–Opršal 2019 / Wrochna–Živný 2020 — and Observation 3, the unconditional lower-bound frontier in Figure 1 of `arXiv:1402.4376v2` now includes `(3, 2), (4, 2)` and `(2m-1, m-1)` for all `m >= 3`. Cells such as `(4, 3), (4, 4), (4, 5)` and `(5, 3)..(5, 9)` remain open.)*

---

## 7. Verification Receipt

Ran `.venv/bin/python targets/kun-1402.4376-resilient-coloring/verify.py` (exit code `0`):
- `BRINKMANN CHECK PASS: n=21, m=42, 4-regular, girth=5, not 3-colorable`
- `LEMMA 0 PASS: n=23, m=42, |I|=19, girth=5, no terminal edges, N(t) pairwise disjoint`
- `LEMMA 1 PASS: Exact OR2NEQ verified on all 81 terminal colorings`
- `LEMMA 2 PASS: All 22155 pairs of non-edges extend both (u=0,v=1) and (x=0,y=1)`
- `LEMMA 3 PASS: All 513 checks of (u=0,v=1, x=cx, y=cy, w!=c) pass`
- `LEMMA 4 PASS: All 1884 checks of (u=0,v=1, x=cx, y=cy, +1 non-edge) pass`
- `LEMMA 5 PASS: All 11959 checks of (u=0,v=1, +1 non-edge, w!=c) pass`
- `LEMMA 6 PASS: All 1890 checks of (u=0,v=1, w1!=c1, w2!=c2) for w1!=w2 in I U {x,y} pass`
- `LEMMA 7a PASS: All 6936 distinct mask/perm pairs (all w1,w2,w1',w2' in I U {x,y})`
- `LEMMA 7b PASS: All 1801824 distinct shared-hub mask/perm pairs`
- `K4 HUB LEMMAS PASS`
- `V-COPY 2-EDGE CHECK PASS`
- `PASS`

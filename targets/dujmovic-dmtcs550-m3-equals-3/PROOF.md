# Proof That $m(3) = 3$ (Dujmović & Wood, *DMTCS* Vol. 13:3, 2011)

We prove the conjecture on p. 40 of Dujmović and Wood (*DMTCS* Vol. 13:3, 2011, `doi:10.46298/dmtcs.550`):

> $m(3) = 3$, i.e., there exists a $3$-tree $Q$ with a smooth degree-$4$ tree decomposition of width $3$ such that $\operatorname{bt}(Q) = 4$.

(Together with the known lower bound $m(3) \ge 3$ of Vandenbussche, West, and Yu, *SIAM J. Discrete Math.* **23**(3), 2009, pp. 1455–1464, this settles $m(3) = 3$ exactly. Indeed, our construction yields such an $n$-vertex $3$-tree for every $n \ge 1{,}067$.)

---

## 1. Construction of $Q$

Start with a triangle $K := \{u_1, u_2, u_3\}$. Add pairwise distinct new vertices in the following stages (each added onto an existing $3$-clique, i.e., made adjacent to exactly those $3$ vertices):

1. **Backbone set $S$:** Add $19$ vertices $v_1, \dots, v_{19}$ onto $K = \{u_1, u_2, u_3\}$.
2. **Spacer vertices $W$:** For each $i \in \{1, \dots, 19\}$, add $5$ vertices $w_{i,1}, \dots, w_{i,5}$ onto $\{u_2, u_3, v_i\}$.
3. **Branching vertices $X$:** For each $i \in \{1, \dots, 19\}$, add $5$ vertices $x_{i,1}, \dots, x_{i,5}$ onto $\{u_2, u_3, v_i\}$.
4. **Triple-group leaves $G$:** For each $i \in \{1, \dots, 19\}$ and each $j \in \{1, \dots, 5\}$, add:
   - $3$ vertices $G_1(i, j) := \{a_{i,j,1}, a_{i,j,2}, a_{i,j,3}\}$ onto $\{u_3, v_i, x_{i,j}\}$ (missing $u_2$),
   - $3$ vertices $G_2(i, j) := \{b_{i,j,1}, b_{i,j,2}, b_{i,j,3}\}$ onto $\{u_2, v_i, x_{i,j}\}$ (missing $u_3$),
   - $3$ vertices $G_3(i, j) := \{c_{i,j,1}, c_{i,j,2}, c_{i,j,3}\}$ onto $\{u_2, u_3, x_{i,j}\}$ (missing $v_i$).

The total number of vertices is
$$|V(Q)| = 3 + 19 + 19 \cdot 5 + 19 \cdot 5 + 19 \cdot 5 \cdot 9 = 1{,}067,$$
and since $Q$ is built from $K_4$ (namely $K \cup \{v_1\}$) by adding $1{,}063$ vertices of degree $3$ onto existing triangles, $Q$ is a simple $3$-tree with $|E(Q)| = 6 + 3 \cdot 1{,}063 = 3{,}195 = 3|V(Q)| - 6$ edges. (For any $n > 1{,}067$, adding $n - 1{,}067$ further simplicial vertices $v_{20}, \dots, v_{n - 1048}$ onto $K$ preserves all properties below, with $\operatorname{bt}(G_n) \ge \operatorname{bt}(Q) = 4$ by subgraph monotonicity.)

---

## 2. Smooth Degree-$4$ Tree Decomposition of Width $3$

Define the following $4$-element bags:
- $B_i := \{u_1, u_2, u_3, v_i\}$ for $1 \le i \le 19$,
- $W_{i,j} := \{u_2, u_3, v_i, w_{i,j}\}$ for $1 \le i \le 19$, $1 \le j \le 5$,
- $D_{i,j} := \{u_2, u_3, v_i, x_{i,j}\}$ for $1 \le i \le 19$, $1 \le j \le 5$,
- $A_{i,j,t} := \{u_3, v_i, x_{i,j}, a_{i,j,t}\}$, $B'_{i,j,t} := \{u_2, v_i, x_{i,j}, b_{i,j,t}\}$, $C_{i,j,t} := \{u_2, u_3, x_{i,j}, c_{i,j,t}\}$ for $1 \le i \le 19$, $1 \le j \le 5$, $1 \le t \le 3$.

Connect these $19 + 95 + 95 + 855 = 1{,}064$ bags into a host tree $T$ via the following $1{,}063$ edges (each annotated with its intersection of size exactly $3$):
- $B_i - B_{i+1}$ for $1 \le i \le 18$: intersection $\{u_1, u_2, u_3\}$ (size $3$).
- $B_i - W_{i,1}$ for $1 \le i \le 19$: intersection $\{u_2, u_3, v_i\}$ (size $3$).
- $W_{i,j} - W_{i,j+1}$ for $1 \le i \le 19$, $1 \le j \le 4$: intersection $\{u_2, u_3, v_i\}$ (size $3$).
- $W_{i,j} - D_{i,j}$ for $1 \le i \le 19$, $1 \le j \le 5$: intersection $\{u_2, u_3, v_i\}$ (size $3$).
- $D_{i,j} - A_{i,j,1}$, $D_{i,j} - B'_{i,j,1}$, $D_{i,j} - C_{i,j,1}$ for all $i, j$: intersections $\{u_3, v_i, x_{i,j}\}$, $\{u_2, v_i, x_{i,j}\}$, $\{u_2, u_3, x_{i,j}\}$ (all size $3$).
- $A_{i,j,t} - A_{i,j,t+1}$, $B'_{i,j,t} - B'_{i,j,t+1}$, $C_{i,j,t} - C_{i,j,t+1}$ for all $i, j$ and $t \in \{1, 2\}$: intersections of size $3$.

Check all axioms:
1. **$T$ is a tree:** Starting from the path $B_1 - \dots - B_{19}$, each $W_{i,1..5}$ is a pendant path attached to $B_i$; each $D_{i,j}$ is a leaf attached to $W_{i,j}$; and each $A_{i,j,1..3}$, $B'_{i,j,1..3}$, $C_{i,j,1..3}$ is a pendant path attached to $D_{i,j}$.
2. **Bag sizes and smoothness:** Every bag has size $4$ (width $3$), and every edge of $T$ joins two bags with intersection of size exactly $3$.
3. **Edge coverage:** Every vertex $z \in V(Q) \setminus K$ appears together with its three earlier neighbors inside the bag named after $z$, and the three edges of $K$ lie in $B_1$.
4. **Connected vertex subtrees:**
   - $u_1$ appears in the path $B_1 - \dots - B_{19}$ (connected).
   - $u_2$ appears in all bags except $A_{i,j,t}$, which are pendant paths whose removal leaves a connected subtree of $T$.
   - $u_3$ appears in all bags except $B'_{i,j,t}$, leaving a connected subtree of $T$.
   - $v_i$ appears in $B_i$, $W_{i,1..5}$, $D_{i,1..5}$, $A_{i,1..5,1..3}$, and $B'_{i,1..5,1..3}$ (connected).
   - $x_{i,j}$ appears in $D_{i,j}$ together with $A_{i,j,1..3}$, $B'_{i,j,1..3}$, $C_{i,j,1..3}$ (connected).
   - Each $w_{i,j}$, $a_{i,j,t}$, $b_{i,j,t}$, $c_{i,j,t}$ appears in a single bag (connected).
5. **Maximum degree $\Delta(T) = 4$:**
   - $\deg_T(B_i) \le 3$ (neighbors among $B_{i-1}, B_{i+1}, W_{i,1}$).
   - $\deg_T(W_{i,j}) \le 3$ (neighbors among $B_i$ or $W_{i,j-1}$, $W_{i,j+1}$, and $D_{i,j}$).
   - $\deg_T(D_{i,j}) = 4$ (neighbors $W_{i,j}, A_{i,j,1}, B'_{i,j,1}, C_{i,j,1}$).
   - $\deg_T(A_{i,j,t}), \deg_T(B'_{i,j,t}), \deg_T(C_{i,j,t}) \le 2$.

*(Remark: The spacer vertices $w_{i,j}$ exist solely to give each branching bag $D_{i,j}$ parent-degree $1$ rather than $2$, so attaching three child paths yields degree $4$. If $n > 1{,}067$, extending the path $B_1 - \dots - B_{19}$ by $B_{20} - \dots - B_{n - 1048}$ keeps $\Delta(T) = 4$.)*

---

## 3. Proof That $\operatorname{bt}(Q) = 4$

Since every $k$-tree has book thickness at most $k + 1$ (Ganley and Heath 2001), we have $\operatorname{bt}(Q) \le 4$. Suppose for the sake of contradiction that $Q$ admits a $3$-page book embedding on a circle with edge coloring $\operatorname{col} : E(Q) \to \{1, 2, 3\}$. For distinct vertices $p, q$ on the circle, let $(p, q)$ denote the open arc proceeding clockwise from $p$ to $q$ (excluding $p$ and $q$). Two chords $ab$ and $cd$ (with distinct endpoints) cross if and only if their endpoints alternate along the circle ($a, c, b, d$ or $a, d, b, c$ in clockwise order).

### Claim 1 (Forced Coloring Frame on $K \cup S$)

Keep the construction labels $K = \{u_1, u_2, u_3\}$ fixed. There exist a permutation $(k_1, k_2, k_3)$ of the fixed set $\{u_1, u_2, u_3\}$, a choice of circle orientation (clockwise vs. anticlockwise), a permutation of the colors $\{1, 2, 3\}$, and seven distinct vertices $s_1, \dots, s_7 \in S$ appearing in clockwise cyclic order
$$k_1,\; k_2,\; k_3,\; s_1,\; s_2,\; s_3,\; s_4,\; s_5,\; s_6,\; s_7$$
such that:
1. $\operatorname{col}(u_r s_j) = r$ for every $r \in \{1, 2, 3\}$ and every $j \in \{3, 4, 5\}$; and
2. for every vertex $q \in (s_3, s_5)$ and every $r \in \{1, 2, 3\}$, if $q u_r \in E(Q)$ then $\operatorname{col}(q u_r) = r$.

**Proof.** The three fixed vertices of $K = \{u_1, u_2, u_3\}$ partition the remainder of the circle into three open arcs. Since $|S| = 19 = 3 \cdot 6 + 1$, by the pigeonhole principle one open arc contains at least $7$ vertices of $S$. Let $(k_1, k_2, k_3)$ be the permutation of $\{u_1, u_2, u_3\}$ (with the appropriate choice of clockwise orientation) such that this arc is $(k_3, k_1)$, and let $s_1, \dots, s_7$ be seven vertices of $S$ in clockwise order inside $(k_3, k_1)$. Cutting the circle in $(s_7, k_1)$ yields the linear order
$$k_1 < k_2 < k_3 < s_1 < s_2 < s_3 < s_4 < s_5 < s_6 < s_7.$$
Let $c_1, c_2, c_3$ be the permutation of $\{1, 2, 3\}$ defined by $k_a = u_{c_a}$ for $a \in \{1, 2, 3\}$. The three chords $k_1 s_1, k_2 s_2, k_3 s_3$ pairwise cross, so by permuting the color palette $\{1, 2, 3\}$ we may assume $\operatorname{col}(k_1 s_1) = c_1$, $\operatorname{col}(k_2 s_2) = c_2$, and $\operatorname{col}(k_3 s_3) = c_3$.
- For every $j \in \{4, 5, 6, 7\}$, the chord $k_3 s_j$ crosses $k_1 s_1$ ($k_1 < k_3 < s_1 < s_j$) and $k_2 s_2$ ($k_2 < k_3 < s_2 < s_j$), forcing $\operatorname{col}(k_3 s_j) = c_3$. Thus $\operatorname{col}(k_3 s_j) = c_3$ for all $j \in \{3, 4, 5, 6, 7\}$.
- For every $j \in \{3, 4, 5, 6\}$, the chord $k_2 s_j$ crosses $k_1 s_1$ ($k_1 < k_2 < s_1 < s_j$) and $k_3 s_7$ ($k_2 < k_3 < s_j < s_7$), forcing $\operatorname{col}(k_2 s_j) = c_2$. Thus $\operatorname{col}(k_2 s_j) = c_2$ for all $j \in \{2, 3, 4, 5, 6\}$.
- For every $j \in \{2, 3, 4, 5\}$, the chord $k_1 s_j$ crosses $k_2 s_6$ ($k_1 < k_2 < s_j < s_6$) and $k_3 s_7$ ($k_1 < k_3 < s_j < s_7$), forcing $\operatorname{col}(k_1 s_j) = c_1$. Thus $\operatorname{col}(k_1 s_j) = c_1$ for all $j \in \{1, 2, 3, 4, 5\}$.

Because $k_a = u_{c_a}$ and $\{c_1, c_2, c_3\} = \{1, 2, 3\}$, this gives (1). For (2), let $q \in (s_3, s_5)$, so $k_1 < k_2 < k_3 < s_1 < s_2 < s_3 < q < s_5 < s_6 < s_7$:
- If $q k_1 \in E(Q)$, then $q k_1$ crosses $k_2 s_6$ ($c_2$) and $k_3 s_7$ ($c_3$), so $\operatorname{col}(q k_1) = c_1$.
- If $q k_2 \in E(Q)$, then $q k_2$ crosses $k_1 s_1$ ($c_1$) and $k_3 s_7$ ($c_3$), so $\operatorname{col}(q k_2) = c_2$.
- If $q k_3 \in E(Q)$, then $q k_3$ crosses $k_1 s_1$ ($c_1$) and $k_2 s_2$ ($c_2$), so $\operatorname{col}(q k_3) = c_3$.

Again since $k_a = u_{c_a}$, we obtain $\operatorname{col}(q u_r) = r$ whenever $q u_r \in E(Q)$. $\square$

### Claim 2 (Trapping Neighbors Inside $(s_3, s_5)$)

If $p \in (s_3, s_5)$ and $q \in V(Q) \setminus (K \cup \{s_3, s_5\})$ is adjacent to $p$, then $q \in (s_3, s_5)$.

**Proof.** Otherwise $q$ lies in one of the four open arcs outside $[s_3, s_5]$, and in each case the chord $q p$ crosses three chords of colors $\{c_1, c_2, c_3\} = \{1, 2, 3\}$ from Claim 1(1):
- If $q \in (k_1, k_2)$: $q p$ crosses $k_1 s_3$ ($c_1$), $k_2 s_5$ ($c_2$), and $k_3 s_5$ ($c_3$).
- If $q \in (k_2, k_3)$: $q p$ crosses $k_1 s_3$ ($c_1$), $k_2 s_3$ ($c_2$), and $k_3 s_5$ ($c_3$).
- If $q \in (k_3, s_3)$: $q p$ crosses $k_1 s_3$ ($c_1$), $k_2 s_3$ ($c_2$), and $k_3 s_3$ ($c_3$).
- If $q \in (s_5, k_1)$: $q p$ crosses $k_1 s_5$ ($c_1$), $k_2 s_5$ ($c_2$), and $k_3 s_5$ ($c_3$).

Each case contradicts $\operatorname{col}$ having only $3$ colors. $\square$

### Claim 3 (Isolating One Branching Vertex and Its $9$ Leaves)

Let $i^* \in \{1, \dots, 19\}$ be the index with $v := s_4 = v_{i^*}$. There exist an open arc $I \subseteq (s_3, s_5) \setminus \{v\}$, an index $j^* \in \{1, \dots, 5\}$, and a vertex $x^* := x_{i^*, j^*} \in I$ such that:
1. All $9$ leaf vertices $G^* := G_1(i^*, j^*) \cup G_2(i^*, j^*) \cup G_3(i^*, j^*)$ lie in $I \setminus \{x^*\}$.
2. Writing $(p_1, p_2, p_3) := (v, u_2, u_3)$, every edge $q p_t$ with $q \in G^*$ and $t \in \{1, 2, 3\}$ satisfies $\operatorname{col}(q p_t) = t$.

**Proof.** Every $x_{i^*, j}$ ($1 \le j \le 5$) belongs to $V(Q) \setminus (K \cup \{s_3, s_4, s_5\})$ and is adjacent to $v = s_4 \in (s_3, s_5)$. By Claim 2, all five vertices lie in $(s_3, v) \cup (v, s_5)$. By the pigeonhole principle, at least three of them lie in the same one of these two open arcs. Label three such vertices $x_1 < x_2 < x_3$ in the linear order from Claim 1. Note that all three fixed vertices $u_1, u_2, u_3$ satisfy $u_1, u_2, u_3 < s_3$ in this linear order (regardless of the permutation $(k_1, k_2, k_3)$).

- **Case A ($s_3 < x_1 < x_2 < x_3 < v$):** Set $I := (s_3, x_2)$ and $x^* := x_1 \in I$. Note that $x_2, x_3 \in (s_3, s_5)$, so by Claim 1(2) we have $\operatorname{col}(x_2 u_2) = \operatorname{col}(x_3 u_2) = 2$ and $\operatorname{col}(x_2 u_3) = \operatorname{col}(x_3 u_3) = 3$. In particular, $x_2 v$ crosses $x_3 u_2$ ($2$) and $x_3 u_3$ ($3$) (since $u_2, u_3 < x_2 < x_3 < v$), forcing $\operatorname{col}(x_2 v) = 1$.

  Let $q \in G^*$ be any of the $9$ vertices attached to $x^*$. Since $q$ is adjacent to $x^* \in (s_3, s_5)$ and $q \notin K \cup \{s_3, s_5, x_2, v\}$, Claim 2 places $q \in (s_3, s_5) \setminus \{x_2, v\}$.
  - If $q \in (x_2, v)$, then $q x^*$ crosses $x_2 v$ ($1$), $x_2 u_2$ ($2$), and $x_2 u_3$ ($3$) (since $u_2, u_3 < x^* < x_2 < q < v$).
  - If $q \in (v, s_5)$, then $q x^*$ crosses $v u_1$ ($1$), $v u_2$ ($2$), and $v u_3$ ($3$) (since $u_1, u_2, u_3 < x^* < v < q$).

  Both cases are impossible, so $q \in (s_3, x_2) = I$ (and $q \neq x^*$). This proves (1). For (2), let $q \in G^* \subseteq I = (s_3, x_2)$:
  - If $q u_2 \in E(Q)$ then $\operatorname{col}(q u_2) = 2$ by Claim 1(2).
  - If $q u_3 \in E(Q)$ then $\operatorname{col}(q u_3) = 3$ by Claim 1(2).
  - If $q v \in E(Q)$ then $q v$ crosses $x_2 u_2$ ($2$) and $x_2 u_3$ ($3$) (since $u_2, u_3 < q < x_2 < v$), forcing $\operatorname{col}(q v) = 1$.

- **Case B ($v < x_1 < x_2 < x_3 < s_5$):** Set $I := (x_2, s_5)$ and $x^* := x_3 \in I$. By Claim 1(2), $\operatorname{col}(x_1 u_2) = \operatorname{col}(x_2 u_2) = 2$ and $\operatorname{col}(x_1 u_3) = \operatorname{col}(x_2 u_3) = 3$. In particular, $v x_2$ crosses $x_1 u_2$ ($2$) and $x_1 u_3$ ($3$) (since $u_2, u_3 < v < x_1 < x_2$), forcing $\operatorname{col}(v x_2) = 1$.

  For any $q \in G^*$, Claim 2 places $q \in (s_3, s_5) \setminus \{v, x_2\}$.
  - If $q \in (s_3, v)$, then $q x^*$ crosses $v u_1$ ($1$), $v u_2$ ($2$), and $v u_3$ ($3$) (since $u_1, u_2, u_3 < q < v < x^*$).
  - If $q \in (v, x_2)$, then $q x^*$ crosses $v x_2$ ($1$), $x_2 u_2$ ($2$), and $x_2 u_3$ ($3$) (since $u_2, u_3 < v < q < x_2 < x^*$).

  Both cases are impossible, so $q \in (x_2, s_5) = I$ (and $q \neq x^*$). For (2), let $q \in G^* \subseteq I = (x_2, s_5)$:
  - If $q u_2 \in E(Q)$ then $\operatorname{col}(q u_2) = 2$ by Claim 1(2).
  - If $q u_3 \in E(Q)$ then $\operatorname{col}(q u_3) = 3$ by Claim 1(2).
  - If $q v \in E(Q)$ then $v q$ crosses $x_2 u_2$ ($2$) and $x_2 u_3$ ($3$) (since $u_2, u_3 < v < x_2 < q$), forcing $\operatorname{col}(q v) = 1$. $\square$

### Claim 4 (Final Contradiction Inside $I$)

Let $I$, $x^* \in I$, and $(p_1, p_2, p_3) = (v, u_2, u_3)$ be as in Claim 3. Relabel $(G_1(i^*, j^*), G_2(i^*, j^*), G_3(i^*, j^*))$ to match $(p_1, p_2, p_3) = (v, u_2, u_3)$ by setting
$$H_1 := G_3(i^*, j^*),\qquad H_2 := G_1(i^*, j^*),\qquad H_3 := G_2(i^*, j^*).$$
Note that $p_1, p_2, p_3$ all lie outside the closure of $I$, and by Section 1 and Claim 3(2), every $q \in H_r$ ($r \in \{1, 2, 3\}$) is adjacent to $x^*$ and to both vertices in $\{p_1, p_2, p_3\} \setminus \{p_r\}$, with $\operatorname{col}(q p_t) = t$ for each $t \in \{1, 2, 3\} \setminus \{r\}$ ($H_1$ misses $p_1 = v$; $H_2$ misses $p_2 = u_2$; $H_3$ misses $p_3 = u_3$).

Remove $x^*$ from $I$, partitioning $I \setminus \{x^*\}$ into two disjoint open sub-arcs: $I_L$ (preceding $x^*$ clockwise inside $I$) and $I_R$ (following $x^*$ clockwise inside $I$).

Since $|H_1| = |H_2| = |H_3| = 3$, each $H_r$ places at least $2$ vertices in $I_L$ or at least $2$ vertices in $I_R$. By the pigeonhole principle applied to the $3$ sets $H_1, H_2, H_3$ and the $2$ sub-arcs $I_L, I_R$, some sub-arc $J \in \{I_L, I_R\}$ contains at least $2$ vertices from each of two distinct sets $H_r$ and $H_s$ ($r \neq s$). Write $\{g, g'\} \subseteq H_r \cap J$ and $\{h, h'\} \subseteq H_s \cap J$.

- **If $J = I_L$:** Let $z$ be the earliest vertex of $\{g, g', h, h'\}$ in clockwise order along $I_L$. Then the remaining three vertices of $\{g, g', h, h'\}$ all lie strictly inside the open arc $(z, x^*) \subseteq I_L$; in particular, $(z, x^*)$ contains at least one vertex $q_r \in H_r$ and at least one vertex $q_s \in H_s$. Because $p_1, p_2, p_3$ all lie outside $I$ (hence in the complementary open arc $(x^*, z)$), for every $q \in \{q_r, q_s\}$ and every $p_t$ adjacent to $q$, the cyclic order around the circle is $z, q, x^*, p_t$, so the chord $z x^*$ crosses $q p_t$ (of color $t$). Since $r \neq s$,
  $$(\{1, 2, 3\} \setminus \{r\}) \cup (\{1, 2, 3\} \setminus \{s\}) = \{1, 2, 3\},$$
  so the chord $z x^*$ crosses edges of all three colors $1, 2, 3$ — contradiction!

- **If $J = I_R$:** Let $z$ be the latest vertex of $\{g, g', h, h'\}$ in clockwise order along $I_R$. Then the open arc $(x^*, z) \subseteq I_R$ contains at least one vertex $q_r \in H_r$ and at least one vertex $q_s \in H_s$, while $p_1, p_2, p_3 \in (z, x^*)$. Hence for every $q \in \{q_r, q_s\}$ and every $p_t$ adjacent to $q$, the cyclic order is $x^*, q, z, p_t$, so the chord $x^* z$ crosses $q p_t$ (of color $t$). Again $(\{1, 2, 3\} \setminus \{r\}) \cup (\{1, 2, 3\} \setminus \{s\}) = \{1, 2, 3\}$, so $x^* z$ crosses edges of all three colors $1, 2, 3$ — contradiction!

Therefore $\operatorname{bt}(Q) \ge 4$, hence $\operatorname{bt}(Q) = 4$. This proves $m(3) \le 3$, and combining with $m(3) \ge 3$ (Vandenbussche, West, and Yu, 2009) yields **$m(3) = 3$**. $\blacksquare$

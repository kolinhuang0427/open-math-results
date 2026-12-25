# Complete Structural Characterization of Simple Graphs with $\check{s}(G) = |V(G)| - 1$

We give a complete, necessary-and-sufficient, purely structural (coloring-free, polynomial-time-decidable) characterization of all finite simple graphs $G$ satisfying $\check{s}(G) = |V(G)| - 1$, settling Problem 5.3 (Section 5, p. 19) of Casselgren and Petrosyan, *DMTCS* **21**:3 (2019), #11 (`doi:10.23638/dmtcs-21-3-11`; see [TARGET.md](TARGET.md)).

Throughout, all graphs are finite and simple (no loops or multiple edges), and proper edge colorings may use arbitrarily many colors (any edge not incident to vertices required to share a palette can always be assigned a fresh unique color without affecting existing palettes or properness). For a graph $G = (V, E)$, write $n = |V|$, $N(v)$ for the neighborhood of $v$, $\deg(v) = |N(v)|$, $V_d = \{v \in V : \deg(v) = d\}$, and $m_d = |V_d|$. Note that in any proper edge coloring $\phi$, vertices with $S(u, \phi) = S(v, \phi)$ must satisfy $\deg(u) = \deg(v)$.

All finite case claims below are independently verified by exact pure-integer backtracking in [verify.py](verify.py).

---

## 1. Reduction to Graphs Without Isolated Vertices

**Lemma 0 (Isolated vertices).** Let $G = H \cup r K_1$ where $r \ge 0$ and $H$ has no isolated vertices. Then $\check{s}(G) = |V(G)| - 1$ if and only if one of the following holds:
1. $H = \emptyset$ and $r = 2$ (i.e., $G \cong 2K_1$);
2. $H \ne \emptyset$, $r \in \{0, 1\}$, and $\check{s}(H) = |V(H)| - 1$;
3. $H \ne \emptyset$, $r = 2$, and $\check{s}(H) = |V(H)|$ (explicitly characterized by Theorem 5.1 of Casselgren–Petrosyan, p. 17: $H$ is isomorphic to $K_3$, $K_{1,j}$ [$j \ge 2$], $\hat{K}_3^j$ [$j \ge 1$], $\hat{K}_3^{j+}$ [$j \ge 3$], or $K_3 \cup K_{1,j}$ [$j \ge 3$]).

*Proof.* Every isolated vertex has palette $\emptyset$, which cannot equal the nonempty palette of any vertex in $H$. If $H = \emptyset$, then $\check{s}(rK_1) = 1$ (for $r \ge 1$) and $0$ (for $r = 0$), so $\check{s}(rK_1) = r - 1 \iff r = 2$. If $H \ne \emptyset$ and $r = 0$, the claim is tautological. If $H \ne \emptyset$ and $r \ge 1$, then $\check{s}(G) = \check{s}(H) + 1$ and $|V(G)| = |V(H)| + r$, so $|V(G)| - \check{s}(G) = (|V(H)| - \check{s}(H)) + (r - 1)$. Since $|V(H)| - \check{s}(H) \ge 0$ and $r - 1 \ge 0$, this equals $1$ if and only if either ($r = 1$ and $\check{s}(H) = |V(H)| - 1$) or ($r = 2$ and $\check{s}(H) = |V(H)|$). $\square$

---

## 2. Main Theorem

For a simple graph $G = (V, E)$ with no isolated vertices, define:

- A **good pair** is a 2-element subset $\{u, v\} \subseteq V_d$ ($d \ge 1$) such that:
  - if $d = 1$, then $N(u) \ne N(v)$;
  - if $d = 2$, then $u$ and $v$ do not lie in a common triangle ($K_3$);
  - if $d \ge 3$, no further condition is required.

- A **good triple** is a 3-element subset $T = \{u, v, w\} \subseteq V_d$ ($d \ge 1$), setting $W = V \setminus T$, $e_T = |E(G[T])|$, $N_W(T) = \{x \in W : N(x) \cap T \ne \emptyset\}$, and $W_3 = \{x \in W : |N(x) \cap T| = 3\}$, such that:
  - if $d = 1$: the three vertices of $T$ have pairwise distinct neighbors ($|\bigcup_{t \in T} N(t)| = 3$, i.e., the edges incident with $T$ form a matching of size $2$ or $3$);
  - if $d = 2$: no two vertices of $T$ lie in a common $K_3$, $W_3 = \emptyset$, and $G[T]$ does not consist of one edge $ab$ and one vertex $c$ such that the two external neighbors of $c$ are the unique external neighbor of $a$ and the unique external neighbor of $b$ (forming a $C_5$);
  - if $d = 3$: neither ($e_T = 1$ and $|W_3| = 2$) nor ($e_T = 2$, $|W_3| = 1$, and $|N_W(T)| = 2$);
  - if $d = 4$: not ($e_T = 3$ and $|W_3| = 2$);
  - if $d \ge 5$: no further condition is required (every 3-subset of $V_d$ is a good triple).

- An **obstructed pair of good pairs** is a pair of disjoint good pairs $P_1 = \{u_1, v_1\} \subseteq V_{d_1}$ and $P_2 = \{u_2, v_2\} \subseteq V_{d_2}$ with $d_1 \ge d_2 \ge 1$ (writing $W = V \setminus (P_1 \cup P_2)$ and $H = G[P_1, P_2]$ for the bipartite subgraph of edges between $P_1$ and $P_2$) such that $E(H) \ne \emptyset$ and one of the following holds:
  - **(L) Leaf-pair obstruction ($d_2 = 1$):** writing $N(u_2) = \{x_1\}$ and $N(v_2) = \{x_2\}$, we have $d_1 \in \{1, 2, 3\}$ and either:
    - (L1) $\{x_1, x_2\} = \{u_1, v_1\}$, and either ($d_1 = 2$, $u_1 v_1 \notin E$, and $N_W(u_1) \cap N_W(v_1) \ne \emptyset$) or ($d_1 = 3$ and $u_1, v_1$ lie in a common $K_3$); or
    - (L2) exactly one of $x_1, x_2$ lies in $P_1$ (say $x_2 = v_1$, $x_1 = w \in W$), and either ($d_1 = 1$ and $w \in N(u_1)$), or ($d_1 = 2$, $w \in N(u_1)$, and [$w \in N(v_1)$ or $u_1 v_1 \in E$]), or ($d_1 = 3$, $u_1 v_1 \in E$, and $w \in N(u_1) \cap N(v_1)$).
  - **(U) Universal-cut obstruction ($2 \le d_2 \le d_1 \le 4$):** there exists a vertex $w \in W$ adjacent to all four vertices of $P_1 \cup P_2$ such that $|N_W(x)| = 1$ for some $x \in P_1$ and $|N_W(y)| = 1$ for some $y \in P_2$ (i.e., $N_W(x) = N_W(y) = \{w\}$).
  - **(T) Table-1 obstruction ($d_1 \le 5$, $d_2 \le 4$):** for some ordering $(P_A, P_B) \in \{(P_1, P_2), (P_2, P_1)\}$ with $d_A = \deg(u_A) \in \{2,3,4,5\}$, $d_B = \deg(u_B) \in \{2,3,4\}$, and $|N_W(P_B)| \le 1$, labeling $(u_A, v_A, u_B, v_B) = (a, b, c, d)$, there exists $w \in W$ with $N_W(P_B) \subseteq \{w\}$ (taking $w$ to be a common neighbor of $a, b$ in $W$ when $N_W(P_B) = \emptyset$ and $N_W(a) \cap N_W(b) \ne \emptyset$, or $N_w = \emptyset$ if none exists) such that $(d_A, d_B, E(G[\{a,b,c,d\}]), N(w) \cap \{a,b,c,d\})$ appears in **Table 1** (up to swapping $a \leftrightarrow b$ and/or $c \leftrightarrow d$).

**Theorem 1 (Main Characterization).** Let $G = (V, E)$ be a finite simple graph with no isolated vertices and $n = |V| \ge 2$. Then $\check{s}(G) = n - 1$ if and only if:
1. $G$ contains at least one good pair (equivalently, $G$ is not isomorphic to any graph listed in Theorem 5.1 of Casselgren–Petrosyan);
2. $G$ contains no good triple; and
3. every pair of disjoint good pairs $(P_1, P_2)$ in $G$ is obstructed (satisfies (L), (U), or (T)).

*(Note: for $n \le 1$ without isolated vertices, $G = \emptyset$ has $\check{s}(G) = 0 \ne -1$.)*

Note that every condition (1)–(3) is purely graph-theoretic (making no reference to edge colorings or palettes) and can be checked directly in polynomial time ($O(n^4)$ naively, and $O(n + m)$ using degree buckets since Condition (2) bounds $m_d \le 2$ for all $d \ge 5$).

---

## 3. Exact Palette Realization Lemmas

We call a tuple of disjoint subsets $B_1, \dots, B_t \subseteq V$ (each $|B_i| \ge 2$, each contained in some $V_{d_i}$) **realizable** if there exists a proper edge coloring $\phi$ of $G$ such that for each $i$, all vertices in $B_i$ share the same palette $S(v, \phi)$. Observe that assigning a fresh distinct color to every edge not incident to $\bigcup_{i=1}^t B_i$ preserves properness and leaves all palettes on $\bigcup_{i=1}^t B_i$ unchanged; thus $B_1, \dots, B_t$ are realizable in $G$ iff the edges $\bigcup_i \delta(B_i)$ admit a proper coloring making each $B_i$ mono-paletted.

**Reduction to pairs and triples.** A proper edge coloring $\phi$ of $G$ yields at most $n - 1$ distinct palettes iff some 2-subset of $V$ shares a palette, i.e., iff some pair $\{u, v\} \subseteq V_d$ is realizable. It yields at most $n - 2$ distinct palettes iff the palette-equality partition satisfies $\sum (|B| - 1) \ge 2$, which holds iff either some block has size $\ge 3$ (so some 3-subset $T \subseteq V_d$ is realizable) or at least two distinct blocks have size $\ge 2$ (so some pair of disjoint pairs $P_1, P_2$ is realizable). Therefore:
$$\check{s}(G) = n - 1 \iff (\exists \text{ realizable pair}) \land (\nexists \text{ realizable triple}) \land (\nexists \text{ realizable disjoint pair of pairs}).$$

### Lemma 1 (Single Pair)
A 2-subset $\{u, v\} \subseteq V_d$ ($d \ge 1$) is realizable if and only if it is a good pair.

*Proof.*
- $d = 1$: two leaves share a palette $\{1\}$ iff their unique incident edges are non-adjacent, i.e., $N(u) \ne N(v)$.
- $d = 2$: if $u, v$ lie in a common $K_3 = \{u, v, w\}$, then $\phi(uw)$ and $\phi(vw)$ are distinct colors in $S(u) = S(v)$, leaving no color from that 2-element set for $uv$. Conversely, let $C = N(u) \cap N(v)$ and use colors $\{1, 2\}$:
  - if $uv \in E$ (so $C = \emptyset$), color $uv \mapsto 1$ and the remaining edge of each of $u, v$ with $2$;
  - if $uv \notin E$ and $|C| = 0$, color the edges of $u$ with $\{1, 2\}$ and those of $v$ with $\{1, 2\}$;
  - if $uv \notin E$ and $C = \{c_1\}$, color $uc_1 \mapsto 1, vc_1 \mapsto 2$, the private edge of $u$ with $2$, and the private edge of $v$ with $1$;
  - if $uv \notin E$ and $C = \{c_1, c_2\}$, color $uc_1 = vc_2 \mapsto 1$ and $uc_2 = vc_1 \mapsto 2$.
- $d \ge 3$: let $C = N(u) \cap N(v) = \{c_1, \dots, c_r\}$ ($0 \le r \le d - [uv \in E]$), and use colors $\{1, \dots, d\}$:
  - if $r = 0$: color $uv \mapsto 1$ if $uv \in E$, and assign the remaining colors bijectively to the remaining edges of $u$ and of $v$;
  - if $r = 1$: color $uc_1 \mapsto 1, vc_1 \mapsto 2$; if $uv \in E$, color $uv \mapsto 3$ (available since $d \ge 3$) and assign $\{2, 4, \dots, d\}$ bijectively to the $d - 2$ private edges of $u$ and $\{1, 4, \dots, d\}$ bijectively to the $d - 2$ private edges of $v$ (valid since private edges of $u$ and $v$ share no endpoints in $W$); if $uv \notin E$, color one private edge of $u$ with $2$, one of $v$ with $1$ (both exist since $d \ge 2 > 1$), and $\{3, \dots, d\}$ bijectively to the remaining private edges;
  - if $r \ge 2$: color $uc_i \mapsto i$ and $vc_i \mapsto (i \bmod r) + 1$ for $1 \le i \le r$; if $uv \in E$, color $uv \mapsto r + 1$ (valid since $r + 1 \le d$); assign all remaining colors in $\{1, \dots, d\}$ bijectively to the private edges of $u$ and of $v$.
In all cases every edge in $\delta(u) \cup \delta(v)$ is properly colored and $S(u) = S(v) = \{1, \dots, d\}$. $\square$

### Lemma 2 (Single Triple)
A 3-subset $T = \{u, v, w\} \subseteq V_d$ ($d \ge 1$) is realizable if and only if it is a good triple.

*Proof.*
For $d = 1$, three leaves share palette $\{1\}$ iff their incident edges form a matching (of size $2$ or $3$), i.e., $|\bigcup_{t \in T} N(t)| = 3$.

For $d \ge 2$, let $W = V \setminus T$, $B = (T, W; E(T, W))$, $e_T = |E(G[T])| \in \{0, 1, 2, 3\}$, and $W_3 = \{x \in W : \deg_B(x) = 3\}$. Notice that $T$ is realizable with palette $S = \{1, \dots, d\}$ iff we can properly color $G[T]$ with $e_T$ distinct colors $\{1, \dots, e_T\}$ (since $G[T]$ has at most $3$ vertices, every edge of $G[T]$ gets a distinct color $i \in \{1, \dots, e_T\}$, leaving a unique uncovered vertex $t_i \in T$), pick a single edge $L_i$ in $B$ from $t_i$ to $W$ for each $i = 1, \dots, e_T$ (giving color $i$ to $L_i$), and properly $(d - e_T)$-edge-color the remaining bipartite graph $B' = B \setminus \{L_1, \dots, L_{e_T}\}$ using $\{e_T + 1, \dots, d\}$. Since every vertex in $T$ has degree $d - e_T$ in $B'$, by König's line-coloring theorem such a coloring exists iff $\Delta_W(B') \le d - e_T$ (and when $d - e_T = 0$, iff $B' = \emptyset$, which holds automatically). (Also note if $d \ge 2$, could two edges of $G[T]$ share a color? No, since $|T| = 3$, any two distinct edges of $G[T]$ are adjacent!)

- **$d = 2$:**
  - $e_T = 3$: impossible ($d < e_T$), and every pair in $T$ lies in $K_3$.
  - $e_T = 2$ (say $uv, vw \in E$, so $t_1 = w, t_2 = u$): $d - e_T = 0$, $B' = \emptyset$, so $L_1, L_2$ are the unique external edges of $w, u$ respectively. They are non-adjacent iff they do not share an endpoint (which would be a $K_3$ on $u, v, w$? No, $u, w$ sharing $x$ gives $u-v-w-x-u$, a $C_4$, and since $1 \ne 2$, $L_1$ and $L_2$ have distinct colors $1$ and $2$ anyway!). Thus $e_T = 2$ is always realizable (and contains no $K_3$, no $W_3$ since $\deg_B(v) = 0$, and no $C_5$).
  - $e_T = 1$ (say $uv \in E$, $t_1 = w$): color $uv \mapsto 1$, pick one external edge $L_1 = \{wx\}$ with color $1$. Then $B'$ has degrees $1$ on $u, v, w$ and needs a 1-coloring (matching) of color $2$. Writing $ua, vb, wy$ for the remaining three edges of $B'$, they form a matching iff $a, b, y$ are pairwise distinct: $a = b$ iff $u, v, a$ form a $K_3$; $\{a, b\} \ni y$ fails iff $w$ shares both $x$ and $y$ with $\{a, b\}$ (since we may choose which of $w$'s two external neighbors is $x$), i.e., iff $\{x, y\} = \{a, b\}$, which is exactly the forbidden $C_5$ configuration.
  - $e_T = 0$: $d - e_T = 2$, $B' = B$, so König gives realizability iff $\Delta_W(B) \le 2$, i.e., $W_3 = \emptyset$.

- **$d \ge 5$:** $d - e_T \ge 5 - 3 = 2$. If $e_T \le 2$, then $d - e_T \ge 3 \ge \Delta_W(B)$, so any choice of $L_1, \dots, L_{e_T}$ gives $\Delta_W(B') \le 2 \le d - e_T$. If $e_T = 3$ (so $t_1, t_2, t_3$ are the three distinct vertices of $T$), then $\sum_{x \in W} \deg_B(x) = 3(d - 2)$: for $d \ge 6$, $d - e_T \ge 3 \ge \Delta_W(B)$ automatically; for $d = 5$, $\sum_{x \in W} \deg_B(x) = 9$, so $|W_3| \le 3$, and since each $x \in W_3$ is adjacent to all three of $t_1, t_2, t_3$, we can pick $L_1, L_2, L_3$ to hit $|W_3|$ distinct vertices of $W_3$, yielding $\Delta_W(B') \le 2 = d - e_T$.

- **$d = 4$:**
  - $e_T \le 1$: $d - e_T \ge 3 \ge \Delta_W(B)$, always realizable.
  - $e_T = 2$ ($uv, vw \in E$, so $t_1 = w, t_2 = u$): $d - e_T = 2$ and $\sum_{x \in W} \deg_B(x) = 8$, so $|W_3| \le 2$. Every $x \in W_3$ hits both $w$ and $u$, so we choose $L_1, L_2$ covering $W_3$, yielding $\Delta_W(B') \le 2$. Always realizable.
  - $e_T = 3$ ($G[T] \cong K_3$, $t_1, t_2, t_3$ all of $T$): $d - e_T = 1$, $\sum_{x \in W} \deg_B(x) = 6$, and each vertex of $T$ has $\deg_B = 2$. We need $L_1, L_2, L_3$ (one from each of $T$) such that $\Delta_W(B') \le 1$.
    - If $|W_3| = 2$: impossible (removing 3 edges reduces degrees in $W$ by $3 < 2 + 2 = 4$).
    - If $|W_3| = 1$ ($W_3 = \{a\}$): the remaining 3 edges of $B$ cannot all hit a single vertex (else $|W_3| = 2$), so their degree sequence on $W \setminus \{a\}$ is $(1, 1, 1)$ or $(2, 1)$. In $(1, 1, 1)$, send two edges of $L_1, L_2, L_3$ to $a$ and the third anywhere. In $(2, 1)$ (say $u, v$ hit $b$ and $w$ hits $c$), pick $L_1 = \{wa\}, L_2 = \{ua\}, L_3 = \{vb\}$, leaving the matching $\{va, ub, wc\}$.
    - If $|W_3| = 0$: the degree sequence of $W$ in $B$ is a partition of $6$ with parts $\le 2$:
      - $(1^6)$: any $L_1, L_2, L_3$ works;
      - $(2, 1^4)$: pick one $L_i$ hitting the degree-2 vertex;
      - $(2, 2, 1, 1)$: $B$ is either $P_6$ (with endpoints in $W$) or $C_4 \cup P_3$. In $P_6 = w_1 - u - a - v - b - w - w_2$, take $\{uw_1, va, wb\}$; in $C_4 \cup P_3$ ($u - a - v - b - u$ and $w_1 - w - w_2$), take $\{ua, vb, ww_1\}$. Both leave matchings;
      - $(2, 2, 2)$: $B \cong C_6$, and either perfect matching serves as $L_1 \cup L_2 \cup L_3$.

- **$d = 3$:**
  - $e_T = 0$: $d - e_T = 3 \ge \Delta_W(B)$, always realizable.
  - $e_T = 3$: $d - e_T = 0$, $B' = \emptyset$, always realizable.
  - $e_T = 1$ (say $uv \in E, t_1 = w$): $d - e_T = 2$ and $\sum_{x \in W} \deg_B(x) = 7$, so $|W_3| \le 2$. Need $L_1$ from $w$ reducing all of $W_3$ to degree $\le 2$: impossible iff $|W_3| = 2$; if $|W_3| = 1$, $w$ hits the unique vertex of $W_3$ so choose that edge as $L_1$; if $|W_3| = 0$, any edge from $w$ works.
  - $e_T = 2$ (say $uv, vw \in E, t_1 = w, t_2 = u$): $d - e_T = 1$, $\deg_B(u) = \deg_B(w) = 2$, $\deg_B(v) = 1$, $\sum_{x \in W} \deg_B(x) = 5$, so $|W_3| \le 1$. Need $L_1$ from $w$ and $L_2$ from $u$ leaving $\Delta_W(B') \le 1$.
    - If $|W_3| = 1$ ($W_3 = \{a\}$): the remaining two edges are $ux, wy$. Setting $L_1 = \{wa\}, L_2 = \{ua\}$ leaves $\{va, ux, wy\}$, which is a matching iff $x \ne y$ (i.e., iff $|N_W(T)| \ge 3$); if $x = y$ (i.e., $|N_W(T)| = 2$), every choice of $L_1, L_2$ reduces $\sum_{z \in \{a, x\}} \deg_B(z) = 5$ by $2$ to $3 > 2$, impossible.
    - If $|W_3| = 0$: the degree sequence of $W$ in $B$ is $(1^5)$, $(2, 1^3)$, or $(2, 2, 1)$. For $(1^5)$, any choice works. For $(2, 1^3)$, since $\deg_B(v) = 1$, the degree-2 vertex hits $u$ or $w$, so cover it. For $(2, 2, 1)$ with degree-2 vertices $a, b$ and degree-1 vertex $c$, since $\deg_B(v) = 1$, at least one of $a, b$ (say $a$) hits both $u$ and $w$, and $b$ hits at least one of $u, w$ (WLOG $u$); setting $L_1 = \{wa\}, L_2 = \{ub\}$ leaves $\{ua, wb, vc\}$ (if $b$ hits $w$) or $\{ua, vb, wc\}$ (if $b$ hits $v$), both matchings. $\square$

---

### Lemma 3 (Two Disjoint Pairs)
Let $P_1 = \{u_1, v_1\} \subseteq V_{d_1}$ and $P_2 = \{u_2, v_2\} \subseteq V_{d_2}$ be disjoint good pairs with $d_1 \ge d_2 \ge 1$. Write $W = V \setminus (P_1 \cup P_2)$ and $H = G[P_1, P_2]$. Then $(P_1, P_2)$ is realizable if and only if it is NOT obstructed (does not satisfy (L), (U), or (T)).

*Proof.* If $E(H) = \emptyset$, apply Lemma 1 to $P_1$ and $P_2$ using disjoint color sets; this always succeeds. Assume now $E(H) \ne \emptyset$.

#### Part A: $d_2 = 1$ (Condition (L))
Let $N(u_2) = \{x_1\}$ and $N(v_2) = \{x_2\}$ with $x_1 \ne x_2$. Since $E(H) \ne \emptyset$, WLOG $x_2 = v_1$.
- **Subcase A1 ($x_1 \notin N(u_1) \cup \{u_1\}$):** Apply Lemma 1 to color $\delta(P_1)$ with $\{1, \dots, d_1\}$, let $c = \phi(v_1 v_2)$, and set $\phi(u_2 x_1) = c$. Since $x_1 \notin P_1 \cup N(u_1)$, and $\phi(v_1 x_1) \ne \phi(v_1 v_2) = c$ whenever $x_1 \in N(v_1)$ (by properness at $v_1$), no conflict occurs at $x_1$ and $S(u_2) = S(v_2) = \{c\}$.
- **Subcase A2 ($x_1 = u_1$):** We must set $\phi(u_1 u_2) = \phi(v_1 v_2) = 1$ and color the remaining edges of $P_1$ in $G - \{u_2, v_2\}$ (where $u_1, v_1$ have degree $d_1 - 1$) with $\{2, \dots, d_1\}$. If $d_1 = 1$, then $P_1 \cup P_2$ induces $2K_2$, which is trivially realizable with color $1$. For $d_1 \ge 2$, Lemma 1 applied to $G - \{u_2, v_2\}$ shows this is possible iff $\{u_1, v_1\}$ is a good pair in $G - \{u_2, v_2\}$, which fails iff ($d_1 = 2$, $u_1 v_1 \notin E$, and $N_W(u_1) \cap N_W(v_1) \ne \emptyset$) or ($d_1 = 3$ and $u_1, v_1$ lie in a common $K_3$). That is precisely (L1).
- **Subcase A3 ($x_1 = w \in N(u_1) \setminus \{v_1\}$):** Set $\phi(v_1 v_2) = \phi(u_2 w) = 1$. We need to color the remaining edges of $P_1$ with $\{1, \dots, d_1\}$ so that $\phi(u_1 w) \ne 1$ and $\phi(v_1 w) \ne 1$ (if $v_1 w \in E$).
  - If $d_1 \ge 4$: choose any edge $u_1 z \in \delta(u_1) \setminus \{u_1 w, u_1 v_1\}$ (exists since $d_1 - 2 \ge 2$) and set $\phi(u_1 z) = 1$. In $G - \{u_2, v_2, u_1 z, v_1 v_2\}$, both $u_1$ and $v_1$ have degree $d_1 - 1 \ge 3$, so Lemma 1 colors their remaining edges with $\{2, \dots, d_1\}$.
  - If $d_1 = 3$: we must place color $1$ on an edge $u_1 z$ with $z \in N(u_1) \setminus \{w, v_1\}$ (unique if $u_1 v_1 \in E$, two choices if $u_1 v_1 \notin E$), leaving $u_1, v_1$ of degree $2$ to share $\{2, 3\}$. By Lemma 1, this succeeds iff $u_1, v_1$ do not lie in a common $K_3$ in the remaining graph — i.e., iff not ($u_1 v_1 \in E$ and $w \in N(v_1)$).
  - If $d_1 = 2$: let $N(u_1) = \{w, z\}$ ($z \ne v_2$). We are forced to set $\phi(u_1 z) = 1$, $\phi(u_1 w) = 2$, and color the remaining edge $v_1 y$ with $2$. This succeeds iff $y \notin \{w, u_1\}$, i.e., iff neither $w \in N(v_1)$ nor $u_1 v_1 \in E$.
  - If $d_1 = 1$: the unique edge of $u_1$ is $u_1 w$, forcing $\phi(u_1 w) = \phi(v_1 v_2) = 1$, which conflicts with $\phi(u_2 w) = 1$ at $w$; hence non-realizable.
This matches (L2) exactly.

#### Part B: Necessity of avoiding (U) ($d_1 \ge d_2 \ge 2$)
Suppose (U) holds: $w \in W$ is adjacent to all four vertices of $P_1 \cup P_2 = \{u_1, v_1, u_2, v_2\}$, and $N_W(u_1) = N_W(u_2) = \{w\}$. Assume for contradiction that a proper coloring $\phi$ yields $S(u_1) = S(v_1) = A$ and $S(u_2) = S(v_2) = B$. Set $c_1 = \phi(u_1 w)$, $c_2 = \phi(v_1 w)$, $c_3 = \phi(u_2 w)$, $c_4 = \phi(v_2 w)$; these four colors are pairwise distinct, with $c_1, c_2 \in A$ and $c_3, c_4 \in B$.
1. Since $N_W(u_1) = \{w\}$, the color $c_2 \in A = S(u_1)$ cannot appear on $u_1 w$ ($c_1 \ne c_2$) or on $u_1 v_1$ (incident to $v_1 w$), so $\phi(e_2) = c_2$ for some $e_2 \in \{u_1 u_2, u_1 v_2\}$. In particular, $c_2 \in B$.
2. Symmetrically, since $N_W(u_2) = \{w\}$, we have $\phi(e_4) = c_4$ for some $e_4 \in \{u_1 u_2, u_2 v_1\}$. In particular, $c_4 \in A$.
3. Now $c_4 \in A = S(u_1)$ cannot appear on $u_1 w$ ($c_1 \ne c_4$) or on $u_1 v_2$ (incident to $v_2 w$), so $c_4$ lies on $u_1 v_1$ or $u_1 u_2$.
   - If $\phi(u_1 v_1) = c_4$, then $e_4$ cannot be $u_2 v_1$ (incident to $u_1 v_1$), so $e_4 = u_1 u_2$, giving $\phi(u_1 u_2) = c_4 = \phi(u_1 v_1)$, a contradiction at $u_1$.
   - If $\phi(u_1 u_2) = c_4$, then $e_2$ cannot be $u_1 u_2$ ($c_2 \ne c_4$), so $\phi(u_1 v_2) = c_2$. Then $c_2 \in B = S(u_2)$ has no valid edge at $u_2$: not $u_2 w$ ($c_3 \ne c_2$), not $u_1 u_2$ ($c_4 \ne c_2$), not $u_2 v_1$ (incident to $v_1 w$), and not $u_2 v_2$ (incident to $u_1 v_2$), a contradiction.

#### Part C: Reduction of Case (I) to Table 1 (Condition (T))
Assume $d_1 \ge d_2 \ge 2$ and $|N_W(P_B)| \le 1$ for some $(P_A, P_B) \in \{(P_1, P_2), (P_2, P_1)\}$ (note this forces $d_B \le 4$ since every vertex of $P_B$ has at most $3$ neighbors in $P_A \cup P_B$ and at most $1$ in $W$). Write $(u_A, v_A, u_B, v_B) = (a, b, c, d)$ and $N_W(P_B) \subseteq \{w\}$ for a single vertex $w \in W$ (if $N_W(P_B) = \emptyset$, take $w$ to be any common neighbor of $a, b$ in $W$ if one exists). Let $c_{01} = |(N_W(a) \cap N_W(b)) \setminus \{w\}|$.
- Because no vertex of $W \setminus \{w\}$ is adjacent to $P_B$, private neighbors of $a$ or $b$ in $W \setminus \{w\}$ impose no color constraint, and each common neighbor of $a, b$ in $W \setminus \{w\}$ imposes only $\phi(az) \ne \phi(bz)$. Thus realizability of $(P_A, P_B)$ depends strictly on the finite tuple $(d_A, d_B, E(G[\{a,b,c,d\}]), N(w) \cap \{a,b,c,d\}, c_{01})$.
- If $d_A \ge 6$, then Part D below proves $(P_A, P_B)$ is always realizable regardless of $|N_W(P_B)|$.
- For $d_A \in \{2, 3, 4, 5\}$ and $d_B \in \{2, 3, 4\}$, excluding (U), exhaustive enumeration of all $1{,}354$ deduplicated valid tuples $(d_A, d_B, E_{in}, N_w, c_{01})$ (verified in [verify.py](verify.py)) shows that:
  1. $c_{01}$ never flips realizability once $w$ is chosen as a common neighbor of $a, b$ when $N_W(P_B) = \emptyset$ (there are $6$ configurations with $N_W(P_B) = \emptyset, c_{01} = 1$, which coincide with the $6$ rows having $N_w = \{a, b\}$); and
  2. exactly the $43$ canonical tuples $(d_A, d_B, E_{in}, N_w)$ listed in **Table 1** below fail to be realizable, while all remaining valid tuples are realizable.

#### Part D: Sufficiency when $d_1 \ge 5$ and not (T)
Suppose $d_1 \ge 5$, $d_2 \ge 2$, and $E(H) \ne \emptyset$. First apply Lemma 1 to color $\delta(P_2)$ with $B = \{1, \dots, d_2\}$ so that $S(u_2) = S(v_2) = B$. Let $C_1, C_2 \subseteq B$ be the sets of colors appearing on $H$ at $u_1, v_1$ respectively, with $a_i = |C_i| \le 2$ and $S_0 = C_1 \cup C_2$ ($|S_0| \le 4$). Set $f = d_1 - |S_0| \ge 1$ and introduce $f$ fresh colors $F = \{d_2 + 1, \dots, d_2 + f\}$ disjoint from $B$.

Observe that every color $c \in C_2 \setminus C_1$ appears on exactly one edge of $H$ (at $v_1$), hence appears on **at most one** edge of $E(P_2, W)$ (so at most one vertex $w_c \in W$ carries $c$ from $P_2$). Symmetrically, each $c \in C_1 \setminus C_2$ appears at most once in $E(P_2, W)$. Moreover, $(C_2 \setminus C_1) \cap (C_1 \setminus C_2) = \emptyset$, so placing $C_2 \setminus C_1$ on $E(u_1, W)$ and $C_1 \setminus C_2$ on $E(v_1, W)$ never conflicts between $u_1$ and $v_1$.

- **If $d_1 \ge 6$:** then $f \ge 2$, and each of $u_1, v_1$ has at least $d_1 - a_i - [u_1 v_1 \in E] \ge 3$ edges to $W$. For $C_2 \setminus C_1$ (size $m_1 \le 2$) on $u_1$, the first color has $\ge 3 - 1 = 2$ valid edges in $E(u_1, W)$, and the second (if any) has $\ge 2 - 1 = 1$ valid edge; symmetrically place $C_1 \setminus C_2$ on $E(v_1, W)$. The remaining $f \ge 2$ edges at each of $u_1, v_1$ (including $u_1 v_1$ if present) are colored with $F$ (disjoint from $B$). By Lemma 1, this succeeds unless $f = 2$ (so $d_1 = 6$, $a_1 = a_2 = 2$, $C_1 \cap C_2 = \emptyset$, i.e., $H \cong K_{2,2}$), $u_1 v_1 \in E$, and $u_1, v_1$ share their unique remaining neighbor in $W$. We handle $H \cong K_{2,2}$ for all $d_1 \ge 6$ directly instead: properly 2-color $H$ with $\{1, 2\}$ ($u_1 u_2 = v_1 v_2 = 1$, $u_1 v_2 = v_1 u_2 = 2$). Then $P_1$ needs $d_1 - 2 \ge 4$ fresh colors $F_1$ (always succeeds by Lemma 1), and $P_2$ needs $d_2 - 2$ fresh colors $F_2$ disjoint from $F_1 \cup \{1, 2\}$. By Lemma 1, $P_2$ fails only when $N_W(u_2) = N_W(v_2) = \{w\}$ with either ($d_2 = 3, u_2 v_2 \notin E$) or ($d_2 = 4, u_2 v_2 \in E$). In both remaining subcases, recolor $H$ with $\{1, 2, 3\}$ as $u_1 u_2 = 1, u_1 v_2 = 2, v_1 u_2 = 3, v_1 v_2 = 1$, set $u_2 w = 2, v_2 w = 3$ (and $u_2 v_2 = 4$ if $d_2 = 4$), place $3$ on an edge from $u_1$ to $W \setminus \{w\}$ ($\ge d_1 - 4 \ge 2$ choices) and $2$ on an edge from $v_1$ to $W \setminus \{w\}$ ($\ge d_1 - 4 \ge 2$ choices), and color the remaining $d_1 - 3 \ge 3$ edges of $P_1$ with fresh colors $F_1'$ disjoint from $\{1, 2, 3, 4\}$ (always succeeds unconditionally by Lemma 1).

- **If $d_1 = 5$:** Any configuration with $|N_W(P_2)| \le 1$ (which forces $d_2 \le 4$) is already completely settled by Part C (Condition (T) / Table 1), so assume $|N_W(P_2)| \ge 2$.
  - If $H \cong K_{2,2}$ (in particular, whenever $|S_0| = 4$): properly 2-color $H$ with $\{1, 2\}$. Then $P_1$ needs $3$ fresh colors $F_1 = \{3, 4, 5\}$ (always succeeds by Lemma 1), and $P_2$ needs $d_2 - 2 \in \{0, 1, 2, 3\}$ fresh colors $F_2$ disjoint from $F_1 \cup \{1, 2\}$, which always succeeds by Lemma 1 because $|N_W(P_2)| \ge 2$ rules out a unique shared neighbor in $W$.
  - If $H \not\cong K_{2,2}$: then $a_1 + a_2 \le 3$ (WLOG $a_1 \le 2, a_2 \le 1$) and $|S_0| \le 3$, so $f = 5 - |S_0| \ge 2$. Then $u_1$ has $\ge 5 - 2 - 1 = 2$ edges to $W$ with $m_1 \le a_2 \le 1$ (so $\ge 1$ choice), and $v_1$ has $\ge 5 - 1 - 1 = 3$ edges to $W$ with $m_2 \le a_1 \le 2$ (so $\ge 2$ then $\ge 1$ choice). Color the remaining $f \ge 2$ edges with $F$ by Lemma 1; this can fail only if $f = 2$ (so $|S_0| = 3$, forcing $a_1 = 2, a_2 = 1$, $C_1 = \{1, 2\}, C_2 = \{3\}$), $u_1 v_1 \in E$, and $u_1, v_1$ share their unique remaining neighbor $w \in W$. In that case, $u_1$ has $2$ neighbors $\{w_1, w\}$ in $W$ and $v_1$ has $3$ neighbors $\{w_1', w_2', w\}$ in $W$.
    - If $w$ does not carry $3$ from $P_2$, and no single vertex in $\{w_1', w_2'\}$ carries both $1$ and $2$ from $P_2$, then place $3$ on $u_1 w$, match $1, 2$ to $v_1 w_1', v_1 w_2'$ avoiding their $\le 1$ forbidden vertex each, and set $u_1 v_1 \mapsto f_1, u_1 w_1 \mapsto f_2, v_1 w \mapsto f_2$.
    - If $w$ does not carry $3$ from $P_2$, and one vertex (WLOG $w_1'$) carries both $1$ and $2$ from $P_2$, then neither $w$ nor $w_2'$ carries $1$ or $2$ from $P_2$, and $w_1'$ cannot carry $3$ from $P_2$ (as $\deg_{P_2}(w_1') = 2$ is already saturated by $1$ and $2$). If $w_1 \ne w_1'$, set $u_1 w \mapsto 3, u_1 v_1 \mapsto f_1, u_1 w_1 \mapsto f_2, v_1 w \mapsto 1, v_1 w_2' \mapsto 2, v_1 w_1' \mapsto f_2$; if $w_1 = w_1'$, set $u_1 w_1 \mapsto 3, u_1 w \mapsto f_2, u_1 v_1 \mapsto f_1, v_1 w \mapsto 1, v_1 w_2' \mapsto 2, v_1 w_1' \mapsto f_2$.
    - If $w$ does carry $3$ from $P_2$, then $w$ can carry at most one of $\{1, 2\}$ from $P_2$ (since $w$ has at most $2$ edges to $P_2$ and one carries $3$), say not $1$: place $3$ on $u_1 w_1$ (valid since $w_3 = w \ne w_1$), $f_2$ on $u_1 w$, $f_1$ on $u_1 v_1$, $1$ on $v_1 w$, $2$ on one of $\{w_1', w_2'\}$ avoiding $w_2$, and $f_2$ on the remaining edge of $v_1$.

#### Part E: Sufficiency when $2 \le d_2 \le d_1 \le 4$ and neither (I) nor (U) holds
Assume $2 \le d_2 \le d_1 \le 4$, $E(H) \ne \emptyset$, $\min(|N_W(P_1)|, |N_W(P_2)|) \ge 2$, and (U) fails. Up to swapping within $P_1$, within $P_2$, or swapping $P_1 \leftrightarrow P_2$ (we use only $\min(|N_W(P_1)|, |N_W(P_2)|) \ge 2$, $2 \le d_1, d_2 \le 4$, and not (U)), $H$ is one of five graphs: $C_4$, $2K_2$, $K_2$, $P_3$, or $P_4$. We color $H$ with $\{1, \dots, s\}$ ($s = 1$ for $K_2, 2K_2$; $s = 2$ for $P_3, P_4, C_4$), extend $\{1, \dots, s\}$ so every vertex in $P_1 \cup P_2$ receives all $s$ colors, and color the remaining $d_1 - s$ edges of $P_1$ with $F_1$ and remaining $d_2 - s$ edges of $P_2$ with $F_2$, where $F_1 \cap F_2 = \emptyset$ and both are disjoint from $\{1, \dots, s\}$.

Note the general helper: for a pair $\{u, v\}$ needing $r$ colors from a disjoint set $F$ ($|F| = r$), Lemma 1 succeeds for ALL $r \in \{0, 3\}$, for $r = 2$ unless $uv \in E$ and $u, v$ share their unique remaining neighbor in $W$, and for $r = 1$ unless $uv \notin E$ and $u, v$ share their unique remaining neighbor in $W$.

1. **$H = C_4 = K_{2,2}$ ($s = 2$):** Color $u_1 u_2 = v_1 v_2 = 1$, $u_1 v_2 = v_1 u_2 = 2$. All four vertices already have $\{1, 2\}$. For $P_1$ ($r_1 = d_1 - 2 \in \{0, 1, 2\}$): if $r_1 = 1$ and $u_1 v_1 \notin E$, each of $u_1, v_1$ has one edge to $W$, and $|N_W(P_1)| \ge 2$ ensures they go to distinct vertices; if $r_1 = 2$ and $u_1 v_1 \in E$, $|N_W(P_1)| \ge 2$ ensures they do not share a unique neighbor in $W$. Same for $P_2$.

2. **$H = 2K_2$ ($u_1 u_2, v_1 v_2$, $s = 1$):** Color $u_1 u_2 = v_1 v_2 = 1$. All four vertices already have $\{1\}$. For $P_1$ ($r_1 = d_1 - 1 \in \{1, 2, 3\}$): if $r_1 = 1$ ($d_1 = 2, u_1 v_1 \notin E$), $|N_W(P_1)| \ge 2$ gives distinct neighbors; if $r_1 = 2$ ($d_1 = 3, u_1 v_1 \in E$), $|N_W(P_1)| \ge 2$ forbids a unique shared neighbor; if $r_1 = 3$, Lemma 1 always succeeds. Same for $P_2$.

3. **$H = K_2$ ($u_1 u_2$, $s = 1$):** Color $u_1 u_2 = 1$. We must choose $w_1 \in N_W(v_1)$ and $w_2 \in N_W(v_2)$ with $w_1 \ne w_2$ to carry color $1$, so that both $F_1$ (size $d_1 - 1$) and $F_2$ (size $d_2 - 1$) succeed.
   - Note $|N_W(v_1)| \ge 2$ (if $|N_W(v_1)| \le 1$, then $d_1 = 2, u_1 v_1 \in E$, forcing $N_W(u_1) = \emptyset$ and $|N_W(P_1)| = 1$, contradicting $|N_W(P_1)| \ge 2$); symmetrically $|N_W(v_2)| \ge 2$.
   - For $P_1$, a choice $w_1 \in N_W(v_1)$ is *bad* only if removing $v_1 w_1$ leaves $u_1, v_1$ with a unique shared neighbor $a_1 \in W$ when either ($d_1 = 2, u_1 v_1 \notin E$) or ($d_1 = 3, u_1 v_1 \in E$). In both cases, $|N_W(u_1)| = 1$ (say $N_W(u_1) = \{a_1\}$) and $|N_W(v_1)| = 2$ (say $N_W(v_1) = \{a_1, b_1\}$), so choosing $w_1 = a_1$ is **good** and only $b_1$ is bad!
   - Thus $P_1$ has at most one bad choice (and when it does, $N_W(u_1) = \{a_1\}$ and $w_1 = a_1$ is forced), and symmetrically for $P_2$ (forcing $w_2 = a_2$ with $N_W(u_2) = \{a_2\}$).
   - If neither or only one of $P_1, P_2$ has a forced choice, since both $|N_W(v_1)|, |N_W(v_2)| \ge 2$, choose the forced vertex first (if any) and choose the other distinct from it (and not bad). If both are forced, then $w_1 = a_1$ and $w_2 = a_2$ conflict only if $a_1 = a_2 =: w$ — which implies $w$ hits all four of $\{u_1, v_1, u_2, v_2\}$ and $N_W(u_1) = N_W(u_2) = \{w\}$, contradicting that (U) fails!

4. **$H = P_3$ ($u_1 u_2, u_1 v_2$, $s = 2$):** Color $u_1 u_2 = 1$, $u_1 v_2 = 2$. We must place $2$ on $u_2 a$ ($a \in N_W(u_2)$), $1$ on $v_2 b$ ($b \in N_W(v_2)$), and $1, 2$ on distinct edges $v_1 z_1, v_1 z_2$ ($z_1, z_2 \in N_W(v_1)$) with $z_1 \ne b$ and $z_2 \ne a$, so that $F_1$ (size $d_1 - 2$) and $F_2$ (size $d_2 - 2$) succeed.
   - Note $|N_W(v_1)| \ge d_1 - [u_1 v_1 \in E]$. If $d_1 = 2$, then $u_1$ already has degree $2$ in $H$, so $u_1 v_1 \notin E$ and $|N_W(v_1)| = 2$. If $d_1 = 3$, $|N_W(v_1)| \ge 2$. If $d_1 = 4$, $|N_W(v_1)| \ge 3$. Also $|N_W(u_2)|, |N_W(v_2)| \ge 1$, and $|N_W(u_2) \cup N_W(v_2)| = |N_W(P_2)| \ge 2$.
   - First pick $(a, b) \in N_W(u_2) \times N_W(v_2)$ valid for $F_2$:
     - if $d_2 = 2$ ($F_2 = \emptyset$): pick any $a \ne b$ (exists since $|N_W(P_2)| \ge 2$);
     - if $d_2 = 3, u_2 v_2 \in E$ ($F_2$ goes on $u_2 v_2$): $|N_W(u_2)| = |N_W(v_2)| = 1$, and $|N_W(P_2)| \ge 2$ forces $a \ne b$;
     - if $d_2 = 3, u_2 v_2 \notin E$ ($|N_W(u_2)| = |N_W(v_2)| = 2$, $F_2$ needs remaining neighbors $a' \ne b'$): if $N_W(u_2) = N_W(v_2) = \{x, y\}$, pick $(a, b) = (x, y)$ (leaving $a' = y \ne x = b'$); if $N_W(u_2) \ne N_W(v_2)$, pick $a \ne b$ leaving $a' \ne b'$ (at least two valid pairs exist; in fact, if $N_W(u_2) = \{x, y\}$ and $N_W(v_2) = \{x, z\}$ with $y \ne z$, both $(x, z)$ and $(y, x)$ work and have $a \ne b$!);
     - if $d_2 = 4, u_2 v_2 \in E$ ($|N_W(u_2)| = |N_W(v_2)| = 2$, $F_2$ puts one color on $u_2 v_2$ and needs remaining $a' \ne b'$): exact same pair choice with $a \ne b$ works!
     - if $d_2 = 4, u_2 v_2 \notin E$ ($|N_W(u_2)| = |N_W(v_2)| = 3$): any pair $(a, b)$ works for $F_2$, so choose $a \ne b$.
   - Thus we always have a valid pair $(a, b)$ for $F_2$ with **$a \ne b$**!
   - Now extend to $v_1$ and $F_1$:
     - if $d_1 = 2$ ($F_1 = \emptyset$, $|N_W(v_1)| = 2$): since $a \ne b$, matching $1$ (avoiding $b$) and $2$ (avoiding $a$) to the 2-element set $N_W(v_1)$ always succeeds (each forbids at most one element, and they do not forbid the same element).
     - if $d_1 = 3, u_1 v_1 \in E$ ($F_1$ goes on $u_1 v_1$, $|N_W(v_1)| = 2$): exact same matching of $1, 2$ to $N_W(v_1)$ avoiding $b, a$ ($a \ne b$) succeeds!
     - if $d_1 = 3, u_1 v_1 \notin E$ ($|N_W(u_1)| = 1$ say $\{w_0\}$, $|N_W(v_1)| = 3$, $F_1$ needs a third neighbor $z_3 \ne w_0$): pick distinct $z_1, z_2, z_3 \in N_W(v_1)$ avoiding $b, a, w_0$ respectively. Since $|N_W(v_1)| = 3$ and each position forbids at most $1$ element, Hall's condition holds ($|S| = 1 \implies \ge 2$ choices; $|S| = 2 \implies$ union has size $\ge 2$; $|S| = 3 \implies$ union has size $3$ because $a \ne b$, so not all three slots can forbid the same vertex of $N_W(v_1)$).
     - if $d_1 = 4, u_1 v_1 \in E$ ($|N_W(u_1)| = 1$ say $\{w_0\}$, $|N_W(v_1)| = 3$, $F_1$ puts one color on $u_1 v_1$ and needs $z_3 \ne w_0$): exact same Hall matching on $3$ elements succeeds!
     - if $d_1 = 4, u_1 v_1 \notin E$ ($|N_W(u_1)| = 2$, $|N_W(v_1)| = 4$, $F_1$ always succeeds once $1, 2$ are placed): place $1, 2$ on $N_W(v_1)$ avoiding $b, a$ trivially (at least $3$ choices each).

5. **$H = P_4$ ($u_1 u_2, u_2 v_1, v_1 v_2$, $s = 2$):** Color $u_1 u_2 = v_1 v_2 = 1$, $u_2 v_1 = 2$. Then $u_2, v_1$ already have $\{1, 2\}$, while $u_1$ and $v_2$ need color $2$ on edges $u_1 a$ ($a \in N_W(u_1)$) and $v_2 b$ ($b \in N_W(v_2)$) with $a \ne b$.
   - First check that a pair $(a, b)$ with $a \ne b$ always exists: if $N_W(u_1) = N_W(v_2) = \{w\}$ of size $1$, then either $d_1 = 2$ (so $u_1 v_1 \notin E$ and $N_W(v_1) = \emptyset$, hence $|N_W(P_1)| = 1$), or $d_2 = 2$ (similarly $|N_W(P_2)| = 1$), or $d_1, d_2 \ge 3$ (forcing $u_1 v_1 \in E$, $d_1 = 3$, $N(v_1) = \{u_1, u_2, v_2\}$, so $N_W(v_1) = \emptyset$ and $|N_W(P_1)| = 1$); every case contradicts $\min(|N_W(P_1)|, |N_W(P_2)|) \ge 2$!
   - Also check that we can pick $a \ne b$ so that both $F_1$ (size $d_1 - 2$) and $F_2$ (size $d_2 - 2$) succeed:
     - For $P_1$, a choice $a \in N_W(u_1)$ is *bad* only if removing $u_1 a$ leaves $u_1, v_1$ with a unique shared neighbor $z_1 \in W$ when ($d_1 = 3, u_1 v_1 \notin E$) or ($d_1 = 4, u_1 v_1 \in E$). In both cases, $|N_W(v_1)| = 1$ (say $\{z_1\}$) and $|N_W(u_1)| = 2$ (say $\{z_1, y_1\}$), so $a = z_1$ is **good** and only $y_1$ is bad!
     - Symmetrically, $P_2$ has at most one bad choice, forcing $b = z_2$ with $N_W(u_2) = \{z_2\}$ and $N_W(v_2) = \{z_2, y_2\}$.
     - If at most one of $P_1, P_2$ is forced, since $|N_W(u_1)|, |N_W(v_2)| \ge 1$ (and any non-forced side with only $1$ neighbor in $W$ has no bad choice, wait: check if $P_1$ is forced to $z_1$ and $P_2$ has $|N_W(v_2)| = 1$ equal to $\{z_1\}$! If $N_W(v_2) = \{z_1\}$, then either $d_2 = 2$ [so $u_2 v_2 \notin E, N_W(u_2) = \emptyset$, giving $|N_W(P_2)| = 1$, contradiction!] or $d_2 = 3, u_2 v_2 \in E$ [forcing $N_W(u_2) = \emptyset$, giving $|N_W(P_2)| = 1$, contradiction!]). Thus whenever $P_1$ is forced to $z_1$, we have $|N_W(v_2)| \ge 2$! So choose $a = z_1$ and choose $b \in N_W(v_2) \setminus \{z_1\}$ (not bad — if $P_2$ is also forced to $z_2$, we need $z_1 \ne z_2$).
     - Finally, if both $P_1$ and $P_2$ are forced AND $z_1 = z_2 =: w$, then $w$ is adjacent to all four of $\{u_1, v_1, u_2, v_2\}$ and $N_W(v_1) = N_W(u_2) = \{w\}$ — contradicting that (U) fails!

This completes the proof of Lemma 3, and hence of Theorem 1! $\square$

---

## 4. Table 1: Exact Canonical Case-(I) Obstructions (Excluding (U))

For $P_A = \{a, b\} \subseteq V_{d_A}$ ($d_A \in \{2, 3, 4, 5\}$) and $P_B = \{c, d\} \subseteq V_{d_B}$ ($d_B \in \{2, 3, 4\}$) with $N_W(P_B) \subseteq \{w\}$, the following **43** canonical tuples $(d_A, d_B, E(G[\{a,b,c,d\}]), N(w) \cap \{a,b,c,d\})$ (modulo swapping $a \leftrightarrow b$ and/or $c \leftrightarrow d$) are the exact non-realizable configurations not already covered by Condition (U):

| $(d_A, d_B)$ | Count | $(E_{\mathrm{in}},\, N_w)$ |
|---|---|---|
| $(2, 2)$ | 7 | $(\{ab,ac,bd\}, cd)$; $(\{ab,ac,cd\}, bd)$; $(\{ac,ad\}, bcd)$; $(\{ac,ad,bc\}, bd)$; $(\{ac,bd\}, acd)$; $(\{ac,bd,cd\}, ab)$; $(\{ac,cd\}, abd)$ |
| $(2, 3)$ | 5 | $(\{ab,ac,bd,cd\}, cd)$; $(\{ac,ad,bc,bd\}, cd)$; $(\{ac,ad,bc,cd\}, bd)$; $(\{ac,ad,cd\}, bcd)$; $(\{ac,bd,cd\}, acd)$ |
| $(2, 4)$ | 1 | $(\{ac,ad,bc,bd,cd\}, cd)$ |
| $(3, 2)$ | 8 | $(\{ab,ac,ad\}, bcd)$; $(\{ab,ac,ad,bc\}, bd)$; $(\{ab,ac,bd\}, acd)$; $(\{ab,ac,bd,cd\}, ab)$; $(\{ab,ac,cd\}, abd)$; $(\{ac,ad,bc\}, abd)$; $(\{ac,ad,bc,bd\}, ab)$; $(\{ac,bd\}, abcd)$ |
| $(3, 3)$ | 8 | $(\{ab,ac,ad,bc,bd\}, cd)$; $(\{ab,ac,ad,bc,cd\}, bd)$; $(\{ab,ac,ad,cd\}, bcd)$; $(\{ab,ac,bd,cd\}, acd)$; $(\{ac,ad,bc,bd\}, acd)$; $(\{ac,ad,bc,bd,cd\}, ab)$; $(\{ac,ad,bc,cd\}, abd)$; $(\{ac,bd,cd\}, abcd)$ |
| $(3, 4)$ | 2 | $(\{ab,ac,ad,bc,bd,cd\}, cd)$; $(\{ac,ad,bc,bd,cd\}, acd)$ |
| $(4, 2)$ | 3 | $(\{ab,ac,ad,bc\}, abd)$; $(\{ab,ac,ad,bc,bd\}, ab)$; $(\{ab,ac,bd\}, abcd)$ |
| $(4, 3)$ | 5 | $(\{ab,ac,ad,bc,bd\}, acd)$; $(\{ab,ac,ad,bc,bd,cd\}, ab)$; $(\{ab,ac,ad,bc,cd\}, abd)$; $(\{ab,ac,bd,cd\}, abcd)$; $(\{ac,ad,bc,bd\}, abcd)$ |
| $(4, 4)$ | 2 | $(\{ab,ac,ad,bc,bd,cd\}, acd)$; $(\{ac,ad,bc,bd,cd\}, abcd)$ |
| $(5, 3)$ | 1 | $(\{ab,ac,ad,bc,bd\}, abcd)$ |
| $(5, 4)$ | 1 | $(\{ab,ac,ad,bc,bd,cd\}, abcd)$ |

Note that the 6 rows with $N_w = ab$ arise solely when $N_W(P_B) = \emptyset$ and $N_W(a) \cap N_W(b) \ne \emptyset$ (taking $w$ to be a common neighbor of $a, b$ in $W$; in all 6 rows $\deg_{G[P_A \cup P_B]}(a) = \deg_{G[P_A \cup P_B]}(b) = d_A - 1$, forcing $|N_W(a) \cap N_W(b)| \le 1$). Also note the $(5, 3)$ and $(5, 4)$ rows are precisely $K_5 - cd$ and $K_5$ on $\{a, b, c, d, w\}$ (with $a, b$ each having one edge leaving $\{a, b, c, d, w\}$).

---

## 5. Computational Verification

[verify.py](verify.py) runs with pure-integer exact arithmetic and passes a strict AST self-audit (`AST_SELF_AUDIT=PASS`):
1. `CHECK_TRIPLE_LEMMA=PASS` — exhaustive check of Lemma 2 for $d = 2$ (all $e_T \in \{0, 1, 2, 3\}$ and all $B$), $d = 3$ ($e_T = 1, 2$), and $d = 4$ ($e_T = 3$).
2. `CHECK_TABLE_1=PASS` — exhaustive check of all $1{,}354$ deduplicated valid Case-(I) configurations ($d_A \in \{2,3,4,5\}$, $d_B \in \{2,3,4\}$, $|N_W(P_B)| \le 1$, excluding (U)), confirming exact agreement with the $43$ canonical entries of Table 1 ($51$ canonical $(\text{pattern}, c_{01})$ tuples: the $43$ patterns, with the $8$ rows having $N_w = abcd$ failing for both $c_{01} = 0$ and $c_{01} = 1$; $116$ labeled non-realizable tuples in total).
3. `CHECK_EXHAUSTIVE_TOTAL=PASS` — exhaustive agreement between Theorem 1 and exact backtracking on all $28{,}263$ labeled simple graphs without isolated vertices for $n = 2, 3, 4, 5, 6$ ($n=2$: 1; $n=3$: 4; $n=4$: 41; $n=5$: 768; $n=6$: 27,449; $0$ mismatches).
4. `CHECK_CRAFTED=PASS` — $17/17$ crafted witnesses ($n = 5$–$9$), including $K_5$ with one pendant leaf attached, $K_5$ with two pendant leaves attached at one vertex, $K_5$ with a pendant $P_3$ path attached, $K_5$ joined by a bridge to the center of $K_{1,2}$, friendship graphs $F_2, F_3$ (true) and $F_4$ (false), $F_3$ with two pendant leaves attached at its universal vertex, Bull, $\mathrm{Bull} \cup_w K_3$, $K_3 \cup K_2$, $K_3 \cup K_{1,2}$, $K_1 \vee (K_4 \cup K_2)$, $K_1 \vee (K_4 \cup K_2 \cup 2K_1)$, $K_1 \vee ((K_5 - P_3) \cup K_1)$, double star $S_{3,1}$, and $K_1 \vee (2K_2 \cup K_4)$ (false), plus direct Lemma 3 verification of $K_2 \cup K_{1,2}$ ($d_1 = d_2 = 1$).
5. `CHECK_ISOLATED=PASS` — $8/8$ isolated-vertex cases verifying Lemma 0.

---

## Scope and Non-Claims

- Applies to all finite simple graphs (no loops, no multiple edges), matching Section 5 (p. 17) of Casselgren–Petrosyan (*DMTCS* **21**:3, 2019, #11).
- Does not cover multigraphs or infinite graphs, and makes no claim about $\check{s}(G) = |V(G)| - 2$ or smaller palette indices.
- Not external peer review and not formalized in Lean 4.

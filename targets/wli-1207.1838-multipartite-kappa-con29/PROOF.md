# Disproof of W. Li's Conjecture 2.9 (`arXiv:1207.1838v10`)

We disprove Conjecture 2.9 (`\label{con2-9}`, `Li-Mao_R2_.tex` lines 910–915, citing W. Li's 2012 Nankai University Ph.D. thesis `\bibitem{WLi}`) unconditionally.

## Statement and Definitions

For a finite simple graph $G = (V, E)$ and a subset $S \subseteq V(G)$ with $|S| \ge 2$, an *$S$-Steiner tree* is a tree subgraph $T = (V', E') \subseteq G$ with $S \subseteq V'$. Two $S$-Steiner trees $T, T'$ are *internally disjoint* if $E(T) \cap E(T') = \emptyset$ and $V(T) \cap V(T') = S$. The *generalized local connectivity* $\kappa_G(S)$ (written $\kappa(S)$) is the maximum number of pairwise internally disjoint $S$-Steiner trees in $G$, and for $2 \le k \le |V(G)|$,
$$\kappa_k(G) = \min\{\kappa(S) : S \subseteq V(G),\ |S| = k\}.$$

Conjecture 2.9 states:
> For a complete multipartite graph $G$, we have $\kappa_k(G) = \kappa(S)$, where $S$ is a $k$-subset of $V(G)$ such that the number of vertices in each part but not in $S$ are almost the same.

As illustrated in `Li-Mao_R2_.tex` lines 865–896 (for $K_{a,b}$ when $k > b - a + 2$ and for $K_b^3$), "almost the same" means the outside part counts $s_i = |V_i \setminus S|$ satisfy $|s_i - s_j| \le 1$ for all $i, j$ (and are strictly equal when the number of parts divides $|V(G)| - k$).

For our counterexamples below, $G = K_{b+2, b+1, b}$ has three parts
$$V_1 = \{a_1, \dots, a_{b+2}\}, \qquad V_2 = \{b_1, \dots, b_{b+1}\}, \qquad V_3 = \{c_1, \dots, c_b\},$$
of total order $n = 3b + 3$. Whenever $k \in \{3, 6\}$, we have $3 \mid (n - k)$, so writing $q = (n - k)/3$, a $k$-subset $S$ satisfies $|s_i - s_j| \le 1$ for all $i, j$ if and only if $s_1 = s_2 = s_3 = q$. That uniquely determines the part intersection sizes $(|S \cap V_1|, |S \cap V_2|, |S \cap V_3|) = (b+2-q, b+1-q, b-q)$, and hence uniquely determines $S$ up to automorphism of $G$.

---

## Theorem 1 (Infinite family for $k = 3$, all $b \ge 2$; smallest $K_{4,3,2}$)

For every integer $b \ge 2$, let $G = K_{b+2, b+1, b}$ and $k = 3$. Then:
1. The unique (up to automorphism) balanced $3$-subset $S_{\mathrm{bal}}$ has $(|S_{\mathrm{bal}} \cap V_i|) = (2, 1, 0)$ and $(|V_i \setminus S_{\mathrm{bal}}|) = (b, b, b)$, and satisfies $\kappa(S_{\mathrm{bal}}) = 2b + 1$.
2. The $3$-subset $S_1 = \{a_1, b_1, c_1\}$ satisfies $\kappa(S_1) \le \lfloor (3b + 3)/2 \rfloor$.
3. Consequently,
   $$\kappa_3(K_{b+2, b+1, b}) \le \kappa(S_1) \le \left\lfloor \frac{3b + 3}{2} \right\rfloor < 2b + 1 = \kappa(S_{\mathrm{bal}}),$$
   with gap $\kappa(S_{\mathrm{bal}}) - \kappa_3(G) \ge \lceil (b - 1)/2 \rceil \ge 1$ for all $b \ge 2$ (tending to $\infty$ as $b \to \infty$). In particular, for $b = 2$ ($G = K_{4,3,2}$, $n = 9$), $\kappa_3(K_{4,3,2}) \le \kappa(S_1) = 4 < 5 = \kappa(S_{\mathrm{bal}})$.

### Proof of Theorem 1

Take $S_{\mathrm{bal}} = \{a_1, a_2, b_1\}$. Since $n - k = 3b$, every $3$-subset with $|s_i - s_j| \le 1$ satisfies $s_1 = s_2 = s_3 = b$, i.e., $(|S \cap V_i|) = (2, 1, 0)$, so $\kappa(S) = \kappa(S_{\mathrm{bal}})$.

**Lower bound $\kappa(S_{\mathrm{bal}}) \ge 2b + 1$.** Define $2b + 1$ subgraphs of $G$:
- $T_0$: vertex set $S_{\mathrm{bal}}$ and edge set $\{a_1 b_1, a_2 b_1\}$ (a path $P_3$).
- For each $i \in \{1, \dots, b\}$, $U_i$: vertex set $S_{\mathrm{bal}} \cup \{c_i\}$ and edge set $\{c_i a_1, c_i a_2, c_i b_1\}$ (a star $K_{1,3}$).
- For each $i \in \{1, \dots, b\}$, $W_i$: vertex set $S_{\mathrm{bal}} \cup \{a_{2+i}, b_{1+i}\}$ and edge set $\{a_{2+i} b_{1+i}, a_{2+i} b_1, b_{1+i} a_1, b_{1+i} a_2\}$ (a $5$-vertex, $4$-edge tree).

All edges lie between distinct parts of $G$, so each subgraph lies in $G$. Each is connected with $|E| = |V| - 1$, hence is an $S_{\mathrm{bal}}$-Steiner tree. The outside vertex sets $\emptyset$, $\{c_i\}$ ($1 \le i \le b$), and $\{a_{2+i}, b_{1+i}\}$ ($1 \le i \le b$) are pairwise disjoint (indeed, they partition $V(G) \setminus S_{\mathrm{bal}}$). Every edge of $T_0$ lies in $E(G[S_{\mathrm{bal}}])$, whereas every edge of $U_i$ or $W_i$ has at least one endpoint in its own outside vertex set; since the outside vertex sets are pairwise disjoint, all $2b + 1$ edge sets are pairwise disjoint. Thus $\kappa(S_{\mathrm{bal}}) \ge 2b + 1$.

**Upper bound $\kappa(S_{\mathrm{bal}}) \le 2b + 1$.** Assign nonnegative integer weights: $1$ to each of the $2$ edges of $G[S_{\mathrm{bal}}]$, $2$ to each of the $b$ vertices of $V_3$, and $1$ to each of the $2b$ vertices of $(V_1 \cup V_2) \setminus S_{\mathrm{bal}}$. The total weight is $2 \cdot 1 + b \cdot 2 + 2b \cdot 1 = 4b + 2$. For any $S_{\mathrm{bal}}$-Steiner tree $T$, let $e_T = |E(T) \cap E(G[S_{\mathrm{bal}}])|$ and $U_T = V(T) \setminus S_{\mathrm{bal}}$; we claim the weight of $T$ is at least $2$:
- If $U_T = \emptyset$, then $T$ is a spanning tree of $S_{\mathrm{bal}}$, so $e_T = 2$ and weight $= 2$.
- If $U_T \cap V_3 \neq \emptyset$, then $T$ contains a vertex of weight $2$, so weight $\ge 2$.
- If $U_T \cap V_3 = \emptyset$ and $|U_T| = 1$, say $U_T = \{u\}$: if $u \in V_1 \setminus S_{\mathrm{bal}}$, then $u$ is non-adjacent to both $a_1$ and $a_2$, so $a_1, a_2$ each need an edge in $E(T) \cap E(G[S_{\mathrm{bal}}])$, giving $e_T \ge 2$ and weight $\ge 3$; if $u \in V_2 \setminus S_{\mathrm{bal}}$, then $u$ is non-adjacent to $b_1$, so $b_1$ needs an edge in $E(T) \cap E(G[S_{\mathrm{bal}}])$, giving $e_T \ge 1$ and weight $\ge 2$.
- If $U_T \cap V_3 = \emptyset$ and $|U_T| \ge 2$, then $U_T$ contains at least $2$ vertices of weight $1$, so weight $\ge 2$.

Since internally disjoint $S_{\mathrm{bal}}$-Steiner trees are pairwise edge-disjoint and pairwise disjoint on $V(G) \setminus S_{\mathrm{bal}}$, summing weights gives $2\kappa(S_{\mathrm{bal}}) \le 4b + 2$, so $\kappa(S_{\mathrm{bal}}) = 2b + 1$.

**Upper bound $\kappa(S_1) \le \lfloor (3b + 3)/2 \rfloor$.** For $S_1 = \{a_1, b_1, c_1\}$, assign weight $1$ to each of the $3$ edges of $G[S_1]$ and weight $1$ to each of the $3b$ vertices of $V(G) \setminus S_1$ (total weight $3b + 3$). For any $S_1$-Steiner tree $T$, let $e_T = |E(T) \cap E(G[S_1])|$ and $U_T = V(T) \setminus S_1$:
- If $|U_T| = 0$, then $T$ is a spanning tree of $S_1$, so $e_T = 2$.
- If $|U_T| = 1$, say $U_T = \{u\}$ with $u \in V_j \setminus S_1$, then the unique vertex in $S_1 \cap V_j$ is non-adjacent to $u$, so it has degree at least $1$ in $T[S_1]$, giving $e_T \ge 1$ and $e_T + |U_T| \ge 2$.
- If $|U_T| \ge 2$, then $e_T + |U_T| \ge 2$.

Summing over any family of internally disjoint $S_1$-Steiner trees gives $2\kappa(S_1) \le 3b + 3$, hence $\kappa(S_1) \le \lfloor (3b + 3)/2 \rfloor$. For all $b \ge 2$,
$$2b + 1 - \left\lfloor \frac{3b + 3}{2} \right\rfloor = \left\lceil \frac{4b + 2 - (3b + 3)}{2} \right\rceil = \left\lceil \frac{b - 1}{2} \right\rceil \ge 1.$$
(For $b = 2$, $G = K_{4,3,2}$, the four trees $\{a_1 b_1, b_1 c_1\}$, $\{a_2 b_1, a_2 c_1, a_1 c_1\}$, $\{a_3 b_2, a_3 b_1, a_3 c_1, b_2 a_1\}$, and $\{a_4 b_3, a_4 b_1, a_4 c_1, b_3 a_1\}$ show $\kappa(S_1) = 4 < 5 = \kappa(S_{\mathrm{bal}})$.) $\square$

---

## Theorem 2 (Balanced subsets meeting every part and $k > (n_1 - n_3) + 2$)

To rule out any implicit side condition requiring $S_{\mathrm{bal}}$ to intersect every part ($|S_{\mathrm{bal}} \cap V_i| \ge 1$) or requiring $k > (n_1 - n_3) + 2$ (analogous to $k > b - a + 2$ for $K_{a,b}$), let $k = 6$ and $G = K_{b+2, b+1, b}$ for $b = 6$ or any integer $b \ge 9$. Then:
1. $k = 6 > (b+2) - b + 2 = 4$, and writing $q = b - 1$, we have $n - k = 3q$. The unique (up to automorphism) balanced $6$-subset $S_{\mathrm{bal}}$ has $(|S_{\mathrm{bal}} \cap V_i|) = (3, 2, 1)$ (all $\ge 1$) and $(|V_i \setminus S_{\mathrm{bal}}|) = (q, q, q)$.
2. The $6$-subset $S_{\mathrm{eq}} = \{a_1, a_2, b_1, b_2, c_1, c_2\}$ (with $(|S_{\mathrm{eq}} \cap V_i|) = (2, 2, 2)$ and $(|V_i \setminus S_{\mathrm{eq}}|) = (q+1, q, q-1)$) satisfies
   $$\kappa_6(G) \le \kappa(S_{\mathrm{eq}}) \le \left\lfloor \frac{3b + 3}{2} \right\rfloor = \left\lfloor \frac{3q + 6}{2} \right\rfloor.$$
3. We have $\kappa(S_{\mathrm{bal}}) \ge 11 > 10 \ge \kappa(S_{\mathrm{eq}})$ for $b = 6$ ($K_{8,7,6}$), and $\kappa(S_{\mathrm{bal}}) \ge \lfloor (3q + 8)/2 \rfloor = \lfloor (3b + 5)/2 \rfloor > \lfloor (3b + 3)/2 \rfloor \ge \kappa(S_{\mathrm{eq}})$ for all $b \ge 9$.

### Proof of Theorem 2

Take $S_{\mathrm{bal}} = \{a_1, a_2, a_3, b_1, b_2, c_1\}$.

**Upper bound on $\kappa(S_{\mathrm{eq}})$.** Note $|E(G[S_{\mathrm{eq}}])| = 3 \cdot 2 \cdot 2 = 12$ and $|V(G) \setminus S_{\mathrm{eq}}| = 3q = 3b - 3$. Assign weight $1$ to each edge of $G[S_{\mathrm{eq}}]$ and weight $2$ to each vertex of $V(G) \setminus S_{\mathrm{eq}}$ (total weight $12 + 6q = 6b + 6$). For any $S_{\mathrm{eq}}$-Steiner tree $T$, let $e_T = |E(T) \cap E(G[S_{\mathrm{eq}}])|$ and $U_T = V(T) \setminus S_{\mathrm{eq}}$:
- If $|U_T| = 0$, then $T$ is a spanning tree of $S_{\mathrm{eq}}$, so $e_T = 5$ and weight $= 5 \ge 4$.
- If $|U_T| = 1$, say $U_T = \{u\}$ with $u \in V_j \setminus S_{\mathrm{eq}}$, then both vertices of $S_{\mathrm{eq}} \cap V_j$ are non-adjacent to $u$, so each is incident to at least one edge of $E(T) \cap E(G[S_{\mathrm{eq}}])$. Because $V_j$ is an independent set, these edges cannot share both endpoints in $V_j$, so they are distinct, giving $e_T \ge 2$ and weight $\ge 2 + 2 = 4$.
- If $|U_T| \ge 2$, then weight $\ge 2 \cdot 2 = 4$.

Summing over any family of internally disjoint $S_{\mathrm{eq}}$-Steiner trees yields $4\kappa(S_{\mathrm{eq}}) \le 6b + 6$, i.e., $\kappa(S_{\mathrm{eq}}) \le \lfloor (3b + 3)/2 \rfloor = \lfloor (3q + 6)/2 \rfloor$.

**General helper for Type-2 trees.** Given any two outside vertices $u \in V_i \setminus S_{\mathrm{bal}}$ and $v \in V_j \setminus S_{\mathrm{bal}}$ in distinct parts ($i \neq j$), define $P(u, v)$ to have vertex set $S_{\mathrm{bal}} \cup \{u, v\}$ and edge set
$$\{uv\} \cup \{ux : x \in S_{\mathrm{bal}} \setminus V_i\} \cup \{vy : y \in S_{\mathrm{bal}} \cap V_i\}.$$
Every edge joins distinct parts (since $u \in V_i, v \in V_j$ with $i \neq j$, and $S_{\mathrm{bal}} \cap V_i$ is disjoint from $V_j$), uses zero edges of $G[S_{\mathrm{bal}}]$, and has $1 + (6 - |S_{\mathrm{bal}} \cap V_i|) + |S_{\mathrm{bal}} \cap V_i| = 7 = |V(P(u,v))| - 1$ edges. It is connected (every vertex of $S_{\mathrm{bal}} \setminus V_i$ attaches to $u$, $v$ attaches to $u$, and every vertex of $S_{\mathrm{bal}} \cap V_i$ attaches to $v$), hence is an $S_{\mathrm{bal}}$-Steiner tree.

**Lower bound for $b = 6$ ($K_{8,7,6}$, $q = 5$).** The outside sets are $\{a_4, \dots, a_8\}$, $\{b_3, \dots, b_7\}$, and $\{c_2, \dots, c_6\}$. Construct $11$ internally disjoint $S_{\mathrm{bal}}$-Steiner trees:
- For $i = 1, \dots, 5$, let $x_i$ be the $i$-th vertex of $S_{\mathrm{bal}} \setminus V_3 = \{a_1, a_2, a_3, b_1, b_2\}$, and form the tree on $S_{\mathrm{bal}} \cup \{c_{1+i}\}$ with edges $\{c_{1+i} y : y \in S_{\mathrm{bal}} \setminus V_3\} \cup \{c_1 x_i\}$ ($6$ edges on $7$ vertices, connected, acyclic; uses all $5$ edges of $G[S_{\mathrm{bal}}]$ incident to $c_1$).
- Tree on $S_{\mathrm{bal}} \cup \{a_4\}$ with edges $\{a_4 b_1, a_4 b_2, a_4 c_1, a_1 b_1, a_2 b_1, a_3 b_2\}$ ($6$ edges on $7$ vertices, connected, acyclic).
- Tree on $S_{\mathrm{bal}} \cup \{b_3\}$ with edges $\{b_3 a_1, b_3 a_2, b_3 a_3, b_3 c_1, b_1 a_3, b_2 a_2\}$ ($6$ edges on $7$ vertices, connected, acyclic).
- Four Type-2 trees $P(a_{4+i}, b_{3+i})$ for $i = 1, 2, 3, 4$.

The outside vertex sets partition $V(G) \setminus S_{\mathrm{bal}}$, and the $10$ used edges of $G[S_{\mathrm{bal}}]$ are pairwise distinct (only $a_1 b_2$ is unused). Thus $\kappa(S_{\mathrm{bal}}) \ge 11 > 10 = \lfloor 21/2 \rfloor \ge \kappa(S_{\mathrm{eq}})$.

**Lower bound for all $b \ge 9$ ($q = b - 1 \ge 8$).** The outside sets are $\{a_4, \dots, a_{3+q}\}$, $\{b_3, \dots, b_{2+q}\}$, and $\{c_2, \dots, c_{1+q}\}$. Construct the following internally disjoint $S_{\mathrm{bal}}$-Steiner trees:
- Five trees using $c_2, \dots, c_6$ and the $5$ edges $\{c_1 a_1, c_1 a_2, c_1 a_3, c_1 b_1, c_1 b_2\}$, exactly as in the $b = 6$ case.
- Three trees using $b_3, b_4, b_5$: for each $i \in \{1, 2, 3\}$, take vertex set $S_{\mathrm{bal}} \cup \{b_{2+i}\}$ and edge set $\{b_{2+i} a_1, b_{2+i} a_2, b_{2+i} a_3, b_{2+i} c_1, b_1 a_i, b_2 a_i\}$ ($6$ edges on $7$ vertices, connected, acyclic). Together these use all $6$ edges of $G[S_{\mathrm{bal}}]$ between $\{a_1, a_2, a_3\}$ and $\{b_1, b_2\}$, pairwise disjoint from each other and from the $5$ edges incident to $c_1$.
- The remaining unused outside vertices are $V_1' = \{a_4, \dots, a_{3+q}\}$ (size $q$), $V_2' = \{b_6, \dots, b_{2+q}\}$ (size $q - 3$), and $V_3' = \{c_7, \dots, c_{1+q}\}$ (size $q - 5$). Set
  $$t_{23} = \left\lceil \frac{q - 8}{2} \right\rceil, \qquad t_{12} = (q - 3) - t_{23}, \qquad t_{13} = (q - 5) - t_{23}.$$
  Since $q \ge 8$, we have $t_{23} \ge 0$, $t_{13} = \lfloor (q - 2)/2 \rfloor \ge 3$, and $t_{12} = t_{13} + 2 \ge 5$. The counts used in the three sets are:
  - in $V_1'$: $t_{12} + t_{13} = 2q - 8 - 2\lceil (q - 8)/2 \rceil \in \{q - 1, q\} \le q$;
  - in $V_2'$: $t_{12} + t_{23} = q - 3 = |V_2'|$;
  - in $V_3'$: $t_{13} + t_{23} = q - 5 = |V_3'|$.
  Thus we can pick $t_{12}$ pairs in $V_1' \times V_2'$, $t_{13}$ pairs in $V_1' \times V_3'$, and $t_{23}$ pairs in $V_2' \times V_3'$ that are pairwise vertex-disjoint, and form the corresponding Type-2 trees $P(u, v)$.

All outside vertex sets are pairwise disjoint, and all edges inside $G[S_{\mathrm{bal}}]$ are used at most once, so all trees are pairwise internally disjoint. Their total number is
$$5 + 3 + (t_{12} + t_{13} + t_{23}) = 8 + (2q - 8 - t_{23}) = 2q - \left\lceil \frac{q - 8}{2} \right\rceil = \left\lfloor \frac{3q + 8}{2} \right\rfloor = \left\lfloor \frac{3b + 5}{2} \right\rfloor.$$
Since $(3b + 5) - (3b + 3) = 2$, we have $\lfloor (3b + 5)/2 \rfloor = \lfloor (3b + 3)/2 \rfloor + 1 > \lfloor (3b + 3)/2 \rfloor \ge \kappa(S_{\mathrm{eq}})$ for every $b \ge 9$. $\square$

---

## Verification

[verify.py](verify.py) (pure stdlib, zero floats, zero complex, zero `ast.Div`/zero `ast.Pow`/zero `pow`, AST self-audited) independently verifies:
1. Uniqueness of $S_{\mathrm{bal}}$ among all $\binom{n}{k}$ subsets (for $b = 2, 3$, $k = 3$ and $b = 6$, $k = 6$) and among all valid part-count tuples $(r_1, r_2, r_3)$ for all $b \in [2, 60]$ ($k = 3$) and $b \in \{6\} \cup [9, 60]$ ($k = 6$).
2. Explicit graph construction and full tree/disjointness/subgraph validation for all $2b + 1$ trees of Theorem 1 ($b = 2, \dots, 30$), the $4$ trees of $\kappa(S_1) = 4$ in $K_{4,3,2}$, the $11$ trees of Theorem 2 for $b = 6$ ($K_{8,7,6}$), and all $\lfloor (3b + 5)/2 \rfloor$ trees of Theorem 2 for $b = 9, \dots, 40$.
3. Every case of the charging upper bounds on $\kappa(S_{\mathrm{bal}})$ (Theorem 1), $\kappa(S_1)$ (Theorem 1), and $\kappa(S_{\mathrm{eq}})$ (Theorem 2), plus gap verification for $b = 2, \dots, 200$.

**Non-claim:** Conjecture 2.8 (`\label{con2-8}`, strictly equipartition complete $a$-partite graphs $K_b^a$) is unaffected by these counterexamples and remains open here.

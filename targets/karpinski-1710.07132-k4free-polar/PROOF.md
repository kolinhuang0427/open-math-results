# Disproof of Question 2 in `arXiv:1710.07132v1`: An $11$-Vertex, $29$-Edge $K_4$-Free Polar Gadget

## Target Statement

Primary source: Michał Karpiński and Krzysztof Piecuch, *On vertex coloring without monochromatic triangles*, `arXiv:1710.07132v1` (`cs.CC`, `cs.DS`, 19 October 2017; CSR 2018, LNCS 10846), Section 2 (`mono-arxiv.tex`, lines 473–540).

An edge $uv$ of a simple undirected graph $G = (V, E)$ is *polar* if in every vertex $2$-coloring $c : V \to \{0, 1\}$ with no monochromatic triangle, $c(u) \ne c(v)$. Lemma `lma:k4free` states three properties of the paper's $K_4$-free polar gadget (depicted in `k4free.pdf` with $12$ vertices, $30$ edges, and $21$ triangles; the caption at line 473 states "$20$ triangles"):
- (i) $G$ is triangle-free $2$-colorable;
- (ii) $uv$ is a polar edge;
- (iii) $G$ is $K_4$-free.

**Question 2 (lines 538–540).** *Is $K_4$-free polar gadget the smallest in terms of vertices/edges/triangles graph that satisfy the properties of Lemma `lma:k4free`?*

## Main Result

**Theorem 1.** The answer to Question 2 is **No** in both the number of vertices and the number of edges: there exists a simple undirected graph $G_{11}$ on **$11$ vertices** and **$29$ edges** (with $22$ triangles) satisfying properties (i), (ii), and (iii) of Lemma `lma:k4free`.

*(Note: Whether a $K_4$-free polar gadget with fewer than $21$ triangles exists remains open; our proof settles the vertex and edge minimality questions negatively. A companion note records partial SAT evidence that $11$ vertices and $29$ edges may be tight under $|N(u) \cap N(v)| \ge 2$.)*

### Definition of $G_{11}$

Let $V = \{0, 1, \dots, 10\}$ with distinguished edge $uv = \{0, 1\}$, partitioned into
$$V_1 = \{0, 1\}, \qquad V_2 = \{2, 3, 4, 5\}, \qquad V_3 = \{6, 7, 8, 9, 10\}.$$
Define $E$ to be the union of the edges of the following $11$ triangles:
$$\begin{aligned}
&\{0,1,2\},\ \{0,1,3\},\ \{0,1,4\},\ \{0,1,5\}, \\
&\{0,6,10\},\ \{0,8,10\},\ \{3,6,7\},\ \{2,8,9\},\ \{4,9,10\},\ \{5,7,10\},\ \{1,7,9\}.
\end{aligned}$$
Explicitly, $E$ consists of the **$29$** edges:
- Inside $V_1$ ($1$ edge): $\{0, 1\}$.
- Between $V_1$ and $V_2$ ($8$ edges): $\{0, w\}$ and $\{1, w\}$ for all $w \in \{2, 3, 4, 5\}$.
- Between $V_1$ and $V_3$ ($5$ edges): $\{0, 6\}, \{0, 8\}, \{0, 10\}, \{1, 7\}, \{1, 9\}$.
- Between $V_2$ and $V_3$ ($8$ edges): $\{2, 8\}, \{2, 9\}, \{3, 6\}, \{3, 7\}, \{4, 9\}, \{4, 10\}, \{5, 7\}, \{5, 10\}$.
- Inside $V_3$ ($7$ edges): all $\binom{5}{2} - 3 = 7$ pairs except $\{6, 8\}, \{6, 9\}, \{7, 8\}$, namely $\{6, 7\}, \{6, 10\}, \{7, 9\}, \{7, 10\}, \{8, 9\}, \{8, 10\}, \{9, 10\}$.

Total: $1 + 8 + 5 + 8 + 7 = 29$ edges. (These coincide exactly with the edge-union of the $11$ triangles listed above.)

### Proof of Theorem 1

**(i) Triangle-free $2$-colorability.**
Define $c : V \to \{0, 1\}$ by
$$C_0 = c^{-1}(0) = \{0, 4, 5, 6, 7, 8, 9\}, \qquad C_1 = c^{-1}(1) = \{1, 2, 3, 10\}.$$
- **No triangle in $C_1$:** The induced edges on $C_1 = \{1, 2, 3, 10\}$ are $\{1, 2\}, \{1, 3\}$ (since $1$ is non-adjacent to $10$, and $V_2 = \{2, 3, 4, 5\}$ is independent, and neither $2$ nor $3$ is adjacent to $10$). Hence $G_{11}[C_1]$ is acyclic (in fact a $P_3$ plus an isolated vertex $10$), so it is triangle-free.
- **No triangle in $C_0$:** Suppose $T \subseteq C_0 = \{0, 4, 5, 6, 7, 8, 9\}$ is a triangle.
  - If $0 \in T$: the neighbors of $0$ in $C_0$ are $\{4, 5, 6, 8\}$. Since $4, 5 \in V_2$ are non-adjacent to each other and to both $6$ and $8$, and $\{6, 8\} \notin E$, the set $N(0) \cap C_0 = \{4, 5, 6, 8\}$ is independent! Hence $0 \notin T$.
  - If $4 \in T$: $N(4) \cap C_0 = \{0, 9\}$ has size $2$, and $\{0, 9\} \notin E$. Hence $4 \notin T$.
  - If $5 \in T$: $N(5) \cap C_0 = \{0, 7\}$ has size $2$, and $\{0, 7\} \notin E$. Hence $5 \notin T$.
  - Thus $T \subseteq \{6, 7, 8, 9\}$, which is impossible since $\{6, 8\}, \{6, 9\}, \{7, 8\} \notin E$ (the induced subgraph on $\{6, 7, 8, 9\}$ is the path $6 \text{---} 7 \text{---} 9 \text{---} 8$).
Therefore $c$ is a valid triangle-free $2$-coloring of $G_{11}$.

**(ii) $\{0, 1\}$ is a polar edge.**
Suppose for contradiction that $c : V \to \{0, 1\}$ is a triangle-free $2$-coloring with $c(0) = c(1)$. By swapping colors $0$ and $1$ if necessary, assume $c(0) = c(1) = 0$.
- The four triangles $\{0,1,2\}, \{0,1,3\}, \{0,1,4\}, \{0,1,5\}$ force $c(2) = c(3) = c(4) = c(5) = 1$.
- **Case 1: $c(10) = 1$.**
  Since $c(4) = c(10) = 1$, triangle $\{4, 9, 10\}$ forces $c(9) = 0$.
  Since $c(5) = c(10) = 1$, triangle $\{5, 7, 10\}$ forces $c(7) = 0$.
  Then $\{1, 7, 9\}$ is a monochromatic triangle of color $0$, contradiction.
- **Case 2: $c(10) = 0$.**
  Since $c(0) = c(10) = 0$, triangle $\{0, 6, 10\}$ forces $c(6) = 1$; since $c(3) = c(6) = 1$, triangle $\{3, 6, 7\}$ forces $c(7) = 0$.
  Similarly, since $c(0) = c(10) = 0$, triangle $\{0, 8, 10\}$ forces $c(8) = 1$; since $c(2) = c(8) = 1$, triangle $\{2, 8, 9\}$ forces $c(9) = 0$.
  Then $\{1, 7, 9\}$ is a monochromatic triangle of color $0$, contradiction.

Thus $c(0) \ne c(1)$ in every triangle-free $2$-coloring of $G_{11}$.

**(iii) $G_{11}$ is $K_4$-free.**
Suppose $K \subseteq V$ induces a $K_4$.
- Since $V_2$ is an independent set, $|K \cap V_2| \le 1$.
- Since $N(0) \cap V_3 = \{6, 8, 10\}$ and $N(1) \cap V_3 = \{7, 9\}$ are disjoint, no vertex of $V_3$ is adjacent to both $0$ and $1$. Because $|K \cap V_2| \le 1$, we have $|K \cap V_3| \ge 1$ whenever $|K \cap V_1| = 2$, which is impossible. Hence $|K \cap V_1| \le 1$.

Thus $|K \cap V_3| \in \{2, 3, 4\}$, leaving four cases:
1. **$K \subseteq V_3$ ($|K \cap V_3| = 4$):** For every $v \in V_3$, the subset $V_3 \setminus \{v\}$ contains at least one of the three non-edges $\{6, 8\}, \{6, 9\}, \{7, 8\}$ (if $v = 6$, it contains $\{7, 8\}$; if $v \in \{7, 9, 10\}$, it contains $\{6, 8\}$; if $v = 8$, it contains $\{6, 9\}$). So no $4$-subset of $V_3$ is a clique.
2. **$|K \cap V_3| = 3$, $|K \cap V_2| = 1$:** Every vertex $w \in V_2$ has $|N(w) \cap V_3| = 2 < 3$, impossible.
3. **$|K \cap V_3| = 3$, $|K \cap V_1| = 1$:** We have $|N(1) \cap V_3| = 2 < 3$, and $N(0) \cap V_3 = \{6, 8, 10\}$ is not a triangle since $\{6, 8\} \notin E$, impossible.
4. **$|K \cap V_3| = 2$, $|K \cap V_2| = 1$, $|K \cap V_1| = 1$:** Then $K \cap V_3$ must equal $N(w) \cap V_3$ for the unique $w \in K \cap V_2$, i.e., one of $\{8, 9\}, \{6, 7\}, \{9, 10\}, \{7, 10\}$. None of these four pairs is a subset of $N(0) \cap V_3 = \{6, 8, 10\}$ or of $N(1) \cap V_3 = \{7, 9\}$, impossible.

Therefore $G_{11}$ is $K_4$-free. $\square$

---

## Corollary 2 (Improved Witness for Theorem 8 of `arXiv:1710.07132v1`)

Taking three vertex-disjoint copies of $G_{11}$ and identifying their polar edges $\{0, 1\}$ to form a single triangle $\{a, b, c\}$ yields a graph $H$ on **$30$ vertices** and **$87$ edges** (down from $33$ vertices and $90$ edges) with $\omega(H) = 3$ and $\chi_3(H) = 3 = \lceil \omega(H)/2 \rceil + 1$.
*(Proof: Any $K_4$ lies inside a single copy of $G_{11}$ since vertices in distinct copies share no edges except $\{a, b, c\}$, so $H$ is $K_4$-free; any triangle-free $2$-coloring forces $c(a) \ne c(b) \ne c(c) \ne c(a)$ by (ii), impossible; coloring $\{a, b, c\}$ with $\{0, 1, 2\}$ and extending each copy via the $2$-coloring from (i) using the two colors of its polar edge yields a valid triangle-free $3$-coloring. $\square$)*

## Exact Verification

`verify.py` (pure Python stdlib, zero floating point, zero external solvers) independently checks:
1. $G_{11}$ has $11$ vertices, $29$ edges (exact match with the edge-union of the $11$ proof triangles), and $22$ triangles.
2. Zero $K_4$ subgraphs among all $\binom{11}{4} = 330$ quadruples.
3. Explicit coloring $c_0 = \{0, 4, 5, 6, 7, 8, 9\}$, $c_1 = \{1, 2, 3, 10\}$ has zero monochromatic triangles among all $22$ triangles.
4. Exhaustive check over all $2^{11} = 2048$ colorings confirms that **every** triangle-free $2$-coloring satisfies $c(0) \ne c(1)$.
5. Corollary 2 graph $H$ ($30$ vertices, $87$ edges) is $K_4$-free, has $\omega(H) = 3$, admits an explicit triangle-free $3$-coloring, and has no triangle-free $2$-coloring.
6. The paper's `k4free.pdf` graph ($12$ vertices, $30$ edges) has $21$ triangles (confirming the caption typo "$20$ triangles").

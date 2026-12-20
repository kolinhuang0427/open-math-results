# Proof: A $12$-Vertex Near-Bipartite Graph of Girth $4$ in $PU(3)$

**Theorem** (Answers `arXiv:1002.1033v1`, Section 3, Problem `\ref{furthprob3}` [Problem 3.8], line 457: **`YES`**). *There exists a finite, simple, connected, $3$-regular ($3$-vertex-connected) graph $G$ of girth $4$ that is near-bipartite (non-bipartite, and made bipartite by deleting exactly two edges, and in fact matching-covered with a matching-covered bipartite deletion) and belongs to $HU(3) \subset U(3) \subset SPU(3) \subset PU(3)$.*

## Construction

Define $G = (V, E)$ on $V = \{0, 1, \dots, 11\}$ with the $18$ undirected edges:
- **Left $K_{2,3}$** on $L := \{0, 1, 2, 3, 4\}$: $(0,2), (0,3), (0,4), (1,2), (1,3), (1,4)$ ($6$ edges);
- **Right $K_{2,3}$** on $R := \{5, 6, 7, 8, 9\}$: $(5,7), (5,8), (5,9), (6,7), (6,8), (6,9)$ ($6$ edges);
- **Bridge edge:** $(4, 9)$ ($1$ edge);
- **Join gadget** on $\{10, 11\}$: $(2,10), (7,10), (3,11), (8,11), (10,11)$ ($5$ edges).

*(Geometrically, $G$ is obtained from the star product $K_{3,3} * K_{3,3}$ by subdividing two edges of its $3$-edge cut with new vertices $10$ and $11$ and adding the edge $(10, 11)$.)*

## Verification of All Properties

### 1. Simple, connected, $3$-regular, and $3$-vertex-connected

The $18$ listed pairs consist of distinct vertices with no duplicates, so $G$ is finite and simple. Its neighborhoods are:
$$\begin{aligned}
N(0) = N(1) &= \{2, 3, 4\}, & N(5) = N(6) &= \{7, 8, 9\}, \\
N(2) &= \{0, 1, 10\}, & N(7) &= \{5, 6, 10\}, \\
N(3) &= \{0, 1, 11\}, & N(8) &= \{5, 6, 11\}, \\
N(4) &= \{0, 1, 9\}, & N(9) &= \{5, 6, 4\}, \\
N(10) &= \{2, 7, 11\}, & N(11) &= \{3, 8, 10\}.
\end{aligned}$$
Every vertex has degree $3$, so $G$ is $3$-regular. Moreover, $G$ is connected (in fact $3$-vertex-connected, and hence $3$-edge-connected and bridgeless), verified exhaustively over all $\binom{12}{2} = 66$ vertex pairs in `verify.py`.

### 2. Girth $4$ and near-bipartiteness

Let $e_1 := (4, 9)$, $e_2 := (10, 11)$, and $H := G - \{e_1, e_2\}$.
Partition $V$ into
$$X := \{0, 1, 5, 6, 10, 11\}, \qquad Y := \{2, 3, 4, 7, 8, 9\}.$$
Every one of the $16$ edges of $H$ connects a vertex in $X$ to a vertex in $Y$:
- the $6$ edges of $L$ connect $\{0, 1\} \subset X$ to $\{2, 3, 4\} \subset Y$;
- the $6$ edges of $R$ connect $\{5, 6\} \subset X$ to $\{7, 8, 9\} \subset Y$;
- the $4$ edges $(2, 10), (7, 10), (3, 11), (8, 11)$ connect $\{2, 3, 7, 8\} \subset Y$ to $\{10, 11\} \subset X$.

Hence $H$ is bipartite.

- **Girth $= 4$:** Since $H$ is bipartite, it has no triangles; therefore any triangle in $G$ must contain $e_1$ or $e_2$. However, $N(4) \cap N(9) = \{0, 1, 9\} \cap \{5, 6, 4\} = \emptyset$ and $N(10) \cap N(11) = \{2, 7, 11\} \cap \{3, 8, 10\} = \emptyset$, so neither $e_1$ nor $e_2$ lies in a triangle. Thus $G$ is triangle-free. On the other hand, $(0, 2, 1, 3, 0)$ is a $4$-cycle in $G$, so $\operatorname{girth}(G) = 4 \ge 4$.

- **Near-bipartite:** Consider the three odd cycles in $G$:
  - $C_1 = (2, 0, 3, 11, 10, 2)$ (length $5$),
  - $C_2 = (7, 5, 8, 11, 10, 7)$ (length $5$),
  - $C_3 = (2, 0, 4, 9, 5, 7, 10, 2)$ (length $7$).

  Each cycle is contained in $E(G)$: $C_1$ uses $(2,0),(0,3),(3,11),(11,10),(10,2)$; $C_2$ uses $(7,5),(5,8),(8,11),(11,10),(10,7)$; $C_3$ uses $(2,0),(0,4),(4,9),(9,5),(5,7),(7,10),(10,2)$. Since $V(C_1) \cap V(C_2) = \{10, 11\}$, we have $E(C_1) \cap E(C_2) = \{(10, 11)\} = \{e_2\}$. Because $e_2 \notin E(C_3)$, it follows that $E(C_1) \cap E(C_2) \cap E(C_3) = \emptyset$. Therefore deleting zero or one edge from $G$ leaves at least one odd cycle intact, so $G$ is neither bipartite nor made bipartite by deleting a single edge. Since $H = G - \{e_1, e_2\}$ is bipartite, $G$ is near-bipartite under the definition of `arXiv:1002.1033v1` (line 455).

  *(Furthermore, as shown in Section 3 below, the $12$ perfect matchings of $G$ cover all $18$ edges of $G$, and the $8$ perfect matchings from Cases 2 and 3 avoid $\{e_1, e_2\}$ and cover all $16$ edges of $H$. Thus both $G$ and $H$ are matching-covered, so $G$ is also near-bipartite in the Lovász–Plummer sense.)*

### 3. Membership in $PU(3)$ (in fact $HU(3)$)

Because $G$ is $3$-regular, a spanning subgraph $F$ of $G$ is a $2$-factor if and only if its edge complement $M := E(G) \setminus E(F)$ is a perfect matching ($1$-factor) of $G$. Let $M$ be any perfect matching of $G$, and consider the $3$-edge cut
$$C := \{(2, 10), (3, 11), (4, 9)\}$$
separating $L = \{0, 1, 2, 3, 4\}$ from $V \setminus L$. Since $|L| = 5$ is odd, $|M \cap C|$ must be odd, hence $|M \cap C| \in \{1, 3\}$.

If $|M \cap C| = 3$, then vertices $2, 3, 4$ are all matched to vertices outside $L$, leaving $\{0, 1\}$ to be matched internally; this is impossible because $(0, 1) \notin E(G)$. Thus $|M \cap C| = 1$. We analyze the three possible edges in $M \cap C$:

- **Case 1: $M \cap C = \{(4, 9)\}$.**
  Inside $L \setminus \{4\} = \{0, 1, 2, 3\}$, the edges form a $K_{2,2}$, so there exists a labeling $\{a, b\} = \{0, 1\}$ such that $(a, 2), (b, 3) \in M$ ($2$ choices). The remaining unmatched vertices are $\{5, 6, 7, 8, 10, 11\}$. The vertex $10$ now has only two unmatched neighbors, $7$ and $11$; if $(10, 7) \in M$, then vertex $11$'s only remaining neighbor is $8$, forcing $(11, 8) \in M$ and leaving $\{5, 6\}$ unmatched because $(5, 6) \notin E(G)$. Hence $(10, 11) \in M$. Finally, $\{5, 6, 7, 8\}$ forms a $K_{2,2}$, so there is a labeling $\{c, d\} = \{5, 6\}$ with $(c, 7), (d, 8) \in M$ ($2$ choices).

  Thus $M = \{(a, 2), (b, 3), (4, 9), (10, 11), (c, 7), (d, 8)\}$. Its complement $F = G \setminus M$ consists of the $12$ edges
  $$(2, b),\; (b, 4),\; (4, a),\; (a, 3),\; (3, 11),\; (11, 8),\; (8, c),\; (c, 9),\; (9, d),\; (d, 7),\; (7, 10),\; (10, 2),$$
  which visit every vertex of $V$ once and form a single Hamilton $12$-cycle. (This yields $4$ perfect matchings.)

- **Case 2: $M \cap C = \{(2, 10)\}$.**
  Inside $L \setminus \{2\} = \{0, 1, 3, 4\}$ (a $K_{2,2}$), there is a labeling $\{a, b\} = \{0, 1\}$ with $(a, 3), (b, 4) \in M$ ($2$ choices). Vertex $11$ has neighbors $N(11) = \{3, 8, 10\}$; since $3$ and $10$ are already matched, we must have $(11, 8) \in M$. Finally, $\{5, 6, 7, 9\}$ forms a $K_{2,2}$, so there is a labeling $\{c, d\} = \{5, 6\}$ with $(c, 7), (d, 9) \in M$ ($2$ choices).

  Thus $M = \{(2, 10), (a, 3), (b, 4), (11, 8), (c, 7), (d, 9)\}$. Its complement $F = G \setminus M$ consists of the $12$ edges
  $$(3, b),\; (b, 2),\; (2, a),\; (a, 4),\; (4, 9),\; (9, c),\; (c, 8),\; (8, d),\; (d, 7),\; (7, 10),\; (10, 11),\; (11, 3),$$
  which visit every vertex of $V$ once and form a single Hamilton $12$-cycle. (This yields $4$ perfect matchings, all avoiding $\{e_1, e_2\}$.)

- **Case 3: $M \cap C = \{(3, 11)\}$.**
  The map $\sigma : V \to V$ swapping $2 \leftrightarrow 3$, $7 \leftrightarrow 8$, $10 \leftrightarrow 11$ and fixing $0, 1, 4, 5, 6, 9$ is an automorphism of $G$ sending $(2, 10)$ to $(3, 11)$ and fixing $e_1 = (4, 9)$ and $e_2 = (10, 11)$. Hence $\sigma$ maps Case 2 bijectively onto Case 3, yielding $4$ perfect matchings (all avoiding $\{e_1, e_2\}$) whose complements are all single Hamilton $12$-cycles.

In total, $G$ has exactly $12$ $2$-factors (so its set of $2$-factors is nonempty), and every $2$-factor of $G$ consists of exactly $1$ cycle (of length $12$, parity odd). Therefore $G \in HU(3) \subset U(3) \subset SPU(3) \subset PU(3)$.

*(Remark on matching-coverability of $G$ and $H$: in Case 2, varying $\{a, b\} = \{0, 1\}$ and $\{c, d\} = \{5, 6\}$ covers $(2,10), (11,8), (0,3), (1,3), (0,4), (1,4), (5,7), (6,7), (5,9), (6,9)$; applying $\sigma$ (Case 3) additionally covers $(3,11), (10,7), (0,2), (1,2), (5,8), (6,8)$, which together give all $16$ edges of $H$. Case 1 covers the remaining two edges $e_1 = (4, 9)$ and $e_2 = (10, 11)$, so all $18$ edges of $G$ are covered.)*

Together with Sections 1 and 2, $G$ is a near-bipartite graph of girth $4$ in $PU(3)$, answering Problem `\ref{furthprob3}` in the affirmative. $\square$

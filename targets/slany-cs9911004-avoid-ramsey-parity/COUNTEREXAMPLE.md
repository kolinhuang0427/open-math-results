# Counterexamples to Slany's Open Problem `open:geven` (`arXiv:cs/9911004v1`)

## Claim Disproved

In Wolfgang Slany, *Graph Ramsey games* (`arXiv:cs/9911004v1`, `dbai-tr-99-34.tex` L2336–L2346), Open Problem `open:geven` asks: for a graph Ramsey avoidance game $G_{\text{Avoid-Ramsey}}(G, A, E^r, E^g)$ (Definition `def:gramsey`, L679–L689), with
$$c := \min \left\{ r+g \;\middle|\; (r,g)\in\mathbb{N}^2,\; r=g \text{ or } r=g+1,\; r+g \le |E(G)|-|E^r|-|E^g|,\; (G,E^r,E^g)^{(r,g)} \to A \right\},$$
is it always true that the first player (Red) has a winning strategy if and only if $c$ is even?

**Answer: No.** We give three simple, connected finite counterexamples covering uncolored graphs, strict inequality $c < |E(G)|$ on a $3$-connected bipartite $3$-regular graph, and the opposite parity direction ($c$ odd, Red wins) with forbidden clique $A = K_3$. Every instance also satisfies $(G, E^r, E^g) \to A$ on all complete $2$-colorings of the uncolored edges $U := E(G) \setminus (E^r \cup E^g)$ and has $r, g \ge 1$ at the minimizing pair $(r,g)$ (so the result does not depend on whether $0 \in \mathbb{N}$).

Note on the arrowing notation $(G,E^r,E^g)^{(r,g)} \to A$:
- Under the **intended partial-coloring reading** (matching `open:even` at L2320–L2324, i.e., every $(r,g)$-coloring of $U$ already contains a monochromatic subgraph isomorphic to $A$ in $E^r \cup R$ or $E^g \cup G$), the values of $c$ are $4$, $8$, and $3$ below.
- Under the **literal Definition `def:precolarr` reading** (every complete extension of every $(r,g)$-coloring of $U$ contains a monochromatic $A$), any instance with $(G,E^r,E^g) \to A$ satisfies $(G,E^r,E^g)^{(0,0)} \to A$, giving $c_{\mathrm{lit}} = 0$ (even, assuming $0 \in \mathbb{N}$; or $c_{\mathrm{lit}} = 2$ if $\mathbb{N} = \{1,2,\dots\}$, still even) — which is immediately refuted by Instances 1 and 2 below (and even by Sim = $(K_6, K_3, \emptyset, \emptyset)$), where Green (the second player) wins.

---

## Instance 1 (Minimal Uncolored Counterexample: $G = \text{paw}$, $A = P_3$)

- **Graph:** $V = \{0,1,2,3\}$, $E(G) = \{(0,1), (1,2), (0,2), (0,3)\}$ (the paw graph; simple, connected, $|V|=4$, $|E|=4$).
- **Precoloring:** $E^r = \emptyset$, $E^g = \emptyset$ (completely uncolored; $U = E(G)$).
- **Forbidden graph:** $A = P_3$ (path on $3$ vertices, $2$ edges sharing a vertex).

**Exact computation of $c$:**
- A $P_3$-free subgraph is a matching. The paw graph has a unique matching of size $2$, namely $M = \{(0,3), (1,2)\}$, and no matching of size $\ge 3$.
- For $r+g \le 3$, the largest balanced pair is $(r,g) = (2,1)$: setting $R = \{(0,3), (1,2)\}$ and $G = \{(0,1)\}$ gives a $(2,1)$-coloring with no monochromatic $P_3$ (and deleting edges handles $(0,0),(1,0),(1,1)$).
- For $(r,g) = (2,2)$, both Red and Green receive $2$ edges. Because $M$ is the unique $2$-edge matching in the paw graph, $R$ and $G$ cannot both equal $M$, so at least one color contains two adjacent edges (a monochromatic $P_3$).
- Thus **$c = 2 + 2 = 4$ (even)**. (Also $G \to P_3$ on all complete $2$-colorings, since vertex $0$ has degree $3$.)

**Explicit winning strategy for Green (second player):**
Pair the edges as $\{(0,3), (1,2)\}$ and $\{(0,1), (0,2)\}$. Whenever Red colors an edge on Turn 1, Green colors its partner on Turn 2:
1. **Red plays $(0,3)$, Green plays $(1,2)$:** The two remaining edges are $(0,1)$ and $(0,2)$. Both share vertex $0$ with Red's edge $(0,3)$, so neither is legal for Red on Turn 3.
2. **Red plays $(1,2)$, Green plays $(0,3)$:** Both $(0,1)$ and $(0,2)$ share vertex $1$ or $2$, respectively, with Red's edge $(1,2)$ — neither is legal for Red on Turn 3.
3. **Red plays $(0,1)$, Green plays $(0,2)$:** Both remaining edges $(0,3)$ and $(1,2)$ share a vertex with Red's edge $(0,1)$ (vertex $0$ and vertex $1$, respectively), so neither is legal for Red on Turn 3.
4. **Red plays $(0,2)$, Green plays $(0,1)$:** Both remaining edges $(0,3)$ and $(1,2)$ share a vertex with Red's edge $(0,2)$ (vertex $0$ and vertex $2$, respectively), so neither is legal for Red on Turn 3.

In every case Green's move is legal (one green edge cannot contain $P_3$) and Red has no legal move on Turn 3. Hence **Green (second player) wins**, contradicting `open:geven` ($c = 4$ is even).

---

## Instance 2 (Uncolored, $3$-Connected, Bipartite, $3$-Regular, Strict $c < |E(G)|$: $G = K_{3,3}$, $A = P_4$)

- **Graph:** $G = K_{3,3}$ with bipartition $\{0,1,2\} \cup \{3,4,5\}$ ($|V|=6$, $|E|=9$, simple, $3$-connected, bipartite, triangle-free, $3$-regular).
- **Precoloring:** $E^r = \emptyset$, $E^g = \emptyset$ ($U = E(K_{3,3})$).
- **Forbidden graph:** $A = P_4$ (path on $4$ vertices, $3$ edges).

**Properties (verified exhaustively in `verify.py`):**
- Because $K_{3,3}$ is triangle-free, a $P_4$-free subgraph is a star forest.
- For $(r,g) = (4,3)$, the coloring $R = \{(0,3),(0,4),(1,5),(2,5)\}$ (two disjoint $K_{1,2}$ stars) and $G = \{(0,5),(1,3),(2,4)\}$ (a matching of size $3$) avoids monochromatic $P_4$.
- For $(r,g) = (4,4)$, every $(4,4)$-coloring of $K_{3,3}$ contains a monochromatic $P_4$: any $4$-edge star forest in $K_{3,3}$ is two disjoint $K_{1,2}$'s with one center on each side (unique up to automorphism, e.g. $R$ above), and the remaining $5$ edges form $C_4 \sqcup K_2$, whose maximum star forest has size $3$ (at most $2$ edges in $C_4$ plus the $K_2$).
- Thus **$c = 4 + 4 = 8$ (even, strictly less than $|E(K_{3,3})| = 9$)**. Also $K_{3,3} \to P_4$ on all $2^9$ complete $2$-colorings.
- Exhaustive minimax search over $G_{\text{Avoid-Ramsey}}(K_{3,3}, P_4, \emptyset, \emptyset)$ establishes that **Green (second player) has a winning strategy**, contradicting `open:geven`.

---

## Instance 3 (Precolored Clique $A = K_3$, Opposite Parity: $c = 3$ Odd, Red Wins)

- **Graph:** $V = \{0,1,2,3,4,5\}$, $|E(H_6)| = 8$ (simple, connected):
  - $E^r = \{(0,1)\}$,
  - $E^g = \{(1,3), (2,3), (0,4), (2,4)\}$ (the path $1-3-2-4-0$, hence $K_3$-free),
  - $U = \{(1,2), (0,2), (2,5)\}$ ($|U| = 3$).
- **Forbidden graph:** $A = K_3$ (triangle, as in Sim).

**Exact computation of $c$:**
- $(E^r, E^g)$ contains no monochromatic $K_3$.
- For $(r,g) = (1,1)$, setting $R = \{(1,2)\}$ and $G = \{(2,5)\}$ yields red subgraph $\{(0,1),(1,2)\}$ ($P_3$) and green subgraph $\{(1,3),(2,3),(0,4),(2,4),(2,5)\}$ (a tree), both $K_3$-free.
- For $(r,g) = (2,1)$, exactly one edge of $U$ is green. If $(1,2)$ is green, green contains triangle $\{1,2,3\}$; if $(0,2)$ is green, green contains triangle $\{0,2,4\}$; otherwise $(2,5)$ is green and both $(1,2),(0,2)$ are red, giving red triangle $\{0,1,2\}$. (The same case split shows $(H_6, E^r, E^g) \to K_3$ on all $2^3 = 8$ complete extensions of $U$.)
- Thus **$c = 2 + 1 = 3$ (odd)**.

**Explicit winning strategy for Red (first player):**
- **Turn 1 (Red):** Color $(2,5)$ red. The red subgraph is $\{(0,1), (2,5)\}$ ($2K_2$), which is $K_3$-free, so the move is legal.
- **Turn 2 (Green):** Only $(1,2)$ and $(0,2)$ remain. Coloring $(1,2)$ green creates green triangle $\{1,2,3\}$; coloring $(0,2)$ green creates green triangle $\{0,2,4\}$. Green has no legal move and loses immediately.

Hence **Red (first player) wins**, contradicting `open:geven` ($c = 3$ is odd).

---

## Verification

Run `.venv/bin/python -B -W error -u targets/slany-cs9911004-avoid-ramsey-parity/verify.py`. It uses exact integer bitmask arithmetic only (zero floats, zero divisions, zero external dependencies), independently checks simplicity/connectivity, precoloring validity, complete arrowing $(G,E^r,E^g) \to A$, exact $c$ (with $(c-1)$ witness verification), $c_{\mathrm{lit}} = 0$, full minimax outcomes, and the explicit paw pairing strategy, printing `PASS` and exiting `0`.

## Non-Claims

This disproof settles only Open Problem `open:geven` (`dbai-tr-99-34.tex` L2336–L2346). It does **not** settle `open:even` (L2320–L2324, concerning $G_{\text{Avoid-Ramsey}}(K_k, K_n, \emptyset, \emptyset)$ with $k = R(n,n)$) or any of the complexity conjectures in `cs/9911004v1` (L2365–L2431).

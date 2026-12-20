# Disproof of Adamus's Degree-Sum Conjecture for Long Cycles (`0711.4394`)

**Target:** Conjecture `\ref{conj:long-cycles}` in Janusz Adamus, *"A note on a degree sum condition for long cycles in graphs"*, `arXiv:0711.4394v1` (28 Nov 2007) / `v2` (30 Nov 2007, **19.1 yrs**), §1 L40–48.

**Answer:** **FALSE — unconditionally disproved.** We exhibit four explicit finite simple $2$-connected non-bipartite counterexamples at $(n, k) = (6, 2), (8, 3), (9, 4), (11, 5)$, covering both parities of $n$ and $L = n - k$:
- **$G_6$** ($n = 6, k = 2, L = 4$, minimum possible order): $d(x)+d(y) \ge 4$, no $C_4$ (cycles $\{3, 5, 6\}$).
- **$H(4,1)$** ($n = 8, k = 3, L = 5$): $d(x)+d(y) \ge 5$, no $C_5$ (cycles $\{3, 4, 6, 7, 8\}$).
- **$G_{4,2}$** ($n = 9, k = 4, L = 5$): **strictly beats** the degree-sum bound with $d(x)+d(y) \ge 6 > 5$, no $C_5$ (cycles $\{3, 4, 6, 7, 8, 9\}$).
- **$H(5,2)$** ($n = 11, k = 5, L = 6$): $d(x)+d(y) \ge 6$, no $C_6$ (cycles $\{3, 4, 5, 7, 8, 9, 10, 11\}$).

---

## Theorem 1 (Smallest Counterexample: $n = 6, k = 2, L = 4$)

Let $G_6 = (V, E)$ be the simple undirected graph on $V = \{0, 1, 2, 3, 4, 5\}$ obtained from the $6$-cycle $(0, 1, 3, 4, 2, 5, 0)$ by adding the single chord $(1, 5)$:
$$E(G_6) = \{(0,1), (0,5), (1,3), (1,5), (2,4), (2,5), (3,4)\}.$$
Then $G_6$ satisfies every hypothesis of Conjecture `\ref{conj:long-cycles}` with $n = 6$ and $k = 2$, yet contains no cycle of length $n - k = 4$.

### Proof

1. **Order, parameter, and non-bipartiteness.** We have $n = 6 \ge 3$, $n \notin \{5, 7\}$, and $k = 2 < 6/2 = 3$. Moreover, $L = n - k = 4$ is even (and $G_6$ is not bipartite since $\{0, 1, 5\}$ induces a triangle), so the bipartite-odd exception does not apply.
2. **$2$-connectedness.** $G_6$ contains the spanning $6$-cycle $(0, 1, 3, 4, 2, 5, 0)$, so deleting any single vertex leaves a connected graph (containing a spanning path on the other $5$ vertices).
3. **Degree-sum condition.** The degrees are $d(0) = d(2) = d(3) = d(4) = 2$ and $d(1) = d(5) = 3$. Hence $d(x) + d(y) \ge 2 + 2 = 4 = n - k$ for every pair of distinct vertices $x, y$ (in particular, for every non-adjacent pair).
4. **No $4$-cycle.** Delete vertex $5$: the remaining graph $G_6 - 5$ is the $5$-vertex path $0 - 1 - 3 - 4 - 2$, which is acyclic. Therefore every cycle $C$ in $G_6$ must contain vertex $5$ and two of its three neighbors $N(5) = \{0, 1, 2\}$, together with the unique path between those two neighbors in the path $0 - 1 - 3 - 4 - 2$:
   - Between $0$ and $1$: edge $0 - 1$ (length $1$), giving a cycle of length $1 + 2 = 3$.
   - Between $1$ and $2$: path $1 - 3 - 4 - 2$ (length $3$), giving a cycle of length $3 + 2 = 5$.
   - Between $0$ and $2$: path $0 - 1 - 3 - 4 - 2$ (length $4$), giving a cycle of length $4 + 2 = 6$.
   Thus the cycle lengths of $G_6$ are precisely $\{3, 5, 6\}$, and $G_6$ contains no $4$-cycle. $\square$

*(Minimality note: for non-degenerate $k \ge 0, n - k \ge 3$ and $n \in \{3, 4\}$, $k < n/2$ implies $k \le 1$, which holds by Ore's theorem [$k = 0$] and Adamus's Proposition `\ref{prop:conj-holds}` [$k = 1$], while $n \in \{5, 7\}$ are excluded by the conjecture. Thus $n = 6$ is the smallest possible order of a counterexample.)*

---

## Theorem 2 (Additional Counterexamples for $k = 3, 4, 5$, Including Strict Inequality)

The following three simple graphs also refute Conjecture `\ref{conj:long-cycles}`:

### (a) $H(4, 1)$ at $(n, k, L) = (8, 3, 5)$ (odd $L$, non-bipartite)
On $V = \{0, 1, 2, 3, 4, 5, 6, 7\}$, take two copies of $K_4 - e$ sharing vertex $0$:
- $B_1 = \{0, 1, 2, 3\}$ with missing edge $(0, 1)$ (edges $(0,2),(0,3),(1,2),(1,3),(2,3)$);
- $B_2 = \{0, 4, 5, 6\}$ with missing edge $(0, 4)$ (edges $(0,5),(0,6),(4,5),(4,6),(5,6)$);
- and the path $1 - 7 - 4$ (edges $(1,7),(4,7)$).

- **Hypotheses:** $n = 8 \notin \{5, 7\}$, $k = 3 < 8/2 = 4$, $L = 5$. $H(4,1)$ is not bipartite since $\{0, 2, 3\}$ is a triangle.
- **$2$-connectedness:** Deleting $0$ leaves the two triangles $\{1,2,3\}$ and $\{4,5,6\}$ linked by $1 - 7 - 4$; deleting $7$ leaves $B_1 \cup B_2$ sharing $0$; deleting $1$ leaves the triangle $\{0,2,3\}$ attached via $0$ to $B_2$ with $7$ attached to $4$ (and symmetrically for $4$); deleting $2$ leaves the spanning path $7 - 1 - 3 - 0 - 5 - 6 - 4$ (and symmetrically for $3, 5, 6$).
- **Degree-sum condition:** $d(0) = 4$, $d(1) = d(2) = d(3) = d(4) = d(5) = d(6) = 3$, and $d(7) = 2$. Every non-neighbor of $7$ lies in $\{0, 2, 3, 5, 6\}$ and has degree $\ge 3$, so $d(7) + d(x) \ge 2 + 3 = 5 = L$. Every other pair of distinct vertices has degree sum $\ge 3 + 3 = 6 > 5$.
- **No $5$-cycle:** Let $C$ be any cycle in $H(4,1)$.
  - If $7 \notin V(C)$, then since $0$ is a cut vertex of $H(4,1) - 7$, $C$ lies entirely inside $B_1$ or entirely inside $B_2$, so $|V(C)| \le 4 < 5$.
  - If $7 \in V(C)$, then since $d(7) = 2$, $C$ contains the subpath $1 - 7 - 4$ of length $2$. In $H(4,1) - 7$, every path from $1$ to $4$ passes through the cut vertex $0$, splitting into a $1$-$0$ path in $B_1$ and a $0$-$4$ path in $B_2$. Because $(0,1) \notin E$ and $(0,4) \notin E$, each segment has length at least $2$, so $|V(C)| \ge 2 + 2 + 2 = 6 > 5$.

### (b) $G_{4, 2}$ at $(n, k, L) = (9, 4, 5)$ (strictly beats the degree-sum bound: $6 > 5$)
Obtain $G_{4,2}$ from $H(4,1)$ by adding vertex $8$ adjacent to $\{1, 4, 7\}$ (so $V = \{0, \dots, 8\}$ and $E(G_{4,2}) = E(H(4,1)) \cup \{(1,8),(4,8),(7,8)\}$; equivalently, $W = \{7,8\}$ induces $K_2$ joined to both $1$ and $4$).

- **Hypotheses:** $n = 9 \notin \{5, 7\}$, $k = 4 < 9/2$, $L = 5$, and $\{0, 2, 3\}$ is a triangle (non-bipartite).
- **$2$-connectedness:** $H(4,1)$ is $2$-connected, and vertex $8$ has degree $3$, so removing any vertex leaves a connected graph.
- **Degree-sum condition:** $d(0) = d(1) = d(4) = 4$ and $d(2) = d(3) = d(5) = d(6) = d(7) = d(8) = 3$. Hence $d(x) + d(y) \ge 3 + 3 = 6 > 5 = n - k$ for **every** pair of distinct vertices.
- **No $5$-cycle:** Let $C$ be any cycle in $G_{4,2}$.
  - If $C$ avoids $\{7, 8\}$, it lies inside $B_1$ or $B_2$, so $|V(C)| \le 4$.
  - If $C$ lies inside $B_3 := \{1, 4, 7, 8\}$, then $|V(C)| \le |B_3| = 4$.
  - Otherwise $C$ meets both $\{7, 8\}$ and $B_1 \cup B_2$. Since $\{1, 4\}$ separates $\{7, 8\}$ from $(B_1 \cup B_2) \setminus \{1, 4\}$, $C$ decomposes into a $1$-$4$ path inside $B_3$ meeting $\{7, 8\}$ (length $\ge 2$) and a $1$-$4$ path inside $B_1 \cup B_2$ (which passes through $0$, splitting into a $1$-$0$ path in $B_1$ and a $0$-$4$ path in $B_2$, each of length $\ge 2$ since $(0,1),(0,4) \notin E$). Thus $|V(C)| \ge 2 + 2 + 2 = 6 > 5$.

### (c) $H(5, 2)$ at $(n, k, L) = (11, 5, 6)$ (odd $n$, even $L$)
On $V = \{0, \dots, 10\}$, take two copies of $K_5 - e$ sharing vertex $0$:
- $B_1 = \{0, 1, 2, 3, 4\}$ with missing edge $(0, 1)$;
- $B_2 = \{0, 5, 6, 7, 8\}$ with missing edge $(0, 5)$;
- and the path $1 - 9 - 10 - 5$ (edges $(1,9),(9,10),(10,5)$).

- **Hypotheses:** $n = 11 \notin \{5, 7\}$, $k = 5 < 11/2$, $L = 6$ (even; and $\{0, 2, 3\}$ is a triangle).
- **$2$-connectedness:** Deleting $0$ leaves $K_4$ on $\{1,2,3,4\}$ and $K_4$ on $\{5,6,7,8\}$ linked by $1 - 9 - 10 - 5$; deleting $9$ (symm. $10$) leaves $B_1 \cup B_2$ sharing $0$ with $10$ attached to $5$; deleting $1$ (symm. $5$) leaves $K_4$ on $\{0,2,3,4\}$ joined at $0$ to $B_2$ with path $9 - 10 - 5$ attached at $5$; deleting any $x \in \{2,3,4,6,7,8\}$ leaves the remaining $K_4 - e$ connected and still containing $0$ and its endpoint of $1 - 9 - 10 - 5$.
- **Degree-sum condition:** $d(0) = 6$, $d(1) = \dots = d(8) = 4$, and $d(9) = d(10) = 2$. Because $(9, 10)$ is an edge, any non-adjacent pair contains at most one vertex of $\{9, 10\}$, so $d(x) + d(y) \ge 2 + 4 = 6 = n - k$.
- **No $6$-cycle:** Let $C$ be any cycle in $H(5,2)$.
  - If $C$ avoids $\{9, 10\}$, then since $0$ separates $B_1 \setminus \{0\}$ from $B_2 \setminus \{0\}$, $C$ lies inside $B_1$ or $B_2$, so $|V(C)| \le 5 < 6$.
  - If $C$ meets $\{9, 10\}$, then since $d(9) = d(10) = 2$, $C$ contains the path $1 - 9 - 10 - 5$ of length $3$. The complementary $1$-$5$ path lies in $B_1 \cup B_2$ and must pass through $0$, splitting into a $1$-$0$ path in $B_1$ and a $0$-$5$ path in $B_2$. Since $(0,1),(0,5) \notin E$, each has length at least $2$, giving $|V(C)| \ge 3 + 2 + 2 = 7 > 6$. $\square$

---

## Computational Verification (`verify.py`)

`targets/adamus-0711.4394-long-cycle-conjecture/verify.py` (pure stdlib, zero float/complex/`ast.Div`/`ast.Pow`/`pow`, with AST self-audit) independently verifies all hypotheses ($2$-connectivity, exact non-adjacent degree-sum bounds, non-bipartiteness, $2k < n$, $n \ge 3, n \notin \{5,7\}$) and enumerates the **exact** set of all simple cycle lengths for $G_6$, $H(4,1)$, $G_{4,2}$, and $H(5,2)$ (confirming $n - k$ is absent from each), plus minimality checks on $C_5, C_7$ and a positive sanity check on $G_6$ at $k = 1$ ($L = 5 \in \{3, 5, 6\}$).

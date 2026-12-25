# Counterexample to Conjecture B (Adamus & Adamus, *DMTCS* 11:2, 2009)

We disprove **Conjecture B** (p. 58 of *DMTCS* Vol. 11:2, 2009, `doi:10.46298/dmtcs.459`):

> Let $G$ be a balanced bipartite graph of order $2n$ and minimal degree $\delta(G) \ge r \ge 1$, where $n \ge 2k + 2r$ and $k \in \mathbb{Z}$. If $\|G\| > n(n - k - r) + r(k + r)$, then $G$ contains a cycle of length $2n - 2k$.

## Infinite Family $G(n, k, r)$

Let $r \ge 2$, $k \ge r$, and $n \ge 2k + 2r$ be any integers. Partition disjoint vertex sets $X$ and $Y$ of size $n$ each into
$$X = A \cup B, \qquad Y = C \cup D,$$
with cardinalities
$$|A| = k + 1, \qquad |B| = n - k - 1, \qquad |C| = r, \qquad |D| = n - r.$$
Notice that all four parts are nonempty (indeed $|A| \ge 3$, $|C| \ge 2$, $|B| \ge k + 2r - 1 \ge 5$, and $|D| \ge 2k + r \ge 6$). Fix a distinguished vertex $y_0 \in C$, and define the simple undirected bipartite graph $G = G(n, k, r) = (X, Y; E)$ with edge set
$$E(G) := \{xy : x \in A,\, y \in C\} \;\cup\; \{xy : x \in B,\, y \in D\} \;\cup\; \{xy_0 : x \in B\}.$$

## Verification of All Hypotheses of Conjecture B

1. **Simple, connected, balanced bipartite graph of order $2n$:**
   Every edge has one endpoint in $X$ and one endpoint in $Y$, and the three edge families are pairwise disjoint (since $A \cap B = \emptyset$ and $C \cap D = \emptyset$), so $G$ is simple and bipartite with $|X| = (k + 1) + (n - k - 1) = n$ and $|Y| = r + (n - r) = n$. Moreover, $G$ is connected: every vertex of $X = A \cup B$ is adjacent to $y_0$, every vertex of $C \setminus \{y_0\}$ is adjacent to all of $A \neq \emptyset$, and every vertex of $D$ is adjacent to all of $B \neq \emptyset$.

2. **Parameter inequalities:**
   By construction, $r \ge 2 \ge 1$, $k \ge r \ge 2$ (so $k \in \mathbb{Z}$ and $0 \le k < n/2$), and $n \ge 2k + 2r$.

3. **Minimum degree $\delta(G) = r \ge r$:**
   Computing the degree of every vertex by part:
   - For $x \in A$: $N_G(x) = C$, so $d_G(x) = |C| = r$.
   - For $x \in B$: $N_G(x) = D \cup \{y_0\}$, so $d_G(x) = |D| + 1 = n - r + 1 \ge 2k + r + 1 > r$.
   - For $y \in C \setminus \{y_0\}$: $N_G(y) = A$, so $d_G(y) = |A| = k + 1 \ge r + 1 > r$.
   - For $y = y_0$: $N_G(y_0) = A \cup B = X$, so $d_G(y_0) = n \ge 2k + 2r > r$.
   - For $y \in D$: $N_G(y) = B$, so $d_G(y) = |B| = n - k - 1 \ge k + 2r - 1 > r$.

   Since $A \neq \emptyset$, we have $\delta(G) = r$.

4. **Strict edge-count inequality $\|G\| > n(n - k - r) + r(k + r)$:**
   Because $A \times C$, $B \times D$, and $B \times \{y_0\}$ are pairwise disjoint,
   $$\begin{aligned}
   \|G\| &= |A|\cdot |C| + |B|\cdot (|D| + 1) \\
         &= (k + 1)r + (n - k - 1)(n - r + 1) \\
         &= kr + r + n^2 - nr + n - nk + kr - k - n + r - 1 \\
         &= n^2 - nk - nr + 2kr + 2r - k - 1.
   \end{aligned}$$
   Comparing with the Conjecture B threshold $T(n, k, r) := n(n - k - r) + r(k + r) = n^2 - nk - nr + kr + r^2$:
   $$\begin{aligned}
   \|G\| - T(n, k, r) &= (2kr + 2r - k - 1) - (kr + r^2) \\
                      &= kr - k - r^2 + 2r - 1 \\
                      &= (r - 1)(k - r + 1).
   \end{aligned}$$
   Since $r \ge 2$ and $k \ge r$, we have $r - 1 \ge 1$ and $k - r + 1 \ge 1$, so $\|G\| - T(n, k, r) \ge 1 > 0$.

## Proof That $G(n, k, r)$ Contains No Cycle of Length $2n - 2k$ (or Longer)

Consider the graph $G - y_0$. There is no edge joining $V_1 := A \cup (C \setminus \{y_0\})$ to $V_2 := B \cup D$, since:
- edges in $A \times C$ have endpoints in $A$ and $C$ (so in $G - y_0$, both lie in $V_1$),
- edges in $B \times D$ have both endpoints in $V_2$, and
- edges in $B \times \{y_0\}$ are deleted when $y_0$ is removed.

Therefore, $y_0$ is a cut-vertex of $G$. Let $L$ be any simple cycle in $G$. Then $L$ cannot contain both a vertex of $V_1$ and a vertex of $V_2$: otherwise, deleting $y_0$ from $L$ would leave a single path (or cycle) containing vertices of both $V_1$ and $V_2$, contradicting the fact that no edge connects $V_1$ and $V_2$ in $G - y_0$. Hence either
$$V(L) \subseteq V_1 \cup \{y_0\} = A \cup C \qquad\text{or}\qquad V(L) \subseteq V_2 \cup \{y_0\} = B \cup D \cup \{y_0\}.$$
Since $G$ is bipartite, every cycle alternates between $X$ and $Y$, so $|V(L)| = 2|V(L) \cap X| = 2|V(L) \cap Y|$.

- **Case 1 ($V(L) \subseteq A \cup C$):** $|V(L) \cap Y| \le |C| = r$, so $|V(L)| \le 2r$. Since $n \ge 2k + 2r$ and $k \ge 2$, we have $n - k \ge k + 2r > r$, so $|V(L)| \le 2r < 2(n - k) = 2n - 2k$.
- **Case 2 ($V(L) \subseteq B \cup D \cup \{y_0\}$):** $|V(L) \cap X| \le |B| = n - k - 1$, so
  $$|V(L)| \le 2(n - k - 1) = 2n - 2k - 2 < 2n - 2k.$$

In both cases, $|V(L)| \le 2n - 2k - 2 < 2n - 2k$. Thus $G(n, k, r)$ contains no cycle of length $2n - 2k$ (indeed, no cycle of length $\ge 2n - 2k$). (Moreover, $G[B \cup D \cup \{y_0\}] = K_{n-k-1,\, n-r+1}$ with $n - r + 1 > n - k - 1$, so the exact circumference of $G(n, k, r)$ is $2n - 2k - 2$.) $\blacksquare$

## Concrete Minimal Instance: $G(8, 2, 2)$

Take $r = 2$, $k = 2$, $n = 8 = 2k + 2r$ (order $2n = 16$):
- $A = \{0, 1, 2\}$ ($|A| = 3$), $B = \{3, 4, 5, 6, 7\}$ ($|B| = 5$),
- $C = \{8, 9\}$ with $y_0 = 8$ ($|C| = 2$), $D = \{10, 11, 12, 13, 14, 15\}$ ($|D| = 6$).
- Degrees: $d(0)=d(1)=d(2)=2$; $d(3)=\dots=d(7)=7$; $d(8)=8$; $d(9)=3$; $d(10)=\dots=d(15)=5$. Thus $\delta(G) = 2 = r$.
- Edge count: $\|G\| = 3 \cdot 2 + 5 \cdot 7 = 41 > 40 = 8(8 - 2 - 2) + 2(2 + 2)$.
- Maximum cycle length: $10 < 12 = 2n - 2k$. In particular, $G(8, 2, 2)$ contains $C_{10}$ (e.g., $3\text{–}8\text{–}4\text{–}10\text{–}5\text{–}11\text{–}6\text{–}12\text{–}7\text{–}13\text{–}3$) and contains **no** $C_{12}$, $C_{14}$, or $C_{16}$.

*(Remark on $k = 1$ and $r = 1$.)* The excess formula $(r - 1)(k - r + 1)$ vanishes when $r = 1$ and is $\le 0$ when $k = 1$ and $r \ge 2$, which explains why this family does not contradict Theorem 1.4 ($k = 0$) or Theorem B ($k = 1$). Also note that $G(n, k, r)$ has cut-vertex $y_0$, so it is $1$-connected (not $2$-connected); Conjecture B as stated on p. 58 (like Theorem B on p. 61) does not assume $2$-connectedness.

*(Note on relation to Example 3.4, p. 61.)* The graph $G(n, k, r)$ has the same cut-vertex architecture as Example 3.4 (which had $|A| = |D| = k + 1$, $|B| = |C| = n - k - 1$ for $r = 1$ and $k + 3 \le n \le 2k + 1$), except that keeping $|C| = r$ and $|A| = k + 1$ makes it work for *all* $n \ge 2k + 2r$ whenever $r \ge 2$ and $k \ge r$.

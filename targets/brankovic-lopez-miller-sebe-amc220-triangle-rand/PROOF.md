# Proof: Infinite Family Achieving $T' = T + \Delta' - 2$ in Algorithm 1

- **Problem:** Ljiljana Brankovic, Nacho López, Mirka Miller, and Francesc Sebé, *"Triangle randomization for social network data anonymization"*, *Ars Mathematica Contemporanea* **7**(2) (2014), 461–477 (`doi:10.26493/1855-3974.220.34c`, `amc:220`, `CorpusId:53067350`), §2, p. 465 (PDF p. 5), Problem 2.2.
- **Outcome:** **`proved` (answer: YES)** — there exists an explicit infinite family $\{G_k\}_{k \ge 3}$ of finite, simple, $2$-connected graphs with $\delta(G_k) = 2$ and arbitrarily large triangle count $T = k - 1$ that Algorithm 1 (p. 464) perturbs (with strictly positive probability) to a simple connected graph $G'_k = (G_k - \{a_{k-1} b_{k-1}\}) + uv$ with maximum degree $\Delta' = k + 1$ and $T' = 2k - 2 = T + \Delta' - 2$.

> **Disclaimer:** This proof and its accompanying verification script are **not externally peer-reviewed and not formalized in Lean 4**.

---

## Construction

For every integer $k \ge 3$, define the undirected simple graph $G_k = (V_k, E_k)$ on $|V_k| = 3k$ vertices:
$$V_k = \{u, v\} \cup \{w_1, \dots, w_k\} \cup \{a_1, \dots, a_{k-1}\} \cup \{b_1, \dots, b_{k-1}\}.$$
Setting $a_0 := w_1$, define the edge set $E_k$ (size $|E_k| = 5k - 2$) as the union of three pairwise disjoint sets:
1. the edges of $K_{2, k}$ between $\{u, v\}$ and $\{w_1, \dots, w_k\}$: $\{uw_j, vw_j : 1 \le j \le k\}$ ($2k$ edges);
2. the edges of a chain of $k - 1$ triangles $\Delta_i = (a_{i-1}, a_i, b_i)$ for $1 \le i \le k - 1$: $\{a_{i-1} a_i,\, a_{i-1} b_i,\, a_i b_i : 1 \le i \le k - 1\}$ ($3k - 3$ edges);
3. one closing edge $a_{k-1} w_2$ ($1$ edge).

All pairs of endpoints are distinct and no edge appears in more than one set (as $w_1 \neq w_2$ and $a_i, b_i \notin \{u, v, w_1, \dots, w_k\}$ for $i \ge 1$), so $G_k$ is a finite simple graph.

*(Remark on $\Delta = \Delta'$: $G_3$ already satisfies $\Delta(G_3) = \Delta(G'_3) = 4$. For arbitrary $k \ge 4$, define $H_k$ from $G_k$ by adding $k - 2$ new vertices $z_1, \dots, z_{k-2}$ each adjacent only to the nonadjacent vertices $w_2$ and $w_3$ — i.e., length-$2$ ears on distinct vertices. Then $H_k$ stays simple and $2$-connected with $|V(H_k)| = 4k - 2$, $|E(H_k)| = 7k - 6$, $\delta(H_k) = 2$, $T(H_k) = k - 1$, $\deg(w_2) = 3 + (k - 2) = k + 1$, $\deg(w_3) = 2 + (k - 2) = k$, and $\Delta(H_k) = \Delta(H'_k) = k + 1$.)*

---

## Proof of All Properties

### 1. Exact Triangle Count: $T = k - 1$
The sets $\{u, v\}$ and $\{w_1, \dots, w_k\}$ are both independent, and neither $u$ nor $v$ has any neighbor in $\{a_1, \dots, a_{k-1}, b_1, \dots, b_{k-1}\}$. Hence no triangle of $G_k$ contains $u$ or $v$, so every triangle lies in the induced subgraph on $\{w_1, w_2, a_1, \dots, a_{k-1}, b_1, \dots, b_{k-1}\}$.

In this subgraph:
- Each $b_i$ ($1 \le i \le k - 1$) has degree $2$, with adjacent neighbors $a_{i-1}$ and $a_i$, so $b_i$ belongs to exactly one triangle, namely $\Delta_i = (a_{i-1}, a_i, b_i)$.
- Removing $\{b_1, \dots, b_{k-1}\}$ leaves the induced path $w_1 = a_0 - a_1 - \dots - a_{k-1} - w_2$, which contains no triangles.

Therefore, the triangles of $G_k$ are precisely $\Delta_1, \dots, \Delta_{k-1}$, and $T = k - 1$ (growing arbitrarily large as $k \to \infty$).

### 2. Degrees and $2$-Connectivity
The vertex degrees in $G_k$ are:
- $\deg_{G_k}(u) = \deg_{G_k}(v) = k$;
- $\deg_{G_k}(w_1) = 4$ (neighbors $u, v, a_1, b_1$), $\deg_{G_k}(w_2) = 3$ (neighbors $u, v, a_{k-1}$), and $\deg_{G_k}(w_j) = 2$ for $3 \le j \le k$;
- $\deg_{G_k}(a_i) = 4$ for $1 \le i \le k - 2$ (neighbors $a_{i-1}, b_i, a_{i+1}, b_{i+1}$), and $\deg_{G_k}(a_{k-1}) = 3$ (neighbors $a_{k-2}, b_{k-1}, w_2$);
- $\deg_{G_k}(b_i) = 2$ for $1 \le i \le k - 1$ (neighbors $a_{i-1}, a_i$).

Thus $\delta(G_k) = 2$. Moreover, $G_k$ is $2$-connected: $K_{2, k}$ is $2$-connected for $k \ge 3$, and the remaining subgraph forms an ear $w_1 - a_1 - \dots - a_{k-1} - w_2$ joining distinct vertices $w_1, w_2$ of $K_{2, k}$, to which each $b_i$ is attached as an ear of length $2$ joining distinct vertices $a_{i-1}, a_i$. Since adding an ear between distinct existing vertices preserves $2$-connectivity, $G_k$ is $2$-connected.

### 3. Positive-Probability Execution of Algorithm 1 Producing $G'_k = (G_k - \{a_{k-1} b_{k-1}\}) + uv$
Recall Algorithm 1 (p. 464 of Brankovic–López–Miller–Sebé 2014):
- Line 1 sets $T = \mathrm{NumTriangles}(G_k) = k - 1$.
- **Round 1 (lines 2–12):** While $\mathrm{NumTriangles}(G) > 0$, select a triangle $(v_i, v_j, v_k)$ at random, choose $b \in \{0, 1, 2\}$ uniformly at random, and remove $(v_j, v_k)$ if $b = 0$, $(v_i, v_k)$ if $b = 1$, or $(v_i, v_j)$ if $b = 2$.
  Consider the $k - 1$ iterations that, for $i = 1, \dots, k - 1$, sample triangle $\Delta_i = (a_{i-1}, a_i, b_i)$ and choose the value of $b$ removing edge $a_i b_i$ (e.g., $b = 0$ for $(v_i, v_j, v_k) = (a_{i-1}, a_i, b_i)$; regardless of vertex ordering, uniform $b \in \{0, 1, 2\}$ assigns probability $1/3$ to removing $a_i b_i$).
  After these $k - 1$ deletions, every $b_i$ has degree $1$ (adjacent only to $a_{i-1}$), and deleting all $b_i$ leaves the path $w_1 - a_1 - \dots - a_{k-1} - w_2$ attached to bipartite $K_{2, k}$, which is triangle-free. Hence $\mathrm{NumTriangles}(G) = 0$ and Round 1 terminates.
- **Round 2 (lines 13–27):** While $\mathrm{NumTriangles}(G) < T = k - 1$, select an edge $(v_i, v_j)$ at random, choose $b \in \{0, 1\}$ uniformly at random, pick a random neighbor $v_k$ of $v_i$ (if $b = 0$) or of $v_j$ (if $b = 1$), and if $v_k$ is distinct from and nonadjacent to the other endpoint, add the closing edge.
  - For each $i = 1, \dots, k - 2$ ($k - 2$ iterations): prior to iteration $i$, the triangle count is $i - 1 < k - 1 = T$, edge $a_{i-1} a_i$ is present, $b_i$ is a neighbor of $a_{i-1}$, $b_i \neq a_i$, and $a_i b_i$ is absent. With strictly positive probability, Algorithm 1 selects edge $a_{i-1} a_i$, chooses the branch expanding from $a_{i-1}$ (e.g., $b = 0$ for $(v_i, v_j) = (a_{i-1}, a_i)$), and selects $v_k = b_i$, executing $\mathrm{AddEdge}(G, (a_i, b_i))$. Because $a_{i-1}$ is the sole neighbor of $b_i$ prior to this addition, adding $a_i b_i$ creates exactly one triangle ($\Delta_i$), raising the triangle count from $i - 1$ to $i$.
  - After these $k - 2$ iterations, the current graph is $G''_k = G_k - \{a_{k-1} b_{k-1}\}$, which has $T'' = k - 2 = T - 1 < T$ triangles.
  - On the $(k - 1)$-st (final) iteration, edge $u w_1$ is present, $v$ is a neighbor of $w_1$, $v \neq u$, and $uv \notin E(G''_k)$. With strictly positive probability, Algorithm 1 selects edge $u w_1$, chooses the branch expanding from $w_1$ (e.g., $b = 1$ for $(v_i, v_j) = (u, w_1)$), and selects $v_k = v$, executing $\mathrm{AddEdge}(G, (u, v))$ and producing $G'_k = G''_k + uv = (G_k - \{a_{k-1} b_{k-1}\}) + uv$.

### 4. Exact Extremal Count: $T' = T + \Delta' - 2$
In $G''_k = G_k - \{a_{k-1} b_{k-1}\}$, the neighborhoods of $u$ and $v$ are identical:
$$N''(u) = N''(v) = \{w_1, \dots, w_k\}.$$
Hence adding edge $uv$ creates exactly
$$T^{uv} = |N''(u) \cap N''(v)| = k$$
new triangles, giving
$$T' = T'' + T^{uv} = (k - 2) + k = 2k - 2.$$
Since $2k - 2 \ge k - 1 = T$ (for all $k \ge 1$), the `while` condition on line 13 fails and Algorithm 1 terminates returning $G'_k$ (which is simple and connected, with $|E(G'_k)| = |E(G_k)| = 5k - 2$, $\deg_{G'_k}(a_{k-1}) = 2$, and $\deg_{G'_k}(b_{k-1}) = 1$).

In $G'_k$, the degrees of $u$ and $v$ become $k + 1$, $\deg_{G'_k}(a_{k-1}) = 2$, $\deg_{G'_k}(b_{k-1}) = 1$, and every other vertex retains its degree from $G_k$ (at most $4 \le k + 1$ since $k \ge 3$). Thus $\Delta' = k + 1$, and
$$T + \Delta' - 2 = (k - 1) + (k + 1) - 2 = 2k - 2 = T'.$$
This also realizes every extremal equality from the proof of Proposition 2.1 (p. 465): $T'' = T - 1$ and $T^{uv} = |N''(u) \cap N''(v)| = |N''(u)| = |N''(v)| = \Delta' - 1 = k$.

*(For the variant $H_k$ with $k \ge 4$: each vertex $z_r$ has degree $2$ and nonadjacent neighbors $w_2, w_3$, so it participates in no triangles and leaves $T = k - 1$, $T'' = k - 2$, $T^{uv} = k$, and $T' = 2k - 2$ unchanged while ensuring $\Delta(H_k) = \Delta(H'_k) = k + 1$, so $T' = T + \Delta' - 2$ holds with unchanged maximum degree.)* $\square$

---

## Computational Verification

Running `.venv/bin/python -B -W error -u targets/brankovic-lopez-miller-sebe-amc220-triangle-rand/verify.py` (strict pure-integer arithmetic, zero floats/division/modulo/power operators; exit `0`, `0.071s` total) yields:

```text
AST_OK imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] augops=[] unops=[] fconsts=0 cconsts=0 open_calls=1
FAMILY_GK_OK k=3..25 count=23 T=k-1 delta_prime=k+1 T_prime=2k-2 in_2conn=True out_conn=True
FAMILY_HK_OK k=4..25 count=22 delta_in=delta_prime=k+1 T_prime=2k-2 in_2conn=True out_conn=True
ALL_CHECKS_PASSED
```

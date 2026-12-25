# $O(n \log n)$-Time, $O(n)$-Space Bounds Consistency for $\mathrm{SoftAllDiff}^{\min}_V$

This resolves the open question posed in Section 3.1 (p. 102) of Hebrard, Marx, O'Sullivan, and Razgon (2011), *Soft Constraints of Difference and Equality*, *Journal of Artificial Intelligence Research* 41 (2011) 97–130 ([TARGET.md](TARGET.md)).

## 1. Problem Formulation and Matching Equivalence

We are given $n$ variables $X = \{X_1, \dots, X_n\}$ with nonempty integer interval domains $D(X_i) = [l_i, u_i] = \{v \in \mathbb{Z} : l_i \le v \le u_i\}$ ($l_i \le u_i$) and a cost variable $N$ with nonempty integer interval domain $D(N) = [l_N, u_N]$ ($l_N \le u_N$). The constraint is
$$\mathrm{SoftAllDiff}^{\min}_V(X, N) \iff N \ge n - |\{v \in \mathbb{Z} : \exists i \in [n],\, X_i = v\}|.$$
Define the convex bipartite graph $G = (X, \mathbb{Z}, E)$ with edge set $E = \{(X_i, v) : i \in [n],\, l_i \le v \le u_i\}$. (If $n = 0$, the constraint reduces to $N \ge 0$, trivial in $O(1)$ time; assume $n \ge 1$ below.)

For any assignment $\tau : X \to \mathbb{Z}$ with $\tau(X_i) \in [l_i, u_i]$, the number of distinct values $|\tau(X)|$ equals the maximum size of a matching contained in $\{(X_i, \tau(X_i)) : i \in [n]\}$ (pick one variable per used value). Conversely, any matching $M$ in $G$ extends to an assignment $\tau$ with $|\tau(X)| \ge |M|$ by assigning every unmatched variable $X_i$ to any value in $[l_i, u_i]$ (e.g., $l_i$).

Let $k^* = \nu(G)$ be the maximum matching size in $G$, and let $K = n - u_N$.

**Lemma 1 (Exact characterization of range supports).**
1. The constraint is consistent iff $k^* \ge K$ and $l_N \le u_N$.
2. When consistent, a value $t \in [l_N, u_N]$ has a range support for $N$ iff $t \ge n - k^*$. Thus the bounds-consistent domain of $N$ is $[l_N', u_N]$ with $l_N' = \max(l_N, n - k^*)$.
3. For any $i \in [n]$ and $v \in [l_i, u_i]$, the pair $(X_i, v)$ has a range support iff $G$ contains a matching of size at least $K$ that includes the edge $(X_i, v)$.
4. In particular, if $k^* > K$ or $K \le 0$, then every pair $(X_i, v)$ with $v \in [l_i, u_i]$ has a range support (no variable domain is pruned).

*Proof.* (1) and (2) follow immediately from $\max_{\tau} |\tau(X)| = k^*$ and the fact that $N \ge n - |\tau(X)|$ is monotone in $N$.
For (3): if $(X_i, v)$ has a range support $(\tau, t)$ with $\tau(X_i) = v$ and $t \in [l_N, u_N]$, then $|\tau(X)| \ge n - t \ge n - u_N = K$. Selecting one representative variable for each value in $\tau(X)$ — choosing $X_i$ as the representative for $v$ — gives a matching of size $|\tau(X)| \ge K$ containing $(X_i, v)$. Conversely, if $M$ is a matching of size $\ge K$ containing $(X_i, v)$, define $\tau(X_j) = M(X_j)$ for $X_j$ matched by $M$ (so $\tau(X_i) = v$) and $\tau(X_j) = l_j$ for unmatched $X_j$, and set $t = u_N$. Then $|\tau(X)| \ge |M| \ge K = n - u_N$, so $(\tau, u_N)$ is a range support for $(X_i, v)$.
For (4): if $K \le 0$, then $n - u_N \le 0$, so setting $\tau(X_i) = v$ and all other $\tau(X_j) = l_j$ with $t = u_N$ always satisfies $|\tau(X)| \ge 0 \ge K$. If $k^* \ge K + 1$, let $M^*$ be a matching of size $k^*$; removing at most two edges incident to $X_i$ or $v$ leaves at least $k^* - 2 \ge K - 1$ edges, and adding $(X_i, v)$ yields a matching of size at least $K$ containing $(X_i, v)$. $\square$

## 2. Dulmage–Mendelsohn Characterization for $k^* = K \ge 1$

Assume now that $k^* = K \ge 1$, and fix a maximum matching $M$ in $G$ of size $K$. Let $V_M \subset \mathbb{Z}$ be the set of $K$ matched values, $X_{\mathrm{free}} = X \setminus V(M)$, and $V_{\mathrm{free}} = \mathbb{Z} \setminus V_M$. Form the directed residual graph $\vec{G}_M$ on vertex set $X \cup \mathbb{Z}$ by orienting every unmatched edge $e = (X_i, v) \in E \setminus M$ as $X_i \to v$, and every matched edge $e = (X_i, v) \in M$ as $v \to X_i$.

Define the partition of $X$ and $\mathbb{Z}$ into three blocks:
- $D = D_X \cup D_V$: all vertices reachable from $X_{\mathrm{free}}$ in $\vec{G}_M$ (including $X_{\mathrm{free}}$);
- $A = A_X \cup A_V$: all vertices that can reach $V_{\mathrm{free}}$ in $\vec{G}_M$ (including $V_{\mathrm{free}}$);
- $C = C_X \cup C_V$: $C_X = X \setminus (D_X \cup A_X)$ and $C_V = \mathbb{Z} \setminus (D_V \cup A_V)$.

**Theorem 2 (Exact edge-support characterization).**
1. $D \cap A = \emptyset$.
2. $M$ maps $D_X \setminus X_{\mathrm{free}}$ bijectively onto $D_V$, maps $A_X$ bijectively onto $A_V \setminus V_{\mathrm{free}}$, and restricts to a perfect matching between $C_X$ and $C_V$. In particular, $K = |D_V| + |C_X| + |A_X|$ and $C_V \subseteq V_M$.
3. There are no edges of $G$ in $D_X \times (C_V \cup A_V)$ or in $(D_X \cup C_X) \times A_V$.
4. An edge $e = (X_i, v) \in E$ belongs to some matching of size $K$ in $G$ if and only if one of the following holds:
   - $X_i \in D_X$ and $v \in D_V$ (which holds for every $v \in [l_i, u_i]$ when $X_i \in D_X$);
   - $X_i \in A_X$ and $v \in A_V$ (equivalently, $v \in [l_i, u_i] \setminus (D_V \cup C_V)$);
   - $X_i \in C_X$, $v \in C_V$, and $M(X_i)$ and $v$ lie in the same strongly connected component (SCC) of the directed graph $\vec{G}_M[C_X \cup C_V]$.

*Proof.*
**(1)** If $z \in D \cap A$, concatenating a directed path from $X_{\mathrm{free}}$ to $z$ with one from $z$ to $V_{\mathrm{free}}$ gives a directed walk from $X_{\mathrm{free}}$ to $V_{\mathrm{free}}$ in $\vec{G}_M$; taking a simple subpath yields an $M$-augmenting path in $G$, contradicting $|M| = k^*$.

**(2)** For any matched pair $(X_i, v) \in M$, the sole incoming arc to $X_i$ in $\vec{G}_M$ is $v \to X_i$, and the sole outgoing arc from $v$ is $v \to X_i$. Hence $X_i \in D_X \setminus X_{\mathrm{free}} \iff v \in D_V$, and $v \in A_V \setminus V_{\mathrm{free}} \iff X_i \in A_X$. Therefore $M$ pairs $D_X \setminus X_{\mathrm{free}}$ with $D_V$, pairs $A_X$ with $A_V \setminus V_{\mathrm{free}}$, and restricts to a perfect matching between $C_X$ and $C_V$. Summing sizes gives $K = |M| = |D_V| + |C_X| + |A_X|$. Since $V_{\mathrm{free}} \subseteq A_V$, we have $D_V \cup C_V \subseteq V_M$.

**(3)** Any edge $(X_i, v) \in E \setminus M$ is oriented $X_i \to v$ in $\vec{G}_M$. Thus $X_i \in D_X \implies v \in D_V$, and $v \in A_V \implies X_i \in A_X$. Matched edges stay within a single block by (2).

**(4, necessity)** By (3), every edge of any matching $M'$ in $G$ lies in one of the six sets $D_X \times D_V$, $C_X \times D_V$, $A_X \times D_V$, $C_X \times C_V$, $A_X \times C_V$, $A_X \times A_V$. Counting endpoints in $D_V$, $C_X$, and $A_X$ respectively gives:
$$|M' \cap (D_X \times D_V)| + |M' \cap (C_X \times D_V)| + |M' \cap (A_X \times D_V)| \le |D_V|,$$
$$|M' \cap (C_X \times D_V)| + |M' \cap (C_X \times C_V)| \le |C_X|,$$
$$|M' \cap (A_X \times D_V)| + |M' \cap (A_X \times C_V)| + |M' \cap (A_X \times A_V)| \le |A_X|.$$
Summing these three inequalities yields
$$|M'| + |M' \cap (C_X \times D_V)| + |M' \cap (A_X \times D_V)| \le |D_V| + |C_X| + |A_X| = K.$$
Hence if $|M'| = K$, all three inequalities above must hold with equality and $|M' \cap (C_X \times D_V)| = |M' \cap (A_X \times D_V)| = 0$. Substituting $|M' \cap (C_X \times D_V)| = 0$ into the second equality yields $|M' \cap (C_X \times C_V)| = |C_X| = |C_V|$ (using (2)). Since every vertex of $C_V$ has degree at most $1$ in $M'$, all of $C_V$ is saturated by edges of $M' \cap (C_X \times C_V)$, forcing $|M' \cap (A_X \times C_V)| = 0$ as well. Thus all three cross-block intersections are empty, and $M'$ restricts to a perfect matching between $C_X$ and $C_V$. For any $e = (X_i, v) \in M' \cap (C_X \times C_V)$, either $e \in M$ (so $v = M(X_i)$, trivially in the same SCC), or $e$ belongs to a directed cycle in the symmetric difference $M \triangle M'$ inside $\vec{G}_M[C_X \cup C_V]$ (since every vertex of $C_X \cup C_V$ has degree $1$ in both $M$ and $M'$), so $M(X_i)$ and $v$ lie in the same SCC of $\vec{G}_M[C_X \cup C_V]$.

**(4, sufficiency)**
- *Case $e = (X_i, v) \in E \cap (D_X \times D_V)$:* If $e \in M$, take $M$. Otherwise $X_i \to v$ in $\vec{G}_M$, and $v$ is matched to some $X_j = M(v) \in D_X$. Let $P$ be a simple directed path in $\vec{G}_M$ from some $x_0 \in X_{\mathrm{free}}$ to $X_i$.
  - If $v \notin V(P)$, then also $X_j \notin V(P)$ (since $v \to X_j$ is the unique incoming arc to $X_j$). If $X_i = x_0$ ($P$ empty), then $M' = (M \setminus \{(X_j, v)\}) \cup \{e\}$ is a matching of size $K$. Otherwise $P$ starts at $x_0$ with an unmatched arc and ends at $X_i$ with the matched arc $M(X_i) \to X_i$, so $P$ alternates between unmatched and matched edges of equal count; then $M' = (M \triangle E(P)) \setminus \{(X_j, v)\} \cup \{e\}$ is a valid matching of size $K$ containing $e$ (every vertex on $P \setminus \{X_i\}$ keeps degree $1$, $X_i$ switches from $M(X_i)$ to $v$, $v$ switches from $X_j$ to $X_i$, and $X_j$ becomes unmatched).
  - If $v \in V(P)$, then the subpath $P'$ of $P$ from $v$ to $X_i$ combined with the arc $X_i \to v$ forms a simple directed alternating cycle in $\vec{G}_M$, so $M' = M \triangle (E(P') \cup \{e\})$ is a valid matching of size $K$ containing $e$.
- *Case $e = (X_i, v) \in E \cap (A_X \times A_V)$:* Symmetric to the $D$-case upon reversing all arcs of $\vec{G}_M$ and swapping the roles of $X$ and $\mathbb{Z}$ (with $V_{\mathrm{free}}$ playing the role of $X_{\mathrm{free}}$ and $A_V, A_X$ playing the roles of $D_X, D_V$).
- *Case $e = (X_i, v) \in E \cap (C_X \times C_V)$ with $M(X_i)$ and $v$ in the same SCC of $\vec{G}_M[C_X \cup C_V]$:* If $e \in M$, take $M$. Otherwise $v$ can reach $M(X_i)$ along a simple directed path $P$ in $\vec{G}_M[C_X \cup C_V]$; since $M(X_i) \to X_i$ is the unique outgoing arc from $M(X_i)$ and $X_i \to v$ is an arc, $P$ avoids $X_i$ (as any path entering $X_i$ must first visit $M(X_i)$). Thus $P \cup \{M(X_i) \to X_i, X_i \to v\}$ is a simple directed alternating cycle in $\vec{G}_M[C_X \cup C_V]$, and $M' = M \triangle (E(P) \cup \{(X_i, M(X_i)), e\})$ is a matching of size $K$ containing $e$. $\square$

**Note on idempotence.** Once each $D(X_i)$ is shrunk to $[l_i', u_i']$, where $l_i', u_i'$ are the minimum and maximum supported values in $[l_i, u_i]$, every matched pair $(X_i, M(X_i)) \in M$ is supported and therefore satisfies $M(X_i) \in [l_i', u_i']$. Thus $M$ remains a maximum matching of size $K$ in the pruned graph $G'$, every block assignment and SCC relation is preserved on the surviving edges (no edge in any size-$K$ matching was removed, so the set of size-$K$ matchings is identical), and a single pass reaches the exact bounds-consistency fixpoint.

## 3. $O(n \log n)$-Time, $O(n)$-Space Algorithm

We work in the standard unit-cost Word-RAM model (endpoint comparisons, additions, and index arithmetic take $O(1)$ time and $O(1)$ words).

### Step 1: Maximum matching via Glover's sweep ($O(n \log n)$ time, $O(n)$ space)
Sort the variables by $(l_i, u_i)$. Maintain a min-heap of active variables keyed by $u_i$ and a sweep coordinate $v$. Whenever the heap is empty, advance $v$ directly to the next unprocessed variable's $l_i$ (never iterating over empty gaps between intervals). Push all variables with $l_i \le v$, pop and discard expired variables with $u_i < v$ (they remain unmatched), and if the heap is nonempty, pop the variable $X_i$ with minimum $u_i$, record $(X_i, v) \in M$, and set $v \leftarrow v + 1$.

*Correctness (standard exchange argument):* Whenever $v$ is matched, matching $v$ to an active interval with smallest $u_i$ is always safe: in any optimal matching using $v$, swapping $v$'s mate $X_j$ with $X_i$ (if $X_j$ has $u_j \ge u_i$) preserves feasibility whenever $X_j$ takes over $X_i$'s matched value $w > v$ (since $w \le u_i \le u_j$ and $l_j \le v < w$), and if $X_i$ was unmatched, simply replacing $X_j$ with $X_i$ preserves size. Each variable is pushed once and popped at most once, taking $O(n \log n)$ time and $O(n)$ space.

Let $k^* = |M|$ and $K = n - u_N$. If $k^* < K$, return *inconsistent*. Set $l_N' = \max(l_N, n - k^*)$ (if $l_N' > u_N$, return *inconsistent*). If $k^* > K$ or $K \le 0$, return the original intervals with $N \in [l_N', u_N]$.

Otherwise $k^* = K \ge 1$. Sort the $K$ matched values as $V_M = (v_0 < v_1 < \dots < v_{K-1})$. For each $i \in [n]$, compute by binary search on $V_M$ the index interval $[L_i, R_i] = \{j \in \{0,\dots,K-1\} : l_i \le v_j \le u_i\}$, and set
$$\mathrm{has\_free}[i] \iff (R_i - L_i + 1) < (u_i - l_i + 1)$$
(treating $R_i - L_i + 1 = 0$ when $L_i > R_i$). Because $V_M \cap [l_i, u_i]$ has size $R_i - L_i + 1$, this holds iff $[l_i, u_i]$ contains at least one free integer in $V_{\mathrm{free}}$. Time: $O(n \log n)$; space: $O(n)$.

### Helper: $O(n)$-space max-right-endpoint segment tree
Given $r \le n$ variables sorted in nondecreasing order of left endpoints $L$, build an iterative binary segment tree of size $O(r)$ storing at each node the maximum `(R, id)` over its covered positions (sentinel `(-1, -1)` for empty/deleted entries).
- `query_max(r_pos)`: returns the maximum `(R, id)` over positions `[0..r_pos]` in $O(\log r)$ time.
- `clear_pos(pos)`: sets position `pos` to `(-1, -1)` and updates ancestors in $O(\log r)$ time.

To enumerate and delete all remaining variables whose interval $[L, R]$ contains a query point $j$: find `r_pos = upper_bound(sorted_L, j) - 1` by binary search, then repeatedly call `(max_r, id) = query_max(r_pos)`; while `max_r >= j`, call `clear_pos(pos[id])` and emit `id`. Each variable is emitted and cleared at most once across the entire phase, so if $q$ queries are issued, total work is $O((r + q) \log r)$ time and $O(r)$ space.

### Step 2: Compute $D_X, D_V$ ($O(n \log n)$ time, $O(n)$ space)
Maintain a path-compressing next-unvisited DSU `nxt[0..K]` (initially `nxt[x] = x`). Initialize a BFS queue with $X_{\mathrm{free}}$, marking them in $D_X$. When popping $X_i$, iterate `j = find(L_i)` while `j <= R_i`: mark $v_j \in D_V$ and $M(v_j) \in D_X$, push $M(v_j)$ to the queue, and set `nxt[j] = find(j + 1)`. Every index $j \in \{0,\dots,K-1\}$ is visited and linked past at most once (with at most $n + K = O(n)$ `find` and naive-link operations), so by Tarjan & van Leeuwen (1984) total time is $O(n \log n)$ and space is $O(n)$. (By Theorem 2(1), no $X_i \in D_X$ has $\mathrm{has\_free}[i]$ true.)

### Step 3: Compute $A_X, A_V$ ($O(n \log n)$ time, $O(n)$ space)
Take all variables $X_i \notin D_X$ (each is matched in $M$, so $L_i \le R_i$), sort them by $L_i$, and insert them into a `MaxEndSegTree`. Every such variable with $\mathrm{has\_free}[i]$ true has a direct arc to $V_{\mathrm{free}}$, so mark it in $A_X$, clear it from the segment tree, mark its mate $j = M(X_i)$ in $A_V$, and push $j$ to a queue. While the queue is nonempty, pop $j$ and extract/clear all remaining variables with $L_i \le j \le R_i$ using the segment tree; for each such $X_i$, mark $X_i \in A_X$ and $M(X_i) \in A_V$, and push $M(X_i)$ to the queue. Total time: $O(n \log n)$; space: $O(n)$.

### Step 4: SCCs of $\vec{G}_M[C_X \cup C_V]$ ($O(n \log n)$ time, $O(n)$ space)
Let $C_V = V_M \setminus (D_V \cup A_V) = \{w_0 < w_1 < \dots < w_{K'-1}\}$ (already sorted), with matched partners $C_X = \{M(w_0), \dots, M(w_{K'-1})\}$. Contracting each matched edge $w_u \to M(w_u)$ identifies $\vec{G}_M[C_X \cup C_V]$'s SCCs with the SCCs of the directed graph $H$ on $\{0,\dots,K'-1\}$ having arc $u \to t$ ($t \ne u$) iff $t \in [L'_u, R'_u]$, where $[L'_u, R'_u]$ is computed by binary search of $[l_{M(w_u)}, u_{M(w_u)}]$ in $C_V$.

Run iterative Kosaraju's algorithm on $H$:
- **Pass 1 (forward DFS):** Maintain a path-compressing DSU `nxt1[0..K']` of unvisited vertices. Whenever DFS visits `u`, remove `u` (`nxt1[u] = find1(u + 1)`) and iterate `t = find1(L'_u)` while `t <= R'_u`, recursing on `t` before advancing `t = find1(t)`. Push `u` to finish list `order` on exit. Because every vertex is removed once and each `find1` call either triggers a recursive push ($\le K'$ times) or terminates a frame ($\le K'$ times), Pass 1 performs $O(K')$ `find1` and naive-link operations and therefore runs in $O(K' \log K')$ time and $O(K')$ space (Tarjan & van Leeuwen 1984).
- **Pass 2 (reverse DFS):** Insert all $u \in \{0,\dots,K'-1\}$ sorted by $L'_u$ into a second `MaxEndSegTree`. Process `order` in reverse; for each unvisited `s`, start a new SCC id, clear `s` from the tree, and run iterative DFS: popping `t`, extract and clear all remaining `u` with $L'_u \le t \le R'_u$, assign them the current SCC id, and push them. Total time: $O(K' \log K')$; space: $O(K')$.

Group the sorted coordinates $w_u \in C_V$ by `scc_id[u]` into sorted lists `vals_by_scc[s]` (scanning $u = 0, \dots, K'-1$ keeps each list automatically sorted in $O(K')$ time and total space $O(K')$).

### Step 5: Compute pruned bounds $[l_i', u_i']$ ($O(n \log n)$ time, $O(n)$ space)
Form the sorted list $B = D_V \cup C_V \subseteq V_M$ and merge consecutive integers into maximal disjoint runs $[p_0, q_0], \dots, [p_{t-1}, q_{t-1}]$ in $O(K)$ time and space. For each $i \in [n]$, apply Theorem 2(4):
- If $X_i \in D_X$: keep $[l_i', u_i'] = [l_i, u_i]$.
- If $X_i \in A_X$: by binary search on `runs_lo`, set $l_i' = q_r + 1$ if $l_i \in [p_r, q_r]$ (else $l_i$), and $u_i' = p_r - 1$ if $u_i \in [p_r, q_r]$ (else $u_i$). This yields the exact minimum and maximum integers in $[l_i, u_i] \setminus B$.
- If $X_i \in C_X$: let $s = \mathrm{scc\_id}[M(X_i)]$. By binary search on `vals_by_scc[s]`, set $l_i'$ to the smallest element $\ge l_i$ and $u_i'$ to the largest element $\le u_i$.

Each variable takes $O(\log n)$ time, so Step 5 takes $O(n \log n)$ time and $O(n)$ space. Summing Steps 1–5 gives **$O(n \log n)$ worst-case time and $O(n)$ space**. $\square$

## 4. Verification

Run:
```bash
.venv/bin/python -B -W error -u targets/hebrard-jair3197-softalldiff-bc-nlogn/verify.py
```
The script runs an internal AST self-audit (zero floats, complex, fractions, decimals, division, floor-division, exponentiation, or external solvers), then verifies:
- exhaustive agreement against brute-force Kuhn matching on all $10{,}600$ instances of $n = 2, 3$ intervals inside $[0, 3]$ across all valid $[l_N, u_N]$;
- agreement and idempotence on $3{,}000$ deterministic LCG random instances ($n \in [1, 15]$);
- targeted edge cases: $n = 0$, $K \le 0$, $k^* < K$, $k^* > K$, $D$-only, $A$-only, $C$-only, mixed $D+C+A$, negative bounds, and huge-gap endpoints ($[0, 10^{18}]$);
- exact primitive-operation counter scaling for $n = 256, 512, 1024, 2048$ (confirming $\mathrm{ops} / (n \log_2 n)$ stays strictly bounded using pure-integer inequality checks).

## Scope and Non-Claims

- Assumes nonempty integer interval domains $D(X_i) = [l_i, u_i]$ and $D(N) = [l_N, u_N]$ in the unit-cost Word-RAM model (matching Mehlhorn and Thiel, 2000).
- Does **not** claim an $O(n)$ post-sorting runtime or $O(n \log n)$ filtering when explicit hole-filled sets $D(X_i)$ require repeated re-pruning to domain elements.
- Does **not** address the other five soft global constraints in Hebrard, Marx, O'Sullivan, and Razgon (2011).

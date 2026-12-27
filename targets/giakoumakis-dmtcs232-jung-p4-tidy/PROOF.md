# Exact Bottom-Up `IFF` Characterization and Linear-Time Recognition of Jung $P_4$-Tidy Graphs

**Settlement of the Problem** on p. 39 of V. Giakoumakis, F. Roussel, and H. Thuillier, *"On $P_4$-tidy graphs"*, *Discrete Mathematics and Theoretical Computer Science (DMTCS)* Vol. **1** (1997), pp. 17–41 (`doi:10.46298/dmtcs.232`, `hal:hal-00955688` `v1`, `Zbl 0930.05073`).

> **Main Result.** We give a complete, exact bottom-up Boolean predicate $B^*(r) = J(\tau(G[M(r)]))$ over the reduced modular decomposition tree $T'(G)$ via a 7-tuple $\tau(G) = (n, s, \rho, \rho_1, \rho_2, \mathrm{ham}, \mathrm{hc})$ such that a $P_4$-tidy graph $G$ is a **Jung graph** **if and only if** $B^*(G) = \mathrm{TRUE}$. Given the modular decomposition tree $T(G)$ (constructed in $O(n + m)$ time), constructing $T'(G)$ and evaluating $\tau(G)$ and $B^*(G)$ take **$O(n)$ time** (unit-cost integer arithmetic on values in $[-n, n]$); overall recognition from adjacency lists takes **$O(n + m)$ time**.

> **Errata & Omissions Fixed in `dmtcs.232` §3.4.** Completing the exact characterization uncovered and resolves five errata/omissions in §3.4 of the published 1997 paper:
> 1. **p. 34, Cases 1 & 2:** The Parallel and Series formulas are swapped (Lemmas 2.2(2) and 3.6(2) appear under Parallel, and Lemmas 2.2(1) and 3.6(1) under Series).
> 2. **p. 34, Case 3.1:** Printed $s(\overline{P_5}) = 2$ and $s(C_5) = 2$; both graphs are Hamiltonian and actually satisfy $s(\overline{P_5}) = s(C_5) = 0$.
> 3. **pp. 34–39, Case 3.2:** Lemma 3.2 (p. 26) permits replacing a clique vertex $k_0 \in K$ by $S_2 = \{k_0, k_0'\}$ ($k_0 k_0' \notin E$), producing two subcases omitted from §3.4: **Case 3.2.1.5** (urchin, $k_0 \to S_2$) and **Case 3.2.2.5** (starfish, $k_0 \to S_2$). *(Also p. 36, Case 3.2.1.4 writes "$s(H_2) = 1$" instead of "$s(H_2) \le 1$".)*
> 4. **p. 37, Case 3.2.2.2:** Printed "$s(H) = \rho(H_2) = \rho(H)$" (missing $+1$ on $\rho(H_2)$).
> 5. **pp. 38–39, Claim 3.2(c):** Part `c.1` assumes $y \in K \implies \{a, b\} \subseteq S$ without specifying that $D$ is strictly alternating between $K$ and $S$; part `c.2` ($y \in \{s_3, \dots, s_l\}$) uses the non-edge $s_2 y$. Both are fixed below via the explicit alternating cycle $D_l$ (and proved without using the edge $k_0 k_0'$, covering both Subcases 3.2.2.4 and 3.2.2.5).

---

## 1. Main Theorem and Exact Bottom-Up Tuple

All graphs are finite, simple, and undirected, with $n = |V(G)| \ge 1$. For any graph $G = (V, E)$, define:
- $s(G)$: the **scattering number** ($s(K_n) = -n$; otherwise $\max\{c(G \setminus S) - |S| : S \subset V \text{ is a cutset, including } S = \emptyset\}$).
- $\rho(G)$: the **minimum path partition number** (minimum number of vertex-disjoint simple paths covering $V(G)$).
- $\rho_1(G) := \max_{x \in V} \rho_1(G, x)$, where $\rho_1(G, x)$ is the minimum size of a path partition of $G$ in which $x$ is an endpoint of some path (a $1$-vertex path $[x]$ counts $x$ as an endpoint).
- $\rho_2(G) := \max_{x \neq y \in V} \rho_2(G, x, y)$ (with convention $\rho_2(K_1) := 1$), where $\rho_2(G, x, y)$ is the minimum size of a path partition of $G$ in which both $x$ and $y$ are endpoints of paths (possibly the same path).
- $\mathrm{ham}(G) \in \{\mathrm{true}, \mathrm{false}\}$: whether $G$ contains a Hamiltonian cycle (requires $n \ge 3$).
- $\mathrm{hc}(G) \in \{\mathrm{true}, \mathrm{false}\}$: whether $G$ is Hamilton-connected (equivalently $n = 1 \lor \rho_2(G) = 1$, where for $n = 2$ Hamilton-connected means $G = K_2$).

Write $\tau(G) := (n, s, \rho, \rho_1, \rho_2, \mathrm{ham}, \mathrm{hc})$ (note $\mathrm{hc}$ is redundant with $(n, \rho_2)$).

**Theorem 1 (Exact `IFF` Characterization and Linear-Time Decision).**
*For every $P_4$-tidy graph $G = (V, E)$ with reduced modular decomposition tree $T'(G)$ (`dmtcs.232`, §3.3, p. 33), the tuple $\tau(G[M(r)])$ at every node $r \in V(T'(G))$ is computed exactly by the recurrences in §§3–4 below. Consequently, $G$ is a Jung graph (Definition 2.1 of `dmtcs.232`: $\rho(G) = \max(1, s(G))$, $s(G) = 0 \implies \mathrm{ham}(G)$, and $s(G) < 0 \implies \mathrm{hc}(G)$) if and only if $\tau(G) = (n, s, \rho, \rho_1, \rho_2, \mathrm{ham}, \mathrm{hc})$ satisfies*
$$J(\tau) \;:\Longleftrightarrow\; \rho = \max(1, s) \;\land\; \bigl(s \neq 0 \lor \mathrm{ham}\bigr) \;\land\; \bigl(s \ge 0 \lor \mathrm{hc}\bigr).$$
*Given the modular decomposition tree $T(G)$, forming $T'(G)$ and evaluating $B^*(G) := J(\tau(G))$ take $O(n)$ time (unit-cost integer arithmetic on values in $[-n, n]$); from adjacency lists, total recognition time is $O(n + m)$.*

---

## 2. Three Elementary Combinatorial Lemmas

**Lemma A (Endpoint-Splitting and Interval Property).**
*For any graph $H$ with $|V(H)| = n \ge 1$ and any $F \subseteq V(H)$ with $|F| \le 2$:*
1. *Let $\rho_F(H)$ be the minimum size of a path partition of $H$ in which every vertex of $F$ is an endpoint of some path. Then the set of sizes of such path partitions is the exact integer interval $[\rho_F(H), n]$.*
2. *$\rho(H) \le \rho_1(H) \le \rho(H) + 1$ and $\rho_1(H) \le \rho_2(H) \le \rho_1(H) + 1 \le \rho(H) + 2$.*
3. *For distinct $x, y \in V(H)$, if $\rho_2(H, x, y) = \rho_1(H, x) + 1$, then there exists a path partition of $H$ of size $\rho_2(H, x, y)$ in which $x$ and $y$ lie in **distinct** paths.*

*Proof.*
(1) Repeatedly deleting an edge from any path of length $\ge 2$ preserves all existing endpoints and increases the partition size by $1$, reaching every integer up to $n$ (all singletons).
(2) Given a partition $\mathcal{P}$ of size $\rho(H)$ and $x \in V(H)$, if $x$ is internal to some $Q \in \mathcal{P}$, deleting one edge of $Q$ incident to $x$ makes $x$ an endpoint and increases $|\mathcal{P}|$ by $1$. Hence $\rho_1(H, x) \le \rho(H) + 1$; similarly $\rho_2(H, x, y) \le \rho_1(H, x) + 1$.
(3) Take a partition $\mathcal{P}$ of size $\rho_1(H, x)$ with $x$ an endpoint of $Q_x \in \mathcal{P}$, and let $y \in Q_y \in \mathcal{P}$ ($y \neq x$). Since $\rho_2(H, x, y) > \rho_1(H, x)$, either $Q_y \neq Q_x$ and $y$ is internal to $Q_y$, or $Q_y = Q_x$ (with $|Q_x| \ge 2$ since $x \neq y$). In the first case, deleting an edge of $Q_y$ incident to $y$ makes $y$ an endpoint on a path distinct from $Q_x$. In the second case, deleting any edge of $Q_x$ (incident to $y$ on the side toward $x$ if $y$ is internal) splits $Q_x$ into two paths containing $x$ and $y$ respectively as endpoints. Both give size $\rho_1(H, x) + 1 = \rho_2(H, x, y)$ with $x$ and $y$ on distinct paths. $\square$

**Lemma B (Master Path-Partition Lower Bounds).**
*Let $G = (V, E)$ be a graph, $F \subseteq V$ a set of forced endpoints, and $\mathcal{P}$ any path partition of $G$ of size $k$ in which every vertex of $F$ is an endpoint (so $\deg_{\mathcal{P}}(v) \le 2 - \mathbf{1}_{v \in F}$).*
1. *(Component/Cutset Bound.) For any non-empty $U \subseteq V$ with complement $O := V \setminus U$, if $\mathcal{P}|_U$ induces $q$ paths covering $G[U]$, then*
   $$k \;\ge\; q - |O| + |O \cap F| \;\ge\; \rho_{U \cap F}(G[U]) - |O| + |O \cap F|.$$
   *In particular, if $U$ is an independent set, $k \ge |U| - |O| + |O \cap F|$. If $G[U]$ consists of $m$ isolated vertices plus a single edge $e = \{s, s'\}$ with $N_G(s) \setminus \{s'\} = N_G(s') \setminus \{s\} \subseteq O$, then $q \ge m + 1$ and $k \ge m + 1 - |O| + |O \cap F|$.*
2. *(Endpoint-Count Bound.) Let $L \subseteq V$ be any set of vertices each of degree $\le 1$ in $G$, and let $T$ be any collection of pairwise-disjoint twin-$K_2$ pairs $\{s, s'\}$ (disjoint from $L \cup F$) such that $N_G(s) \setminus \{s'\} = N_G(s') \setminus \{s\} = \{u\}$ for a single vertex $u$. Then*
   $$2k \;\ge\; |L \cup F| + |T|.$$

*Proof.*
(1) Since $\mathcal{P}$ is a forest, add the vertices of $O$ one by one to $\mathcal{P}|_U$, keeping all edges of $\mathcal{P}$ between each added vertex $v$ and previously added vertices. If $v$ has $a_v$ such edges, then $a_v \le \deg_{\mathcal{P}}(v) \le 2 - \mathbf{1}_{v \in F}$, and adding $v$ changes the component count by $1 - a_v \ge -1 + \mathbf{1}_{v \in F}$. Summing over $v \in O$ yields $k = c(\mathcal{P}) \ge q - |O| + |O \cap F|$. For the special $U$ with one edge $\{s, s'\}$, $\mathcal{P}|_U$ needs at least $m + 1$ paths.
(2) Because $\mathcal{P}$ is a union of $k$ vertex-disjoint paths, $\sum_{v \in V}(2 - \deg_{\mathcal{P}}(v)) = 2|V| - 2|E(\mathcal{P})| = 2k$. Every $v \in L \cup F$ satisfies $\deg_{\mathcal{P}}(v) \le 1$, contributing $\ge 1$. For each twin pair $\{s, s'\} \in T$, $\deg_{\mathcal{P}}(s) + \deg_{\mathcal{P}}(s') \le 3$ (if both equaled $2$, then both would be adjacent to $u$ and to each other in $\mathcal{P}$, creating a cycle $u - s - s' - u$), so $\{s, s'\}$ contributes $4 - (\deg_{\mathcal{P}}(s) + \deg_{\mathcal{P}}(s')) \ge 1$. Summing gives $2k \ge |L \cup F| + |T|$. $\square$

**Lemma C (Two-Sided Multi-Color Linear and Cyclic Ordering).**
1. *(Linear Order.) Let $c_1, \dots, c_m \ge 0$ with $M = \sum_{i=1}^m c_i \ge 1$, and let $x, y$ be two colors (possibly $x = y$, possibly absent). There exists a sequence of length $M$ containing $c_i$ copies of color $i$, with no two adjacent equal colors, first color $\neq x$, and last color $\neq y$, **if and only if** the slacks*
   $$s_i := \begin{cases} M - 1 - 2c_i & \text{if } i = x = y, \\ M - 2c_i & \text{if } i \in \{x, y\} \text{ and } x \neq y, \\ M + 1 - 2c_i & \text{if } i \notin \{x, y\} \end{cases}$$
   *are all $\ge 0$.*
2. *(Cyclic Order.) Let $c_1, \dots, c_m \ge 0$ with $M = \sum_{i=1}^m c_i \ge 3$. There exists a cyclic sequence of length $M$ with no two adjacent equal colors **if and only if** $2c_i \le M$ for all $i$.*

*Proof.*
(1) *Necessity:* Remove the $c_i$ copies of color $i$; the remaining $M - c_i$ tokens create $M - c_i + 1$ slots, of which the first is forbidden if $i = x$, the last is forbidden if $i = y$, and both if $i = x = y$. Thus $c_i \le M - c_i + 1 - \mathbf{1}_{i=x} - \mathbf{1}_{i=y}$, i.e., $s_i \ge 0$.
*Sufficiency (strong induction on $M$):*
- $M = 1$: the unique color $a$ has $c_a = 1$, so $2c_a = 2 > M$, forcing $a \notin \{x, y\}$; `[a]` works.
- $M = 2$: $c_a = 2$ violates $2c_a \le 3$, so $c_a = c_b = 1$ ($a \neq b$). By $s_i \ge 0$, we cannot have $x = y \in \{a, b\}$, so at least one of `[a, b]` and `[b, a]` starts $\neq x$ and ends $\neq y$.
- $M \ge 3$: If no color $i \neq x$ has $c_i \ge 1$, then $c_x = M$, violating $s_x \ge 0$. Pick $a \neq x$ with $c_a \ge 1$ minimizing $s_a$. Remove one copy of $a$ and set $M' := M - 1$, $c'_a := c_a - 1$, $c'_j := c_j$ ($j \neq a$), $x' := a$, $y' := y$. Check each new slack $s'_i$:
  - If $i = a$: if $a = y$ (so $x \neq y$), $s'_a = (M - 1) - 1 - 2(c_a - 1) = M - 2c_a = s_a \ge 0$; if $a \neq y$, $s'_a = (M - 1) - 2(c_a - 1) = M + 1 - 2c_a \ge s_a \ge 0$.
  - If $i = x$ (so $x \neq a$): if $x = y$, $s'_x = (M - 1) - 2c_x = s_x \ge 0$; if $x \neq y$, $s'_x = (M - 1) + 1 - 2c_x = s_x \ge 0$.
  - If $i \notin \{a, x\}$: $s'_i = s_i - 1$ (whether $i = y$ or $i \neq y$). If $s_i = 0$, then $2c_i \ge M \ge 3 \implies c_i \ge 1$, so by minimality $s_a = 0$ as well. Since $a \neq i$ and both differ from $x$, at most one equals $y$, so $2c_a + 2c_i \ge M + (M + 1) = 2M + 1 > 2M$, contradicting $c_a + c_i \le M$. Thus $s_i \ge 1$ and $s'_i \ge 0$.
  By IH, the remaining $M - 1$ tokens admit a valid ordering starting $\neq a$ and ending $\neq y$; prepending $a$ gives the required ordering.
(2) *Necessity:* Every token of color $i$ needs a distinct non-$i$ successor, so $c_i \le M - c_i$. *Sufficiency:* Pick any color $a$ with $c_a \ge 1$, remove one copy, and apply (1) to the remaining $M - 1 \ge 2$ tokens with $x' = y' = a$: for $a$, $2(c_a - 1) \le M - 2 = (M - 1) - 1$; for $j \neq a$, $2c_j \le M = (M - 1) + 1$. Prepending $a$ closes into a valid cycle. $\square$

---

## 3. Leaf, Case 1 (Parallel), and Case 2 (Series)

### Leaf ($G = K_1$)
$$\tau(K_1) = (1, -1, 1, 1, 1, \mathrm{false}, \mathrm{true}).$$

### Case 1: Parallel Node $G = G_1 + \dots + G_k$ ($k \ge 2$, $\tau(G_i) = (n_i, s_i, r_i, r_{1,i}, r_{2,i}, \mathrm{ham}_i, \mathrm{hc}_i)$)
*(Fixes the swapped Case 1/2 formulas on `dmtcs.232`, p. 34.)*
- $n = \sum_{i=1}^k n_i$.
- $s = \sum_{i=1}^k \max(1, s_i) \ge 2$ (by repeated Lemma 2.2(1) of `dmtcs.232`).
- $\rho = \sum_{i=1}^k r_i$ (by repeated Lemma 3.6(1), since every path lies in a single component).
- $\rho_1 = \rho + \max_i (r_{1,i} - r_i)$ (a forced $x \in G_i$ raises only $G_i$'s path count from $r_i$ to $r_{1,i}$).
- $\rho_2 = \rho + \max\bigl(\max_i (r_{2,i} - r_i),\; \max_{i \neq j} \bigl((r_{1,i} - r_i) + (r_{1,j} - r_j)\bigr)\bigr)$ (if $x, y \in G_i$ with $n_i \ge 2$, increment is $r_{2,i} - r_i$; if $n_i = 1$, $r_{2,i} - r_i = 0 \le (r_{1,a} - r_a) + (r_{1,b} - r_b)$ since $r_{1,r} \ge r_r$; if $x \in G_i, y \in G_j$ with $i \neq j$, increment is $(r_{1,i} - r_i) + (r_{1,j} - r_j)$).
- $\mathrm{ham} = \mathrm{false}$, $\mathrm{hc} = \mathrm{false}$ ($G$ is disconnected).
- **Jung `IFF` corollary:** Since $s \ge 2$, $G$ is Jung $\iff \forall i,\; r_i = \max(1, s_i)$ (dropping `ham`/`hc` obligations on children with $s_i \le 0$).

### Case 2: Series Node $G = G_1 \vee \dots \vee G_k$ ($k \ge 2$, $N := \sum_{i=1}^k n_i$, $o_i := N - n_i$)
*(Fixes the swapped Case 1/2 formulas on `dmtcs.232`, p. 34.)*
- $n = N$.
- $s = \max_{1 \le i \le k} (s_i - o_i)$ (by induction on Lemma 2.2(2): $s(A \vee B) = \max(s(A) - |B|, s(B) - |A|)$).
- $\rho = \max\bigl(1,\; \max_i (r_i - o_i)\bigr)$.
- $\mathrm{ham} \iff N \ge 3 \;\land\; \forall i,\; r_i \le o_i$.
- $\rho_1 = \max\bigl(\rho,\; \max_i (r_{1,i} - o_i),\; \max_i (r_i - o_i + 1)\bigr)$.
- $\rho_2 = \max\bigl(\rho_1,\; \max_{n_i \ge 2} (r_{2,i} - o_i),\; \max_i (r_{1,i} - o_i + 1),\; \max_{o_i \ge 2} (r_i - o_i + 2)\bigr)$.
- $\mathrm{hc} \iff N \ge 2 \;\land\; \rho_2 = 1$.

*Proof of Case 2 (for $\rho, \mathrm{ham}, \rho_1, \rho_2, \mathrm{hc}$).*
*Necessity:* For $\mathrm{ham}$, $N \ge 3$ is necessary, and deleting $V \setminus V(G_i)$ (size $o_i$) from a Hamiltonian cycle leaves at most $o_i$ paths covering $G_i$, so $r_i \le o_i$. For $\rho, \rho_1, \rho_2$, apply Lemma B(1) with $U = V(G_i)$ and $O = V \setminus V(G_i)$ ($|O| = o_i$) across all placements of $F$ ($|F| \in \{0, 1, 2\}$):
- $F = \emptyset$: $\rho \ge r_i - o_i$ (and $\rho \ge 1$).
- $F = \{x\}$: $x \in G_i \implies \rho_1 \ge r_{1,i} - o_i$; $x \notin G_i \implies \rho_1 \ge r_i - o_i + 1$.
- $F = \{x, y\}$ ($x \neq y$): both in $G_i$ ($n_i \ge 2$) $\implies \rho_2 \ge r_{2,i} - o_i$; one in $G_i$ $\implies \rho_2 \ge r_{1,i} - o_i + 1$; neither in $G_i$ ($o_i \ge 2$) $\implies \rho_2 \ge r_i - o_i + 2$.
(Also $\rho_2 \ge \rho_1 \ge \rho \ge 1$ holds universally.)

*Sufficiency:* Any sequence of colored path-segments from $G_1, \dots, G_k$ with no two adjacent segments of the same color concatenates along complete-join edges into a single simple path in $G$. To build at most $t$ paths, introduce $t - 1$ distinct dummy separator colors (count $1$ each), apply Lemma C(1), and delete the dummies afterwards.

We use a single increment loop: whenever initial counts $p_i \in [a_i, n_i]$ satisfy $p_i \le b_i + \sum_{j \neq i} n_j$ for all $i$ ($b_i \in \mathbb{Z}$), if some $i^*$ violates $p_{i^*} \le b_{i^*} + \sum_{j \neq i^*} p_j$, then $\sum_{j \neq i^*} p_j < \sum_{j \neq i^*} n_j$, so some $j \neq i^*$ has $p_j < n_j$ and we increment $p_j \leftarrow p_j + 1$ (achievable by Lemma A(1)). The loop terminates since $\sum_j p_j \le N$ strictly increases. Below we check that incrementing $p_j$ never creates a violation for $j$:

1. **$\rho \le t$:** Set $p_i = r_i$, $b_i = t$ (feasible since $t \ge r_i - o_i$). Safety ($t \ge 1$): $p_j + 1 \le p_{i^*} - t < p_{i^*} \le t + \sum_{r \neq j} p_r$. Adding $t - 1$ distinct dummies gives $M = \sum p_i + (t - 1)$ with $2p_i \le M + 1$ (and $2 \le M + 1$ for dummies). Lemma C(1) gives $\le t$ paths.

2. **$\mathrm{ham}$ ($N \ge 3$ and $\forall i,\, r_i \le o_i$):** Set $p_i = r_i$, $b_i = 0$ (feasible since $r_i \le o_i$). Safety: $p_j + 1 \le p_{i^*} \le \sum_{r \neq j} p_r$. At termination, $2p_i \le M := \sum p_i$ for all $i$. If $M = 2$, then $k = 2, p_1 = p_2 = 1$, and joining the Hamiltonian paths of $G_1$ and $G_2$ forms a Hamiltonian cycle (as $N \ge 3$). If $M \ge 3$, Lemma C(2) gives a cyclic ordering $\implies$ Hamiltonian cycle.

3. **$\rho_1 \le t$:** Fix $x \in G_a$. Set $p_a = r_{1,a}$, $p_j = r_j$ ($j \neq a$), $b_a = t$, $b_j = t - 1$ ($j \neq a$). Feasible since $t \ge r_{1,a} - o_a$ and $t \ge r_j - o_j + 1$. Safety ($t \ge 1$): if $i^* = a$ fails, $p_j + 1 \le p_a - t \le (t - 1) + p_a$; if $i^* \neq a$ fails, $p_a + 1 \le p_{i^*} - t + 1 \le t + p_{i^*}$ and for $j \notin \{a, i^*\}$, $p_j + 1 \le p_{i^*} - t + 1 \le (t - 1) + p_{i^*}$. Remove the type-1 segment $S_x$ (color $a$), leaving $p'_a = p_a - 1$, $p'_j = p_j$ ($j \neq a$), and $t - 1$ dummies ($M' = \sum p_i + t - 2 \ge 1$ since $k \ge 2$). The inequalities read $2p'_a \le M'$ and $2p'_j \le M' + 1$; apply Lemma C(1) with forbidden start $a$, prepend $S_x$, and delete dummies.

4. **$\rho_2 \le t$:** Fix distinct $x \in G_a$, $y \in G_b$.
   - *Subcase 4a ($a \neq b$):* Set $p_a = r_{1,a}$, $p_b = r_{1,b}$, $p_j = r_j$ ($j \notin \{a, b\}$), with $b_a = b_b = t - 1$ and $b_j = t - 2$ ($j \notin \{a, b\}$; valid since $o_j \ge n_a + n_b \ge 2$). Safety ($t \ge 1, p_a, p_b \ge 1$): if $i^* = a$ fails, $p_b + 1 \le p_a - t + 1 \le (t - 1) + p_a$, and for $j \notin \{a, b\}$, $p_j + 1 \le p_a - t \le (t - 2) + p_a$; if $i^* \notin \{a, b\}$ fails, $p_a + 1 \le p_{i^*} - t + 1 \le (t - 1) + p_{i^*}$, and for $j \notin \{a, b, i^*\}$, $p_j + 1 \le p_{i^*} - t \le (t - 2) + p_{i^*}$. Remove $S_x$ (color $a$) and $S_y$ (color $b$), leaving $p'_a = p_a - 1$, $p'_b = p_b - 1$, $p'_j = p_j$ ($j \notin \{a, b\}$), and $t - 1$ dummies ($M' = \sum p_i + t - 3$). If $M' = 0$, then $k = 2, p_a = p_b = 1, t = 1$ and `[S_x, S_y]` works. If $M' \ge 1$, Lemma C(1) with forbidden start $a$ and forbidden end $b$ gives a valid ordering; place $S_x$ first and $S_y$ last, and delete dummies.
   - *Subcase 4b ($a = b$, so $n_a \ge 2$):* We first obtain a path partition of $G_a$ of size $p_a^0 \in [2, \min(n_a, t + o_a)]$ placing $x$ and $y$ on **two distinct** paths $S_x, S_y$:
     - If $r_{2,a} = r_{1,a} + 1$: since $t \ge r_{2,a} - o_a$, we have $r_{2,a} \le t + o_a$. If $\rho_2(G_a, x, y) = \rho_1(G_a, x) + 1$, Lemma A(3) directly separates $x, y$ at size $\rho_2(G_a, x, y) \le r_{2,a}$. Otherwise $\rho_2(G_a, x, y) \le \rho_1(G_a, x) \le r_{1,a} = r_{2,a} - 1$; starting from a partition of size $\rho_2(G_a, x, y)$ and splitting one path if $x, y$ share a path yields distinct paths for $x, y$ at size $\le r_{2,a} \le t + o_a$.
     - If $r_{2,a} = r_{1,a}$: since $t \ge r_{1,a} - o_a + 1 = r_{2,a} + 1 - o_a$, we have $r_{2,a} + 1 \le t + o_a$; splitting one path if $x, y$ share a path in a partition of size $\rho_2(G_a, x, y) \le r_{2,a}$ separates $x, y$ at size $\le r_{2,a} + 1 \le t + o_a$.
     Now set $p_a = p_a^0$, $p_j = r_j$ ($j \neq a$), with $b_a = t$ and $b_j = t - 2$ ($j \neq a$; valid since $o_j \ge n_a \ge 2$). Safety ($t \ge 1, p_a \ge 2$): if $i^* = a$ fails, $p_j + 1 \le p_a - t \le (t - 2) + p_a$; if $i^* \neq a$ fails, $p_a + 1 \le p_{i^*} - t + 2 \le t + p_{i^*}$, and for $j \notin \{a, i^*\}$, $p_j + 1 \le p_{i^*} - t \le (t - 2) + p_{i^*}$ (using $p_a \ge 2$). Remove the two separate segments $S_x, S_y$ (color $a$), leaving $p'_a = p_a - 2$, $p'_j = p_j$ ($j \neq a$), and $t - 1$ dummies ($M' = \sum p_i + t - 3 \ge 1$). The termination inequalities are exactly $2p'_a \le M' - 1$ and $2p'_j \le M' + 1$; apply Lemma C(1) with forbidden start $a$ and forbidden end $a$, place $S_x$ first and $S_y$ last, and delete dummies.

5. **$\mathrm{hc}$:** Immediate from $\mathrm{hc}(G) \iff N \ge 2 \land \rho_2(G) = 1$. $\square$

---

## 4. Case 3 (`N`-Nodes): Exact $O(1)$ Formulas for All Subcases

By Theorem 3.3 and Lemma 3.2 of `dmtcs.232`, every `N`-node $r$ of $T(G)$ falls into either Case 3.1 or Case 3.2.

### Case 3.1: Unmarked $P_5$, $\overline{P_5}$, or $C_5$
*(Fixes printed $s(\overline{P_5}) = s(C_5) = 2$ on `dmtcs.232`, p. 34; all three are Jung.)*
- $\tau(P_5) = (5, 1, 1, 2, 3, \mathrm{false}, \mathrm{false})$,
- $\tau(\overline{P_5}) = (5, 0, 1, 1, 2, \mathrm{true}, \mathrm{false})$,
- $\tau(C_5) = (5, 0, 1, 1, 2, \mathrm{true}, \mathrm{false})$.

### Case 3.2: Weak-Marked Spider $H = H_1 \mathbin{\text{②}} H_2$
Here $H_1 = (K', S')$ is obtained from a prime spider without head $(K, S)$ with $K = \{k_0, \dots, k_{l-1}\}$, $S = \{s_0, \dots, s_{l-1}\}$ ($l \ge 2$ for urchin; $l \ge 3$ for starfish, since the $l = 2$ starfish is $P_4$, an urchin with $l = 2$) by replacing at most one vertex of $K \cup S$ (wlog index $0$) by $S_2$ or $K_2$:
- **Sub 1** (`3.2.1.1` / `3.2.2.1`): $K' = K, S' = S$ ($n_1 = 2l$).
- **Sub 2** (`3.2.1.2` / `3.2.2.2`): $K' = K, S' = S \cup \{s_0'\}$, $s_0 s_0' \notin E$ ($n_1 = 2l + 1$).
- **Sub 3** (`3.2.1.3` / `3.2.2.3`): $K' = K, S' = S \cup \{s_0'\}$, $s_0 s_0' \in E$ ($n_1 = 2l + 1$).
- **Sub 4** (`3.2.1.4` / `3.2.2.4`): $K' = K \cup \{k_0'\}$, $k_0 k_0' \in E$, $S' = S$ ($n_1 = 2l + 1$).
- **Sub 5** (`3.2.1.5` / `3.2.2.5`, omitted in `dmtcs.232`): $K' = K \cup \{k_0'\}$, $k_0 k_0' \notin E$, $S' = S$ ($n_1 = 2l + 1$).

And $H_2$ is either $\emptyset$ or a non-empty $P_4$-tidy graph with tuple $(n_2, s_2, p, p_1, p_2, \mathrm{ham}_2, \mathrm{hc}_2)$, completely joined to $K'$ with no edges to $S'$. Set $n = n_1 + n_2$ ($n_2 = 0$ if $H_2 = \emptyset$).

#### 4.1 Wildcard Reduction and Complete Formula Table
For any $F \subseteq V(H)$ ($|F| \le 2$), let $F_1 := F \cap V(H_1)$ and $F_2 := F \cap V(H_2)$. Any path partition $\mathcal{P}$ of $H$ respecting $F$ restricts on $H_2$ to a path partition $\mathcal{Q}$ of $H_2$ of size $q \in [\rho_{F_2}(H_2), n_2]$ respecting $F_2$:
- If $F_2 = \emptyset$: every segment of $\mathcal{Q}$ has $2$ free attachment slots to $K'$, acting identically to a vertex of an independent set $S_q$. Denote the minimum path-partition size of $H_1 \mathbin{\text{②}} S_q$ with forced set $F_1$ (maximized over $|F_1| = e \in \{0, 1, 2\}$) by $g_e(q)$.
- If $|F_2| = 1$: one segment of $\mathcal{Q}$ has $1$ free slot (type-1) and $q - 1$ have $2$ free slots (type-0). Denote the maximum over $|F_1| = e \in \{0, 1\}$ by $h_{e+1}(q)$ ($q \ge 1$).
- If $|F_2| = 2$: either $\mathcal{Q}$ has two type-1 segments and $q - 2$ type-0 segments (cost $j_2(q)$ for $q \ge 2$), or $x, y$ share a single segment $S_{xy}$ of $\mathcal{Q}$ (cost $g_0(q - 1) + 1$). For $H_2 \neq \emptyset$, every row below verifies $g_0(0) + 1 \le g_2(1)$ (handling $q = 1$, where $p = p_1 = p_2 = 1$), and for $q \ge 2$, $g_0(q - 1) + 1 \le j_2(q)$ (or for starfish Sub 4–5 at $q = 2$, $g_0(1) + 1 = 2 \le g_2(p)$ since $p \ge 1 \implies g_2(p) \ge 2$). Moreover, all $6$ functions are non-decreasing for $q \ge 1$ (resp. $q \ge 2$ for $j_2$), and $h_1(p_1) \le g_1(p)$, $h_2(p_1) \le g_2(p)$, $j_2(p_2) \le g_2(p)$ hold via Lemma A(2) ($1 \le p \le p_1 \le p + 1$, $p_2 \le p + 2$).

Thus for $H_2 \neq \emptyset$, $\tau(H)$ depends on $H_2$ **solely through $(n_2, s_2, p)$**:

| Case (`kind`, `sub`, $l$) | $H_2 = \emptyset$: $(s, \rho, \rho_1, \rho_2, \mathrm{ham}, \mathrm{hc})$ | $H_2 \neq \emptyset$: $(s, \rho, \rho_1, \rho_2, \mathrm{ham}, \mathrm{hc})$ |
|---|---|---|
| Urchin 1, 3 ($l \ge 2$) | $(1,\; \lceil \frac{l}{2} \rceil,\; \lceil \frac{l+1}{2} \rceil,\; 1 + \lceil \frac{l}{2} \rceil,\; F,\; F)$ | $(\max(1, s_2),\; \max(p, \lceil \frac{l}{2} \rceil),\; \max(p+1, \lceil \frac{l+1}{2} \rceil),\; \max(p+2, 1 + \lceil \frac{l}{2} \rceil),\; F,\; F)$ |
| Urchin 2 ($l \ge 2$) | $(2,\; \lceil \frac{l+1}{2} \rceil,\; 2 + \lceil \frac{l-1}{2} \rceil,\; 2 + \lceil \frac{l}{2} \rceil,\; F,\; F)$ | $(\max(1, s_2) + 1,\; \max(p+1, \lceil \frac{l+1}{2} \rceil),\; \max(p+2, 2 + \lceil \frac{l-1}{2} \rceil),\; \max(p+3, 2 + \lceil \frac{l}{2} \rceil),\; F,\; F)$ |
| Urchin 4 ($l \ge 2$) | $(1,\; \lfloor \frac{l}{2} \rfloor,\; \max(2, \lceil \frac{l}{2} \rceil),\; \rho_2^{(4,0)},\; F,\; F)$ | $(\max(1, s_2 - 1),\; \max(1, p-1, \lfloor \frac{l}{2} \rfloor),\; \max(p, 2, \lceil \frac{l}{2} \rceil),\; \rho_2^{(4,+)},\; F,\; F)$ |
| Urchin 5 ($l \ge 2$) | $(1,\; \lfloor \frac{l}{2} \rfloor,\; \max(2, \lceil \frac{l}{2} \rceil),\; \rho_2^{(5,0)},\; F,\; F)$ | $(\max(1, s_2 - 1),\; \max(1, p-1, \lfloor \frac{l}{2} \rfloor),\; \max(p, 2, \lceil \frac{l}{2} \rceil),\; \rho_2^{(4,+)},\; F,\; F)$ |
| Starfish 1, 3 ($l \ge 3$) | $(0,\; 1,\; 1,\; 2,\; T,\; F)$ | $(\max(1, s_2),\; p,\; p+1,\; p+2,\; F,\; F)$ |
| Starfish 2 ($l \ge 3$) | $(1,\; 1,\; 2,\; 3,\; F,\; F)$ | $(\max(1, s_2) + 1,\; p+1,\; p+2,\; p+3,\; F,\; F)$ |
| Starfish 4, 5 ($l = 3$) | $(0,\; 1,\; 1,\; 2,\; T,\; F)$ | $(\max(1, s_2) - 1,\; \max(1, p-1),\; \max(1, p),\; \max(2, p+1),\; [p = 1],\; F)$ |
| Starfish 4, 5 ($l \ge 4$) | $(-1,\; 1,\; 1,\; 1,\; T,\; T)$ | $(\max(1, s_2) - 1,\; \max(1, p-1),\; \max(1, p),\; \max(2, p+1),\; [p = 1],\; F)$ |

Here $\rho_2^{(4,0)} = 2$ if $l = 2$, else $\max(3, \lceil \frac{l+1}{2} \rceil)$; $\rho_2^{(5,0)} = 3$ if $l = 2$, else $\max(3, \lceil \frac{l+1}{2} \rceil)$; and $\rho_2^{(4,+)} = \max(p+1, 2)$ if $l = 2$, else $\max(p+1, 3, \lceil \frac{l+1}{2} \rceil)$.

#### 4.2 Proof for All 5 Urchin Subcases ($l \ge 2$)

Set $U(l, q) := \max(q, \lceil l/2 \rceil)$ for $l, q \ge 0$ (so $U(0, q) = q$, and $U(l, q) \le 1 + U(l - 1, q) \le 2 + U(l - 2, q)$).

**Packing lemma for $l$ urchin legs with $S_q$:** Start with $\lceil l/2 \rceil$ paths $[s_0, k_0, k_1, s_1], [s_2, k_2, k_3, s_3], \dots$ (plus $[s_{l-1}, k_{l-1}]$ if $l$ is odd). First subdivide each of the $\lfloor l/2 \rfloor$ clique edges $k_{2i} k_{2i+1}$ with a vertex of $S_q$ (and attach one to $k_{l-1}$ if $l$ is odd), absorbing up to $\lceil l/2 \rceil$ vertices at cost $\lceil l/2 \rceil$. Next split subdivided paths $[s_{2i}, k_{2i}, v, k_{2i+1}, s_{2i+1}]$ into $[s_{2i}, k_{2i}, v]$ and $[v', k_{2i+1}, s_{2i+1}]$ ($+1$ path per $+1$ vertex), absorbing up to $\lfloor l/2 \rfloor$ more vertices (total $l$ at cost $q$). Place any remaining $q - l$ vertices as singletons ($+1$ path each). Total paths $= U(l, q)$.

- **Scattering number $s(H)$:** Subcases 1–4 are established in `dmtcs.232` pp. 35–36 (noting for Sub 4 with $H_2 \neq \emptyset$ that $s(H) = \max(1, s_2 - 1)$ holds for all $s_2$, fixing "$s(H_2) = 1$" to "$s(H_2) \le 1$"). For **Sub 5** ($k_0 \to S_2$), $H_{\text{sub } 5} = H_{\text{sub } 4} \setminus \{k_0 k_0'\}$ (neither complete), so $s(H_{\text{sub } 5}) \ge s(H_{\text{sub } 4})$. Conversely, for any cutset $A$ of $H_{\text{sub } 5}$: if $k_0, k_0'$ are not in distinct components of $H_{\text{sub } 5} \setminus A$, adding $k_0 k_0'$ preserves $c(H \setminus A)$, so $c(H_{\text{sub } 5} \setminus A) - |A| \le s(H_{\text{sub } 4})$; if they are separated, then $A \supseteq N(k_0) = (K \setminus \{k_0\}) \cup \{s_0\} \cup V(H_2)$ (size $l + n_2$), leaving at most $\{k_0, k_0', s_1, \dots, s_{l-1}\}$ ($l + 1$ components), so score $\le 1 - n_2 \le 1 \le s(H_{\text{sub } 4})$. Thus $s(H_{\text{sub } 5}) = s(H_{\text{sub } 4}) \ge 1$. Since $s(H) \ge 1$ in all 5 urchin subcases, $\mathrm{ham}(H) = \mathrm{hc}(H) = \mathrm{false}$.

- **Urchin Sub 1 ($K' = K, S' = S$):** Lower bounds via Lemma B(1) ($U = S \cup S_q, O = K, |O| = l$) and Lemma B(2) ($L = S$); upper bounds detach $[s_i, k_i]$ for forced $k_i \in K$ (or $[x, k_i, s_i]$ for forced $x \in S_q$):
  - $g_0(q) = U(l, q)$;
  - $g_1(q) = 1 + U(l - 1, q) = \max(q + 1, \lceil (l+1)/2 \rceil)$ (lower at $x = k_0$);
  - $h_1(q) = 1 + U(l - 1, q - 1) = \max(q, \lceil (l+1)/2 \rceil)$ ($q \ge 1$);
  - $g_2(q) = 2 + U(l - 2, q) = \max(q + 2, 1 + \lceil l/2 \rceil)$ (lower at $x = k_0, y = k_1$; if $x = k_i, y = s_i$, $[s_i, k_i]$ keeps both as ends);
  - $h_2(q) = 2 + U(l - 2, q - 1) = \max(q + 1, 1 + \lceil l/2 \rceil)$ ($q \ge 1$, lower at $x = k_0, y \in S_q$);
  - $j_2(q) = 2 + U(l - 2, q - 2) = \max(q, 1 + \lceil l/2 \rceil)$ ($q \ge 2$).
  *(Dominance: $g_0(0) + 1 = 1 + \lceil l/2 \rceil \le g_2(1)$; $g_0(m-1) + 1 = j_2(m)$ for $m \ge 2$; $h_1(p_1) \le g_1(p)$, $h_2(p_1) \le g_2(p)$, $j_2(p_2) \le g_2(p)$.)*

- **Urchin Sub 3 ($s_0 \to K_2$):** Lemma B(1) (with twin-$K_2$ pair $\{s_0, s_0'\}$) and Lemma B(2) ($L = S \setminus \{s_0\}, T = \{\{s_0, s_0'\}\}$) yield the identical 6 lower bounds as Sub 1. Replacing $s_0$ by $[s_0, s_0']$ (oriented to place a forced $s_0$ or $s_0'$ at the outer end) matches all 6 upper bounds; for $F_1 = \{s_0, s_0'\}$, detach $[s_0, s_0']$, pack the remaining $l - 1$ legs with $S_q$ in $U(l - 1, q)$ paths, and insert $k_0$ next to $k_1$, giving $1 + U(l - 1, q) \le 2 + U(l - 2, q) = g_2(q)$.

- **Urchin Sub 2 ($s_0 \to S_2$):** Lower bounds via Lemma B(1) ($|S'| = l + 1, |O| = l$) and Lemma B(2) ($L = S'$), using that forcing $k_0$ forces at least one of $s_0, s_0'$ to be isolated:
  - $g_0(q) = 1 + U(l - 1, q) = \max(q + 1, \lceil (l+1)/2 \rceil)$ (detach $[s_0, k_0, s_0']$);
  - $g_1(q) = 2 + U(l - 1, q) = \max(q + 2, 2 + \lceil (l-1)/2 \rceil)$ (lower at $x = k_0$; upper detaches $[s_0, k_0], [s_0']$ if $x = k_0$, else $[s_0, k_0, s_0']$ + $g_1^{(1)}(l - 1, q) \le g_1(q)$);
  - $h_1(q) = 1 + h_1^{(1)}(l - 1, q) = \max(q + 1, \lceil (l+2)/2 \rceil)$ ($q \ge 1$);
  - $g_2(q) = 3 + U(l - 2, q) = \max(q + 3, 2 + \lceil l/2 \rceil)$ (lower at $x = k_0, y = k_1$; upper detaches $[s_0, k_0], [s_0']$ if $k_0 \in F_1$, else $[s_0, k_0, s_0']$ + Sub 1 on $l - 1$ legs, $\le g_2(q)$ including $l = 2$);
  - $h_2(q) = 2 + h_1^{(1)}(l - 1, q) = \max(q + 2, 2 + \lceil l/2 \rceil)$ ($q \ge 1$, lower at $x = k_0, y \in S_q$);
  - $j_2(q) = 1 + j_2^{(1)}(l - 1, q) = \max(q + 1, 1 + \lceil (l+1)/2 \rceil)$ ($q \ge 2$).
  *(Dominance: $g_0(0) + 1 = 1 + \lceil (l+1)/2 \rceil \le 2 + \lceil l/2 \rceil \le g_2(1)$; $g_0(m-1) + 1 = j_2(m)$ for $m \ge 2$; $h_1(p_1) \le g_1(p)$, $h_2(p_1) \le g_2(p)$, $j_2(p_2) \le g_2(p)$ since $1 + \lceil l/2 \rceil \le 2 + \lceil (l-1)/2 \rceil$ and $1 + \lceil (l+1)/2 \rceil \le 2 + \lceil l/2 \rceil$.)*

- **Urchin Sub 4 ($k_0 \to K_2$) and Sub 5 ($k_0 \to S_2$), $l \ge 2$:** The path $W := [k_0, s_0, k_0']$ has both endpoints in $K'$ and never uses $k_0 k_0'$, so every construction below applies verbatim to both Sub 4 and Sub 5. Lower bounds use Lemma B(1) ($U = S \cup S_q, |O| = |K'| = l + 1 \implies k \ge q - 1 + |F \cap K'|$) and Lemma B(2) ($L = S \setminus \{s_0\}$ of size $l - 1$).
  - $g_0(q) = \max(1, q - 1, \lfloor l/2 \rfloor)$: for $l = 2$, $[s_1, k_1, k_0, s_0, k_0']$ ($q = 0$), $[s_1, k_1, v_1, k_0, s_0, k_0']$ ($q = 1$), $[s_1, k_1, v_1, k_0, s_0, k_0', v_2]$ + singletons ($q \ge 2$); for $l \ge 3$, start from $\lfloor l/2 \rfloor$ paths $[s_1, k_1, k_0, s_0, k_0', k_2, s_2], [s_3, k_3, k_4, s_4], \dots$ (plus $[s_{l-1}, k_{l-1}]$ if $l$ even), subdivide the $\lfloor l/2 \rfloor + 1$ clique transitions with $S_q$, then split up to cost $l$ (absorbing $l + 1$ vertices), then add singletons.
  - $g_1(q) = \max(q, 2, \lceil l/2 \rceil)$: lower at $x = k_1$ (Lemma B(1) gives $q$, B(2) gives $\lceil l/2 \rceil$, detaching $[s_1, k_1]$ leaves $W$ giving $\ge 2$). Upper: for $x = k_i$ ($i \ge 1$), detach $[s_i, k_i]$ + $g_0(l - 1, q)$ (for $l = 2$, $[s_1, k_1] + g_0(W, q) = 1 + \max(1, q - 1) = \max(2, q)$); for $x = k_0$ (or $k_0'$), start with $[k_0, s_0, k_0', k_1, s_1]$ + $U(l - 2, \cdot)$ (gives $\max(q, \lceil l/2 \rceil) \le g_1(q)$); for $x = s_0$, use $[s_0, k_0, k_1, s_1], [k_0']$ ($l = 2, q = 0$), $[s_0, k_0, v_1, k_0'], [k_1, s_1]$ ($l = 2, q = 1$), $[s_0, k_0, v_1], [v_2, k_0', k_1, s_1]$ ($l = 2, q = 2$, plus $q - 2$ singletons for $q \ge 3$ — none uses $k_0 k_0'$), $[s_0, k_0, k_1, s_1], [k_0', k_2, s_2]$ ($l = 3$), or $[s_0, k_0, k_1, s_1], [s_2, k_2, k_0', k_3, s_3] + U(l - 4, \cdot)$ ($l \ge 4$), giving $\max(2, q, \lceil l/2 \rceil)$; for $x = s_i$ ($i \ge 1$), use $g_0(q) \le g_1(q)$.
  - $h_1(q) = \max(1, q - 1, \lceil l/2 \rceil)$ ($q \ge 1$): upper uses $[x, k_0, s_0, k_0', k_1, s_1] + U(l - 2, 0)$ (for $q \ge 2$, insert $v_2$ between $k_0'$ and $k_1$, then subdivide/split up to $l + 1$ vertices at cost $q - 1$, then singletons).
  - $g_2(q)$:
    - *$l = 2$, Sub 4:* $\max(q + 1, 2)$ (lower from $x = k_0, y = k_1$ and $g_1(0) = 2$; upper for all pairs at $q = 0, 1$: $(k_0, k_1) \mapsto [k_0, s_0, k_0', v_1], [k_1, s_1]$; $(s_0, k_1) \mapsto [s_0, k_0, v_1, k_0'], [k_1, s_1]$; $(k_0, s_0) \mapsto [s_0, k_0], [k_0', v_1, k_1, s_1]$; $(k_0, k_0') \mapsto [k_0, s_0, k_0'], [v_1, k_1, s_1]$; for $q \ge 2$, add $q - 1$ singletons).
    - *$l = 2$, Sub 5:* $3$ if $q = 0$ (lower at $x = s_0, y = k_1$: since $\deg(s_1) = 1$, $k_1$'s path is $[k_1]$ or $[k_1, s_1]$, leaving $[k_0, s_0, k_0']$ with $s_0$ forced, needing $2$ more paths; upper $3$ covers every pair on $5$-vertex $H_1$); $\max(q + 1, 2)$ if $q \ge 1$ (identical edge-free constructions as Sub 4 above).
    - *$l \ge 3$ (Sub 4 & 5):* $\max(q + 1, 3, \lceil (l+1)/2 \rceil)$ (lower at $x = k_1, y = k_2$; upper: both in $K \setminus \{k_0\}$ detaches $[s_i, k_i], [s_j, k_j]$ + $g_0(l - 2, q)$; one in $K \setminus \{k_0\}$ detaches $[s_1, k_1]$ + $g_1(l - 1, q)$; $\{k_0, k_0'\}$ detaches $W$ + $U(l - 1, q)$; $\{k_0, s_0\}$ detaches $[s_0, k_0]$ + $[s_1, k_1, k_0', k_2, s_2] + U(l - 3, \cdot)$; pairs touching $S \setminus \{s_0\}$ use $g_1(q) \le g_2(q)$).
  - $h_2(q) = \max(q, \lceil (l+1)/2 \rceil)$ ($q \ge 1$): lower at $x = k_1, y \in S_q$ via Lemma B(1) ($q$) and B(2) ($\lceil (l+1)/2 \rceil$). Upper: $x = k_i$ ($i \ge 1$) detaches $[s_i, k_i]$ + $h_1(l - 1, q)$ (for $l = 2$: $q = 1$ gives $[s_1, k_1], [y, k_0, s_0, k_0']$; $q = 2$ gives $[s_1, k_1], [y, k_0, s_0, k_0', v_2]$; $q \ge 3$ adds $q - 2$ singletons, total $\max(2, q)$); $x \in \{k_0, k_0'\}$ uses $[k_0, s_0, k_0', y] + U(l - 1, q - 1)$; $x = s_0$ uses $[s_0, k_0, y], [s_1, k_1, k_0']$ (for $l = 2$; insert $v_2$ between $k_1$ and $k_0'$ for $q = 2$, then singletons) or $[s_0, k_0, y], [s_1, k_1, k_0', k_2, s_2] + U(l - 3, \cdot)$ ($l \ge 3$); $x = s_i$ ($i \ge 1$) uses $h_1(q) \le h_2(q)$.
  - $j_2(q) = 1 + U(l - 1, q - 2) = \max(q - 1, \lceil (l+1)/2 \rceil)$ ($q \ge 2$; upper uses $[x, k_0, s_0, k_0', y] + U(l - 1, q - 2)$).
  *(Dominance: $g_0(0) + 1 = 2 \le g_2(1) = 2$ for $l = 2$, and $1 + \lfloor l/2 \rfloor = \lceil (l+1)/2 \rceil \le g_2(1)$ for $l \ge 3$; $g_0(m-1) + 1 = \max(2, m-1, \lceil (l+1)/2 \rceil) = j_2(m)$ for $m \ge 2$; $h_1(p_1) \le g_1(p)$, $h_2(p_1) \le g_2(p)$, $j_2(p_2) \le g_2(p)$.)*

#### 4.3 Proof for All 5 Starfish Subcases ($l \ge 3$)

Define the strictly alternating Hamiltonian cycle of the unmarked starfish $(K, S)$ (indices modulo $l$):
$$D_l := [k_0, s_2, k_1, s_3, k_2, s_4, \dots, k_{l-1}, s_1, k_0] \qquad (l \ge 3).$$
Every edge is valid since $k_i s_{i+2}$ uses $2 \not\equiv 0 \pmod l$ and $s_{i+2} k_{i+1}$ uses $1 \not\equiv 2 \pmod l$.

- **Scattering number $s(H)$:** Subcases 1–4 are established in `dmtcs.232` pp. 37–38. For **Sub 5** ($k_0 \to S_2$), $H_{\text{sub } 5} = H_{\text{sub } 4} \setminus \{k_0 k_0'\}$ (neither complete), so $s(H_{\text{sub } 5}) \ge s(H_{\text{sub } 4})$. For any cutset $A$ separating $k_0, k_0'$, $A \supseteq N(k_0) = (K \setminus \{k_0\}) \cup (S \setminus \{s_0\}) \cup V(H_2)$ (size $2l - 2 + n_2$), leaving at most $\{k_0, k_0', s_0\}$ ($3$ components), so score $\le 5 - 2l - n_2 \le -1 \le s(H_{\text{sub } 4})$ (as $l \ge 3$). Hence $s(H_{\text{sub } 5}) = s(H_{\text{sub } 4})$: $0$ ($H_2 = \emptyset, l = 3$), $-1$ ($H_2 = \emptyset, l \ge 4$), or $\max(1, s_2) - 1$ ($H_2 \neq \emptyset$).

- **Starfish Sub 1 ($K' = K, S' = S$):** Lower bounds from Lemma B(1) ($U = S \cup S_q, |O| = |K| = l \implies k \ge q + |F \cap K|$) and $k \ge 1$. Upper bounds from $D_l$ (with $P_l := D_l \setminus s_1 k_0$, from $k_0$ to $s_1$): $g_0(q) = \max(1, q)$ ($\mathrm{ham} = T$ for $q = 0$ via $D_l$; $[v_1, k_0] \cup P_l$ + singletons for $q \ge 1$); $g_1(q) = q + 1$; $h_1(q) = q$ ($[x, k_0] \cup P_l$ + singletons); $g_2(q) = q + 2$ (delete one edge of $D_l$ at $x$ and one at $y$, or $xy$ if adjacent, + singletons); $h_2(q) = q + 1$ (Ham path from $x$ + $[y]$ + singletons); $j_2(q) = q$ ($[x, k_0] \cup P_l + [y]$ + singletons).

- **Starfish Sub 2 ($s_0 \to S_2$):** Lemma B(1) adds $+1$ ($|S'| = l + 1, |K'| = l$); upper bounds add $[s_0']$ as a singleton to Sub 1's partition on $H_1 \setminus \{s_0'\}$. All 6 functions equal Sub 1 $+ 1$, and $\mathrm{ham} = \mathrm{hc} = F$ (since $s(H) \ge 1$). *(Fixes missing $+1$ on p. 37.)*

- **Starfish Sub 3 ($s_0 \to K_2$):** Replace $s_0$ in $D_l$ by $[s_0, s_0']$ (both adjacent to $K \setminus \{k_0\}$) to get a Hamiltonian cycle $\widetilde{D}_l$ of $H_1$. Lemma B(1) (with twin-$K_2$ pair $\{s_0, s_0'\}$) and $\widetilde{D}_l$ match all 6 functions of Sub 1 identically (incl. $\mathrm{ham} = T$ when $H_2 = \emptyset$).

- **Starfish Sub 4 ($k_0 \to K_2$) and Sub 5 ($k_0 \to S_2$), $l \ge 3$:** Subdivide edge $k_{l-1} s_1$ of $D_l$ by $k_0'$ (both endpoints lie in $N(k_0')$) to get the Hamiltonian cycle (using **no** edge $k_0 k_0'$):
  $$\widehat{D}_l := [k_0, s_2, k_1, s_3, \dots, k_{l-1}, k_0', s_1, k_0] \qquad (l \ge 3).$$
  - **Hamiltonicity:** For $H_2 = \emptyset$, $\widehat{D}_l$ gives $\mathrm{ham} = T$. For $H_2 \neq \emptyset$: if $p = 1$, inserting a Ham path $Q_1$ of $H_2$ between $k_0'$ and $k_{l-1}$ (replacing edge $k_{l-1} k_0'$ of $\widehat{D}_l$) gives a Hamiltonian cycle; conversely, deleting $K'$ (size $l + 1$) from a Hamiltonian cycle yields $\le l + 1$ segments covering $S \cup V(H_2)$, leaving $\le 1$ segment for $V(H_2)$ (as $|S| = l$), so $p = 1$. Hence $\mathrm{ham}(H) \iff p = 1$.
  - **Fixed Claim 3.2(c) ($\mathrm{hc}(H_1) = \mathrm{true}$ for $l \ge 4$, both Sub 4 and Sub 5):** For distinct $x, y \in V(H_1)$:
    - *(c.1) $\{x, y\} \cap \{k_0, k_0'\} \neq \emptyset$:* By twin symmetry, assume $x = k_0'$. On the strictly alternating cycle $D_l$ of $H_1 \setminus \{k_0'\}$, both neighbors $a, b$ of $y$ lie in $S$ (if $y \in K$) or both lie in $K$ (if $y \in S$). Since $k_0'$ sees all of $V(D_l) \setminus \{k_0, s_0\}$, at least one neighbor (say $a$) is adjacent to $k_0'$; take $[k_0', a] \cup (D_l \setminus ay)$.
    - *(c.2) $x = k_r \in K \setminus \{k_0\}$ ($r \ge 1$) and $y \notin \{k_0, k_0'\}$:* Let $D'$ be the strictly alternating cycle $D_{l-1}$ on $H_1 \setminus \{k_r, s_r, k_0'\}$ (length $2(l - 1) \ge 6$). Note $k_r$ sees all of $D'$, and $s_r$ sees $k_0'$ and all of $K \setminus \{k_r\}$.
      - $y = s_r$: pick $k_t \in K \setminus \{k_0, k_r\}$ and a neighbor $a$ of $k_t$ on $D'$; take $[k_r, a] \cup (D' \setminus a k_t) \cup [k_t, k_0', s_r]$.
      - $y \in K \setminus \{k_r\}$: of the two neighbors $a, b \in S \setminus \{s_r\}$ of $y$ on $D'$, at least one (say $a$) is $\neq s_0$ (so $k_0' a \in E$); take $[k_r, b] \cup (D' \setminus \{ay, by\}) \cup [a, k_0', s_r, y]$.
      - $y = s_0$: let $a, b \in K \setminus \{k_0, k_r\}$ be the neighbors of $s_0$ on $D'$, and let $c \neq s_0$ be the other neighbor of $b$ on $D'$ ($c \in S \setminus \{s_0, s_r\}$, distinct from $a, s_0, b$ as $|V(D')| \ge 6$, with $k_0' c \in E$); take $[k_r, a] \cup (D' \setminus \{a s_0, bc\}) \cup [c, k_0', s_r, b, s_0]$.
      - $y \in S \setminus \{s_0, s_r\}$: write $D'$ around $y$ as $\dots - c' - a - y - b - c - d - \dots$ ($a, b, d \in K \setminus \{k_r\}$, $c, c' \in S \setminus \{s_r, y\}$). Since $|V(D')| \ge 6$, $c \neq c'$; by symmetry assume $c \neq s_0$ (so $k_0' c \in E$). Take $[k_r, a] \cup D'[a \to d] \cup [d, s_r, k_0', c, b, y]$ (omitting only $b, y, c$ from $D'$).
    - *(c.3) $x, y \in S$:* Wlog $x = s_r$ ($r \ge 1$). Let $D'$ be $D_{l-1}$ on $H_1 \setminus \{k_r, s_r, k_0'\}$ and pick a neighbor $a \in K \setminus \{k_r\}$ of $y$ on $D'$; take $[s_r, k_0', k_r, a] \cup (D' \setminus ay)$.
  - **Auxiliary lemma ($H_1 \setminus \{k\}$ is Hamiltonian for all $k \in K'$ when $l \ge 4$):** $k = k_0'$ uses $D_l$; $k = k_0$ replaces $k_0$ by $k_0'$ in $D_l$ (neighbors $s_1, s_2 \neq s_0$); $k = k_r$ ($r \ge 1$) takes $D' = D_{l-1}$ on $H_1 \setminus \{k_r, s_r, k_0'\}$ (length $2l - 2 \ge 6$), which has at least $2l - 6 \ge 2$ edges $(k_a, s_b)$ with $k_a \neq k_0, s_b \neq s_0$, and replaces one by $[k_a, s_r, k_0', s_b]$.
  - **Exact 6 functions ($l \ge 3$, Sub 4 & 5):** Lower bounds via Lemma B(1) ($k \ge q - 1 + |F \cap K'|$) and $k \ge 1$:
    - $g_0(q) = \max(1, q - 1)$ ($\widehat{D}_l$; $[v_1, k_0'] \cup (\widehat{D}_l \setminus k_0' s_1)$; $[v_1, k_0'] \cup (\widehat{D}_l \setminus k_{l-1} k_0') \cup [k_{l-1}, v_2]$ + singletons);
    - $g_1(q) = \max(1, q)$ ($q = 0$: delete edge of $\widehat{D}_l$ at $x$; $q \ge 1$: Ham path of $H_1 \cup \{v_1\}$ from $x$ to $v_1$ + singletons — for $x \in S \cup \{k_0', k_{l-1}\}$, delete $\widehat{D}_l$-edge $xu$ with $u \in K'$ and attach $[u, v_1]$; for $x = k_i$, $0 \le i \le l - 2$, pick neighbor $s_j \neq s_0$ of $k_i$ on $D_l$ and take $(D_l \setminus k_i s_j) \cup [s_j, k_0', v_1]$);
    - $h_1(q) = \max(1, q - 1)$ ($q \ge 1$, same as $g_0(q)$ with $v_1 = x$);
    - $h_2(q) = q$ ($q \ge 1$, reuse $g_1(1) = 1$ with $v_1 = y$ + singletons);
    - $j_2(q) = \max(1, q - 1)$ ($q \ge 2$, $[x, k_0'] \cup (\widehat{D}_l \setminus k_{l-1} k_0') \cup [k_{l-1}, y]$ + singletons);
    - $g_2(q)$: $1$ ($q = 0, l \ge 4$ by Claim 3.2(c)); $2$ ($q = 0, l = 3$, since $s(H_1) = 0$); $q + 1$ ($q \ge 1$: for $l \ge 4$, $g_2(1) = 2$ via Ham cycle of $H_1 \setminus \{x\}$ + $[x, v_1]$ when $x \in K'$, or deleting the two clockwise-oriented incident edges $xu, yw$ of $D_l$ — so $u \neq w$ immediately — to obtain two disjoint paths ending at $u, w \in K$, at least one of which, say $u$, satisfies $u \neq k_0$, and attaching $[v_1, k_0', u]$ when $x, y \in S$; for $l = 3$, verified exhaustively for all pairs on $8$-vertex $H_1 \cup \{v_1\}$ in `verify.py` for both Sub 4 and Sub 5; add $q - 1$ singletons for $q \ge 2$).
  *(Dominance: $g_0(0) + 1 = 2 \le g_2(1) = 2$; for $m = 2$, $g_0(1) + 1 = 2 \le g_2(p)$ since $p \ge 1 \implies g_2(p) = p + 1 \ge 2$; for $m \ge 3$, $g_0(m-1) + 1 = m - 1 = j_2(m) \le g_2(p)$; and $h_1(p_1) \le g_1(p)$, $h_2(p_1) \le g_2(p)$, $j_2(p_2) \le g_2(p)$.)*

---

## 5. Time Complexity and Exact Gap vs. `dmtcs.232`'s Predicate `B(r)`

- **Complexity:** Construct the modular decomposition tree $T(G)$ in $O(n + m)$ time (McConnell–Spinrad 1993 / Cournier–Habib 1994, cited as `[2], [5]` in `dmtcs.232`), identify all `N`-nodes and form the reduced tree $T'(G)$ (`dmtcs.232`, §3.3, p. 33) in $O(n)$ time (since $|V(T(G))| < 2n$ and $\sum_{r \in N} |V(G(r))| < 2n$). Classifying `(kind, sub, l)` at each Case 3.2 `N`-node takes $O(|V(G(r))|)$ time via the split-graph degree check of `dmtcs.232`, p. 31 (checking the twin pair's adjacency distinguishes Sub 2/3 and Sub 4/5 in $O(1)$). In postorder on $T'(G)$: Leaf, Case 3.1, and Case 3.2 take $O(1)$ time; Case 1 (`P`-node, $k$ children) takes $O(k)$ time (track the top two values of $r_{1,i} - r_i$); Case 2 (`S`-node, $k$ children) takes $O(k)$ time (two scans). Since $\sum_{r \in P \cup S} \deg(r) < 2n$, postorder evaluation takes **$O(n)$ time** (unit-cost integer arithmetic on values in $[-n, n]$), and overall recognition from adjacency lists takes **$O(n + m)$ time**.
- **Exact witnesses missed by `dmtcs.232`'s sufficient predicate `B(r)`:**
  - `urchin(l = 2, sub = 4/5) °2 3-sun` ($n = 11$): contains non-Jung `3-sun` ($s = 1, \rho = 2$), yet has $\tau = (11, 1, 1, 2, 3, \mathrm{false}, \mathrm{false})$ — **is Jung**.
  - `starfish(l = 3, sub = 4/5) °2 (3-sun ∨ K_1)` ($n = 14$): contains non-Hamiltonian, non-Jung `3-sun ∨ K_1` ($s = 0, \rho = 1, \mathrm{ham} = \mathrm{false}$), yet has $\tau = (14, 0, 1, 1, 2, \mathrm{true}, \mathrm{false})$ — **is Jung**. *(Whereas `starfish(l = 3, sub = 4/5) °2 3-sun` has $\tau = (13, 0, 1, 2, 3, \mathrm{false}, \mathrm{false})$ — **not Jung**.)*
  - `urchin(l = 2, sub = 5, H_2 = ∅)`: $\rho_2 = 3$ vs. $2$ in `sub = 4`, propagating into Case 1/2 ancestors.

---

## Verification Summary

`verify.py` (pure Python standard library, `724` lines, AST-audited with `imports=['ast', 'sys']`, `binops=['Add', 'Mult', 'Sub']`, `augops=['Add', 'Sub']`, `unops=['Not', 'USub']`, `fconsts=0`, `open_calls=1`, `nodes=6263`; all occurrences of banned-function names/substrings lie strictly inside the docstring/self-audit/print strings: `float`/`pow` in L1 docstring, `open` call at L15, banned-name set `{'float'..'divmod'}` at L22, `float`/`complex` `Name` checks at L32, error string at L33, `open` strings at L40/41/45/51, and `open_calls=` in the L511 printout; zero divisions, mods, powers, shifts, or bitwise operators) executed with `.venv/bin/python -B -W error -u verify.py` (exit `0`, `4.68s`):

```text
AST_SELF_AUDIT=PASS imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] augops=['Add', 'Sub'] unops=['Not', 'USub'] open_calls=1 nodes=6263
CLEAN_GIAKOUMAKIS97_JUNG_P4TIDY_OK base=17 u2=76 s2=76 u3=24 s3=24 c32=91 nested=4
ALL_CHECKS_PASSED
```

*(Checks: `17` base graphs incl. `K_1, P_5, coP_5, C_5, 3-sun`; Case 1/2 swap fix `K_2 + K_2` and `K_2 ∨ K_2`; `76` Parallel and `76` Series $k=2$ pairs; `24` Parallel and `24` Series $k=3$ triples incl. `P_3 + K_1`; `91` exact brute-force Case 3.2 checks across all 10 subcases incl. `3.2.1.5` & `3.2.2.5`, `urchin(l=2, sub=4/5) °2 K_1`, and `starfish(l=3, sub=4/5) °2 K_1`; explicit `11`-vertex Hamiltonian path for `urchin(l=2, sub=5) °2 3-sun` and `14`-vertex Hamiltonian cycle for `starfish(l=3, sub=5) °2 (3-sun ∨ K_1)`; `urchin(l=2, sub=4/5)` `rho_2 = 2` vs `3`; `starfish(l=4, sub=5)` `s=-1, hc=True`; and `4` nested multi-level compositions.)*

---

## Scope and Non-Claims

- Settles the exact `IFF` characterization and linear-time recognition of **Jung $P_4$-tidy graphs** (`dmtcs.232`, Problem p. 39).
- The **$O(n)$** evaluation bound assumes the modular decomposition tree $T(G)$ is given (with unit-cost arithmetic on integers in $[-n, n]$); total recognition time from adjacency lists is **$O(n + m)$**.
- Does **not** extend to graph classes strictly containing $P_4$-tidy graphs.
- `verify.py` verifies all finite base cases, Case 1/2/3.2 recurrences on small graphs, and explicit witness paths/cycles; the full theorem holds for all $n$ by the proofs in §§2–5.
- **Not externally peer reviewed and not formalized in Lean 4.**

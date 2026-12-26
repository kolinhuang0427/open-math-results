# Polynomial-Time Algorithm for `BICLIQUE VERTEX-PARTITION` on Convex Bipartite Graphs

## 1. Problem Statement and Main Theorem

Source: Oleg Duginov, *Partitioning the vertex set of a bipartite graph into complete bipartite subgraphs*, *Discrete Mathematics & Theoretical Computer Science* **16:3** (2014), 203–214 (`doi:10.46298/dmtcs.2090`, `hal:hal-01188904` v1; canonical VoR PDF `401,178` bytes, `12` pp. matching printed `pp. 203–214`, SHA-256 `0864d0e21cd37d08cdf4359b8a9190cf85b0bcc4147487d0718fde3591be50e9`), §5 Conclusion and further work (p. 212; also noted in §4.1, p. 209):

> To refine the borderline between polynomial time solvability and NP-completeness, it would be interesting to establish the computational complexity of the given graph problem for convex bipartite graphs and for chordal bipartite graphs.

**Definitions (pp. 204, 209).** All graphs are finite, undirected, and simple. A *biclique* of a graph $G = (V, E)$ is a connected complete bipartite (not necessarily induced) subgraph of $G$; a single vertex $K_1$ is a biclique. A *biclique vertex-cover* of $G$ is a set of bicliques whose vertex sets cover $V(G)$, and a *biclique vertex-partition* is one whose bicliques are pairwise vertex-disjoint. The *biclique vertex-partition number* $b(G)$ is the minimum size of a biclique vertex-partition of $G$ (with $b(\emptyset) = 0$). The decision problem $\mathrm{Biclique Vertex-Partition}$ asks, given $G$ and an integer $k \ge 1$, whether $b(G) \le k$.

A bipartite graph $G = ((X, Y), E)$ is *convex on $X$* if there exists a linear ordering $x_0, x_1, \dots, x_{n-1}$ of $X$ such that for every $y \in Y$, its neighborhood $N_G(y)$ consists of consecutive vertices in this ordering (either empty or $\{x_i : l_y \le i \le r_y\}$ for integers $0 \le l_y \le r_y \le n - 1$). A bipartite graph is *convex bipartite* if it is convex on $X$ or on $Y$.

*(Note: By Booth and Lueker [J. Comput. Syst. Sci. **13** (1976), 335–379], given any bipartite graph $G = ((X, Y), E)$ with $|X| = n$, $|Y| = m$, $|E| = e$, testing the consecutive-ones property on its biadjacency matrix $M \in \{0, 1\}^{m \times n}$ and its transpose $M^T$ decides whether $G$ is convex bipartite and, when it is, outputs a convex ordering in linear time $O(n + m + e)$.)*

**Theorem 1.** *The $\mathrm{Biclique Vertex-Partition}$ problem is solvable in polynomial time on convex bipartite graphs. Specifically, given a convex bipartite graph $G = ((X, Y), E)$ with $|X| = n$, $|Y| = m$, and $|E| = e$ (with or without a convex ordering), the exact value $b(G)$ can be computed in time $O(N^3 + n + m + e)$, where $N = n$ if $G$ is convex on $X$ and $N = m$ if $G$ is convex on $Y$.*

*(Remark: In particular, this also recovers polynomial-time solvability on biconvex bipartite graphs and bipartite permutation graphs, without requiring perfection of $G^2$.)*

---

## 2. Reduction to Interval Cover-and-Stab

Assume without loss of generality (swapping $X$ and $Y$ if necessary) that $G = ((X, Y), E)$ is convex on $X$ with a given ordering $x_0, \dots, x_{n-1}$.

### Step 1: Removing isolated vertices

Let $X_{\mathrm{iso}} := \{x \in X : N_G(x) = \emptyset\}$ and $Y_{\mathrm{iso}} := \{y \in Y : N_G(y) = \emptyset\}$. Because every biclique is connected, an isolated vertex cannot share a biclique with any other vertex, so it must form its own $K_1$ in every biclique vertex-partition. Hence
$$b(G) = |X_{\mathrm{iso}}| + |Y_{\mathrm{iso}}| + b(G'), \qquad G' := G - (X_{\mathrm{iso}} \cup Y_{\mathrm{iso}}).$$
Moreover, $G' = ((X', Y'), E)$ remains convex on $X' := X \setminus X_{\mathrm{iso}}$ under the induced subsequence ordering (re-indexed as $0, 1, \dots, n' - 1$), because no vertex of $X_{\mathrm{iso}}$ belonged to any $N_G(y)$. If $n' = 0$ (equivalently $Y' = \emptyset$), then $b(G') = 0$ and we output $|X_{\mathrm{iso}}| + |Y_{\mathrm{iso}}|$.

Assume now that $n' \ge 1$, $|Y'| = m' \ge 1$, every $x \in \{0, \dots, n' - 1\}$ lies in $N_{G'}(y)$ for at least one $y \in Y'$, and every $y \in Y'$ has a nonempty interval neighborhood $N_{G'}(y) = [l_y, r_y] \subseteq \{0, \dots, n' - 1\}$ (meaning $\{x \in \mathbb{Z} : l_y \le x \le r_y\}$).

### Step 2: Supported intervals and the minimal interval antichain

Call a nonempty interval $I = [L, R] \subseteq \{0, \dots, n' - 1\}$ ($0 \le L \le R < n'$) *supported* if there exists $y \in Y'$ with $I \subseteq [l_y, r_y]$. For each $x \in \{0, \dots, n' - 1\}$, define
$$R_{\max}(x) := \max\{r_y : y \in Y',\; l_y \le x \le r_y\}.$$
Since $x$ is not isolated, the set is nonempty and satisfies $x \le R_{\max}(x) < n'$. Observe that for any $0 \le L \le R < n'$,
$$[L, R] \text{ is supported} \iff \exists y \in Y' \text{ with } l_y \le L \text{ and } R \le r_y \iff R \le R_{\max}(L).$$
In particular, every singleton $[x, x]$ is supported. (Note: any $y \in Y'$ with $l_y \le L$ and $r_y < L$ satisfies $r_y < L \le R_{\max}(L)$, so $\max\{r_y : l_y \le L \le r_y\} = \max\{r_y : l_y \le L\} = \max_{l \le L} \max\{r_y : l_y = l\}$, computable in $O(n' + m')$ time via bucket maxima and a single prefix-maximum pass.)

Let $\mathcal{J} = \{J_0, J_1, \dots, J_{s-1}\}$, with $J_j = [l_j, r_j]$, be the set of inclusion-minimal intervals in $\{[l_y, r_y] : y \in Y'\}$ (with duplicates removed), sorted by increasing left endpoint. Since $\mathcal{J}$ is a nonempty antichain under inclusion:
- $1 \le s \le n'$;
- $0 \le l_0 < l_1 < \dots < l_{s-1} < n'$ and $0 \le r_0 < r_1 < \dots < r_{s-1} < n'$;
- for every $y \in Y'$, there exists $J_j \in \mathcal{J}$ with $J_j \subseteq [l_y, r_y]$.

*(Computing $\mathcal{J}$ takes $O(n' + m')$ time: bucket-sort the pairs $(l_y, r_y)$ by decreasing $l_y$ and increasing $r_y$, scan once keeping a pair $(l, r)$ iff $r < r_{\min}$ and updating $r_{\min} \leftarrow r$, and finally reverse the kept list to obtain increasing $l_j$. Check: a pair $(l, r)$ is dominated by or equal to an earlier pair $(l', r')$ iff $l' \ge l$ and $r' \le r$, which occurs iff $r \ge \min\{r' : (l', r') \text{ precedes } (l, r) \text{ in the sorted order}\} = r_{\min}$.)*

### Lemma 1 (Supported Interval-Cover Characterization)

*For every integer $k \ge 1$, $b(G') \le k$ if and only if there exists a family $\mathcal{I}$ of at most $k$ supported nonempty intervals in $\{0, \dots, n' - 1\}$ such that:*
1. $\bigcup_{I \in \mathcal{I}} I = \{0, \dots, n' - 1\}$; *and*
2. *for every $j \in \{0, \dots, s - 1\}$, there exists $I \in \mathcal{I}$ with $I \subseteq J_j$.*

*Proof.* First recall the observation of Fleischner et al. (2009; reproduced in Duginov p. 204): a graph has a biclique vertex-cover of size at most $k$ iff it has a biclique vertex-partition of size at most $k$. (Given two distinct bicliques $B_1, B_2$ with nonempty intersection $S = V(B_1) \cap V(B_2)$ and remainders $S_1 = V(B_1) \setminus S$, $S_2 = V(B_2) \setminus S$: if $S_1 = \emptyset$ or $S_2 = \emptyset$, drop the contained biclique; if $B_1 - S$ is a biclique, replace $B_1$ by $B_1 - S$; otherwise $S_1$ is contained in one side of $B_1$, so some vertex $u \in S$ is adjacent to every vertex of $S_1$ — if $B_2$ is not a star centered at $u$, replace $(B_1, B_2)$ by the vertex-disjoint pair $(B_2 - u,\; (\{u\}, S_1))$, and if $B_2$ is a star centered at $u$, merge $B_2$ and $(\{u\}, S_1)$ into a single star centered at $u$. Each step leaves the cover valid, does not increase its cardinality, and strictly decreases $\sum_i |V(B_i)|$.)

- **($\Leftarrow$):** Given $\mathcal{I}$ with $|\mathcal{I}| \le k$, for each $I \in \mathcal{I}$ define $B_I := \{y \in Y' : I \subseteq [l_y, r_y]\}$. Because $I$ is supported and nonempty, both $I$ and $B_I$ are nonempty, and in $G'$ every vertex of $I$ is adjacent to every vertex of $B_I$, so $(I, B_I)$ is a biclique of $G'$. Condition (1) ensures every $x \in X'$ lies in some $I$. For every $y \in Y'$, choose $J_j \in \mathcal{J}$ with $J_j \subseteq [l_y, r_y]$ and by condition (2) choose $I \in \mathcal{I}$ with $I \subseteq J_j$; then $I \subseteq [l_y, r_y]$, so $y \in B_I$. Thus $\{(I, B_I) : I \in \mathcal{I}\}$ is a biclique vertex-cover of $G'$ of size at most $k$, giving $b(G') \le k$.
- **($\Rightarrow$):** Let $\{(A_t, B_t) : 1 \le t \le r\}$ ($r \le k$) be a biclique vertex-partition of $G'$. For each $t$:
  - If $A_t \neq \emptyset$ and $B_t \neq \emptyset$, set $I_t := [\min A_t, \max A_t]$. For every $y \in B_t$, since $A_t \subseteq [l_y, r_y]$, we have $l_y \le \min A_t \le \max A_t \le r_y$, so $I_t \subseteq [l_y, r_y]$. Thus $I_t$ is supported, $A_t \subseteq I_t$, and every $y \in B_t$ satisfies $I_t \subseteq [l_y, r_y]$.
  - If $B_t = \emptyset$, connectedness forces $|A_t| = 1$, say $A_t = \{x\}$; set $I_t := [x, x]$, which is supported and contains $A_t$.
  - If $A_t = \emptyset$, connectedness forces $|B_t| = 1$, say $B_t = \{y\}$; set $I_t := [l_y, l_y]$, which is supported and satisfies $I_t \subseteq [l_y, r_y]$.
  Let $\mathcal{I} := \{I_1, \dots, I_r\}$ (size at most $k$). Then $\bigcup_t I_t \supseteq \bigcup_t A_t = X'$, giving (1). For each $J_j \in \mathcal{J}$, pick a vertex $y_j \in Y'$ with $[l_{y_j}, r_{y_j}] = J_j$; letting $B_t$ be the set containing $y_j$, we have $I_t \subseteq [l_{y_j}, r_{y_j}] = J_j$, giving (2). $\square$

### Lemma 2 (Canonical Partition-Plus-Singletons Form)

*For every integer $k \ge 1$, $b(G') \le k$ if and only if there exist:*
- *supported nonempty consecutive intervals $A_1, \dots, A_{k_1}$ ($k_1 \ge 1$) partitioning $\{0, \dots, n' - 1\}$, with $A_i = [u_i, v_i]$ satisfying $u_1 = 0$, $u_{i+1} = v_i + 1$ for $1 \le i < k_1$, and $v_{k_1} = n' - 1$; and*
- *points $p_1, \dots, p_{k_2} \in \{0, \dots, n' - 1\}$ ($k_2 \ge 0$),*

*such that $k_1 + k_2 \le k$ and every $J_j \in \mathcal{J}$ either contains some $A_i$ ($A_i \subseteq J_j$) or contains some $p_r$ ($p_r \in J_j$).*

*Proof.* ($\Leftarrow$) Immediate from Lemma 1, since every singleton $[p_r, p_r]$ is supported.

($\Rightarrow$) Let $\mathcal{I}$ be a family of at most $k$ supported nonempty intervals satisfying (1)–(2) of Lemma 1. Choose an inclusion-minimal subfamily $\mathcal{P} \subseteq \mathcal{I}$ (treated as a set, removing any duplicate intervals) that still satisfies $\bigcup_{I \in \mathcal{P}} I = \{0, \dots, n' - 1\}$, and write $k_1 := |\mathcal{P}| \ge 1$ and $k_2 := |\mathcal{I}| - k_1 \ge 0$ (counting remaining intervals with multiplicity, so $k_1 + k_2 = |\mathcal{I}| \le k$).

Order $\mathcal{P} = \{I_1, \dots, I_{k_1}\}$ with $I_i = [L_i, R_i]$ so that $L_1 \le L_2 \le \dots \le L_{k_1}$. By inclusion-minimality, no interval in $\mathcal{P}$ is contained in another: hence $L_1 < L_2 < \dots < L_{k_1}$ and $R_1 < R_2 < \dots < R_{k_1}$. Coverage of $0$ and $n' - 1$ yields $L_1 = 0$ and $R_{k_1} = n' - 1$. For every $1 \le i < k_1$, the point $R_i + 1 \in \{0, \dots, n' - 1\}$ is not covered by any $I_a$ with $a \le i$ (as $R_a \le R_i$), so it must lie in some $I_b$ with $b \ge i + 1$, giving $L_{i+1} \le L_b \le R_i + 1$.

Define $A_1 := [L_1, R_1]$ and $A_i := [R_{i-1} + 1, R_i]$ for $2 \le i \le k_1$. Each $A_i$ is nonempty (as $R_i > R_{i-1}$), satisfies $A_i \subseteq I_i$ (as $L_i \le R_{i-1} + 1$), and is therefore supported; moreover $A_1, \dots, A_{k_1}$ partition $\{0, \dots, n' - 1\}$ consecutively, and every $J_j \supseteq I_i$ also satisfies $J_j \supseteq A_i$. For each of the $k_2$ intervals $I \in \mathcal{I} \setminus \mathcal{P}$, choose any point $p \in I$; then every $J_j \supseteq I$ satisfies $p \in J_j$. $\square$

---

## 3. Exact $O(n^3 + m + e)$ Dynamic Program

Define the precomputed jump array `jump[0..s-1]` by
$$\mathrm{jump}[q] := \max\bigl(\{q + 1\} \cup \{j + 1 : q \le j < s,\; l_j \le r_q\}\bigr) \in \{q + 1, \dots, s\}.$$
*(Equivalently, $\mathrm{jump}[q]$ is the smallest index $j \ge q$ with $l_j > r_q$, or $s$ if none exists. Since $l_q \le r_q$, we always have $\mathrm{jump}[q] \ge q + 1$. Since $l_j$ and $r_q$ are strictly increasing, `jump` is computed in $O(s)$ time via two pointers.)*

Define a DP table $\mathrm{dp}[x][q]$ for $0 \le x \le n'$ and $0 \le q \le s$, initialized to $+\infty$ except $\mathrm{dp}[0][0] = 0$. Process $x = 0, 1, \dots, n'$ in increasing order:
1. **Singleton transition (at current $x$, process $q = 0, 1, \dots, s - 1$ in increasing order):**
   $$\mathrm{dp}[x][\mathrm{jump}[q]] \leftarrow \min\bigl(\mathrm{dp}[x][\mathrm{jump}[q]],\; \mathrm{dp}[x][q] + 1\bigr).$$
   *(Think of placing the singleton point $p := r_q$.)*
2. **Partition-interval transition (if $x < n'$, for each $q \in \{0, \dots, s\}$):**
   Let $v_{\lim}(x, q) := R_{\max}(x)$ if $q = s$, and $v_{\lim}(x, q) := \min(R_{\max}(x), r_q)$ if $q < s$.
   Let $q'(x, q) := \max(\{q\} \cup \{j + 1 : q \le j < s,\; l_j \le x\})$.
   For every integer $v$ with $x \le v \le v_{\lim}(x, q)$:
   $$\mathrm{dp}[v + 1][q'(x, q)] \leftarrow \min\bigl(\mathrm{dp}[v + 1][q'(x, q)],\; \mathrm{dp}[x][q] + 1\bigr).$$
   *(Think of placing the supported consecutive interval $A := [x, v]$.)*

Return $\mathrm{dp}[n'][s]$ (so the algorithm outputs $|X_{\mathrm{iso}}| + |Y_{\mathrm{iso}}| + \mathrm{dp}[n'][s]$).

### Lemma 3 (Correctness and Complexity)

*$\mathrm{dp}[n'][s] = b(G')$, and the algorithm computes $b(G)$ in time $O(N^3 + n + m + e)$.*

*Proof.*

**Upper bound ($b(G') \le \mathrm{dp}[n'][s]$).** Notice that the transition graph is a DAG ordered lexicographically by $(x, q)$ (since $\mathrm{jump}[q] \ge q + 1$ and $v + 1 \ge x + 1$). Note that $\mathrm{dp}[n'][s] < +\infty$ (for instance, repeatedly taking Transition 2 with $v = x$ and Transition 1 whenever $r_q < x$ yields a finite path). Fix any minimum-cost path from $(0, 0)$ to $(n', s)$ in the transition DAG, of length $\mathrm{dp}[n'][s]$. Collect:
- each interval $A = [x, v]$ used in a Transition 2 step (validly supported because $v \le v_{\lim}(x, q) \le R_{\max}(x)$); these intervals consecutively partition $\{0, \dots, n' - 1\}$ since $x$ starts at $0$, advances from $x$ to $v + 1$, and ends at $n'$;
- each singleton $p = r_q$ used in a Transition 1 step.

Check that every $J_j \in \mathcal{J}$ ($0 \le j < s$) is satisfied: as $q$ advances from $0$ to $s$, some transition moves $q$ from $q_0 \le j$ to $q_1 > j$.
- If it is a Transition 1 step at $q_0$, then $q_0 \le j < \mathrm{jump}[q_0]$, so $l_j \le r_{q_0}$ (by definition of $\mathrm{jump}[q_0]$) and $r_{q_0} \le r_j$ (since $q_0 \le j$ and $r$ is strictly increasing). Thus $p = r_{q_0} \in [l_j, r_j] = J_j$.
- If it is a Transition 2 step with $A = [x, v]$ at $(x, q_0)$, then $q_0 \le j < q'(x, q_0) \le s$ (in particular $q_0 < s$), so $l_j \le x$ (by definition of $q'(x, q_0)$) and $v \le v_{\lim}(x, q_0) \le r_{q_0} \le r_j$ (since $q_0 \le j$). Thus $A = [x, v] \subseteq [l_j, r_j] = J_j$.

By Lemma 2, $b(G') \le \mathrm{dp}[n'][s]$.

**Lower bound ($\mathrm{dp}[n'][s] \le b(G')$).** Let $A_1, \dots, A_{k_1}$ ($A_i = [u_i, v_i]$) and $p_1, \dots, p_{k_2}$ be a canonical solution from Lemma 2 with $k_1 + k_2 = b(G')$. Set $u_{k_1 + 1} := n'$. Define the set of intervals not covered by any $A_i$:
$$\mathcal{J}_{\mathrm{rem}} := \{j \in \{0, \dots, s - 1\} : \nexists i \in \{1, \dots, k_1\},\; A_i \subseteq J_j\}.$$
Since $\{p_1, \dots, p_{k_2}\}$ hits every $J_j$ with $j \in \mathcal{J}_{\mathrm{rem}}$, define the greedy stabbing sequence $g_1, \dots, g_h$ of $\mathcal{J}_{\mathrm{rem}}$ by setting $U_0 := \mathcal{J}_{\mathrm{rem}}$ and, while $U_{r-1} \neq \emptyset$, letting $j_r := \min U_{r-1}$, $g_r := r_{j_r}$, and $U_r := \{j \in U_{r-1} : l_j > g_r\}$ (noting that for $j \in U_{r-1}$ we have $r_j \ge r_{j_r} = g_r$, so $g_r \in J_j \iff l_j \le g_r$).

*Claim: $h \le k_2$.* We prove by induction on $t \ge 0$ that $U_t$ can be stabbed by at most $k_2 - t$ points (so $U_{k_2} = \emptyset$ and $h \le k_2$). The base case $t = 0$ holds via $\{p_1, \dots, p_{k_2}\}$. If $U_t \neq \emptyset$ is stabbed by $P$ with $|P| \le k_2 - t$, let $p_{\min} := \min P$. Some $p \in P$ hits $j_{t+1} \in U_t$, so $p_{\min} \le p \le r_{j_{t+1}} = g_{t+1}$. Every $j \in U_t$ hit by $p_{\min}$ satisfies $l_j \le p_{\min} \le g_{t+1} \le r_j$, so $g_{t+1} \in J_j$ and $j \notin U_{t+1}$. Thus $P \setminus \{p_{\min}\}$ (of size $|P| - 1 \le k_2 - (t + 1)$) stabs $U_{t+1}$.

Now construct a valid path in the DP transition DAG from $(0, 0)$ to $(n', s)$ of cost $k_1 + h \le b(G')$, maintaining state $(u_i, q)$ with $1 \le i \le k_1 + 1$, $0 \le r \le h$, and $0 \le q \le s$ satisfying the invariant:
- **(I1)** every $j \in \{0, \dots, q - 1\}$ is covered by $\{A_1, \dots, A_{i-1}\} \cup \{g_1, \dots, g_r\}$;
- **(I2)** no $j \in \{q, \dots, s - 1\}$ is covered by $\{A_1, \dots, A_{i-1}\} \cup \{g_1, \dots, g_r\}$;
- **(I3)** $\mathrm{dp}[u_i][q] \le (i - 1) + r$.

Initially $(i, r, q) = (1, 0, 0)$, where (I1)–(I2) hold vacuously and (I3) holds since $\mathrm{dp}[0][0] = 0$. While $(i, q) \neq (k_1 + 1, s)$:
- **Case A ($i \le k_1$ and either $q = s$ or $v_i \le r_q$):**
  Since $A_i = [u_i, v_i]$ is supported, $v_i \le R_{\max}(u_i)$, so $u_i \le v_i \le v_{\lim}(u_i, q)$. Take Transition 2 with $v := v_i$ from $(u_i, q)$ to $(v_i + 1, q') = (u_{i+1}, q')$, where $q' = q'(u_i, q)$.
  - For every $j$ with $q \le j < q'$ (possible only if $q < s$), we have $l_j \le u_i$ and $v_i \le r_q \le r_j$, so $A_i \subseteq J_j$. Combined with (I1), this proves (I1) for $(i + 1, r, q')$.
  - For every $j$ with $q' \le j < s$, we have $l_j > u_i$, so $A_i \not\subseteq J_j$. Combined with (I2), this proves (I2) for $(i + 1, r, q')$.
  - Transition 2 gives $\mathrm{dp}[u_{i+1}][q'] \le \mathrm{dp}[u_i][q] + 1 \le i + r$, proving (I3).
  Update $(i, q) \leftarrow (i + 1, q')$.
- **Case B ($q < s$ and either $i = k_1 + 1$ or $v_i > r_q$):**
  We claim $q \in U_r$ and $q = j_{r+1} = \min U_r$ (in particular $r < h$). First, $A_a \not\subseteq J_q$ for all $a < i$ by (I2); and for all $a \ge i$ (if any), $\max A_a = v_a \ge v_i > r_q$, so $A_a \not\subseteq J_q$. Thus $q \in \mathcal{J}_{\mathrm{rem}}$. By (I2), $q$ is not covered by $\{g_1, \dots, g_r\}$, so $q \in U_r$. By (I1), every $j < q$ is covered by $\{A_1, \dots, A_{i-1}\} \cup \{g_1, \dots, g_r\}$; since no $j \in \mathcal{J}_{\mathrm{rem}}$ is covered by any $A_a$, every $j \in \mathcal{J}_{\mathrm{rem}}$ with $j < q$ is covered by $\{g_1, \dots, g_r\}$, hence $j \notin U_r$. Therefore $q = \min U_r = j_{r+1}$ and $r_q = g_{r+1}$.

  Take Transition 1 from $(u_i, q)$ to $(u_i, \mathrm{jump}[q])$.
  - For every $j$ with $q \le j < \mathrm{jump}[q]$, we have $l_j \le r_q = g_{r+1} \le r_j$, so $g_{r+1} \in J_j$. Combined with (I1), this proves (I1) for $(i, r + 1, \mathrm{jump}[q])$.
  - For every $j$ with $\mathrm{jump}[q] \le j < s$, we have $l_j > r_q = g_{r+1}$, so $g_{r+1} \notin J_j$. Combined with (I2), this proves (I2) for $(i, r + 1, \mathrm{jump}[q])$.
  - Transition 1 gives $\mathrm{dp}[u_i][\mathrm{jump}[q]] \le \mathrm{dp}[u_i][q] + 1 \le (i - 1) + (r + 1)$, proving (I3).
  Update $(r, q) \leftarrow (r + 1, \mathrm{jump}[q])$.

At every step, $i + q$ strictly increases (while remaining bounded by $k_1 + 1 + s$), so the process terminates at $(i, q) = (k_1 + 1, s)$ with $r \le h$. By (I3), $\mathrm{dp}[n'][s] \le k_1 + r \le k_1 + h \le k_1 + k_2 = b(G')$.

**Running time.** Recognizing convexity and finding a convex ordering takes $O(n + m + e)$ time (Booth–Lueker 1976). Removing isolated vertices, computing $R_{\max}$ (bucket maxima plus prefix maxima), bucket-sorting, deduplicating, reversing to form $\mathcal{J}$, and computing `jump` take $O(n' + m')$ time (bucket sort on $\{0, \dots, n' - 1\}$). Since $s \le n' \le N$:
- Transition 1 runs over $(n' + 1) \cdot s = O(N^2)$ pairs $(x, q)$ in $O(1)$ time each.
- Transition 2 runs over $n' \cdot (s + 1) = O(N^2)$ pairs $(x, q)$, iterating over at most $n'$ values of $v$ (and computing $q'(x, q)$ incrementally in $O(1)$ amortized time by increasing $q$ for fixed $x$), taking $O(N^3)$ time total.

Hence the total running time is $O(N^3 + n + m + e)$, polynomial in the input size $|V(G)| + |E(G)|$. This proves Theorem 1. $\square$

---

## Scope and Non-Claims

- Internal proof and exact finite verification only; this work is **not externally peer-reviewed and not formalized in Lean 4**.
- **What is proved:** $\mathrm{Biclique Vertex-Partition}$ is in $\mathrm{P}$ on all **convex bipartite graphs** (exact $O(N^3 + n + m + e)$ algorithm, resolving the convex bipartite half of Duginov [*DMTCS* **16:3**, 2014, §4.1 p. 209 & §5 p. 212]).
- **What is NOT claimed:**
  1. This proof does **not** resolve the complexity of $\mathrm{Biclique Vertex-Partition}$ on general **chordal bipartite graphs** (the second class mentioned in §5, p. 212), nor on star-convex or tree-convex bipartite graphs.
  2. For finding a consecutive-ones convex ordering from an unordered bipartite graph in linear time $O(n + m + e)$, we invoke the standard theorem of Booth and Lueker (1976) rather than re-proving PQ-tree recognition inside this file.
  3. The finite checks in `verify.py` verify the DP against exact raw biclique vertex-cover/partition brute force (including non-contiguous bicliques, isolated vertices, supersets, and Duginov's Fig. 4 graph) on small graphs only; they do not replace the general proof above.

# Proof: Optimal Clique-Tree Traversal Ordering for `Snowball–Separators` APSP in $O(m^2) \subseteq O(n w_d^2 + n^2 s_d)$ Time

## 1. Problem Statement and Main Theorem

In Planken, de Weerdt, and van der Krogt (*Journal of Artificial Intelligence Research* **43**, 2012, pp. 353–388, §3.3 Algorithm 6 & Theorem 6, pp. 364–366, and §5, p. 382), `Snowball–Separators` computes all-pairs shortest paths on an $n$-vertex directed graph (triangulated along a vertex ordering $d$ with induced width $w_d$ and largest minimal-separator size $s_d \le w_d$) in time $O(n w_d^2 + n^2 s_d)$ using a clique tree $T = (C, E)$ of maximal cliques of the triangulated chordal graph, with $m = |C|$.

A traversal chooses a root $r \in C$ and an ordering $\pi = (v_1, \dots, v_{m-1})$ of $C \setminus \{r\}$ such that each $v_i$ is adjacent in $T$ to a unique already-visited neighbor $p(v_i) \in \{r, v_1, \dots, v_{i-1}\}$ (its parent in $T$ rooted at $r$). Letting $V_{\mathrm{visited}}^{\mathrm{before}}(v) = V_r \cup \bigcup_{u \prec_\pi v} V_u$, $V_{\mathrm{sep}}(v) = V_v \cap V_{p(v)}$ of size $s_v = |V_{\mathrm{sep}}(v)|$, $V_{\mathrm{new}}(v) = V_v \setminus V_{p(v)}$ of size $p_v = |V_{\mathrm{new}}(v)|$, and $V_{\mathrm{other}}(v) = V_{\mathrm{visited}}^{\mathrm{before}}(v) \setminus V_v$ (by the running-intersection property, any vertex in $V_v$ already present in some previously visited clique must lie in $V_{p(v)}$, so $V_v \cap V_{\mathrm{visited}}^{\mathrm{before}}(v) = V_{\mathrm{sep}}(v)$ and hence $|V_{\mathrm{other}}(v)| = |V_{\mathrm{visited}}^{\mathrm{before}}(v)| - s_v$), the two objectives posed in §3.3 (p. 366) are:

- **(M0) Exact Algorithm 6 inner-loop iteration count:**
  $$\mathrm{Ops}_0(r, \pi) = \sum_{v \in C \setminus \{r\}} |V_{\mathrm{new}}(v)| \cdot |V_{\mathrm{sep}}(v)| \cdot |V_{\mathrm{other}}(v)| = \sum_{v \in C \setminus \{r\}} p_v s_v \bigl(|V_{\mathrm{visited}}^{\mathrm{before}}(v)| - s_v\bigr).$$
- **(M1) Alternative separator–visited objective (§3.3, p. 366):**
  $$\mathrm{Ops}_1(r, \pi) = \sum_{v \in C \setminus \{r\}} |V_{\mathrm{sep}}(v) \times V_{\mathrm{visited}}^{\mathrm{before}}(v)| = \sum_{v \in C \setminus \{r\}} s_v |V_{\mathrm{visited}}^{\mathrm{before}}(v)|.$$

*(If the alternative objective instead measures $|V_{\mathrm{visited}}^{\mathrm{after}}(v)| = |V_{\mathrm{visited}}^{\mathrm{before}}(v)| + p_v$, the formula below applies verbatim with offset $0$ and yields the exact same optimal ordering $\pi_r^*$.)*

**Theorem.** *Let $T = (C, E)$ be a fixed clique tree of maximal cliques ($|C| = m$) of a connected $n$-vertex chordal graph with largest minimal-separator size $s_d$. For either objective **(M0)** or **(M1)**, a globally optimal root–traversal pair $(r^*, \pi^*)$ minimizing $\mathrm{Ops}_k(r, \pi)$ over all $r \in C$ and all valid traversals $\pi$ can be computed in $O(m^2)$ time and $O(m^2)$ space on the word RAM, with all intermediate integers bounded by $n^3$. Moreover:*
- *if $s_d = 0$ (so $m = 1$), the optimal cost is $0$ and is found in $O(1)$ time;*
- *if $s_d \ge 1$, then $m \le n$, so $O(m^2) \subseteq O(n^2) \subseteq O(n^2 s_d) \subseteq O(n w_d^2 + n^2 s_d)$.*

*For disconnected graphs, running the algorithm independently on each connected component $G_i$ (with $n_i$ vertices and $m_i \le n_i$ maximal cliques) takes $O(\sum_i m_i^2) \subseteq O(\sum_i n_i^2) \subseteq O(n^2 s_d)$ when $s_d \ge 1$, and $O(m) \subseteq O(n)$ when $s_d = 0$ (every component is a single clique).*

The fixed-root optimal scheduling subroutine is the classical $1 \mid \mathrm{outtree} \mid \sum w_v C_v$ block-contraction theorem of Sidney (1975) and Lawler (1978); we prove its exact specialization to out-trees self-containedly in Section 3 and combine it with a two-pass prefix/suffix rerooting dynamic program in Section 4 to eliminate both the $O(m)$ factor from trying all roots and the $O(\log m)$ factor from priority-queue merging.

---

## 2. Exact Reduction to $1 \mid \mathrm{outtree} \mid \sum w_v C_v$ for Fixed Root $r$

Fix a root $r \in C$ and orient every edge of $T$ away from $r$, forming a rooted out-tree $T_r$. For any node $v \in C \setminus \{r\}$ with parent $p(v)$, write $s_v = |V_{p(v)} \cap V_v|$ and $p_v = |V_v \setminus V_{p(v)}| = |V_v| - s_v$.

**Lemma 1 (Partition and maximality).** *For every vertex $x \in V \setminus V_r$, $x$ belongs to $V_{\mathrm{new}}(v)$ for exactly one $v \in C \setminus \{r\}$. In particular, for any valid traversal $\pi$ starting at $r$,*
$$|V_{\mathrm{visited}}^{\mathrm{before}}(v)| = |V_r| + \sum_{u \prec_\pi v,\, u \neq r} p_u,$$
*and since $T$ consists of maximal cliques, $p_v \ge 1$ for every $v \in C \setminus \{r\}$.*

*Proof.* By the running-intersection property (RIP) of clique trees, the set $C_x = \{u \in C : x \in V_u\}$ induces a connected subtree of $T$. Since $x \notin V_r$, this subtree does not contain $r$ and therefore has a unique node $v$ closest to $r$. Then $x \in V_v$ and $x \notin V_{p(v)}$, so $x \in V_{\mathrm{new}}(v)$; for every other $u \in C_x$, the path from $r$ to $u$ passes through $v$ and hence through $p(u) \in C_x$, so $x \notin V_{\mathrm{new}}(u)$. Thus $\{V_{\mathrm{new}}(v) : v \neq r\}$ partitions $V \setminus V_r$, and any valid traversal visits $p(u)$ before $u$ so $V_{\mathrm{visited}}^{\mathrm{before}}(v) = V_r \sqcup \bigsqcup_{u \prec_\pi v,\, u \neq r} V_{\mathrm{new}}(u)$. Finally, if $p_v = 0$, then $V_v \subseteq V_{p(v)}$, contradicting maximality of $V_v$. $\square$

Define job completion times starting at $t_0 = |V_r|$ by $C_v = |V_r| + \sum_{u \preceq_\pi v,\, u \neq r} p_u$, so $|V_{\mathrm{visited}}^{\mathrm{before}}(v)| = C_v - p_v$. Substituting into **(M0)** and **(M1)**:

- **(M0):** Let $w_v = p_v s_v \ge 0$ and $\mathrm{off}_0(p(v), v) = p_v s_v (p_v + s_v)$. Then
  $$\mathrm{Ops}_0(r, \pi) = \sum_{v \neq r} p_v s_v (C_v - p_v - s_v) = \sum_{v \neq r} w_v C_v - \sum_{v \neq r} \mathrm{off}_0(p(v), v).$$
- **(M1):** Let $w_v = s_v \ge 0$ and $\mathrm{off}_1(p(v), v) = s_v p_v$. Then
  $$\mathrm{Ops}_1(r, \pi) = \sum_{v \neq r} s_v (C_v - p_v) = \sum_{v \neq r} w_v C_v - \sum_{v \neq r} \mathrm{off}_1(p(v), v).$$
  *(For the post-addition variant $|V_{\mathrm{visited}}^{\mathrm{after}}(v)| = C_v$, set $w_v = s_v$ and $\mathrm{off}_1(p(v), v) = 0$.)*

In each case, $\sum_{v \neq r} \mathrm{off}_k(p(v), v)$ depends solely on the root $r$ (which determines the edge orientations) and not on $\pi$. Likewise, replacing start time $t_0 = |V_r|$ by $0$ shifts $\sum_{v \neq r} w_v C_v$ by the $\pi$-independent constant $|V_r| \sum_{v \neq r} w_v$. Hence finding $\pi_r^*$ for fixed $r$ is identically the single-machine out-tree scheduling problem $1 \mid \mathrm{outtree} \mid \sum w_v C_v$ with $p_v \ge 1$ and $w_v \ge 0$. $\square$

*(Remark on redundant non-maximal bags: if an input tree decomposition contains a bag $V_v \subseteq V_u$, then for a fixed root with parent $u$ we have $p_v = 0$. Under **(M0)**, $v$ performs $0$ iterations and adds $0$ to $V_{\mathrm{visited}}$, so visiting $v$ immediately after $u$ is optimal at zero cost; under **(M1)**, $v$ has cost $s_{uv} |V_{\mathrm{visited}}^{\mathrm{before}}(v)|$ and adds $0$ to $V_{\mathrm{visited}}$, so visiting $v$ immediately after $u$ is again optimal, matching ratio $\rho(v) = +\infty$ when $s_{uv} > 0$. In all-roots **(M1)** with non-maximal bags, a strict subset bag $v$ may strictly outperform its superset as root because $|V_v| < |V_u|$; the theorem above applies cleanly to clique trees of maximal cliques, where $p_v \ge 1$ on every edge in both orientations.)*

---

## 3. Self-Contained Lawler–Sidney Out-Tree Block Decomposition

For any non-empty ordered list (block) $B = (u_1, \dots, u_\ell)$ of jobs with $p_{u_i} > 0$ and $w_{u_i} \ge 0$, define:
$$W(B) = \sum_{i=1}^\ell w_{u_i}, \qquad P(B) = \sum_{i=1}^\ell p_{u_i} > 0, \qquad \rho(B) = \frac{W(B)}{P(B)}, \qquad I(B) = \sum_{i=1}^\ell w_{u_i} \sum_{j=1}^i p_{u_j}.$$
All ratio comparisons use exact cross-multiplication: $\rho(A) \ge \rho(B) \iff W(A) P(B) \ge W(B) P(A)$, and $\rho(A) \le \rho(B) \iff W(A) P(B) \le W(B) P(A)$.

**Lemma 2 (Block algebra and adjacent swap).**
1. *For concatenated blocks $B_1 \cdot B_2$, we have $W(B_1 \cdot B_2) = W(B_1) + W(B_2)$, $P(B_1 \cdot B_2) = P(B_1) + P(B_2)$, and $I(B_1 \cdot B_2) = I(B_1) + I(B_2) + P(B_1) W(B_2)$.*
2. *For a schedule $(B_1, \dots, B_q)$ starting at time $t_1 = t_0$, setting $t_{j+1} = t_j + P(B_j)$, the total objective is $\sum_{j=1}^q \bigl(I(B_j) + t_j W(B_j)\bigr)$.*
3. *Swapping two consecutive, precedence-free blocks $X, Y$ (replacing $(X, Y)$ by $(Y, X)$) changes $\sum w_u C_u$ by*
   $$P(X) P(Y) \bigl(\rho(X) - \rho(Y)\bigr) = W(X) P(Y) - W(Y) P(X).$$

*Proof.* (1) Every job in $B_2$ has its completion time increased by $P(B_1)$ relative to starting at $0$, adding $P(B_1) \sum_{u \in B_2} w_u = P(B_1) W(B_2)$. (2) Similarly, starting $B_j$ at time $t_j$ adds $t_j W(B_j)$ to $I(B_j)$. (3) If $(X, Y)$ starts at time $t$, then
$$\mathrm{cost}(Y, X) - \mathrm{cost}(X, Y) = \bigl[I(Y) + t W(Y) + I(X) + (t + P(Y)) W(X)\bigr] - \bigl[I(X) + t W(X) + I(Y) + (t + P(X)) W(Y)\bigr] = P(Y) W(X) - P(X) W(Y) = P(X) P(Y)\bigl(\rho(X) - \rho(Y)\bigr),$$
which is $\le 0$ when $\rho(X) \le \rho(Y)$ and strictly negative when $\rho(X) < \rho(Y)$. $\square$

For each directed edge $(u, v)$ of $T$, let $T(u \to v)$ be the rooted subtree on the $v$-side of $\{u, v\}$, with parameters $(w_v, p_v)$ determined by edge $(u, v)$ (and every other node $z \in T(u \to v) \setminus \{v\}$ taking its parameters from its parent edge inside $T(u \to v)$). Define the block sequence $\mathcal{B}(u \to v)$ recursively:

1. Merge the sequences $\mathcal{B}(v \to c)$ over all neighbors $c \in N_T(v) \setminus \{u\}$ into a single list $L = (A_1, \dots, A_t)$ sorted in non-increasing order of $\rho(A_j)$, **preserving the relative order within each child's list on ties**.
2. Initialize $B := (v)$ with $(W, P, I) = (w_v, p_v, w_v p_v)$. While $L$ is non-empty and $\rho(B) \le \rho(A_1)$ (i.e., $W(B) P(A_1) \le W(A_1) P(B)$), replace $B := B \cdot A_1$ and remove $A_1$ from $L$.
3. Return $\mathcal{B}(u \to v) := (B, A_k, \dots, A_t)$, where $(A_k, \dots, A_t)$ is the remaining suffix of $L$.

**Lemma 3 (Out-tree block-optimality invariant; Sidney 1975; Lawler 1978).** *Let $G$ be any out-tree containing $T(u \to v)$ as a rooted subtree (no job in $G \setminus T(u \to v)$ depends on any job in $T(u \to v)$, and $v$ is the only job in $T(u \to v)$ whose parent, if any, lies in $G \setminus T(u \to v)$). Then $\mathcal{B}(u \to v) = (B_1, \dots, B_q)$ satisfies:*
- *(a) $\rho(B_1) > \rho(B_2) \ge \dots \ge \rho(B_q)$ (strict inequality after $B_1$ when $q \ge 2$, non-increasing thereafter);*
- *(b) the concatenation $B_1 \cdots B_q$ is a valid topological ordering of $T(u \to v)$;*
- *(c) there exists an optimal schedule $\sigma^*$ of $G$ in which each block $B_j$ appears consecutively in its internal order, and $B_1, \dots, B_q$ appear in this exact order.*

*Proof.* By induction on $|T(u \to v)|$. If $v$ is a leaf, $\mathcal{B}(u \to v) = ((v))$ and (a)–(c) are immediate.

For an internal node $v$, apply the induction hypothesis sequentially to each child subtree $T(v \to c)$ (each is a rooted subtree of $G$, and replacing each previously processed child's blocks by single atomic jobs preserves the out-tree/chain precedence structure: within each child $c$, its blocks form a chain, and only the first block of $c$ depends on $v$). Thus there exists an optimal schedule $\sigma^*$ of $G$ in which every block $A \in L$ appears consecutively in its internal order, and each child's blocks appear in their listed order. Notice that no job in $G \setminus T(u \to v)$ depends on any job in $T(u \to v)$, and no job in $T(u \to v) \setminus \{v\}$ depends on any job in $G \setminus T(u \to v)$.

*Phase 1 (block contraction).* We maintain the loop invariant that at the start of each iteration, $B$ is a contiguous block starting at $v$ in an optimal schedule $\sigma^*$ of $G$, every remaining block $A \in L$ appears consecutively in $\sigma^*$, every block already fused into $B$ precedes all remaining blocks in $L$, and $L$ is sorted non-increasingly while preserving every child's internal order. Initially $B = (v)$ satisfies this.

Suppose $L$ is non-empty and its head $A_1$ satisfies $\rho(B) \le \rho(A_1)$. Because $L$ is sorted non-increasingly and preserves each child's order, $\rho(A_1) \ge \rho(A)$ for all remaining $A \in L$, and any predecessor of $A_1$ in its child chain has already been fused into $B$ (so $A_1$'s only unmerged dependency is already satisfied by $B$). While $A_1$ does not immediately follow $B$ in $\sigma^*$, examine the atomic item $x$ immediately preceding $A_1$ in $\sigma^*$:
- If $x \in L$, then $\rho(x) \le \rho(A_1)$ and $x$ cannot precede $A_1$ (since $A_1$'s parent lies in $B$). By Lemma 2(3), moving $A_1$ immediately before $x$ preserves feasibility, does not increase the objective, and strictly decreases the gap between $B$ and $A_1$.
- If $x \in G \setminus T(u \to v)$, let $U$ be the maximal contiguous segment of items from $G \setminus T(u \to v)$ ending at $x$. Note that $U$ is non-empty and completely precedence-independent of every element of $T(u \to v) \setminus \{v\}$ (and nothing in $U$ depends on $B \subseteq T(u \to v)$).
  - If $\rho(U) \le \rho(A_1)$, moving $A_1$ left past $U$ preserves feasibility, does not increase cost (Lemma 2(3)), and strictly decreases the gap between $B$ and $A_1$.
  - If $\rho(U) > \rho(A_1)$, let $w$ be the atomic item immediately before $U$ in $\sigma^*$. Since $B$ precedes $A_1$ and $U$ is maximal in $G \setminus T(u \to v)$, we must have $w \in \{B\} \cup L$. Therefore $\rho(w) \le \rho(A_1) < \rho(U)$ (using $\rho(B) \le \rho(A_1)$ if $w = B$, and maximality of $\rho(A_1)$ if $w \in L$). Since nothing in $U$ depends on $w \in T(u \to v)$ and $U$ appears after $w$, moving $U$ immediately before $w$ preserves feasibility and **strictly decreases** the objective by Lemma 2(3), contradicting optimality of $\sigma^*$.

Thus in finitely many steps $A_1$ is positioned immediately after $B$ with no cost increase, so fusing $B := B \cdot A_1$ preserves the loop invariant (and updates $\rho(B)$ correctly).

*Phase 2 (remaining order).* When Phase 1 terminates, either $L = \emptyset$ or $\rho(B) > \rho(A_k) \ge \dots \ge \rho(A_t)$, proving (a). Because $v \in B$, block $B$ precedes all remaining blocks $(A_k, \dots, A_t)$ in $\sigma^*$. If $(A_k, \dots, A_t)$ do not appear in this exact order in $\sigma^*$, pick an adjacent inversion in their induced subsequence: $A_j$ before $A_i$ with $i < j$ (so $\rho(A_j) \le \rho(A_i)$ and $A_j$ does not precede $A_i$, since $L$ respects child-chain order) with no other remaining block of $L$ between them. Let $U \subseteq G \setminus T(u \to v)$ be the (possibly empty) segment between $A_j$ and $A_i$:
- If $U = \emptyset$, moving $A_i$ before $A_j$ preserves feasibility, does not increase cost (Lemma 2(3)), and strictly reduces the number of inversions.
- If $U \neq \emptyset$ and $\rho(U) \le \rho(A_i)$, move $A_i$ left past $U$ and then before $A_j$; both moves are feasible, non-increasing in cost, and strictly reduce the number of inversions.
- If $U \neq \emptyset$ and $\rho(U) > \rho(A_i) \ge \rho(A_j)$, move $A_j$ right past $U$ (feasible since $U \subseteq G \setminus T(u \to v)$); by Lemma 2(3) this **strictly decreases** the objective, contradicting optimality of $\sigma^*$.

By induction on the inversion count, all inversions are eliminated without increasing cost, proving (c). Property (b) holds because every child block sequence is valid and $L$ respects each child's order. $\square$

**Corollary 4 (Exact solution for a fixed root $r$).** *For any root $r \in C$, merging $\mathcal{B}(r \to c)$ over all $c \in N_T(r)$ in non-increasing order of $\rho$ yields a block sequence $(B_1, \dots, B_q)$ whose concatenation is an optimal traversal $\pi_r^*$, with exact objective value*
$$\mathrm{Ops}_k(r, \pi_r^*) = \sum_{j=1}^q \bigl(I(B_j) + t_j W(B_j)\bigr) - \sum_{v \neq r} \mathrm{off}_k(p(v), v),$$
*where $t_1 = |V_r|$ and $t_{j+1} = t_j + P(B_j)$.*

*Proof.* Apply Lemma 3 to $G = T_r$ with a dummy root job $r$ of length $0$ (or equivalently run Phase 2 directly on the union of child sequences $\mathcal{B}(r \to c)$, since $r$ is fixed first). Lemma 2(2) and Section 2 give the exact objective value. $\square$

*(Tie-breaking verification: `merge_sorted` uses `>=` strictly on `a[i]` first and merges each child list in order; within Phase 1, the `<=` contraction rule fuses every block whose ratio is at least $\rho(B)$, guaranteeing strict inequality $\rho(B_1) > \rho(B_2)$ after the fused head block.)*

---

## 4. Two-Pass All-Roots Rerooting DP in $O(m^2)$ Time and Space

For $m = 1$, return $r^* = 0$, $\pi^* = ()$, cost $0$ in $O(1)$ time. For $m \ge 2$, root $T$ arbitrarily at node $0$ via BFS, yielding ordering `bfs[0..m-1]`, parent pointers `parent[v]`, and child lists `children[v]`. During the DP, represent each block solely by the integer triple `(W, P, I)` (no node lists are copied or concatenated during the DP). Also track `sub_const[(u, v)]` = $\sum \mathrm{off}_k(x, y)$ over all edges $(x, y)$ in $T(u \to v)$ oriented away from $u$ (including $(u, v)$ itself).

1. **Pass 1 (bottom-up):** For $v$ in reverse BFS order (`bfs[m-1], ..., bfs[1]`) with $u = \mathrm{parent}(v)$:
   - Sequentially merge the sorted block lists `dp[(v, c)]` over all $c \in \mathrm{children}(v)$ using standard linear-time two-pointer merge (comparing $W_1 P_2 \ge W_2 P_1$), and accumulate `c_sum = sum sub_const[(v, c)]`.
   - Run `prepend(w_v, p_v, merged)` (scanning the merged list linearly while fusing triples via Lemma 2(1)) to obtain `dp[(u, v)]`, and set `sub_const[(u, v)] = c_sum + off_k(u, v)`.

2. **Pass 2 (top-down):** For $v$ in BFS order (`bfs[0], ..., bfs[m-1]`), let `nbs = [u_0, ..., u_{d-1}]` be the neighbors of $v$ in $T$ ($d = \deg_T(v)$). At this moment, `dp[(v, u_i)]` and `sub_const[(v, u_i)]` have already been computed for every neighbor $u_i$ (from Pass 1 for children, and from $v$'s parent's step in Pass 2 for `parent[v]`):
   - Build prefix merges `pref[0] = []`, `pref[i+1] = merge(pref[i], dp[(v, u_i)])` and suffix merges `suff[d] = []`, `suff[i] = merge(dp[(v, u_i)], suff[i+1])`, and compute `total_const = sum_i sub_const[(v, u_i)]`.
   - Evaluate root $v$ via Corollary 4 using `pref[d]` and `total_const` (in $O(m)$ time), updating `(best_ops, best_root)`.
   - For each child $c = u_i \neq \mathrm{parent}(v)$, form `excl = merge(pref[i], suff[i+1])`, apply `prepend(w_v, p_v, excl)` with edge parameters from $(c, v)$ to store `dp[(c, v)]`, and set `sub_const[(c, v)] = (total_const - sub_const[(v, c)]) + off_k(c, v)`.

3. **Order reconstruction:** After Pass 2 finishes with `best_root`, run a single bottom-up pass rooted at `best_root` (storing each block's nodes as a singly-linked list with head/tail pointers so concatenation is $O(1)$) and flatten the root's merged block list to emit $\pi^*$.

**Correctness.** By induction on BFS order, Pass 1 computes $\mathcal{B}(\mathrm{parent}(v) \to v)$ and Pass 2 computes $\mathcal{B}(c \to v)$ for every child $c$ of $v$ (since `merge(pref[i], suff[i+1])` contains precisely $\bigcup_{u \in N_T(v) \setminus \{c\}} \mathcal{B}(v \to u)$ in stable non-increasing ratio order, and `total_const - sub_const[(v, c)]` equals the sum of offsets in all neighbor subtrees except $c$'s). Thus `pref[d]` at each $v$ is precisely the merged sequence of Corollary 4, so `(best_ops, best_root)` is globally optimal over all $r \in C$ and all valid traversals $\pi$.

**Time, space, and word size.** Every list `dp[(u, v)]` contains at most $|T(u \to v)| \le m - 1$ blocks, and the disjoint union of lists over all neighbors of $v$ has total length at most $m - 1$. Therefore, every `merge` and `prepend` step runs in $O(m)$ time. At each node $v$, Pass 1 performs $\max(0, \deg_T(v) - 1)$ merges and $1$ prepend, and Pass 2 performs at most $3 \deg_T(v)$ merges, $1$ root evaluation, and at most $\deg_T(v)$ prepends. Summing over all $v \in C$:
$$\sum_{v \in C} O(\deg_T(v) \cdot m) = O\!\left(m \sum_{v \in C} \deg_T(v)\right) = O\bigl(m \cdot 2(m - 1)\bigr) = O(m^2).$$
Reconstruction performs one bottom-up pass in $O(m^2)$ time (with $O(1)$ linked-list concatenation). Total storage across all $2(m - 1)$ directed edges is $O(m^2)$ triples (`pref` and `suff` are discarded after each node $v$).

For word size: since the blocks partition subsets of $V \setminus V_r$ (size $\le n$) and every separator has size $s_v \le s_d \le n$, we have $P(B) \le n$, $W(B) \le n s_d \le n^2$ (for **M0**, since $\sum p_u s_u \le s_d \sum p_u \le s_d n$; for **M1**, $W(B) \le m s_d \le n s_d \le n^2$), cross-products $W_1 P_2 \le n^3$, $I(B) \le P(B) W(B) \le n^2 s_d \le n^3$, and offset sums `sub_const`/`total_const` $\le n^2 s_d \le n^3$ for **M0** (since $\sum_{v \neq r} p_v s_v (p_v + s_v) \le s_d \sum_{v \neq r} p_v \cdot n \le n^2 s_d$, because $p_v + s_v = |V_v| \le n$ and $\sum p_v \le n$) and $\le n s_d \le n^2$ for **M1** (since $\sum_{v \neq r} s_v p_v \le s_d \sum p_v \le n s_d$). Hence every arithmetic operation runs in $O(1)$ word-RAM time on $O(\log n)$-bit integers.

**Comparison to $O(n w_d^2 + n^2 s_d)$.** Any chordal graph on $n$ vertices has at most $n$ maximal cliques ($m \le n$), because a simplicial elimination ordering produces at most one maximal clique per eliminated vertex. If $s_d = 0$, every connected component is a single clique ($m_i = 1$), requiring $O(m) \subseteq O(n)$ time. If $s_d \ge 1$, then $O(\sum_i m_i^2) \subseteq O(\sum_i n_i^2) \subseteq O(n^2) \subseteq O(n^2 s_d) \subseteq O(n w_d^2 + n^2 s_d)$. This completes the proof. $\square$

---

## 5. Exact Verification Baseline

A pure-integer, AST-audited verification script (`verify.py`, imports only `ast` and `sys`; zero floats, complex numbers, divisions, modulo, exponentiation, shifts, or bitwise operations) checks:
1. Running-intersection property and exact APSP equivalence vs. Floyd–Warshall on the `26`-vertex `4`-clique chordal graph (fixed root $c_0$: optimal `502` vs. greedy largest-separator-first `702` vs. middle `782`; rerooting to $c_2$ yields global optimum **`438`**, with traversal `[3, 0, 1]`; `M1` global optimum is `176` at $c_0$) — note `c2 ⊂ c3` in this original witness, verifying `p_v = 0` handling as well.
2. A **strictly maximal** `26`-vertex `4`-clique variant (`c3_max = c3 \ {14}`, separator `9`, so $p_v \ge 1$ on every edge in both orientations): fixed root $c_0$ gives `530 < 690` (optimal vs. greedy), global `M0` optimum is `474` at $r = 2$, and global `M1` optimum is `164` at $r = 0$, with exact Floyd–Warshall APSP match.
3. Exact star-clique-tree adjacent-swap identity $\mathrm{cost}(A, B) - \mathrm{cost}(B, A) = p_A p_B (s_B - s_A)$ across all `162` parameter tuples.
4. Edge cases $m = 1$ and empty separator ($s = 0$), plus `100%` match between the two-pass $O(m^2)$ `(W, P, I)` DP (with single-pass order reconstruction) and exhaustive brute force over all roots and valid traversals on `6` diverse maximal `5`- and `6`-clique trees (star, path, branched trees, and equal-ratio ties) for both **M0** and **M1**.

Verbatim output of `.venv/bin/python -B -W error -u verify.py` (run from this target's directory, exit code `0`):
```text
CLEAN_PLANKEN12_SNOWBALL_ORD_OK AST_SELF_AUDIT=PASS nodes=5419 imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] augops=[] unops=['Not', 'USub'] | RIP_OK=True APSP_MATCH=True STAR_CHECKS=162 | PLANKEN4_R0=(502,702,782) BEST_M0=438(r=2,ord=[3, 0, 1]) BEST_M1=176(r=0) | MAX4_R0=(530,690) BEST_M0=474(r=2) BEST_M1=164(r=0) | M1_S0_OK=True | M0=[(5, 292, 0), (5, 217, 1), (6, 650, 1), (6, 1959, 2), (6, 773, 4), (5, 327, 2)] | M1=[(5, 80, 0), (5, 179, 0), (6, 235, 0), (6, 541, 3), (6, 324, 2), (5, 126, 2)] | ALL_CHECKS_PASSED
```

AST guard disclosures (all inside `ast_self_audit`, zero runtime float/complex/forbidden calls): `open` (`Name`, L30), `complex` (`Name`, L59; `Str`, L60, L74), `float` (`Name`, L59; `Str`, L60, L74), `divmod`/`eval`/`exec`/`pow`/`round` (`Str`, L74).

---

## 6. Scope and Non-Claims

- **Fixed clique tree $T$:** This proof completely resolves optimal root and traversal selection for a **fixed clique tree $T$** of maximal cliques under both exact Algorithm 6 loop count **(M0)** and §3.3's alternative objective **(M1)** within $O(m^2) \subseteq O(n w_d^2 + n^2 s_d)$ word-RAM time.
- **Non-claims:** We do **not** claim polynomial-time optimization over the *choice of clique tree $T$* itself among all clique trees of the same chordal graph, nor over the *elimination ordering $d$* (treewidth is `NP`-hard), nor cache/constant-factor runtime minimization beyond the exact operation-count models **(M0)** and **(M1)**.
- **Historical context:** The classical fixed-root out-tree scheduling result is due to Sidney (1975) and Lawler (1978); Planken's PhD thesis (*Algorithms for Simple Temporal Reasoning*, TU Delft, 2013, `doi:10.4233/uuid:2e41be6a-5220-421c-bef8-bbb8f91c128f`) still explicitly defers optimal clique-tree ordering to future work.
- **Review status:** Nothing in this proof has been externally peer-reviewed or formalized in Lean 4.

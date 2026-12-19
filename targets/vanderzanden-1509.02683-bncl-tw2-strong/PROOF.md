# Proof: Bounded NCL (`bC2C` and `bC2E`) on Graphs of Treewidth $2$ Is Strongly $\mathsf{NP}$-Complete

Resolves the open problem in Tom C. van der Zanden, *"Parameterized Complexity of Graph Constraint Logic"*, `arXiv:1509.02683v1` (IPEC 2015), §3 (`arxiv-versie.tex` L798) and §5 (L957):

> "It is an open problem whether there exists a pseudopolynomial algorithm for this case, or if the problem is also strongly $\NP$-complete."

**Theorem.** Both bounded configuration-to-configuration NCL (`bC2C`) and bounded configuration-to-edge NCL (`bC2E`) are **strongly $\mathsf{NP}$-complete** on simple constraint graphs of treewidth $2$ (with positive integer edge weights and nonnegative integer vertex minimum inflows bounded polynomially in the input size). In particular, neither problem admits a pseudopolynomial-time algorithm unless $\mathsf{P} = \mathsf{NP}$.

---

## Reduction Source: `3-PARTITION`

Recall **`3-PARTITION`** (Garey–Johnson 1975, strongly $\mathsf{NP}$-complete): given integers $m \ge 2$, $B \ge 1$, and positive integers $s_1, \dots, s_{3m}$ satisfying
$$\sum_{i=1}^{3m} s_i = m B \qquad\text{and}\qquad \frac{B}{4} < s_i < \frac{B}{2} \quad \text{for all } i \in \{1, \dots, 3m\},$$
decide whether $\{1, \dots, 3m\}$ can be partitioned into $m$ subsets $P_1, \dots, P_m$ with $\sum_{i \in P_j} s_i = B$ for every $j \in \{1, \dots, m\}$. (The strict bounds $B/4 < s_i < B/2$ automatically force $|P_j| = 3$ for every $j$.) This problem remains $\mathsf{NP}$-complete even when $B$ is bounded by a polynomial in $m$ (i.e., with all inputs given in unary).

For any legal configuration $C$ of a constraint graph, write $\sigma_C(x) := \mathrm{in}_C(x) - W(x) \ge 0$ for the **slack** of vertex $x$, where $\mathrm{in}_C(x)$ is the total weight of edges oriented into $x$ in $C$ and $W(x)$ is the minimum inflow of $x$.

---

## Part 1: Strong $\mathsf{NP}$-Completeness of `bC2C` on Treewidth-$2$ Graphs

Membership in $\mathsf{NP}$ is immediate: each edge reverses at most once, so a witness reversal sequence has length at most $|E|$.

### Construction of $(G_C, C_1, C_2)$

Given an instance $(s_1, \dots, s_{3m}, B)$ of `3-PARTITION` ($m \ge 2$), build a simple undirected constraint graph $G_C$:

- **Vertices and minimum inflows $W(\cdot)$:**
  - Two hub vertices $U, W$ with $W(U) = (m - 1)B$ and $W(W) = (m - 1)B$.
  - For each item $i \in \{1, \dots, 3m\}$: a vertex $v_i$ with $W(v_i) = s_i$.
  - For each separator $r \in \{1, \dots, m - 1\}$: a vertex $z_r$ with $W(z_r) = B$.
- **Edges, weights, and initial orientation $C_1$ (written $\mathrm{tail} \to \mathrm{head}$):**
  - For each $i \in \{1, \dots, 3m\}$: $e_i^1 = (v_i \to U)$ of weight $s_i$, and $e_i^2 = (W \to v_i)$ of weight $s_i$.
  - For each $r \in \{1, \dots, m - 1\}$: $f_r^1 = (z_r \to W)$ of weight $B$, and $f_r^2 = (U \to z_r)$ of weight $B$.
- **Goal configuration $C_2$:** reverse every edge of $G_C$ (so $e_i^1: U \to v_i$, $e_i^2: v_i \to W$, $f_r^1: W \to z_r$, $f_r^2: z_r \to U$).

**Graph properties:**
- **Simple:** every edge connects a hub ($U$ or $W$) to a distinct degree-$2$ vertex ($v_i$ or $z_r$), with no parallel edges and no self-loops.
- **Treewidth $2$:** form a star tree decomposition with root bag $B_0 = \{U, W\}$ and leaf bags $\{U, W, v_i\}$ ($1 \le i \le 3m$) and $\{U, W, z_r\}$ ($1 \le r \le m - 1$). Every edge lies in a leaf bag, every vertex induces a connected subtree (all leaves + root for $U, W$; a single leaf for each $v_i, z_r$), and the maximum bag size is $3$. Thus $\mathrm{tw}(G_C) \le 2$ (in fact $\mathrm{tw}(G_C) = 2$ since $U - v_1 - W - z_1 - U$ is a $4$-cycle).
- **Polynomial unary size:** $|V(G_C)| = 4m + 1$, $|E(G_C)| = 8m - 2$, and the maximum edge or vertex weight is $(m - 1)B$, which is polynomial in $m$ and $B$.
- **Legality of $C_1$ and $C_2$:**
  - In $C_1$: $\mathrm{in}(U) = \sum_i s_i = mB$ ($\sigma = B$), $\mathrm{in}(W) = (m-1)B$ ($\sigma = 0$), $\mathrm{in}(v_i) = s_i$ ($\sigma = 0$), $\mathrm{in}(z_r) = B$ ($\sigma = 0$).
  - In $C_2$: $\mathrm{in}(U) = (m-1)B$ ($\sigma = 0$), $\mathrm{in}(W) = mB$ ($\sigma = B$), $\mathrm{in}(v_i) = s_i$ ($\sigma = 0$), $\mathrm{in}(z_r) = B$ ($\sigma = 0$).

### Slack Conservation & Ordering Invariants

Every single-edge reversal moves weight between two vertices of $G_C$, keeping the sum of all inflows constant. Therefore, at every legal configuration $C_t$ reached at step $t$:
$$\sigma_t(U) + \sigma_t(W) + \sum_{i=1}^{3m} \sigma_t(v_i) + \sum_{r=1}^{m-1} \sigma_t(z_r) = B. \tag{1}$$
Moreover, in any bounded move sequence (each edge flipped at most once):
- For each item $i$: $e_i^2 = (W \to v_i)$ cannot flip before $e_i^1 = (v_i \to U)$, because initially $\mathrm{in}(v_i) = s_i = W(v_i)$ so flipping $e_i^2$ first drops $\mathrm{in}(v_i)$ to $0 < s_i$. Note that $\sigma_t(v_i) = s_i > 0$ if $e_i^1$ has flipped and $e_i^2$ has not, and $\sigma_t(v_i) = 0$ otherwise.
- For each separator $r$: $f_r^2 = (U \to z_r)$ cannot flip before $f_r^1 = (z_r \to W)$, because initially $\mathrm{in}(z_r) = B = W(z_r)$ so flipping $f_r^2$ first drops $\mathrm{in}(z_r)$ to $0 < B$. Note that $\sigma_t(z_r) = B > 0$ if $f_r^1$ has flipped and $f_r^2$ has not, and $\sigma_t(z_r) = 0$ otherwise.

### ($\Rightarrow$) Completeness

Suppose $P_1, \dots, P_m$ is a partition of $\{1, \dots, 3m\}$ with $\sum_{i \in P_j} s_i = B$ for each $j$. Proceed in $m$ batches:
- For $j = 1, \dots, m$: for each $i \in P_j$, flip $e_i^1$ ($\sigma(U)$ decreases by $s_i$, $\sigma(v_i): 0 \to s_i$) and then $e_i^2$ ($\sigma(v_i): s_i \to 0$, $\sigma(W)$ increases by $s_i$). Since $\sum_{i \in P_j} s_i = B$, $\sigma(U)$ drops legally from $B$ to $0$ and $\sigma(W)$ rises from $0$ to $B$.
- If $j < m$: flip $f_j^1$ ($\sigma(W): B \to 0$, $\sigma(z_j): 0 \to B$) and then $f_j^2$ ($\sigma(z_j): B \to 0$, $\sigma(U): 0 \to B$).

Every edge reverses exactly once, every step maintains all minimum inflows, and the final configuration is $C_2$.

### ($\Leftarrow$) Soundness

Suppose there is a legal bounded sequence transforming $C_1$ into $C_2$. Every edge reverses exactly once. Relabel the separators so that $f_1^1, \dots, f_{m-1}^1$ flip at steps $t_1 < t_2 < \dots < t_{m-1}$.

Fix any $j \in \{1, \dots, m - 1\}$, and consider the legal configuration $C_{t_j - 1}$ immediately before $f_j^1$ flips. Since $f_j^1$ has weight $B$ and points into $W$, legality of flipping $f_j^1$ forces $\sigma_{t_j - 1}(W) \ge B$. By (1) and non-negativity of all slacks, this implies:
$$\sigma_{t_j - 1}(W) = B, \qquad \sigma_{t_j - 1}(U) = 0, \qquad \sigma_{t_j - 1}(v_i) = 0 \;\forall i, \qquad \sigma_{t_j - 1}(z_r) = 0 \;\forall r.$$
From the ordering invariants:
- $\sigma_{t_j - 1}(z_r) = 0$ for all $r$ means that for each separator $r$, either both $f_r^1, f_r^2$ flipped before $t_j$ (which holds for the $j - 1$ separators $r < j$) or neither did (for $r \ge j$).
- $\sigma_{t_j - 1}(v_i) = 0$ for all $i$ means there is a subset $S_j \subseteq \{1, \dots, 3m\}$ of items such that both $e_i^1, e_i^2$ flipped before $t_j$ for $i \in S_j$, and neither did for $i \notin S_j$.

Therefore,
$$B = \sigma_{t_j - 1}(W) = \sum_{i \in S_j} s_i - (j - 1) B, \qquad\text{so}\qquad \sum_{i \in S_j} s_i = j B.$$
Because each edge flips at most once and $t_1 < \dots < t_{m-1}$, we have $S_0 := \emptyset \subseteq S_1 \subseteq S_2 \subseteq \dots \subseteq S_{m-1} \subseteq S_m := \{1, \dots, 3m\}$. Setting $P_j := S_j \setminus S_{j-1}$ for $j = 1, \dots, m$ yields a partition of $\{1, \dots, 3m\}$ with
$$\sum_{i \in P_j} s_i = j B - (j - 1) B = B \qquad \text{for every } j \in \{1, \dots, m\}.$$
Hence $(s_1, \dots, s_{3m}, B)$ is a YES-instance of `3-PARTITION`. $\square$

---

## Part 2: Strong $\mathsf{NP}$-Completeness of `bC2E` on Treewidth-$2$ Graphs

Again membership in $\mathsf{NP}$ is immediate.

### Construction of $(G_E, C_1, e^*)$

Given $(s_1, \dots, s_{3m}, B)$ with $m \ge 2$, scale weights by $M := m$: set $B' := m B$ and $s_i' := m s_i$. Build a simple constraint graph $G_E$:

- **Vertices and minimum inflows:**
  - $U$ with $W(U) = m B' + (m - 1)$, $W$ with $W(W) = (m - 1) B'$, and $\mathrm{sink}$ with $W(\mathrm{sink}) = 0$.
  - For each $i \in \{1, \dots, 3m\}$: $v_i$ with $W(v_i) = s_i'$.
  - For each $r \in \{1, \dots, m - 1\}$: $z_r$ with $W(z_r) = B'$.
- **Edges, weights, and initial orientation $C_1$:**
  - Target edge $e^* = (\mathrm{sink} \to U)$ of weight $B' + (m - 1)$.
  - For each $i \in \{1, \dots, 3m\}$: $e_i^1 = (v_i \to U)$ of weight $s_i'$, and $e_i^2 = (W \to v_i)$ of weight $s_i'$.
  - For each $r \in \{1, \dots, m - 1\}$: $f_r^1 = (z_r \to W)$ of weight $B'$, and $f_r^2 = (U \to z_r)$ of weight $B' + 1$.

**Graph properties:**
- **Simple** and **treewidth $2$**: star tree decomposition with root $\{U, W\}$ and leaves $\{U, \mathrm{sink}\}$, $\{U, W, v_i\}$, $\{U, W, z_r\}$; max bag size $3$, contains $4$-cycle $U - v_1 - W - z_1 - U$.
- **Polynomial unary size:** $|V(G_E)| = 4m + 2$, $|E(G_E)| = 8m - 1$, maximum weight $= m^2 B + m - 1$ (polynomial in $m, B$).
- **Legality of $C_1$:** $\mathrm{in}(U) = mB' + (B' + m - 1)$ ($\sigma = B'$), $\mathrm{in}(W) = (m-1)B'$ ($\sigma = 0$), $\mathrm{in}(v_i) = s_i'$ ($\sigma = 0$), $\mathrm{in}(z_r) = B' + 1$ ($\sigma = 1$), $\mathrm{in}(\mathrm{sink}) = 0$ ($\sigma = 0$).

### Slack Conservation & Ordering Invariants

Before $e^*$ is reversed, every move transfers weight between vertices in $V(G_E) \setminus \{\mathrm{sink}\}$, so for every step $t$ prior to reversing $e^*$:
$$\sigma_t(U) + \sigma_t(W) + \sum_{i=1}^{3m} \sigma_t(v_i) + \sum_{r=1}^{m-1} \sigma_t(z_r) = B' + (m - 1). \tag{2}$$
In any bounded move sequence:
- For each item $i$: $e_i^2$ cannot flip before $e_i^1$ (dropping $\mathrm{in}(v_i)$ from $s_i'$ to $0 < s_i'$).
- For each separator $r$: $f_r^2$ (weight $B' + 1$) cannot flip before $f_r^1$ (dropping $\mathrm{in}(z_r)$ from $B' + 1$ to $0 < B' = W(z_r)$). Moreover, $\sigma_t(z_r) = 1$ if neither has flipped, $\sigma_t(z_r) = B' + 1$ if only $f_r^1$ has flipped, and $\sigma_t(z_r) = 0$ if both have flipped.

### ($\Rightarrow$) Completeness

Given a partition $P_1, \dots, P_m$ with $\sum_{i \in P_j} s_i = B$ (so $\sum_{i \in P_j} s_i' = B'$):
- For $j = 1, \dots, m - 1$:
  - Flip $e_i^1$ then $e_i^2$ for all $i \in P_j$: $\sigma(U)$ drops $B' + (j - 1) \to j - 1$ ($\ge 0$) and $\sigma(W)$ rises $0 \to B'$.
  - Flip $f_j^1$ ($\sigma(W): B' \to 0$, $\sigma(z_j): 1 \to B' + 1$) and then $f_j^2$ ($\sigma(z_j): B' + 1 \to 0$, $\sigma(U): j - 1 \to B' + j$).
- After separator $m - 1$, $\sigma(U) = B' + (m - 1)$. Reverse $e^* = (\mathrm{sink} \to U)$, dropping $\sigma(U)$ to $0$.

Every edge flips at most once and all inflows stay legal.

### ($\Leftarrow$) Soundness

Suppose a legal bounded sequence reverses $e^*$ at step $t^*$. Legality of reversing $e^*$ requires $\sigma_{t^* - 1}(U) \ge B' + (m - 1)$. By (2) and non-negativity of all slacks, we must have $\sigma_{t^* - 1}(z_r) = 0$ for every $r \in \{1, \dots, m - 1\}$. By the ordering invariant on separators, $\sigma_t(z_r) = 0$ holds only when **both** $f_r^1$ and $f_r^2$ have flipped; thus all $m - 1$ edges $f_1^1, \dots, f_{m-1}^1$ flip strictly before $t^*$.

Relabel the separators so that $f_1^1, \dots, f_{m-1}^1$ flip at steps $t_1 < t_2 < \dots < t_{m-1} < t^*$. Fix any $j \in \{1, \dots, m - 1\}$ and examine the legal configuration $C_{t_j - 1}$:
- Let $S_j \subseteq \{1, \dots, 3m\}$ be the items whose $e_i^2$ flipped before $t_j$, and let $S_j' \supseteq S_j$ be the items whose $e_i^1$ flipped before $t_j$.
- Let $R_j' \subseteq \{1, \dots, j - 1\}$ be the separators whose $f_r^2$ flipped before $t_j$ (so $|R_j'| \le j - 1$).

First, since $f_j^1$ (weight $B'$) flips legally out of $W$ at step $t_j$, and exactly $j - 1$ edges $f_r^1$ flipped before $t_j$:
$$m B = B' \le \sigma_{t_j - 1}(W) = \sum_{i \in S_j} m s_i - (j - 1) m B \implies \sum_{i \in S_j} s_i \ge j B.$$
Second, legality of $U$ at step $t_j - 1$, together with $|R_j'| \le j - 1$ and $S_j \subseteq S_j'$, gives
$$0 \le \sigma_{t_j - 1}(U) = m B + |R_j'|(m B + 1) - \sum_{i \in S_j'} m s_i \le m B + (j - 1)(m B + 1) - m \sum_{i \in S_j} s_i = m\left(j B - \sum_{i \in S_j} s_i\right) + (j - 1).$$
Since $0 \le j - 1 \le m - 2 < m$ and $j B - \sum_{i \in S_j} s_i$ is an integer, this forces $j B - \sum_{i \in S_j} s_i \ge 0$, i.e., $\sum_{i \in S_j} s_i \le j B$.

Combining the two inequalities yields $\sum_{i \in S_j} s_i = j B$ for every $j \in \{1, \dots, m - 1\}$. Setting $S_0 := \emptyset$ and $S_m := \{1, \dots, 3m\}$, we have $S_0 \subseteq S_1 \subseteq \dots \subseteq S_{m-1} \subseteq S_m$ (each $e_i^2$ flips at most once) and $\sum_{i \in S_j} s_i = j B$ for all $j = 0, \dots, m$. Thus $P_j := S_j \setminus S_{j-1}$ ($1 \le j \le m$) partitions $\{1, \dots, 3m\}$ into $m$ subsets each summing to $B$, so $(s_1, \dots, s_{3m}, B)$ is a YES-instance of `3-PARTITION`. $\square$

---

## Mechanical Verification

Executed via pure stdlib, zero-float script `verify.py` (`.venv/bin/python -B -W error -u targets/vanderzanden-1509.02683-bncl-tw2-strong/verify.py`):
- Checks simplicity, exact width-$2$ star tree decomposition, polynomial weight bounds, and step-by-step legality of both `bC2C` and `bC2E` constructions across $m = 2, 3, 4, 5$.
- Runs an exact independent memoized DFS over the **entire** bounded NCL state space on all $m = 2$ test cases (including an exhaustive sweep over all $m = 2$, $B \in \{9, 10, 11, 12, 13\}$ valid `3-PARTITION` tuples), confirming `bC2C` and `bC2E` solvability equals `3-PARTITION` solvability on 100% of instances.

## Scope & Caveats

- This resolves `arXiv:1509.02683v1` §3 L798 & §5 L957 for both `bC2C` and `bC2E` on simple graphs of treewidth $2$ (note: vertex degrees are unbounded, matching `tw` alone rather than `tw + Δ`, which is already FPT by Theorem 11).
- Internal verification and auditing are not external peer review.

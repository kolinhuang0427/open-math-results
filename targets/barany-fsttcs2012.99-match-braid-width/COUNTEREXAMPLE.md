# Counterexample: Bounded Braid Width Does Not Imply Bounded Match Width

**Verdict:** The conjecture of Bárány, Bojańczyk, Figueira, and Parys (*FSTTCS 2012*, *LIPIcs* **18**:99–111, §8 p. 110) is **FALSE**.

We construct an explicit class $\mathcal{C} = \{W_d(m) : d \ge 1, m \ge 1\}$ of match words (every data equivalence class has size exactly $2$, over a $1$-letter alphabet $A = \{a\}$ — or closed under arbitrary relabellings over any nonempty finite alphabet $A$) such that:

1. **Bounded braid width:** Every $W_d(m) \in \mathcal{C}$ has braid width at most $14$ (Theorem 1).
2. **Unbounded match width:** For every integer $w \ge 1$, setting $K = 4w + 4$, $d = (w + 2)K = 4(w + 1)(w + 2)$, and $m = 100 d^2 w^2$, the match word $W_d(m)$ has match width strictly greater than $w$ (Theorem 2).

By Section 6 (p. 109) of the paper (*"the notions of bounded match width and bounded braid width coincide on match words if and only if they coincide on data words"*), this simultaneously refutes the conjecture for match words and for general data words.

---

## 1. Definitions (Matching FSTTCS 2012, §§3, 5, 6)

A **match word** $W$ of length $N$ is a word over a finite alphabet $A$ on positions $[1..N] = \{1, 2, \dots, N\}$ equipped with a partial matching $M$ of **data edges** (equivalently, an equivalence relation $\sim$ whose classes have size at most $2$). Viewed as an undirected graph, $W$ has **successor edges** $\{i, i+1\}$ for $1 \le i < N$ and **data edges** $M$. Unmatched positions are **free**; matched positions are **bound**. (Note that neither match width nor braid width depends on the letter labels in $A$.)

- **Match width (§3, pp. 103–104):** A *split match word* $\tau$ is a finite set of disjoint words (*segments*, which in any derivation of $W$ correspond to pairwise disjoint contiguous intervals of $[1..N]$) together with a partial matching of data edges on their positions. A *derivation* of $W$ is a finite rooted tree whose leaves are `Base` nodes (one segment of one free position, rank $0$) and whose internal nodes are:
  - `Union` (two children): disjoint union of the two split match words; segment count is the sum of the children's segment counts; rank is the maximum of the children's ranks.
  - `Join` (one child): adds a successor edge merging two segments into one; segment count decreases by $1$; rank equals the child's rank.
  - `Match` (one child): chooses two **distinct** segments $S_1 \neq S_2$ and adds any set of data edges each having one endpoint in $S_1$ and one endpoint in $S_2$; segment count is unchanged; rank is **$0$** if the resulting split match word has **no free nodes** (*closed*), and otherwise `rank(child) + 1`.

  A node is **closed** if its split match word has no free nodes. The *rank* of a derivation is the maximum rank of its nodes; its *segment size* is the maximum segment count of its nodes; its *width* is `max(rank, segment size)`. The *match width* of $W$ is the minimum width of a derivation generating $W$ (as a $1$-segment split match word).

- **Braid width (§5, pp. 107–108):** For a partition of $[1..N]$ into $k$ consecutive nonempty subwords (*segments*) $I_0 < I_1 < \dots < I_{k-1}$ (writing $\mathrm{seg}(x) = s$ for $x \in I_s$), a path $P = (x_1, \dots, x_t)$ using successor and data edges is a *braid* if:
  1. $P$ visits every segment $I_0, \dots, I_{k-1}$, and
  2. whenever $1 \le i < j \le t$, we have $\mathrm{seg}(x_j) \ge \mathrm{seg}(x_i) - 1$ (i.e., after visiting segment $s$, $P$ cannot later visit any segment $\le s - 2$).

  The match word $W$ has *braid width at least $k$* if there exists a partition into $k$ segments admitting $k$ **node-disjoint** braids.

*(Remark: Every proof below holds verbatim whether braids are required to be simple paths or arbitrary walks, since node-disjointness implies edge-disjointness in both cases. Moreover, every derivation node's word carries only true successor and data edges of $W$, each position of $W$ is created at a unique `Base` leaf, each data edge is added at a unique `Match` node, and `Join` never splits a segment — so every segment of every derivation node is a contiguous subword of $[1..N]$.)*

---

## 2. Construction of the Family $W_d(m)$

Fix integers $d \ge 1$ and $m \ge 1$, and let $n = 2^d$.

1. **Dyadic intervals and edge set $D_d$:** Call an integer interval $[l, r] \subseteq [1..n]$ *dyadic* of length $2^t$ ($0 \le t \le d$) if $l - 1$ is divisible by $2^t$ and $r = l + 2^t - 1$. Define the graph $([1..n], D_d)$ by
   $$D_d = \bigl\{ (l, r) : [l, r] \subseteq [1..n] \text{ is dyadic of length } 2^t \text{ with } t \ge 1 \bigr\}.$$
   (Equivalently, $D_1 = \{(1, 2)\}$, and $D_d$ is obtained from a copy of $D_{d-1}$ on $[1..2^{d-1}]$, a copy of $D_{d-1}$ on $[2^{d-1}+1..2^d]$, and the single edge $(1, 2^d)$.)

   We record four elementary properties of $([1..n], D_d)$:
   - **(D1) Laminarity:** Any two dyadic intervals are either disjoint or one contains the other. In particular, for any dyadic interval $[l_0, r_0]$ of length $2^t \ge 2$ with midpoint $m_0 = l_0 + 2^{t-1} - 1$, every dyadic interval $[l, r]$ satisfying $l \le m_0 < r$ contains $[l_0, r_0]$ (since $[l, r]$ contains both $m_0$ and $m_0 + 1$, whereas every proper sub-interval of $[l_0, r_0]$ lies entirely in $[l_0, m_0]$ or entirely in $[m_0+1, r_0]$).
   - **(D2) Tree & diameter $\le 2d$:** $([1..n], D_d)$ is a tree with $|D_d| = n - 1$ and maximum degree $\le d$ (specifically, $\deg(1) = \deg(n) = d$, and every vertex has at most $d$ incident edges since each vertex $u$ can be the left or right endpoint of at most one dyadic interval of each length $2^t$, $1 \le t \le d$; indeed, the left and right cases are mutually exclusive at each fixed $t$ because $u$ cannot be both $0$ and $-1$ mod $2^t$, and for $t = d$, only $1$ and $n$ participate). Moreover, rooting the tree at $1$, the unique path from any vertex $u \in [1..n]$ to $1$ has length at most $d$ (by induction on $d$: for $u \in [1..2^{d-1}]$ stay in the left subtree, length $\le d - 1$; for $u \in [2^{d-1}+1..2^d]$, walk to $2^d$ in $\le d - 1$ steps by symmetry, then take edge $(2^d, 1)$). Hence the diameter of $([1..n], D_d)$ is at most $2d$.
   - **(D3) Anchor neighbors and nested sub-intervals:** For any dyadic interval $I = [a, b]$ of length $2^k$ ($k \ge 1$), the $k$ edges $(a, u_j)$ with $u_j = a + 2^j - 1$ ($1 \le j \le k$) all lie in $D_d$. For any triple $1 \le j_1 < j_2 < j_3 \le k$, the interval
     $$I' = [a + 2^{j_2 - 1},\, a + 2^{j_2} - 1]$$
     is a dyadic interval of length $2^{j_2 - 1}$ satisfying
     $$u_{j_1} = a + 2^{j_1} - 1 \le a + 2^{j_2 - 1} - 1 < a + 2^{j_2 - 1}$$
     and
     $$a + 2^{j_2} - 1 < a + 2^{j_2 + 1} - 1 \le a + 2^{j_3} - 1 = u_{j_3}.$$
     Hence every block index in $I'$ lies strictly between $u_{j_1}$ and $u_{j_3}$.
   - **(D4) Intermediate full block:** For $1 \le j_1 < j_2 \le d$, we have $2^{j_1} < 2^{j_2 - 1} + 1 < 2^{j_2}$ (since $j_1 \le j_2 - 1$ implies $2^{j_1} \le 2^{j_2 - 1} < 2^{j_2 - 1} + 1$, and $j_2 \ge 2$ implies $2^{j_2 - 1} + 1 < 2^{j_2 - 1} + 2^{j_2 - 1} = 2^{j_2}$).

2. **Block layout and round-robin matching:** Concatenate $n = 2^d$ consecutive blocks of positions $B_1, B_2, \dots, B_n$ in increasing order. For each $u \in [1..n]$, let $v_1 < v_2 < \dots < v_{\deg(u)}$ be the neighbors of $u$ in $([1..n], D_d)$. The block $B_u$ consists of $m \cdot \deg(u)$ consecutive positions partitioned into $m$ consecutive **rounds** $r = 1, \dots, m$, where round $r$ contains positions
   $$p(u, v_1, r),\, p(u, v_2, r),\, \dots,\, p(u, v_{\deg(u)}, r)$$
   in that order. For each edge $e = (l, r) \in D_d$, add the matching $M_{l, r}$ of size $m$ consisting of the data edges
   $$\bigl\{ p(l, r, j),\, p(r, l, j) \bigr\} \quad \text{for } j = 1, \dots, m.$$
   Every label is set to $a \in A$ (or arbitrarily relabelled in $A$). The total length of $W_d(m)$ is $2m(2^d - 1)$, every position is bound (zero free nodes globally), and every data class has size exactly $2$. For each position $x \in B_u$, write $\mathrm{block}(x) = u$.

---

## 3. Theorem 1: Bounded Braid Width

**Theorem 1.** For all integers $d \ge 1$ and $m \ge 1$, the match word $W_d(m)$ has braid width at most $14$.

*Proof.* Suppose for contradiction that there exists a partition of $W_d(m)$ into $k = 15$ consecutive nonempty segments $I_0 < I_1 < \dots < I_{14}$ and $15$ node-disjoint braids $P_1, \dots, P_{15}$. For each block $u \in [1..2^d]$, since $B_u$ is a contiguous subword, the set of segment indices meeting $B_u$ is a contiguous interval $[\alpha_u, \beta_u] \subseteq \{0, \dots, 14\}$.

**Case B: Some block $B_u$ satisfies $\beta_u - \alpha_u \ge 6$.**
Set $s = \alpha_u$. Then $B_u$ intersects $I_s, I_{s+1}, \dots, I_{s+6}$, which forces the five full segments $I_{s+1}, I_{s+2}, I_{s+3}, I_{s+4}, I_{s+5}$ to lie completely inside $B_u$. Consequently, every position in $B_v$ with $v < u$ lies strictly before $I_{s+1}$ (so has segment $\le s$), and every position in $B_v$ with $v > u$ lies strictly after $I_{s+5}$ (so has segment $\ge s + 6$).

There are only $2$ successor edges connecting $I_{s+2}$ to positions outside $I_{s+2}$ (namely $(\max I_{s+1}, \min I_{s+2})$ and $(\max I_{s+2}, \min I_{s+3})$). Since $P_1, \dots, P_{15}$ are node-disjoint (hence edge-disjoint), at least $13$ braids avoid both edges; pick one such braid $P$. Since $P$ visits $I_{s+2}$, let $Q$ be a maximal contiguous subpath of $P$ containing some vertex of $I_{s+2}$ and lying entirely within $I_{s+2}$. Since $P$ also visits $I_{s+3}$, $Q \neq P$. Any vertex $z \notin I_{s+2}$ adjacent in $P$ to an endpoint of $Q$ cannot be reached via a successor edge, so it is connected by a data edge to a position in $I_{s+2} \subseteq B_u$. Because every data edge joins two distinct blocks, $z \in B_v$ for some $v \neq u$, so either $\mathrm{seg}(z) \le s$ or $\mathrm{seg}(z) \ge s + 6$.

- If $Q$ is preceded in $P$ by a vertex $z_1$, then $\mathrm{seg}(z_1) \ge s + 6$ is impossible because the next vertex lies in $I_{s+2}$ and $s + 2 \le (s + 6) - 4$. Hence $\mathrm{seg}(z_1) \le s$, so no vertex strictly before $z_1$ (nor $z_1$ itself) can lie in $I_{s+3}$, because $s \le (s + 3) - 3$.
- If $Q$ is followed in $P$ by a vertex $z_2$, then $\mathrm{seg}(z_2) \le s$ is impossible because the previous vertex lies in $I_{s+2}$ and $s \le (s + 2) - 2$. Hence $\mathrm{seg}(z_2) \ge s + 6$, so no vertex strictly after $z_2$ (nor $z_2$ itself) can lie in $I_{s+3}$, because $s + 3 \le (s + 6) - 3$.
- No vertex inside $Q$ lies in $I_{s+3}$ since $Q \subseteq I_{s+2}$.

Thus $P$ never visits $I_{s+3}$, contradicting that $P$ is a braid.

**Case A: Every block $B_u$ satisfies $\beta_u - \alpha_u \le 5$.**
Let $b^* = \mathrm{block}(\max I_0)$ and $c^* = \mathrm{block}(\min I_{14})$. Since $0 \in [\alpha_{b^*}, \beta_{b^*}]$ and $14 \in [\alpha_{c^*}, \beta_{c^*}]$, Case A yields
$$\beta_{b^*} \le 5 \quad \text{and} \quad \alpha_{c^*} \ge 14 - 5 = 9.$$
In particular $\beta_{b^*} < \alpha_{c^*}$, so $b^* < c^*$. Let $[l_0, r_0] \subseteq [1..2^d]$ be the smallest dyadic interval containing $[b^*, c^*]$, and let $m_0 = l_0 + 2^{t-1} - 1$ be its midpoint (where $r_0 - l_0 + 1 = 2^t \ge 2$). By minimality of $[l_0, r_0]$, we cannot have $c^* \le m_0$ or $b^* \ge m_0 + 1$, so $b^* \le m_0 < c^*$.

Partition the positions of $W_d(m)$ into $U = \bigcup_{u=1}^{m_0} B_u$ and $V = \bigcup_{u=m_0+1}^{2^d} B_u$. Since $\max I_0 \in B_{b^*}$ and $b^* \le m_0$, we have $I_0 \subseteq U$; since $\min I_{14} \in B_{c^*}$ and $c^* \ge m_0 + 1$, we have $I_{14} \subseteq V$. Every braid $P_i$ visits both $I_0$ and $I_{14}$, so every $P_i$ contains at least one edge joining $U$ to $V$.

What edges join $U$ to $V$? There is exactly **one** successor edge, $(\max B_{m_0}, \min B_{m_0+1})$. Any data edge $\{x, y\}$ with $x \in U$, $y \in V$ belongs to some $M_{l, r}$ with $(l, r) \in D_d$ and $l \le m_0 < r$. By property (D1), $[l, r] \supseteq [l_0, r_0]$, so $l \le l_0 \le b^*$ and $r \ge r_0 \ge c^*$. Hence
$$\mathrm{seg}(x) \le \beta_l \le \beta_{b^*} \le 5 \quad \text{and} \quad \mathrm{seg}(y) \ge \alpha_r \ge \alpha_{c^*} \ge 9.$$
(Indeed, if $l < b^*$ then every position of $B_l$ precedes every position of $B_{b^*}$, so $\beta_l \le \alpha_{b^*} \le \beta_{b^*}$; if $l = b^*$ then $\beta_l = \beta_{b^*}$. Symmetrically $\alpha_r \ge \alpha_{c^*}$.)

We claim no braid $P$ can traverse such an edge $\{x, y\}$:
- Traversing from $y$ to $x$ is forbidden since $\mathrm{seg}(x) \le 5 \le 9 - 4 \le \mathrm{seg}(y) - 4$.
- If $P$ traverses from $x$ to $y$: $P$ cannot visit $I_7$ before (or at) $x$ because $\mathrm{seg}(x) \le 5 = 7 - 2$, and $P$ cannot visit $I_7$ after (or at) $y$ because $\mathrm{seg}(y) \ge 9$ and $7 = 9 - 2 \le \mathrm{seg}(y) - 2$. Thus $P$ never visits $I_7$, contradiction.

Therefore all $15$ node-disjoint braids must traverse the single successor edge $(\max B_{m_0}, \min B_{m_0+1})$, which is impossible. $\square$

---

## 4. Theorem 2: Unbounded Match Width

Fix any integer $w \ge 1$. Set
$$K = 4w + 4, \qquad d = (w + 2)K = 4(w + 1)(w + 2), \qquad K_0 = 4 d^2 w^2, \qquad m = 100 d^2 w^2.$$
Note the arithmetic inequalities (all immediate since $w \ge 1$ and $d \ge 24$):
- $d \ge w + 1$,
- $m - 2dw \ge 98 d^2 w^2 > 8 d^2 w^2 = 2 K_0$,
- $m - 2dw > \frac{2}{3} m$,
- $\frac{1}{3} m = \frac{100}{3} d^2 w^2 > 4 d^2 w^2 = K_0$,
- $\frac{3}{4} m - w > \frac{2}{3} m$ (since $\frac{1}{12} m = \frac{25}{3} d^2 w^2 > w$),
- $\lfloor m / (3w) \rfloor - 1 \ge 33 d^2 w - 1 \ge 2 d w + 1$,
- $\frac{1}{4} m = 25 d^2 w^2 > 2 d w$.

**Theorem 2.** The match word $W_d(m)$ has match width strictly greater than $w$.

*Proof.* Suppose for contradiction that $W_d(m)$ has a derivation $T$ of width at most $w$, i.e., every node $v$ of $T$ has at most $w$ segments and $\mathrm{rank}(v) \le w$. Write $V(v)$ for the set of positions of $W_d(m)$ present in the split match word at node $v$.

We first record two elementary consequences of the round-robin layout and the segment bound $w$:

- **Round-Packing Lemma.** If a single segment $S$ contains $L_0$ positions of a block $B_u$, then $S$ contains at least $\lfloor L_0 / \deg(u) \rfloor - 1$ complete consecutive rounds of $B_u$ (and hence at least that many positions of $B_u \cap M_{u, v}$ for every neighbor $v$ of $u$ in $D_d$).
  *Proof.* Since $S$ is contiguous, $S \cap B_u$ is a contiguous block of $L_0$ positions inside $B_u$, each round having length $\deg(u)$. At most $\deg(u) - 1$ positions at the start and at most $\deg(u) - 1$ positions at the end can belong to incomplete rounds. If $q$ complete rounds lie in $S \cap B_u$, then $L_0 \le q \deg(u) + 2\deg(u) - 2 < (q + 2)\deg(u)$, so $q + 1 \ge \lfloor L_0 / \deg(u) \rfloor$, i.e., $q \ge \lfloor L_0 / \deg(u) \rfloor - 1$. $\square$

- **Gap Lemma.** Suppose a node $v$ of $T$ contains at least $c \ge 1$ positions of $B_u \cap M_{u, v_0}$ (for some neighbor $v_0$ of $u$). List them in increasing order as $y_1 < y_2 < \dots < y_c$. Then:
  1. For every neighbor $v'$ of $u$ in $D_d$, $V(v)$ contains at least $c - w$ positions of $B_u \cap M_{u, v'}$.
  2. $|V(v) \cap B_u| \ge (c - w)\deg(u)$.
  3. If in addition $v$ is **closed**, then for every neighbor $v'$ of $u$, $V(v)$ contains at least $c - w$ positions of $B_{v'} \cap M_{u, v'}$.
  *Proof.* Each half-open interval $[y_i, y_{i+1})$ ($1 \le i \le c - 1$) starts at $y_i$ and ends just before $y_{i+1}$, which occupies the same offset in a strictly later round of $B_u$; hence $[y_i, y_{i+1})$ contains an integer number $q_i \ge 1$ of full round-robin cycles of $B_u$, i.e., $q_i \deg(u) \ge \deg(u)$ positions total and at least one position of $B_u \cap M_{u, v'}$ for every neighbor $v'$ of $u$. Since the positions in $V(v)$ form at most $w$ contiguous segments, at most $w - 1$ of the $c - 1$ pairwise disjoint intervals $[y_i, y_{i+1})$ can fail to lie entirely inside a single segment of $v$. Thus at least $(c - 1) - (w - 1) = c - w$ of these intervals are wholly contained in $V(v)$ (giving (1) and (2); if $c \le w$, both are vacuous). When $v$ is closed, the data-edge partner of every position in $V(v) \cap B_u \cap M_{u, v'}$ also lies in $V(v)$, giving (3). $\square$

### Step 1: Minimal large closed node $z^*$

The root of $T$ is closed and satisfies $|V(\text{root}) \cap B_1| = m \deg(1) = md \ge K_0$. Choose a **closed** node $z^*$ of $T$ of minimal subtree size such that $|V(z^*) \cap B_u| \ge K_0$ for some block $u \in [1..2^d]$.

We claim that for every block $x \in [1..2^d]$ and every neighbor $y$ of $x$ in $D_d$, $V(z^*)$ contains at least $m - 2dw$ positions of $B_x \cap M_{x, y}$ (and hence at least $(m - 2dw)\deg(x)$ positions of $B_x$):

1. Since $z^*$ has at most $w$ segments, some segment $S$ of $z^*$ contains at least $K_0 / w = 4 d^2 w$ positions of $B_u$. By the Round-Packing Lemma (with $\deg(u) \le d$), $S$ contains at least $\lfloor 4 d^2 w / \deg(u) \rfloor - 1 \ge 4 d w - 1$ positions of $B_u \cap M_{u, v}$ for every neighbor $v$ of $u$. Since $z^*$ is closed, $V(z^*)$ contains at least $4 d w - 1$ positions of $B_v \cap M_{u, v}$ for every neighbor $v$ of $u$.
2. By property (D2), $([1..2^d], D_d)$ is connected of diameter at most $2d$. Applying Gap Lemma (3) repeatedly along a shortest path of length at most $2d - 1$ from $v$ (at most $2d$ edges total from $u$), $V(z^*)$ contains at least $(4 d w - 1) - (2d - 1)w = 2dw + w - 1 \ge 1$ position of $B_p \cap M_{p, q}$ for every edge $(p, q) \in D_d$.
3. In particular, $V(z^*)$ hits all $d$ blocks $B_{2^1}, B_{2^2}, \dots, B_{2^d}$. Since $d \ge w + 1$ and $z^*$ has at most $w$ segments, by the pigeonhole principle some segment $S'$ of $z^*$ hits both $B_{2^{j_1}}$ and $B_{2^{j_2}}$ for some $1 \le j_1 < j_2 \le d$. By property (D4), $2^{j_1} < 2^{j_2 - 1} + 1 < 2^{j_2}$, so the contiguous segment $S'$ contains **all** of block $B_{2^{j_2 - 1} + 1}$, and in particular all $m$ positions of $B_{2^{j_2 - 1} + 1} \cap M_{2^{j_2 - 1} + 1,\, 2^{j_2}}$.
4. Since $z^*$ is closed, $V(z^*)$ contains all $m$ positions of $B_{2^{j_2}} \cap M_{2^{j_2 - 1} + 1,\, 2^{j_2}}$. Applying Gap Lemma (3) along shortest paths of length at most $2d$ in $D_d$ gives $|V(z^*) \cap B_x \cap M_{x, y}| \ge m - 2dw$ for every edge $(x, y) \in D_d$ (and hence $|V(z^*) \cap B_x| \ge (m - 2dw)\deg(x)$ for every $x \in [1..2^d]$).

Next, identify the node type of $z^*$:
- $z^*$ cannot be a `Base` leaf ($K_0 \ge 2$).
- $z^*$ cannot be a `Join` node (its child would also be closed with the same vertex set, contradicting minimality).
- $z^*$ cannot be a `Union` node (both children of a closed `Union` are closed, so by minimality each would have $< K_0$ positions in $B_u$, forcing $|V(z^*) \cap B_u| < 2 K_0$, contradicting $|V(z^*) \cap B_u| \ge (m - 2dw)\deg(u) \ge m - 2dw > 2 K_0$).

Therefore $z^*$ is a closed `Match` node. Let $v_0$ be the unique child of $z^*$. Then $V(v_0) = V(z^*)$, $\mathrm{rank}(v_0) \le w$, and **every node $v$ strictly below $z^*$ with $|V(v) \cap B_x| \ge K_0$ for some block $x$ is NOT closed**. Consequently, along any ancestor–descendant path strictly below $z^*$ whose lowest node satisfies $|V(v) \cap B_x| \ge K_0$ for some $x$, no `Match` node is closed, so $\mathrm{rank}$ increases by $1$ at every `Match` node and is non-decreasing along the entire path.

### Step 2: Shared splitting step (for any node $v$ and dyadic interval $I = [a, b]$)

Let $I = [a, b] \subseteq [1..2^d]$ be a dyadic interval of length $2^k$ ($k \ge K$), and let $v$ be a node strictly below $z^*$ satisfying either:
- **(H1)** Some segment $S$ of $v$ contains **all** of $I$ (i.e., $\bigcup_{u=a}^{b} B_u \subseteq S$), **or**
- **(H2)** $v = v_0$ and $I = [1, 2^d]$ (so $k = d$).

In both cases, $|V(v) \cap B_a| \ge (m - 2dw)\deg(a) > \frac{2}{3} m \deg(a)$ (in (H1) we even have equality with $m \deg(a)$). Choose a descendant $z_0$ of $v$ of minimal subtree size with $|V(z_0) \cap B_a| > \frac{2}{3} m \deg(a)$. Since $\frac{2}{3} m \deg(a) > K_0$ and $z_0$ is strictly below $z^*$, $z_0$ is not closed; it cannot be `Base`, `Join`, or non-closed `Match`, so $z_0$ is a `Union` node with children $L, R$. Relabelling so $|V(L) \cap B_a| \ge |V(R) \cap B_a|$, we obtain
$$K_0 < \frac{1}{3} m \deg(a) < |V(L) \cap B_a| \le \frac{2}{3} m \deg(a).$$
Because every node on the path from $L$ to $v$ has $> K_0$ positions in $B_a$ and lies strictly below $z^*$, no such node is closed, so $\mathrm{rank}(L) \le \mathrm{rank}(v)$.

Set $u_j = a + 2^j - 1$ for $1 \le j \le k$ (by (D3), every $(a, u_j) \in D_d$). Consider the top $K = 4w + 4$ indices
$$A_{\mathrm{top}} = \{k - K + 1, k - K + 2, \dots, k\},$$
and partition $A_{\mathrm{top}} = A_{\mathrm{hit}} \sqcup A_{\mathrm{miss}}$, where $A_{\mathrm{hit}} = \{j \in A_{\mathrm{top}} : V(L) \cap B_{u_j} \neq \emptyset\}$.

We show that **in either case, we produce a descendant $v'$ strictly below $z^*$, a dyadic sub-interval $I' \subsetneq I$ of length $2^{k'}$ with $k' \ge k - K$, and a segment of $v'$ containing all of $I'$** — with a strict rank drop whenever (H1) holds (and a direct contradiction if $\mathrm{rank}(v) = 0$ under (H1), or if $\mathrm{rank}(v_0) \le w$ fails under (H2)):

- **Case 1: $|A_{\mathrm{hit}}| \ge 2w + 1$.**
  Since $L$ has at most $w$ segments, by pigeonhole some segment $S'$ of $L$ intersects $B_{u_{j_1}}$, $B_{u_{j_2}}$, and $B_{u_{j_3}}$ for some $j_1 < j_2 < j_3$ in $A_{\mathrm{top}}$. By property (D3), the dyadic interval $I' = [a + 2^{j_2 - 1},\, a + 2^{j_2} - 1]$ of length $2^{j_2 - 1}$ (note $j_2 - 1 \ge k - K + 1 > k - K$) lies completely between $u_{j_1}$ and $u_{j_3}$, so the contiguous segment $S'$ contains **all** of $I'$, and in particular **all** of $B_{u_{j_2}}$ (all $m$ positions of $B_{u_{j_2}} \cap M_{a, u_{j_2}}$).

  Consider whether those $m$ positions of $B_{u_{j_2}} \cap M_{a, u_{j_2}}$ are already matched at $L$:
  - If at least $\frac{3}{4} m$ of them are already matched at $L$, then their partners in $B_a \cap M_{a, u_{j_2}}$ lie in $V(L)$. By Gap Lemma (2), $|V(L) \cap B_a| \ge (\frac{3}{4} m - w)\deg(a) > \frac{2}{3} m \deg(a)$, contradicting $|V(L) \cap B_a| \le \frac{2}{3} m \deg(a)$.
  - Hence at least $\frac{1}{4} m$ of the positions in $B_{u_{j_2}} \cap M_{a, u_{j_2}}$ are **free** at $L$.
    - Under **(H1)**: both $B_a$ and $B_{u_{j_2}}$ lie completely inside the *same* segment $S$ of $v$. Since `Match` only adds data edges between two distinct segments, no ancestor of $v$ can add any edge of $M_{a, u_{j_2}}$, so all $m$ edges of $M_{a, u_{j_2}}$ are already added at or below $v$. Hence some `Match` node $\mu$ strictly above $L$ and at or below $v$ matches one of these free positions. Since $\mu$ is strictly below $z^*$ and $|V(\mu) \cap B_a| \ge |V(L) \cap B_a| > K_0$, $\mu$ is non-closed, so $\mathrm{rank}(L) \le \mathrm{rank}(\mu) - 1 \le \mathrm{rank}(v) - 1$. (If $\mathrm{rank}(v) = 0$, this is already impossible.) Thus $(I', L)$ satisfies (H1) with $k' \ge k - K$ and $\mathrm{rank}(L) \le \mathrm{rank}(v) - 1$.
    - Under **(H2)**: since $z^*$ is closed and misses at most $2dw$ edges of $M_{a, u_{j_2}}$, and $\frac{1}{4} m > 2dw$, at least one of these free positions is matched at or below $z^*$. We have $L$ strictly below $z^*$, $\mathrm{rank}(L) \le \mathrm{rank}(v_0) \le w$, and $(I', L)$ satisfies (H1) with $k' \ge d - K$.

- **Case 2: $|A_{\mathrm{miss}}| = K - |A_{\mathrm{hit}}| \ge (4w + 4) - 2w = 2w + 4$.**
  Since $|V(L) \cap B_a| > \frac{1}{3} m \deg(a)$ and $L$ has at most $w$ segments, some segment $S_L$ of $L$ contains more than $\frac{m}{3w} \deg(a)$ positions of $B_a$. By the Round-Packing Lemma, $S_L$ contains at least $\lfloor m / (3w) \rfloor - 1 \ge 2dw + 1$ complete consecutive rounds of $B_a$, and hence at least $2dw + 1$ positions of $B_a \cap M_{a, u_j}$ for every $j \in A_{\mathrm{miss}}$. Because $V(L) \cap B_{u_j} = \emptyset$ for all $j \in A_{\mathrm{miss}}$, **all** of these positions are free at $L$.

  For each $j \in A_{\mathrm{miss}}$: under (H1) all $m$ edges of $M_{a, u_j}$ are added at or below $v$ (since $B_a, B_{u_j} \subseteq S$ at $v$); under (H2) at most $2dw$ edges of $M_{a, u_j}$ are absent from $z^*$, so at least one of the $\ge 2dw + 1$ free positions in $S_L \cap M_{a, u_j}$ has its partner in $z^*$ (matched at or below $z^*$). Thus in both cases, for each $j \in A_{\mathrm{miss}}$ we may pick a position $x_j \in S_L \cap B_a \cap M_{a, u_j}$ with partner $y_j \in B_{u_j}$ such that the edge $\{x_j, y_j\}$ is added at a unique `Match` node $\mu_j$ strictly above $L$ and at or below $v$ (under (H1)) or $z^*$ (under (H2)).

  All $\mu_j$ lie on the single path from $L$ up to $v$ (resp. $z^*$).
  - **Subcase 2a:** Every `Match` node $\mu$ occurs as $\mu_j$ for at most $2$ indices $j \in A_{\mathrm{miss}}$. Then $|\{\mu_j : j \in A_{\mathrm{miss}}\}| \ge \lceil (2w + 4)/2 \rceil = w + 2$. Under (H1), all $w + 2$ distinct `Match` nodes lie strictly between $L$ and $v$ (at or below $v$), hence strictly below $z^*$ and non-closed, forcing $\mathrm{rank}(v) \ge w + 2 > w$, contradiction. Under (H2), at least $w + 1$ of them lie strictly below $z^*$ (at or below $v_0$), hence non-closed, forcing $\mathrm{rank}(v_0) \ge w + 1 > w$, contradiction.
  - **Subcase 2b:** Some `Match` node $\mu$ equals $\mu_{j_1} = \mu_{j_2} = \mu_{j_3}$ for three indices $j_1 < j_2 < j_3$ in $A_{\mathrm{miss}}$. Since $\mu$ is a strict ancestor of $L$ and `Join` never splits a segment, there is a unique segment $S_1$ of $\mathrm{child}(\mu)$ containing $S_L$, and hence containing all three of $x_{j_1}, x_{j_2}, x_{j_3}$. Because `Match` adds edges only between $S_1$ and a single **distinct** segment $S_2 \neq S_1$ of $\mathrm{child}(\mu)$, all three partners $y_{j_1}, y_{j_2}, y_{j_3}$ must lie in the **same** segment $S_2$ of $\mathrm{child}(\mu)$. Thus $S_2$ hits $B_{u_{j_1}}$, $B_{u_{j_2}}$, and $B_{u_{j_3}}$. By property (D3), $S_2$ contains **all** of the dyadic interval $I' = [a + 2^{j_2 - 1},\, a + 2^{j_2} - 1]$ of length $2^{j_2 - 1}$ ($j_2 - 1 \ge k - K$).
    - Under **(H1)**: $\mu$ is strictly below $z^*$, at or below $v$, and non-closed ($|V(\mu) \cap B_a| \ge |V(L) \cap B_a| > K_0$), so $\mathrm{child}(\mu)$ is strictly below $z^*$ with $\mathrm{rank}(\mathrm{child}(\mu)) = \mathrm{rank}(\mu) - 1 \le \mathrm{rank}(v) - 1$, and $(I', \mathrm{child}(\mu))$ satisfies (H1) with $k' \ge k - K$.
    - Under **(H2)**: $\mathrm{child}(\mu)$ is strictly below $z^*$ (even if $\mu = z^*$, we have $\mathrm{child}(z^*) = v_0$), has $\mathrm{rank}(\mathrm{child}(\mu)) \le \mathrm{rank}(v_0) \le w$, and $(I', \mathrm{child}(\mu))$ satisfies (H1) with $k' \ge d - K$.

### Step 3: Inductive Claim $Q(r)$ and contradiction

**Claim $Q(r)$ (for $r = 0, 1, \dots, w$).** There is no pair $(I, v)$ satisfying (H1) with $\mathrm{rank}(v) \le r$ and $I$ of length $2^k$ with $k \ge (r + 1)K$.

*Proof of $Q(r)$ by induction on $r$.*
- **Base case $r = 0$:** Apply Step 2 to $(I, v)$ (note $k \ge K$). Both Case 1 and Case 2 produce a non-closed `Match` node strictly above $L$ and at or below $v$ (in Case 2, $|A_{\mathrm{miss}}| \ge 2w + 4 \ge 1$), forcing $\mathrm{rank}(v) \ge 1 > 0$, contradiction.
- **Inductive step $r \ge 1$:** Apply Step 2 to $(I, v)$ (note $k \ge (r + 1)K \ge K$). Either we obtain an immediate contradiction in Subcase 2a, or we obtain a pair $(I', v')$ satisfying (H1) with $\mathrm{rank}(v') \le \mathrm{rank}(v) - 1 \le r - 1$ and length $2^{k'}$ with $k' \ge k - K \ge rK$, contradicting $Q(r - 1)$. $\square$

**Final contradiction:** Apply Step 2 under (H2) to $([1, 2^d], v_0)$ (with $d = (w + 2)K \ge K$ and $\mathrm{rank}(v_0) \le w$). Either Subcase 2a gives an immediate contradiction, or we obtain a pair $(I', v')$ satisfying (H1) with $\mathrm{rank}(v') \le w$ and length $2^{k'}$ with $k' \ge d - K = (w + 1)K$, contradicting $Q(w)$. $\square$

---

## 5. Exact Refutation of the Conjecture

Let $A$ be any nonempty finite alphabet, and let $\mathcal{C}$ be the class of all match words over $A$ obtained by arbitrarily labelling the positions of $W_d(m)$ for $d \ge 1, m \ge 1$ (in particular, $\mathcal{C}$ is closed under arbitrary relabellings, and every data equivalence class has size exactly $2$).

- By Theorem 1, every word in $\mathcal{C}$ has braid width at most $14$, so $\mathcal{C}$ has **bounded braid width**.
- By Theorem 2, for every $w \ge 1$ there exists a word $W_d(m) \in \mathcal{C}$ with match width $> w$, so $\mathcal{C}$ has **unbounded match width**.

Therefore, unbounded match width does **not** imply unbounded braid width, refuting the conjecture of Bárány, Bojańczyk, Figueira, and Parys (FSTTCS 2012, §8 p. 110) for match words, and (by §6, p. 109) for general data words.

*(Note: By Theorem 5 and Theorem 10 of FSTTCS 2012, on this class $\mathcal{C}$ — which is closed under arbitrary relabellings and has bounded braid width — the paper's undecidability theorem (Theorem 10) does not apply, while its decidability theorem (Theorem 5) also does not apply directly; our counterexample shows that the two width parameters genuinely diverge.)*

## 6. Verification

Run:
```bash
.venv/bin/python -B -W error -u targets/barany-fsttcs2012.99-match-braid-width/verify.py
```
The script uses pure exact integer arithmetic (zero floats, zero `Div`/`FloorDiv`) to verify:
1. Dyadic tree properties (D1)–(D4) exhaustively for $d = 1..6$.
2. All parameter and arithmetic inequalities in Theorem 2 for $w = 1..50$.
3. Exact construction of $W_d(m)$ (block layout, round-robin order, matching completeness, zero free nodes) for $(d, m) \in \{(1, 1), (2, 10), (3, 8), (4, 5)\}$.
4. Round-Packing Lemma exhaustively over all contiguous subwords of every block in $W_1(1), W_2(10), W_3(8), W_4(5)$, and Gap Lemma on random segment splits for $d \ge 2$.
5. Exact `Base`/`Union`/`Join`/`Match` derivation checker verifying explicit upper-bound derivations of $W_1(2), W_2(2), W_3(2)$ (segment size $2$ and rank $d - 1 = 0, 1, 2$ respectively, illustrating how the rank grows with $d$).
6. Exact exhaustive check of Case A/B structural claims ($k = 15$) and direct braid-width verification on $W_1(1), W_1(2), W_2(1)$ (confirming braid width $1, 2, 2$ respectively).
7. Self-contained AST audit confirming zero `float`/`complex`/`Decimal`/`Fraction` constants or names, zero `ast.Div`/`ast.FloorDiv`, and zero `eval`/`exec`.

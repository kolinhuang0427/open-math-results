# Complete Complexity Classification of `GraphDistance(D, S)`

**Target:** Burke–Heubach–Huggan–Huntemann (`arXiv:1605.06801v2`, §7 Open Problem 1; *Games of No Chance 6*, 2025, Open Problem 7.1).

## Main Theorem

Let $D, S \subseteq \mathbb{Z}_{\ge 1}$ be any fixed pair of finite sets of positive integers. Consider the decision problem `GraphDistance(D, S)`: given a finite simple undirected graph $G = (V, E)$ and a valid partial coloring $c : V \to \{\text{empty}, B, R\}$ (no two vertices of different colors have graph distance in $D$, and no two vertices of the same color have graph distance in $S$), does Blue, moving next, have a winning strategy under normal play?

1. If $D = S = \emptyset$, then `GraphDistance(∅, ∅)` is in `P`.
2. If $D \cup S \neq \emptyset$, then `GraphDistance(D, S)` is `PSPACE`-complete (even when restricted to positions reachable from the empty board with $|c^{-1}(B)| = |c^{-1}(R)|$).

---

## Proof

### 1. Trivial Case and `PSPACE` Membership

**Case $D = S = \emptyset$.** Every move places a piece on any remaining empty vertex with no distance restrictions, so the game lasts exactly $u = |c^{-1}(\text{empty})|$ moves. Blue (moving first) wins if and only if $u$ is odd, which is decidable in polynomial time.

**`PSPACE` membership (for all finite $D, S$).** Let $n = |V|$. Since each move colors a previously empty vertex and pieces are never moved or removed, every play has length at most $n$ and every position has at most $n$ legal moves. Move legality at an empty vertex $v$ for color $\gamma \in \{B, R\}$ is checked in polynomial time by running BFS from $v$ and checking whether any colored vertex $w$ has $\mathrm{dist}_G(v, w) \in D$ (if $c(w) \neq \gamma$) or $\mathrm{dist}_G(v, w) \in S$ (if $c(w) = \gamma$). A standard recursive minimax traversal of the game tree stores at most $n$ active positions along a root-to-leaf path, using polynomial space. (This agrees with `arXiv:1605.06801v2`, §1.2.)

### 2. Base Cases ($r = 1$)

Assume $D \cup S \neq \emptyset$ and let $r := \max(D \cup S) \ge 1$. When $r = 1$, there are three possibilities:
- $(D, S) = (\{1\}, \emptyset)$ is `Snort`, which is `PSPACE`-complete (Schaefer 1978, *J. Comput. System Sci.* 16(2):185–225).
- $(D, S) = (\emptyset, \{1\})$ is `Col`, which is `PSPACE`-complete (Fenner–Grier–Messner–Schaeffer–Thierauf 2015, *ISAAC 2015*, LNCS 9472:689–699; Burke–Hearn 2018/2019, *Int. J. Game Theory* 48(2):393–410).
- $(D, S) = (\{1\}, \{1\})$ is `Node-Kayles`, which is `PSPACE`-complete (Schaefer 1978).

Note on empty-board reachability: Given any valid partially colored position $(G, c)$ with Blue to move, if $|c^{-1}(B)| \neq |c^{-1}(R)|$, adding $\bigl||c^{-1}(B)| - |c^{-1}(R)|\bigr|$ isolated vertices colored with the minority color leaves the game tree unchanged (isolated colored vertices cannot be played and are at distance $\infty$ from all other vertices), preserves validity, and achieves $|c^{-1}(B)| = |c^{-1}(R)|$. Moreover, in any `GraphDistance(D, S)` game, because distance constraints are symmetric and monotone (adding pieces only removes legal moves), any valid coloring with $|c^{-1}(B)| = |c^{-1}(R)|$ is reachable from the empty board with Blue to move by placing the Blue and Red pieces alternately in any order.

### 3. Universal Sealed-Vertex Gadget ($r \ge 2$)

For a fixed finite pair $(D, S)$ with $r = \max(D \cup S) \ge 2$, call a tuple $(H, B_H, R_H, u)$ a **sealed-vertex gadget for $(D, S)$** if:
1. $H = (V_H, E_H)$ is a finite simple undirected graph, $B_H, R_H \subseteq V_H$ are disjoint with $|B_H| = |R_H| \ge 1$, and $C_H := B_H \cup R_H$ is a valid $(D, S)$-coloring of $H$ (coloring $B_H$ Blue and $R_H$ Red).
2. Every uncolored vertex $v \in V_H \setminus C_H$ is **dead**, meaning it is unplayable by both Blue and Red (i.e., for each $\gamma \in \{B, R\}$, there exists $w \in C_H$ such that either $w$ has color $\gamma$ and $\mathrm{dist}_H(v, w) \in S$, or $w$ has the opposite color and $\mathrm{dist}_H(v, w) \in D$).
3. The designated root $u \in V_H \setminus C_H$ satisfies $\mathrm{dist}_H(u, C_H) = r$.

**Lemma 1 (Existence of Sealed-Vertex Gadgets).** *For every pair of finite sets $D, S \subseteq \mathbb{Z}_{\ge 1}$ with $r := \max(D \cup S) \ge 2$, there exists a sealed-vertex gadget $(H, B_H, R_H, u)$ for $(D, S)$ with $|B_H| = |R_H| \le 2^{r-1}$.*

*Proof.* We distinguish two cases.

**Case 1: $\{1, \dots, r\} \subseteq D$ or $\{1, \dots, r\} \subseteq S$.**
(This reproduces the gadget `F(r)` of `arXiv:1605.06801v2`, Lemma 1, in self-contained form.)
Set $q := \lfloor r / 2 \rfloor \ge 1$, so $q + 1 \le r$ (since $r \ge 2$). Construct $H$ from:
- a shared tail path $z_{q+1} - z_{q+2} - \dots - z_r$ (length $r - q - 1 \ge 0$), with root $u := z_r$;
- two internally disjoint paths $b = x_0 - x_1 - \dots - x_q - z_{q+1}$ and $r^* = y_0 - y_1 - \dots - y_q - z_{q+1}$, each of length $q + 1$;
- if $r = 2q$ is even, add the single edge $x_q y_q$ (if $r = 2q + 1$ is odd, add no extra edge).

Set $B_H := \{b\}$ and $R_H := \{r^*\}$. Clearly $H$ is simple and $|B_H| = |R_H| = 1 \le 2^{r-1}$.
- *Validity:* If $r = 2q$ is even, $\mathrm{dist}_H(b, r^*) = q + 1 + q = 2q + 1 = r + 1$ (via $x_q y_q$; going through $z_{q+1}$ has length $2q + 2$). If $r = 2q + 1$ is odd, $\mathrm{dist}_H(b, r^*) = (q + 1) + (q + 1) = 2q + 2 = r + 1$. Since $r + 1 > r = \max(D \cup S)$ and $|B_H| = |R_H| = 1$, $C_H$ is valid.
- *Distances from uncolored vertices:*
  - For $1 \le i \le q$: $\mathrm{dist}_H(x_i, b) = i \in \{1, \dots, r\}$. For $\mathrm{dist}_H(x_i, r^*)$, when $r = 2q$ the shortest path uses $x_q y_q$ and has length $(q - i) + 1 + q = r + 1 - i \in \{q + 1, \dots, r\}$; when $r = 2q + 1$ the shortest path passes through $z_{q+1}$ and has length $(q + 1 - i) + (q + 1) = r + 1 - i \in \{q + 2, \dots, r\}$. By symmetry, $\mathrm{dist}_H(y_i, r^*) = i$ and $\mathrm{dist}_H(y_i, b) = r + 1 - i$, both in $\{1, \dots, r\}$.
  - For $q + 1 \le i \le r$: $\mathrm{dist}_H(z_i, b) = \mathrm{dist}_H(z_i, r^*) = i \in \{q + 1, \dots, r\}$.
  Thus every $v \in V_H \setminus C_H$ has both $\mathrm{dist}_H(v, b)$ and $\mathrm{dist}_H(v, r^*)$ in $\{1, \dots, r\}$, and $\mathrm{dist}_H(u, C_H) = r$.
- *Deadness:* If $\{1, \dots, r\} \subseteq D$, then for every uncolored $v$, $b$ blocks Red and $r^*$ blocks Blue. If $\{1, \dots, r\} \subseteq S$, then $b$ blocks Blue and $r^*$ blocks Red. In either case every uncolored vertex is dead.

**Case 2: $D \subsetneq \{1, \dots, r\}$ and $S \subsetneq \{1, \dots, r\}$.**
Since $\{1, \dots, r\} \setminus D \neq \emptyset$, let
$$t := \min\bigl(\{1, \dots, r\} \setminus D\bigr) \in \{1, \dots, r\},$$
so $t \notin D$ and $\{1, \dots, t - 1\} \subseteq D$. Let $m := \lceil t / 2 \rceil$. Because $r \ge 2$ and $t \le r$, we have $r / 2 \le r - 1$ and hence $1 \le m \le r - 1$.

We construct a sequence of colored finite simple graphs $(G^{(k)}, B^{(k)}, R^{(k)})$ with designated vertex $u \in V(G^{(k)}) \setminus C^{(k)}$ (where $C^{(k)} := B^{(k)} \cup R^{(k)}$) for $k = 0, 1, \dots, r - 1$, maintaining the following **Invariant $\mathcal{I}(k)$**:
1. $C^{(k)}$ is a valid $(D, S)$-coloring of $G^{(k)}$ with $|B^{(k)}| = |R^{(k)}| \le 2^k$ (and $|B^{(k)}| = |R^{(k)}| \ge 1$).
2. $u \in V(G^{(k)}) \setminus C^{(k)}$ is dead and satisfies $\mathrm{dist}_{G^{(k)}}(u, B^{(k)}) = \mathrm{dist}_{G^{(k)}}(u, R^{(k)}) = r$.
3. Every uncolored vertex $v \in V(G^{(k)}) \setminus C^{(k)}$ is either dead, or **live** and satisfies $\mathrm{dist}_{G^{(k)}}(v, B^{(k)}) = \mathrm{dist}_{G^{(k)}}(v, R^{(k)}) \in \{k + 1, \dots, r - 1\}$.

*(Base case $k = 0$.)* Start with a path $v_0 - v_1 - \dots - v_t$ of length $t$, setting $B^{(0)} := \{v_0\}$ and $R^{(0)} := \{v_t\}$. Define the vertex $p_m$ by:
- if $t = 2m$ is even, set $p_m := v_m$;
- if $t = 2m - 1$ is odd, introduce a new vertex $p_m$ adjacent only to $v_{m-1}$ and $v_m$.

Then attach a fresh path $p_m - p_{m+1} - \dots - p_r$ of length $r - m \ge 1$ to $p_m$, and set $u := p_r$.
- *Property 1:* The only new edges (if $t$ is odd) connect $p_m$ to the already-adjacent pair $v_{m-1}, v_m$, so they never shorten any path between vertices of $\{v_0, \dots, v_t\}$. Hence $\mathrm{dist}_{G^{(0)}}(v_0, v_t) = t \notin D$. Since $|B^{(0)}| = |R^{(0)}| = 1$, $S$ imposes no constraint and $C^{(0)}$ is valid, with $|B^{(0)}| = |R^{(0)}| = 1 = 2^0$.
- *Deadness of $v_1, \dots, v_{t-1}$:* For each $1 \le j \le t - 1$, both $\mathrm{dist}_{G^{(0)}}(v_j, v_0) = j$ and $\mathrm{dist}_{G^{(0)}}(v_j, v_t) = t - j$ lie in $\{1, \dots, t - 1\} \subseteq D$, so $v_0$ blocks Red and $v_t$ blocks Blue at $v_j$.
- *Distances from $p_j$ ($m \le j \le r$):* We have $\mathrm{dist}_{G^{(0)}}(p_m, v_0) = \mathrm{dist}_{G^{(0)}}(p_m, v_t) = m$ (for $t = 2m$: $m$ and $t - m = m$; for $t = 2m - 1$: $1 + (m - 1) = m$ and $1 + (t - m) = m$). Since $p_m$ separates $\{p_{m+1}, \dots, p_r\}$ from $\{v_0, \dots, v_t\}$, every $p_j$ ($m \le j \le r$) satisfies $\mathrm{dist}_{G^{(0)}}(p_j, v_0) = \mathrm{dist}_{G^{(0)}}(p_j, v_t) = j$.
- *Property 2:* For $u = p_r$, $\mathrm{dist}_{G^{(0)}}(u, v_0) = \mathrm{dist}_{G^{(0)}}(u, v_t) = r \in D \cup S$. If $r \in D$, then $v_0$ blocks Red and $v_t$ blocks Blue; if $r \in S$, then $v_0$ blocks Blue and $v_t$ blocks Red. Thus $u$ is dead.
- *Property 3:* Every uncolored vertex is either in $\{v_1, \dots, v_{t-1}\}$ (dead), equals $u = p_r$ (dead), or is $p_j$ with $m \le j \le r - 1$, which satisfies $\mathrm{dist}_{G^{(0)}}(p_j, B^{(0)}) = \mathrm{dist}_{G^{(0)}}(p_j, R^{(0)}) = j \in \{1, \dots, r - 1\}$ (hence is either dead or live with distance in $\{1, \dots, r - 1\}$).

*(Inductive step $k - 1 \to k$, for $1 \le k \le r - 1$.)* Assume $\mathcal{I}(k - 1)$ holds for $(G^{(k-1)}, B^{(k-1)}, R^{(k-1)}, u)$. Let
$$L_k := \bigl\{v \in V(G^{(k-1)}) \setminus C^{(k-1)} : v \text{ is live and } \mathrm{dist}_{G^{(k-1)}}(v, C^{(k-1)}) = k\bigr\}.$$
Note that by $\mathcal{I}(k - 1)$, every vertex $v \in L_k$ satisfies $\mathrm{dist}_{G^{(k-1)}}(v, B^{(k-1)}) = \mathrm{dist}_{G^{(k-1)}}(v, R^{(k-1)}) = k$, and every live vertex outside $L_k$ has distance to both $B^{(k-1)}$ and $R^{(k-1)}$ in $\{k + 1, \dots, r - 1\}$.

If $L_k = \emptyset$, set $(G^{(k)}, B^{(k)}, R^{(k)}, u) := (G^{(k-1)}, B^{(k-1)}, R^{(k-1)}, u)$; $\mathcal{I}(k)$ holds immediately.

Otherwise ($L_k \neq \emptyset$), construct $G^{(k)}$ as follows:
- Take two vertex-disjoint copies $H_0, H_1$ of $G^{(k-1)}$ (writing $x_i \in V(H_i)$ for the copy of $x \in V(G^{(k-1)})$, and $B_i, R_i, C_i$ for the corresponding colored sets, $i \in \{0, 1\}$).
- For each $v \in L_k$, add a new internally vertex-disjoint bridge path $P_v$ of length $r - k \ge 1$ joining $v_0$ and $v_1$:
  $$v_0 = e_{v,0} - e_{v,1} - \dots - e_{v,r-k} = v_1.$$
  (When $k = r - 1$, $P_v$ is simply the edge $v_0 v_1$ with no new internal vertices.)
- Set $B^{(k)} := B_0 \cup B_1$, $R^{(k)} := R_0 \cup R_1$, $C^{(k)} := C_0 \cup C_1$, and designate the new root as $u_0 \in V(H_0)$.

Clearly $G^{(k)}$ is a finite simple graph with $|B^{(k)}| = |R^{(k)}| = 2|B^{(k-1)}| \le 2^k$. Notice that the edge sets $E(H_0)$, $E(H_1)$, and $\{E(P_v) : v \in L_k\}$ are pairwise disjoint, and every bridge endpoint $v_i$ ($v \in L_k, i \in \{0, 1\}$) satisfies $\mathrm{dist}_{H_i}(v_i, C_i) = k$. We verify four distance claims for simple paths $Q$ in $G^{(k)}$:

- **Claim (a) (Cross-copy colored pairs):** For any $c_0 \in C_0$ and $c_1 \in C_1$, let $Q$ be a simple path from $c_0$ to $c_1$. Let $v_0$ be the last vertex of $H_0$ before $Q$ first leaves $H_0$ onto some bridge $P_v$; since the internal vertices of $P_v$ have degree $2$ and $Q$ is simple, $Q$ traverses all of $P_v$ to $v_1 \in H_1$ (length $r - k$). Let $w_1$ be the last vertex at which $Q$ enters $H_1$ from a bridge (possibly $w_1 = v_1$), so the suffix from $w_1$ to $c_1$ lies entirely in $H_1$ (length $\ge \mathrm{dist}_{H_1}(w_1, c_1) \ge k$). The prefix $c_0 \leadsto v_0$ lies entirely in $H_0$ (length $\ge \mathrm{dist}_{H_0}(c_0, v_0) \ge k$). These three subpaths are pairwise edge-disjoint, so
  $$\mathrm{dist}_{G^{(k)}}(c_0, c_1) \ge k + (r - k) + k = r + k \ge r + 1 > r.$$

- **Claim (b) (Preservation of distances $\le r$ to $C_i$):** For any $x_0 \in V(H_0)$ and $c_0 \in C_0$, let $Q$ be a simple path from $x_0$ to $c_0$. If $Q$ leaves $H_0$, let $P_v$ be the first bridge entered (traversed from $v_0$ to $v_1$, length $r - k$) and let $P_w$ be the last bridge exited back into $H_0$ (traversed from $w_1$ to $w_0$, length $r - k$). By simplicity of $Q$, $P_w \neq P_v$ (otherwise $v_0$ is revisited). The suffix $w_0 \leadsto c_0$ lies entirely in $H_0$ (length $\ge k$). These three subpaths are pairwise edge-disjoint, so
  $$\mathrm{len}(Q) \ge (r - k) + (r - k) + k = 2r - k \ge r + 1 > r$$
  (since $k \le r - 1$). Thus whenever either $\mathrm{dist}_{G^{(k)}}(x_0, c_0) \le r$ or $\mathrm{dist}_{H_0}(x_0, c_0) \le r$, the two distances are equal. By symmetry, the same holds in $H_1$.

- **Claim (c) (Distances from $V(H_0)$ to $C_1$):** For any $x_0 \in V(H_0)$ and $c_1 \in C_1$, taking the prefix $x_0 \leadsto v_0$ in $H_0$, the first bridge $P_v$ (length $r - k$), and the final suffix $w_1 \leadsto c_1$ in $H_1$ (length $\ge k$) — all pairwise edge-disjoint — yields
  $$\mathrm{len}(Q) \ge \mathrm{dist}_{H_0}(x_0, v_0) + (r - k) + k = \mathrm{dist}_{H_0}(x_0, v_0) + r \ge r,$$
  with equality only if $x_0 = v_0$ (i.e., $x \in L_k$). By symmetry, the same holds from $V(H_1)$ to $C_0$.

- **Claim (d) (Bridge internal vertices):** For any $v \in L_k$ and any $1 \le j \le r - k - 1$, any simple path $Q$ from $e_{v,j}$ to $C^{(k)}$ exits $P_v$ at either $v_0$ (after length $j$) or $v_1$ (after length $r - k - j$), and never re-enters $P_v \setminus \{v_0, v_1\}$.
  - If $Q$ exits at $v_0$ and ends in $C_0$, Claim (b) gives remaining length $\ge \mathrm{dist}_{H_0}(v_0, C_0) = k$, so total length $\ge j + k$; moreover, concatenating $e_{v,j} \leadsto v_0$ with shortest paths in $H_0$ from $v_0$ to $B_0$ and $R_0$ achieves length $j + k$ to both colors.
  - If $Q$ exits at $v_0$ and ends in $C_1$, Claim (c) gives total length $\ge j + r > r$.
  - Symmetrically, exiting at $v_1$ gives length $\ge (r - k - j) + k = r - j$ to $C_1$ (achieved by both $B_1$ and $R_1$), and length $\ge (r - k - j) + r > r$ to $C_0$.
  Since $1 \le j \le r - k - 1$, both $k + j$ and $r - j$ lie in $\{k + 1, \dots, r - 1\} \subset \{1, \dots, r - 1\}$. Therefore
  $$\mathrm{dist}_{G^{(k)}}(e_{v,j}, B^{(k)}) = \mathrm{dist}_{G^{(k)}}(e_{v,j}, R^{(k)}) = \min(k + j, r - j) \in \{k + 1, \dots, r - 1\}.$$

Now $\mathcal{I}(k)$ follows directly:
1. By Claim (a), no pair in $C_0 \times C_1$ has distance $\le r$; by Claim (b), all pairs within $C_0$ or within $C_1$ at distance $\le r$ preserve their distances from $G^{(k-1)}$. Hence $C^{(k)}$ is a valid $(D, S)$-coloring with $|B^{(k)}| = |R^{(k)}| \le 2^k$.
2. Since $\mathrm{dist}_{H_0}(u_0, C_0) = r > k$, we have $u \notin L_k$. By Claim (b), $\mathrm{dist}_{G^{(k)}}(u_0, B_0) = \mathrm{dist}_{G^{(k)}}(u_0, R_0) = r$, and by Claim (c), $\mathrm{dist}_{G^{(k)}}(u_0, C_1) \ge r + 1$. Thus $\mathrm{dist}_{G^{(k)}}(u_0, B^{(k)}) = \mathrm{dist}_{G^{(k)}}(u_0, R^{(k)}) = r$ and $u_0$ remains dead.
3. For any $x_0 \in V(H_0) \setminus C_0$ (symmetrically $H_1$):
   - If $x$ was dead in $G^{(k-1)}$, Claim (b) preserves its blocking colored vertices at distances $\le r$, so $x_0$ remains dead.
   - If $x \in L_k$, then by $\mathcal{I}(k - 1)$ there exist $b_1 \in B_1$ and $r_1 \in R_1$ with $\mathrm{dist}_{H_1}(x_1, b_1) = \mathrm{dist}_{H_1}(x_1, r_1) = k$. Concatenating $P_x$ with these paths gives $\mathrm{dist}_{G^{(k)}}(x_0, b_1) \le r$ and $\mathrm{dist}_{G^{(k)}}(x_0, r_1) \le r$, and Claim (c) forces equality $\mathrm{dist}_{G^{(k)}}(x_0, b_1) = \mathrm{dist}_{G^{(k)}}(x_0, r_1) = r$. Since $r \in D \cup S$, $b_1$ and $r_1$ block both colors at $x_0$, so $x_0$ is dead.
   - If $x$ was live with $x \notin L_k$, then $\mathrm{dist}_{H_0}(x_0, B_0) = \mathrm{dist}_{H_0}(x_0, R_0) = d \in \{k + 1, \dots, r - 1\}$. Claim (b) preserves distance $d$ to both $B_0$ and $R_0$, and Claim (c) gives distance $\ge r + 1$ to $C_1$, so $\mathrm{dist}_{G^{(k)}}(x_0, B^{(k)}) = \mathrm{dist}_{G^{(k)}}(x_0, R^{(k)}) = d \in \{k + 1, \dots, r - 1\}$.
   - Every internal bridge vertex $e_{v,j}$ satisfies $\mathrm{dist}_{G^{(k)}}(e_{v,j}, B^{(k)}) = \mathrm{dist}_{G^{(k)}}(e_{v,j}, R^{(k)}) \in \{k + 1, \dots, r - 1\}$ by Claim (d), so it is either dead or live with distance in $\{k + 1, \dots, r - 1\}$.

At $k = r - 1$, Invariant $\mathcal{I}(r - 1)$ leaves no room for live vertices (since $\{r, \dots, r - 1\} = \emptyset$). Setting $(H, B_H, R_H, u) := (G^{(r-1)}, B^{(r-1)}, R^{(r-1)}, u)$ yields a sealed-vertex gadget for $(D, S)$ with $|B_H| = |R_H| \le 2^{r-1}$. $\square$

### 4. Play-for-Play Reduction for All $r \ge 2$

Fix finite sets $D, S \subseteq \mathbb{Z}_{\ge 1}$ with $r = \max(D \cup S) \ge 2$, and fix a sealed-vertex gadget $(H, B_H, R_H, u)$ for $(D, S)$ given by Lemma 1. Since $(D, S)$ is fixed, $r$ and $|V_H|$ are constants.

Choose the source `PSPACE`-complete game $T$ according to membership of $r$:
- If $r \in D \setminus S$, set $T := \text{Snort}$ (`GraphDistance({1}, ∅)`).
- If $r \in S \setminus D$, set $T := \text{Col}$ (`GraphDistance(∅, {1})`).
- If $r \in D \cap S$, set $T := \text{Node-Kayles}$ (`GraphDistance({1}, {1})`).

Given an instance $(G, c)$ of $T$ (a finite simple graph $G = (V, E)$ with valid partial coloring $c$ and Blue to move; padded with isolated colored vertices if needed so $|c^{-1}(B)| = |c^{-1}(R)|$), construct an instance $(G', c')$ of `GraphDistance(D, S)` in linear time $O(|V| + |E|)$ as follows:
1. Start with the vertex set $V$ carrying the same initial colors $c'(v) := c(v)$ for all $v \in V$.
2. For each edge $e = \{x, y\} \in E$, replace $e$ by a fresh path of length $r$:
   $$x = w_{e,0} - w_{e,1} - \dots - w_{e,r} = y.$$
3. For each internal vertex $w_{e,i}$ ($e \in E$, $1 \le i \le r - 1$), attach a fresh vertex-disjoint copy $H_{e,i}$ of $(H, B_H, R_H, u)$ by identifying its root $u$ with $w_{e,i}$, inheriting the coloring $(B_H, R_H)$ on $V(H_{e,i}) \setminus \{w_{e,i}\}$ and leaving $w_{e,i}$ empty.

**Verification of the reduction:**
1. *Simplicity and size:* Since $G$ is simple and $r \ge 2$, each edge becomes a simple path with fresh internal vertices, and each attached copy of $H$ is simple and shares only the single vertex $w_{e,i}$ with the rest of $G'$. Thus $G'$ is a finite simple graph with $|V(G')| = |V| + (r - 1)|E|\,|V_H|$ and $|E(G')| = |E|\,(r + (r - 1)|E_H|)$, which is $O(|V| + |E|)$ for fixed $(D, S)$. Also $|c'^{-1}(B)| = |c^{-1}(B)| + (r - 1)|E|\,|B_H| = |c^{-1}(R)| + (r - 1)|E|\,|R_H| = |c'^{-1}(R)|$.
2. *Cut-vertex isolation of each gadget:* Every gadget copy $H_{e,i}$ meets $V(G') \setminus V(H_{e,i})$ only at the single vertex $w_{e,i}$. Consequently:
   - For all $a, b \in V(H_{e,i})$, every simple path from $a$ to $b$ lies entirely inside $H_{e,i}$, so $\mathrm{dist}_{G'}(a, b) = \mathrm{dist}_{H_{e,i}}(a, b) = \mathrm{dist}_H(a, b)$.
   - For every vertex $a \in V(H_{e,i})$ and every vertex $b \in V(G') \setminus V(H_{e,i})$, every path from $a$ to $b$ passes through $w_{e,i}$, so $\mathrm{dist}_{G'}(a, b) = \mathrm{dist}_H(a, w_{e,i}) + \mathrm{dist}_{G'}(w_{e,i}, b)$.
3. *No gadget–outside interactions:* Let $a \in C_{H_{e,i}}$ be a colored vertex inside any gadget copy $H_{e,i}$.
   - For any $x \in V$: $x \notin V(H_{e,i})$, so $\mathrm{dist}_{G'}(w_{e,i}, x) \ge 1$ and hence
     $$\mathrm{dist}_{G'}(a, x) = \mathrm{dist}_H(a, u) + \mathrm{dist}_{G'}(w_{e,i}, x) \ge r + 1 > r = \max(D \cup S).$$
   - For any colored vertex $a' \in C_{H_{e',j}}$ in a distinct gadget copy $(e', j) \neq (e, i)$: $\mathrm{dist}_{G'}(w_{e,i}, w_{e',j}) \ge 1$, so
     $$\mathrm{dist}_{G'}(a, a') = \mathrm{dist}_H(a, u) + \mathrm{dist}_{G'}(w_{e,i}, w_{e',j}) + \mathrm{dist}_H(u, a') \ge r + 1 + r = 2r + 1 > r.$$
   Therefore no colored vertex in any gadget copy conflicts with any vertex in $V$ or any other gadget copy, and no gadget vertex ever restricts play on $V$ (initially or after any subsequent moves on $V$).
4. *Vertex condition:* Every vertex in $V(G') \setminus V$ belongs to some $V(H_{e,i})$. If it is in $C_{H_{e,i}}$ it is already colored; if it is in $V(H_{e,i}) \setminus C_{H_{e,i}}$ it is dead in $H_{e,i}$ by Lemma 1, and since internal distances in $H_{e,i}$ are unchanged (Item 2), it remains blocked from both Blue and Red in $G'$ at all times. Thus no vertex in $V(G') \setminus V$ is ever playable.
5. *Edge condition and exact distance scaling on $V$:* For any two distinct vertices $x, y \in V$, any simple path between $x$ and $y$ cannot enter $V(H_{e,i}) \setminus \{w_{e,i}\}$ (as $w_{e,i}$ is a cut-vertex), so it traverses only the $r$-subdivided edges of $G$. Hence
   $$\mathrm{dist}_{G'}(x, y) = r \cdot \mathrm{dist}_G(x, y)$$
   (including $\infty = r \cdot \infty$ if $x, y$ lie in different components). Since $r = \max(D \cup S)$, for every $d \ge 2$ we have $rd \ge 2r > r$, so $rd \notin D \cup S$. Thus for distinct $x, y \in V$:
   - $\mathrm{dist}_{G'}(x, y) \in D \iff \bigl(r \in D \text{ and } \{x, y\} \in E\bigr)$;
   - $\mathrm{dist}_{G'}(x, y) \in S \iff \bigl(r \in S \text{ and } \{x, y\} \in E\bigr)$.
   Matching the three choices of $T$:
   - $r \in D \setminus S$: opposite colors are forbidden iff $\{x, y\} \in E$, and same colors are never forbidden — identical to `Snort` on $G$.
   - $r \in S \setminus D$: same colors are forbidden iff $\{x, y\} \in E$, and opposite colors are never forbidden — identical to `Col` on $G$.
   - $r \in D \cap S$: both same and opposite colors are forbidden iff $\{x, y\} \in E$ — identical to `Node-Kayles` on $G$.
6. *Validity, reachability, and play-for-play equivalence:* Combining Items 2, 3, and 5, $(G', c')$ is a valid $(D, S)$-coloring with $|c'^{-1}(B)| = |c'^{-1}(R)|$ (hence reachable from the empty board with Blue to move). By Items 3, 4, and 5, the set of legal moves at every reachable state matches that of $T$ on $(G, c)$ identically via the identity map on $V$, giving a play-for-play isomorphism of game trees. Thus Blue has a winning strategy on $(G', c')$ in `GraphDistance(D, S)` if and only if Blue has a winning strategy on $(G, c)$ in $T$.

Therefore `GraphDistance(D, S)` is `PSPACE`-hard, and hence `PSPACE`-complete, for every fixed pair of finite sets $D, S \subseteq \mathbb{Z}_{\ge 1}$ with $D \cup S \neq \emptyset$. $\blacksquare$

---

## Remarks (Not Part of Main Claim)

1. **Planar special cases (partial remark toward Open Problem 2):** Our `F(r)` gadget in Case 1 is planar with $u$ on the outer face. In Case 2, whenever $S \cap \{1, \dots, r-1\} = \emptyset$ (e.g., $D = \{r\}, S = \emptyset$ or $D = \emptyset, S = \{r\}$) or $D \cup S = \{1, \dots, r\}$, there are also planar sealed-vertex gadgets with $u$ on the outer face (for $D \cup S = \{1, \dots, r\}$, $G^{(0)}$ itself is already planar and requires zero doublings; for $S \cap \{1, \dots, r-1\} = \emptyset$, the bridge-ladder gadget on two $r$-vertex monochromatic paths is planar). Thus planar `GraphDistance(D, S)` is also `PSPACE`-complete in those cases when $r \notin D \cap S$ (via planar `Snort`/`Col`, Burke–Hearn 2018/2019). Full Open Problem 2 remains open as it subsumes planar `Node-Kayles`.
2. **Infinite fixed sets (outside `BH3`'s finite-set convention):** Note that for fixed infinite sets $D, S \subseteq \mathbb{Z}_{\ge 1}$, `P`-time cases exist (e.g., $(\mathbb{Z}_{\ge 1}, \emptyset)$, $(\emptyset, \mathbb{Z}_{\ge 1})$, $(\mathbb{Z}_{\ge 1}, \mathbb{Z}_{\ge 1})$ reduce immediately to counting component sizes). `arXiv:1605.06801v2` explicitly restricts $D, S$ to finite subsets (§1.1, L100).
3. **Small edgeless inputs (`M1`):** Definition 1 (`1605.06801v2` L89) formally requires $D, S \subseteq \{1, \dots, |V(G')|\}$. Whenever $|E(G)| \ge 1$, $|V(G')| \ge 2 + (r - 1)|V_H| > r$ automatically. If $|E(G)| = 0$ and $|V(G)| < r$, appending one disconnected copy of $(H, B_H, R_H)$ ensures $|V(G')| \ge |V_H| \ge r + 1 > r$ while preserving validity, $|B| = |R|$, and the exact game tree.
4. **Label:** Written proof, internally audited (blind audit `PASS` in `AUDIT.md`; Gate 3 `PASS` in `notes/gate3-receipt.md`; not externally peer-reviewed or Lean-checked); verified mechanically across all small $(D, S)$ and full game-tree isomorphisms by [verify.py](file:///home/antigravity/kolinhuang0427/open-math/targets/burke-1605.06801-graphdistance-open1/verify.py).

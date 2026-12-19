# Generic Best-Response Cycles for $k$-Edge Asymmetric Swap Games (`Sum-ASG` and `Max-ASG`) for All $k \ge 1$

We prove the conjecture of Lenzner (`arXiv:1212.4797v2` / *SPAA 2013*, §3.1 Remark, `dynamics_full_version.tex` L496–498): for **every** integer $k \ge 1$, both the `Sum-ASG` and the `Max-ASG` admit best-response cycles in simple connected graphs where **every** agent owns exactly $k$ edges, via a single generic $k$-lifting construction.

## Preliminaries (Verbatim from `arXiv:1212.4797v2`)

An instance of the *Asymmetric Swap Game* (ASG) is a simple, loopless, undirected graph $G = (V, E)$ together with an edge-ownership orientation $\vec{E}$ assigning each undirected edge $\{u, v\} \in E$ to a unique owner ($u \to v$ means $u$ owns $\{u, v\}$). Write $d_G(u, v)$ for the shortest-path distance in the underlying undirected graph $G$.
- In `Sum-ASG`, agent $u$'s cost is $c_G^{\mathrm{sum}}(u) := \sum_{v \in V} d_G(u, v)$ if $G$ is connected, and $+\infty$ otherwise.
- In `Max-ASG`, agent $u$'s cost is $c_G^{\mathrm{max}}(u) := \max_{v \in V} d_G(u, v)$ if $G$ is connected, and $+\infty$ otherwise.

An admissible single-edge swap for agent $u$ replaces one edge $u \to x$ owned by $u$ with a new edge $u \to w$ owned by $u$ such that $w \ne u$ and $\{u, w\}$ is not currently an edge of the underlying undirected graph $G$ (regardless of ownership). A *best-response move* is an admissible swap strictly decreasing $u$'s cost and achieving the minimum possible cost among all admissible swaps of $u$. A *best-response cycle* (`dynamics_full_version.tex` L119) is a cyclic sequence of states $G_1, G_2, G_3, G_4$ such that $G_{i+1 \bmod 4}$ arises from $G_i$ by a best-response move of a single agent.

---

## Generic $k$-Lifting Construction (`Lift_k`)

Let $k \ge 1$ be any integer, and let $G_0 = (V_0, E_0)$ be any simple, loopless, connected graph with edge-ownership orientation such that every vertex $v \in V_0$ owns **exactly $1$ edge**. Set
$$s := 2k + 1, \qquad M := 1 + (k - 1) s = 2k^2 - k.$$
Construct $G^{(k)} = \mathrm{Lift}_k(G_0)$ as follows (for $k = 1$, $G^{(1)} = G_0$):
1. Start with $G_0$ (all vertices and owned edges).
2. For every vertex $v \in V_0$ and every $j \in \{1, \dots, k - 1\}$, introduce a fresh vertex-disjoint clique $C_{v, j} \cong K_s$ on vertices $\{h_{v, j, 0}, h_{v, j, 1}, \dots, h_{v, j, s-1}\}$.
3. Orient the edges of $C_{v, j}$ $k$-regularly: for each $r \in \{0, \dots, s-1\}$, vertex $h_{v, j, r}$ owns the $k$ edges $h_{v, j, r} \to h_{v, j, (r + t) \bmod s}$ for $t = 1, \dots, k$.
4. Add a single **bridge edge** $v \to h_{v, j, 0}$ owned by $v$.

**Structural properties of $G^{(k)}$:**
- **Simple, loopless, connected:** In step 3, for any distinct $r_1, r_2 \in \mathbb{Z}_s$, the cyclic difference $(r_2 - r_1) \bmod s$ lies in $\{1, \dots, 2k\}$, so *exactly one* of $(r_2 - r_1) \bmod s$ and $(r_1 - r_2) \bmod s$ lies in $\{1, \dots, k\}$. Thus every unordered pair in $C_{v, j}$ appears as an edge exactly once (no parallel edges, no loops). Each $C_{v, j}$ attaches to $G_0$ via a unique bridge $(v, h_{v, j, 0})$, so $G^{(k)}$ is simple, loopless, and connected, with $|V(G^{(k)})| = |V_0| \cdot M$.
- **Exact uniform ownership $k$:** Every $v \in V_0$ owns $1$ edge in $G_0$ plus $k - 1$ bridge edges ($k$ total). Every $h_{v, j, r} \in C_{v, j}$ owns $k$ edges inside $C_{v, j}$.
- **Exact distance formula for $V_0$-edges:** For every $u, v \in V_0$ and $j \in \{1, \dots, k-1\}$,
  $$d_{G^{(k)}}(u, h_{v, j, 0}) = d_{G_0}(u, v) + 1, \qquad d_{G^{(k)}}(u, h_{v, j, r}) = d_{G_0}(u, v) + 2 \quad (1 \le r \le s - 1).$$
  Therefore, writing $K_0 := |V_0|(k - 1)(1 + 2(s - 1)) = |V_0|(k - 1)(4k + 1)$, whenever $u \in V_0$ swaps its $G_0$-edge $e_u = (u \to x)$ to any admissible target $w \in V_0$ yielding a connected graph $G_0'$, the exact costs in $\mathrm{Lift}_k(G_0')$ are:
  $$c_{\mathrm{Lift}_k(G_0')}^{\mathrm{sum}}(u) \;=\; M \sum_{v \in V_0} d_{G_0'}(u, v) + K_0, \tag{1}$$
  $$c_{\mathrm{Lift}_k(G_0')}^{\mathrm{max}}(u) \;=\; \max_{v \in V_0} d_{G_0'}(u, v) + 2\cdot\mathbf{1}_{k \ge 2}. \tag{2}$$

---

## Lemma 1 (Universal Exclusion of Bridge Swaps and Clique Targets)

Let $k \ge 2$, let $u \in V_0$, let $e_u = (u \to x)$ be $u$'s owned $G_0$-edge, and let $G_0^{\mathrm{mv}}$ be the result of swapping $e_u$ to a target $w^* \in V_0$ that yields a connected graph. Let $S_0 := \sum_{y \in V_0} d_{G_0^{\mathrm{mv}}}(u, y)$ and $D_0 := \max_{y \in V_0} d_{G_0^{\mathrm{mv}}}(u, y)$.

1. **Bridge swaps never improve:** Replacing any bridge edge $(u \to h_{u, j, 0})$ with $(u \to z)$ for $z \notin C_{u, j}$ disconnects $C_{u, j}$ (cost $+\infty$). Replacing it with $(u \to h_{u, j, r})$ ($1 \le r \le s-1$) is a graph isomorphism fixing $V(G^{(k)}) \setminus C_{u, j}$ and swapping the roles of $h_{u, j, 0}$ and $h_{u, j, r}$ inside $K_s$, so both $c^{\mathrm{sum}}(u)$ and $c^{\mathrm{max}}(u)$ are unchanged.

2. **Swapping $e_u$ to $w' \in C_{u, j}$ (same base vertex):** Let $G''$ be the resulting graph. Any path in $G''$ from $u$ to $y \in V_0$ cannot use the bridge or $(u, w')$ productively (entering $C_{u, j}$ and exiting back to $u$ only lengthens the path), so $d_{G''}(u, y) = d_{G_0 - e_u}(u, y)$ for all $y \in V_0$ (with $+\infty$ if $G_0 - e_u$ is disconnected). Meanwhile, on $C_{u, j}$, $d_{G''}(u, y)$ drops by at most $1$ on each of the $s - 1 = 2k$ vertices $h_{u, j, 1}, \dots, h_{u, j, s-1}$ (and $0$ on $h_{u, j, 0}$).
   - For `Sum-ASG`: if $G_0 - e_u$ is disconnected, $c^{\mathrm{sum}}_{G''}(u) = +\infty$. Otherwise, if $\sum_{y \in V_0} d_{G_0 - e_u}(u, y) - S_0 \ge 1$, then
     $$c_{G''}^{\mathrm{sum}}(u) - c_{\mathrm{Lift}_k(G_0^{\mathrm{mv}})}^{\mathrm{sum}}(u) \;\ge\; M \cdot 1 - 2k \;=\; 2k^2 - 3k \;>\; 0 \qquad (\forall k \ge 2).$$
   - For `Max-ASG`: if $\max_{y \in V_0} d_{G_0 - e_u}(u, y) \ge D_0$ (or $G_0 - e_u$ is disconnected), then $c_{G''}^{\mathrm{max}}(u) \ge D_0 + 2 = c_{\mathrm{Lift}_k(G_0^{\mathrm{mv}})}^{\mathrm{max}}(u)$.

3. **Swapping $e_u$ to $w' \in C_{v, j}$ ($v \in V_0 \setminus \{u\}$):** Let $G''$ be the resulting graph. Any simple path in $G''$ from $u$ to $y \in V_0 \setminus \{u\}$ either avoids $C_{v, j}$ (length $\ge d_{G_0 - e_u}(u, y)$) or uses the new edge $(u, w')$, crosses $C_{v, j}$ to $h_{v, j, 0}$, traverses the bridge to $v$, and then continues in $G_0 - e_u$ to $y$ (length $\ge 1 + 0 + 1 + d_{G_0 - e_u}(v, y) = 2 + d_{G_0 - e_u}(v, y)$, with $1 + 1 + 0 = 2$ if $y = v$ and $w' = h_{v, j, 0}$). Thus, setting
   $$d_{\mathrm{lb}}^{(v)}(y) := \min\bigl\{d_{G_0 - e_u}(u, y),\; 2 + d_{G_0 - e_u}(v, y)\bigr\} \qquad (y \in V_0),$$
   (interpreting unreachable distances as $+\infty$, and $d_{\mathrm{lb}}^{(v)}(u) = 0$), we have $d_{G''}(u, y) \ge d_{\mathrm{lb}}^{(v)}(y)$ for every $y \in V_0$. For every $y \in V_0 \setminus \{v\}$ and every $j' \in [k-1]$, distances to $C_{y, j'}$ are $d_{G''}(u, y) + 1$ (one vertex) and $d_{G''}(u, y) + 2$ ($s-1$ vertices); likewise for $y = v$ and every $j' \ne j$. On $C_{v, j}$ itself, $d_{G''}(u, w') = 1$ and $d_{G''}(u, z) = 2$ for the other $s - 1$ vertices (sum $1 + 2(s-1) = 2s - 1$), whereas in $\mathrm{Lift}_k(G_0^{\mathrm{mv}})$ the sum on $C_{v, j}$ is $s\, d_{G_0^{\mathrm{mv}}}(u, v) + 2s - 1$. Therefore, writing
   $$A_v := \sum_{y \in V_0 \setminus \{v\}} \bigl(d_{\mathrm{lb}}^{(v)}(y) - d_{G_0^{\mathrm{mv}}}(u, y)\bigr), \qquad B_v := d_{\mathrm{lb}}^{(v)}(v) - d_{G_0^{\mathrm{mv}}}(u, v), \qquad C_v := d_{G_0^{\mathrm{mv}}}(u, v),$$
   we obtain (with $M = 1 + (k - 1)s$ and $s = 2k + 1$):
   $$c_{G''}^{\mathrm{sum}}(u) - c_{\mathrm{Lift}_k(G_0^{\mathrm{mv}})}^{\mathrm{sum}}(u) \;\ge\; M A_v + \bigl(1 + (k - 2)s\bigr) B_v - s C_v, \tag{3}$$
   and for `Max-ASG`,
   $$c_{G''}^{\mathrm{max}}(u) \;\ge\; \max_{y \in V_0 \setminus \{v\}} d_{\mathrm{lb}}^{(v)}(y) + 2. \tag{4}$$

**Remark (Checking positivity of (3) for all $k \ge 2$):** Rewrite the RHS of (3) in terms of $t := k - 2 \ge 0$ (so $s = 2t + 5$ and $M = 1 + (t + 1)s = 2t^2 + 7t + 6$):
$$\mathrm{RHS}(t) \;=\; 2(A_v + B_v)\, t^2 + \bigl(7 A_v + 5 B_v - 2 C_v\bigr)\, t + \bigl(6 A_v + B_v - 5 C_v\bigr). \tag{3'}$$
Thus $\mathrm{RHS}(t) \ge 0$ for **all** integers $k \ge 2$ ($t \ge 0$) whenever the three integer coefficients satisfy $A_v + B_v \ge 0$, $7 A_v + 5 B_v - 2 C_v \ge 0$, and $6 A_v + B_v - 5 C_v \ge 0$. $\square$

---

## Theorem 1 (`Sum-ASG` Best-Response Cycle for All $k \ge 1$)

Define the 20-vertex base sequence $G_1^{\mathrm{sum}}, G_2^{\mathrm{sum}}, G_3^{\mathrm{sum}}, G_4^{\mathrm{sum}}$ on
$$V_0^{\mathrm{sum}} := \{a_1,\dots,a_5,\; b_1,b_2,b_3,\; c_1,\dots,c_8,\; d_1,\dots,d_4\}$$
(Lenzner's `1edgeswapbr_horizontal.pdf` with $c_8$ included so that $n_c = 8 = n_b + n_d + 1$). Fixed owned edges in all four states:
- $a_5 \to a_4 \to a_3 \to a_2 \to a_1$;
- $c_j \to c_1$ for $j = 2, \dots, 8$, and $c_1 \to b_1$;
- $d_j \to d_1$ for $j = 2, 3, 4$, and $d_1 \to b_3 \to b_2 \to b_1$.

The two moving edges $(e_{a_1}, e_{b_1})$ cycle through:
- $G_1^{\mathrm{sum}}$: $(a_1 \to b_1,\; b_1 \to d_1)$,
- $G_2^{\mathrm{sum}}$: $(a_1 \to c_1,\; b_1 \to d_1)$,
- $G_3^{\mathrm{sum}}$: $(a_1 \to c_1,\; b_1 \to a_4)$,
- $G_4^{\mathrm{sum}}$: $(a_1 \to b_1,\; b_1 \to a_4)$.

For every $k \ge 1$, the sequence $\mathrm{Lift}_k(G_1^{\mathrm{sum}}) \to \mathrm{Lift}_k(G_2^{\mathrm{sum}}) \to \mathrm{Lift}_k(G_3^{\mathrm{sum}}) \to \mathrm{Lift}_k(G_4^{\mathrm{sum}}) \to \mathrm{Lift}_k(G_1^{\mathrm{sum}})$ is a valid best-response cycle in `Sum-ASG` in which every agent owns exactly $k$ edges.

### Proof

In $G_0^{\mathrm{sum}}$, exact BFS sums for the moving agent across all admissible targets $w \in V_0^{\mathrm{sum}}$ establish:
1. **Step 1 ($G_1^{\mathrm{sum}} \to G_2^{\mathrm{sum}}$, agent $a_1$ swaps $b_1 \to c_1$):** Current sum $50$, target sum $49$ (unique minimum over all $18$ admissible targets in $V_0^{\mathrm{sum}}$).
   - $G_0^{\mathrm{sum}} - e_{a_1}$ splits into two components $\{a_1,\dots,a_5\}$ and $V_0^{\mathrm{sum}} \setminus \{a_1,\dots,a_5\}$. Thus $v = a_1$ and every $v \in \{a_2,\dots,a_5\}$ leave $G''$ disconnected (cost $+\infty$); every $v \in \{b_1..b_3, c_1..c_8, d_1..d_4\}$ reconnects the two components with finite $d_{\mathrm{lb}}^{(v)}$ and $\min(c_2, c_1, c_0) \ge (30, 101, 80)$ in (3').
2. **Step 2 ($G_2^{\mathrm{sum}} \to G_3^{\mathrm{sum}}$, agent $b_1$ swaps $d_1 \to a_4$):** Current sum $45$, target sum $43$ (minimum over all $17$ admissible targets in $V_0^{\mathrm{sum}}$, tied only with $a_3$).
   - $\sum d_{G_0 - e_{b_1}}(b_1, y) = 53 = S_0 + 10 \ge S_0 + 1$.
   - For every $v \in V_0^{\mathrm{sum}} \setminus \{b_1\}$, $\min(c_2, c_1, c_0) \ge (6, 17, 8)$ (every coefficient strictly positive!).
3. **Step 3 ($G_3^{\mathrm{sum}} \to G_4^{\mathrm{sum}}$, agent $a_1$ swaps $c_1 \to b_1$):** Current sum $57$, target sum $56$ (unique minimum over all $18$ admissible targets in $V_0^{\mathrm{sum}}$).
   - $\sum d_{G_0 - e_{a_1}}(a_1, y) = 103 = S_0 + 47 \ge S_0 + 1$.
   - For every $v \in V_0^{\mathrm{sum}} \setminus \{a_1\}$, $\min(c_2, c_1, c_0) \ge (32, 108, 86)$.
4. **Step 4 ($G_4^{\mathrm{sum}} \to G_1^{\mathrm{sum}}$, agent $b_1$ swaps $a_4 \to d_1$):** Current sum $41$, target sum $40$ (unique minimum over all $17$ admissible targets in $V_0^{\mathrm{sum}}$).
   - $\sum d_{G_0 - e_{b_1}}(b_1, y) = 48 = S_0 + 8 \ge S_0 + 1$.
   - For every $v \in V_0^{\mathrm{sum}} \setminus \{b_1\}$, $\min(c_2, c_1, c_0) \ge (8, 24, 14)$.

By (1) and Lemma 1, for every $k \ge 1$ the cycle move strictly improves the moving agent's cost (by $M$, $2M$, $M$, $M$ respectively) and is weakly better than every other admissible swap in $G^{(k)}$ — hence is a best-response move. (In `verify.py`, all three integer coefficients of (3') are verified directly for every connected `(step, v)` pair, and full BFS over all representative swaps in the actual graph $G^{(k)}$ is verified for $k = 1, 2, 3$.) $\square$

---

## Theorem 2 (`Max-ASG` Best-Response Cycle for All $k \ge 1$)

Define the 20-vertex base sequence $G_1^{\mathrm{max}}, G_2^{\mathrm{max}}, G_3^{\mathrm{max}}, G_4^{\mathrm{max}}$ on
$$V_0^{\mathrm{max}} := \{a_1,\dots,a_6,\; b_1,\dots,b_4,\; c_1,\; d_1,d_2,d_3,\; e_1,\dots,e_6\}$$
(Lenzner's `max1edgeswapbr.pdf`). Fixed owned edges in all four states:
- $a_6 \to a_5 \to a_4 \to a_3 \to a_2 \to a_1$;
- $e_6 \to e_5 \to e_4 \to e_3 \to e_2 \to e_1 \to d_1$;
- $d_3 \to d_2 \to d_1 \to c_1 \to b_1$;
- $b_4 \to b_3 \to b_2 \to b_1$.

The two moving edges $(e_{a_1}, e_{b_1})$ cycle through:
- $G_1^{\mathrm{max}}$: $(a_1 \to e_1,\; b_1 \to a_1)$,
- $G_2^{\mathrm{max}}$: $(a_1 \to e_5,\; b_1 \to a_1)$,
- $G_3^{\mathrm{max}}$: $(a_1 \to e_5,\; b_1 \to a_3)$,
- $G_4^{\mathrm{max}}$: $(a_1 \to e_1,\; b_1 \to a_3)$.

For every $k \ge 1$, the sequence $\mathrm{Lift}_k(G_1^{\mathrm{max}}) \to \mathrm{Lift}_k(G_2^{\mathrm{max}}) \to \mathrm{Lift}_k(G_3^{\mathrm{max}}) \to \mathrm{Lift}_k(G_4^{\mathrm{max}}) \to \mathrm{Lift}_k(G_1^{\mathrm{max}})$ is a valid best-response cycle in `Max-ASG` in which every agent owns exactly $k$ edges.

### Proof

Exact BFS eccentricities in $G_0^{\mathrm{max}}$ establish across all admissible targets $w \in V_0^{\mathrm{max}}$:
1. **Step 1 ($G_1^{\mathrm{max}} \to G_2^{\mathrm{max}}$, $a_1$ swaps $e_1 \to e_5$):** Eccentricity $6 \to 5$ (optimal; tied with $e_2, e_3, e_4$). $\max d_{G_0 - e_{a_1}}(a_1, y) = 9 \ge 5$, and for every $v \in V_0^{\mathrm{max}} \setminus \{a_1\}$, $\max_{y \in V_0^{\mathrm{max}} \setminus \{v\}} d_{\mathrm{lb}}^{(v)}(y) \ge 5$.
2. **Step 2 ($G_2^{\mathrm{max}} \to G_3^{\mathrm{max}}$, $b_1$ swaps $a_1 \to a_3$):** Eccentricity $6 \to 5$ (optimal; tied with $a_2$). $\max d_{G_0 - e_{b_1}}(b_1, y) = 13 \ge 5$, and for every $v \ne b_1$, $\max_{y \ne v} d_{\mathrm{lb}}^{(v)}(y) \ge 5$.
3. **Step 3 ($G_3^{\mathrm{max}} \to G_4^{\mathrm{max}}$, $a_1$ swaps $e_5 \to e_1$):** Eccentricity $7 \to 6$ (optimal; tied with $e_2, e_3$). $\max d_{G_0 - e_{a_1}}(a_1, y) = 11 \ge 6$, and for every $v \ne a_1$, $\max_{y \ne v} d_{\mathrm{lb}}^{(v)}(y) \ge 6$.
4. **Step 4 ($G_4^{\mathrm{max}} \to G_1^{\mathrm{max}}$, $b_1$ swaps $a_3 \to a_1$):** Eccentricity $8 \to 7$ (optimal; tied with $e_1$). $\max d_{G_0 - e_{b_1}}(b_1, y) = 9 \ge 7$, and for every $v \ne b_1$, $\max_{y \ne v} d_{\mathrm{lb}}^{(v)}(y) \ge 7$.

By (2) and Lemma 1 (parts 1, 2, and (4)), for every $k \ge 1$ each cycle move strictly reduces $c^{\mathrm{max}}(u)$ by $1$ and attains the minimum possible cost over all admissible swaps in $G^{(k)}$ — hence is a best-response move. $\square$

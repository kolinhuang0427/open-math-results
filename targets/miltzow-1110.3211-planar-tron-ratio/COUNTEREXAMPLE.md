# Counterexample to Miltzow's Planar `Tron` $\Theta(\sqrt{n})$ Extremal Ratio Conjecture

- **Target:** `miltzow-1110.3211-planar-tron-ratio`
- **Primary Source:** Tillmann Miltzow, *"Tron, a combinatorial Game on abstract Graphs"*, `arXiv:1110.3211v1` (`cs.DM`, `cs.GT`, 14 Oct 2011; *Proc. FUN 2012*, LNCS 7288), `introduction.tex` (ll. 16–30), `basicObservation.tex` (ll. 7–25, 93–98), and `extremalQuestion.tex` §3.1 (*Planar Graphs*, ll. 143–146, 160–271).
- **Verdict:** **REFUTED.** There exists an explicit infinite family of simple, connected, planar graphs $G_k$ on $n = 8k + 8$ vertices ($k \ge 4$) — and by attaching $m \in \{0, \dots, 7\}$ pendant leaves, a simple, connected, planar graph $G_{k, m}$ of **every** order $n \ge 40$ — achieving optimal `Tron` score ratio
  $$\left(\frac{\#B}{\#A}\right)_{G_k} \ge \frac{4k + 4}{10} = \frac{n}{20} = \Theta(n) \qquad \text{and} \qquad \left(\frac{\#B}{\#A}\right)_{G_{k, m}} \ge \frac{n - 7}{20} = \Theta(n),$$
  disproving Miltzow's conjecture that the $\Theta(\sqrt{n})$ ratio of his *planar visage* is asymptotically tight on planar graphs.

---

## 1. Exact Primary-Source Rules and Conjecture

From `introduction.tex` (ll. 16–30) and `basicObservation.tex` (ll. 7–25) of `arXiv:1110.3211v1`:

> Given an undirected graph $G = (V, E)$, two players (`Alice` and `Bob`) play with complete information in turns:
> 1. `Alice` chooses a start vertex $a_0 \in V$.
> 2. `Bob` chooses a distinct start vertex $b_0 \in V \setminus \{a_0\}$.
> 3. Thereafter `Alice` and `Bob` alternate moving from their current vertex to an adjacent vertex not yet traversed by either player. If one player has no legal move, that player stops while the other continues moving until neither player has a legal move.
> 4. Letting $\#A$ and $\#B$ denote the total numbers of vertices traversed by `Alice` and `Bob`, the **outcome** of the game is $\#B / \#A$. `Bob` plays rationally to maximize $\#B / \#A$, and `Alice` plays rationally to minimize $\#B / \#A$.

In §3 (`extremalQuestion.tex` ll. 140–146, 194–221), Miltzow constructs the *planar visage* (for Bob) and *planar visage for Alice* achieving $\#B / \#A = \Theta(\sqrt{n})$ and $\#A / \#B = \Theta(\sqrt{n})$ on $n$-vertex planar graphs, and closes §3.1 (ll. 257–271) with:

> *"We end the section on planar graphs with a remark, that in both planar visages we presented, it is possible for the winning player to cut off his or her opponent within at most 20 turns. But this might not be the optimal strategy, as shown in example 5. Thus you cannot proof a lower bound of $\Omega(\sqrt{n})$, by showing that each player receives at least $\Omega(\sqrt{n})$ vertices. However, the author feels that a totally different kind of idea would be needed to improve the planar visage. **We conjecture that the upper bound is tight.**"*

That is, Miltzow conjectures that for $n$-vertex planar graphs under rational play, the extremal score ratio cannot asymptotically exceed $\Theta(\sqrt{n})$:
$$\max_{\substack{|V(G)| = n \\ G\text{ planar}}} \max\!\left(\frac{\#B}{\#A},\, \frac{\#A}{\#B}\right) = O(\sqrt{n}).$$
(Note also that by Miltzow's Lemma 2 in `basicObservation.tex` ll. 93–98, deleting Alice's optimal start vertex preserves planarity and shows $(\#A/\#B)_G \le (\#B/\#A)_{G - a_0} + 1$, so $\#B/\#A$ is the governing extremal ratio.)

---

## 2. Why Miltzow's Planar Visage Stopped at $\Theta(\sqrt{n})$, and the Key New Idea

In Miltzow's non-planar *visage*, two bottleneck vertices ($\square$ and $\times$) alternate along a large cycle $C$ and both attach to a single shared overhead graph $O$. In a planar embedding, $\square$ and $\times$ must sit on opposite sides of $C$, so the shared overhead graph $O$ cannot connect $\square$ to $\times$ without crossing $C$. Miltzow resolved this by cutting $C$ open into a long path $P$, which gave Alice a $\Theta(\sqrt{n})$ escape trade-off (`Example 5`).

Our **planar double-bipyramid** $G_k$ overcomes this obstruction with two new ideas:
1. **Decoupled polar waiting fans (no shared overhead graph):** Instead of connecting the two poles $P_1$ and $P_2$ through a single shared overhead graph, we place an independent $3$-vertex waiting fan $W_1$ inside the inner cycle adjacent to $P_1$ and a symmetric $3$-vertex waiting fan $W_2$ outside the outer cycle adjacent to $P_2$. Because Bob moves *second*, he does not need a direct path between $P_1$ and $P_2$: whichever hemisphere Alice chooses for $a_0$, Bob opens in the opposite hemisphere.
2. **Doubled equator ($C_1$ and $C_2$):** A single equator cycle $C$ with poles $P_1, P_2$ and waiting fans $W_1, W_2$ still fails to achieve $\Theta(n)$ if Alice starts at a spoke vertex $c_0 \in C$, moves $c_0 \to P_1 \to c_{4j}$ (at distance $\sqrt{k}$ from $c_0$), and walks back toward her own puncture $c_0$. Replacing $C$ by **two concentric cycles** $C_1, C_2$ joined by rungs at every $4$th vertex eliminates this vulnerability: Alice's start vertex $c_{1, 4j_0}$ punctures $C_1$ but leaves $C_2$ completely intact. Bob can descend from $P_2$ via $C_2$ onto $C_1$ to trap Alice in $O(1)$ vertices, step $4$ vertices along $C_1$ to the next rung, climb back onto the unbroken cycle $C_2$, and bypass $c_{1, 4j_0}$ to collect all $4k - O(1)$ vertices of $C_2$.

---

## 3. Construction of the Planar Double-Bipyramid Family $G_{k, m}$

Fix an integer $k \ge 4$ and an integer $m \in \{0, 1, \dots, 7\}$, and set $M = 4k$. Define the undirected simple graph $G_{k, m} = (V, E)$ as follows (write $G_k := G_{k, 0}$):

- **Vertex set $V$** (cardinality $n = 8k + 8 + m$):
  1. Inner cycle $C_1 = \{c_{1, 0}, c_{1, 1}, \dots, c_{1, 4k - 1}\}$ ($4k$ vertices).
  2. Outer cycle $C_2 = \{c_{2, 0}, c_{2, 1}, \dots, c_{2, 4k - 1}\}$ ($4k$ vertices).
  3. North pole $P_1$ and South pole $P_2$ ($2$ vertices).
  4. North waiting fan $W_1 = \{u_0, u_1, u_2\}$ and South waiting fan $W_2 = \{w_0, w_1, w_2\}$ ($6$ vertices).
  5. Pendant leaves $Z = \{z_0, \dots, z_{m - 1}\}$ ($m$ vertices; empty when $m = 0$).

- **Edge set $E$** (cardinality $|E| = 11k + 10 + m$):
  1. **Cycles:** $\{c_{1, i}, c_{1, (i+1) \bmod 4k}\}$ and $\{c_{2, i}, c_{2, (i+1) \bmod 4k}\}$ for all $0 \le i < 4k$ ($8k$ edges).
  2. **Rungs:** $\{c_{1, 4j}, c_{2, 4j}\}$ for all $0 \le j < k$ ($k$ edges).
  3. **Polar spokes:** $\{P_1, c_{1, 4j}\}$ and $\{P_2, c_{2, 4j}\}$ for all $0 \le j < k$ ($2k$ edges).
  4. **Waiting fans:** $\{P_1, u_t\}$ and $\{P_2, w_t\}$ for $t \in \{0, 1, 2\}$, together with paths $\{u_0, u_1\}, \{u_1, u_2\}$ and $\{w_0, w_1\}, \{w_1, w_2\}$ ($10$ edges).
  5. **Pendant edges:** $\{P_1, z_t\}$ for $0 \le t < m$ ($m$ edges).

Clearly $G_{k, m}$ is simple (since $4k \ge 16 \ge 3$) and connected (every vertex has a path to $C_1 \cup C_2$ and $P_1$). Moreover, $G_k = G_{k, 0}$ admits the involutive automorphism $\tau$ defined by
$$\tau(P_1) = P_2, \qquad \tau(u_t) = w_t, \qquad \tau(c_{1, i}) = c_{2, i}.$$

---

## 4. Elementary Algebraic Proof of Planarity for All $k \ge 4$, $0 \le m \le 7$

**Theorem 1 (Planarity).** *For every $k \ge 4$ and every $m \in \{0, \dots, 7\}$, $G_{k, m}$ admits a crossing-free straight-line planar embedding in $\mathbb{Z}^2$.*

*Proof.* Set $L = 2k - 2 \ge 6$ (so $2L = 4k - 4$) and define the strictly concave quadratic $f(x) = L^2 - x^2$ on $[-L, L]$. Assign integer coordinates to every vertex of $G_{k, m}$:
- For $0 \le i \le 4k - 4$, let $x_i = i - L \in [-L, L]$ and set
  $$c_{1, i} = \bigl(x_i,\, f(x_i)\bigr), \qquad c_{2, i} = \bigl(x_i,\, 10 + f(x_i)\bigr).$$
- Set the poles to
  $$P_1 = (0,\, -10), \qquad P_2 = (0,\, 2L^2 + 20).$$
- Set the waiting fans and pendant leaves to
  $$u_0 = (-2, -12),\quad u_1 = (-1, -13),\quad u_2 = (0, -12), \qquad z_t = (1,\, -13 - t)\;\;(0 \le t < m),$$
  $$w_0 = (L + 1,\, 2L^2 + 19),\quad w_1 = (L + 2,\, 2L^2 + 17),\quad w_2 = (L + 3,\, 2L^2 + 14).$$
- Set the bottom wrap-around vertices of $C_1$ and $C_2$ to
  $$c_{1, 4k-3} = (L, -30),\quad c_{1, 4k-2} = (0, -31),\quad c_{1, 4k-1} = (-L, -30),$$
  $$c_{2, 4k-3} = (L + 1, -40),\quad c_{2, 4k-2} = (0, -41),\quad c_{2, 4k-1} = (-L - 1, -40).$$

All $8k + 8 + m$ coordinate pairs are pairwise distinct (since $L \ge 6$, $2L^2 + 14 \ge 86$, and $-19 \le -13 - t \le -13$). Let $\Gamma_1$ be the $x$-monotone piecewise-linear graph $y = g_1(x)$ of the upper $C_1$ arc ($x \in [-L, L]$), and let $\Gamma_2 = \Gamma_1 + (0, 10)$ be the upper $C_2$ arc ($y = g_2(x) = 10 + g_1(x)$). We verify that the edge families lie in pairwise disjoint open regions of $\mathbb{R}^2$:

1. **Upper $C_1$ and $C_2$ arcs and rungs:** Since $g_1$ is single-valued on $[-L, L]$ and $g_2 = g_1 + 10$, $\Gamma_1$ and $\Gamma_2$ are simple disjoint polygonal chains. Each rung $\{c_{1, 4j}, c_{2, 4j}\}$ ($0 \le j \le k - 1$) is the vertical segment $\{x = x_{4j}\} \times [f(x_{4j}), 10 + f(x_{4j})]$ between $\Gamma_1$ and $\Gamma_2$ at pairwise distinct $x$-coordinates $x_{4j} = 4j - L$.
2. **Spokes from $P_2$:** Take any spoke $\{P_2, c_{2, 4j}\}$ with $a = x_{4j} \in [-L, L]$. If $a = 0$, the open segment lies on $x = 0$ with $y \in (10 + L^2, 2L^2 + 20)$, strictly above $y = 10 + f(0)$. If $a \ne 0$, parameterize $x = t a$ for $t \in (0, 1)$; the vertical height of the segment above the parabola $y = 10 + f(x)$ is
   $$(1 - t)(2L^2 + 20) + t(10 + L^2 - a^2) - (10 + L^2 - t^2 a^2) = (1 - t)\bigl(L^2 + 10 - t a^2\bigr) > 10(1 - t) > 0,$$
   since $|a| \le L$ and $t < 1$. Because $f$ is concave, $g_2(x) \le 10 + f(x)$ on $[-L, L]$, so every open spoke $(P_2, c_{2, 4j})$ lies strictly above $\Gamma_2$ and inside $[-L, L] \times (10, 2L^2 + 20)$. Moreover, no two spokes can be collinear: if $0 \le a < b \le L$ (or symmetrically $-L \le b < a \le 0$), then $(a, 10 + f(a))$ lies strictly below the open segment $(P_2, (b, 10 + f(b)))$, so the rays have strictly distinct slopes.
3. **South waiting fan $W_2$:** The slopes of the rays from $P_2 = (0, 2L^2 + 20)$ to $w_0, w_1, w_2$ are
   $$-\frac{1}{L+1} > -\frac{3}{L+2} > -\frac{6}{L+3} \ge -\frac{2}{3} > -12 > -\frac{2L^2 + 10}{L},$$
   where $-\frac{2L^2 + 10}{L}$ is the slope of the rightmost spoke $(P_2, c_{2, 4k-4})$. Hence the open edges $\{P_2, w_t\}$ lie in distinct rays strictly above the rightmost spoke, and $\{w_0, w_1\}, \{w_1, w_2\}$ lie in the open wedges between consecutive rays inside $\{x > L,\, y \ge 2L^2 + 14 \ge 86\}$.
4. **Spokes from $P_1$:** For every integer $r \in [-L, L - 1]$, the line through the unit segment of $\Gamma_1$ on $[r, r + 1]$ is $y = L^2 + r(r + 1) - (2r + 1)x$. At $x = 0$, this evaluates to $L^2 + r(r + 1) \ge L^2 > -10 = y(P_1)$ (since $r(r + 1) \ge 0$ for all $r \in \mathbb{Z}$). Thus $P_1$ lies strictly below every edge-line of $\Gamma_1$, so the region $K = \{(x, y) : -L \le x \le L,\, -10 \le y \le g_1(x)\}$ is convex with $P_1$ on its bottom edge and every $c_{1, i}$ an extreme point of its upper boundary $\Gamma_1$. Consequently, every open spoke $(P_1, c_{1, 4j})$ lies strictly in $\operatorname{int}(K) \subset (-L, L) \times (-10, L^2)$ and strictly below $\Gamma_1$, and no two spokes can be collinear (otherwise the nearer endpoint would lie in $\operatorname{int}(K)$, impossible).
5. **North waiting fan $W_1$ and pendant leaves $Z$:** All open edges of $W_1$ and $Z$ lie in $[-2, 1] \times [-19, -10) \subset (-L, L) \times (-30, -10)$, strictly below $\operatorname{int}(K)$. For $W_1$, the rays from $P_1 = (0, -10)$ to $u_0, u_1, u_2$ have directions $(-2, -2), (-1, -3), (0, -2)$ in strictly increasing counter-clockwise order ($\det((-2,-2),(-1,-3)) = 4 > 0$ and $\det((-1,-3),(0,-2)) = 2 > 0$), placing $\{u_0, u_1\}, \{u_1, u_2\}$ in disjoint open wedges inside $\{x \le 0\}$. For $Z$, the open segments $(P_1, z_t)$ lie strictly in $\{0 < x \le 1\}$ with distinct slopes $-(3 + t)$.
6. **Bottom wrap-around chains of $C_1$ and $C_2$:** The $C_1$ wrap-around has vertical sides on $x = \pm L$ ($y \in [-30, 0]$) and bottom segments in $\{y \le -30\}$, disjoint from $(-L, L) \times (-30, \infty)$ and meeting $\Gamma_1$ only at $(\pm L, 0)$. The $C_2$ wrap-around has side segments $(\pm L, 10) \to (\pm (L + 1), -40)$ satisfying $|x| > L$ for all $y < 10$ and $y \le 10$ (hence strictly disjoint from $W_2 \subset \{y \ge 86\}$ and from everything in $\{|x| \le L,\, y < 10\}$), and bottom segments in $\{y \le -40\}$ (strictly below $C_1$'s wrap-around in $\{y \ge -31\}$).

Thus no two edges cross or overlap, proving that $G_{k, m}$ is planar. $\square$

---

## 5. Explicit Strategy for Bob and Exact Score Proof for All $k \ge 4$, $0 \le m \le 7$

**Theorem 2 (Linear Score Ratio on Planar Graphs).** *For every integer $k \ge 4$ and every $m \in \{0, \dots, 7\}$, Bob has an explicit deterministic strategy $\sigma_B$ on $G_{k, m}$ such that against every legal start vertex and every legal move sequence of Alice:*
1. *Alice traverses at most $\#A \le 10$ vertices;*
2. *the final score ratio satisfies*
   $$\frac{\#B}{\#A} \ge \frac{4k + 4}{10}.$$
*Consequently, under rational play of `Tron`,*
$$\left(\frac{\#B}{\#A}\right)_{G_k} \ge \frac{4k + 4}{10} = \frac{n}{20} \quad (n = 8k + 8), \qquad \text{and} \qquad \left(\frac{\#B}{\#A}\right)_{G_{k, m}} \ge \frac{n - m}{20} \ge \frac{n - 7}{20} \quad (\forall n \ge 40).$$

*Proof.* Partition $V = V_1 \sqcup V_2$, where $V_1 = \{P_1\} \cup W_1 \cup C_1 \cup Z$ and $V_2 = \{P_2\} \cup W_2 \cup C_2$. We first define Bob's strategy $\sigma_B^{(1)}$ for all plays where Alice starts at $a_0 \in V_1$, and verify simultaneously that in **every** branch of $\sigma_B^{(1)}$:
- Bob never visits any vertex of $Z$;
- Alice never visits $P_2$;
- $\#A \le 10$ and $\#B / \#A \ge (4k + 4) / 10$.

Once this is established for $a_0 \in V_1$, whenever Alice starts at $a_0 \in V_2$ Bob plays $\tau \circ \sigma_B^{(1)} \circ \tau$ (using the automorphism $\tau$ of $G_{k, 0} = G_{k, m} - Z$). Since Alice never reaches $P_2$ when starting in $V_1$, under the mirrored play she never reaches $P_1 = \tau(P_2)$ when starting in $V_2$; hence $Z$ (whose sole neighbor is $P_1$) is never entered by either player, and the mirrored play produces the exact same legal moves and exact same score bounds!

In what follows, write $a_0, a_1, \dots$ for Alice's vertex sequence and $b_0, b_1, \dots$ for Bob's vertex sequence (on turn $t \ge 0$, Alice picks $a_t$ and then Bob picks $b_t$, continuing Bob alone once Alice has no legal moves). All cycle indices are taken modulo $M = 4k$, and all sector indices $j$ are taken modulo $k$.

### Case 1: $a_0 \in W_1 \cup Z$
- **Strategy:** Bob sets $b_0 = P_1$, moves $b_1 = c_{1, 0}$, and walks clockwise around $C_1$: $c_{1, 1}, c_{1, 2}, \dots, c_{1, 4k - 1}$.
- **Analysis:** Because $b_0 = P_1$ disconnects $W_1$ and each $z_t \in Z$ from the rest of the graph, Alice is confined to $W_1$ ($\#A \le 3$) or $\{a_0\}$ ($\#A = 1$) and never visits $P_2$. Bob traverses $P_1$ and all $4k$ vertices of $C_1$, so $\#B = 4k + 1$.
- **Ratio:** $\dfrac{\#B}{\#A} \ge \dfrac{4k + 1}{3}$.

### Case 2: $a_0 = P_1$
Bob sets $b_0 = w_0$. Alice's legal choices for $a_1$ are $W_1 \cup Z$ or $c_{1, 4j}$ ($0 \le j < k$).

- **Subcase 2a ($a_1 \in W_1 \cup Z$):**
  Bob moves $b_1 = P_2$, $b_2 = c_{2, 0}$, and walks all $4k$ vertices of $C_2$ ($c_{2, 1}, \dots, c_{2, 4k-1}$). Since $a_0 = P_1$ is used, Alice is trapped in $W_1$ ($\#A \le 4$) or $\{a_1\}$ ($\#A = 2$) and never visits $P_2$. Bob obtains $\#B = 4k + 2$.
  **Ratio:** $\dfrac{\#B}{\#A} \ge \dfrac{4k + 2}{4}$.

- **Subcase 2b ($a_1 = c_{1, 4j}$):**
  Bob waits one turn inside $W_2$ by moving $b_1 = w_1$. Since $a_0 = P_1$ is used, Alice's only legal choices for $a_2$ are $c_{2, 4j}$ or $c_{1, 4j + \sigma}$ ($\sigma \in \{+1, -1\}$).
  - **Subcase 2b-i ($a_2 = c_{2, 4j}$):**
    Bob moves $b_2 = P_2$ (occupying $P_2$). Now $a_1 = c_{1, 4j}$ and $b_2 = P_2$ are used, so Alice is forced to choose $a_3 = c_{2, 4j + \sigma}$ for some $\sigma \in \{+1, -1\}$. Let $j' = (j + \sigma) \bmod k$ (note $j' \ne j$ since $k \ge 4$). Bob moves $b_3 = c_{2, 4j'}$ (unvisited) and thereafter walks along $C_2$ in direction $\sigma$ from $c_{2, 4j'}$ through $c_{2, 4j - \sigma}$, visiting all $4k - 4$ vertices of $C_2 \setminus \{c_{2, 4j}, c_{2, 4j+\sigma}, c_{2, 4j+2\sigma}, c_{2, 4j+3\sigma}\}$. Alice is trapped on the $3$-vertex degree-$2$ path $\{c_{2, 4j+\sigma}, c_{2, 4j+2\sigma}, c_{2, 4j+3\sigma}\}$ between the already-used vertices $c_{2, 4j}$ and $c_{2, 4j'}$.
    Hence $\#A = 6$, $\#B = 3 + (4k - 4) = 4k - 1$, and **Ratio** $= \dfrac{4k - 1}{6}$.
  - **Subcase 2b-ii ($a_2 = c_{1, 4j + \sigma}$, $\sigma \in \{+1, -1\}$):**
    Let $j' = (j + \sigma) \bmod k$. Bob moves $b_2 = P_2$ (occupying $P_2$). Alice is forced to step along the degree-$2$ interior of the sector: $a_3 = c_{1, 4j + 2\sigma}$, $a_4 = c_{1, 4j + 3\sigma}$. Meanwhile Bob moves $b_3 = c_{2, 4j'}$ and $b_4 = c_{1, 4j'}$ (unvisited since $4j + 3\sigma \not\equiv 4j' \pmod{4k}$). Alice is now at $c_{1, 4j + 3\sigma}$ with both neighbors ($c_{1, 4j + 2\sigma}$ and $c_{1, 4j'}$) used, so Alice stops immediately with $\#A = 5$. Bob walks along $C_1$ in direction $\sigma$ from $c_{1, 4j'}$ to $c_{1, 4j - \sigma}$, visiting all $4k - 4$ remaining vertices of $C_1$.
    Hence $\#A = 5$, $\#B = 4 + (4k - 4) = 4k$, and **Ratio** $= \dfrac{4k}{5}$.

### Case 3a: $a_0 = c_{1, 4j_0}$ ($0 \le j_0 < k$)
Bob sets $b_0 = w_0$. Alice's legal choices for $a_1$ are $P_1$, $c_{2, 4j_0}$, or $c_{1, 4j_0 + \sigma}$ ($\sigma \in \{+1, -1\}$).

- **Subcase 3a-1 ($a_1 = P_1$):**
  Bob moves $b_1 = w_1$. Alice's legal choices for $a_2$ are $W_1 \cup Z$ or $c_{1, 4j}$ ($j \ne j_0$).
  - **Subcase 3a-1a ($a_2 \in W_1 \cup Z$):**
    Bob moves $b_2 = P_2$, $b_3 = c_{2, 0}$, and walks all $4k$ vertices of $C_2$. Since $a_1 = P_1$ is used, Alice is trapped in $W_1$ ($\#A \le 5$) or $\{a_2\}$ ($\#A = 3$) and never visits $P_2$. Bob obtains $\#B = 4k + 3$.
    **Ratio:** $\dfrac{\#B}{\#A} \ge \dfrac{4k + 3}{5}$.
  - **Subcase 3a-1b ($a_2 = c_{1, 4j}$, $j \ne j_0$):**
    Bob moves $b_2 = w_2$. Since $a_1 = P_1$ is used, Alice's legal choices for $a_3$ are $c_{2, 4j}$ or $c_{1, 4j + \sigma}$ ($\sigma \in \{+1, -1\}$).
    - **Subbranch A ($a_3 = c_{2, 4j}$):**
      Bob moves $b_3 = P_2$ (occupying $P_2$). Alice is forced to pick $a_4 = c_{2, 4j + \sigma}$ ($\sigma \in \{+1, -1\}$). Setting $j' = (j + \sigma) \bmod k$, Bob moves $b_4 = c_{2, 4j'}$ and walks along $C_2$ in direction $\sigma$ from $c_{2, 4j'}$ to $c_{2, 4j - \sigma}$. Since $c_{2, 4j_0}$ was never visited, all $4k - 4$ vertices of $C_2$ outside Alice's sector are unvisited, while Alice is trapped in $\{c_{2, 4j+\sigma}, c_{2, 4j+2\sigma}, c_{2, 4j+3\sigma}\}$.
      Hence $\#A = 7$, $\#B = 4 + (4k - 4) = 4k$, and **Ratio** $= \dfrac{4k}{7}$.
    - **Subbranch B ($a_3 = c_{1, 4j + \sigma}$, $\sigma \in \{+1, -1\}$):**
      Set $j' = (j + \sigma) \bmod k$ and $j'' = (j' + \sigma) \bmod k$. Bob moves $b_3 = P_2$ (occupying $P_2$).
      - **Subbranch B1 ($j' = j_0$):** Alice's current sector on $C_1$ already ends at her own start vertex $a_0 = c_{1, 4j_0}$, so she is forced $a_4 = c_{1, 4j + 2\sigma}$, $a_5 = c_{1, 4j + 3\sigma}$ and stops with $\#A = 6$. Bob moves $b_4 = c_{2, 0}$ and traverses all $4k$ vertices of the completely untouched cycle $C_2$.
        Hence $\#A = 6$, $\#B = 4k + 4$, and **Ratio** $= \dfrac{4k + 4}{6}$.
      - **Subbranch B2 ($j' \ne j_0$ and $j'' = j_0$):** Alice moves $a_4 = c_{1, 4j + 2\sigma}$. Bob moves $b_4 = c_{2, 4j'}$ and then walks in direction $\sigma$ all the way around the completely untouched cycle $C_2$, obtaining $\#B = 4 + 4k = 4k + 4$. Meanwhile Alice is forced $a_5 = c_{1, 4j + 3\sigma}$, $a_6 = c_{1, 4j'}$. At $c_{1, 4j'}$, both $P_1 = a_1$ and $c_{2, 4j'} = b_4$ are already used, so Alice must continue $a_7 = c_{1, 4j' + \sigma}$, $a_8 = c_{1, 4j' + 2\sigma}$, $a_9 = c_{1, 4j' + 3\sigma}$, where the next vertex $c_{1, 4j''} = c_{1, 4j_0} = a_0$ is already used and she stops.
        Hence $\#A = 10$, $\#B = 4k + 4$, and **Ratio** $= \dfrac{4k + 4}{10}$. *(Global minimum of $\sigma_B$.)*
      - **Subbranch B3 ($j' \ne j_0$ and $j'' \ne j_0$):** Because $k \ge 4$, $2\sigma \not\equiv 0 \pmod{k}$, so $j'' \ne j$; thus $j', j'' \notin \{j_0, j\}$ and $j' \ne j''$. Alice is forced $a_4 = c_{1, 4j + 2\sigma}$, $a_5 = c_{1, 4j + 3\sigma}$. Bob moves $b_4 = c_{2, 4j'}$ and $b_5 = c_{1, 4j'}$ (unvisited!). Alice stops immediately at $c_{1, 4j + 3\sigma}$ with $\#A = 6$. Now Bob walks $4$ steps along $C_1$ in direction $\sigma$ from $c_{1, 4j'}$ to $c_{1, 4j''}$ (all vertices on this closed sector are unvisited since $j', j'' \notin \{j_0, j\}$), climbs the rung $c_{1, 4j''} \to c_{2, 4j''}$ (unvisited since $j'' \ne j'$ and $c_{2, 4j'}$ is the unique visited vertex on $C_2$), and walks along $C_2$ in direction $\sigma$ from $c_{2, 4j''}$ to $c_{2, 4j' - \sigma}$, bypassing $c_{2, 4j_0}$ cleanly and collecting $4k - 4$ vertices of $C_2$.
        Hence $\#A = 6$, $\#B = 4 + 1 + 5 + (4k - 4) = 4k + 6$, and **Ratio** $= \dfrac{4k + 6}{6}$.

- **Subcase 3a-2 ($a_1 = c_{2, 4j_0}$):**
  Bob moves $b_1 = P_2$ (occupying $P_2$). Alice is forced to pick $a_2 = c_{2, 4j_0 + \sigma}$ ($\sigma \in \{+1, -1\}$). With $j' = (j_0 + \sigma) \bmod k$, Bob moves $b_2 = c_{2, 4j'}$ and walks along $C_2$ in direction $\sigma$ to $c_{2, 4j_0 - \sigma}$ ($4k - 4$ vertices), while Alice is trapped in $\{c_{2, 4j_0 + \sigma}, c_{2, 4j_0 + 2\sigma}, c_{2, 4j_0 + 3\sigma}\}$.
  Hence $\#A = 5$, $\#B = 2 + (4k - 4) = 4k - 2$, and **Ratio** $= \dfrac{4k - 2}{5}$.

- **Subcase 3a-3 ($a_1 = c_{1, 4j_0 + \sigma}$, $\sigma \in \{+1, -1\}$):**
  With $j' = (j_0 + \sigma) \bmod k$, Bob moves $b_1 = P_2$ (occupying $P_2$). Alice is forced $a_2 = c_{1, 4j_0 + 2\sigma}$, $a_3 = c_{1, 4j_0 + 3\sigma}$; Bob moves $b_2 = c_{2, 4j'}$ and $b_3 = c_{1, 4j'}$ (unvisited). Alice stops immediately with $\#A = 4$, and Bob walks along $C_1$ in direction $\sigma$ from $c_{1, 4j'}$ to $c_{1, 4j_0 - \sigma}$ ($4k - 4$ vertices).
  Hence $\#A = 4$, $\#B = 3 + (4k - 4) = 4k - 1$, and **Ratio** $= \dfrac{4k - 1}{4}$.

### Case 3b: $a_0 = c_{1, 4j_0 + t}$ ($0 \le j_0 < k$, $t \in \{1, 2, 3\}$)
- **Subcase 3b-i ($t = 1$):** Bob sets $b_0 = c_{1, 4j_0}$. Alice is forced $a_1 = c_{1, 4j_0 + 2}$, $a_2 = c_{1, 4j_0 + 3}$. Bob moves $b_1 = P_1$ and $b_2 = c_{1, 4(j_0 + 1)}$ (unvisited). Alice stops immediately with $\#A = 3$ (never reaching $P_2$). Bob walks clockwise along $C_1$ from $c_{1, 4(j_0 + 1)}$ to $c_{1, 4j_0 - 1}$ ($4k - 4$ vertices).
  Hence $\#A = 3$, $\#B = 2 + (4k - 4) = 4k - 2$, and **Ratio** $= \dfrac{4k - 2}{3}$.
- **Subcase 3b-ii ($t = 3$):** Exact cycle-reversal symmetry of $t = 1$: Bob sets $b_0 = c_{1, 4(j_0 + 1)}$, moves $b_1 = P_1$ and $b_2 = c_{1, 4j_0}$, and walks counter-clockwise along $C_1$.
  Hence $\#A = 3$, $\#B = 4k - 2$, and **Ratio** $= \dfrac{4k - 2}{3}$.
- **Subcase 3b-iii ($t = 2$):** Bob sets $b_0 = P_1$. Alice must move $a_1 = c_{1, 4j_0 + 2 + \sigma}$ for some $\sigma \in \{+1, -1\}$. Let $j^* = (j_0 + 1) \bmod k$ if $\sigma = +1$, else $j^* = j_0$. Bob moves $b_1 = c_{1, 4j^*}$ (unvisited), trapping Alice immediately at $a_1$ with $\#A = 2$ (never reaching $P_2$). Bob then walks along $C_1$ in direction $\sigma$ from $c_{1, 4j^*}$ to $c_{1, 4j_0 + 2 - \sigma}$ ($4k - 2$ vertices).
  Hence $\#A = 2$, $\#B = 1 + (4k - 2) = 4k - 1$, and **Ratio** $= \dfrac{4k - 1}{2}$.

### Comparison Across All Branches ($k \ge 4$)

Every branch satisfies $\#A \le 10$ and has score ratio at least $\dfrac{4k + 4}{10}$:

| Case | $\#A$ | $\#B$ | $\#B/\#A - (4k+4)/10$ | Sign for $k \ge 4$ |
|---|---|---|---|---|
| 1 ($a_0 \in W_1 \cup Z$) | $\le 3$ | $4k + 1$ | $\ge (28k - 2)/30$ | $> 0$ |
| 2a ($a_0 = P_1, a_1 \in W_1 \cup Z$) | $\le 4$ | $4k + 2$ | $\ge (12k + 2)/20$ | $> 0$ |
| 2b-i ($a_0 = P_1, c_{1,4j} \to c_{2,4j}$) | $6$ | $4k - 1$ | $(8k - 17)/30$ | $\ge 15/30 > 0$ |
| 2b-ii ($a_0 = P_1, c_{1,4j} \to c_{1,4j+\sigma}$) | $5$ | $4k$ | $(4k - 4)/10$ | $\ge 12/10 > 0$ |
| 3a-1a ($c_{1,4j_0} \to P_1 \to W_1 \cup Z$) | $\le 5$ | $4k + 3$ | $\ge (4k + 2)/10$ | $> 0$ |
| 3a-1b-A ($c_{1,4j_0} \to P_1 \to c_{1,4j} \to c_{2,4j}$) | $7$ | $4k$ | $(12k - 28)/70$ | $\ge 20/70 > 0$ |
| 3a-1b-B1 ($j' = j_0$) | $6$ | $4k + 4$ | $(16k + 16)/60$ | $> 0$ |
| **3a-1b-B2 ($j'' = j_0$)** | **$10$** | **$4k + 4$** | **$0$** | **$= 0$ (tight)** |
| 3a-1b-B3 ($j', j'' \ne j_0$) | $6$ | $4k + 6$ | $(16k + 36)/60$ | $> 0$ |
| 3a-2 ($c_{1,4j_0} \to c_{2,4j_0}$) | $5$ | $4k - 2$ | $(4k - 8)/10$ | $\ge 8/10 > 0$ |
| 3a-3 ($c_{1,4j_0} \to c_{1,4j_0+\sigma}$) | $4$ | $4k - 1$ | $(12k - 13)/20$ | $\ge 35/20 > 0$ |
| 3b-i/ii ($t \in \{1, 3\}$) | $3$ | $4k - 2$ | $(28k - 32)/30$ | $\ge 80/30 > 0$ |
| 3b-iii ($t = 2$) | $2$ | $4k - 1$ | $(16k - 9)/10$ | $\ge 55/10 > 0$ |

Therefore, against every strategy of Alice on $G_{k, m}$, Bob's strategy $\sigma_B$ guarantees $\#B / \#A \ge (4k + 4)/10$. For $G_k$ ($m = 0$, $n = 8k + 8$), this gives $(\#B / \#A)_{G_k} \ge n / 20$. For any integer $n \ge 40$, setting $k = \lfloor (n - 8)/8 \rfloor \ge 4$ and $m = n - 8k - 8 \in \{0, \dots, 7\}$ gives $(\#B / \#A)_{G_{k, m}} \ge (n - m)/20 \ge (n - 7)/20$. In particular, for every constant $C > 0$, choosing $m = 0$ and $k = \max(4, \lceil 50 C^2 \rceil)$ gives $n = 8k + 8 > 400 C^2$ and hence $(\#B / \#A)_{G_k} \ge n / 20 > C \sqrt{n}$, refuting Miltzow's conjecture. $\square$

---

## 6. Exact Computational Verification

The standalone pure-stdlib, zero-float, zero-`ast.Div` verifier [`verify.py`](file:///home/antigravity/kolinhuang0427/open-math/targets/miltzow-1110.3211-planar-tron-ratio/verify.py) runs with `.venv/bin/python -W error -u targets/miltzow-1110.3211-planar-tron-ratio/verify.py` and independently checks:
1. Built-in AST self-audit rejecting all float literals, `float()` calls, `ast.Div` (`/`), and non-stdlib imports.
2. Exact rules sanity checks against Miltzow's small examples (paths $P_3, \dots, P_6$ and disjoint two-paths $2 P_3, 2 P_4, 2 P_5$).
3. Simplicity, connectivity, exact vertex/edge counts, and **exact integer crossing-free straight-line planar embedding** (via pairwise `orient2d` cross-product checks on all $\binom{|E|}{2}$ edge pairs) for:
   - every $n \in \{40, 41, \dots, 63\}$ (all $k \in \{4, 5, 6\}$ and all $m \in \{0, \dots, 7\}$),
   - $k \in \{7, 8, 9, 10, 12, 16, 20, 50\}$ at $m = 0$ (up to $n = 408$, where $\#B/\#A \ge 102/5$ strictly exceeds $\sqrt{408}$ since $102^2 = 10404 > 10200 = 25 \cdot 408$).
4. **Exhaustive game-tree verification** of Bob's explicit strategy $\sigma_B$ against **every** start vertex $a_0 \in V(G_{k, m})$ and **every** legal move sequence of Alice, confirming exact minimum ratio `Fraction(4*k + 4, 10)`, `#A <= 10`, and that Alice never reaches $P_2$ when $a_0 \in V_1$ (nor $P_1$ when $a_0 \in V_2$).
5. Exact integer verification of all 13 closed-form branch inequalities for $k \ge 4$.

---

## 7. What Is Not Established

- **Alice-winning direction ($\#A / \#B$):** This construction proves $\max_{G \text{ planar},\, |V(G)|=n} (\#B / \#A)_G = \Theta(n)$, settling Miltzow's $\Theta(\sqrt{n})$ tightness conjecture in the negative. Whether there also exists a planar graph family achieving $\#A / \#B = \Theta(n)$ (improving Miltzow's *planar visage for Alice* beyond $\Theta(\sqrt{n})$) is left open.
- **Exact constant / $\#B = n - c$:** On $G_k$, Bob's strategy collects $\#B \ge n / 2$ vertices while holding $\#A \le 10$ (giving $\#B / \#A \ge n / 20$). Whether a planar graph family can force $\#B = n - c$ for a constant $c$ (matching Miltzow's general-graph visage) and what the exact minimax value of $G_k$ is under optimal play of both players are not determined here.
- **Peer review:** Internal verification and exact computation do not constitute external peer review.
